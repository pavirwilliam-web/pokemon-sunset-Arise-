# Matrice de comparaison des architectures candidates

**Projet :** Pokémon Sunset Arise  
**Statut :** outil de décision préparatoire — comparaison documentaire, non testée et non validée par le propriétaire.  
**Périmètre :** moteur/runtime, workflow de création, clients Web/Android, services backend et présence locale.  
**Références principales :** audit IA2 moteur/workflow, architecture logique, matrice des exigences techniques, modèle comptes/profils/sauvegardes, contrats clients/services et exigences non fonctionnelles.

## 1. Objet et règles de lecture

Cette matrice prépare la sélection d'une architecture cible sans désigner prématurément un moteur, un fournisseur ou une pile technique.

Elle compare des **architectures candidates**, et non uniquement des moteurs. Une solution complète peut associer :
- un moteur/runtime de jeu ;
- un environnement de création et de maintenance ;
- des adaptateurs Web et Android ;
- un backend indépendant du moteur ;
- des services de données et de temps réel ;
- éventuellement un transport local Android.

Les capacités citées proviennent de l'audit documentaire IA2 et des documents du projet. Elles ne constituent pas des essais réalisés sur iPhone, navigateur ou Android. Les inconnues sont marquées comme telles. Aucun score numérique n'est attribué : les preuves actuelles ne permettent pas de produire une note fiable.

## 2. Contraintes de référence non négociables

| ID | Contrainte | Nature |
|---|---|---|
| C-01 | Le navigateur mobile est la première cible jouable ; le navigateur desktop doit également être pris en charge. | Éliminatoire |
| C-02 | Le propriétaire doit pouvoir piloter autant que possible la création et la maintenance depuis iPhone, sans être obligé d'écrire du code. | Éliminatoire pour le workflow réel |
| C-03 | Une distribution APK Android propre et maintenable est un objectif de livraison. | Éliminatoire pour l'architecture finale |
| C-04 | Le jeu doit couvrir une aventure 2D riche : exploration, cartes, collisions, PNJ, dialogues, événements, quêtes, combats, capture, progression, économie, arènes et Ligue. | Éliminatoire |
| C-05 | Les règles documentées B1–B8 et exploration/hors combat doivent pouvoir être représentées sans contournement fragile. | Éliminatoire |
| C-06 | Comptes et profils doivent fonctionner sur Web et Android ; un compte peut posséder au maximum trois profils indépendants. | Éliminatoire |
| C-07 | Synchronisation multi-appareil et récupération de sauvegarde sans écrasement silencieux d'une révision valide. | Éliminatoire |
| C-08 | Échanges et combats en ligne accessibles depuis les clients compatibles, y compris navigateur. | Éliminatoire |
| C-09 | Présence parallèle : avatars visibles, mais campagnes, quêtes, PNJ, dialogues, événements, rencontres, équipes, inventaires et sauvegardes restent individuels. | Invariant absolu |
| C-10 | Sessions locales Android par Wi-Fi à étudier ; Bluetooth est une option distincte, pas une obligation avant preuve. | Priorité / option |
| C-11 | Coûts, licences, maintenance, portabilité des données et dépendance fournisseur doivent rester soutenables. | Éliminatoire si risque non maîtrisé |
| C-12 | Aucun choix ne peut dépendre du scénario/Pokédex régional tant que les fichiers du propriétaire ne sont pas reçus. | Porte de validation |

## 3. Comparaison des familles moteur / workflow

Légende : **Documenté** = capacité rapportée dans l'audit IA2 ; **Partiel** = couverture avec limites ; **À vérifier** = preuve insuffisante ; **Faible** = inadéquation apparente au besoin ; aucun statut ne signifie qu'un test pratique a été effectué.

| Candidat | Workflow iPhone | Web | APK Android | Systèmes RPG/Pokémon | Charge de construction spécifique | Position provisoire |
|---|---|---|---|---|---|---|
| DreamMist | Éditeur navigateur/mobile annoncé ; ergonomie réelle iPhone à vérifier | Jeu/publication Web documentés | Pipeline APK natif non établi dans l'audit | Systèmes monster-catching, histoire, quêtes, événements et sauvegarde préexistants ; limites de cartes et de combat signalées | Potentiellement faible au départ, mais adaptations/contournements peuvent devenir bloquants | Candidat prioritaire à examiner, sous réserve des portes éliminatoires |
| GDevelop | Application iOS, éditeur événementiel no-code et projets cloud documentés ; usage réel sur iPhone à éprouver | Publication Web documentée | Build/export Android documentés | Pas de RPG Pokémon prêt à l'emploi ; systèmes à assembler | Élevée : données, combat, exploration, sauvegarde et progression à construire ; logique avancée éventuellement JavaScript | Candidat prioritaire pour workflow mobile, coût fonctionnel à mesurer |
| Construct 3 | Éditeur navigateur ; documentation mobile plutôt orientée petites modifications/revues que travail principal | Publication Web documentée | Export Android via Cordova documenté, avec conditions de plan | Pas de systèmes Pokémon complets fournis | Élevée | Comparateur secondaire ; workflow iPhone potentiellement éliminatoire |
| Godot | Éditeur Web et Android documentés dans certaines conditions ; workflow iPhone non établi comme chaîne principale | Export Web documenté | Export Android documenté | Moteur généraliste, systèmes du jeu à construire | Très élevée ; programmation et environnement de développement à prévoir | Référence technique, mais faible adéquation actuelle au pilotage exclusivement iPhone |
| Phaser | Bibliothèque/runtime Web ; pas un éditeur visuel no-code complet | Très adapté au runtime Web | APK via emballage/hôte Android à concevoir | Aucun système RPG/Pokémon prêt à l'emploi | Très élevée ; forte dépendance au code et à l'outillage | Option d'architecture sur mesure, non prioritaire pour le workflow propriétaire |
| RPG Maker MZ | Workflow principalement ordinateur ; iPhone non démontré comme environnement de création principal | Web possible selon configuration et adaptations | Distribution Android non native/simple à démontrer | Structures RPG classiques utiles, mais limites à examiner pour monde, combat et réseau spécifiques | Moyenne à élevée selon extensions et besoins | À conserver comme référence de conception, pas candidat prioritaire actuel |
| Pokémon Studio / PSDK | Workflow et maintenance depuis iPhone non établis | Compatibilité Web non démontrée comme cible principale | APK non démontré dans l'audit | Orientation Pokémon plus spécialisée, mais architecture et compatibilité à instruire | Dépend fortement des outils, extensions et adaptations | Non présélectionné tant que Web/iPhone/Android ne sont pas démontrés |

**Éléments à ne pas confondre :**
- OpenMon historique est un projet de référence/audit, pas une preuve qu'un moteur complet prêt à livrer convient à Sunset Arise.
- OpenMon.io est un produit Unity distinct du dépôt historique.
- Kanto Open World, Tallgrass et les outils de cartes/ressources sont des références ou outils complémentaires, pas des moteurs retenus.
- Phaser est un runtime/bibliothèque, pas un éditeur no-code équivalent à GDevelop.
- DreamMist ne doit pas être retenu uniquement parce qu'il possède déjà des systèmes Pokémon : les limites documentées de contenu, de combat et de distribution doivent être résolues.

## 4. Analyse des candidats présélectionnés

### 4.1 DreamMist

**Atouts documentés**
- Orientation directe monster-catching.
- Systèmes de jeu préexistants qui peuvent réduire la quantité de logique à créer.
- Éditeur navigateur et publication Web documentés.

**Risques / portes à franchir**
- Plafond documenté de cartes additionnelles : vérifier qu'il ne bloque pas la région et son évolution.
- Système de combat rapporté comme génération III : vérifier sa compatibilité avec les règles et données réellement nécessaires à B1–B8.
- Ligue et progression complète à démontrer.
- Pipeline APK Android propre non suffisamment établi dans l'audit.
- Licence AGPL-3.0 signalée : examiner précisément les obligations si le moteur est modifié, intégré ou distribué.
- Ergonomie réelle sur iPhone non testée.
- Backend multijoueur et contrats Web/Android non présumés intégrés.

**Conclusion conditionnelle :** candidat intéressant si les limites de contenu, de combat, de distribution Android, de licence et de multijoueur peuvent être levées sans fork coûteux ou dépendance fragile.

### 4.2 GDevelop

**Atouts documentés**
- Éditeur événementiel no-code.
- Application iOS et projets cloud documentés.
- Publication Web et pipeline Android documentés.
- Workflow potentiellement le plus proche de la contrainte de création depuis téléphone.

**Risques / portes à franchir**
- Les systèmes Pokémon ne sont pas fournis comme un jeu complet.
- Le volume de logique à construire est important : données Pokémon, combat, capture, sauvegarde, progression, quêtes, cartes, événements et outils de contenu.
- Les besoins avancés peuvent nécessiter JavaScript ou extensions.
- Vérifier les limites réelles du projet à grande échelle, le versionnement, les tests et la maintenance depuis iPhone.
- Le multijoueur exige une conception et des services complémentaires ; les fonctions d'un moteur ne remplacent pas l'autorité backend.

**Conclusion conditionnelle :** candidat sérieux si le workflow iPhone est réellement praticable et si la quantité de systèmes à construire reste maintenable sans demander au propriétaire de programmer.

### 4.3 Construct 3

**Atouts documentés**
- Éditeur 2D navigateur mûr.
- Publication Web et export Android via Cordova documentés.

**Risques / portes à franchir**
- Documentation mobile orientée modifications/revues plutôt que production principale.
- Export Cordova soumis à des conditions de plan.
- Systèmes de jeu à construire.
- Dépendance potentielle à un environnement ordinateur pour les tâches lourdes.

**Conclusion conditionnelle :** utile comme comparaison, mais ne doit pas être présélectionné si le workflow iPhone ne satisfait pas le besoin principal.

## 5. Architecture backend : options indépendantes du moteur

Aucun moteur candidat ne doit être présumé fournir à lui seul les garanties requises pour les comptes, profils, sauvegardes, échanges, combats et présence. Trois familles de backend restent à comparer.

| Famille | Principe | Atouts possibles | Risques / vérifications |
|---|---|---|---|
| Backend géré / BaaS | Services gérés pour identité, base de données, stockage et fonctions serveur | Mise en route et exploitation potentiellement simplifiées ; moins d'infrastructure à administrer | Limites des transactions, fonctions temps réel, quotas, coûts à l'échelle, portabilité, règles de sécurité et dépendance fournisseur |
| Backend sur mesure | API et services métier contrôlés par le projet, avec stockage et infrastructure choisis | Contrôle des règles, transactions et évolutions ; portabilité potentiellement meilleure | Charge de développement, sécurité, disponibilité, sauvegardes, supervision, mises à jour et coûts d'exploitation plus élevés |
| Architecture hybride | Services gérés pour certaines fonctions et services métier dédiés pour opérations critiques | Peut réduire l'exploitation tout en gardant le contrôle des échanges, combats ou synchronisation | Complexité d'intégration, frontières d'autorité, cohérence des identités et observabilité distribuée |

### Capacités backend à exiger quelle que soit la famille

- Identité commune entre navigateur et Android.
- Autorisation explicite compte/profil/session.
- Maximum trois profils indépendants par compte.
- Sauvegardes versionnées, intégrité vérifiée et détection de conflits.
- Récupération sans écrasement silencieux.
- Transactions d'échange atomiques et idempotentes.
- Résultats de combat validés selon un modèle d'autorité défini.
- Présence temps réel avec liste blanche de données sociales.
- Invitations, consentement, blocage/révocation et contrôle de visibilité.
- Journalisation sans secrets ni contenu privé excessif.
- Export/récupération des données et stratégie de sortie fournisseur.
- Coûts, quotas, région d'hébergement, disponibilité et rétention documentés.

Les familles ci-dessus sont des options de conception, pas des fournisseurs choisis ni des capacités déjà vérifiées.

## 6. Sessions locales Android : sous-système séparé

Le transport local ne doit pas être confondu avec le backend en ligne.

| Option | Rôle potentiel | Points à vérifier | Position |
|---|---|---|---|
| Wi-Fi local | Hôte Android et invités sur réseau local | Découverte, permissions, isolation réseau, changement de réseau, compatibilité Android, départ de l'hôte, sécurité et fonctionnement sans Internet | Première option à étudier |
| Bluetooth | Alternative de proximité | APIs, permissions, débit, découverte, nombre de participants, stabilité, restrictions système et compatibilité entre appareils | Optionnelle, à évaluer séparément |
| Session en ligne | Présence via services distants | Connexion, latence, reconnexion, disponibilité du backend | Nécessaire pour les fonctions en ligne, mais ne remplace pas automatiquement l'hébergement local |

L'hôte local ne devient pas automatiquement autorité des sauvegardes cloud, des comptes, des échanges persistants ou des résultats compétitifs. L'invariant Présence parallèle s'applique de la même façon au local et à l'en ligne.

## 7. Critères éliminatoires et portes de décision

Une architecture candidate ne peut pas être retenue si l'un des points suivants reste impossible ou non maîtrisé :

| Porte | Preuve requise avant validation | Conséquence si échec |
|---|---|---|
| G-01 — Workflow propriétaire | Parcours réaliste de création, modification, sauvegarde et reprise depuis iPhone, sans imposer au propriétaire d'écrire du code | Élimination ou changement de workflow explicitement accepté |
| G-02 — Aventure complète | Démonstration que cartes, collisions, événements, PNJ, quêtes, combats et progression peuvent couvrir les spécifications sans limite structurelle bloquante | Élimination du moteur ou adaptation du périmètre à faire valider |
| G-03 — Web mobile | Publication et exécution d'un parcours représentatif sur navigateurs mobiles et desktop | Élimination |
| G-04 — Android | Chaîne de distribution APK propre, installation, mise à jour et accès aux fonctions nécessaires | Élimination de l'architecture finale si aucune solution d'emballage fiable n'existe |
| G-05 — Sauvegardes | Persistance durable, reprise après interruption, versionnement et conflits sans perte silencieuse | Élimination de la solution de persistance |
| G-06 — Backend multijoueur | Contrats communs Web/Android et autorité suffisante pour échanges, combats et présence | Élimination de la conception backend proposée |
| G-07 — Présence parallèle | Preuve de séparation des campagnes malgré la présence dans un espace visuel partagé | Élimination absolue |
| G-08 — Sécurité et confidentialité | Modèle d'autorisation, transactions, secrets, données privées, rétention et récupération documentés | Blocage de validation |
| G-09 — Licence et pérennité | Droits d'utilisation, modification, distribution et plan de maintenance compris | Élimination ou acceptation explicite du risque par le propriétaire |
| G-10 — Coût et exploitation | Coût initial et récurrent estimé, quotas et charge d'administration compatibles avec les moyens du projet | Révision ou élimination |

Une capacité annoncée dans une documentation ou une page marketing ne satisfait pas à elle seule une porte de validation. Les preuves doivent être adaptées au cas d'usage Sunset Arise.

## 8. Matrice des preuves à préparer — sans exécuter les tests

| ID | Preuve future | Candidats concernés | Critère de réussite conceptuel |
|---|---|---|---|
| POC-01 | Ouvrir, éditer, versionner et restaurer un projet depuis le workflow iPhone/cloud prévu | DreamMist, GDevelop, Construct 3 | Le propriétaire peut accomplir les tâches essentielles sans code |
| POC-02 | Créer une carte, collisions, transitions et interactions | Moteurs présélectionnés | Architecture de carte extensible, édition maintenable |
| POC-03 | PNJ, dialogue conditionnel, événement et quête | Moteurs présélectionnés | Les états et événements restent testables et persistants |
| POC-04 | Données Pokémon et combat représentatif B1–B8 | Moteurs présélectionnés | Règles séparées de l'affichage et couverture des spécifications |
| POC-05 | Sauvegarder, interrompre, relancer et récupérer | Runtime + stockage | Aucune révision valide perdue |
| POC-06 | Compte créé sur Android, connexion sur Web, puis parcours inverse | Backend + clients | Identité commune et profils isolés |
| POC-07 | Synchronisation concurrente et interruption | Backend + stockage | Conflit détecté, restauration possible |
| POC-08 | Échange avec interruption à chaque étape sensible | Backend d'échange | Transfert des deux côtés ou aucun, sans duplication |
| POC-09 | Combat en ligne entre clients Web/Android | Backend + runtime | Résultat cohérent, règles et déconnexion définies |
| POC-10 | Présence parallèle entre deux campagnes divergentes | Runtime + présence | Avatars visibles ; aucune progression narrative partagée |
| POC-11 | Session locale Android par Wi-Fi | Client Android + transport local | Découverte/reconnexion et isolation des campagnes |
| POC-12 | Évaluation Bluetooth distincte | Client Android + transport local | Faisabilité mesurée et intérêt comparé au Wi-Fi |
| POC-13 | Export APK, installation et mise à jour | Chaîne Android | Livraison reproductible et documentée |
| POC-14 | Mesures mémoire, fluidité, chargement et coût | Candidats retenus | Seuils définis par le propriétaire puis mesurés sur appareils cibles |

**Statut de toutes les lignes POC : à préparer uniquement.** Aucune preuve n'a été exécutée et aucun prototype n'est autorisé par cette matrice.

## 9. Registre comparatif des risques majeurs

| Risque | DreamMist | GDevelop | Construct 3 | Mesure architecturale |
|---|---|---|---|---|
| Workflow iPhone insuffisant | À tester | À tester malgré l'avantage documentaire | Risque élevé selon documentation mobile | Parcours pratique iPhone obligatoire |
| Systèmes Pokémon incomplets | Risque réduit au départ, limites spécifiques connues | Risque élevé : systèmes à construire | Risque élevé : systèmes à construire | Prototype fonctionnel représentatif après autorisation |
| Web mobile | Documenté, à éprouver sur jeu réel | Documenté, à éprouver | Documenté, à éprouver | Matrice appareils/navigateurs |
| APK Android | Pipeline insuffisamment établi | Pipeline documenté, à éprouver | Cordova documenté et conditionné | Build/install/update réels |
| Multijoueur | Backend externe à instruire | Backend externe à instruire | Backend externe à instruire | Contrats et autorité indépendants du moteur |
| Sauvegardes multiplateformes | À intégrer/valider | À concevoir/intégrer | À concevoir/intégrer | Service de profil/sauvegarde indépendant |
| Licence / dépendance | AGPL-3.0 signalée | Conditions du moteur/services à vérifier | Modèle de licence/plan à vérifier | Revue juridique et coût actualisé |
| Charge de maintenance | Risque de fork/limites moteur | Risque de forte logique spécifique | Risque de logique spécifique et workflow | Documentation, tests automatisés et formats portables |

## 10. Orientation provisoire — sans décision de sélection

Sur les seules preuves documentaires actuellement disponibles :

1. **DreamMist** mérite une étude ciblée des blocages fonctionnels et de distribution, car ses systèmes spécialisés pourraient réduire le travail de base. Il ne peut pas être recommandé définitivement tant que les limites de cartes, de combat, de Ligue, d'APK, de licence et de multijoueur ne sont pas résolues.
2. **GDevelop** mérite une étude ciblée du workflow iPhone et de la charge de construction des systèmes Pokémon. C'est le candidat le plus prometteur sur le papier pour le pilotage no-code mobile, mais pas nécessairement le moins coûteux en logique de jeu.
3. **Construct 3** reste un comparateur secondaire pour vérifier si son éditeur et son export répondent réellement au workflow et à la distribution demandés.
4. **Godot et Phaser** restent des références de solutions plus techniques/sur mesure ; leur adéquation au workflow sans code depuis iPhone paraît faible à ce stade.
5. **Backend** : conserver les trois familles (géré, sur mesure, hybride) ouvertes jusqu'à l'audit multijoueur IA2 et à une comparaison des coûts, transactions, temps réel, portabilité et sécurité.
6. **Wi-Fi local** : maintenir comme axe prioritaire d'étude séparé ; ne pas promettre la compatibilité avant preuve. Bluetooth reste optionnel.

Cette orientation n'est ni un classement définitif ni un choix du propriétaire.

## 11. Informations à obtenir avant la décision

- Rapport IA2 dédié à la faisabilité multijoueur et multiplateforme, après son GO explicite.
- Fichiers scénario et Pokédex régional du propriétaire, lorsqu'ils seront transmis.
- Appareils et versions minimales réellement visés.
- Budget acceptable pour hébergement, outils, abonnements et maintenance.
- Tolérance du propriétaire à un workflow partiellement assisté par ordinateur/cloud si certaines tâches sont impossibles sur iPhone.
- Seuils cibles de joueurs par session, latence, taille des sauvegardes, disponibilité et coûts.
- Revue des licences et conditions de distribution applicables aux candidats retenus.

## 12. Décisions qui restent réservées au propriétaire

Aucune décision n'est prise ici concernant :
- le moteur ou runtime ;
- le backend ou son fournisseur ;
- le stockage, la base de données ou le protocole réseau ;
- le nombre maximal de joueurs par session ;
- l'inclusion définitive du Bluetooth ;
- les seuils chiffrés de performance, de coût et de latence ;
- l'acceptation d'un workflow qui nécessiterait ponctuellement un ordinateur ;
- le lancement d'une preuve de concept.

## 13. Statut et prochaine étape

Cette matrice rapproche l'audit moteur/workflow IA2 des exigences et de l'architecture logique déjà documentées. Elle ne remplace pas l'audit multijoueur indépendant encore en attente du GO du propriétaire.

**Aucun moteur, backend, fournisseur ou protocole n'est sélectionné. Aucun code, prototype, test, déploiement ou import d'assets n'est autorisé.**

Étape suivante recommandée : recevoir l'audit IA2 multijoueur après autorisation explicite, puis conduire une revue croisée des deux audits et de cette matrice afin de préparer une proposition d'architecture cible et une liste courte de preuves de concept à soumettre au propriétaire.


## 14. Comparaison backend approfondie après les audits IA2

Les rapports IA2 multijoueur et revue indépendante sont désormais disponibles. Cette section complète la comparaison des familles de backend sans modifier la référence provisoire approuvée en DEC-24.

### 14.1 Comparaison par capacité

| Candidat | Identité Web/Android | Données et transactions | Synchronisation hors ligne | Temps réel / présence | Limite déterminante pour Sunset Arise | Statut |
|---|---|---|---|---|---|---|
| Nakama | Authentification et sessions de jeu documentées ; parcours exact à vérifier | Storage, contrôles de version et écritures transactionnelles par lot documentés | Le protocole de sauvegarde et la gestion des conflits restent à construire | Matchs autoritaires, matchmaking et présence documentés | Le runtime TypeScript Goja/ES5 n'est pas Node.js ; Showdown ne peut pas y être exécuté directement ; règles métier Sunset Arise à construire | Référence provisoire DEC-24, non validée |
| Supabase | Supabase Auth et SDK Web/Android documentés | PostgreSQL, RLS et transactions offrent une base relationnelle adaptée aux opérations métier sous réserve de conception | Pas de synchronisation offline multi-appareil complète fournie automatiquement | Realtime/Presence/Broadcast documentés | Le client doit concevoir cache, journal, versions, conflits, reprise et autorité ; coûts/quotas à modéliser | Candidat de comparaison, non sélectionné |
| Firebase | Firebase Authentication Web/Android documenté | Firestore et Realtime Database documentent stockage et transactions selon leurs modèles | Firestore propose cache et persistance offline ; la résolution concurrente d'un même document suit « dernière écriture gagnante » ; transactions RTDB en attente non conservées après redémarrage | Realtime Database fournit présence et mécanismes de déconnexion ; Firestore propose écoute temps réel | Last-write-wins ne suffit pas pour la progression de campagne ; les transactions offline ne remplacent pas un journal transactionnel métier | Candidat de comparaison, non sélectionné |
| Service métier dédié | Dépend du service d'identité choisi | Contrôle fin possible sur les machines d'état et transactions | À construire entièrement ou à combiner avec un stockage géré | Transport et présence à fournir ou intégrer | Charge de développement, sécurité, disponibilité, supervision et maintenance plus élevée | Option d'architecture, pas un fournisseur |

### 14.2 Ce que les audits permettent de conclure

1. Aucun candidat ne fournit automatiquement l'ensemble des règles Sunset Arise : trois profils maximum, sauvegardes avec conflits, échanges tout-ou-rien, autorité des combats et Présence parallèle.
2. Les capacités d'authentification multiplateforme sont documentées chez Supabase et Firebase ; le parcours réel de création APK puis connexion Web n'a pas été testé.
3. Nakama dispose de primitives de stockage versionné et de transactions par lot ; cela ne prouve pas à lui seul la transaction métier complète d'un échange entre deux profils.
4. Firestore offline ne doit pas être assimilé à une résolution sûre des conflits de campagne.
5. Le temps réel (Presence, WebRTC, WebSocket, Match) doit être comparé séparément de l'autorité des combats.
6. Le service Node.js éventuellement requis pour Showdown doit être compté dans les coûts, l'exploitation, la supervision et la sécurité de la solution.

### 14.3 Comparaison obligatoire avant tout changement de référence

Avant de modifier DEC-24, une comparaison traçable devra préciser pour chaque candidat :
- fonctions natives et fonctions nécessitant du code métier ;
- SDK et versions exactes pour Web et Android ;
- transactions multi-ressources et contrôle concurrent ;
- gestion de révisions, conflits, reprise et stockage local ;
- limites de taille, quotas, débit, connexions et coûts ;
- sécurité, autorisation, export, suppression et portabilité ;
- région d'hébergement, latence pour les pays cibles et maintenance ;
- intégration possible avec un service de combat Node.js séparé.

**Aucun gagnant n'est désigné ici.** Nakama reste la référence provisoire approuvée par le propriétaire ; Supabase et Firebase restent des candidats de comparaison. Aucun compte, service, test, prototype ou POC n'a été créé ou exécuté.

## 15. Comparaison des modèles d'autorité de combat

La comparaison détaillée serveur autoritaire / simulation déterministe vérifiable / pair-à-pair / hybride est consignée dans `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md`.

Pour les combats en ligne officiels, compétitifs ou récompensés, la recommandation est une autorité serveur unique. Cette recommandation ne sélectionne pas à elle seule un fournisseur backend : Nakama reste la référence provisoire DEC-24, et un service Node.js distinct serait nécessaire si Showdown est retenu. L'autorité du match et le service qui commit les conséquences dans les profils sont deux responsabilités séparées.

Aucun modèle n'est encore approuvé définitivement par le propriétaire. Aucun POC, test, service ou mesure n'est lancé par cette comparaison.
