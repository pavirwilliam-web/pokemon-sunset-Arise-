# Audit IA2 — faisabilité multijoueur et multiplateforme

Date : 21 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : audit documentaire indépendant ; **aucun service créé, aucun compte configuré, aucun prototype, aucun déploiement et aucun test réel**.  
Mission : analyser les capacités nécessaires aux comptes multiplateformes, profils, synchronisation cloud, échanges, combats en ligne, présence parallèle et sessions locales Android.

## 1. Résumé exécutif

L'exigence est techniquement abordable en combinant des clients Web/Android, un backend commun et des transports adaptés, mais **aucun moteur candidat ne fournit à lui seul le système multijoueur complet**. Il faut séparer identité, sauvegardes, opérations métier autoritaires, présence et transport réseau.

Conclusions principales :

1. **Compte commun Web/Android : faisabilité documentaire élevée.** Firebase Authentication et Supabase Auth proposent des SDK et des flux d'authentification utilisables depuis plusieurs plateformes. Le compte doit rester distinct des trois profils de campagne et des appareils.
2. **Synchronisation cloud : faisable, mais non résolue par une simple sauvegarde automatique.** Firestore propose une persistance hors ligne sur Web/Android, mais sa règle documentée de conflit pour plusieurs écritures du même document est « dernière écriture gagnante ». Firebase Realtime Database fournit présence et file d'écritures hors ligne ; ses transactions en attente ne sont pas conservées à travers un redémarrage. Supabase apporte PostgreSQL, Auth, RLS et Realtime, mais ne constitue pas à lui seul un mécanisme de synchronisation offline complet côté client. Une stratégie de versions, de conflits et de restauration reste à concevoir.
3. **Échanges Pokémon : backend autoritaire obligatoire.** Le transfert doit être une transaction atomique côté serveur/base de données, avec verrouillage ou contrôle de version, identifiant d'opération idempotent, double confirmation et journal d'audit. Une simple écriture client-client ou une mise à jour optimiste ne suffit pas.
4. **Combats en ligne : techniquement possibles sur Web et Android, architecture non démontrée.** WebRTC fournit des canaux de données pair-à-pair chiffrés, mais nécessite une signalisation et parfois des relais réseau. Un serveur autoritaire ou arbitre est préférable pour vérifier les équipes, règles, actions et résultats ; le choix entre simulation déterministe et autorité serveur reste ouvert.
5. **Présence parallèle : réalisable comme service social séparé.** Seuls les avatars, positions et états de présence explicitement autorisés sont partagés. Les campagnes, PNJ, dialogues, quêtes, rencontres, inventaires et sauvegardes restent isolés par profil. Cette séparation doit être imposée côté serveur et dans le modèle de données, pas seulement dans l'interface.
6. **Session locale Android : Wi-Fi prioritaire crédible.** Android propose Wi-Fi Direct, NSD/mDNS et Nearby Connections. Ces API exigent des permissions, une gestion des radios et des essais sur versions/appareils. Nearby Connections est une option Android native qui masque le choix Bluetooth/Wi-Fi, mais ne fournit pas une compatibilité navigateur équivalente.
7. **Bluetooth : option secondaire, pas une base multiplateforme.** Web Bluetooth est limité, expérimental/non Baseline et centré sur Bluetooth Low Energy ; il n'est pas disponible dans tous les navigateurs majeurs. Pour une session Android native, les permissions Bluetooth Android 12+ doivent être gérées. Ne pas promettre l'interopérabilité APK ↔ navigateur par Bluetooth.

**Orientation conditionnelle :** conserver une couche réseau indépendante du moteur. Pour les fonctions globales (compte, profils, cloud, échanges, combats en ligne et présence Internet), comparer un backend géré comme Supabase ou Firebase. Pour le local Android, évaluer Nearby Connections et Wi-Fi Direct dans une preuve de concept ultérieure. WebRTC est un candidat de transport Web, pas un backend complet. Aucun fournisseur ni protocole n'est sélectionné par cet audit.

## 2. Périmètre, méthode et niveau de preuve

### 2.1 Documents du projet examinés

- `docs/architecture/TECHNICAL_REQUIREMENTS_MATRIX.md` : exigences NET-01 à NET-16.
- `docs/architecture/LOGICAL_GAME_ARCHITECTURE.md` : modules MOD-14 à MOD-17, invariant « Présence parallèle », flux réseau et exigences de sécurité.
- `docs/architecture/ARCHITECTURE_PHASE_WORKPLAN.md` : contraintes de phase et scénarios de validation ultérieure.
- `docs/architecture/IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md` : comparaison antérieure des moteurs et workflow ; aucun moteur choisi.

Les exigences du propriétaire sont traitées comme des objectifs à satisfaire, non comme des fonctionnalités déjà réalisées.

### 2.2 Légende

- **Confirmé documentairement** : fonctionnalité décrite par la documentation officielle.
- **Partiel** : la fonction existe mais ne couvre qu'une partie du besoin ou requiert une conception complémentaire.
- **Non vérifié** : dépend d'un essai sur les clients, appareils, versions et conditions réels.
- **Absent / non fourni nativement** : la plateforme ou le service ne garantit pas cette fonction métier prête à l'emploi.
- **Risque** : dépendance, coût, sécurité, limites ou complexité qui peut changer la décision.

Aucun résultat de cette étude n'est un test exécuté sur Sunset Arise.

## 3. Identité, comptes, profils et appareils

### 3.1 Modèle à préserver

Trois identités distinctes sont nécessaires :

| Niveau | Rôle | Règle |
|---|---|---|
| Compte | Identité du joueur et authentification | Identique sur navigateur et APK |
| Profil de partie | Une campagne individuelle | Maximum de trois profils par compte ; sauvegarde et progression indépendantes |
| Appareil/session | Client connecté, navigateur ou installation Android | Plusieurs appareils peuvent accéder au même compte ; une session ne devient pas un profil |

Le plafond de trois profils est une règle métier de Sunset Arise. Aucun fournisseur d'authentification ne l'impose automatiquement : il faudra le faire respecter dans le backend, avec contrôle concurrent pour éviter la création d'un quatrième profil lors de deux demandes simultanées.

### 3.2 Capacités des solutions documentées

| Solution | Web | Android | Ce qu'elle apporte | Limites / vérifications |
|---|---|---|---|---|
| Supabase Auth | SDK JavaScript et flux Web documentés | SDK Android disponible dans l'écosystème Supabase | Identité JWT, sessions, refresh tokens, association à PostgreSQL | Politique de récupération, MFA, fournisseurs de connexion et gestion des appareils à définir ; vérifier les SDK et versions exactes retenues |
| Firebase Authentication | SDK Web documenté | SDK Android documenté | Identité Firebase commune et fournisseurs d'authentification ; liaison de plusieurs fournisseurs à un même utilisateur | Les règles de comptes, profils et appareils du jeu restent à développer |
| Authentification propriétaire | Possible avec service dédié | Possible avec service dédié | Contrôle complet des règles et migrations | Coût de développement, sécurité et maintenance beaucoup plus élevés |

Supabase décrit des sessions représentées par un JWT d'accès et un refresh token, avec plusieurs sessions/appareils possibles. Firebase documente la persistance de l'état d'authentification Web et la liaison de plusieurs fournisseurs à un même identifiant utilisateur. Ces éléments rendent crédible le compte commun, mais ne démontrent pas encore le parcours exact « inscription APK → connexion Web → récupération du même profil » pour notre jeu.

**Conclusion :** NET-01 est **confirmé au niveau des capacités des plateformes**, mais **à tester dans l'application**. NET-02 nécessite une modélisation et des règles backend propres au jeu.

### 3.3 Règles de sécurité minimales

- Le client ne choisit jamais librement le propriétaire d'un profil dans une requête ; le backend vérifie le lien compte-profil.
- Chaque profil a un identifiant opaque stable et une contrainte d'unicité liée au compte.
- Le nombre maximal de profils est vérifié dans une transaction serveur.
- Les jetons sont stockés selon les recommandations de la plateforme ; aucun secret administrateur ou clé privilégiée n'est embarqué dans le navigateur ou l'APK.
- Prévoir récupération de compte, révocation de session, appareils perdus, changement d'adresse e-mail et accès simultané.
- Les données d'autorisation ne doivent pas être déduites de champs modifiables par l'utilisateur.

## 4. Sauvegarde cloud et synchronisation multi-appareil

### 4.1 Firebase / Firestore / Realtime Database

**Firestore**
- La documentation officielle confirme une persistance hors ligne disponible sur Android et Web (sur les navigateurs documentés).
- Les lectures et écritures peuvent utiliser le cache local ; la synchronisation reprend au retour du réseau.
- Pour plusieurs modifications du même document, la règle documentée est **last write wins**.
- Cette stratégie peut convenir à des préférences ou à des données non critiques, mais elle ne suffit pas à protéger une campagne Pokémon contre l'écrasement d'une progression plus récente par un appareil ancien.

**Realtime Database**
- Fournit des mécanismes de présence et de nettoyage lors d'une déconnexion via `onDisconnect`.
- La persistance disque Android peut conserver le cache et la file d'écritures à travers un redémarrage.
- Attention : les transactions en attente ne sont pas persistées à travers un redémarrage ; elles ne peuvent donc pas être considérées comme des transferts métier garantis hors ligne.

### 4.2 Supabase / PostgreSQL / Realtime

- Supabase fournit PostgreSQL, Auth, Row Level Security (RLS), fonctions de base de données et Realtime.
- RLS peut limiter chaque lecture/écriture à l'utilisateur authentifié ; les tables exposées doivent être protégées et les privilèges configurés correctement.
- Realtime permet diffusion, présence et changements de données. La documentation recommande Broadcast pour les besoins de diffusion plus évolutifs.
- PostgreSQL offre des transactions et niveaux d'isolation adaptés à des opérations concurrentes.
- **Limite :** l'existence de PostgreSQL et de Realtime ne fournit pas automatiquement une synchronisation offline multi-appareil ni un mécanisme de résolution des conflits côté client. Cache local, journal des opérations, versions et reprise doivent être conçus.

### 4.3 Stratégie de synchronisation à spécifier

La synchronisation ne doit pas être « remplacer le cloud par le dernier fichier envoyé ». Chaque profil devrait au minimum avoir :

- un numéro de version monotone côté serveur ;
- un identifiant de schéma et de version de contenu ;
- une empreinte d'intégrité et une taille contrôlée ;
- une date serveur et un identifiant d'opération ;
- un état de synchronisation local : propre, modifications en attente, conflit, erreur ;
- une copie locale valide et une dernière version cloud validée ;
- une procédure de restauration qui ne détruit jamais la seule copie valide.

Les conflits doivent être traités selon la nature des données :
- préférences non critiques : fusion de champs si possible ;
- position de jeu et état de campagne : conflit explicite ou arbitrage fondé sur une version cohérente, jamais une fusion aveugle ;
- Pokémon, objets, monnaie et échanges : opérations métier journalisées, non fusionnées comme de simples champs ;
- quêtes et événements : transitions idempotentes, pour empêcher double validation ou perte d'événement.

Un format d'instantané versionné peut être associé à un journal d'opérations validées. L'autorité et la politique de résolution doivent être définies avant toute implémentation.

**Conclusion :** NET-03/04 sont **partiellement couverts par les services**, mais la garantie de cohérence et de non-perte est une responsabilité d'architecture applicative. Aucun fournisseur n'est validé à ce stade.

## 5. Échanges Pokémon en ligne

### 5.1 Niveau d'exigence

Un échange touche deux profils et deux inventaires de Pokémon. Il ne doit jamais aboutir à une duplication ou à une disparition en cas de déconnexion, de rejeu, de double clic, de requêtes concurrentes ou d'arrêt du service.

### 5.2 Flux transactionnel minimal

1. Le joueur A sélectionne un Pokémon et envoie une proposition avec un identifiant de requête unique.
2. Le backend vérifie l'identité, l'accès au profil, la propriété du Pokémon et son éligibilité ; il réserve temporairement l'opération.
3. Le joueur B reçoit les termes exacts et accepte explicitement.
4. Le serveur revérifie les deux profils et les deux Pokémon dans l'état courant.
5. Une transaction atomique retire le Pokémon de A et l'ajoute à B, puis retire celui de B et l'ajoute à A (ou applique la variante d'échange prévue).
6. La transaction enregistre un identifiant d'opération unique, les versions avant/après et un résultat traçable.
7. Les deux clients ne présentent l'échange comme terminé qu'après confirmation durable du serveur.

Si l'opération échoue avant le commit, aucun côté ne perd son Pokémon. Si le client perd la connexion après le commit, la reprise retrouve le résultat par l'identifiant d'opération ; elle ne rejoue pas le transfert.

### 5.3 Faisabilité et risques

- PostgreSQL permet d'encadrer plusieurs modifications dans une transaction et propose des niveaux d'isolation ; les conflits de sérialisation peuvent exiger de réessayer l'opération entière.
- Supabase Database Functions peuvent héberger une logique transactionnelle côté base, avec contrôles d'accès et validation.
- Firebase peut gérer identité, règles et données temps réel, mais une opération d'échange à deux profils doit être explicitement modélisée dans une transaction ou un service backend fiable ; ne pas répartir le transfert en écritures client indépendantes.
- WebRTC n'est pas une autorité de transaction : il peut transporter des messages, pas garantir la propriété des Pokémon.

**Statut :** faisable avec backend autoritaire ; **non fourni prêt à l'emploi**. L'algorithme de transfert, les règles d'éligibilité, l'annulation, les délais de réservation et les journaux restent à concevoir.

## 6. Combats en ligne

### 6.1 Transport

WebRTC DataChannel permet d'échanger des données arbitraires entre navigateurs/appareils et chiffre les données via DTLS. Il est documenté pour des échanges temps réel, dont les données de jeu.

Mais WebRTC n'est pas une solution « sans serveur » complète :
- un canal de signalisation est nécessaire pour découvrir les pairs et échanger les paramètres de connexion ;
- des serveurs STUN/TURN peuvent être nécessaires selon les réseaux et NAT ;
- la connexion pair-à-pair ne valide pas la légalité des actions ni le résultat d'un combat ;
- une connexion directe peut exposer des informations réseau des participants et doit être évaluée au regard de la confidentialité.

Un transport WebSocket vers un serveur peut être plus simple à contrôler et à journaliser, au prix d'un trafic et d'une charge serveur centralisés. Les deux approches doivent être comparées sur un prototype autorisé, pas présumées interchangeables.

### 6.2 Autorité et cohérence du combat

Pour respecter B1–B8, le backend ou l'autorité de session doit vérifier :
- les identifiants et l'accès aux profils ;
- les équipes et données Pokémon chargées ;
- les règles de combat, format simple/double et paramètres ;
- les commandes autorisées à chaque tour ;
- les délais, abandons, déconnexions et reconnexions ;
- le résultat final et les conséquences appliquées aux profils.

Deux familles d'architecture restent ouvertes :
1. **Serveur autoritaire** : le serveur exécute ou arbitre les tours et publie les résultats validés. Plus sûr pour l'intégrité, mais demande d'héberger le moteur de combat et ses données côté serveur.
2. **Simulation déterministe vérifiable** : les clients exécutent la même logique à partir d'un état initial et d'une séquence d'actions/seed ; un serveur conserve l'état et vérifie ou arbitre. Réduit certains calculs serveur, mais exige déterminisme strict, versionnement identique et mécanismes anti-triche.

Un simple échange de messages entre deux clients ne suffit pas pour les combats classés ou ayant des conséquences persistantes.

**Statut :** transport Web confirmé documentairement ; compatibilité réelle Web/Android, latence, reconnexion et architecture d'autorité **à tester**. La logique B1–B8 en ligne n'est pas démontrée.

## 7. Présence parallèle dans le monde

### 7.1 Architecture recommandée au niveau conceptuel

La présence doit être un canal social séparé du domaine de campagne :
- serveur de session : invitation, adhésion, sortie, visibilité et droits ;
- canal temps réel : identifiant de session, avatar, position, orientation, état d'animation minimal, heartbeat ;
- client : rendu de l'avatar distant comme entité de présentation, sans l'insérer dans le registre des entités de campagne ;
- couche de règles : toute interaction avec un PNJ, objet, porte, déclencheur, quête ou événement est résolue dans le contexte du profil local qui agit.

La présence peut être transitoire et éphémère ; elle ne doit pas écrire l'état narratif dans la sauvegarde d'un autre joueur.

### 7.2 Invariant de sécurité

Les données suivantes sont privées à chaque profil et ne doivent pas être partagées par défaut :
- scénario, flags et progression ;
- quêtes, objectifs, dialogues et choix ;
- état des PNJ et événements réalisés ;
- rencontres et apparitions sauvages ;
- Pokémon, équipe, PC, inventaire, monnaie et récompenses ;
- position de progression et sauvegarde de campagne.

Seules les données explicitement autorisées (présence, avatar, emotes, invitation, défi accepté, transaction d'échange) sont partagées.

L'isolation doit être appliquée au niveau des API et des règles d'accès : une session sociale ne doit pas donner au visiteur le droit de lire ou modifier la sauvegarde de l'hôte. Les identifiants de session ne doivent pas être assimilés à des droits d'accès aux profils.

### 7.3 Capacités des solutions

- Supabase Realtime propose Presence et Broadcast ; les canaux privés et politiques d'autorisation sont à configurer.
- Firebase Realtime Database propose des primitives de présence et de déconnexion ; les règles de sécurité serveur contrôlent les accès.
- WebRTC peut transporter la position et les messages entre pairs, mais un service de session/signaling reste nécessaire.
- Aucun de ces produits n'implémente l'invariant métier « campagne individuelle malgré présence commune » automatiquement. Le modèle de données et les tests d'isolation sont propres au jeu.

**Statut :** primitives de présence confirmées ; conformité à l'invariant du projet **à concevoir et tester**.

## 8. Sessions locales Android — Wi-Fi prioritaire

### 8.1 Options natives

| Technologie | Découverte / connexion | Points forts | Contraintes |
|---|---|---|---|
| Android NSD (DNS-SD/mDNS) | Découvre et annonce les services sur un LAN existant | Adapté à la découverte d'un hôte sur le même réseau Wi-Fi | Ne crée pas à lui seul le réseau ni le transport ; permissions et restrictions LAN à gérer |
| Wi-Fi Direct | Connexion P2P entre appareils sans point d'accès ni réseau Wi-Fi existant | WPA2, découverte de services et sélection d'un groupe propriétaire documentées | Dépend du matériel, de la version Android, de l'expérience de permission et du cycle de vie réseau |
| Google Nearby Connections | Découverte, connexion et échange de données hors ligne via Bluetooth/BLE/Wi-Fi | API haut niveau ; peut choisir les technologies sous-jacentes ; cas d'usage jeu local documenté | API Android/Google Play services, permissions/radios et disponibilité sur appareils à vérifier ; pas d'équivalent navigateur général |

### 8.2 Android 16 et accès réseau local

La documentation Android 16 décrit un déploiement progressif de protections du réseau local. Les accès TCP/UDP, multicast, mDNS et NSD peuvent être concernés par une permission d'accès au réseau local ; l'état exact de déploiement et les exigences de manifeste devront être vérifiés au moment de la cible SDK et du lancement. Les WebViews héritent de l'état de permission de l'application hôte.

La documentation Nearby Connections annonce aussi un changement de comportement en 2026 : l'API ne doit plus activer automatiquement les radios Wi-Fi/Bluetooth. L'application doit informer l'utilisateur et lui demander d'activer les radios nécessaires.

### 8.3 Recommandation d'étude

Pour Android natif, comparer :
- Nearby Connections comme première piste d'ergonomie et d'abstraction ;
- Wi-Fi Direct si le contrôle de la topologie P2P et du réseau est nécessaire ;
- NSD + sockets/WebSocket sur un réseau Wi-Fi existant si les appareils sont déjà connectés au même routeur.

Il faut mesurer découverte, appairage/acceptation, stabilité, reconnexion, latence, consommation, versions Android, diversité de constructeurs et refus de permission. Aucun essai n'a été réalisé.

**Statut :** capacités Android documentées ; intégration dans un APK Sunset Arise **non vérifiée**.

## 9. Bluetooth — option distincte

### 9.1 Android natif

Pour les applications ciblant Android 12 ou supérieur, la documentation Android distingue les permissions `BLUETOOTH_SCAN`, `BLUETOOTH_ADVERTISE` et `BLUETOOTH_CONNECT` selon les fonctions réellement utilisées. Il faut aussi traiter les permissions historiques selon le niveau SDK et vérifier si les résultats de scan sont utilisés pour dériver une localisation.

Nearby Connections peut utiliser Bluetooth/BLE en combinaison avec Wi-Fi ; cela ne signifie pas que l'application peut ignorer les demandes de permission ou les radios désactivées.

### 9.2 Navigateur

Web Bluetooth est classé « Limited availability » par MDN, non Baseline, expérimental et limité aux contextes sécurisés HTTPS. Il vise Bluetooth Low Energy et n'est pas disponible dans certains navigateurs largement utilisés. Il ne constitue donc pas un socle fiable pour la session locale APK ↔ navigateur.

WebRTC est généralement plus prometteur pour le transport de données dans les navigateurs, mais ce n'est pas du Bluetooth : il nécessite signalisation et connectivité IP.

**Conclusion :** garder Bluetooth comme option secondaire pour deux clients Android natifs, à évaluer avec Nearby Connections ou une intégration native. Ne pas en faire une exigence de compatibilité Web. Le Wi-Fi reste la voie prioritaire.

## 10. Backend et responsabilités à comparer

| Capacité | Supabase | Firebase | Développement spécifique |
|---|---|---|---|
| Authentification | Auth/JWT/sessions | Firebase Authentication | Contrôle total, charge élevée |
| Données persistantes | PostgreSQL relationnel | Firestore / Realtime Database | Choix libre, exploitation à gérer |
| Contrôle d'accès | RLS PostgreSQL, fonctions | Security Rules | À implémenter et auditer |
| Présence/diffusion | Realtime Presence/Broadcast | Realtime Database presence ; autres services selon besoin | WebSocket/serveur temps réel |
| Transactions métier | Transactions SQL / fonctions DB | Transactions et écritures atomiques selon produit | Code backend dédié |
| Offline | Cache et synchronisation à concevoir côté client | Fonctionnalités hors ligne documentées, avec limites de conflit/transaction | Contrôle complet, complexité élevée |
| Échanges sécurisés | Fonction transactionnelle serveur possible | Cloud Functions/transactions à concevoir | Service métier dédié |
| Combats | Transport temps réel et logique serveur à construire | Transport temps réel et logique serveur à construire | Contrôle complet, exploitation élevée |
| Sessions Android locales | Hors du rôle principal de Supabase | Nearby Connections reste une API Android séparée | Module natif Android |

**Supabase — forces :** PostgreSQL relationnel, contraintes, transactions, RLS, fonctions SQL, Auth et Realtime réunis dans une même plateforme. Particulièrement pertinent à évaluer pour les échanges atomiques et l'isolation compte/profil.

**Supabase — risques :** la sécurité dépend de politiques RLS et de privilèges corrects ; les clés secrètes/service role doivent rester côté serveur. Realtime ne remplace pas un moteur de jeu autoritaire ni un système complet de synchronisation offline. Les coûts, régions, quotas et limites du plan devront être étudiés avec le pays et la charge réels.

**Firebase — forces :** SDK Web/Android, Auth, règles serveur, Firestore offline, Realtime Database presence et synchronisation. Intégration intéressante pour accélérer l'identité, la présence et les fonctions de synchronisation de base.

**Firebase — risques :** Firestore last-write-wins peut être inadapté à une sauvegarde de campagne sans contrôle de version ; les transactions RTDB en attente ne survivent pas au redémarrage ; le modèle NoSQL et les règles peuvent devenir complexes pour les opérations relationnelles entre deux profils. Coûts d'opérations, trafic, stockage et quotas à modéliser.

**Développement spécifique :** à réserver aux fonctions qui ne peuvent pas être exprimées de façon sûre avec les services retenus (arbitre de combat, orchestrateur de transaction, passerelle WebRTC, logique de présence). Construire tout le backend from scratch augmente fortement la charge de sécurité et d'exploitation.

Aucun tarif n'est comparé ici : les plans, quotas et prix changent et doivent être calculés après définition du nombre de joueurs simultanés, du trafic, du stockage et des régions.

## 11. Matrice de conformité NET-01 à NET-16

| ID | Besoin | Résultat de l'audit | Statut | Travail restant |
|---|---|---|---|---|
| NET-01 | Compte commun APK/Web | Auth multiplateforme documentée | Confirmé documentairement / à tester | Parcours croisé et récupération |
| NET-02 | Maximum trois profils distincts | Règle applicative, pas limite fournisseur | À concevoir | Contrainte transactionnelle compte-profil |
| NET-03 | Progression multi-appareil | Services de données et synchronisation disponibles | Partiel | Modèle de version et résolution de conflit |
| NET-04 | Pas de perte lors de sync | Pas garanti par simple last-write-wins ou file offline | À concevoir | Copies valides, journal, reprise et tests de panne |
| NET-05 | Échange atomique | Transactions DB possibles | Partiel | Transaction métier serveur, idempotence, audit |
| NET-06 | Combat en ligne Web/Android | Transport et services temps réel disponibles | À tester | Autorité, règles B1–B8, latence et reconnexion |
| NET-07 | Session locale Android | Wi-Fi Direct / Nearby / NSD documentés | À tester | Compatibilité appareils, permissions, stabilité |
| NET-08 | Bluetooth optionnel | API Android disponible ; Web Bluetooth limité | Partiel | Décider si Android natif seulement |
| NET-09 | Avatars visibles en session | Primitives Presence / WebRTC | Partiel | Modèle de session et réplication |
| NET-10 | Campagnes isolées | RLS/règles et profils séparés possibles | À concevoir | Tests d'isolation par profil |
| NET-11 | Interactions privées | Pas automatique dans les services | À concevoir | Résolution locale et API cloisonnées |
| NET-12 | Interactions sociales explicites | Presence, invitations et transactions possibles | Partiel | Consentement et liste blanche d'actions |
| NET-13 | Sécurité | Auth, RLS/règles, transactions et chiffrement disponibles | Partiel | Modèle de menace, audit et tests d'abus |
| NET-14 | Déconnexion/reprise | Présence et offline partiels | Partiel | Machine d'état et reprise transactionnelle |
| NET-15 | Confidentialité | Contrôle de session et politiques d'accès possibles | À concevoir | Visibilité, consentement, rétention, blocage |
| NET-16 | Interfaces communes Web/APK | APIs communes et SDK multiplateformes disponibles | À concevoir | Contrats indépendants du moteur et tests croisés |

## 12. Critères d'acceptation et tests futurs

Ces scénarios sont proposés pour une phase ultérieure, après choix d'une architecture candidate et autorisation explicite. **Ils n'ont pas été exécutés.**

### Identité et profils
- Créer un compte depuis Android puis se connecter sur Web avec la même identité ; refaire le parcours dans l'autre sens.
- Créer trois profils ; refuser proprement le quatrième, y compris en cas de demandes simultanées.
- Se connecter depuis deux appareils ; révoquer un appareil sans supprimer le compte ou les profils.

### Sauvegarde et synchronisation
- Modifier un profil hors ligne, le reconnecter et synchroniser.
- Faire modifier le même profil depuis deux appareils ; vérifier détection et traitement du conflit.
- Couper le réseau pendant l'envoi, redémarrer l'application, reprendre et vérifier qu'aucune version valide n'est perdue.
- Corrompre volontairement une copie de test et vérifier restauration depuis la dernière copie valide.
- Vérifier versionnement/migration de sauvegarde et idempotence des événements de progression.

### Échanges
- Échanger deux Pokémon et vérifier propriété unique après validation.
- Couper la connexion avant confirmation, pendant la transaction et après commit avant réception de l'accusé.
- Rejouer le même identifiant d'opération et vérifier qu'aucun second transfert n'a lieu.
- Simuler deux opérations concurrentes sur le même Pokémon.

### Combats
- Combat simple et double entre Web et Android ; comparer les résultats avec les règles B1–B8.
- Tester latence, messages perdus, abandon, reconnexion, délai d'action et fermeture de l'application.
- Modifier un client de test pour envoyer une action ou un résultat illégal et vérifier le rejet serveur.

### Présence parallèle
- Deux profils entrent dans une session et voient leurs avatars.
- Le joueur A interagit avec un PNJ/objet/quête ; vérifier que le profil B n'a aucun changement narratif ou de sauvegarde.
- Répéter dans l'autre sens, quitter/rejoindre et vérifier la cohérence.
- Vérifier qu'un visiteur ne peut pas lire la sauvegarde, l'inventaire ou les Pokémon de l'hôte via les API.

### Local Android
- Tester Nearby Connections, Wi-Fi Direct et réseau Wi-Fi existant sur plusieurs appareils et versions Android.
- Refuser/révoquer les permissions, désactiver Wi-Fi/Bluetooth, passer en arrière-plan et reprendre.
- Mesurer découverte, connexion, stabilité, latence, consommation et reconnexion.
- Évaluer Bluetooth séparément ; ne pas extrapoler les résultats Android natifs au navigateur.

## 13. Risques et décisions à soumettre au propriétaire

1. **Autorité de combat :** serveur autoritaire complet ou simulation déterministe vérifiable ? Décision structurante pour coût et anti-triche.
2. **Backend :** Supabase, Firebase, combinaison ou service dédié ? À trancher seulement après comparaison des règles, coûts et exigences de transaction.
3. **Sauvegarde :** instantané versionné, journal d'opérations, ou combinaison ? Définir une règle qui ne perd jamais la dernière sauvegarde valide.
4. **Sessions sociales :** nombre de joueurs par session, visibilité, invitations, liste d'amis, blocage et durée de présence.
5. **Partage de monde :** quelles données de présentation sont communes (avatar, position, emote) et lesquelles restent strictement privées.
6. **Échange :** règles d'éligibilité, délais de réservation, annulation et historique.
7. **Réseau local :** Wi-Fi Direct, Nearby Connections ou réseau existant ; appareils Android minimum et comportement sans Google Play services.
8. **Bluetooth :** confirmer qu'il reste optionnel et limité aux clients natifs si Web Bluetooth n'est pas disponible.
9. **Exploitation :** région d'hébergement, latence depuis les pays cibles, coûts, quotas, sauvegardes backend, surveillance, support et export des données.
10. **Confidentialité :** données de compte, journaux, présence, rétention, consentement, suppression de compte et signalement.

## 14. Conclusion et limites

Les besoins de compte commun et de présence temps réel reposent sur des briques techniques documentées. La synchronisation robuste, les échanges sans duplication/perte, les combats compétitifs et l'isolation stricte des campagnes exigent toutefois une conception métier et une autorité serveur explicites.

La voie la plus prudente est de conserver des interfaces indépendantes du moteur et de comparer :
- Supabase pour le modèle relationnel, RLS et transactions ;
- Firebase pour l'authentification, les SDK et les capacités offline/présence ;
- WebRTC ou WebSocket pour le transport des sessions en ligne ;
- Nearby Connections / Wi-Fi Direct pour le local Android ;
- Bluetooth comme option native secondaire.

Il ne s'agit pas d'une recommandation finale de fournisseur. Aucun de ces composants n'a été connecté ou testé avec Sunset Arise. Le choix doit attendre la revue du propriétaire et la confrontation avec l'architecture cible. Aucun développement, prototype, compte, service, achat ou abonnement n'a été effectué.

## 15. Sources officielles et techniques consultées

### Documentation du projet
- [Matrice des exigences techniques](TECHNICAL_REQUIREMENTS_MATRIX.md)
- [Architecture logique du jeu](LOGICAL_GAME_ARCHITECTURE.md)
- [Plan de travail de la phase architecture](ARCHITECTURE_PHASE_WORKPLAN.md)
- [Audit IA2 moteurs et workflow](IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md)

### Identité et backend
- [Supabase — User sessions](https://supabase.com/docs/guides/auth/sessions)
- [Supabase — Auth architecture](https://supabase.com/docs/guides/auth/architecture)
- [Supabase — Row Level Security](https://supabase.com/docs/guides/database/postgres/row-level-security)
- [Supabase — Database functions](https://supabase.com/docs/guides/database/functions)
- [Supabase — Realtime database changes / Broadcast](https://supabase.com/docs/guides/realtime/subscribing-to-database-changes)
- [Firebase — Authentication state persistence (Web)](https://firebase.google.com/docs/auth/web/auth-state-persistence)
- [Firebase — Account linking (Web)](https://firebase.google.com/docs/auth/web/account-linking)
- [Firebase — Firestore offline persistence](https://firebase.google.com/docs/firestore/manage-data/enable-offline)
- [Firebase — Realtime Database offline capabilities (Android)](https://firebase.google.com/docs/database/android/offline-capabilities)
- [Firebase — Realtime Database offline capabilities (Web)](https://firebase.google.com/docs/database/web/offline-capabilities)
- [Firebase — Realtime Database security rules](https://firebase.google.com/docs/database/security)

### Transactions et réseau Web
- [PostgreSQL — Transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
- [MDN — WebRTC API](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API)
- [MDN — WebRTC signaling](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Signaling_and_video_calling)
- [MDN — WebRTC data channels](https://developer.mozilla.org/en-US/docs/Web/API/WebRTC_API/Using_data_channels)
- [MDN — Web Bluetooth API](https://developer.mozilla.org/en-US/docs/Web/API/Web_Bluetooth_API)

### Android local
- [Android — Nearby Connections overview](https://developers.google.com/nearby/connections/overview)
- [Android — Nearby Connections API changes (20 July 2026)](https://android-developers.googleblog.com/2026/07/upcoming-changes-nearby-connections-api.html)
- [Android — Wi-Fi Direct](https://developer.android.com/develop/connectivity/wifi/wifi-direct)
- [Android — Network Service Discovery (NSD)](https://developer.android.com/reference/android/net/nsd/NsdManager)
- [Android — Bluetooth permissions](https://developer.android.com/develop/connectivity/bluetooth/bt-permissions)
- [Android — Local network permission](https://developer.android.com/privacy-and-security/local-network-permission)
- [Android 16 — behavior changes and local network access](https://developer.android.com/about/versions/16/behavior-changes-16)

---

**Fin de mission IA2.** Rapport documentaire remis. Attente de la revue et de la prochaine instruction du propriétaire. Aucune étape de développement ou de preuve de concept n'est commencée.
