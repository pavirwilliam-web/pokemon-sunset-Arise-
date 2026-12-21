# Architecture de référence provisoire — synthèse des candidats

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Statut :** architecture de référence provisoire approuvée par le propriétaire le 21 décembre 2026 ; aucune preuve pratique exécutée et aucun composant tiers intégré.  
**Objet :** comparer les candidats par rôle et proposer une présélection conditionnelle avant toute autorisation de preuve de concept.

## 1. Conclusion exécutive

Aucun candidat unique ne couvre l'ensemble du besoin : aventure 2D Pokémon, création pilotable depuis iPhone, Web mobile/desktop, APK Android, comptes/profils/sauvegardes, échanges, combats en ligne et Présence parallèle.

La comparaison doit donc porter sur une **combinaison de composants**, sans confondre leurs rôles :

- **Moteur et workflow de création :** DreamMist, GDevelop, Construct 3, Godot, Phaser ou autres.
- **Backend de jeu et données persistantes :** Nakama, Supabase, Firebase ou services spécifiques.
- **Salles et synchronisation temps réel :** fonctions temps réel du backend retenu, ou éventuellement Colyseus si un besoin distinct le justifie.
- **Références Pokémon :** Pokémon Showdown pour la simulation de combat ; Pokémon Studio/PSDK pour les données et systèmes de fangame.
- **Réseau local Android :** Nearby Connections, Wi-Fi Direct ou réseau Wi-Fi existant ; ce sous-système reste séparé du backend en ligne.

**Présélection documentaire à approfondir, non décision :**
1. GDevelop comme candidat moteur/workflow le plus aligné sur la contrainte iPhone et les sorties Web/Android.
2. DreamMist comme alternative spécialisée Pokémon, à condition de lever les risques de plafond de cartes, règles de combat, Ligue, APK, ergonomie iPhone et licence AGPL.
3. Nakama comme candidat backend de jeu plus complet à comparer aux BaaS déjà étudiés.
4. Supabase comme alternative backend relationnelle particulièrement pertinente pour les transactions et le modèle compte/profil.
5. Colyseus uniquement si les besoins de salles/temps réel ne sont pas couverts de façon satisfaisante par le backend choisi.

Cette présélection ne vaut ni validation de compatibilité, ni choix final, ni autorisation de prototype.

## 2. Critères qui commandent la comparaison

Les portes éliminatoires restent celles de la matrice initiale :
- création et maintenance réellement praticables depuis iPhone, sans demander au propriétaire de programmer ;
- aventure 2D suffisamment riche pour les cartes, collisions, événements, PNJ, quêtes, combats, capture, progression, économie et Ligue ;
- navigateur mobile et desktop en première cible ;
- APK Android propre, maintenable et distribuable ;
- règles B1–B8 et exploration conformes aux spécifications ;
- compte commun Web/Android, trois profils indépendants maximum et synchronisation sans perte silencieuse ;
- échanges atomiques, combats en ligne et sécurité côté service ;
- Présence parallèle avec isolation absolue des campagnes ;
- licence, coûts, quotas, pérennité et charge de maintenance acceptables.

Une capacité annoncée par un fournisseur ne suffit pas : chaque porte exige une preuve sur le cas d'usage du jeu.

## 3. Comparaison des moteurs et workflows

| Candidat | Atout principal | Risque décisif | Position consolidée |
|---|---|---|---|
| **GDevelop** | Application iOS, éditeur événementiel no-code, sorties Web et Android documentées | Aucun système Pokémon complet ; grande quantité de logique spécifique ; limites/quota mobile et cloud à vérifier pour un projet volumineux | **Premier candidat workflow/moteur à éprouver** |
| **DreamMist** | Base monster-catching avec cartes, événements, PNJ, quêtes, inventaire et combats déjà présents | Limite documentaire de cartes, combats basés sur génération III, Ligue non établie, APK non démontré, iPhone non testé, licence AGPL-3.0 | **Alternative spécialisée à fort potentiel mais portes bloquantes** |
| **Construct 3** | Éditeur 2D mature dans le navigateur, exports Web et Android via Cordova documentés | Documentation mobile plutôt adaptée aux petites modifications ; abonnement et export payant ; systèmes Pokémon à construire | Comparateur secondaire, faible priorité iPhone |
| **Godot** | Moteur généraliste puissant, MIT, export Web et Android | Éditeur iPhone non disponible ; workflow desktop/cloud nécessaire ; forte charge de code | Référence technique, non alignée sur le workflow actuel |
| **Phaser** | Runtime 2D Web léger et flexible, MIT | Bibliothèque nécessitant du JavaScript/TypeScript et un outillage de développement ; APK par emballage externe | Option sur mesure si une équipe technique est disponible |
| **Pokémon Studio / PSDK** | Systèmes Pokémon et outils de données spécialisés | Runtime Ruby/LiteRGSS2 et dépendances natives ; Web/APK et workflow iPhone non démontrés ; licence propre à examiner | Référence fonctionnelle, pas moteur de livraison présélectionné |

### Lecture

GDevelop minimise le risque lié au processus de création depuis iPhone, mais transfère au projet la construction et la maintenance de presque tous les systèmes Pokémon.

DreamMist réduit potentiellement cette charge de mécanique, mais ses limites documentées peuvent contredire directement les besoins du projet. Il ne doit pas être choisi avant confrontation avec la région réelle, les combats B1–B8 et la chaîne APK.

Les autres moteurs ne deviennent pertinents que si le propriétaire accepte un workflow impliquant davantage d'outils desktop, de code ou de dépendances commerciales.

## 4. Comparaison des backends et solutions temps réel

| Solution | Couverture utile | Ce qu'elle ne résout pas automatiquement | Position consolidée |
|---|---|---|---|
| **Nakama** | Authentification, stockage, social, groupes, chat, matchmaking, salles et temps réel ; logique serveur personnalisable | Modèle de trois profils, versionnement métier, conflits de sauvegarde, échanges atomiques, règles B1–B8 et isolation Présence parallèle | **Candidat backend de jeu prioritaire à comparer** |
| **Supabase** | Auth, PostgreSQL, contraintes/transactions SQL, RLS, fonctions et Realtime | Synchronisation offline métier, arbitre de combat, machines d'état d'échange et isolation sociale propres au jeu | **Candidat backend relationnel prioritaire** |
| **Firebase** | Auth, SDK Web/Android, Firestore/Realtime Database, capacités offline et présence | Last-write-wins et limites transactionnelles à traiter ; logique métier et isolation à construire | Alternative BaaS sérieuse, à comparer sur les conflits et coûts |
| **Colyseus** | Salles, matchmaking, synchronisation d'état, reconnexion et modèle autoritaire | Authentification durable, comptes/profils, sauvegardes, transactions et administration métier complètes | **Complément ciblé éventuel**, pas remplacement complet d'un backend |
| **Backend entièrement spécifique** | Contrôle maximal des règles, transactions, combat et données | Coût de développement, sécurité, disponibilité, supervision et maintenance élevés | À éviter comme choix par défaut sans besoin non couvert |

### Nakama ou Colyseus ?

Ils ne sont pas équivalents. Nakama couvre un ensemble plus large de services de jeu. Colyseus est plus focalisé sur les salles et la synchronisation d'état.

Il ne faut pas empiler les deux par défaut. Un couple Nakama + Colyseus ajouterait deux systèmes temps réel, deux surfaces de sécurité et une complexité d'exploitation. Il ne serait justifié que si une preuve démontre un besoin précis que Nakama ne couvre pas de manière satisfaisante.

### Supabase ou Firebase ?

Supabase mérite une attention particulière pour les données relationnelles, les contraintes et les transactions d'échange. Firebase peut accélérer les SDK multiplateformes et certaines fonctions offline/présence, mais ses comportements de conflit doivent être compatibles avec l'exigence de ne jamais perdre silencieusement une sauvegarde valide.

Aucun tarif ni quota n'est figé dans cette synthèse : il dépend du nombre de joueurs, du trafic, du stockage, de la région d'hébergement et des offres en vigueur.

## 5. Projets de référence Pokémon et réutilisation ciblée

| Projet | Valeur pour Sunset Arise | Limite et décision de travail |
|---|---|---|
| **Pokémon Showdown** | Référence forte pour la simulation, les protocoles et l'architecture client/serveur des combats | Comparer précisément les écarts avec B1–B8 ; code MIT ne couvre pas les contenus Pokémon tiers ; aucune exploration/campagne |
| **Pokémon Studio / PSDK** | Référence pour structures de données, outils et systèmes de fangame | Runtime et licence ne sont pas alignés à ce stade sur Web/APK/iPhone ; inspiration documentaire seulement |
| **Project Pokeworld** | Exemple Phaser + Socket.io d'avatars synchronisés dans une aventure navigateur | Dépôt limité, maturité/maintenance et garanties métier non établies ; étude de code seulement |
| **OpenMon historique** | Référence de code d'un jeu Web Pokémon-like | Pas de studio de campagne no-code ; travaux d'adaptation et droits à vérifier |
| **OpenMon.io** | Framework Unity commercial annoncé pour jeux monster-catching | Produit distinct du dépôt historique ; disponibilité, prix, workflow iPhone et Web à confirmer |

La réutilisation de code ou de ressources nécessite une revue distincte de la licence, de la provenance et des droits de chaque élément. Les licences de code ne couvrent pas automatiquement les graphismes, sons, marques ou données Pokémon.

## 6. Combinaison retenue comme référence provisoire

Le propriétaire a approuvé la combinaison suivante comme base de travail le 21 décembre 2026 :

- **GDevelop** : moteur/client principal envisagé pour l'aventure, l'interface et les distributions Web puis Android. Le workflow iPhone, les systèmes Pokémon complexes et les exports restent à prouver.
- **Nakama** : backend de référence provisoire pour identité, profils, stockage et services multijoueurs. Les règles métier, transactions, autorité des combats, sécurité, hébergement et coûts restent à concevoir et vérifier.
- **Pokémon Showdown** : candidat à l'étude pour réutiliser/adopter une partie du simulateur de combat. Il ne constitue ni le moteur d'aventure ni un composant intégré. Les écarts avec B1–B8, l'adaptation, les dépendances et les droits sur le code et les contenus doivent être examinés séparément.

Cette approbation est une décision de cadrage réversible, non une preuve de compatibilité ni une validation technique finale. Supabase demeure une solution de repli à réexaminer si Nakama échoue sur les besoins ou les coûts. DreamMist reste une alternative moteur si GDevelop échoue aux critères éliminatoires. Colyseus n'est pas ajouté par défaut afin d'éviter un doublon temps réel ; il ne sera reconsidéré que sur besoin démontré.

Aucune dépendance n'a été clonée, forkée, copiée, importée ou intégrée. Aucun prototype, POC, test pratique, déploiement ou développement n'est autorisé par cette décision.

## 7. Combinaisons alternatives et points de comparaison

Ces combinaisons sont des scénarios d'étude, pas des architectures approuvées.

### A — GDevelop + Nakama

**Pourquoi l'étudier :** association cohérente entre workflow de création iPhone/no-code et backend de jeu couvrant identité, stockage, social et temps réel.

**Risques :** quantité élevée de systèmes Pokémon à construire dans GDevelop ; besoin de définir et coder la logique serveur Nakama ; coût et quotas des services d'hébergement ; preuve de la taille de projet et du workflow mobile.

**Statut :** combinaison de présélection la plus cohérente au regard des contraintes de workflow et du multijoueur, mais non testée.

### B — GDevelop + Supabase

**Pourquoi l'étudier :** même avantage de workflow GDevelop, avec un backend relationnel adapté aux profils, versions de sauvegarde et transactions métier.

**Risques :** présence, matchmaking et sessions de combat nécessitent une conception complémentaire ; arbitre de combat et machines d'état restent à développer ; offline métier non fourni automatiquement.

**Statut :** alternative sérieuse, surtout si les transactions relationnelles et la simplicité de données priment.

### C — DreamMist + backend indépendant (Nakama ou Supabase)

**Pourquoi l'étudier :** réutiliser le plus possible des systèmes Pokémon existants tout en externalisant les comptes et fonctions en ligne.

**Risques :** résoudre d'abord le plafond de cartes, l'écart de combat, la Ligue, la sauvegarde cloud, le pipeline APK et les contraintes AGPL ; intégration du runtime et du backend non démontrée.

**Statut :** conditionné à la levée de plusieurs portes potentiellement éliminatoires. Ne pas investir dans le backend avant de savoir si le moteur peut livrer l'aventure.

### D — Phaser + Nakama ou Supabase

**Pourquoi l'étudier :** contrôle fin du runtime Web et des contrats techniques, formats de données portables et backend indépendant.

**Risques :** demande une chaîne de développement avec programmation et outillage ; inadéquation avec le pilotage sans code depuis iPhone ; APK à emballer et maintenir.

**Statut :** scénario technique de référence, non prioritaire dans les contraintes actuelles du propriétaire.

### E — GDevelop + Nakama + Colyseus

**Pourquoi l'étudier :** uniquement si Nakama ne répond pas à un besoin précis de salles ou de synchronisation d'état.

**Risques :** duplication de capacités temps réel, authentification et autorisations à relier, opérations distribuées, coûts et maintenance supplémentaires.

**Statut :** ne pas retenir sans preuve d'un manque fonctionnel précis.

## 8. Réseau local Android

Ce sujet reste indépendant des combinaisons de backend en ligne :
- **Nearby Connections** : piste d'étude pour découverte et connexion de proximité Android.
- **Wi-Fi Direct** : option si le projet doit contrôler la création du réseau P2P.
- **NSD/mDNS + transport réseau** : option si les appareils sont déjà sur le même Wi-Fi.
- **Bluetooth** : option secondaire, à étudier séparément ; ne pas en faire une exigence Web.

L'hôte local reste non fiable du point de vue des sauvegardes cloud, échanges persistants et résultats compétitifs. L'isolation des campagnes doit être respectée même dans une session locale.

## 9. Portes de validation et ordre de preuve

Ordre recommandé pour une phase future, seulement après autorisation spécifique :

1. **Porte moteur/workflow :** comparer sur un petit périmètre représentatif GDevelop et DreamMist ; vérifier d'abord édition iPhone, création de carte, événements, sauvegarde, limites et export.
2. **Porte systèmes Pokémon :** comparer un combat B1–B8, les données, les captures, la progression et un enchaînement d'arène/Ligue ; mesurer les écarts réels.
3. **Porte Web/Android :** publier un parcours représentatif Web mobile/desktop puis produire, installer et mettre à jour un APK.
4. **Porte backend :** comparer Nakama et Supabase sur identité, trois profils, sauvegarde versionnée, conflit, transaction d'échange et contrôle d'accès.
5. **Porte temps réel :** vérifier combat, présence parallèle, reconnexion et charge ; n'ajouter Colyseus que si un besoin n'est pas couvert.
6. **Porte réseau local :** tester séparément Nearby Connections, Wi-Fi Direct ou réseau Wi-Fi existant ; Bluetooth seulement ensuite si utile.
7. **Porte coûts/licences :** actualiser prix, quotas, hébergement, licences, dépendances et conditions de distribution.

Le scénario et le Pokédex régional restent nécessaires pour valider la capacité réelle de DreamMist en nombre de lieux, cartes et données. Ils ne doivent pas être inventés pour cette comparaison.

## 10. Arbitrages réservés au propriétaire

La décision finale reste réservée au propriétaire, notamment :
- priorité entre systèmes Pokémon déjà fournis et workflow de création iPhone ;
- acceptation éventuelle d'un outil ou d'une opération nécessitant ponctuellement un ordinateur ;
- choix moteur/runtime ;
- choix backend et budget récurrent ;
- nombre maximal de joueurs par session ;
- périmètre offline et sessions locales ;
- maintien ou non du Bluetooth ;
- seuils de performance et appareils minimums.

## 11. État et limites

- Comparaison fondée sur les documents du dépôt et les audits documentaires disponibles au 21 décembre 2026.
- Aucune vérification pratique sur iPhone, Safari, Android ou appareils réels.
- GDevelop et Nakama sont approuvés comme référence provisoire ; la validation technique reste en attente.
- Aucun dépôt tiers cloné, forké, copié ou intégré.
- Aucun code, prototype, POC, test, déploiement, achat, abonnement ou import d'assets effectué.
- Scénario/Pokédex régional toujours en attente.
- Les POC restent bloqués jusqu'à une autorisation explicite du propriétaire.

## 12. Documents sources du projet

- `ARCHITECTURE_CANDIDATE_COMPARISON_MATRIX.md`
- `OPEN_SOURCE_PROJECTS_REUSE_AUDIT.md`
- `IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md`
- `IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md`
- `ARCHITECTURE_IA2_MULTIPLAYER_RECONCILIATION.md`
- `CLIENT_SERVICE_CONTRACTS.md`
- `TECHNICAL_REQUIREMENTS_MATRIX.md`
- `ARCHITECTURE_DECISION_REGISTER.md`

---

**Conclusion :** la référence provisoire approuvée est GDevelop + Nakama, avec Pokémon Showdown étudié uniquement comme candidat à adaptation de la simulation des combats. GDevelop doit encore passer les portes du workflow iPhone, des systèmes Pokémon et des exports ; Nakama doit être vérifié sur les besoins métier, la sécurité et les coûts ; Showdown doit être comparé aux règles B1–B8 et à la portée exacte des licences. DreamMist et Supabase restent des solutions de repli documentées. Aucune intégration ni preuve pratique n'a été réalisée.
