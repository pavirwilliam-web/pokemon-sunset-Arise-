# Contrats conceptuels entre clients et services

**Projet :** Pokémon Sunset Arise  
**Statut :** proposition d'architecture logique — non implémentée, non testée et non validée comme architecture technique définitive.  
**Clients visés :** navigateur (prioritaire), puis APK Android.  
**Objet :** définir les responsabilités, opérations, données échangées et règles de cohérence entre clients et services sans choisir de protocole, fournisseur ou technologie.

## 1. Principes directeurs

1. Les clients Web et Android utilisent les mêmes contrats métier. Les différences de plateforme sont isolées dans des adaptateurs.
2. Le client présente l'interface et exécute la campagne individuelle ; il ne décide pas seul des opérations sensibles confiées à une autorité distante.
3. Chaque requête est authentifiée lorsque nécessaire et autorisée pour le compte, le profil et la session concernés.
4. Les opérations modifiant des données persistantes ou des ressources rares sont validées et protégées contre les doublons.
5. Les données privées d'une campagne ne sont jamais exposées par les contrats de présence.
6. Les contrats sont indépendants du transport : HTTP, WebSocket, WebRTC ou autre ne sont pas sélectionnés ici.
7. Les schémas doivent être versionnés et compatibles avec les évolutions contrôlées des clients.
8. Les erreurs, délais d'attente, interruptions et reprises font partie du contrat, pas des cas exceptionnels laissés au hasard.

## 2. Acteurs et responsabilités

| Acteur logique | Responsabilité | Ne doit pas faire |
|---|---|---|
| Client Web | Interface, commandes, rendu, état local de campagne, cache local, appels aux services | Déclarer seul un échange comme validé ou imposer un résultat compétitif |
| Client Android | Mêmes responsabilités métier, plus capacités locales propres à Android | Exposer secrets de compte ou contourner les autorisations |
| Service d'identité | Authentifier, renouveler/révoquer les sessions, gérer récupération et association des identités | Lire ou modifier la progression d'une campagne sans nécessité autorisée |
| Service profils/sauvegardes | Lister les profils autorisés, accepter les révisions valides, détecter conflits, fournir récupération | Écraser une révision valide sur upload partiel ou conflit non résolu |
| Service d'échange | Vérifier et exécuter atomiquement les échanges | Accepter une propriété Pokémon déclarée uniquement par le client |
| Service de combat | Valider participants/règles et coordonner la résolution/résultat | Faire confiance à un résultat final non vérifié du client |
| Service de session/présence | Invitations, admission, présence et données sociales autorisées | Distribuer inventaires, quêtes ou état privé de campagne |
| Hôte local Android | Découverte et relais de session locale selon un futur protocole validé | Devenir implicitement autorité des comptes, sauvegardes cloud ou transactions en ligne |

Ces acteurs représentent des responsabilités. Ils ne prescrivent pas huit processus ou serveurs séparés.

## 3. Enveloppe conceptuelle commune

Toute opération structurée doit pouvoir porter, selon son contexte :

- **Identifiant de requête** : corrélation diagnostic et réponse.
- **Identifiant d'opération** : clé stable de déduplication pour les commandes qui peuvent être rejouées.
- **Version du contrat** : version du schéma et des règles d'interprétation.
- **Identité de session** : preuve de session d'authentification, transmise de façon sécurisée et jamais journalisée en clair.
- **Compte et profil ciblés** : références opaques ; le service vérifie toujours que le profil appartient au compte autorisé.
- **Contexte client** : plateforme, version client et version de contenu, sans collecte superflue.
- **Charge utile** : données strictement nécessaires à l'opération.

Une réponse doit indiquer le résultat, les données autorisées, l'identifiant de requête et, si nécessaire, l'état de traitement ou la prochaine action attendue.

Les noms ci-dessus sont des concepts, pas un format JSON ou un schéma final.

## 4. Cycle de vie d'une requête

1. Le client vérifie localement que l'action est disponible dans son état d'interface.
2. Il crée un identifiant de requête et, pour une commande rejouable, un identifiant d'opération stable.
3. Il transmet uniquement les champs nécessaires.
4. Le service authentifie la session, autorise le compte/profil/session et valide le schéma.
5. Le service applique les règles métier et les contrôles de cohérence.
6. Il enregistre durablement les opérations qui doivent survivre à une interruption.
7. Il retourne un résultat explicite ; une réponse perdue ne doit pas faire croire au client que l'opération a échoué si elle a en réalité été validée.
8. Le client actualise son état à partir du résultat faisant autorité ou relit l'état courant.

Une répétition avec le même identifiant d'opération doit renvoyer le résultat déjà connu ou un état de traitement cohérent, sans appliquer une deuxième fois l'effet métier.

## 5. Catalogue conceptuel des opérations

### 5.1 Identité et compte

| Opération logique | Entrée principale | Résultat attendu | Autorité |
|---|---|---|---|
| Créer un compte | Identité d'authentification et preuve requise | Identifiant de compte et état de création | Identité |
| Ouvrir une session | Preuve d'authentification, contexte client | Session et droits de base | Identité |
| Renouveler une session | Preuve de renouvellement valide | Nouvelle session ou refus explicite | Identité |
| Fermer/révoquer une session | Session ciblée et autorisation | Confirmation de révocation | Identité |
| Récupérer un compte | Preuves selon procédure de récupération | Résultat contrôlé, sans divulgation indue | Identité |
| Lister les appareils associés | Session de compte | Métadonnées minimales des installations | Identité |
| Révoquer un appareil | Installation ciblée et confirmation | Appareil révoqué ; compte/profils conservés | Identité |

Le contrat ne doit jamais transmettre ou retourner un mot de passe en clair dans une réponse. Les détails du fournisseur d'identité, de la récupération et de la protection contre l'énumération de comptes restent à définir.

### 5.2 Profils et sauvegardes

| Opération logique | Entrée principale | Résultat attendu | Autorité |
|---|---|---|---|
| Lister les profils | Session de compte | Jusqu'à trois profils autorisés et métadonnées minimales | Profils |
| Créer un profil | Nom et paramètres de présentation autorisés | Profil créé si la limite n'est pas atteinte | Profils |
| Renommer un profil | Profil, nouveau nom | Métadonnées mises à jour | Profils |
| Supprimer un profil | Profil et confirmation explicite | Suppression selon politique de récupération | Profils |
| Obtenir l'état de synchronisation | Profil et révision locale connue | Révision cloud courante et état de divergence | Sauvegardes |
| Télécharger une révision | Profil et révision autorisée | Données vérifiées ou refus motivé | Sauvegardes |
| Proposer une sauvegarde | Profil, révision de base, version de format, état et preuve d'intégrité | Révision acceptée, rejetée ou conflit déclaré | Sauvegardes |
| Lister les révisions récupérables | Profil | Historique autorisé et métadonnées | Sauvegardes |
| Restaurer une révision | Profil, révision choisie, confirmation | Nouvelle tête de révision issue de la restauration | Sauvegardes |

Une proposition de sauvegarde doit préciser sa révision parente. Si la tête cloud a changé depuis cette base, le service renvoie un conflit au lieu d'écraser la progression.

Les données de sauvegarde ne doivent être accessibles qu'au propriétaire autorisé du profil et aux mécanismes internes strictement nécessaires. Les clients ne peuvent pas demander les données de campagne d'un autre joueur via une session sociale.

### 5.3 Invitations, sessions et présence parallèle

| Opération logique | Entrée principale | Résultat attendu | Autorité |
|---|---|---|---|
| Créer une session sociale | Profil actif, visibilité, paramètres autorisés | Identifiant de session et code/invitation à durée limitée | Sessions |
| Envoyer une invitation | Session, destinataire ou canal autorisé | Invitation créée ou refus explicite | Sessions |
| Accepter/refuser | Invitation et décision du destinataire | Admission ou refus | Sessions |
| Rejoindre une session | Invitation/session, preuve d'identité et consentement | Admission avec permissions limitées | Sessions |
| Quitter une session | Session active | Retrait et mise à jour des participants | Sessions |
| Publier une présence | Session, avatar public autorisé, position sociale autorisée, séquence | Acceptation ou rejet | Présence |
| Recevoir les présences | Session et curseur/sequence | Instantané ou changements depuis le curseur | Présence |
| Envoyer une emote | Session, emote autorisée | Événement social éphémère | Présence |

**Liste blanche de données de présence à définir :** identifiant public de session, représentation/avatar choisi, position dans l'espace social, orientation si nécessaire, état de connexion et emote autorisée.

**Exclusion obligatoire :** quêtes, dialogues, drapeaux narratifs, état des PNJ, événements de campagne, rencontres, Pokémon, équipe, PC, inventaire, monnaie, récompenses et sauvegardes.

Les mises à jour de position doivent pouvoir être limitées en fréquence et validées. Les données sociales ont une durée de vie courte et ne sont pas une source de sauvegarde.

### 5.4 Échanges Pokémon

| Opération logique | Entrée principale | Résultat attendu | Autorité |
|---|---|---|---|
| Créer une proposition | Participants, profils, Pokémon proposés, conditions | Proposition en attente | Échange |
| Répondre à une proposition | Identifiant, acceptation/refus, choix autorisés | État mis à jour | Échange |
| Confirmer les termes | Version exacte de la proposition et confirmation de chaque partie | Prêt à validation ou annulation | Échange |
| Exécuter l'échange | Identifiant transactionnel et confirmations valides | Deux transferts validés ensemble ou aucun | Échange |
| Consulter le statut | Identifiant de transaction | État final ou état en cours | Échange |
| Annuler/expirer | Identifiant et autorisation selon état | Annulation si non engagé | Échange |

Règles obligatoires :
- Les deux joueurs confirment les termes exacts.
- Le service vérifie l'appartenance réelle, l'éligibilité et l'absence de verrou incompatible.
- Le transfert est atomique.
- Les demandes répétées ne dupliquent pas les transferts.
- Une transaction déjà engagée ne peut pas être annulée comme si elle n'avait jamais existé.
- Le client actualise les collections depuis l'état confirmé par le service.

Les règles détaillées d'éligibilité et d'échange devront être alignées sur les spécifications du jeu avant implémentation. Le cycle de vie transactionnel, les réservations, les confirmations versionnées, le commit atomique et la reprise sont approfondis dans [`POKEMON_TRADE_TRANSACTION_CONTRACT.md`](POKEMON_TRADE_TRANSACTION_CONTRACT.md). Ce contrat n'invente aucune règle d'éligibilité métier absente de P1.

### 5.5 Combats en ligne

| Opération logique | Entrée principale | Résultat attendu | Autorité |
|---|---|---|---|
| Créer un défi/match | Participants, format/règles proposés | Match en attente | Combat/session |
| Rejoindre un match | Invitation ou identifiant, profil autorisé | Participant admis ou refusé | Combat/session |
| Valider les équipes | Références d'équipe et contexte de règles | Validation ou motifs d'illégalité | Combat |
| Démarrer | Participants prêts et règles verrouillées | Session de combat initialisée | Combat |
| Soumettre une action | Match, tour/étape, action, identifiant d'opération | Action acceptée, refusée ou en attente | Combat |
| Obtenir l'état du match | Match et séquence connue | État et événements autorisés | Combat |
| Signaler une reconnexion/abandon | Match et preuve de participant | État de reprise ou décision selon règles | Combat |
| Finaliser | État résolu et contrôlé | Résultat faisant autorité | Combat |

Le futur contrat devra préciser :
- qui calcule l'état de combat et quelles données font autorité ;
- comment les délais et actions simultanées sont arbitrés ;
- comment l'aléatoire est produit et vérifié ;
- les règles de déconnexion, reconnexion, abandon et égalité ;
- quelles conséquences de combat peuvent modifier chaque profil ;
- quelles données de match sont conservées et pour quelle durée.

Aucun format de combat réseau ni modèle technique d'autorité n'est choisi ici.

## 6. Contrats d'événements temps réel

Les événements temps réel sont des notifications de changements, pas nécessairement des commandes. Ils doivent porter un identifiant d'événement, une séquence ou version, un type, un horodatage et une charge utile minimale.

Familles conceptuelles :
- session : créée, invitation reçue, participant admis, participant parti, session terminée ;
- présence : participant apparu/disparu, position mise à jour, emote ;
- combat : match prêt, tour/étape mis à jour, action reçue, résultat final ;
- échange : proposition reçue, confirmation, statut de transaction ;
- synchronisation : révision cloud modifiée, conflit détecté, transfert terminé.

Les clients doivent tolérer doublons, événements reçus dans le désordre, reconnexion et trous de séquence. En cas de doute, ils demandent un nouvel instantané ou un état autoritaire ; ils ne reconstruisent pas un résultat sensible à partir d'une suite incomplète d'événements.

Les événements de présence expirent. Les événements de transaction et résultats persistants doivent pouvoir être relus selon des droits et une politique de rétention à définir.

## 7. Codes d'état et erreurs conceptuels

Le contrat doit distinguer au minimum :

- **Succès confirmé** : l'effet métier est validé.
- **Accepté/en cours** : la demande est reçue mais pas encore finalisée.
- **Refus métier** : règle du jeu ou condition non satisfaite.
- **Non autorisé** : identité valide mais permission insuffisante.
- **Non authentifié** : session absente, expirée ou révoquée.
- **Conflit** : révision ou état de ressource différent de celui attendu.
- **Incompatible** : version client, contenu ou schéma non pris en charge.
- **Limité** : quota, cadence ou capacité temporairement atteinte.
- **Temporairement indisponible** : service ou réseau non disponible.
- **Erreur de validation** : données mal formées ou hors limites.

Une erreur ne doit pas révéler de secret, jeton, donnée privée d'un autre compte ou détail interne exploitable. Les messages destinés au joueur doivent être distincts des diagnostics techniques.

## 8. Délais, reprise et idempotence

- Chaque famille d'opérations doit définir un délai d'attente approprié.
- Le client ne doit pas conclure à l'échec métier uniquement parce qu'il n'a pas reçu la réponse.
- Pour une commande à effet, le client interroge son statut avec le même identifiant d'opération ou répète de manière idempotente.
- Les opérations non idempotentes doivent être protégées côté service par une clé de déduplication et un résultat mémorisé pendant une durée définie.
- Une reconnexion rétablit d'abord l'identité et l'état de session, puis récupère les séquences/instantanés manquants.
- Les opérations sensibles ne sont jamais rejouées aveuglément à partir d'une file locale sans vérifier leur état serveur.
- Les files hors ligne ne doivent pas contenir de commandes qui pourraient transférer, dépenser ou attribuer deux fois une ressource.

## 9. Autorisation et confidentialité par ressource

Le service vérifie à chaque opération :
- le compte authentifié ;
- l'appartenance ou le droit d'accès au profil ;
- le rôle dans la session (hôte, invité, participant) ;
- l'état courant de la ressource ;
- le consentement nécessaire ;
- la portée exacte des champs demandés.

L'identifiant d'un profil, d'un Pokémon, d'un match ou d'une session ne constitue jamais à lui seul une autorisation.

Les réponses de présence sont construites depuis une liste blanche sociale. Les réponses de sauvegarde, de collection et de profil privé ne sont jamais ajoutées à un message social par commodité.

## 10. Versionnement et compatibilité

Chaque contrat doit préciser :
- version majeure/mineure du schéma ;
- versions minimales/maximales de client compatibles ;
- version du contenu et des règles nécessaires ;
- champs obligatoires, optionnels et valeurs inconnues ;
- comportement en cas de champ inconnu ou de version non prise en charge ;
- procédure de dépréciation et durée de transition.

Une mise à jour du client ne doit pas rendre illisible une sauvegarde valide. Les migrations de données persistantes sont séparées du versionnement des messages réseau.

## 11. Observabilité et données de diagnostic

Les services doivent pouvoir corréler une opération entre requête, validation, traitement et résultat à l'aide d'identifiants techniques non secrets.

Les journaux ne doivent pas enregistrer :
- mots de passe, secrets, jetons d'accès ou de renouvellement ;
- contenu intégral de sauvegardes ;
- données privées de campagne non nécessaires au diagnostic ;
- informations personnelles superflues.

Les événements d'échange, de combat et de sauvegarde peuvent nécessiter des traces minimales de preuve et de support ; contenu, accès et rétention restent à définir.

## 12. Matrice de traçabilité

| Contrat | Exigences principalement couvertes | Document de référence |
|---|---|---|
| Identité/compte | NET-01, NET-02, NET-13, NET-15, NET-16 | Modèle comptes/profils/sauvegardes |
| Profils/sauvegardes | NET-02, NET-03, NET-04, NET-14 | Modèle comptes/profils/sauvegardes ; SAVE-01 à SAVE-05 |
| Sessions/présence | NET-07 à NET-12, NET-14, NET-15 | Architecture logique ; invariant Présence parallèle |
| Échanges | NET-05, NET-13, NET-14 | Architecture logique ; modèle comptes/profils/sauvegardes |
| Combats | NET-06, NET-13, NET-14, NET-16 | Architecture logique ; exigences de combat |
| Compatibilité/versionnement | NET-16, NFR-PLAT-04, NFR-MAINT-02 | Exigences non fonctionnelles et risques |

## 13. Questions ouvertes avant architecture technique cible

- Transport et protocoles adaptés à chaque famille de messages.
- Authentification, récupération, renouvellement et révocation.
- Déploiement et frontière réelle des services.
- Modèle de stockage des profils, révisions et transactions.
- Taille et fréquence des mises à jour de présence.
- Modèle d'autorité et synchronisation des combats.
- Politique de reconnexion et arbitrage des délais.
- Découverte et transport des sessions Wi-Fi locales Android.
- Faisabilité et intérêt du Bluetooth.
- Limites de débit, quotas, capacité, latence et coût.
- Rétention, export, suppression, confidentialité et obligations applicables.
- Compatibilité entre versions de clients et de contenu.

## 14. Conditions de validation et statut

Les contrats ont été confrontés à l'audit indépendant de faisabilité moteur/workflow, à l'audit multijoueur IA2 et à sa vérification croisée. Les compléments documentaires de cette confrontation sont ajoutés en section 15. Les scénarios concrets devront encore être revus avec les spécifications du jeu et les fichiers scénario/Pokédex fournis par le propriétaire.

**Ce document ne sélectionne aucune technologie et n'autorise aucun développement, prototype, test, déploiement ou import d'assets.** Il formalise les frontières logiques et les comportements attendus afin de permettre une comparaison technique ultérieure.


## 15. Précisions issues de l'audit multijoueur IA2

Cette section complète les contrats précédents. Elle formalise des contrôles et cycles de vie qui devront être traduits en spécifications techniques après arbitrage. Elle ne choisit aucun fournisseur, protocole, moteur ou stockage.

### 15.1 Contexte d'identité, d'installation et de session

Pour chaque opération, le contexte logique doit distinguer les éléments suivants, lorsqu'ils sont pertinents :

| Élément | Signification | Contrôle requis |
|---|---|---|
| Compte | Identité persistante commune aux clients Web et Android | Session authentifiée et compte actif |
| Profil | Partie individuelle parmi les trois profils maximum du compte | Propriété vérifiée côté service pour chaque lecture/écriture |
| Installation | Instance cliente enregistrée, révocable indépendamment du compte | Installation autorisée et non révoquée |
| Session d'authentification | Accès temporaire du client aux services | Expiration, renouvellement et révocation vérifiés |
| Session métier | Contexte temporaire de présence, invitation, échange, combat ou partie locale | Type, participants, rôle, état et permissions vérifiés |

Un identifiant opaque de profil, d'installation ou de session n'est jamais une preuve d'autorisation. Une session sociale ne confère pas de droit d'accès à la sauvegarde d'un participant. Les services contrôlent le contexte complet au moment de chaque opération sensible.

La révocation d'une installation retire ses accès futurs sans supprimer implicitement le compte ni les profils. Les règles de révocation des sessions actives et de reconnexion doivent être cohérentes entre Web et Android.

### 15.2 Création et suppression concurrentes de profils

La limite de trois profils est une règle métier du compte, pas une simple limite d'interface.

- Le service vérifie et applique la limite dans une opération atomique.
- Deux créations simultanées ne doivent jamais produire un quatrième profil.
- Le nom affiché est une donnée de présentation, pas une clé d'identité ni un mécanisme de contrôle d'unicité.
- Une réponse de création indique explicitement le succès, la limite atteinte ou un conflit à réessayer.
- Une répétition de la même commande de création avec le même identifiant d'opération ne crée pas un profil supplémentaire.
- La suppression doit suivre une procédure de confirmation, de récupération et de rétention qui reste à définir ; elle ne doit pas être confondue avec la révocation d'un appareil.

### 15.3 Synchronisation, révisions et bail d'écriture éventuel

Le modèle de synchronisation conserve une lignée de révisions : chaque proposition indique la révision parente connue, le format de sauvegarde, la version de contenu et une preuve d'intégrité. Le service compare cette base à la tête cloud courante.

| Situation | Comportement contractuel attendu |
|---|---|
| La révision parente correspond à la tête cloud | La proposition peut être validée après contrôles d'intégrité, de compatibilité et d'autorisation |
| La tête cloud a changé | Le service déclare un conflit et préserve les deux états utiles ; aucun écrasement silencieux |
| Le transfert est incomplet ou corrompu | La révision n'est pas promue comme nouvelle tête valide |
| Le format ou contenu n'est pas pris en charge | Refus explicite ou mise en quarantaine contrôlée ; préserver la dernière révision valide |
| La réponse est perdue après validation | Le client interroge le statut avec le même identifiant d'opération ; il ne soumet pas une nouvelle sauvegarde indépendante |
| Le client revient après une longue période hors ligne | Comparaison des lignées, puis stratégie de fusion ou choix explicite ; pas de « dernière écriture gagne » aveugle |

Un **bail d'écriture** peut être étudié pour limiter les écritures concurrentes sur un même profil, mais il reste une option non sélectionnée. Si cette option est retenue ultérieurement, son contrat devra définir :
- un propriétaire et un profil clairement ciblés ;
- une durée limitée, une expiration et un renouvellement ;
- le comportement en cas de perte réseau, de suspension ou de crash du client ;
- la récupération après expiration et la prise de contrôle concurrente ;
- le traitement de l'horloge et des appareils dont l'heure locale est incorrecte ;
- les règles de progression hors ligne pendant qu'un bail est détenu ailleurs.

Le bail ne remplace jamais les contrôles de parenté, de version, d'intégrité et de récupération. Il ne doit pas rendre irrécupérable une révision valide.

### 15.4 Machines d'état, répétition et reprise par famille d'opérations

Chaque opération durable doit avoir un cycle de vie explicite. Les noms ci-dessous sont des états conceptuels, à adapter au modèle technique futur.

| Famille | Cycle de vie conceptuel | Règle de reprise |
|---|---|---|
| Sauvegarde/synchronisation | préparée → transférée → vérifiée → acceptée comme révision → confirmée au client ; ou conflit/refus | Reprendre avec le même identifiant d'opération et vérifier le statut ; ne jamais promouvoir un transfert incomplet |
| Échange | proposition → réponse → termes figés → confirmations des deux parties → validation atomique → terminé ; ou refus/expiration/annulation avant engagement | Relire le statut transactionnel ; un échange engagé n'est pas annulé par une simple déconnexion |
| Combat | défi → participants admis → équipes/règles validées → prêt → en cours → résolu → résultat confirmé ; ou abandon/expiration | Rejoindre l'état autoritaire et la séquence connue ; ne pas recalculer localement un résultat final non confirmé |
| Invitation/présence | créée → envoyée → acceptée/refusée/expirée → participant présent → parti/session terminée | Les invitations expirées ne sont pas réactivées par une reconnexion ; reconstruire la présence depuis un instantané frais |
| Session locale | découverte → demande d'admission → admis → connecté → déconnecté/reconnexion possible → terminé | Revalider les participants et l'état de session ; ne pas faire confiance à un état local périmé |

Pour toute commande ayant un effet métier :
- l'identifiant d'opération reste stable pendant les tentatives de reprise ;
- le service conserve un résultat consultable suffisamment longtemps selon une durée à définir ;
- une répétition retourne l'état ou le résultat déjà enregistré ;
- un délai d'attente réseau ne prouve ni le succès ni l'échec ;
- le client ne présente pas une opération comme terminée avant confirmation faisant autorité.

Les événements temps réel peuvent être dupliqués ou arriver dans le désordre. Ils servent à informer ; ils ne remplacent pas la lecture d'un statut durable pour une sauvegarde, un échange ou un résultat de combat.

### 15.5 Contrat renforcé des échanges

Au moment de la validation finale, le service d'échange revérifie les deux comptes, les deux profils, les Pokémon concernés, leur propriété, leur disponibilité et les conditions de l'échange.

Le contrat devra distinguer :
1. la proposition modifiable ;
2. la version exacte des termes présentée à chaque partie ;
3. la confirmation explicite de chaque partie sur cette même version ;
4. l'éventuelle réservation temporaire des Pokémon concernés ;
5. l'expiration ou l'annulation avant engagement ;
6. le commit atomique des deux transferts ;
7. le statut durable et la récupération après déconnexion.

Une modification des termes après confirmation invalide les confirmations précédentes et exige une nouvelle validation des deux parties. Le résultat doit être « tout ou rien » : aucun joueur ne peut perdre son Pokémon sans que l'autre transfert correspondant soit validé. Les règles de réservation, les délais et les conditions d'éligibilité restent à préciser à partir des règles du jeu.

### 15.6 Contrat renforcé des combats en ligne

Deux modèles d'autorité restent ouverts et doivent être comparés :
- **résolution serveur** : le service exécute ou arbitre les actions et produit l'état faisant autorité ;
- **simulation déterministe vérifiable** : les clients exécutent une simulation versionnée, tandis qu'un service vérifie les entrées, la cohérence et le résultat selon des garanties à démontrer.

Dans les deux cas, un transport pair-à-pair ou une synchronisation de messages ne constitue pas en soi une autorité de résultat.

Le contrat détaillé devra définir :
- la version exacte des règles, données, équipes et contenus admis dans le match ;
- la validation des équipes et des actions côté autorité ;
- l'ordre des actions, délais, égalités et aléatoire ;
- la détection des messages répétés, périmés ou hors séquence ;
- les délais de reconnexion, abandons, déconnexions simultanées et reprise ;
- le résultat officiel et les seules conséquences autorisées sur chaque profil ;
- les journaux minimaux nécessaires à la résolution des litiges et leur rétention.

Les règles B1–B8, les mécaniques documentées et les éventuelles règles compétitives devront être traduites sans substitution silencieuse. Le choix du modèle d'autorité reste un arbitrage ouvert.

### 15.7 Présence parallèle : liste blanche et frontière de campagne

La présence doit être construite à partir d'une liste blanche explicite. Les champs candidats à autoriser sont :
- identifiant public temporaire du participant dans la session ;
- avatar ou représentation publique sélectionnée ;
- position dans l'espace social partagé ;
- orientation ou animation minimale si nécessaire au rendu ;
- emote issue d'une liste autorisée ;
- état de connexion et informations minimales de session.

Cette liste n'est pas encore un schéma final. Pour chaque champ, il faudra décider visibilité, fréquence, précision, validation, durée de vie et éventuelle persistance.

Sont exclus des messages et lectures de présence :
- quêtes, objectifs et progression narrative ;
- dialogues, drapeaux et choix d'histoire ;
- état, comportement et interactions des PNJ ;
- événements et déclencheurs de campagne ;
- rencontres et Pokémon visibles propres à une campagne ;
- équipe, PC, Pokémon détenus et inventaire ;
- monnaie, récompenses et progression ;
- données de sauvegarde et paramètres privés.

Une interaction de campagne déclenchée par un joueur est résolue dans le profil de ce joueur seulement. La présence d'un avatar ne déclenche pas l'événement de campagne correspondant chez l'autre participant. Les interactions sociales explicitement partagées restent limitées aux actions autorisées par la session.

Les données de position et d'animation sont éphémères : elles ne constituent ni une sauvegarde, ni un journal de progression. La fréquence de publication doit être limitée et les mises à jour périmées rejetées ou ignorées.

### 15.8 Hôte Android local et mode sans Internet

L'hôte d'une session locale peut coordonner la découverte, l'admission et le transport des participants, mais son appareil est considéré comme un client non fiable du point de vue des données persistantes.

Sans validation et mécanisme de confiance supplémentaire, l'hôte ne peut pas :
- authentifier un autre compte à sa place ;
- modifier la sauvegarde cloud d'un autre joueur ;
- valider un échange persistant ;
- imposer un résultat compétitif ;
- écrire dans la campagne d'un autre profil.

Les opérations disponibles sans Internet doivent être séparées des opérations nécessitant une autorité distante. La matrice suivante est une base de conception, pas une décision finale :

| Fonction | En session locale sans Internet | Condition |
|---|---|---|
| Découverte et présence des participants | Potentiellement disponible | Session locale authentifiée ou mécanisme local d'admission à définir ; données sociales seulement |
| Affichage des avatars et emotes | Potentiellement disponible | Liste blanche et état temporaire |
| Progression individuelle de campagne | Locale à chaque appareil | Chaque client conserve et écrit uniquement son propre profil |
| Échange persistant entre profils | Non autorisé par défaut | Attendre une autorité transactionnelle fiable et une synchronisation confirmée |
| Résultat compétitif officiel | Non autorisé par défaut | Autorité et validation du résultat requises |
| Sauvegarde cloud et synchronisation | Indisponible sans connexion au service | Mise en attente locale contrôlée, puis conflit traité à la reconnexion |

Le Wi-Fi local reste prioritaire à étudier. Bluetooth reste une option distincte et non garantie, notamment pour l'interopérabilité navigateur ↔ APK. Aucun transport local n'est choisi.

### 15.9 Confidentialité et cycle de vie des données

Les contrats opérationnels doivent couvrir explicitement :
- révocation d'une installation et fermeture de ses sessions ;
- visibilité du profil social, invitations et consentement ;
- blocage d'un utilisateur et effet sur invitations, présence et messages ;
- retrait d'une session et expiration des données de présence ;
- export d'un profil ou des données du compte ;
- suppression d'un profil et période éventuelle de récupération ;
- fermeture du compte et traitement des installations associées ;
- conservation des révisions de sauvegarde et des versions récupérables ;
- conservation minimale des journaux d'échange et de combat pour support, sécurité et contestation.

Aucune durée de conservation, règle juridique, région d'hébergement ou procédure de suppression définitive n'est fixée ici. Elles devront être définies selon les besoins du jeu, les obligations applicables et les capacités du fournisseur retenu.

Le blocage social doit empêcher les interactions futures selon une règle cohérente sur les sessions et invitations, sans donner accès aux données privées de la personne bloquée. L'export et la suppression doivent être authentifiés, confirmés et traçables, sans supprimer par erreur les données d'un autre profil.

### 15.10 Points de validation ultérieure

Avant toute implémentation, les spécifications détaillées devront permettre de vérifier au minimum :
- impossibilité de créer un quatrième profil avec deux requêtes concurrentes ;
- impossibilité d'écraser une révision cloud par une sauvegarde partielle ou divergente ;
- reprise après perte de réponse sans duplication d'opération ;
- échange atomique malgré déconnexion à chaque étape ;
- cohérence du résultat de combat après reconnexion ;
- absence de données de campagne dans les flux de présence ;
- impossibilité pour l'hôte local d'écrire dans la campagne d'un invité ;
- révocation d'une installation sans suppression involontaire du compte ;
- respect des règles de visibilité, blocage, export, suppression et rétention.

Ces points sont des critères futurs. Aucun test pratique n'est effectué ou autorisé par cette révision.

## 16. Statut après intégration de l'audit IA2

- Audit IA2 multijoueur : reçu et consulté.
- Vérification croisée IA2 : reçue et consultée.
- Réconciliation documentaire : publiée et intégrée dans les contrats ci-dessus.
- Modèle compte/profil/sauvegarde : conservé ; ses éléments déjà couverts ne sont pas réécrits inutilement.
- Identité, profils, synchronisation, échanges, combats, présence et sessions locales : contrats conceptuels précisés, non implémentés.
- Nakama est le backend de référence provisoire ; le schéma de stockage détaillé, les protocoles, le modèle d'autorité des combats et le transport local restent à préciser et à valider.
- Scénario/Pokédex régional : toujours en attente des fichiers du propriétaire.
- Architecture de référence provisoire GDevelop + Nakama + Battle Engine Adapter / candidat Showdown : documentée ; validation technique finale en attente.
- Développement, POC, tests pratiques, déploiement et import d'assets : non autorisés.

**Cette mise à jour est documentaire uniquement. Elle ne constitue ni une architecture technique finale ni une autorisation de développement.**


## 17. Déclinaison de la référence provisoire GDevelop + Nakama + Battle Engine Adapter

Les contrats des sections précédentes restent indépendants du fournisseur et du transport. La référence provisoire précise uniquement les rôles :
- GDevelop est le client Web prioritaire puis Android ; ses événements d'interface appellent des commandes métier sans devenir l'autorité des opérations sensibles.
- Nakama est le backend candidat pour identité, sessions, profils, stockage, social, matchmaking, présence et orchestration.
- Un Battle Engine Adapter encapsule le simulateur candidat Showdown. Il peut nécessiter une exécution isolée distincte ; son hébergement et son transport ne sont pas choisis.
- Les services Nakama ne doivent pas supposer que les dépendances Node.js de Showdown sont exécutables directement dans le runtime Nakama.
- Les échanges, sauvegardes et résultats de combats sont validés par les services propriétaires et protégés contre les doublons.
- Les contrats continuent de porter versions, identifiants de requête/opération, profil ciblé et révision attendue lorsque nécessaire.

Les flux et responsabilités sont détaillés dans `PROVISIONAL_TECHNICAL_ARCHITECTURE.md`.

## 18. Statut de la déclinaison technique

- Architecture technique de référence provisoire : documentée dans `PROVISIONAL_TECHNICAL_ARCHITECTURE.md`.
- GDevelop, Nakama et Showdown : aucun n'a été exécuté ou intégré dans le projet.
- Protocoles, hébergement, stockage détaillé et runtime de l'adaptateur Showdown : non sélectionnés.
- Scénario/Pokédex régional : toujours en attente.
- POC, développement, tests pratiques et déploiement : toujours non autorisés.


## 19. Complément sur le cycle de vie des données

Les contrats de requêtes et d'événements sont complétés par [`PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`](PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md), qui détaille la classification des données, la création et la promotion des révisions, les opérations atomiques, les limites hors ligne et la suppression/export. Les contrats restent indépendants du fournisseur et du transport.


## 20. Contrat interservices du moteur de combat

La revue indépendante IA2 a identifié que les contrats généraux client/service ne suffisent pas à décrire la frontière Nakama ↔ éventuel service Node.js de combat. Le complément conceptuel est détaillé dans [`BATTLE_SERVICE_INTERSERVICE_CONTRACT.md`](BATTLE_SERVICE_INTERSERVICE_CONTRACT.md).

Cette frontière doit distinguer l'identité et l'autorisation du participant, l'état temporaire du combat, la validation/résolution des commandes, et le commit durable du résultat. Elle exige des versions explicites, des séquences, des identifiants idempotents, une authentification service-à-service, une reprise après timeout et une protection contre les résultats tardifs ou rejoués.

Le runtime TypeScript Nakama ne peut pas héberger directement les dépendances Node.js de Showdown. Si Showdown est retenu, son environnement d'exécution doit être séparé. Un appel réseau synchrone à chaque tick Nakama n'est pas présumé acceptable.

La topologie, le transport, le propriétaire de l'état vivant et le modèle d'autorité restent ouverts. Aucun service n'est créé et aucun test n'est réalisé.

## 21. Matrice de lecture des responsabilités

La vue synthétique des propriétaires logiques, rôles client/service et interdictions par domaine est maintenant consignée dans `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md`.

Cette matrice complète les opérations et enveloppes décrites dans le présent document ; elle ne remplace pas les contrats détaillés. En cas de changement d'une responsabilité, mettre à jour ensemble la matrice de frontières, le catalogue d'opérations, la matrice des exigences et les règles de persistance concernées.

Aucun contrat API définitif ni test n'est créé par ce renvoi.

## 22. Traçabilité croisée exigences et persistance

La correspondance détaillée NET-01 à NET-16 / SAVE-01 à SAVE-05 vers les contrats et règles de persistance est consignée dans `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md`.

Les contrats sont des garanties métier attendues et ne présument pas qu'un fournisseur offre nativement une transaction physique. Les opérations sensibles doivent préserver le résultat métier atomique par les mécanismes adaptés au fournisseur qui sera éventuellement retenu.

Les points SAVE-02, SAVE-04, NET-06, NET-09/12 et NET-13/15 restent explicitement ouverts selon les décisions de contenu, d'autorité, de confidentialité et d'exploitation.

## 23. Référence au parcours de sauvegarde navigateur SAVE-04

Le parcours conceptuel de stockage local, export manuel, import contrôlé, restauration en branche et récupération après perte/effacement du stockage est détaillé dans `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §14.

Le contrat métier reste le suivant : un import ne remplace jamais directement une révision valide ; le profil cible est vérifié ; les conflits préservent les branches ; une opération durable est idempotente ; un fichier exporté ne constitue pas une autorisation ni une preuve de légitimité compétitive.

Les API navigateur, le format de fichier, le chiffrement, les quotas et les durées de rétention restent à choisir et à valider sur les cibles retenues.

## 24. Recommandation d'autorité pour les combats en ligne

Le document `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md` compare les modèles et recommande un serveur autoritaire pour tout combat en ligne officiel, compétitif ou produisant des récompenses persistantes.

Le client transmet uniquement des intentions. Une seule responsabilité Battle Authority valide l'ordre, la légalité, l'aléatoire, la résolution et le résultat. Dans la référence provisoire, Nakama peut gérer identité/admission/coordination ; si Showdown est retenu, un service Node.js séparé porte l'état vivant. Il ne doit pas exister deux maîtres de match.

Le domaine de profil reste l'unique propriétaire des conséquences durables et applique un résultat éligible une seule fois par result_id. Un résultat déclaré par un client est toujours non fiable. Les sessions locales Android hébergées par un joueur sont séparées et ne confèrent aucun droit sur les classements ou récompenses compétitives.

**Statut :** recommandation à arbitrer, pas décision finale du propriétaire ; aucune validation technique ou pratique.


## 25. Référence au contrat détaillé Battle Authority

Le contrat `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` précise les exigences annoncées aux §§15.6 et 20 : cycle de vie du match, autorité logique unique, admission gelée, séquences, idempotence, journal/reprise, RNG, filtrage des observations, versions, transport asynchrone et commit du résultat.

Lecture cohérente des décisions :
- le modèle serveur autoritaire est la recommandation documentaire actuelle pour les combats en ligne officiels, compétitifs ou récompensés ;
- cette recommandation n'est pas encore l'arbitrage final du propriétaire : les modèles alternatifs restent donc « non définitivement tranchés » dans le registre ;
- si Showdown est retenu, son runtime Node.js reste séparé du runtime TypeScript Nakama ; le contrat ne prétend pas que sa sérialisation/RNG sont compatibles tant que cela n'est pas démontré ;
- le domaine de profil demeure propriétaire des conséquences persistantes ; le Battle Authority ne modifie pas directement la campagne ;
- les sessions locales Android sont séparées et ne peuvent pas produire par défaut un résultat compétitif officiel.

Les politiques de délai, égalité, abandon, reconnexion, récompenses et rétention restent à arbitrer. Aucun appel réseau, protocole ou stockage n'est sélectionné par cette référence.

**Statut :** lien documentaire et clarification de statut uniquement ; aucun contrat API définitif ni test.


## 26. Contrat transversal — identité, autorisation objet et révocation

Le modèle de menaces `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` transforme les principes généraux de sécurité en règles de contrôle à appliquer aux opérations Compte, Profils et Synchronisation. Cette section reste un contrat logique : elle ne définit ni format de jeton, ni endpoint, ni schéma API, ni fournisseur.

### 26.1 Contexte d'autorisation attendu

Toute opération protégée doit être évaluée à partir d'un contexte de sécurité vérifié côté autorité, comprenant conceptuellement :
- identité de compte authentifiée, établie par le mécanisme de session et non acceptée depuis un champ libre du client ;
- état de validité/révocation de la session et de l'installation lorsque celle-ci est requise ;
- profil ciblé, si l'opération concerne un profil, avec vérification de son appartenance au compte ;
- type d'opération demandé et droits associés ;
- identifiant d'opération stable pour les mutations durables, et révision parente attendue lorsqu'une sauvegarde est concernée ;
- versions client, schéma et contenu ; toute opération sensible doit être soumise à une politique de compatibilité/version minimale définie côté service.

Le client peut transmettre un identifiant de profil ou d'installation comme sélecteur, mais cet identifiant n'accorde aucun droit. L'autorité doit vérifier la relation et le statut au moment de l'effet métier.

### 26.2 Règles minimales par famille d'opérations

| Famille | Contrôle obligatoire avant effet |
|---|---|
| Lecture/édition de profil | Session valide ; profil existant, actif et appartenant au compte authentifié ; droit correspondant à l'opération |
| Création de profil | Compte autorisé ; quota de trois profils actifs contrôlé atomiquement avec la création |
| Suppression de profil | Appartenance vérifiée ; cible immuable identifiée ; confirmation explicite et politique de récupération applicable |
| Liaison d'identité / installation | Preuve récente/renforcée du contrôle du compte ; confirmation indépendante lorsque disponible ; notification de sécurité ; association révocable et annulable tant qu'elle est en attente |
| Promotion de sauvegarde | Compte/profil/lignée autorisés ; parent attendu égal à la tête courante ; versions et intégrité validées ; idempotence |
| Export/import/restauration | Droit sur la source et la cible ; lignée et compatibilité contrôlées ; aucune substitution destructive implicite |
| Présence et notifications | Projection en liste blanche ; aucun droit d'accès aux données de campagne privées |

### 26.3 Révocation et opérations en cours

- La révocation prend effet au point durable où l'autorité de session/installation enregistre le nouvel état ou l'époque de révocation.
- Toute opération protégée qui n'a pas encore franchi son commit durable revérifie l'autorisation immédiatement avant l'effet irréversible ; si la révocation est déjà effective, l'opération est arrêtée avant cet effet.
- Une opération dont le commit durable précède la révocation reste commise et consultable ; elle n'est ni rejouée ni annulée implicitement.
- Pour une opération multi-domaines/saga, chaque étape durable vérifie l'époque d'autorisation. Après révocation, aucune nouvelle étape protégée ne peut commencer ; la reprise/compensation suit une procédure documentée sans restaurer le droit révoqué.
- Un cache client, une session sociale active ou un identifiant d'installation connu ne peut prolonger un droit révoqué.
- La révocation d'une installation ne supprime ni le compte ni les profils ; elle coupe son accès futur et déclenche le traitement des credentials locaux selon la politique retenue.
- Les fenêtres de propagation chiffrées, durées de session et comportements hors ligne restent des décisions techniques/propriétaire à arbitrer.

### 26.4 Réponses, confidentialité et observabilité

Les réponses publiques ne doivent pas révéler inutilement si un compte, un profil ou une installation appartenant à un tiers existe. Les erreurs destinées au client doivent distinguer les catégories utiles à l'expérience sans exposer les détails internes, les secrets ou les données d'un autre titulaire.

Les journaux et diagnostics doivent privilégier les identifiants de corrélation non secrets et les résultats d'autorisation minimaux. Ils ne doivent pas contenir de mots de passe, preuves de session, credentials de renouvellement, sauvegardes intégrales ou contenus privés sans nécessité approuvée. Les événements d'audit d'identité doivent au minimum tracer acteur/service, opération, décision, motif, corrélation et horodatage serveur, avec minimisation/pseudonymisation des identifiants. Leur intégrité, leur accès et leur rétention doivent être contrôlés ; les accès de support sont temporaires, limités à un dossier, motivés et révisables.

### 26.5 Portes de validation

Les tests SEC-ID-01 à SEC-ID-10 sont les preuves futures associées à ces règles. Ils restent non exécutés et exigent un GO pratique distinct. Le présent contrat ne choisit pas de mécanisme d'identité, de stockage, de transaction, de cryptographie ou de transport.


### 26.6 Liaison, anti-énumération et compatibilité des clients

- Les parcours publics de connexion, récupération, vérification et liaison appliquent une limitation de débit et des contrôles anti-abus ; les réponses observables ne doivent pas permettre d'énumérer les comptes par leur contenu, leurs codes publics ou leurs effets secondaires.
- La limitation de débit ne doit pas devenir un verrouillage permanent facile à déclencher contre le titulaire ; les seuils et mécanismes restent à définir et mesurer.
- La liaison/déliaison d'identité et l'ajout d'un nouvel appareil exigent une preuve récente du contrôle du compte, une confirmation adaptée, une notification de sécurité et une voie d'annulation/révocation.
- Les services définissent une version minimale compatible par opération sensible. Les clients obsolètes sont refusés pour les mutations incompatibles ; un parcours de mise à niveau ou de récupération sûr est proposé. Les seuils, calendriers et exceptions restent à arbitrer par le propriétaire.


## 27. Contrat client/services — demande de suppression et statut de traitement

Cette section raccorde les contrats généraux §§7–11, les parcours de confidentialité §15.9, l'autorisation §26 et le modèle détaillé `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md`. Elle décrit les obligations visibles par le client et les responsabilités des services, sans définir d'endpoint, de transport ou de schéma physique.

### 27.1 Familles de commandes distinctes

| Intention cliente | Autorité logique | Portée obligatoire | Effet interdit |
|---|---|---|---|
| Révoquer une installation | Compte/Identité | Une installation enregistrée appartenant au compte authentifié | Supprimer ou archiver implicitement un profil |
| Demander la suppression d'un profil | Profils | Un profil identifié et appartenant au compte authentifié | Étendre la suppression aux profils frères ou au compte |
| Demander la suppression du compte | Compte/Identité, orchestrée avec Profils et propriétaires de données | Compte authentifié et ensemble des ressources relevant de la politique de suppression du compte | Traiter la demande comme une simple déconnexion ou comme une suppression isolée d'un profil |
| Consulter le statut d'une suppression | Profils pour une suppression de profil ; Compte/Identité pour la portée compte | Opération initiée par le compte propriétaire ou accès interne expressément autorisé | Révéler l'existence, le contenu ou les exceptions d'un autre compte |

Le client transmet une intention et des sélecteurs. Il ne décide ni de la portée effective, ni de l'état d'autorisation, ni de la fin de suppression.

### 27.2 Enveloppe conceptuelle d'une demande

Toute demande sensible de suppression transporte conceptuellement :
- une version de contrat prise en charge ;
- un identifiant d'opération stable ;
- le type d'intention (révocation installation, suppression profil, suppression compte) ;
- la ressource cible, sans possibilité de liste implicite ou de joker ;
- la preuve d'authentification/session portée par le contexte sécurisé, jamais une identité déclarée librement dans la charge utile ;
- la confirmation explicite rattachée à la portée présentée au joueur ;
- une précondition d'état/version si nécessaire ;
- une corrélation non secrète.

Le service lie l'identifiant d'opération au type, au compte/ressource, à la portée confirmée et à une empreinte canonique de la demande. Même identifiant et même empreinte : retourner le résultat déjà connu. Même identifiant et charge différente : conflit, sans exécuter une deuxième opération.

Les éléments de confirmation ne doivent pas être réutilisables pour viser une autre ressource ou transformer une suppression de profil en suppression de compte.

### 27.3 Statut durable et présentation au joueur

Le résultat consultable expose conceptuellement les champs suivants, selon les droits du demandeur :
- identifiant d'opération et type de demande ;
- portée confirmée (installation, profil ou compte) ;
- état métier courant ;
- indication des accès ordinaires bloqués ou non ;
- indication de suppression logique terminée ou non ;
- présence d'un traitement différé ou d'une exception de rétention, sans exposer de détail interne sensible ;
- possibilité de reprise/consultation et motif public sûr si le traitement est bloqué ;
- corrélation et version de contrat.

États publics candidats :

| État | Signification pour le client | Présentation permise |
|---|---|---|
| `RECEIVED` | Demande authentifiée reçue, portée en validation. | « Demande reçue » ; ne pas annoncer que le profil est supprimé. |
| `ACCESS_BLOCKED` | Les accès et nouvelles mutations ordinaires sont bloqués par l'autorité. | « Accès au profil bloqué ; traitement en cours ». |
| `PROCESSING` | Les opérations en vol et dépendances sont réconciliées. | « Suppression en cours ». |
| `LOGICALLY_DELETED` | Suppression logique terminée selon la politique approuvée ; accès ordinaire impossible. | « Profil supprimé » avec précision qu'une purge de copies/sauvegardes peut rester différée si applicable. |
| `RETENTION_PENDING` | Une ou plusieurs catégories suivent une exception ou une rétention autorisée. | Indiquer qu'une conservation limitée subsiste, sans révéler les données ni les détails de sécurité. |
| `CLEANUP_PENDING` | Le profil n'est plus accessible ; la purge de catégories/objets reste à effectuer. | « Suppression logique effectuée ; nettoyage technique en attente ». |
| `COMPLETED` | Le traitement a atteint le terme défini par la politique applicable. | « Demande terminée selon la politique de conservation applicable » ; ne pas promettre l'effacement des appareils hors ligne ou exports déjà téléchargés. |
| `REJECTED` | Demande non autorisée, mal confirmée, invalide ou impossible selon une règle applicable. | Motif public minimal, sans divulgation de ressource tierce ou de détail interne. |
| `REQUIRES_REVIEW` | Une condition nécessite une décision ou un examen autorisé. | « Traitement suspendu ; une vérification est nécessaire ». |

Ces valeurs sont un vocabulaire de contrat candidat, pas des statuts API arrêtés. Leur regroupement, leur traduction et les transitions exactes devront être validés avant implémentation.

### 27.4 Règles de comportement du client

- Avant confirmation, présenter clairement le compte/profil ciblé et distinguer suppression de profil, suppression de compte et révocation d'installation.
- Ne jamais afficher un état terminal sur la seule base d'un clic, d'une fermeture d'écran, d'un timeout ou d'une réponse locale.
- Après perte de réponse, consulter le statut avec le même identifiant d'opération ; ne pas créer une nouvelle demande.
- Après reconnexion, réauthentifier le compte et revalider l'accès à l'opération avant de présenter son statut.
- Après `ACCESS_BLOCKED`, empêcher les mutations de campagne locales destinées à être synchronisées pour ce profil ; conserver les données locales uniquement selon la politique client décidée, sans les réinjecter.
- Ne pas proposer de restauration ou d'annulation si la politique de récupération n'a pas été approuvée et si le service ne l'autorise pas explicitement.
- Sur un appareil hors ligne ou révoqué, expliquer que l'effacement distant de sa copie locale ne peut pas être garanti ; à la reconnexion, ne pas réautoriser automatiquement la synchronisation d'une copie ancienne.
- Ne pas afficher les raisons internes de sécurité, les identifiants d'autres titulaires, le détail des exceptions ou les journaux techniques.

### 27.5 Responsabilités des services et coordination

1. **Compte/Identité** authentifie l'acteur, valide la preuve et la portée de compte si nécessaire, et empêche l'ouverture de nouvelles sessions après le fencing du compte.
2. **Profils** vérifie propriété, cible immuable, confirmation, état et quota ; enregistre la demande idempotente et l'état de cycle de vie.
3. **Profils** établit le fencing logique et publie un statut durable consultable.
4. **Chaque domaine propriétaire** vérifie l'état de suppression au point où sa mutation devient durable et retourne un résultat idempotent pour sa partie.
5. **Synchronisation/Sauvegarde** interdit les promotions tardives, inventorie les révisions/branches/candidates et rapporte l'état du nettoyage.
6. **Échange et Battle Authority** déterminent si une transaction/récompense a été commise avant le fencing ; aucun effet déjà commis n'est annulé implicitement.
7. **Sécurité/Exploitation** applique les politiques approuvées aux journaux, sauvegardes d'infrastructure et exceptions de rétention.
8. **Profils ou Compte/Identité**, selon la portée, agrège les statuts sans prétendre qu'une opération multi-domaines est atomique.

L'orchestrateur n'est pas propriétaire du contenu de chaque domaine et ne peut pas contourner ses contrôles. Un sous-traitement indisponible maintient une opération en état partiel/reprenable ; il ne restaure pas les droits de jeu.

### 27.6 Catégories d'erreurs et reprise

| Situation | Résultat contractuel | Reprise |
|---|---|---|
| Session absente, expirée ou révoquée | Refus non authentifié | Réauthentification, puis consultation de l'opération si autorisée |
| Cible inexistante ou non accessible | Réponse publique non révélatrice | Aucune recherche d'un autre profil par défaut |
| Confirmation absente ou portée différente | Demande non exécutée | Nouvelle confirmation explicite et nouvelle opération si nécessaire |
| Même clé, même demande | Statut existant retourné | Consultation sans second effet |
| Même clé, demande différente | Conflit | Ne pas exécuter ; nouvelle opération explicite après clarification |
| Timeout après réception | Résultat inconnu du client, pas échec métier | Consulter le statut avec la clé initiale |
| Domaine destinataire temporairement indisponible | Traitement partiel/reprenable, accès bloqué maintenu si fencing déjà effectif | Reprise idempotente par le propriétaire |
| Exception de rétention approuvée | Suppression logique possible avec traitement différé | Exposer uniquement le statut public minimal |
| Ancienne synchronisation après fencing | Rejet de la mutation/promote | Ne jamais réessayer avec une nouvelle clé pour contourner le refus |

### 27.7 Contrôles de contrat futurs

| ID candidat | Scénario | Résultat exigé |
|---|---|---|
| DEL-API-01 | Confusion entre révocation installation et suppression profil | Une révocation ne supprime aucune progression. |
| DEL-API-02 | Client change le profil cible après confirmation | La confirmation ne peut être réutilisée pour une autre cible. |
| DEL-API-03 | Réponse perdue après enregistrement de la demande | Le même identifiant retourne le même statut sans double effet. |
| DEL-API-04 | Client affiche « supprimé » sur timeout ou réponse `RECEIVED` | Le client n'annonce pas un état terminal prématuré. |
| DEL-API-05 | Un domaine est indisponible après fencing | Les accès restent bloqués ; l'opération demeure reprenable. |
| DEL-API-06 | Appareil hors ligne revient après suppression | Aucune ancienne mutation ne peut être synchronisée ou promue. |
| DEL-API-07 | Statut de suppression demandé par un compte tiers | Aucune donnée ni existence de la ressource n'est divulguée. |
| DEL-API-08 | Profil logiquement supprimé avec sauvegarde d'infrastructure conservée | Le client ne reçoit pas de fausse promesse d'effacement physique immédiat. |

Ces cas sont des critères documentaires futurs, non des tests exécutés. Ils complètent SEC-ID-11 à SEC-ID-17 et SAVE-06 à SAVE-12 sans les remplacer.

**Décisions toujours ouvertes :** API et transport, codes de statut définitifs, authentification renforcée, fenêtre de récupération, rétractation, durées de rétention, politique de purge, comportement exact des copies locales, exceptions juridiques et stratégie de restauration d'infrastructure.

**Statut :** contrat logique client/services enrichi ; non implémenté, non testé et non validé en pratique. Aucun choix technologique n'est fait.


## 28. Contrat de coordination synchronisation ↔ suppression ↔ restauration

Cette section complète §§15.3–15.4 et 27. Elle aligne le client avec la barrière du protocole `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md` §15, les états d'autorisation du profil §12 et le cycle de suppression.

### 28.1 Ordre obligatoire au retour réseau

Avant de reprendre un upload, une migration, un import ou une restauration :
1. réauthentifier le compte et vérifier l'installation ;
2. consulter avec le même identifiant le statut de toute opération antérieure dont le résultat est inconnu ;
3. vérifier l'état autoritaire et l'autorisation du profil ciblé ;
4. si le profil est actif, récupérer la tête cloud et comparer la base connue ;
5. seulement ensuite reprendre le flux autorisé, avec la même opération si son empreinte n'a pas changé.

Un client ne doit jamais envoyer une copie locale comme nouvelle candidate avant d'avoir vérifié que le profil reste autorisé à écrire. Un ancien jeton, curseur, événement ou identifiant d'opération ne remplace pas cette vérification.

### 28.2 Résultats contractuels en cas de suppression concurrente

| Course observée | Réponse métier attendue | Comportement client |
|---|---|---|
| Suppression fenced avant promotion | Refus de promotion, même si candidate reçue/stagée | Afficher que la synchronisation est bloquée par l'état du profil ; ne pas retenter avec une nouvelle clé |
| Promotion commitée avant fencing, réponse perdue | Statut initial consultable avec le même identifiant | Lire le résultat ; ne pas recréer l'upload |
| Restauration demandée après fencing | Refus d'écriture/réactivation | Ne pas proposer une reprise automatique de la branche |
| Migration préparée avant fencing, non promue | Candidate non promue, source préservée selon politique | Afficher une migration interrompue/refusée, sans annoncer une sauvegarde migrée |
| Appareil revient hors ligne après suppression | Statut de profil vérifié avant tout envoi | Ne pas synchroniser ni promouvoir la copie locale |
| Profil frère toujours actif | Opérations sur ce profil évaluées indépendamment | Ne pas bloquer les autres profils du compte par simple effet de portée |

### 28.3 Séparer les familles de statuts

Les statuts de sync (`ACCEPTED_PENDING`, `STAGED`, `PROMOTED`, `CONFLICT`, `REJECTED`, `UNKNOWN_OPERATION`) décrivent une opération de sauvegarde. Les états publics de suppression (§27.3) décrivent le cycle de vie de la ressource. Le client conserve les deux dimensions lorsqu'elles sont pertinentes.

En particulier :
- `STAGED` ne signifie pas « sauvegarde synchronisée » ;
- `PROMOTED` signifie que cette révision a été commitée, pas que le profil reste actif pour de futures écritures ;
- `UNKNOWN_OPERATION` exige une consultation/reprise avec la même identité, pas une mutation de remplacement ;
- un refus pour profil fenced ne doit pas être présenté comme un simple conflit de révision ;
- un état de suppression ne doit pas être traduit en preuve de purge physique.

### 28.4 Présentation et conservation locale

Si le profil n'autorise plus les écritures, le client :
- désactive les actions de synchronisation, restauration et import qui écriraient dans ce profil ;
- conserve ou efface la copie locale uniquement selon la politique produit/plateforme qui sera approuvée ;
- n'affiche pas une copie locale non synchronisée comme progression cloud disponible sur un autre appareil ;
- informe clairement que le service ne peut pas garantir l'effacement distant d'une copie sur un appareil hors ligne ;
- ne propose une récupération qu'au moyen d'un parcours distinct explicitement autorisé.

### 28.5 Vérifications futures client/services

| ID | Scénario | Résultat exigé |
|---|---|---|
| DEL-CLIENT-01 | Retour réseau avec upload inconnu et profil fenced | Consultation de l'ancien statut, puis aucune nouvelle promotion |
| DEL-CLIENT-02 | Profil actif, upload précédent commit avant fencing | Résultat initial retourné ; aucune duplication |
| DEL-CLIENT-03 | Restauration d'une branche locale après suppression | Refus de la restauration vers le profil supprimé |
| DEL-CLIENT-04 | Profil A supprimé, profil B actif | Aucune fuite de portée ; B reste utilisable |
| DEL-CLIENT-05 | Client affiche un statut sync et un statut suppression distincts | Aucune confusion entre candidate, commit, fencing et purge |

Ces cas sont des critères documentaires futurs. Ils ne sont ni exécutés ni planifiés dans un environnement à ce stade.

**Statut :** contrat de coordination client enrichi ; l'ordre physique entre fencing et commit, les statuts définitifs, les politiques de copies locales et les parcours de récupération restent à arbitrer en P4/DEC propriétaire.


## 29. Contrat client/services — export et import de sauvegarde

Cette section complète le catalogue général §5.2 et les parcours SAVE-04 de PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md §§14.1–14.12. Elle définit les opérations logiques et leurs propriétaires sans choisir d'API, de transport, de format de fichier ou de fournisseur.

### 29.1 Opérations logiques

| Opération logique | Exécution / entrée conceptuelle | Résultat attendu | Autorité |
|---|---|---|---|
| Préparer un export local | Profil local sélectionné, dernière copie locale valide, état de synchronisation connu | Fichier local cohérent et manifeste indiquant la révision et le caractère synchronisé/non synchronisé | Client, à partir de la copie locale valide |
| Demander un export cloud | Session authentifiée, profil ciblé et révision cloud autorisée | Snapshot cohérent de la révision confirmée, ou refus/conflit explicite | Profils pour l'accès ; Synchronisation/Sauvegarde pour la révision |
| Prévisualiser un import | Fichier choisi, lecture locale du manifeste et des limites | Aperçu non autoritaire : origine déclarée, profil/lignée, révision, versions, état annoncé et erreurs structurelles | Client pour la lecture ; aucune autorité d'écriture |
| Soumettre un import/restauration | Session authentifiée, operation_id, cible, empreinte du fichier, provenance déclarée, versions et révision cible attendue | Candidate acceptée, refusée ou conflit ; aucune promotion par simple réception | Synchronisation/Sauvegarde, avec contrôle de Profils et validation des domaines métier |
| Consulter le statut d'import | Même operation_id et cible | Statut/résultat durable de l'opération initiale | Synchronisation/Sauvegarde |
| Confirmer une restauration | Opération et aperçu exacts, cible active, confirmation explicite | Promotion d'une nouvelle révision dans la lignée autorisée, ou refus/conflit | Synchronisation/Sauvegarde après validation de Profils et des domaines métier |

Un export local peut être préparé hors connexion si une copie locale valide existe ; le client doit alors signaler les changements non synchronisés. Un export cloud ne peut être fourni qu'à partir d'une révision confirmée et autorisée. L'export ne confère aucun droit compétitif et n'est jamais une preuve d'identité ou de propriété.

### 29.2 Enveloppe et contrôles d'autorisation

Pour un import durable, l'enveloppe conceptuelle comprend au minimum :
- un identifiant d'opération stable et une empreinte canonique liée au contenu et à la cible ;
- le profil cible et la révision cloud attendue, si le service est joignable ;
- le manifeste/provenance déclarés par le fichier (identifiant d'export, profil/lignée source, révision, versions et état synchronisé annoncé) ;
- les informations de format, intégrité et compatibilité nécessaires à la validation.

Les identifiants présents dans le fichier sont des données déclaratives. Le compte acteur est dérivé de la session vérifiée ; Profils contrôle l'appartenance, l'état actif et le droit d'écriture sur la cible. La provenance ne remplace ni l'authentification ni l'autorisation.

Même identifiant d'opération avec même empreinte et même cible : retourner l'état/résultat déjà connu. Même identifiant avec contenu ou cible différents : refuser. Une réponse perdue impose la consultation du même identifiant ; le client ne crée pas une nouvelle opération de substitution.

### 29.3 Frontières et cycle d'import

1. Le client lit et prévisualise le fichier sans l'exécuter ni modifier la sauvegarde active.
2. Le joueur confirme le profil cible exact et l'opération proposée.
3. Le service vérifie session, installation si pertinente, propriété de la cible, état de cycle de vie, fencing et révision attendue.
4. Synchronisation/Sauvegarde reçoit une candidate distincte et vérifie intégrité, versions, compatibilité et idempotence.
5. Les domaines propriétaires valident sémantiquement leurs données (Pokémon/formes, attaques/capacités, objets, monnaie, équipe/PC, progression, quêtes, récompenses et événements).
6. La promotion ne peut intervenir qu'après validation métier et comparaison de la tête attendue au point d'effet durable. Une tête modifiée produit un conflit ; elle n'est pas écrasée.
7. La restauration confirmée crée une nouvelle révision traçable ; la révision antérieure reste récupérable selon la politique approuvée.

L'import vers un profil frère ou un autre compte est refusé par défaut. Une éventuelle duplication est un flux distinct soumis à approbation, avec nouvelle lignée ; elle ne doit pas être simulée par un import ordinaire. Aucune fusion générique des ressources couplées n'est autorisée.

Si le client est hors ligne, il peut uniquement préparer une candidate locale non confirmée selon les capacités de la plateforme. Avant toute promotion cloud, il doit réauthentifier, consulter le statut de l'opération, vérifier que la cible est active et autorisée, puis comparer la tête cloud. Un fichier provenant d'un profil supprimé/fencé ne réactive jamais ce profil.

### 29.4 Résultats et erreurs conceptuels

Le client distingue au minimum : fichier illisible/corrompu, format ou version incompatible, provenance non vérifiable, cible non autorisée, cible fenced/supprimée, validation métier refusée, conflit de révision, candidate en cours, candidate staged non promue, promotion confirmée et résultat d'opération inconnu. Les réponses ne révèlent pas l'existence ni les données d'un autre compte/profil.

Les statuts de transfert, validation métier, promotion et cycle de vie du profil restent distincts. STAGED n'est jamais présenté comme « import terminé » ; seul un résultat de promotion confirmé permet de l'annoncer.

### 29.5 Vérifications futures client/services

| ID | Scénario | Résultat exigé |
|---|---|---|
| SAVE-CLIENT-IMPORT-01 | Export local avec changements non synchronisés | Aperçu et manifeste affichent l'état local non synchronisé. |
| SAVE-CLIENT-IMPORT-02 | Import avec compte/profil source déclarés mais non autorisés | Les déclarations du fichier ne donnent aucun droit ; la cible est contrôlée par session et propriété. |
| SAVE-CLIENT-IMPORT-03 | Import vers profil frère ou compte tiers | Refus par défaut, aucune mutation de la cible. |
| SAVE-CLIENT-IMPORT-04 | Réponse perdue après staging ou promotion | Consultation du même operation_id, sans seconde mutation. |
| SAVE-CLIENT-IMPORT-05 | Cible fenced pendant la préparation | Promotion refusée ; le client n'annonce pas de restauration réussie. |
| SAVE-CLIENT-IMPORT-06 | Contenu structurellement valide mais métier invalide | Refus avant promotion par le domaine propriétaire. |
| SAVE-CLIENT-IMPORT-07 | Import hors ligne puis reconnexion | Réauthentification, statut, état de cible et tête cloud contrôlés avant promotion. |

Ces cas complètent SAVE-IMPORT-01 à 10, SYNC-01 à 12 et DEL-CLIENT-01 à 05. Ils sont documentaires et non exécutés. Aucun endpoint, code HTTP, schéma JSON, transport ou choix de stockage n'est défini.


### 29.6 Périmètre de données exportées et exclusion des secrets

L'export doit suivre une liste blanche de données appartenant au profil ciblé et strictement nécessaires à la reprise de sa campagne. Le fait qu'une donnée soit techniquement accessible au client ne suffit pas à l'inclure.

- Exclure les mots de passe, secrets d'authentification, jetons de session/renouvellement, clés privées, secrets d'installation et éléments permettant d'usurper une session ou une identité.
- Exclure les données d'autres profils, les données privées d'autres comptes, les secrets de service, les journaux internes non nécessaires et les métadonnées opérationnelles sans utilité de restauration.
- Ne pas inclure les états temporaires ou dérivés qui doivent être recalculés par leur domaine propriétaire, sauf justification métier documentée.
- Présenter avant export la portée fonctionnelle du fichier et les limites connues ; distinguer les données de campagne exportées des droits de compte, des droits compétitifs et des autorisations serveur qui ne sont jamais transférés par le fichier.
- Au moment de l'import, reconstruire les droits et l'identité depuis la session et les autorités serveur ; ne jamais importer une preuve d'autorisation depuis le contenu du fichier.

**Vérification future SAVE-CLIENT-IMPORT-08 :** un fichier d'export ne contient ni secret d'authentification, ni secret d'installation, ni donnée d'un profil frère ; l'import ne restaure aucun droit ou identité depuis le fichier. Cas documentaire uniquement, non exécuté.


## 30. Contrat client/services — opération de synchronisation au résultat inconnu

Cette section précise §§8 et 28 pour les mutations de sauvegarde multi-appareils. Elle ne choisit aucun endpoint, code HTTP ou transport.

### 30.1 Persistance de l'intention côté client

Avant le premier envoi d'une mutation durable, le client conserve une intention récupérable comprenant l'identifiant d'opération, l'empreinte canonique, le profil/la lignée, la révision parente, la candidate et l'état local de l'envoi. Cette intention reste liée à la même clé jusqu'à résultat terminal connu ou procédure de récupération explicitement résolue. Un redémarrage ou une reconnexion ne crée pas une nouvelle clé pour remplacer une opération incertaine.

### 30.2 Sémantique des réponses

| Résultat | Signification | Comportement client |
|---|---|---|
| PROMOTED, CONFLICT, REJECTED | Résultat terminal durable connu | Appliquer le parcours correspondant et conserver la trace. Une nouvelle mutation exige une nouvelle intention explicite. |
| UNKNOWN_OPERATION | Aucun résultat exploitable retrouvé ; issue réelle non prouvée | Ne conclure ni au succès ni à l'échec ; conserver clé, empreinte et candidate ; aucune nouvelle clé ou mutation de substitution. |
| STATUS_UNAVAILABLE | Source de statut non consultable | Réessayer la consultation lorsque disponible ; ne pas interpréter comme absence ou échec. |
| NOT_ACCEPTED | Le service prouve que la demande n'a jamais été acceptée durablement et qu'aucun effet n'a pu se produire | Reprise permise après revalidation de l'autorisation et de la tête ; preuve positive exigée. |

L'absence d'un enregistrement, une erreur de lecture, un timeout, une réplication non confirmée ou l'expiration d'une clé ne suffisent jamais à produire NOT_ACCEPTED. Si la période de déduplication est échue ou inconnue, le client bloque le rejeu automatique et passe par une récupération contrôlée.

### 30.3 Clé et empreinte immuables

La clé d'opération reste liée à une empreinte incluant au minimum la cible, la lignée, la révision parente attendue et le contenu/candidate. Toute modification de ces éléments constitue une nouvelle intention et ne peut réutiliser l'identifiant initial. Le résultat terminal de l'opération initiale reste consultable selon la politique de rétention à arbitrer.

### 30.4 Vérifications futures

Les scénarios SYNC-13 à SYNC-17 du protocole cloud sync sont les critères de conformité associés. Ils sont documentaires, non exécutés ; la durée de déduplication, la disponibilité de consultation après incident et la procédure de récupération restent à arbitrer (DEC-46/47).


## 31. Contrat client/services — flux d'événements et reprise par curseur

Cette section complète §§6, 8 et 15. Elle définit la sémantique attendue sans choisir de transport ni de format physique.

### 31.1 Identité et portée du curseur

Un curseur est lié au flux auquel il s'applique, au profil/session concerné, à son époque ou génération, et à la dernière séquence contiguë appliquée. Un numéro de séquence isolé n'est pas réutilisable entre flux, profils, lignées ou installations. Un curseur d'installation révoquée ou remplacée ne confère aucun droit et doit être revalidé après authentification.

### 31.2 Livraison et application

Les événements peuvent être dupliqués, retardés ou désordonnés. Le client déduplique par identifiant d'événement et n'avance le curseur que sur la séquence contiguë dont les effets ont été validés et rendus récupérables localement. Un événement en avance reste en attente jusqu'à résolution du trou. Le client ne traite jamais un événement comme preuve suffisante d'une mutation durable : il consulte le statut ou l'état du domaine propriétaire.

L'état local et le curseur correspondant forment un point de reprise logique. Si leur persistance ne peut être atomique, l'état doit devenir récupérable avant que le curseur ne soit avancé ; le rejeu après crash doit être idempotent. Un curseur ne peut jamais dépasser l'état local effectivement récupérable.

### 31.3 Instantané et checkpoint

Tout instantané utilisé pour réparer un trou ou reprendre après une longue absence doit être associé à une frontière explicite de séquence cohérente pour le même flux. Après installation de l'instantané et de son checkpoint, le client reprend avec les seuls événements postérieurs à cette frontière. Si le curseur est invalide, si l'époque a changé ou si l'historique manque, le service/client bascule vers un nouvel instantané cohérent plutôt que de sauter des séquences.

### 31.4 Critères de conformité

SYNC-18 à SYNC-24 du protocole cloud sync définissent les cas documentaires associés. La rétention des événements, l'identité physique des flux, le transport, le stockage local et les checkpoints restent des décisions P4 ; aucun comportement technique n'est réputé implémenté ou testé.


## 32. Contrat de résolution et restauration des branches

La sélection d'une branche conflictuelle ou d'une révision historique déclenche une nouvelle opération durable, distincte de la synchronisation initiale. Le client fournit une identité d'opération stable, la source choisie et la tête cloud de base qu'il a présentée au joueur. Le service construit une candidate distincte, préserve la source, et ne la promeut que comme nouvelle révision enfant de la tête courante si la comparaison conditionnelle au point de commit réussit.

Si la tête change pendant que le joueur examine ou confirme le choix, le service refuse ce commit comme conflit de résolution ; il ne rebase pas silencieusement la sélection et ne déplace pas la tête. Le client récupère l'état courant et sollicite une nouvelle décision explicite. Les répétitions réutilisent le même identifiant et la même empreinte ; une réponse perdue est résolue par consultation de cette opération. La résolution respecte les contrôles d'autorisation et de fencing de suppression. La source et la provenance restent conservées selon la politique de rétention.

SYNC-25 à SYNC-29 du protocole cloud sync définissent les critères documentaires associés. Aucun parcours UI, endpoint, mécanisme de stockage ou test n'est réputé implémenté.

## 33. Contrat client/services — compatibilité interversions et migration

Ce contrat complète §§10, 15, 28–32 et le protocole cloud sync §19. Il ne choisit ni endpoint, ni sérialisation, ni outil de migration, ni calendrier de support.

### 33.1 Informations et décision de compatibilité

Toute lecture/écriture de sauvegarde expose au contrôle, selon le périmètre concerné :
- version de schéma/format de sauvegarde ;
- versions et dépendances des paquets de contenu ;
- version des règles de jeu/progression ;
- build, plateforme et capacités déclarées du client ;
- versions source/cible et identité de transformation lorsqu'une migration est préparée.

Le service propriétaire évalue ces dimensions séparément. Une version numérique supérieure, un build récent ou une égalité de build ne constituent pas à eux seuls une preuve de compatibilité.

### 33.2 Résultats observables

Le client/service distingue au minimum :
- compatible sans migration ;
- migration disponible et prise en charge ;
- mise à niveau du client ou du contenu requise ;
- lecture seule sûre, uniquement si le client garantit l'absence de mutation ;
- incompatible ou nécessitant une récupération assistée ;
- migration échouée/interrompue, source préservée.

Le service refuse les mutations d'un ancien client lorsque son interprétation des données ou des règles n'est plus compatible. Il ne transforme pas ce refus en suppression de la copie locale et ne présente pas une copie locale incompatible comme synchronisée.

### 33.3 Données inconnues et validation métier

- Un client ne doit pas supprimer, ignorer en écriture, réinitialiser ou remplacer par défaut les champs ou références qu'il ne comprend pas.
- Une conservation opaque n'est admise que si le format et le parcours garantissent que les données restent intactes ; cette capacité est à démontrer.
- Les références de contenu absentes localement sont distinguées des références invalides. Le domaine propriétaire décide si un remplacement est autorisé et traçable.
- Une donnée inconnue qui peut affecter une règle, une propriété ou une conséquence métier bloque la mutation jusqu'à mise à niveau ou validation appropriée.

### 33.4 Migration et appareils hétérogènes

Une migration prépare une candidate séparée, identifie la source exacte, la cible et la transformation, conserve la source, valide les invariants métier et revalide la tête cloud, l'autorisation et le fencing au commit. Une migration partielle n'est jamais promue. Les répétitions utilisent la même intention et empreinte ; une transformation différente constitue une nouvelle opération autorisée.

Un ancien appareil reconnecté après une promotion consulte d'abord le statut de son opération, l'état du profil, la tête courante et les versions supportées. S'il ne peut pas lire/écrire sans risque, il doit se mettre à niveau ou suivre une récupération assistée. La lecture seule n'est proposée que si elle ne déclenche aucune migration, normalisation ou mutation. Deux migrations concurrentes depuis la même base sont départagées par la comparaison de tête au point de promotion ; la seconde ne peut pas écraser la première.

Un downgrade ou une migration inverse n'est pas présumé sûr. Une correction après migration promue crée une nouvelle révision enfant de la tête courante, sans réécrire l'historique.

### 33.5 Vérifications documentaires futures

| ID | Scénario | Résultat exigé |
|---|---|---|
| SAVE-CLIENT-VERSION-01 | Ancien client après migration cloud | Mise à niveau/lecture seule sûre ; aucune écriture incompatible. |
| SAVE-CLIENT-VERSION-02 | Champ ou référence inconnue | Préservation opaque démontrée ou mutation bloquée ; aucune valeur par défaut destructive. |
| SAVE-CLIENT-VERSION-03 | Paquet de contenu absent localement | Mise à niveau/téléchargement ou récupération ; aucune référence réputée invalide par défaut. |
| SAVE-CLIENT-VERSION-04 | Migration interrompue ou partielle | Source préservée, candidate non promue, reprise contrôlée. |
| SAVE-CLIENT-VERSION-05 | Deux clients migrent la même source | Promotion conditionnelle ; conflit explicite pour la candidate perdante. |
| SAVE-CLIENT-VERSION-06 | Tentative de downgrade après migration | Aucun recul de tête ; nouvelle révision corrective seulement si validée. |

Les scénarios complètent SYNC-30 à SYNC-38 et SAVE-IMPORT-08. Ils sont documentaires et non exécutés. DEC-48 reste ouverte ; aucune politique de compatibilité, durée de support, technologie ou preuve pratique n'est approuvée.

## 34. Contrat client/services — opérations durables inter-domaines

Cette section complète les §§3–4, 15, 27–33 et les contrats spécialisés d'échange et de combat. Elle définit les garanties observables sans imposer une topologie ou un protocole.

### 34.1 Déclaration de l'opération

Une opération traversant plusieurs domaines possède un identifiant stable, une empreinte canonique, un coordinateur nommé, la liste des effets attendus, le domaine propriétaire de chaque effet, les préconditions/version de base et le résultat global attendu. Chaque domaine valide ses propres autorisations et invariants au point où il produit son effet durable.

### 34.2 Statut et réponse au client

Le client distingue :
- NOT_ACCEPTED avec preuve que l'opération n'a produit aucun effet ;
- IN_PROGRESS / PREPARED, sans annoncer de réussite métier ;
- COMMITTED, uniquement après preuve durable de tous les effets requis ;
- REJECTED, avec preuve d'absence d'effet ou état de récupération explicitement décrit ;
- UNKNOWN_OPERATION ou STATUS_UNAVAILABLE, qui ne prouvent ni succès ni échec.

Une répétition conserve l'identifiant et l'empreinte. Une réponse perdue déclenche une consultation du même identifiant, jamais une nouvelle opération de substitution. Un identifiant associé à une empreinte différente est refusé.

### 34.3 Coordination et événements

Le coordinateur ne modifie pas directement les données d'un domaine participant. Les étapes préparées restent invisibles comme résultats métier terminaux. Chaque propriétaire rend son effet durable et consultable ; la reprise retrouve les étapes déjà commises et ne les réapplique pas. Le résultat global n'est confirmé qu'une fois tous les effets requis prouvés.

Un événement de domaine ne peut être publié qu'après la durabilité de l'effet qu'il décrit. La livraison peut être répétée, avec identifiant stable et déduplication durable chez le consommateur. Une notification ou projection ne remplace pas la consultation de l'état propriétaire.

Si une transaction commune est impossible, un protocole de coordination durable doit définir les étapes, les statuts, la reprise et les éventuelles compensations. Une compensation n'est valable que si le propriétaire de l'effet la déclare sûre, autorisée et idempotente ; sinon l'opération est isolée en récupération contrôlée et n'est pas présentée comme réussie.

### 34.4 Applications spécialisées

- Les échanges suivent exclusivement les garanties tout-ou-rien et de reprise de POKEMON_TRADE_TRANSACTION_CONTRACT.md.
- Les combats suivent le résultat scellé et le commit de récompense de BATTLE_AUTHORITY_DETAILED_CONTRACT.md.
- Pour une campagne, une mutation locale valide peut subsister sans promotion cloud ; le client indique alors clairement « non synchronisé ». Il n'annonce « synchronisé » qu'après confirmation durable de la tête cloud.
- La suppression/révocation est revalidée au point de chaque effet ; aucun événement ou étape retardée ne contourne le fencing.

### 34.5 Vérifications documentaires futures

SYNC-39 à SYNC-45 du protocole cloud sync §20 vérifient reprise après étape partielle, statuts divergents/inconnus, publication prématurée, doublons outbox, compensation non sûre, mutation locale non synchronisée et fencing entre étapes. Ces scénarios ne sont pas exécutés et ne sélectionnent aucune technologie.


## 35. Contrat client/services — reprise après restauration d'infrastructure

Après une restauration d'infrastructure, le client ne doit pas interpréter un statut d'opération, un accusé, un curseur ou une notification restaurés comme une preuve suffisante de l'état métier. Tant que la réconciliation n'est pas achevée, le service concerné expose un état de reprise/indisponibilité non mutatif et ne confirme aucune nouvelle opération protégée.

Le service propriétaire/coordinateur doit :
- identifier le périmètre et le contexte de restauration ;
- conserver l'identité stable et l'empreinte de chaque opération connue ;
- établir les effets attendus et leurs domaines propriétaires ;
- recueillir les preuves durables des effets, événements publiés/consommés et checkpoints/cursors ;
- reconstruire le statut global seulement après rapprochement suffisant ;
- isoler les états partiels, inconnus ou contradictoires ;
- maintenir les fences de suppression/révocation et empêcher le rejeu produisant un double effet.

Un événement ancien ou redélivré ne peut pas être présenté comme une opération nouvelle. Le client reçoit un résultat explicite : état réconcilié, reprise en cours/non mutative, ou résultat indéterminé nécessitant une récupération. Aucun succès, échec définitif ou rollback métier ne doit être annoncé sur la seule base d'un snapshot restauré.

Les règles spécialisées demeurent prioritaires pour les effets métier : Trade dans `POKEMON_TRADE_TRANSACTION_CONTRACT.md`, combat/récompenses dans `BATTLE_AUTHORITY_DETAILED_CONTRACT.md`, et restauration de branche de campagne dans le protocole cloud sync §18. Le client ne doit pas déclencher de seconde remise, de seconde récompense ni de recul de tête.

SYNC-46 à SYNC-56 du protocole §21 constituent les vérifications documentaires futures. Elles ne sont pas exécutées et ne définissent aucun code API, délai de reprise, RPO/RTO ou technologie.

## 36. Contrat de preuve pour la reprise et la réconciliation

Le service de reprise expose une conclusion fondée sur les attestations des domaines propriétaires, pas sur le seul statut de son coordinateur. Pour chaque effet, il distingue demande acceptée, préparation/réservation, commit métier, publication, consommation et notification.

Les résultats logiques sont :
- CONFIRMED_COMMITTED : tous les effets requis sont attestés ;
- CONFIRMED_NOT_APPLIED : tous les propriétaires attestent l'absence d'effet et de commit concurrent ; reprise seulement après revalidation ;
- PARTIAL : certains effets sont commis ; seuls les effets manquants peuvent être récupérés selon leur contrat ;
- INDETERMINATE : preuve absente, inaccessible, périmée ou non attribuable ; état non mutatif ;
- CONTRADICTORY : attestations incompatibles ; état isolé jusqu'à résolution autorisée.

Ces libellés sont conceptuels, pas des valeurs API définitives. Le client ne choisit pas la conclusion et ne force pas la reprise. Il reçoit un état explicite, sans promesse de succès/échec lorsque les preuves sont indéterminées. Autorités, critères et frontières Trade/Battle sont définis dans le protocole cloud sync §22. SYNC-57 à SYNC-64 restent documentaires ; aucun format de preuve ni délai de résolution n'est fixé.
