# Architecture technique de référence provisoire — Pokémon Sunset Arise

**Date :** 21 décembre 2026  
**Statut :** conception documentaire détaillée ; référence GDevelop + Nakama + candidat Pokémon Showdown approuvée ; aucune compatibilité pratique prouvée ; aucun code tiers intégré ; aucun POC ou développement autorisé.  
**Portée :** architecture cible logique et frontières techniques, sans figer les protocoles, hébergeurs, bases de données ou formats finaux.

## 1. Décision de cadrage

La combinaison approuvée est déclinée ainsi :

- **GDevelop** : client de jeu et couche de présentation/orchestration locale pour Web en premier, puis Android.
- **Nakama** : backend de jeu pour identité, sessions, profils, persistance cloud, social, invitations, matchmaking et orchestration des fonctions multijoueurs.
- **Pokémon Showdown** : candidat à adapter derrière une interface de simulation de combat ; il ne constitue ni le moteur d'aventure, ni la base de données du jeu, ni un composant déjà intégré.

Cette architecture est réversible. Chaque dépendance externe est confinée derrière un adaptateur ou un contrat métier. Le projet doit pouvoir remplacer GDevelop, Nakama ou le simulateur sans réécrire les règles et données métier.

## 2. Vue d'ensemble

```text
                 NAVIGATEUR WEB (prioritaire)       ANDROID APK (ultérieur)
                            |                                |
                            +----------- CLIENT -------------+
                                        |
                         GDevelop : interface, rendu,
                       orchestration locale, contrôles,
                         cache et adaptateurs plateforme
                                        |
                         Contrats applicatifs versionnés
                                        |
             +--------------------------+---------------------------+
             |                          |                           |
      Campagne solo locale       Services Nakama             Ressources versionnées
      règles non sensibles       identité / profils           cartes, sprites, audio,
      état local et cache        sauvegardes / social          données Pokémon, contenu
             |                   matchmaking / présence               |
             |                          |                             |
             |                 orchestration multijoueur              |
             |                          |                             |
             |                  Adaptateur de combat                   |
             |                          |                             |
             +------------------+-------+-----------------------------+
                                |
                       Battle Engine Adapter
                                |
                 Simulateur candidat : Showdown adapté
                                |
                    Résultat structuré et versionné
                                |
                  validation / commit par services fiables
```

Le schéma est conceptuel. Il ne prescrit pas un nombre de serveurs, un transport, un hébergeur ou une topologie de déploiement.

## 3. Répartition des responsabilités

### 3.1 Client GDevelop

Le client est responsable de :
- l'interface, les menus, le rendu 2D, les animations, l'audio et les contrôles tactiles ;
- l'exploration et la simulation locale de campagne, sous réserve de validation des capacités du moteur ;
- l'orchestration des écrans et transitions ;
- la collecte des commandes du joueur et l'affichage des résultats reçus ;
- le cache local et la préparation des sauvegardes selon les contrats ;
- l'adaptation aux différences navigateur/Android.

Le client ne doit pas être l'autorité finale pour :
- l'identité et les droits d'accès ;
- la propriété d'un Pokémon lors d'un échange ;
- le résultat officiel d'un combat en ligne ;
- les récompenses, classements ou ressources partagées ;
- les limites de profils et les transactions persistantes.

Les règles métier ne doivent pas être dispersées dans des événements d'interface GDevelop. Les événements du moteur appellent des fonctions/commandes métier définies par domaine. Le degré de séparation réalisable dans GDevelop est une porte de validation prioritaire.

### 3.2 Backend Nakama

Nakama est le candidat de référence pour :
- authentification et gestion des sessions ;
- rattachement des profils à un compte ;
- autorisation des opérations et contrôle d'accès ;
- stockage des métadonnées et données persistantes de jeu ;
- synchronisation, révisions et détection de conflits ;
- invitations, amis/blocages selon le périmètre social validé ;
- matchmaking, groupes, présence et coordination des sessions ;
- orchestration des échanges et combats en ligne ;
- journalisation métier minimale, idempotence et contrôle des opérations sensibles.

Nakama ne fournit pas automatiquement les règles métier Sunset Arise. Les limites de trois profils, les transactions d'échange, les versions de sauvegarde, les règles d'autorité et l'isolation de Présence parallèle doivent être explicitement conçues.

Il ne faut pas placer automatiquement tout le contenu d'une sauvegarde dans une seule valeur opaque. Le découpage entre documents, objets, collections, métadonnées et index dépendra du volume, des requêtes et des capacités réellement vérifiées du stockage retenu.

### 3.3 Simulateur de combat et adaptateur

Un **Battle Engine Adapter** sépare les règles du jeu de l'API particulière de Showdown.

Il reçoit un contexte normalisé :
- version du contrat et du jeu ;
- format du combat (simple, double ou format spécial défini par le jeu) ;
- combattants et états autorisés ;
- règles applicables et extensions Sunset Arise ;
- état initial, effets de terrain et paramètres ;
- graine/aléa ou mécanisme de hasard traçable lorsque possible.

Il renvoie :
- actions légales disponibles ;
- état de combat suivant ;
- événements de combat structurés ;
- journal de résolution ;
- résultat final et conséquences proposées ;
- version du moteur, version des règles et métadonnées de reproductibilité.

Le simulateur ne doit pas écrire directement dans les profils, inventaires, sauvegardes ou échanges. Le résultat est remis au service compétent, qui valide et applique les conséquences par opérations idempotentes.

**Précaution d'exécution :** ne pas supposer que le runtime serveur Nakama peut exécuter directement les dépendances Node.js de Pokémon Showdown. Le candidat Showdown doit être étudié dans son environnement d'origine. Une exécution dans un processus/service isolé, appelé par un adaptateur, est l'option d'architecture à examiner en premier ; sa nécessité, son coût et son transport restent à prouver. Aucun microservice supplémentaire n'est déclaré déjà choisi ou déployé.

### 3.4 Données et ressources

Séparer quatre familles :
1. référentiels de jeu versionnés (espèces, formes, capacités, objets, règles) ;
2. contenu de campagne (cartes, PNJ, dialogues, quêtes, rencontres), en attente du scénario/Pokédex ;
3. ressources binaires (sprites, animations, audio, UI, tilesets) avec manifeste, provenance et crédits ;
4. état joueur évolutif (profils, Pokémon individuels, inventaire, progression et sauvegardes).

Les données Pokémon de référence et les règles doivent avoir une version explicite. Une sauvegarde indique les versions de schéma et de contenu nécessaires à sa lecture/migration. Aucun asset n'est réputé compatible ou autorisé par le seul fait qu'il est présent dans un dossier.

## 4. Frontières de domaine et propriété des données

| Domaine | Autorité logique | Données principales |
|---|---|---|
| Campagne solo | Noyau de campagne côté client, avec synchronisation contrôlée | carte, position, temps, météo, quêtes, événements individuels |
| Référentiel Pokémon | Domaine Pokémon versionné | espèces, formes, capacités, talents, statistiques et règles de données |
| Pokémon individuels | Service/domaine de profil | identifiants, niveau, PV, statut, IV/EV, capacités, objet, forme |
| Combat solo | Battle Engine Adapter dans le contexte local, selon faisabilité | état temporaire du combat et résultat |
| Combat en ligne | Service de session + exécution autoritaire du simulateur | participants, règles, actions, état et résultat validé |
| Inventaire/économie | Domaine de profil | objets, monnaies, transactions et récompenses |
| Échanges | Service transactionnel fiable | réservations, validation des deux parties, transfert atomique |
| Compte et profils | Nakama candidat | identité, maximum trois profils, appareils et sessions |
| Sauvegardes cloud | Service de persistance candidat | révisions, instantanés, conflits, migration et reprise |
| Présence parallèle | Service de présence candidat | avatar, position/zone partagée et signaux sociaux autorisés |

Une donnée persistante a un seul propriétaire logique. Un autre domaine ne la modifie que par une commande validée. La réplication réseau ne doit pas devenir une seconde autorité.

## 5. Flux techniques principaux

### 5.1 Connexion et sélection de profil

1. Le client démarre et vérifie sa version de contrat/contenu.
2. Le joueur s'authentifie auprès du service d'identité.
3. Le backend retourne les profils accessibles au compte.
4. Le backend impose atomiquement la limite de trois profils.
5. Le joueur choisit un profil ; le service vérifie son appartenance au compte.
6. Le client récupère la révision cloud et compare avec son état local.
7. Le système restaure ou propose une résolution explicite si les révisions divergent.
8. Aucun conflit ne doit être résolu par écrasement silencieux.

### 5.2 Sauvegarde et synchronisation

Chaque sauvegarde est une révision identifiée, rattachée à un profil, à une version de schéma et à une version de contenu. Une écriture inclut la révision de base attendue et un identifiant d'opération.

- Si la révision attendue correspond, le service accepte la nouvelle révision.
- Si la révision a changé, le service refuse l'écrasement et retourne l'état de conflit.
- Une reprise après délai d'attente réutilise le même identifiant d'opération.
- La dernière révision valide reste récupérable jusqu'à validation complète de la suivante.
- Les migrations produisent une nouvelle révision sans détruire la source avant vérification.

Le modèle exact de découpage des sauvegardes et de résolution de conflits reste à détailler ; la règle « pas de last-write-wins aveugle » est obligatoire.

### 5.3 Échange Pokémon en ligne

1. Les deux joueurs acceptent une proposition d'échange.
2. Le service vérifie identité, profils, propriété, disponibilité et règles.
3. Les Pokémon concernés sont réservés/verrouillés logiquement.
4. Les deux confirmations sont enregistrées.
5. Le service effectue un commit atomique tout-ou-rien.
6. Les nouvelles propriétés et révisions sont publiées.
7. En cas de déconnexion ou de reprise, l'identifiant d'opération empêche un double transfert.

Aucun client ne peut déclarer lui-même un échange réussi.

### 5.4 Combat en ligne

1. Le service de session valide les participants, le format, les équipes et la version de règles.
2. Il crée une session de combat identifiée.
3. Le simulateur autoritaire reçoit un état initial validé.
4. Les commandes de joueurs sont vérifiées, ordonnées et résolues.
5. Le simulateur émet les événements et l'état de combat.
6. Le service conserve l'état nécessaire à la reconnexion et à la contestation.
7. Le résultat final est validé puis appliqué au profil par opérations idempotentes.

Le choix final entre résolution entièrement serveur et simulation déterministe vérifiable reste ouvert jusqu'à comparaison technique. Pour les combats compétitifs en ligne, un résultat non vérifié fourni par un client est interdit.

### 5.5 Présence parallèle

La présence partagée transporte uniquement une liste blanche de données nécessaires : identifiant d'avatar public, zone/position partagée selon la politique retenue, état de présence et interactions sociales autorisées.

Elle ne transporte jamais :
- quêtes, dialogues et déclencheurs personnels ;
- état des PNJ ou événements de campagne ;
- rencontres et apparitions privées ;
- équipe, inventaire, Pokémon détenus ou sauvegarde ;
- résultats d'interactions de campagne.

Chaque interaction de campagne est résolue dans le contexte individuel du joueur qui l'effectue. Les actions communes (emotes, invitation, échange, défi accepté) sont des commandes distinctes avec autorisation explicite.

### 5.6 Session locale Android

L'hôte local est un relais de session, pas une autorité de compte ni de sauvegarde cloud. Le Wi-Fi local est la piste prioritaire ; Nearby Connections, Wi-Fi Direct ou réseau Wi-Fi existant restent à comparer. Bluetooth reste optionnel et séparé.

Les clients Web ne sont pas supposés pouvoir rejoindre une session Bluetooth. Les résultats locaux ne peuvent pas modifier les échanges en ligne ou les données compétitives sans validation par le service fiable.

## 6. Contrats applicatifs

Tous les clients utilisent les mêmes contrats métier, indépendants du transport. Les opérations sensibles comprennent :
- version de contrat ;
- identifiant de requête ;
- identifiant d'opération stable en cas de rejeu possible ;
- compte/profil/session ciblés ;
- révision attendue pour une modification persistante ;
- charge utile minimale ;
- résultat, erreur typée et état de reprise.

Les contrats sont regroupés par capacités : identité, profils, sauvegardes, échanges, combats, présence et sessions locales. HTTP, WebSocket, RPC Nakama ou autre transport ne sont pas figés par ce document.

Les erreurs doivent distinguer au minimum : non authentifié, non autorisé, version incompatible, validation refusée, conflit de révision, opération déjà traitée, opération en attente, ressource indisponible et erreur temporaire réessayable.

## 7. Sécurité, confidentialité et exploitation

- Secrets serveur jamais embarqués dans le client.
- Authentification et autorisation vérifiées côté service pour chaque opération sensible.
- Validation stricte des identifiants et des charges utiles ; aucune confiance dans les données client pour la propriété ou les récompenses.
- Protection contre rejeu, double clic, reconnexion et requêtes concurrentes.
- Limitation de débit et protection contre abus sur présence, invitations, échanges et matchmaking.
- Journaux sans jetons, mots de passe ni contenu privé superflu.
- Révocation d'une session/appareil sans suppression accidentelle du compte.
- Sauvegardes et données personnelles soumises à une politique d'export, suppression et rétention à définir.
- Isolation stricte des profils, notamment dans les flux de présence.
- Environnements de développement, test et production séparés avant mise en service.

Les régions d'hébergement, coûts, sauvegardes d'infrastructure, observabilité, disponibilité et politique de conservation restent à choisir.

## 8. Compatibilité Web et Android

Le Web est la première cible de livraison. Le client doit être pensé pour :
- écran tactile iPhone et Android ;
- navigateurs mobiles et desktop ;
- suspension/reprise de l'onglet, perte réseau et quota de stockage ;
- chargement progressif et mémoire limitée ;
- authentification commune avec l'APK futur.

L'APK Android est une cible ultérieure utilisant les mêmes contrats métier. Les capacités natives (fichiers, réseau local, cycle de vie, notifications éventuelles) sont isolées dans des adaptateurs Android. Le packaging, la signature, les mises à jour et le parcours de publication sont à valider séparément.

Le pilotage de GDevelop depuis iPhone est un critère éliminatoire de workflow : il faut distinguer consultation, édition réelle, gestion de ressources, débogage, export et publication. La seule présence d'une application mobile ne prouve pas que toutes ces opérations sont réalisables.

## 9. Gestion des versions

Les versions suivantes sont distinctes :
- version du client ;
- version des contrats réseau ;
- version du schéma de sauvegarde ;
- version des données de référence Pokémon ;
- version du contenu de campagne ;
- version des règles de combat ;
- version du simulateur/adaptateur.

Un combat en ligne n'est accepté que si les deux clients et le service peuvent convenir d'une même version de règles prise en charge. Une sauvegarde ancienne doit être migrée de façon contrôlée ou déclarée incompatible avec une explication ; jamais interprétée silencieusement selon de nouvelles règles.

## 10. Décisions encore ouvertes

| Sujet | Orientation de travail | Ce qui reste à décider/prouver |
|---|---|---|
| Organisation GDevelop | événements d'interface séparés des domaines métier | limites de modularité, taille et maintenance |
| Exécution de Showdown | adaptateur isolé ; service/processus séparé à étudier | dépendances, compatibilité, déploiement, performances et licences |
| Combat en ligne | résolution autoritaire côté service | serveur autoritaire ou déterminisme vérifiable, reconnexion et anti-triche |
| Stockage Nakama | stockage structuré par profil et révision | schéma, limites, transactions et stratégie de migration |
| Transport | contrats indépendants du transport | RPC/HTTP/WebSocket selon chaque flux |
| Hébergement | services distants pour les fonctions en ligne | région, coût, disponibilité et exploitation |
| Présence | liste blanche et campagnes isolées | fréquence de mise à jour, intérêt de la position exacte, limites de session |
| Réseau local | Wi-Fi prioritaire, Bluetooth optionnel | API, découverte, hôte, sécurité et compatibilité |
| Données/ressources | manifestes versionnés et provenance | formats, pipeline et droits de distribution |

## 11. Portes de validation ultérieures — aucune n'est exécutée

### Porte A — GDevelop et workflow iPhone
- créer et maintenir un projet structuré depuis iPhone ;
- créer une scène/carte, collisions, événements et interface tactile ;
- charger des ressources représentatives ;
- vérifier sauvegarde locale et reprise ;
- exporter et exécuter une version Web sur mobile et desktop ;
- confirmer le chemin réel vers APK Android ;
- mesurer les limites de taille, performance et maintenance.

### Porte B — règles Pokémon et Showdown
- comparer B1–B8 aux mécanismes de Showdown ;
- lister les écarts : formats, règles Gen 9, Méga-Évolution, Primo-Résurgence, dominants, capture, EXP/EV et règles propres au projet ;
- déterminer les parties réutilisables, les extensions nécessaires et les parties à remplacer ;
- vérifier séparation du code MIT et des données/illustrations Pokémon tierces ;
- établir une batterie de cas de conformité avant toute intégration.

### Porte C — Nakama
- authentification Web/Android ;
- limite atomique de trois profils ;
- sauvegarde versionnée et conflit multi-appareil ;
- reprise idempotente ;
- échange tout-ou-rien ;
- contrôle d'accès et révocation ;
- coûts et limites d'hébergement.

### Porte D — multijoueur et isolation
- combat en ligne avec reconnexion ;
- présence parallèle sans fuite de données de campagne ;
- invitations, blocage et consentement ;
- charge, latence et gestion d'abus.

### Porte E — Android local
- découverte Wi-Fi ;
- connexion et départ d'un participant ;
- comportement de l'hôte ;
- vérification de l'impossibilité d'écrire dans les sauvegardes d'autrui ;
- Bluetooth étudié uniquement après le Wi-Fi.

Aucune de ces portes ne peut être exécutée sans autorisation explicite du propriétaire. Le présent document ne lance ni prototype, ni développement, ni achat, ni déploiement.

## 12. Dépendances et éléments volontairement en attente

- Scénario et Pokédex régional : attendus du propriétaire ; aucun lieu, PNJ, équipe ou distribution d'espèces n'est inventé.
- Cartes et tilesets définitifs : à sélectionner et contrôler après réception des éléments et revue des droits.
- Inventaire complet des ressources : à traiter selon les priorités et les besoins réels, sans audit exhaustif inutile.
- Nombre maximal de joueurs simultanés : arbitrage propriétaire.
- Budget récurrent et seuils de performance : arbitrages à venir.
- Bluetooth : option secondaire, pas une condition de livraison Web.

## 13. État final de cette étape

**Produit :** architecture technique détaillée de référence provisoire, documentée.  
**Approuvé :** combinaison de base GDevelop + Nakama + candidat Showdown, conformément à DEC-24.  
**Non prouvé :** compatibilité iPhone, capacité GDevelop, exports, exécution Showdown, intégration Nakama, coûts, sécurité et performances.  
**Non réalisé :** clonage, import, adaptation de code, prototype, test pratique, déploiement ou publication.  
**Toujours interdit sans GO distinct :** toute activité de développement ou POC.

**Prochaine étape documentaire :** transformer les portes A à E en critères de validation traçables et en matrice de conformité des règles de combat Showdown/B1–B8, sans exécuter de test ni intégrer de code.


## 14. Réconciliation documentaire avec l'audit multijoueur IA2

**Sources internes :** `IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md` et `IA2_MULTIPLAYER_MODEL_CROSSCHECK.md`, remis le 21 décembre 2026. La vérification croisée ne relève aucune contradiction fondamentale avec le modèle comptes/profils/sauvegardes. Elle confirme l'alignement conceptuel, pas la faisabilité pratique.

### 14.1 Backend : conserver la référence provisoire, ne pas la confondre avec un choix final

Nakama reste la référence provisoire approuvée en DEC-24. L'audit IA2 ne l'a ni validé ni invalidé : il recommande de comparer également Supabase et Firebase selon les besoins réels.

Conséquences :
- Nakama ne fournit pas automatiquement les règles métier du jeu : quota atomique de trois profils, contrôle des révisions, conflits, échanges atomiques, autorité de combat et isolation doivent être conçus.
- Supabase apporte PostgreSQL, Auth, RLS et Realtime, mais pas une synchronisation hors ligne multi-appareil complète prête à l'emploi.
- Firebase Auth fournit une piste multiplateforme ; Firestore documente la persistance hors ligne Web/Android, mais sa règle « dernière écriture gagnante » ne protège pas seule une campagne.
- Realtime Database apporte des primitives de présence et de file d'écritures ; les transactions en attente ne sont pas conservées après redémarrage.
- Aucun fournisseur d'identité, base, stockage ou backend final n'est choisi par l'audit.

La comparaison doit séparer identité, stockage, synchronisation, transactions, présence, temps réel, exploitation, coûts et portabilité. Plusieurs services peuvent être combinés, mais cette complexité devra être justifiée.

### 14.2 Sauvegardes et multi-appareil

Conserver les exigences déjà décrites à la section 5.2 et dans `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` : révision parent, comparaison avec la tête cloud, copie locale valide, conflit explicite, reprise idempotente et absence d'écrasement aveugle.

Compléments issus de la vérification croisée :
- compte, profil, installation et session restent quatre concepts distincts ;
- un seul écrivain actif par profil peut être étudié (bail serveur ou mécanisme équivalent), mais ce n'est pas une décision retenue ;
- toute hypothèse de bail doit traiter expiration, arrêt brutal, perte réseau, progression hors ligne et reprise concurrente ;
- l'identifiant d'installation doit être révocable et ne pas devenir un identifiant matériel permanent par défaut ;
- suppression de compte, suppression de profil, révocation d'installation, export et rétention restent des cycles de vie distincts.

### 14.3 Échanges et combats

**Échanges :** transaction serveur tout-ou-rien, idempotence, réservation ou contrôle concurrent, double accord et reprise après déconnexion sont des exigences. La base candidate doit démontrer qu'elle permet l'opération atomique entre les deux propriétaires ; une succession d'écritures client ne suffit pas.

**Combats :** transport et autorité sont deux problèmes distincts. WebRTC fournit un transport pair-à-pair avec signalisation et relais possibles, pas un arbitre métier complet. WebSocket est une autre piste de transport. Le choix reste ouvert entre résolution serveur, simulation déterministe vérifiable ou modèle hybride. Aucun résultat compétitif ne peut dépendre uniquement d'une déclaration client ou de l'hôte local.

### 14.4 Présence parallèle

La séparation des contextes reste obligatoire :
- présence sociale : liste blanche de données de présentation strictement nécessaire ;
- campagne : progression, PNJ, quêtes, rencontres, équipe, inventaire et sauvegardes privés au profil ;
- invitations et interactions sociales : consentement et commandes dédiées ;
- aucune commande reçue par présence ne modifie implicitement la campagne d'un autre joueur.

L'isolation doit être appliquée par les services et autorisations de données, pas seulement masquée dans l'interface.

### 14.5 Session locale Android et Bluetooth

- Wi-Fi local reste la priorité d'étude.
- Nearby Connections, Wi-Fi Direct et découverte sur réseau Wi-Fi existant sont des options à comparer, non des choix.
- Nearby Connections est une piste Android native ; elle ne prouve pas une interopérabilité navigateur ↔ APK.
- Bluetooth reste optionnel et séparé. Les limites de Web Bluetooth ne permettent pas de promettre une session Bluetooth universelle depuis le navigateur.
- L'hôte Android reste un relais non fiable : aucune autorité sur comptes, sauvegardes cloud, échanges ou résultats compétitifs.

### 14.6 Statut après réconciliation

**Intégré au niveau documentaire :** compte/profil/appareil/session, limites de synchronisation offline, transaction d'échange, séparation transport/autorité, présence isolée et limites du local Android.

**Toujours ouvert :** fournisseur/backend, base, mécanisme de synchronisation, bail d'écriture, autorité des combats, transport Web, protocole Wi-Fi, Bluetooth, coûts, quotas, région d'hébergement et politique de rétention.

**Non réalisé :** connexion de services, code, POC, test pratique, déploiement ou mesure de performance. La mission multijoueur IA2 et la revue indépendante A sont terminées. La mission B (traçabilité indépendante) reste soumise à un GO distinct.


## 15. Réconciliation de la revue indépendante IA2 — frontière du service de combat

La revue `IA2_INDEPENDENT_ARCHITECTURE_REVIEW.md` a été reçue et examinée. Elle confirme la cohérence conceptuelle générale, mais identifie comme bloquante avant validation la frontière d'exécution Nakama ↔ Showdown.

### 15.1 Runtime incompatible en intégration directe

Le runtime TypeScript de Nakama (Goja/ES5) n'est pas un runtime Node.js et ne peut pas héberger directement les dépendances Node.js de Pokémon Showdown. Si Showdown est retenu, son exécution doit être séparée dans un environnement Node.js compatible, ou remplacée par un simulateur démontré conforme à B1–B8.

### 15.2 Contrat interservices requis

Le contrat détaillé est maintenant préparé dans `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md`. Il précise conceptuellement :
- identité authentifiée, profil autorisé, session, participant et opération ;
- version du contrat, des règles, du simulateur et séquence de commande ;
- validation stricte des messages et authentification service-à-service ;
- états reçue, validée, en file, résolue, rejetée, reprise et commit ;
- idempotence, reprise après réponse perdue, déconnexion et redémarrage ;
- séparation entre état temporaire du combat et données persistantes du profil ;
- commit unique des conséquences du résultat par le domaine de profil.

### 15.3 Boucle temps réel et propriété de l'état

Un appel réseau synchrone au simulateur sur chaque tick d'un match Nakama n'est pas présumé acceptable. La conception devra éviter de bloquer une boucle temps réel et comparer un traitement asynchrone/ordonnancé ou une autre répartition.

Une seule autorité doit posséder l'état vivant et l'ordre des commandes d'une session. Le choix entre match Nakama, service de combat Node.js ou orchestration hybride reste ouvert. Le service de combat ne devient pas l'autorité de compte ou de sauvegarde.

### 15.4 Conséquences sur GDevelop et Nakama

- GDevelop doit envoyer des commandes métier et afficher des événements ; aucun objet/scène runtime ne doit être transmis comme modèle métier.
- Nakama vérifie l'identité et la propriété du profil ; un identifiant fourni par le client ne suffit pas.
- La frontière Nakama ↔ service de combat doit être authentifiée, limitée et journalisée sans secrets.
- Le domaine de profil vérifie et applique le résultat une seule fois ; le simulateur ne modifie jamais directement Pokémon, inventaire ou progression.

### 15.5 Statut

La lacune documentaire du contrat interservices est couverte au niveau conceptuel. Le schéma final, le transport, la topologie, le propriétaire de l'état vivant, les versions et la reprise après crash restent à décider. La revue IA2 n'a exécuté aucun test et n'autorise aucune intégration.


## 16. DreamMist — preferred external implementation candidate to assess

The project owner has strongly recommended using/reusing **DreamMist** (https://dreammist.games) for implementation-oriented work to reduce development effort, subject to a feasibility and integration check first.

This does not automatically replace the current provisional GDevelop + Nakama + Showdown reference. The assessment must establish whether DreamMist is an engine/runtime/editor, whether it can replace GDevelop, complement it, or contribute selected modules, and whether its save/data model, game mechanics, mobile browser workflow, Android packaging, multiplayer, licensing and extension points fit Sunset Arise.

For analysis-only tasks, DreamMist is not required and must not substitute for independent analysis. For implementation tasks, reuse is strongly preferred if feasibility, license, security and product requirements pass. If not, document the evidence and possible limited reuse.

**No integration is claimed.** No source was cloned, no asset/code imported, no POC/test/benchmark run, and no development authorized by this recommendation. The owner retains the final adoption decision. See `../coordination/EXTERNAL_AI_TECHNICAL_AUDIT_BRIEF.md` and DEC-41.
