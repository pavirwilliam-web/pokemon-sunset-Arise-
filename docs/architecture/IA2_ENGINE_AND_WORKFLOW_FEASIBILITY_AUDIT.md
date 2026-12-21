# Audit indépendant IA2 — faisabilité des moteurs et du workflow

Date : 21 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : audit documentaire et inspection de dépôts publics ; **aucun logiciel installé, aucun essai d'édition sur iPhone, aucun prototype, aucune compilation ni test d'exécution Sunset Arise**.  
Mission reçue : comparer les moteurs/outils et le workflow iPhone/Web/Android, sans choisir le moteur à la place du propriétaire.

## 1. Résumé exécutif

La contrainte déterminante n'est pas seulement de pouvoir exécuter un RPG 2D dans un navigateur. Il faut aussi pouvoir **créer et maintenir un projet riche depuis un iPhone**, sans imposer au propriétaire d'écrire du code, puis distribuer une version Web et éventuellement un APK Android.

À la date de cet audit, trois familles se distinguent :

1. **DreamMist** : le candidat qui fournit le plus directement un jeu monster-catching et un éditeur navigateur spécialisés. Il possède déjà des systèmes Pokémon, d'histoire, de quêtes, d'événements et de sauvegarde. Ses limites fonctionnelles (notamment le plafond documenté de 40 cartes additionnelles, les combats de génération III et la Ligue non démontrée) peuvent cependant être éliminatoires pour Sunset Arise.
2. **GDevelop** : l'alternative la plus intéressante pour le workflow de création depuis téléphone. Son éditeur événementiel no-code, son application iOS, ses projets cloud et ses services de build/export Web et Android sont documentés. En revanche, il ne fournit pas un RPG Pokémon prêt à l'emploi : les systèmes de cartes Pokémon, de combat, de sauvegarde de campagne, de progression et de données doivent être assemblés, configurés ou développés. Une partie de la logique avancée peut nécessiter JavaScript.
3. **Construct 3** : un éditeur 2D navigateur mûr, export Web et Android via Cordova, avec interface mobile. Sa documentation dit explicitement que le mobile convient plutôt aux petites modifications/revues qu'au travail principal ; l'export Cordova nécessite un plan payant. Il constitue un candidat secondaire, surtout si l'édition sur iPhone s'avère supportable en pratique.

**Conclusion provisoire : ne pas adopter un moteur maintenant.** Les candidats prioritaires à une future preuve de concept sont DreamMist et GDevelop, avec Construct 3 en solution de comparaison. Le premier risque est la capacité fonctionnelle de DreamMist à couvrir le jeu complet ; le second est la quantité de systèmes Pokémon à construire dans GDevelop. Le test réel sur iPhone et la sauvegarde longue durée restent des portes obligatoires.

Le rapport n'est pas une décision de direction. Il fournit des critères de sélection et des questions à trancher après réception des fichiers du scénario et du Pokédex régional.

## 2. Cadre d'évaluation et méthode

### 2.1 Besoins de référence

Les exigences proviennent des documents déjà présents dans le dépôt :
- `docs/architecture/ARCHITECTURE_PHASE_WORKPLAN.md` ;
- `docs/architecture/TECHNICAL_REQUIREMENTS_MATRIX.md` ;
- `docs/CHARTER.md` ;
- `docs/GLOBAL_INVENTORY_AND_ROADMAP.md` ;
- `docs/DREAMMIST_AUDIT.md` ;
- `docs/OPENMON_AUDIT.md` ;
- `docs/KANTO_OPEN_WORLD_AUDIT.md` ;
- `docs/DESKTOP_ENGINES_AUDIT.md` ;
- `docs/DATA_AND_MAP_TOOLS_AUDIT.md`.

Le jeu cible est une aventure Pokémon 2D classique, non roguelike, avec région et cartes originales, PNJ, événements, quêtes, exploration, combats simples/doubles, capture, progression, économie, arènes, Ligue et fin scénarisée. Le navigateur mobile est la première cible. L'iPhone est l'environnement principal de pilotage de la création. Un APK Android propre est un objectif ultérieur. Le scénario et le Pokédex régional sont en attente de réception : aucune donnée de lieu, d'espèce régionale, de personnage ou de quête n'est inventée dans ce rapport.

### 2.2 Légende des preuves

- **CONFIRMÉ DOCUMENTAIREMENT** : indiqué dans la documentation officielle ou la documentation du projet source consultée.
- **CONFIRMÉ DANS LE CODE** : présent dans le code ou la structure du dépôt source inspecté.
- **OBSERVÉ** : constaté par un essai d'exécution réel. Aucun candidat n'a été testé dans cette mission.
- **PARTIEL** : capacité documentée mais incomplète, limitée ou dépendante d'une configuration.
- **À TESTER** : faisabilité plausible mais pas démontrée dans les conditions du projet.
- **NON COUVERT** : absent ou incompatible avec le besoin tel qu'il est documenté.
- **RISQUE** : limite de licence, maintenance, coût, pérennité, stockage, workflow ou dépendance.

La présence d'un module, d'une fonction ou d'un exemple n'établit pas à elle seule qu'une campagne longue et complète fonctionnera. Les capacités « documentées » ne sont pas présentées comme des essais réalisés.

### 2.3 Sources et instantané des dépôts

Les projets publics ont été consultés en lecture seule. Les instantanés suivants ont été relevés dans l'API GitHub le 21 décembre 2026 :
- DreamMist, dépôt `MihirJaiswal/dream-mist`, branche `main`, HEAD `ea665fda728edd5396fe3145050c7dd11ae131bb`, commit du 5 décembre 2026 ; licence déclarée AGPL-3.0.
- OpenMon historique, dépôt `MickaelVanhoutte/openmon`, branche `master`, HEAD `01709fccfefcc34585b2e704d50b9000baefd52b`, commit du 11 mars 2026. Plusieurs branches expérimentales et branches Renovate sont également visibles ; elles ne sont pas automatiquement considérées comme livrables stables.
- GDevelop, dépôt `4ian/GDevelop`, branche `master`, HEAD `99b51a0f1eed901cfbc1fc2d5dea8a38e321aeaf`, commit du 20 décembre 2026.
- Phaser, dépôt `phaserjs/phaser`, branche `master`, HEAD `f23171b8caf432b53c2600fe4bfdb40a608ea08e`, commit du 10 décembre 2026 ; licence déclarée MIT.
- Godot, dépôt `godotengine/godot`, branche `master`, HEAD `1c20993ef3873430525f437aba20de7a7996c312`, commit du 18 décembre 2026 ; licence déclarée MIT.

Les dates de commits donnent un repère, pas une garantie de support, de qualité ou de fréquence future. Les sites, offres et plans tarifaires peuvent changer ; les tarifs exacts doivent être revérifiés au moment de l'achat, avec le pays de facturation réel.

## 3. Comparaison synthétique

| Candidat | Nature réelle | Édition depuis iPhone | Web | APK Android | Systèmes Pokémon préexistants | Verdict de faisabilité |
|---|---|---|---|---|---|---|
| DreamMist | Studio/éditeur et moteur navigateur spécialisé monster-catching | Éditeur mobile annoncé/documenté ; ergonomie iPhone non testée | Jeu et publication navigateur documentés | Pas de pipeline APK natif suffisamment établi dans l'audit | Élevés pour une base génération III ; couverture moderne partielle | Premier candidat à tester pour la richesse Pokémon ; plafond de cartes et Ligue à résoudre |
| GDevelop | Moteur 2D/3D événementiel no-code, app mobile et éditeur Web/desktop | App iOS documentée ; édition téléphone annoncée ; confort sur iPhone à tester | Export HTML5 et hébergement gd.games documentés | Build cloud APK/AAB documenté | Aucun système Pokémon complet livré par défaut ; extensions et événements disponibles | Meilleur candidat de workflow iPhone, mais gros travail de construction des systèmes |
| Construct 3 | Éditeur 2D propriétaire dans le navigateur | Utilisable sur mobile, mais documentation recommande usage léger et appareil plus grand | Export HTML5 documenté | Cordova et service de build, plans payants | Pas de systèmes Pokémon prêts à l'emploi | Candidat secondaire ; coût récurrent et limites de productivité mobile |
| Godot | Moteur généraliste open source | Pas d'éditeur iOS ; éditeur Android natif ; web editor mobile peu adapté | Export Web documenté | Export Android documenté | Pas de systèmes Pokémon natifs | Moteur techniquement puissant, workflow propriétaire incompatible sans relais ordinateur/cloud |
| Phaser | Framework 2D JavaScript/TypeScript | Pas d'éditeur de jeu intégré ; IDE/code et workflow Git nécessaires | Cible native du framework | Emballage par outil tiers (ex. Capacitor), pas export APK natif Phaser | Aucun système Pokémon prêt à l'emploi | Bonne base technique Web pour équipe de développement, mauvais outil de création sans code |
| RPG Maker MZ | Éditeur RPG propriétaire desktop | Non adapté à une édition iPhone | Export navigateur documenté | Pas d'export Android natif direct dans les formats officiels indiqués | Systèmes RPG classiques, mais logique Pokémon spécifique à construire | Référence de structure RPG ; pas le flux de production souhaité |
| Pokémon Studio / PSDK | Kit spécialisé fangame Pokémon, outils desktop | Non | Jeu navigateur non établi | Pipeline APK non établi dans les sources auditées | Élevés, avec nombreuses mécaniques Pokémon | Référence fonctionnelle, pas un workflow iPhone/Web |
| OpenMon historique (MickaelVanhoutte) | Jeu web existant, pas studio de création | Non démontré | Jeu navigateur/PWA documenté | Emballage natif non établi | Systèmes Pokémon-like dans le jeu existant | Référence de code, pas base no-code de campagne |
| Kanto Open World | Projet d'exploration navigateur basé sur Kanto | Non | Oui, comme projet de référence | Non établi | Exploration et cartes FireRed ; pas moteur de campagne original | À garder comme référence de cartes/overworld, pas fondation |

## 4. Étude des candidats prioritaires

### 4.1 DreamMist

**Nature et état**
- Dépôt : https://github.com/MihirJaiswal/dream-mist
- Site : https://dreammist.games/
- Guide agents : https://dreammist.games/agents.md
- Documentation de limites : https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/limits.mdx
- Le dépôt se présente comme un navigateur/éditeur de jeux de type monster-catching. Le README décrit Next.js/React, PixiJS, TypeScript et Supabase.
- HEAD observé : `ea665fda728edd5396fe3145050c7dd11ae131bb` (5 décembre 2026). La dernière modification visible mentionne des corrections de bugs/performance, de sauvegarde cloud, d'import de villes et d'interface. Cela indique une activité récente à cette date, mais pas une garantie de pérennité.

**Capacités documentées ou vérifiées dans le code par l'audit local précédent**
- Éditeur de cartes, entités, PNJ, dresseurs et contenu de jeu.
- Import/export structuré `.city.json` et flux de génération par agent décrit dans `public/agents.md`.
- Cartes en couches, collisions, portes, points d'apparition, zones de rencontres, météo et heure.
- Étapes d'histoire, quêtes secondaires, PNJ conditionnels, scripts et récompenses.
- Actions d'événement repérées : dialogues, déplacements, orientation, attente, combats, dons d'objets/Pokémon/argent, soin, starter, progression d'étape, téléportation, questions et conditions ciblées.
- Équipe, PC/stockage, inventaire, capture, évolution, expérience et combats simples/doubles sont annoncés ou documentés.
- Site de jeu et éditeur utilisables dans un navigateur selon la documentation.

**Limites majeures pour Sunset Arise**
1. **Cartes :** la documentation indique un maximum de 40 cartes additionnelles intérieures et extérieures dans le tableau correspondant, en plus de la carte extérieure principale. La région complète doit être confrontée à ce plafond dès que le scénario et la liste des lieux seront reçus. Le plafond peut être éliminatoire si la région nécessite plus de cartes.
2. **Combats :** le moteur est basé sur les règles de génération III. La présence annoncée de 1 025 espèces ne prouve pas la disponibilité des mécaniques de toutes les générations. La documentation de combat reconnaît que certaines capacités n'ont pas encore d'effet mécanique.
3. **Ligue :** badges et arènes sont documentés ; un système natif Conseil 4 / Champion / progression de Ligue / fin de campagne n'est pas établi. L'enchaînement de combats via scripts reste une hypothèse à tester.
4. **Scripts :** le catalogue d'actions est utile mais borné. Il ne faut pas supposer l'existence de variables/flags universels, de scripts arbitraires ou de tout système d'événements complexe sans lecture du code et preuve.
5. **Sauvegarde :** sans configuration Supabase, sauvegarde locale navigateur ; les données peuvent disparaître après effacement du navigateur ou navigation privée. Le cloud dépend d'un service et d'une configuration externes. Quotas, tarifs et politique de conservation de l'instance hébergée n'ont pas été certifiés.
6. **iPhone :** commandes tactiles du jeu et gestes tactiles de l'éditeur documentés, mais aucun test physique Safari iOS, import de gros fichiers ou correction d'une campagne depuis iPhone n'a été fait.
7. **Android :** aucun flux officiel APK signé suffisamment documenté dans les éléments consultés ; le jeu navigateur ne doit pas être confondu avec un paquet Android natif.
8. **Licence :** code AGPL-3.0. Les ressources Pokémon/Emerald, graphismes, sons et données tierces ne sont pas automatiquement couvertes par cette licence. L'obligation de mise à disposition du code correspondant lors d'une utilisation modifiée en service réseau doit être étudiée avant une adaptation hébergée.

**Adéquation :** forte pour réduire la quantité de systèmes Pokémon à construire ; moyenne/faible sur la marge d'extension, le nombre de cartes et l'alignement avec les règles de combat spécifiées B1–B8. C'est le candidat à confronter en premier à la liste des lieux et à une batterie de combats représentatifs.

**Statut :** CONFIRMÉ DOCUMENTAIREMENT / CONFIRMÉ DANS LE CODE pour plusieurs systèmes ; À TESTER sur iPhone, sauvegardes longues, Ligue, limites de cartes et Android ; RISQUE AGPL et dépendance cloud.

### 4.2 GDevelop

**Nature et état**
- Site : https://gdevelop.io/
- Dépôt : https://github.com/4ian/GDevelop
- Documentation : https://wiki.gdevelop.io/gdevelop5/
- L'éditeur et moteur sont présentés comme open source MIT. Le dépôt était activement mis à jour au 20 décembre 2026 (HEAD `99b51a0f1eed901cfbc1fc2d5dea8a38e321aeaf`).
- Une application GDevelop pour iOS est officiellement annoncée ; elle permet de créer des projets, ouvrir les projets cloud et exporter depuis l'application. La documentation marketing précise que l'iPhone fonctionne mais qu'un iPad offre un meilleur confort.

**Capacités documentées**
- Moteur 2D/3D avec éditeur de scènes, objets, comportements, événements et extensions.
- Système d'événements sans code fondé sur conditions/actions, sous-événements et feuilles d'événements réutilisables.
- Extensions communautaires et création d'extensions dans le projet.
- Blocs JavaScript utilisables dans les feuilles d'événements pour les algorithmes ou systèmes plus complexes.
- Application mobile iOS et projets cloud.
- Publication Web et plateforme gd.games ; export Android par build cloud avec sortie APK ou AAB.
- Les offres publiques affichent une offre gratuite avec quotas, et des abonnements qui augmentent le stockage cloud, les quotas de publication et les services. La page consultée affiche notamment Silver à 7,99 USD/mois et Gold à 13,99 USD/mois ; ces prix peuvent varier par région, taxes, période de facturation et date. Les conditions doivent être relues au moment de l'abonnement.

**Limites pour Sunset Arise**
- GDevelop n'est pas un moteur Pokémon préconfiguré. Il ne fournit pas à lui seul les règles de combat B1–B8, les formules Pokémon, les captures, les évolutions, le PC, les rencontres, la Ligue ou une campagne Pokémon prête.
- Le système d'événements permet une grande partie des interactions, mais un projet aussi riche devra être structuré en extensions, fonctions, données et composants réutilisables. L'usage de JavaScript peut devenir nécessaire ; il serait alors préférable de faire développer ces modules par l'assistant ou un environnement cloud plutôt que demander au propriétaire de programmer sur téléphone.
- La gestion d'une grande région, des cartes multiples, du chargement progressif, des événements persistants et des sauvegardes doit être conçue ; elle ne découle pas automatiquement du fait que GDevelop accepte des scènes.
- La persistance locale et la synchronisation cloud du jeu doivent être spécifiées et testées. Le stockage de projets dans le cloud GDevelop ne signifie pas que la progression des joueurs est automatiquement sauvegardée dans le cloud.
- Les quotas d'offres, la capacité de build, les limites de stockage, la disponibilité du service et les prix sont des dépendances commerciales. Les conditions exactes du compte doivent être vérifiées avant de bâtir le pipeline autour de ces services.

**Adéquation :** très bonne pour le workflow de création mobile et la publication Web/Android ; faible à moyenne pour la quantité de systèmes de jeu Pokémon à développer. C'est le meilleur candidat alternatif si DreamMist échoue sur les limites de cartes, les combats ou la Ligue.

**Statut :** CONFIRMÉ DOCUMENTAIREMENT pour l'app iOS, les événements, les extensions et les builds ; À TESTER sur iPhone avec une vraie taille de projet ; PARTIEL pour l'architecture de jeu Pokémon ; RISQUE de coût récurrent et de dépendance cloud.

### 4.3 Construct 3

**Nature et état**
- Site : https://www.construct.net/
- Documentation : https://www.construct.net/en/make-games/manuals/construct-3/
- Éditeur 2D fonctionnant dans le navigateur. Les projets utilisent un système visuel d'événements et des objets/comportements.
- La documentation « Construct on mobile » précise que l'éditeur fonctionne sur téléphone et tablette, mais que le téléphone convient surtout à une utilisation légère, à la revue et à de petites modifications ; un appareil avec clavier et souris est recommandé pour le travail principal.
- Export Web HTML5 et export Android/iOS par Cordova documentés. Le service de build peut produire un APK de test, un APK signé ou un AAB ; l'export Cordova est réservé aux plans payants.

**Forces**
- Éditeur mature, navigateur, visuel, 2D.
- Système d'événements adapté aux interactions, scènes et comportements.
- Export HTML5 avec option offline documentée.
- Pipeline Android Cordova et service de build documentés.
- Documentation mobile explicite, qui permet de ne pas confondre « ouvre sur téléphone » et « productivité optimale sur téléphone ».

**Limites**
- Licence propriétaire par abonnement ; les exports Cordova sont payants. En cas d'expiration de l'abonnement, la FAQ indique que les projets restent ouvrables dans l'édition gratuite mais ne peuvent plus être édités ni exportés.
- Le workflow mobile est officiellement limité à un usage léger. Cela ne correspond pas encore à la contrainte de maintenance complète depuis iPhone.
- Aucun système Pokémon complet n'est livré.
- Les systèmes de données, combats complexes, sauvegardes de campagne, progression et import de grandes quantités d'assets demanderaient une conception et un travail considérables.
- Le prix Personal dépend de la région et des conditions d'achat ; le prix exact pour le Gabon n'a pas été établi.

**Adéquation :** candidat secondaire si les essais démontrent que l'éditeur mobile est acceptable et que le coût récurrent est acceptable. Ne pas le retenir sur la seule base de son éditeur navigateur.

**Statut :** CONFIRMÉ DOCUMENTAIREMENT pour l'édition web, la possibilité d'usage mobile et les exports ; PARTIEL pour le workflow iPhone ; RISQUE licence par abonnement et dépendance au service de build.

## 5. Autres moteurs et références

### 5.1 Godot

- Site : https://godotengine.org/
- Documentation : https://docs.godotengine.org/en/stable/
- Licence du moteur : MIT.
- Godot possède un éditeur natif Android, mais la documentation signale des limites d'ergonomie sur les téléphones, l'absence de C#/Mono, l'absence d'éditeurs de script externes et des problèmes connus.
- La documentation des exigences indique que l'éditeur ne peut pas fonctionner sur iOS.
- Le web editor est encore en phase préliminaire et non recommandé pour la production ; il ne permet pas d'exporter le projet depuis le navigateur, ne fournit pas le débogage normal et les navigateurs mobiles n'offrent pas une expérience idéale.
- Export Web et Android disponibles. L'export iOS nécessite un ordinateur macOS avec Xcode.
- Pour une aventure 2D complexe, Godot est une base technique crédible si une équipe de développement et un environnement desktop/cloud sont disponibles. Il ne satisfait pas seul la contrainte « tout créer sur iPhone ».

**Statut :** CONFIRMÉ DOCUMENTAIREMENT pour les exports et les limites de l'éditeur ; NON COUVERT pour l'édition native iPhone ; À TESTER pour la performance du jeu exporté sur Safari mobile.

### 5.2 Phaser

- Site et documentation : https://phaser.io/oss/docs
- Dépôt : https://github.com/phaserjs/phaser
- Licence : MIT.
- Framework 2D conçu d'abord pour le navigateur, rendu Canvas/WebGL, développement en JavaScript ou TypeScript.
- La documentation dit explicitement que Phaser n'est pas un logiciel/éditeur autonome et qu'il faut écrire le jeu en JavaScript/TypeScript. Il n'existe pas d'IDE Phaser intégré au framework.
- Le packaging Android/iOS passe par des outils tiers ; Phaser ne fournit pas directement un APK signé.
- Très bon choix potentiel pour une équipe technique qui veut contrôler l'architecture Web, mais faible adéquation au propriétaire qui ne programme pas et travaille sur iPhone.

**Statut :** CONFIRMÉ DOCUMENTAIREMENT pour la cible Web 2D ; NON COUVERT pour le no-code et l'édition iPhone ; RISQUE d'effort de développement important.

### 5.3 RPG Maker MZ

- Documentation officielle : https://rpgmakerofficial.com/product/MZ_help-en/
- La documentation officielle d'export énumère Windows, macOS et navigateurs Web. Le jeu Web est hébergé sur un serveur et les exigences de lecture incluent iOS Safari et Chrome Android compatibles.
- L'export Web ne signifie pas un export APK Android natif direct. Aucun export Android natif n'est listé dans les formats officiels consultés ; un wrapper externe serait à étudier et à maintenir.
- L'éditeur est un logiciel desktop. La création depuis iPhone n'est pas un workflow cible.
- Les systèmes Pokémon modernes et la logique de combat personnalisée devraient être ajoutés via plugins et développement JavaScript ; les plugins tiers et leurs licences doivent être audités séparément.

**Statut :** CONFIRMÉ DOCUMENTAIREMENT pour le jeu Web ; NON COUVERT pour l'édition iPhone et l'export Android direct.

### 5.4 Pokémon Studio / PSDK

Les audits locaux `docs/DESKTOP_ENGINES_AUDIT.md` et `docs/PROJECTS_TO_AUDIT.md` décrivent un kit spécialisé de fangame Pokémon, avec de nombreux systèmes préexistants et une chaîne d'outils desktop (Tiled, Pokémon Studio et outils associés). Il pourrait réduire le travail de mécanique Pokémon, mais le workflow desktop et la cible navigateur ne sont pas établis. À conserver comme référence fonctionnelle, pas comme solution iPhone/Web présélectionnée.

### 5.5 OpenMon historique — dépôt MickaelVanhoutte

- Dépôt : https://github.com/MickaelVanhoutte/openmon
- Démo historique : https://mickaelvanhoutte.github.io/openmon/
- La version auditée est un jeu Web 2.5D existant avec Svelte, TypeScript, Vite, Three.js/Threlte, combats 2D, inventaire, PC, capture, quêtes et scripts.
- Les cartes, scripts et données sont intégrés au projet ; aucun éditeur de campagne no-code complet n'est démontré.
- L'audit local a repéré une infrastructure de quêtes, mais le tableau de quêtes était vide dans la configuration examinée ; plusieurs TODO et travaux de durcissement de sauvegarde étaient visibles.
- Branche stable `master` : HEAD `01709fccfefcc34585b2e704d50b9000baefd52b`, commit du 11 mars 2026. Des branches expérimentales et de dépendances possèdent des commits plus récents, mais cela ne prouve pas qu'elles sont intégrées dans `master`.
- Licence et droits des ressources doivent être revérifiés sur la révision retenue avant réutilisation.

**Conclusion :** conserver comme référence de code et d'architecture de jeu, pas comme studio de création. L'effort d'adaptation serait élevé.

### 5.6 OpenMon.io — produit Unity distinct à ne pas confondre

Une recherche actuelle fait apparaître https://openmon.io/, qui présente un **framework commercial Unity pour jeux monster-catching**, avec moteur de combat, données de créatures, rencontres, évolution, UI, sauvegarde et overworld. Le site dit que le framework et ses modules sont vendus avec leur code source C#, que les modules sont payés séparément et que le lancement est encore annoncé comme « coming soon » / liste d'attente.

Il s'agit d'un produit distinct de l'ancien dépôt Web `MickaelVanhoutte/openmon` audité plus haut. Ne pas fusionner leurs fonctionnalités, leurs licences ou leur état de maturité.

**Intérêt potentiel :** si le produit est publié et documenté, il pourrait fournir des systèmes Pokémon prêts à adapter dans Unity.  
**Blocages actuels :** disponibilité et prix exacts non établis, workflow Unity desktop, création depuis iPhone non démontrée, export Web et compatibilité avec la cible navigateur mobile à vérifier. La promesse de framework commercial « prêt à l'emploi » n'est pas une preuve d'intégration ni de compatibilité avec B1–B8.

**Statut :** PRÉSENTÉ SUR LE SITE / DISPONIBILITÉ NON CONFIRMÉE ; À SURVEILLER, pas candidat immédiat.

### 5.7 Kanto Open World et Tallgrass

- Kanto Open World : référence utile d'exploration navigateur, transitions et streaming de cartes ; son contenu Kanto extrait de FireRed ne fournit pas une région originale. L'audit local le classe comme référence, pas moteur de campagne.
- Tallgrass : le précédent audit le décrit comme alpha, éditeur desktop, import dépendant de ROM et export mobile/web non finalisé. Ne pas le considérer comme solution prête sans nouvelle preuve officielle.

## 6. Outils complémentaires — pas des moteurs autonomes

| Outil | Usage pertinent | Ce qu'il ne remplace pas |
|---|---|---|
| Tiled | Dessiner des cartes, couches, collisions et données de niveaux ; formats TMX/JSON | moteur, événements de campagne, combats, sauvegardes |
| PixLab Online Tilemap Editor | Dessiner des tilemaps en navigateur et exporter PNG/TMX/TMJ | moteur de jeu, système Pokémon, campagne |
| PokéAPI | Données structurées d'espèces, attaques, objets, formes, régions et lieux des jeux sources | Pokédex régional Sunset Arise, cartes et événements propres au scénario |
| Pokémon Showdown | Référence de simulation de combats et données | moteur d'exploration ou studio de création de campagne |
| GitHub | Versionnement, sauvegarde du code/données, revue des changements | éditeur visuel de jeu ou build Android en soi |
| Codespaces / environnement cloud | Relais possible pour tâches de code, scripts, builds et opérations desktop difficiles sur téléphone | éditeur visuel no-code ; workflow complet à assembler et payer selon quotas |
| Capacitor / Cordova | Emballage d'une application Web en application mobile | moteur de jeu, éditeur, validation automatique des performances mobiles |

Le choix du moteur détermine quels formats de cartes, animations, données et sauvegardes peuvent être réutilisés. Aucun de ces outils ne doit être sélectionné isolément avant le moteur.

## 7. Workflow iPhone, cloud et GitHub

### 7.1 Ce qui est réaliste

- Consulter les spécifications, relire des rapports, valider des changements et suivre les versions GitHub depuis iPhone.
- Créer et modifier des projets dans l'application GDevelop iOS, sous réserve des limites de l'offre et du confort de l'écran.
- Éditer légèrement un projet Construct 3 sur téléphone, mais pas supposer que cela sera confortable pour un projet volumineux.
- Jouer et tester un jeu Web sur Safari iPhone, si le moteur et le rendu respectent les contraintes mobiles.
- Déléguer à un environnement cloud les opérations qui nécessitent un ordinateur, un terminal ou un build complexe, à condition que le workflow GitHub, les accès et les coûts soient définis.

### 7.2 Ce qui n'est pas encore prouvé

- Créer une grande région de dizaines/centaines de lieux, des PNJ, des scripts complexes et des bases de données de milliers d'entrées confortablement depuis un iPhone.
- Importer et organiser plusieurs milliers d'assets depuis iOS sans perte de fichiers ni problèmes de mémoire.
- Résoudre les conflits Git, revoir les changements de données et restaurer des versions depuis le seul téléphone.
- Faire des builds Android reproductibles et signer durablement les APK/AAB sans intervention manuelle du propriétaire.
- Déboguer une campagne longue sur Safari, contrôler les performances et diagnostiquer les erreurs uniquement depuis l'iPhone.

### 7.3 Architecture de production à étudier

Un workflow réaliste peut être hybride :
1. le propriétaire pilote depuis iPhone et valide les choix ;
2. les données de jeu et les assets sont conservés dans un dépôt Git versionné ;
3. l'éditeur visuel est utilisé pour les tâches de contenu réellement accessibles sur téléphone ;
4. les tâches de code, de conversion, de validation automatisée et de packaging sont exécutées par une IA autorisée ou un environnement cloud ;
5. les exports sont archivés avec numéro de version, journal de changements et procédure de restauration ;
6. les tests de jeu sont faits sur iPhone réel et appareils Android représentatifs avant publication.

Cette organisation est une **option de workflow**, pas une décision déjà validée. Elle suppose des accès, sauvegardes et permissions de dépôt soigneusement configurés.

## 8. Distribution, sauvegardes, licences et coûts

### 8.1 Distribution Web

Tous les candidats ne sont pas équivalents :
- DreamMist héberge/sert son propre format de jeu dans son écosystème ; l'autonomie du déploiement et la portabilité de la sauvegarde doivent être confirmées.
- GDevelop exporte HTML5 et propose gd.games ; l'hébergement indépendant d'un export Web est également possible.
- Construct 3 exporte HTML5 ; hébergement et gestion de version du site restent à organiser.
- Godot et Phaser peuvent produire des builds Web autonomes ; leur déploiement exige une chaîne de build et un hébergement.
- RPG Maker MZ exporte un dossier Web à déposer sur un serveur.

Il faut vérifier les exigences HTTPS, cache/offline, mise à jour du jeu, compatibilité Safari, taille initiale des ressources et reprise après fermeture.

### 8.2 APK Android

- GDevelop : documentation de build cloud APK/AAB ; service inclus dans certaines offres/quotas.
- Construct 3 : Cordova et service de build Android ; export mobile réservé aux plans payants.
- Godot : export Android natif documenté, mais nécessite l'éditeur et/ou le SDK ; le workflow iPhone seul n'est pas adapté.
- Phaser : emballage tiers requis, par exemple Cordova/Capacitor, avec chaîne de build distincte.
- DreamMist : APK natif non établi dans l'audit actuel.
- RPG Maker MZ : pas d'export Android natif direct identifié dans la liste officielle des formats.

Un APK de test et un AAB Google Play sont deux livrables différents. Il faut prévoir l'identifiant d'application, la clé de signature, la conservation sécurisée de cette clé, les versions et les mises à jour. Ne jamais publier un APK signé dont la clé de signature n'est pas sauvegardée de manière sûre.

### 8.3 Sauvegardes de campagne

Les sauvegardes sont un critère éliminatoire. La preuve minimale doit inclure :
- plusieurs profils de campagne isolés ;
- sauvegarde manuelle uniquement dans les contextes permis par B2 ;
- autosave uniquement aux moments sûrs spécifiés ;
- fermeture forcée pendant une sauvegarde et récupération de la dernière copie valide ;
- redémarrage Safari après fermeture complète ;
- perte de stockage navigateur, navigation privée, effacement de données et changement de téléphone ;
- export/import de sauvegarde ;
- migration d'une ancienne version du schéma vers une nouvelle ;
- aucune perte ou duplication de Pokémon, objets, argent, quêtes ou flags.

Ne pas confondre sauvegarde du projet éditeur et sauvegarde de la progression du joueur. Le cloud GDevelop, Supabase DreamMist ou le stockage IndexedDB d'un jeu Web sont des mécanismes différents, chacun avec ses limites et ses coûts.

### 8.4 Licences et droits

- DreamMist : code AGPL-3.0 ; les assets et données Pokémon/Emerald sont séparés et soumis à leurs titulaires.
- GDevelop : moteur/éditeur open source MIT ; les extensions, modèles, assets de l'Asset Store et services en ligne ont leurs propres conditions.
- Construct 3 : logiciel propriétaire par abonnement ; licence d'éditeur et licence des assets vendus séparément.
- Godot : moteur MIT ; les assets et plugins ont leurs propres licences.
- Phaser : framework MIT ; dépendances, plugins, outils d'édition et assets ont leurs propres licences.
- RPG Maker MZ : licence commerciale propriétaire ; les ressources fournies et plugins ont des conditions spécifiques.
- PSDK / projets Pokémon : licences du code distinctes des droits des marques, personnages, musiques et images Pokémon.
- OpenMon.io : produit commercial Unity, conditions d'achat et de distribution à lire avant adoption.

Le fait que le code d'un moteur soit libre ne rend pas libres les sprites, musiques, noms, logos ou illustrations Pokémon. L'audit ne constitue pas un avis juridique et ne certifie aucun droit de redistribution.

### 8.5 Coûts à budgéter

Aucun coût total fiable ne peut être annoncé avant choix de la chaîne :
- abonnement éditeur (Construct 3 ou options payantes GDevelop) ;
- quotas de cloud builds, stockage et historique ;
- hébergement Web et nom de domaine ;
- base de données/authentification si sauvegardes cloud ;
- stockage des fichiers, bande passante et sauvegardes ;
- compte développeur Google Play et frais de publication éventuels ;
- maintenance des plugins, dépendances et versions de moteur ;
- temps de développement des systèmes Pokémon manquants.

Pour GDevelop, la page publique consultée affiche des offres Free, Silver et Gold, avec tarifs indicatifs de 7,99 USD/mois et 13,99 USD/mois pour Silver et Gold au moment de la consultation. L'offre gratuite affiche des limites de projets et de publication ; les builds mobiles et les exports iOS dépendent de l'abonnement. Les tarifs sont susceptibles de varier selon le pays et le cycle de paiement. Pour Construct, les prix sont géographiquement variables et l'export Cordova est réservé aux plans payants. Les tarifs DreamMist, OpenMon.io et les quotas de l'instance hébergée n'ont pas été vérifiés de manière suffisante.

## 9. Risques et critères éliminatoires

| ID | Critère | Éliminatoire si… | Candidats principalement concernés |
|---|---|---|---|
| GATE-01 | Édition réelle depuis iPhone | Le propriétaire ne peut pas réaliser les tâches de contenu usuelles ou l'éditeur perd le travail | Tous, particulièrement Godot/Phaser/PSDK |
| GATE-02 | Campagne et cartes | Le nombre de cartes, transitions ou états persistants est insuffisant pour le scénario réel | DreamMist en priorité |
| GATE-03 | Combat conforme B1–B8 | Le moteur impose des règles incompatibles et ne permet pas une extension raisonnable | DreamMist, OpenMon, PSDK, GDevelop |
| GATE-04 | Ligue et fin | Impossible d'enchaîner les combats finaux, les gates, les soins et la fin de campagne de façon persistante | DreamMist en priorité |
| GATE-05 | Sauvegarde durable | Perte possible de campagne sans export/import ou récupération testée | Tous |
| GATE-06 | Navigateur mobile | Incompatibilité Safari, performance insuffisante ou commandes tactiles impraticables | Tous |
| GATE-07 | APK maintenable | Aucun build reproductible, signé et réinstallable sans dépendance non maîtrisée | DreamMist, Phaser, RPG Maker MZ |
| GATE-08 | Portabilité des données | Impossible d'exporter les cartes, événements et données dans un format sauvegardable/versionnable | DreamMist, outils cloud propriétaires |
| GATE-09 | Licence/droits | Obligations ou droits des assets incompatibles avec l'usage et la distribution prévus | Tous |
| GATE-10 | Coût/maintenance | Dépendance cloud/abonnement hors budget ou arrêt du service sans voie d'export | DreamMist, GDevelop, Construct, OpenMon.io |

Les critères GATE doivent être évalués à partir du scénario et du Pokédex reçus, sans inventer le nombre de lieux ou les mécaniques propres à la région.

## 10. Matrice des preuves à obtenir avant une décision

| Preuve | Procédure attendue | Résultat nécessaire |
|---|---|---|
| POC-01 — workflow iPhone | Créer un projet, importer un asset, modifier une carte et un événement, sauvegarder et rouvrir depuis iPhone | Aucune perte ; opérations fréquentes réalisables sans PC |
| POC-02 — carte | Construire une carte de référence, collision, porte, transition vers un intérieur et retour | Transitions fiables et données exportables |
| POC-03 — événements | PNJ, dialogue à choix, conditions, flag persistant, quête, objet et récompense | Comportements déterministes et réutilisables |
| POC-04 — Pokémon/données | Charger espèces/formes, stats, attaques, talents, objets, équipes et stockage | Données versionnées, import/export fiable |
| POC-05 — combat | Cas représentatifs de B1–B8 : simple/double, changements, statuts, météo, capture, IA, Méga/Primo selon compatibilités décidées | Conformité aux spécifications ; aucun raccourci qui change les règles |
| POC-06 — Ligue | Quatre combats successifs, progression persistante, soins/portes selon règles, Champion et fin | Campagne finale réalisable sans contournement fragile |
| POC-07 — sauvegardes | Multi-profils, fermeture brutale, reprise, export/import, migration | Aucune corruption ou perte dans les scénarios testés |
| POC-08 — navigateur | Safari iPhone et navigateur desktop, chargement initial, reprise hors ligne si retenue | Fluidité, commandes tactiles et persistance acceptables |
| POC-09 — Android | Build APK/AAB, installation, reprise, mise à jour et signature | Build reproductible, clé de signature conservée |
| POC-10 — maintenance | Modifier une carte et une donnée, revue diff Git, revenir à une version antérieure | Processus compréhensible, réversible et documenté |

Aucun de ces POC n'a été exécuté dans cette mission. Leur réalisation exige une autorisation distincte après présélection.

## 11. Recommandation conditionnelle IA2

Sans arrêter le choix final, je recommande la séquence d'évaluation suivante :

### Premier candidat à éprouver : DreamMist
À retenir provisoirement si :
- la liste des lieux tient dans la limite documentée ou si l'éditeur permet une extension prouvée ;
- les règles de combat requises peuvent être respectées ou adaptées sans réécrire un moteur complet ;
- le parcours Conseil 4 / Champion / fin est démontré ;
- la sauvegarde de campagne et l'export des données sont fiables ;
- l'édition sur iPhone est réellement confortable.

### Deuxième candidat à éprouver : GDevelop
À retenir provisoirement si :
- l'éditeur iOS est réellement utilisable pour le volume de contenu ;
- la région peut être découpée en scènes/cartes et chargée sans ralentissement ;
- les systèmes Pokémon peuvent être structurés sous forme d'extensions et données maintenables ;
- les besoins JavaScript peuvent être pris en charge par l'IA ou le cloud, sans imposer la programmation au propriétaire ;
- les coûts de cloud et de build sont acceptables.

### Troisième candidat : Construct 3
À garder comme comparateur si :
- le test iPhone montre une productivité suffisante malgré la recommandation officielle d'usage mobile léger ;
- les coûts d'abonnement et d'export sont acceptables ;
- le modèle de données et la logique Pokémon peuvent être maintenus sans dépendance excessive au code.

Godot et Phaser sont de bonnes options d'ingénierie si une équipe technique et un environnement de développement desktop/cloud sont disponibles, mais ne correspondent pas directement à la contrainte de création depuis iPhone. OpenMon historique, Kanto Open World et PSDK restent des références de systèmes, pas les choix principaux du workflow.

**Cette recommandation ne choisit pas le moteur.** Le propriétaire garde la décision finale après confrontation avec l'architecture logique de ChatGPT, réception du scénario/Pokédex et preuves de concept autorisées.

## 12. Questions ouvertes qui nécessitent une décision ou des données du projet

1. Combien de cartes/lieux réels le scénario contient-il, avec quelle répartition entre extérieurs et intérieurs ?
2. Quel niveau de fidélité aux combats B1–B8 est absolument non négociable par rapport aux règles intégrées d'un moteur ?
3. La distribution Android signifie-t-elle d'abord APK installable hors Play Store, puis AAB Google Play, ou les deux ?
4. Une sauvegarde cloud multi-appareils est-elle obligatoire dès la première version, ou une sauvegarde locale exportable suffit-elle temporairement ?
5. Le propriétaire accepte-t-il un abonnement éditeur/build si cela évite le travail desktop ?
6. Un environnement cloud contrôlé par l'IA peut-il exécuter les tâches de code et de build, avec validation humaine avant chaque publication ?
7. Le scénario et le Pokédex régional seront-ils fournis sous forme de documents, feuilles de calcul, JSON ou autre format ? Le format doit être choisi après inspection, pas supposé.

Ces questions ne bloquent pas la comparaison documentaire. Elles devront être résolues avant l'architecture cible et les tests.

## 13. Limites de cette mission

- Aucun candidat n'a été installé, exécuté ou testé sur iPhone.
- Aucun jeu n'a été compilé, empaqueté ou signé.
- Aucune sauvegarde de campagne n'a été testée.
- Aucun prototype, code, extension ou contenu de jeu n'a été créé.
- Aucune compatibilité d'assets Sunset Arise avec un moteur n'a été prouvée.
- Les tarifs et quotas sont des captures documentaires à revalider avant achat.
- Les licences de moteurs ne certifient pas les droits des assets Pokémon.
- Le scénario et le Pokédex régional restent en attente.
- Aucun moteur n'est choisi et aucune mission de développement n'est autorisée par ce rapport.

## 14. Sources principales consultées

### Sources internes Sunset Arise
- `docs/architecture/ARCHITECTURE_PHASE_WORKPLAN.md`
- `docs/architecture/TECHNICAL_REQUIREMENTS_MATRIX.md`
- `docs/DREAMMIST_AUDIT.md`
- `docs/OPENMON_AUDIT.md`
- `docs/KANTO_OPEN_WORLD_AUDIT.md`
- `docs/DESKTOP_ENGINES_AUDIT.md`
- `docs/DATA_AND_MAP_TOOLS_AUDIT.md`
- `docs/PROJECTS_TO_AUDIT.md`
- `docs/TOOLS_TO_AUDIT.md`
- `docs/CHARTER.md`
- `docs/GLOBAL_INVENTORY_AND_ROADMAP.md`

### DreamMist
- https://github.com/MihirJaiswal/dream-mist
- https://dreammist.games/
- https://dreammist.games/agents.md
- https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/limits.mdx
- https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/story.mdx
- https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/events.mdx
- https://github.com/MihirJaiswal/dream-mist/blob/main/content/docs/saving.mdx

### GDevelop
- https://gdevelop.io/pricing/individual
- https://gdevelop.io/blog/gdevelop-ios-no-code-open-source-game-engine-mobile
- https://gdevelop.io/page/using-javascript-with-gdevelop
- https://wiki.gdevelop.io/gdevelop5/interface/events-editor/
- https://wiki.gdevelop.io/gdevelop5/publishing/android/
- https://wiki.gdevelop.io/gdevelop5/publishing/ios/
- https://wiki.gdevelop.io/gdevelop5/publishing/android_and_ios_with_cordova/
- https://wiki.gdevelop.io/gdevelop5/extensions/create/
- https://github.com/4ian/GDevelop

### Construct 3
- https://www.construct.net/en/make-games/manuals/construct-3/getting-started/get-construct-3
- https://www.construct.net/en/make-games/manuals/construct-3/getting-started/on-mobile
- https://www.construct.net/en/make-games/manuals/construct-3/overview/publishing-projects
- https://www.construct.net/en/make-games/manuals/construct-3/interface/dialogs/cordova-options
- https://www.construct.net/en/make-games/faq/payments
- https://www.construct.net/en/make-games/buy-construct

### Godot
- https://docs.godotengine.org/en/stable/tutorials/editor/using_the_web_editor.html
- https://docs.godotengine.org/en/stable/tutorials/editor/using_the_android_editor.html
- https://docs.godotengine.org/en/stable/tutorials/export/exporting_for_android.html
- https://docs.godotengine.org/en/latest/tutorials/export/exporting_for_ios.html
- https://docs.godotengine.org/en/latest/tutorials/export/exporting_for_web.html
- https://docs.godotengine.org/en/latest/about/system_requirements.html
- https://github.com/godotengine/godot

### Phaser
- https://phaser.io/oss/docs/phaser/getting-started/what-is-phaser
- https://phaser.io/oss/docs/phaser/getting-started/set-up-dev-environment
- https://github.com/phaserjs/phaser

### RPG Maker MZ
- https://rpgmakerofficial.com/product/MZ_help-en/01_11_03.html

### OpenMon
- https://github.com/MickaelVanhoutte/openmon
- https://mickaelvanhoutte.github.io/openmon/
- https://openmon.io/ (produit Unity commercial distinct du dépôt historique)

---

**Bilan de mission IA2 :** l'étude comparative documentaire est remise. Les candidats prioritaires à une preuve de concept sont DreamMist et GDevelop ; Construct 3 est un comparateur secondaire. Aucun moteur n'est choisi. Les portes éliminatoires et les tests nécessaires sont listés. Aucun code, prototype, asset ou document de combat n'a été modifié. La prochaine étape est la confrontation de ce rapport avec l'architecture logique de ChatGPT, puis une décision explicite du propriétaire sur les POC autorisés.
