# Contrat conceptuel — Sessions locales Android (Wi-Fi et Bluetooth)

**Statut :** proposition documentaire P2.12 ; aucun transport ni fournisseur sélectionné, aucune implémentation ni validation pratique.  
**Date :** 22 décembre 2026  
**Propriétaire :** ChatGPT (P2)  
**Références projet :** `TECHNICAL_REQUIREMENTS_MATRIX.md` NET-07, NET-08, NET-13, NET-14 et NET-16 ; `LOGICAL_GAME_ARCHITECTURE.md` MOD-17 ; `CLIENT_SERVICE_CONTRACTS.md` §§5.3 et 15.7 ; `PARALLEL_PRESENCE_CONTRACT.md` ; `IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md` §§8–9 et 12.

## 1. Objet et périmètre

Décrire les exigences d'une session locale entre appareils Android compatibles : découverte, annonce, admission consentie, échange de messages, présence minimale, déconnexion et fin de session. La priorité d'étude est le Wi-Fi ; Bluetooth reste une piste distincte et optionnelle.

Ce contrat n'autorise ni le développement ni un POC. Il ne choisit pas entre Nearby Connections, Wi-Fi Direct, NSD/mDNS, sockets, WebSocket ou un autre transport. Il ne garantit pas qu'un navigateur puisse rejoindre une session locale Android.

Le modèle de présence doit respecter l'isolation stricte des campagnes décrite dans `PARALLEL_PRESENCE_CONTRACT.md`. Une session locale ne donne aucun accès aux sauvegardes, Pokémon, inventaires, quêtes ou droits de compte d'un autre participant.

## 2. Acteurs et responsabilités

| Acteur | Responsabilités | Limites |
|---|---|---|
| Hôte Android | Ouvrir/fermer la session, annoncer sa disponibilité, décider de l'admission selon la politique approuvée | Aucun privilège sur les profils ou campagnes des visiteurs |
| Visiteur Android | Découvrir, demander à rejoindre, vérifier l'identité de session, accepter ou refuser | Aucun accès implicite aux données de l'hôte |
| Service de session local | Gérer états, membres, permissions, séquences, expiration et messages sociaux | Ne devient pas autorité de campagne |
| Client de jeu | Afficher les participants et continuer sa propre campagne | Ne traite pas les messages distants comme des commandes de campagne |
| OS / transport | Fournir découverte, connectivité et permissions radio/réseau | Ses garanties ne remplacent pas l'autorisation métier et le protocole applicatif |

L'hôte est un rôle de coordination temporaire. Il n'est pas administrateur des appareils invités et ne peut ni lire ni écrire leurs profils. Le départ de l'hôte doit entraîner une fermeture contrôlée ou un transfert explicitement approuvé ; aucun transfert automatique de privilège n'est supposé.

## 3. Topologies et candidats de transport

### 3.1 Wi-Fi sur réseau existant + NSD/mDNS

Les appareils sont déjà connectés au même réseau Wi-Fi. NSD/DNS-SD permet d'annoncer et découvrir un service ; il ne crée pas le réseau et ne remplace pas le transport applicatif. Une connexion TCP ou autre canal applicatif doit ensuite être établie, authentifiée et sécurisée.

Points à vérifier : isolation client du routeur, multicast filtré, réseau invité, changement d'adresse, permissions réseau local, pare-feu, veille et comportement des constructeurs.

### 3.2 Wi-Fi Direct

Permet une connexion P2P sans point d'accès existant. Android documente le chiffrement WPA2 et l'élection d'un propriétaire de groupe selon les capacités des appareils. Le transport de données et le protocole de session restent à définir.

Points à vérifier : compatibilité matérielle, versions Android, permissions, découverte, négociation du groupe, changement de propriétaire, concurrence radio, reprise et comportement des fabricants. Wi-Fi Direct n'est pas un mode ad hoc générique.

### 3.3 Nearby Connections

API Android de haut niveau pour découvrir, établir et échanger des données à proximité ; elle peut utiliser plusieurs technologies sous-jacentes. Elle constitue un candidat prioritaire pour une expérience Android native simplifiée, mais ses dépendances, disponibilité Google Play services, permissions et exigences de radio doivent être validées sur les appareils cibles.

La documentation Android publiée le 20 juillet 2026 annonce qu'à compter de fin 2026 l'API ne doit plus activer automatiquement Wi-Fi/Bluetooth pour l'application : l'application doit vérifier l'état des radios, informer l'utilisateur et lui demander de les activer manuellement si nécessaire. Ce comportement doit être intégré à l'expérience de connexion et vérifié sur les versions distribuées.

### 3.4 Bluetooth direct

Bluetooth natif peut être étudié pour deux clients Android, mais reste optionnel et séparé du chemin Wi-Fi. Pour Android 12+ les permissions de scan, annonce et connexion doivent être traitées selon les fonctions réellement utilisées et la version SDK. Débit, portée, découverte, consommation et coexistence radio doivent être mesurés.

Bluetooth ne doit pas être présenté comme une solution universelle APK ↔ navigateur. Web Bluetooth demeure limité et ne constitue pas un socle navigateur multiplateforme fiable. Nearby Connections utilisant Bluetooth comme l'une de ses technologies possibles ne prouve pas qu'une connexion Bluetooth directe arbitraire soit interopérable.

## 4. Découverte et admission

Flux conceptuel :
1. L'hôte choisit « créer une session locale » et voit les exigences réseau/radio.
2. L'application demande les permissions nécessaires au moment où la fonction est utilisée ; elle explique leur finalité.
3. L'hôte choisit la visibilité et ouvre la session.
4. L'annonce ne révèle que les métadonnées minimales : identifiant temporaire, nom public de session si autorisé, version de protocole et capacité indicative si approuvée.
5. Le visiteur découvre ou saisit un code/invitation ; il voit les informations utiles avant d'accepter.
6. L'hôte accepte ou refuse selon la politique approuvée ; l'admission est validée côté hôte/service de session, pas seulement par l'interface du visiteur.
7. Les deux appareils négocient version, capacités et paramètres de session ; incompatibilité ou refus ferme proprement la tentative.
8. Un canal applicatif authentifié est établi avant toute diffusion de présence.

Les codes d'invitation doivent être imprévisibles, limités dans le temps, protégés contre les tentatives répétées et invalidés après usage ou fermeture. Leur format et leur durée ne sont pas fixés ici.

## 5. Machine d'états conceptuelle

États de session :
- `IDLE` : aucune session active ;
- `DISCOVERABLE` : annonce active, admissions possibles ;
- `CONNECTING` : négociation et authentification en cours ;
- `ACTIVE` : membres autorisés, échanges de présence ;
- `DEGRADED` : perte partielle de connectivité, opérations sociales limitées ;
- `CLOSING` : admissions bloquées et fermeture ordonnée ;
- `CLOSED` : session terminée.

États d'un membre :
- `INVITED`, `REQUESTED`, `ACCEPTED`, `CONNECTED`, `SUSPENDED`, `LEFT`, `REVOKED`, `REJECTED`.

Règles :
- un état terminal ne revient pas à `ACTIVE` par simple rejeu d'un ancien paquet ;
- une reconnexion réauthentifie et revalide session, membre, version et expiration ;
- les messages d'une session fermée ou d'un membre révoqué sont rejetés ;
- la fermeture de session invalide les codes et clés de session ;
- l'expiration réseau ne modifie jamais les données de campagne.

Les durées, seuils de heartbeat, limites de membres et délais de reconnexion restent des paramètres à mesurer et à faire approuver.

## 6. Protocole applicatif et données

Le protocole doit être indépendant du transport choisi. Chaque message inclut conceptuellement :
- version de protocole et type de message ;
- identifiant temporaire de session ;
- identifiant temporaire de membre ;
- séquence monotone ;
- identifiant de message/opération idempotent lorsque pertinent ;
- charge utile validée et bornée ;
- preuve d'intégrité/authenticité adaptée au canal établi.

Types candidats : `HELLO`, `JOIN_REQUEST`, `JOIN_ACCEPTED`, `JOIN_REJECTED`, `PRESENCE_UPDATE`, `HEARTBEAT`, `LEAVE`, `REVOKE`, `SESSION_CLOSE`, `PROTOCOL_ERROR`.

Aucune charge utile de présence ne contient de données de campagne. Les mises à jour anciennes, répétées, mal formées, trop volumineuses ou émises par un membre non autorisé sont rejetées ou ignorées selon une règle explicite et journalisable.

## 7. Sécurité et confidentialité

- Consentement explicite avant connexion et visibilité contrôlée.
- Authentification des pairs et vérification de l'appartenance à la session.
- Chiffrement et intégrité du canal ; ne pas supposer que la sécurité Wi-Fi/Bluetooth seule suffit.
- Secrets et clés éphémères limités à la session ; aucune clé de compte ou de sauvegarde diffusée.
- Anti-rejeu par séquences, nonces et identifiants idempotents.
- Limitation de débit, taille maximale des messages et validation de schéma.
- Révocation effective au point d'envoi et de réception.
- Aucun accès aux API de profil/sauvegarde via la session locale.
- Les journaux évitent les secrets, contenus privés et historiques de déplacement superflus.

Le chiffrement précis, l'échange de clés, la rotation, la révocation et la gestion des appareils compromis doivent être spécifiés après choix du transport et revue sécurité. Aucune cryptographie maison n'est autorisée par ce document.

## 8. Synchronisation de présence et isolation des campagnes

La synchronisation locale est limitée aux données de présence explicitement autorisées par le contrat de présence parallèle : avatar social, position dans l'espace social, orientation/animation minimale, emote autorisée et état de connexion.

Les domaines campagne continuent à simuler et sauvegarder localement selon leurs propres autorités. Un avatar distant est une entité de présentation ; il ne devient pas un PNJ, un Pokémon, un déclencheur ou un participant de campagne par défaut.

Une interaction sociale commune doit figurer dans une liste blanche et posséder un contrat distinct. Les échanges Pokémon et combats ne sont pas transportés comme mutations libres de présence : ils relèvent de leurs contrats transactionnels/autorité dédiés.

## 9. Déconnexion, reprise et transfert d'hôte

- Une perte de lien fait passer le membre à `SUSPENDED` ; aucune mutation de campagne ne s'ensuit.
- L'hôte cesse d'annoncer la session lors de la fermeture et invalide les invitations.
- Une reconnexion n'est admise qu'après réauthentification et validation de l'état courant.
- Les messages en attente expirés ne sont pas rejoués automatiquement.
- Si l'hôte quitte, la session est fermée par défaut dans le modèle conservateur ; un transfert d'hôte nécessiterait une décision propriétaire et un protocole séparé.
- Les erreurs de transport, interruptions d'application, veille, changement de réseau et redémarrage sont des cas à tester.
- Une session locale ne devient pas une session Internet automatiquement et ne bascule pas silencieusement d'un transport à l'autre.

## 10. Matrice comparative des options

| Option | Découverte | Réseau / transport | Dépendances / permissions | Limite majeure |
|---|---|---|---|---|
| Wi-Fi existant + NSD | NSD/DNS-SD/mDNS | LAN puis canal applicatif | Accès réseau local, multicast selon version et API | Ne crée pas le réseau ; routeurs peuvent isoler les clients |
| Wi-Fi Direct | Découverte P2P Android | Réseau Wi-Fi P2P | Permissions Wi-Fi/voisinage, matériel compatible | Compatibilité constructeur et cycle de vie à tester |
| Nearby Connections | API de découverte intégrée | Abstraction de transports de proximité | Google Play services, permissions et radios activées par l'utilisateur | Android natif ; dépendances/disponibilité à vérifier |
| Bluetooth direct | Découverte Bluetooth | Bluetooth classique ou BLE selon architecture | Permissions Bluetooth, radios et compatibilité | Débit/portée et absence de socle Web universel |
| Navigateur Web | APIs Web disponibles selon navigateur | WebRTC/IP plutôt que Bluetooth universel | HTTPS, signalisation et permissions | Pas d'équivalence générale avec les API Android natives |

Aucune option n'est déclarée gagnante. La recommandation d'étude demeure Nearby Connections en première piste UX Android, Wi-Fi Direct si contrôle P2P requis, puis NSD sur Wi-Fi existant lorsque le réseau est déjà disponible. Bluetooth direct est secondaire.

## 11. Permissions et évolutions Android à surveiller

Les exigences de permissions dépendent de la version Android, du target SDK, de l'API et de la topologie :
- Wi-Fi Direct documente les permissions Wi-Fi et réseau ; les versions récentes ajoutent `NEARBY_WIFI_DEVICES`, avec des conditions de localisation selon les API et versions.
- Bluetooth Android 12+ sépare notamment scan, annonce et connexion.
- Android 16 a introduit une phase d'opt-in pour les protections réseau local.
- La documentation Android actuelle indique qu'Android 17 (API 37) applique les protections réseau local aux applications ciblant API 37+ et prévoit `ACCESS_LOCAL_NETWORK` pour les communications LAN directes, avec des parcours système NSD permettant une autorisation ciblée dans certains cas.
- Android WebView hérite des autorisations réseau local de l'application hôte lorsqu'il utilise le réseau local.

Le manifeste et le flux de permission doivent être vérifiés à la date de développement et selon le SDK cible final. Cette section est un signal de compatibilité à revalider, pas une liste exhaustive de permissions à copier sans analyse.

## 12. Scénarios d'acceptation futurs

| ID | Scénario | Résultat attendu |
|---|---|---|
| LOCAL-01 | Deux appareils compatibles découvrent l'hôte sur Wi-Fi existant | Session annoncée et identifiée sans divulgation de données privées |
| LOCAL-02 | Deux appareils établissent un groupe Wi-Fi Direct | Connexion authentifiée ou échec explicite, sans session fantôme |
| LOCAL-03 | Radio Wi-Fi/Bluetooth désactivée avec Nearby Connections | Message explicatif et demande d'activation manuelle ; aucune activation silencieuse |
| LOCAL-04 | Permission réseau local refusée | Fonction refusée proprement ; Internet et campagne locale restent utilisables |
| LOCAL-05 | Visiteur demande à rejoindre et l'hôte refuse | Aucun canal de présence actif |
| LOCAL-06 | Client avec version de protocole incompatible | Refus explicite avant diffusion |
| LOCAL-07 | Paquet ancien, dupliqué ou altéré | Rejet/ignorance ; aucune double action |
| LOCAL-08 | Hôte ferme la session | Invitations invalidées, membres déconnectés, état CLOSED |
| LOCAL-09 | Hôte quitte brutalement | Aucun transfert de privilège ; fermeture/reprise selon politique approuvée |
| LOCAL-10 | Réseau perdu puis restauré | Réauthentification et revalidation ; pas de rejeu d'actions expirées |
| LOCAL-11 | A agit sur un PNJ/une quête dans sa campagne | Aucun effet sur la campagne de B |
| LOCAL-12 | Visiteur tente de lire sauvegarde/inventaire de l'hôte | Accès refusé ; aucune donnée divulguée |
| LOCAL-13 | App passe en arrière-plan ou appareil en veille | Session suspendue/fermée selon règles explicites, sans corruption de campagne |
| LOCAL-14 | Constructeurs Android différents | Compatibilité mesurée sur matrice d'appareils, aucune généralisation à partir d'un seul appareil |
| LOCAL-15 | APK tente de rejoindre depuis un navigateur | Compatibilité refusée ou prouvée par une voie distincte ; aucune équivalence supposée |

Ces cas sont des critères futurs ; aucun n'a été exécuté.

## 13. Mesures requises avant toute décision de faisabilité

Sur une matrice d'appareils et versions Android représentative, mesurer :
- temps de découverte, connexion, admission et fermeture ;
- latence, débit utile, pertes, désordre et duplication de messages ;
- portée et stabilité en mouvement, veille et reprise ;
- consommation batterie, CPU, mémoire et échauffement ;
- compatibilité des radios simultanées et interférences ;
- comportement des permissions accordées/refusées/révoquées ;
- comportement routeur isolant les clients, réseau invité et hotspot ;
- sécurité contre pair usurpé, rejeu, flooding et accès hors session ;
- nombre de membres et fréquence de mise à jour ;
- ergonomie des parcours et accessibilité.

Les seuils numériques ne sont pas inventés ici : ils doivent être fixés par le propriétaire après définition de l'expérience et des appareils cibles.

## 14. Décisions propriétaires ouvertes

1. Session Android uniquement ou compatibilité locale Web/APK exigée.
2. Transport prioritaire à prototyper parmi Nearby Connections, Wi-Fi Direct et NSD/LAN.
3. Bluetooth direct requis, optionnel ou abandonné.
4. Capacité maximale et durée de session.
5. Règles de visibilité, invitation, code d'accès et admission.
6. Comportement lorsque l'hôte quitte (fermeture par défaut ou transfert).
7. Comportement en arrière-plan, veille et interruption.
8. Versions Android et appareils minimaux ciblés.
9. Seuils de latence, portée, consommation et qualité d'expérience.
10. Politique de rétention des journaux et données temporaires.

P2 peut présenter les options et leurs contraintes, mais ne choisit pas ces décisions produit.

## 15. Limites et état de validation

- Contrat conceptuel seulement ; aucun transport, protocole cryptographique, fournisseur ou SDK n'est sélectionné.
- Aucun code, service, compte, infrastructure, prototype ou asset créé/modifié.
- Aucun essai sur appareil, test de permissions, test de latence, de portée, de charge, de sécurité ou de reconnexion exécuté.
- Les capacités Android décrites proviennent de documentation publique ; elles ne prouvent pas la compatibilité avec le projet, son moteur ou ses appareils cibles.
- La revue croisée et les arbitrages du propriétaire restent nécessaires.

**Conclusion P2.12 :** les topologies candidates, responsabilités, flux d'admission, états, exigences de sécurité, limites de compatibilité et scénarios futurs sont détaillés. P2.12 reste ouverte jusqu'à revue croisée, arbitrages et éventuelle validation ultérieure explicitement autorisée.