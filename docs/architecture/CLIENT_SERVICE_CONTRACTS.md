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

Les règles détaillées d'éligibilité et d'échange devront être alignées sur les spécifications du jeu avant implémentation.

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

Avant d'être validés, ces contrats devront être confrontés à l'audit indépendant de faisabilité moteur/workflow et à l'audit multijoueur IA2, lorsque le propriétaire aura explicitement autorisé ce dernier. Les scénarios concrets devront ensuite être revus avec les spécifications du jeu et les fichiers scénario/Pokédex fournis par le propriétaire.

**Ce document ne sélectionne aucune technologie et n'autorise aucun développement, prototype, test, déploiement ou import d'assets.** Il formalise les frontières logiques et les comportements attendus afin de permettre une comparaison technique ultérieure.
