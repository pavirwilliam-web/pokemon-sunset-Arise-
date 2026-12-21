# Matrice des responsabilités et frontières par domaine

**Projet :** Pokémon Sunset Arise  
**Statut :** architecture logique documentaire — responsabilités conceptuelles, fournisseurs et transports non figés.  
**Références :** `LOGICAL_GAME_ARCHITECTURE.md`, `CLIENT_SERVICE_CONTRACTS.md`, `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`, `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md`, `PROVISIONAL_TECHNICAL_ARCHITECTURE.md`.  
**Limite :** ce document ne constitue ni un schéma d'implémentation ni une autorisation de développement, POC ou test.

## 1. Règles communes

1. Le client Web/Android présente l'interface, collecte les commandes et affiche les résultats ; il n'est pas l'autorité des opérations persistantes sensibles.
2. Chaque donnée persistante a un domaine propriétaire clairement identifié.
3. Une opération traversant plusieurs domaines doit déclarer son initiateur, son autorité, sa frontière transactionnelle, son identifiant idempotent et son comportement de reprise.
4. Les événements temps réel de présence ne sont pas des commandes de campagne.
5. Un transport (WebSocket, WebRTC, Wi-Fi local ou autre) ne définit pas à lui seul l'autorité métier.
6. Les interfaces doivent rester indépendantes de GDevelop, Nakama, Showdown et de tout fournisseur de stockage afin de permettre un remplacement si une preuve échoue.

## 2. Matrice des domaines

| Domaine | Propriétaire logique de l'état | Rôle du client | Rôle du service / autorité | Frontière et interdictions |
|---|---|---|---|---|
| Compte et identité | Domaine Identité/Compte | Inscription, connexion, récupération, affichage de session | Authentifier, autoriser, révoquer et relier les installations | Un profil de partie n'est pas un compte ; aucun secret n'est transmis à un hôte local. |
| Profils de partie | Domaine Profils | Sélection et demande de création/suppression | Appliquer atomiquement le maximum de trois profils et les droits d'accès | Le client ne peut pas contourner le quota ni accéder au profil d'un autre compte. |
| Campagne active | Domaine Campagne du profil | Afficher le monde et émettre des commandes de jeu | Valider les transitions persistantes et les règles qui ne doivent pas dépendre du client | L'état narratif d'un profil reste privé ; la présence partagée ne le modifie pas. |
| Sauvegarde locale | Adaptateur de persistance local, sous propriété du profil | Écrire une copie locale, signaler son état et proposer une synchronisation | Définir les révisions reconnues et les conditions de promotion cloud | Une copie locale n'écrase pas silencieusement une tête cloud plus récente. |
| Synchronisation cloud | Domaine Synchronisation/Sauvegarde | Envoyer une révision et traiter les conflits présentés | Vérifier parenté, version, intégrité, autorisation et idempotence ; promouvoir ou refuser | Pas de last-write-wins aveugle pour une campagne ; préserver les révisions divergentes. |
| Référentiels et contenu | Domaine Publication de contenu versionné | Charger les lots nécessaires et annoncer leurs versions | Publier des manifestes, versions et dépendances compatibles | Les données de contenu ne sont pas modifiées par un client en session ; scénario/Pokédex attendus du propriétaire. |
| Échanges Pokémon | Domaine Transaction d'échange | Proposer, examiner, accepter et afficher l'état | Réserver/valider les deux côtés et appliquer l'échange tout-ou-rien, avec idempotence | Ni perte ni duplication ; aucun échange persistant par simple message pair-à-pair ou autorité d'hôte. |
| Combats en ligne | Domaine Combat / autorité de match à décider | Envoyer les commandes légales et afficher les événements/résultats | Authentifier les participants, ordonner/résoudre les actions selon l'autorité choisie, finaliser le résultat | Le client et l'hôte local ne déclarent pas seuls un résultat compétitif ; le simulateur ne modifie pas directement le profil. |
| Adaptateur du simulateur | Frontière d'intégration du domaine Combat | Aucun accès direct requis ; affichage via événements de combat | Adapter le moteur de règles, valider versions et messages, retourner une résolution structurée | Si Showdown est retenu, son runtime Node.js reste séparé du runtime TypeScript Nakama ; aucun appel bloquant à chaque tick n'est présumé acceptable. |
| Présence sociale | Domaine Présence éphémère | Publier/recevoir uniquement les attributs autorisés : avatar, position sociale, état de présence et interactions explicitement permises | Appliquer liste blanche, visibilité, consentement, expiration et blocage | Aucune quête, dialogue, PNJ, rencontre, inventaire, équipe, Pokémon ou sauvegarde privée n'est répliqué. |
| Session locale Android | Domaine Session locale éphémère | Découvrir, rejoindre, quitter et relayer les interactions autorisées | L'hôte gère admission/transport, sans devenir autorité de compte ou de campagne | Wi-Fi prioritaire à étudier ; Bluetooth optionnel ; la session locale ne donne aucun droit d'écriture sur les profils d'autrui. |
| Confidentialité et sécurité | Domaine Sécurité/Autorisation transversal | Présenter les réglages et demandes de consentement | Vérifier les droits côté service, limiter les données, gérer révocation, blocage et cycle de vie | Masquer un bouton côté client ne constitue pas un contrôle d'accès. |

## 3. Flux transversaux à traiter comme opérations distinctes

| Flux | Initiateur | Validation obligatoire | Résultat attendu |
|---|---|---|---|
| Connexion et sélection de profil | Client | Identité authentifiée, droit d'accès, quota et statut du profil | Session autorisée sur un profil précis |
| Synchronisation de sauvegarde | Client ou reprise automatique | Révision parent, versions, intégrité, conflit, idempotence | Révision promue ou conflit explicite sans perte |
| Échange | Deux clients consentants | Double accord, propriété, disponibilité et transaction atomique | Transfert complet une fois, ou aucun transfert |
| Combat en ligne | Participants autorisés | Format, versions, autorité, séquence des commandes et règles B1–B8 | Résultat validé et appliqué au profil au plus une fois |
| Présence parallèle | Client connecté à une session | Liste blanche et paramètres de visibilité | Avatars visibles sans fusion des campagnes |
| Session locale | Hôte et participants Android compatibles | Admission, version, expiration, transport et permissions | Session temporaire sans privilège persistant de l'hôte |

## 4. Décisions toujours ouvertes

Cette matrice ne tranche pas :
- fournisseur d'identité, stockage ou backend final ;
- emplacement exact de l'autorité de campagne et politique d'écriture concurrente ;
- modèle d'autorité du combat et topologie du service de match ;
- runtime, hébergement, versions et persistance de l'adaptateur Showdown ;
- transport Web/Android et région d'hébergement ;
- protocole Wi-Fi local et éventuel support Bluetooth ;
- nombre de participants par type de session ;
- durées de rétention, règles de suppression et objectifs de restauration ;
- appareils, navigateurs, seuils de performance et budget.

Les arbitrages de produit sont suivis dans `TECHNICAL_TARGETS_AND_OWNER_ARBITRATIONS.md` et le registre de décisions. Les questions de persistance sont détaillées dans `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`, les contrats client/service dans `CLIENT_SERVICE_CONTRACTS.md`, et la frontière du simulateur dans `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md`.

## 5. Contrôles de cohérence documentaire

Avant toute proposition de POC, vérifier que :
1. chaque donnée persistante possède un seul propriétaire logique déclaré ;
2. les profils et campagnes sont isolés, y compris dans la présence parallèle ;
3. les échanges et récompenses de combat ont des frontières atomiques et idempotentes ;
4. le simulateur ne peut pas écrire directement dans la sauvegarde ;
5. l'hôte local n'obtient pas de privilège de compte ou de campagne ;
6. les commandes réseau sont autorisées côté service ;
7. les versions client, contenu, contrat et règles sont contrôlées ;
8. chaque déconnexion et reprise possède un état final défini.

## 6. État

**Documenté :** responsabilités conceptuelles et frontières par domaine, alignées avec les contrats et la référence provisoire.  
**Non décidé :** fournisseurs, protocoles, topologie finale, propriétaires d'exécution précis et valeurs de capacité.  
**Non réalisé :** code, schéma de base, API définitive, service, intégration, prototype, POC, test ou déploiement.

Le présent document ne ferme aucune décision réservée au propriétaire et n'autorise aucune activité pratique. La mission IA2 B reste en attente de GO distinct ; le scénario et le Pokédex régional restent en attente des fichiers du propriétaire.


## 7. Précision de frontière — autorité et résultat du combat

La responsabilité logique Battle Authority est unique par `battle_id`, même si son emplacement physique reste à décider. Elle détient l'ordre des commandes, l'état tactique faisant autorité, le RNG de session et la décision de fin de match. Le service de simulation/adaptateur exécute les transitions autorisées mais ne possède pas les profils ni leurs sauvegardes.

Le domaine Profil reste l'unique propriétaire des conséquences persistantes. Il vérifie l'attestation, le rattachement aux participants/profils, les versions, l'éligibilité et l'absence de commit déjà consommé avant d'appliquer les effets au plus une fois.

Cette précision est détaillée dans `BATTLE_AUTHORITY_DETAILED_CONTRACT.md`. Elle ne ferme pas le choix de topologie, de fournisseur, de transport ou de simulateur. La recommandation serveur autoritaire demeure soumise à l'approbation du propriétaire.

**Statut :** frontière logique précisée ; propriété physique, transactions et garanties de reprise non validées en pratique.


## 8. Frontières de sécurité — compte, profils et sauvegardes

Le modèle de menaces `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` et le contrat client/service §26 précisent la répartition suivante :

| Domaine | Décision d'autorisation qui lui appartient | Interdiction |
|---|---|---|
| Compte/Identité | Établir l'identité authentifiée, vérifier session, récupération, liaison et révocation | Ne pas décider seul de l'appartenance métier à un profil ni lire la campagne |
| Profils | Vérifier l'appartenance compte-profil, statut, quota atomique et cycle de vie | Ne pas déléguer l'autorisation au client ou au nom affiché |
| Campagne/Profil | Valider les mutations métier de campagne dans le profil autorisé | Ne pas accepter un profil cible non vérifié ni exposer son état dans la présence |
| Synchronisation/Sauvegarde | Vérifier lignée, parent, versions, intégrité, idempotence et promotion | Ne pas promouvoir une candidate non validée ou écraser une tête divergente |
| Présence/Session | Appliquer la liste blanche, visibilité, consentement et expiration | Ne pas devenir un canal d'accès aux données privées de campagne |
| Sécurité/Exploitation | Définir les politiques transversales, privilèges, journaux et réponse aux incidents | Ne pas créer une autorité métier concurrente ni conserver des secrets dans les traces |

Une requête peut traverser plusieurs domaines, mais chaque domaine vérifie ses propres invariants avant l'effet dont il est propriétaire. L'identifiant fourni par le client sert à désigner une cible, jamais à prouver un droit.

**Statut :** frontières logiques consolidées ; mécanismes de session, transaction, révocation et audit restent à choisir. Aucun contrôle pratique n'a été exécuté.

### 8.1 Chaîne d'autorisation et propriété des mutations

Une requête traversant plusieurs domaines ne crée pas une autorité partagée. Il faut distinguer trois décisions :

1. **Identité/Compte — qui agit ?** Ce domaine authentifie le titulaire, établit le contexte de compte et gère l'état des sessions/installations. Il ne décide pas à lui seul qu'un profil appartient au compte ni qu'une sauvegarde candidate est valide.
2. **Domaine propriétaire de la ressource — cette action est-elle permise sur cette cible ?** Profils vérifie la relation compte-profil, le statut du profil, le quota et les droits du cycle de vie du profil. Campagne/Profil vérifie les règles métier des mutations de campagne. Présence vérifie sa liste blanche et les règles de visibilité.
3. **Domaine propriétaire de l'état durable — quelle mutation devient la référence ?** Profils reste propriétaire des métadonnées et du cycle de vie du profil. Campagne/Profil reste propriétaire de l'état de campagne. Synchronisation/Sauvegarde orchestre la validation technique et la promotion des révisions, sans acquérir la propriété métier du contenu.

Le contexte d'identité transmis entre services est une preuve d'acteur, pas une autorisation universelle. Chaque domaine destinataire vérifie les droits sur la ressource et l'opération qu'il possède.

#### Matrice de décision par opération

| Opération | Identité/Compte | Profils | Campagne/Profil | Synchronisation/Sauvegarde | Autorité de l'effet |
|---|---|---|---|---|---|
| Connexion / renouvellement | Authentifie et émet/renouvelle le contexte | Aucun rôle | Aucun | Aucun | Identité/Compte |
| Lister / sélectionner un profil | Fournit le compte authentifié | Vérifie propriété, statut et accès | Aucun avant sélection autorisée | Aucun | Profils |
| Créer un profil | Fournit le compte authentifié | Vérifie atomiquement quota, idempotence et création | Initialise les données de campagne sur commande autorisée | Aucun | Profils pour l'existence/propriété ; Campagne/Profil pour l'initialisation |
| Renommer / supprimer un profil | Fournit le contexte valide | Vérifie propriétaire, confirmation, état et idempotence ; orchestre le cycle de vie | Bloque les mutations incompatibles et applique gel/fermeture | Préserve ou clôt les révisions selon l'ordre demandé ; ne décide pas de supprimer le profil | Profils pour statut/suppression logique ; rétention/effacement à arbitrer |
| Muter la campagne | Fournit le contexte d'acteur | Confirme l'accès et l'état autorisant l'écriture | Valide les règles métier et décide de la mutation | N'intervient pas dans chaque mutation de jeu | Campagne/Profil |
| Envoyer une sauvegarde candidate | Fournit le contexte d'acteur | Confirme propriété et statut du profil cible | Valide la cohérence métier lorsque nécessaire | Vérifie lignée, parent, version, intégrité, idempotence et promotion | Synchronisation pour la révision ; Campagne/Profil pour le sens métier |
| Restaurer / importer | Fournit le contexte d'acteur | Vérifie le profil cible et le droit de restauration | Valide les invariants métier et les règles de progression | Vérifie format, intégrité, parenté et compatibilité ; prépare une révision candidate | Synchronisation pour la révision ; Campagne/Profil pour l'acceptation métier |
| Publier la présence | Fournit le contexte de session | Aucun accès implicite | Ne transmet aucune donnée privée | Aucun | Présence, pour les seuls champs autorisés |

#### Règles de coordination

- **Pas de confiance transitive :** une réponse positive d'Identité/Compte ne dispense jamais le domaine destinataire de vérifier ses propres invariants.
- **Pas de double écriture :** toute opération inter-domaines possède un initiateur, un identifiant idempotent et un propriétaire désigné pour chaque effet durable. Un domaine secondaire ne modifie pas directement les données d'un autre propriétaire.
- **Suppression de profil :** Profils est l'autorité de cycle de vie. La fermeture de campagne et le traitement des révisions doivent être coordonnés avant l'effacement définitif. L'ordre technique, la rétention et la récupération restent à décider ; aucune suppression distribuée atomique n'est présumée.
- **Sauvegarde :** Synchronisation peut refuser ou promouvoir une révision selon les contrôles techniques, mais ne peut ni changer le propriétaire du profil ni inventer une progression métier que Campagne/Profil n'a pas acceptée.
- **Conflit de campagne :** Synchronisation conserve les branches divergentes ; Campagne/Profil ne reçoit pas un écrasement silencieux présenté comme une mutation ordinaire.
- **Révocation pendant une opération :** le contrat interservices doit définir le point de recontrôle et le sort des opérations déjà acceptées. La matrice ne suppose pas qu'un effet puisse être annulé après commit.
- **Création distribuée :** le quota est réservé et confirmé par Profils. L'initialisation de campagne ne crée pas un second profil et ne devient pas une seconde autorité sur le quota. La reprise après échec d'initialisation reste à spécifier.

#### Points de coordination restant à concevoir ou arbitrer

Les contrats spécialisés ont précisé plusieurs invariants depuis la première version de cette matrice. Il faut distinguer les règles logiques déjà documentées des mécanismes physiques encore ouverts :

1. **Création du profil et initialisation de campagne — ouvert :** choisir le protocole de coordination (transaction coordonnée, saga idempotente ou équivalent), le statut durable de l'initialisation et la reprise après création partielle. Profils reste seul propriétaire de l'existence/propriété/quota ; Campagne/Profil reste propriétaire de l'état initial de campagne.
2. **Suppression — logique précisée, politique ouverte :** Profils initie et clôture le cycle de vie avec fencing logique ; chaque domaine bloque ses propres mutations et expose son statut de traitement. Les états, contrôles au point d'effet et responsabilités sont détaillés dans `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` §12, `CLIENT_SERVICE_CONTRACTS.md` §27 et `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md`. La récupération, les durées de rétention, le quota pendant suppression et l'effacement physique restent soumis aux arbitrages propriétaire.
3. **Import/restauration — frontière logique précisée, règles métier dépendantes des sources :** Synchronisation/Sauvegarde valide provenance déclarée, intégrité, compatibilité, lignée et parent ; Campagne/Profil valide le sens métier et les invariants de progression/collection ; Profils vérifie la cible et son état. Voir `CLIENT_SERVICE_CONTRACTS.md` §§28–29 et `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§14.9–14.12/19. Les champs métier exhaustifs et les données régionales manquantes ne doivent pas être inventés.
4. **Révocation en cours d'opération — règle logique précisée, propagation physique ouverte :** le point de linéarisation est le commit durable de révocation ; toute opération protégée non encore commise revalide l'époque/l'autorisation avant son effet irréversible. Les commits antérieurs restent acquis. Voir `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` §§4.6/12 et `CLIENT_SERVICE_CONTRACTS.md` §26. La propagation/fencing entre services, ses garanties et sa reprise restent à concevoir.
5. **Preuve interservices et idempotence de bout en bout — principes précisés, enveloppe commune ouverte :** l'identité transmise prouve l'acteur, pas l'autorisation universelle ; chaque domaine vérifie sa cible et sa mutation. Les opérations sensibles lient identifiant stable, type, ressource et empreinte canonique ; les opérations multi-domaines gardent un statut par étape. Voir `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` §5.2 et `CLIENT_SERVICE_CONTRACTS.md` §§26–27. La représentation physique des preuves, les garanties de transaction/outbox-inbox et les durées de rétention restent à décider.

**Statut :** les responsabilités et règles de contrôle sont documentées au niveau logique ; les cinq sujets ci-dessus sont explicitement séparés entre règles déjà précisées et choix encore ouverts. Aucun protocole physique de transaction distribuée, fournisseur, schéma API, code, test ou POC n'est choisi ou réalisé.


## 9. Frontière détaillée — transaction d'échange Pokémon

Le contrat `POKEMON_TRADE_TRANSACTION_CONTRACT.md` précise la frontière logique de l'échange sans créer une nouvelle autorité de propriété des Pokémon.

| Étape | Domaine responsable | Règle |
|---|---|---|
| Authentification des deux participants | Identité/Compte | Fournit le contexte de session vérifié et l'état de révocation ; aucun compte déclaré par le client n'est accepté comme preuve. |
| Vérification des profils | Profils | Vérifie que chaque profil est actif et appartient au participant authentifié. |
| Vérification de propriété/disponibilité Pokémon | Campagne/Profil | Vérifie la propriété actuelle et les contraintes métier P1 ; reste l'autorité des mutations de collection. |
| Offre, consentement, réservations et cycle de vie | Transaction d'échange | Orchestration des états, version des termes, réservations, expiration, idempotence et statut consultable. |
| Commit du transfert | Transaction d'échange + Campagne/Profil | L'échange orchestre ; Campagne/Profil applique/valide les mutations propriétaires. Les deux transferts et le résultat doivent être atomiques du point de vue métier. |
| Notifications | Session/Présence | Publie des événements minimaux après les transitions durables ; ne constitue pas une preuve de commit. |
| Historique et audit | Transaction d'échange / Sécurité | Conserve les éléments minimaux nécessaires à la reprise et au support selon une rétention à arbitrer. |

### 9.1 Règles de coordination

- Le service d'échange ne modifie pas directement les données privées d'un profil sans passer par l'autorité Campagne/Profil selon un contrat interservices vérifiable.
- Campagne/Profil ne décide pas seul du consentement des deux participants ni de l'état de la transaction.
- La réservation empêche les mutations incompatibles mais ne transfère pas la propriété.
- L'état `COMMITTED` n'est émis qu'après confirmation durable des deux mutations et du résultat idempotent.
- Si les domaines sont déployés séparément, la coordination transactionnelle doit être conçue ; aucune atomicité distribuée n'est supposée par la matrice.
- L'hôte local Android et les autres participants ne sont jamais autorités d'un échange persistant.

**Statut :** frontière logique précisée ; topologie, protocole interservices, stockage et transaction physique restent ouverts. Aucun code, test ou POC n'a été réalisé.


## 10. Propriété et coordination — suppression, rétention et récupération

Référence détaillée : `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md`. La suppression ne crée pas une autorité globale qui écrirait directement dans tous les domaines. Chaque domaine conserve la propriété de son état et applique la décision de suppression qui lui est transmise de façon authentifiée, idempotente et vérifiable.

| Étape / objet | Domaine propriétaire logique | Responsabilité pendant la suppression | Interdiction / frontière |
|---|---|---|---|
| Identité du compte, sessions et installations | Compte/Identité | Authentifier la demande, vérifier la propriété, établir l'état de suppression du compte si la portée le vise, empêcher les nouvelles sessions et appliquer la révocation. | Ne décide pas seul de la suppression du contenu de campagne ni de la purge des révisions. |
| Existence, propriété et cycle de vie du profil | Profils | Valider la cible, la confirmation, l'idempotence, l'état et le quota ; établir le fencing logique du profil et orchestrer son cycle de vie. | Ne modifie pas directement les données de campagne ni les objets techniques de sync. |
| État de campagne | Campagne/Profil | Refuser les nouvelles mutations après fencing ; réconcilier les opérations de campagne et exposer le statut métier de la campagne. | Ne décide pas de la rétention physique, des snapshots ou des clés d'idempotence techniques. |
| Révisions, branches, candidates et transferts partiels | Synchronisation/Sauvegarde | Inventorier les objets, vérifier parenté/intégrité/références, refuser les promotions tardives, appliquer la politique de conservation et de nettoyage. | Ne décide pas de la portée métier de suppression et ne peut pas réattribuer un profil. |
| Échanges et résultats de combat déjà engagés | Transaction d'échange / Battle Authority et domaine Profil | Déterminer si l'effet a été durablement commis avant fencing ; exposer le résultat existant et neutraliser les effets tardifs non autorisés. | La suppression ne réécrit pas rétroactivement un commit métier valide ; ces domaines ne recréent pas le profil. |
| Présence, invitations et notifications | Présence/Session | Expirer ou supprimer les associations et projections selon les règles de confidentialité ; ne publier que le statut minimal autorisé. | Ne conserve pas une copie de la campagne ou une preuve d'accès après suppression. |
| Journaux, exceptions de rétention et sauvegardes d'infrastructure | Sécurité/Exploitation, avec chaque domaine émetteur | Appliquer minimisation, finalité, accès limité, conservation approuvée, propagation de suppression et réconciliation avant restauration. | N'acquiert pas de propriété métier ; aucune exception générale ne donne accès au contenu de campagne. |

### 10.1 Opérations de suppression — chaîne d'autorité

1. **Compte/Identité** prouve qui demande et si la session est autorisée.
2. **Profils** vérifie l'appartenance et la portée compte/profil, confirme l'état cible et initie l'opération idempotente.
3. **Profils** publie/consigne le fencing logique ; les domaines destinataires doivent revalider l'autorisation au point de leur effet durable.
4. **Campagne/Profil** bloque les mutations métier nouvelles et réconcilie les commandes déjà engagées selon leur ordre de commit.
5. **Synchronisation/Sauvegarde** bloque les promotions tardives, inventorie les révisions/branches/candidates et traite les objets conformément à la politique décidée.
6. **Domaines transactionnels** (échange, combat) confirment si leurs effets ont déjà été commis ; ils ne font ni double commit ni annulation rétroactive implicite.
7. **Sécurité/Exploitation** applique les politiques de traces, exceptions et sauvegardes d'infrastructure ; les copies restaurées sont réconciliées avec les suppressions déjà validées.
8. **Profils** expose un résultat idempotent qui distingue accès bloqué, suppression logique, exception conservée et purge différée.

Cette chaîne décrit les propriétaires logiques et l'ordre de responsabilité, pas une transaction distribuée atomique. Le mécanisme de propagation, l'ordre physique, les garanties de livraison, la stratégie de reprise et les compensations restent à concevoir en P4 et à prouver en P5.

### 10.2 Règles de coordination

- Une demande de suppression possède un identifiant stable ; chaque domaine conserve un résultat consultable pour sa partie.
- Le domaine qui reçoit un message de suppression ne se fie pas à la seule identité de l'émetteur : il valide le contexte, la cible, la portée et la version/état pertinents.
- Un message retardé ou rejoué ne peut pas faire reculer un état de suppression ni réactiver une écriture.
- L'échec d'un sous-traitement ne réactive pas les droits de jeu ; il laisse un état de suppression partiel/à reprendre, clairement exposé.
- Une purge technique n'est autorisée qu'après vérification des dépendances, références, exceptions et possibilités de récupération.
- Les politiques de rétention et la restauration d'infrastructure sont des responsabilités partagées entre Sécurité/Exploitation et chaque propriétaire de données ; aucune équipe technique ne peut inventer seule une finalité de conservation.
- Le mécanisme de fencing (transaction, comparaison conditionnelle, génération monotone ou équivalent), la topologie et les délais ne sont pas choisis par cette matrice.

**Statut :** propriété logique et responsabilités de suppression détaillées au niveau documentaire. Aucune transaction distribuée, propagation réelle, purge, API, code, test ou POC n'est réalisée.
