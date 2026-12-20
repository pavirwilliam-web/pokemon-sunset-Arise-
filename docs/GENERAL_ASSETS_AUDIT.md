# Audit des ressources générales hors combat — IA n°2

Date : 20 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Branche inspectée : `main`  
Périmètre : première mission IA n°2 définie dans `docs/coordination/AI_WORK_SPLIT.md`.  
Nature du travail : audit statique de l'arborescence Git et des documents de provenance ; aucune ressource n'a été modifiée, importée ou exécutée.

## 1. Méthode et limites

- Lecture de l'arbre Git récursif complet de `main` : **13 374 entrées**, dont **13 124 fichiers** ; GitHub a indiqué `truncated=false`.
- Inspection des répertoires `assets/`, `data/`, `docs/` et `third_party/`, ainsi que des documents de cadrage et des notices de provenance liées aux ressources générales.
- Comptage des fichiers par extensions et catégories de chemins. Les quantités ci-dessous sont des nombres de fichiers suivis par Git, pas des nombres de ressources uniques, de personnages utilisables ou d'animations validées.
- Les contrôles sont statiques : les images n'ont pas toutes été ouvertes individuellement, les dimensions de tous les PNG n'ont pas été recalculées et aucune ressource n'a été testée dans un moteur ou sur iPhone.
- Le contenu du scénario détenu par le porteur n'est pas présent dans le dépôt inspecté ; l'audit ne tente pas de le reconstituer.

Les documents de référence les plus utiles sont `README.md`, `docs/CHARTER.md`, `docs/GLOBAL_INVENTORY_AND_ROADMAP.md`, `docs/DATA_AND_MAP_TOOLS_AUDIT.md` et les notices sous `docs/third-party/`.

## 2. Résumé exécutif

Le dépôt contient déjà un volume important de ressources graphiques réutilisables, surtout des sprites Pokémon d'exploration, des spritesheets de personnages humains DS, des icônes d'objets et un ensemble d'éléments d'interface inspirés de Galar.

En revanche, l'arbre actuel ne contient pas de cartes de la région Sunset Arise, de tilesets de villes/routes/décors identifiés comme tels, de fichiers de scénario ou de dialogues du jeu, ni de ressources audio (musique, ambiances ou effets sonores) identifiables. Il ne contient pas non plus de projet de jeu jouable ou de pipeline général d'exploration prêt à exécuter.

**Conclusion :** la base graphique d'exploration est prometteuse, mais l'inventaire des ressources générales est très incomplet du point de vue d'une aventure personnalisée. Les sprites existants sont des bibliothèques sources, pas encore un contenu de jeu organisé par personnage, lieu, scène ou événement Sunset Arise.

## 3. Inventaire par catégorie

### 3.1 Région, cartes, zones, environnements et décors

**Statut : NON TROUVÉ dans le dépôt inspecté.**

- Aucun répertoire de cartes de jeu ou de région personnalisée n'apparaît dans l'arbre.
- Aucun fichier de cartes Tiled (`.tmx`, `.tmj`), de carte/zone JSON identifiable, ni de tileset de terrain n'a été repéré.
- Aucun plan de région, graphe de connexions, liste structurée de villes/routes, intérieurs, grottes, donjons ou transitions propres à Sunset Arise n'a été trouvé dans les chemins suivis par Git.
- Le dépôt contient des sprites et objets d'exploration, mais cela ne constitue pas des cartes.
- Les outils de cartographie étudiés sont documentés dans `docs/DATA_AND_MAP_TOOLS_AUDIT.md` : PixLab exporte PNG et formats Tiled TMX/TMJ, mais son import TMX/TMJ n'est pas pris en charge ; Tiled est une piste desktop. Aucun projet de carte exporté n'est présent.

**Ressources réutilisables possibles :** certains objets ou éléments graphiques contenus dans les packs de personnages DS pourraient servir de références visuelles, après tri, contrôle des droits et adaptation. Aucun tileset général de région n'est identifié.

**À confirmer :** existence éventuelle de cartes, croquis ou plans conservés hors du dépôt par le porteur.

### 3.2 Protagoniste, personnages, PNJ et sprites d'exploration

**Statut : PRÉSENT ET INVENTORIÉ STATIQUEMENT ; intégration et couverture non vérifiées.**

#### Sprites Pokémon d'exploration — génération 9

- Chemin : `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/`
- **2 726 fichiers** dans le sous-arbre `assets/pokemon/overworld/gamedatapacks/gen9/`.
- Les noms observés comprennent des identifiants numériques, variantes shiny et variantes de formes.
- Source et crédits consignés dans `docs/third-party/gamedatapacks-gen9/IMPORT_SOURCE.md` et copie de la documentation amont dans `UPSTREAM_README.md`.
- La présence de sprites ne prouve pas leur compatibilité avec le futur moteur, leur mapping complet, ni la disponibilité de toutes les animations nécessaires.

#### Personnages humains Nintendo DS

- Chemin : `assets/characters/overworld/ds/source-packs/`
- **1 067 fichiers : 1 064 PNG et 3 TXT**.
- Trois collections décrites dans `docs/third-party/ds-human-overworlds/IMPORT_AND_CREDITS.md` :
  - VanillaSunshine — Gen 4 : 235 fichiers (234 PNG + 1 TXT) ;
  - PurpleZaffre — Gen 4 : 496 fichiers (495 PNG + 1 TXT) ;
  - PurpleZaffre — Gen 5 : 336 fichiers (335 PNG + 1 TXT).
- La structure d'origine et la séparation Gen 4 / Gen 5 sont conservées.
- Le rapport `TECHNICAL_AUDIT.md` indique que plusieurs spritesheets échantillonnés mesurent 256 × 256 pixels, avec une grille apparente de 4 × 4 cellules de 64 × 64. Cette observation n'est pas une validation de toutes les images ni un mapping d'animation complet.
- Le pack comprend des protagonistes, classes de PNJ, objets et effets. Certaines ressources Gen 5 sont des sprites Pokémon ou objets, pas des personnages humains.

**Droits et crédits :** les notices consignent des autorisations directes rapportées par le porteur du projet, mais non vérifiées indépendamment. Le périmètre rapporté est un jeu gratuit et non commercial, avec attribution. Aucune permission commerciale n'est documentée. Conserver les crédits des auteurs et compilateurs indiqués dans `IMPORT_AND_CREDITS.md`.

**Lacunes :** aucun choix de sprites pour le protagoniste officiel de Sunset Arise, son rival, son professeur, ses antagonistes ou ses PNJ propres au scénario n'est identifié. La présence de sprites de personnages de jeux Pokémon existants ne prouve pas qu'ils correspondent aux personnages du scénario.

### 3.3 Animations d'exploration et interactions dans le monde

**Statut : PARTIELLEMENT PRÉSENT ; fonctionnement non vérifié.**

- Les packs DS incluent des variantes dont les noms indiquent des actions comme courir, vélo, surf, pêche, soin, HM et autres poses ; exemples dans `assets/characters/overworld/ds/source-packs/`.
- Le rapport `docs/third-party/ds-human-overworlds/TECHNICAL_AUDIT.md` documente des exemples contrôlés, mais indique que le mapping exact des directions, l'ordre des frames, leur cadence, les états idle/marche/course et les exceptions restent à établir.
- Les sprites Pokémon Gen 9 sont présents dans `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/`, mais aucune preuve d'animation en jeu ou de suivi du joueur n'est fournie.
- Aucun système de déplacement, collision, interaction contextuelle, déclencheur de terrain ou animation d'exploration Sunset Arise n'est implémenté dans un projet de jeu à la racine.

**Réutilisation possible :** spritesheets DS et sprites Pokémon Gen 9 comme matière première, sous réserve d'un mapping vérifié et d'une compatibilité avec le moteur retenu.

### 3.4 Interfaces, menus, HUD et éléments graphiques hors combat

**Statut : PRÉSENT MAIS SPÉCIALISÉ ; intégration non vérifiée.**

- Chemin : `assets/ui/galar/montmoguri/graphics/`
- **122 fichiers** dans le pack d'interface.
- Les chemins observés couvrent notamment des éléments de sac SWSH, boutons, emplacements, monnaies, polices, cadres et éléments graphiques associés.
- La notice `docs/third-party/montmoguri/IMPORT_SOURCE.md` précise que les ressources proviennent de branches dédiées de `pokeemerald-expansion` (sac, équipe, stockage, résumé, popups de carte et boîtes de message) ; seul un sous-ensemble graphique est importé, pas le code source du moteur.
- `docs/third-party/montmoguri/CREDITS.md` conserve les crédits amont.
- La provenance est documentée, mais les dimensions, palettes, formats binaires et conditions d'intégration de chaque élément n'ont pas été vérifiés dans cet audit.
- Aucun HUD complet Sunset Arise, écran titre, menu principal personnalisé, menu de pause, Pokédex intégré ou interface mobile tactile finalisée n'est identifié.

**Risque :** ces graphismes sont issus d'un environnement GBA et d'une interface inspirée de Sword/Shield ; leur adaptation au style de référence HGSS et au moteur final n'est pas démontrée. L'autorisation de redistribution mentionnée dans le fichier d'import est une information rapportée par le propriétaire ; conserver les crédits et réexaminer les droits avant toute diffusion.

### 3.5 Icônes, objets, illustrations et autres ressources visuelles

**Statut : PRÉSENT ET INVENTORIÉ STATIQUEMENT.**

- Chemin : `assets/items/pokesprite/items/` — **1 074 fichiers**.
- Chemin : `assets/items/pokesprite/items-outline/` — **1 074 fichiers**.
- Chemin : `assets/items/pokesprite/data/` — **11 fichiers de données**.
- Total du sous-arbre PokéSprite : **2 159 fichiers**.
- La documentation amont conservée dans `docs/third-party/pokesprite/readme.md` décrit des icônes d'objets des générations 3 à 8, avec et sans contour, et des fichiers de correspondance/metadata.
- La licence MIT est conservée dans `docs/third-party/pokesprite/license.md`. Elle s'applique au logiciel/documentation couverts par cette licence ; les droits sur les illustrations Pokémon et autres œuvres tierces doivent être considérés séparément.
- Aucun inventaire spécifique d'illustrations originales Sunset Arise, portraits de personnages propres au scénario, logo final ou illustrations de lieux n'a été repéré.

**Réutilisation possible :** icônes d'objets et données de correspondance PokéSprite, sous réserve de conserver la licence, les crédits et de vérifier les droits propres aux images.

### 3.6 Musiques, ambiances et effets sonores

**Statut : NON TROUVÉ dans le dépôt inspecté.**

- Aucun répertoire `audio/`, `music/` ou `sound/` sous `assets/` n'a été repéré.
- Aucun fichier audio courant (par exemple OGG, MP3, WAV, MIDI) n'apparaît dans les extensions du dépôt.
- Les ressources audio décrites dans la documentation amont de GameDataPacks (cris Pokémon) ne sont pas importées dans le sous-arbre Gen 9 présent : le dossier local observé est centré sur `characters/`.
- Aucun catalogue de musiques par ville/route/scène, d'ambiances, de bruitages d'interface, de sons d'interaction ou de paramètres de volume n'est présent.

**À confirmer :** le porteur peut posséder des pistes audio ou des choix musicaux hors dépôt. Aucun son ne doit être présumé libre de droits ou autorisé à la redistribution sans preuve.

### 3.7 Ressources techniques hors combat : événements, dialogues, quêtes, sauvegardes et exploration

**Statut : DOCUMENTATION DE CANDIDATS PRÉSENTE ; contenu propre au jeu et implémentation absents/non vérifiés.**

- Le dépôt contient des audits de moteurs et outils (`docs/DREAMMIST_AUDIT.md`, `docs/OPENMON_AUDIT.md`, `docs/KANTO_OPEN_WORLD_AUDIT.md`, `docs/DESKTOP_ENGINES_AUDIT.md`) et d'outils de cartes (`docs/DATA_AND_MAP_TOOLS_AUDIT.md`).
- Ces rapports décrivent des fonctions de projets tiers ; elles ne doivent pas être comptées comme systèmes déjà installés dans Sunset Arise.
- Aucun projet d'application ou moteur de jeu à la racine n'a été identifié : pas de `package.json`, pas de `index.html` et pas de source de jeu d'exploration propre à Sunset Arise dans l'arbre examiné.
- Aucun fichier de dialogues, de quêtes, d'événements ou de scripts de région propres au jeu n'a été trouvé.
- Le scénario est déclaré comme déjà préparé par le porteur dans `docs/CHARTER.md` et `docs/GLOBAL_INVENTORY_AND_ROADMAP.md`, mais son contenu n'est pas répertorié dans ce dépôt.
- Les données PokéAPI sous `data/pokemon/pokeapi/v2/csv/` (187 CSV selon l'inventaire du dépôt) sont des données structurées Pokémon, pas du contenu narratif ou des scripts de carte.
- Les documents de combat et données de combat sont hors du périmètre de cette mission IA2 et ne sont pas audités ici.

## 4. Classement des constats selon les statuts demandés

| Catégorie | Statut | Preuve principale | Conséquence |
|---|---|---|---|
| Sprites Pokémon d'exploration Gen 9 | Présent et inspecté statiquement | `assets/pokemon/overworld/gamedatapacks/gen9/` (2 726 fichiers) | Base graphique à mapper et tester |
| Sprites humains DS Gen 4/5 | Présent et inspecté statiquement | `assets/characters/overworld/ds/source-packs/` (1 067 fichiers) | Bibliothèque source, mapping/compatibilité incomplets |
| Animations d'exploration | Présent mais non vérifié en profondeur | Variantes DS, rapport technique préliminaire | Vérifier frames, directions, cadence et états |
| UI Galar | Présent mais non vérifié en profondeur | `assets/ui/galar/montmoguri/` (122 fichiers) | Adapter au style et au moteur, droits à suivre |
| Icônes d'objets PokéSprite | Présent et inspecté statiquement | `assets/items/pokesprite/` (2 159 fichiers) | Réutilisable sous réserve de licence/droits |
| Cartes et tilesets Sunset Arise | Non trouvé dans le dépôt | Aucun chemin/carte exportée identifié dans l'arbre | Inventaire des plans et cartes à compléter |
| Musiques, ambiances, SFX | Non trouvé dans le dépôt | Aucun fichier audio ou répertoire audio identifié | Besoin de contenu audio à établir |
| Scénario et dialogues du jeu | Mentionné dans la documentation, contenu absent du dépôt | `docs/CHARTER.md`, `docs/GLOBAL_INVENTORY_AND_ROADMAP.md` | Importer/structurer le scénario existant, sans le réécrire |
| PNJ et protagonistes Sunset Arise | À confirmer | Packs génériques/tiers présents, aucun mapping au scénario | Identifier les personnages du scénario et leurs ressources |
| Événements, quêtes et scripts d'exploration | Mentionnés dans la conception/candidats, contenu propre au jeu absent | README et audits moteurs | Définir les besoins à partir du scénario, ne pas les inventer |
| Pipeline d'exploration jouable | Non couvert dans le code propre au dépôt | Pas de projet de jeu à la racine | Dépend du moteur retenu et de futurs tests |

## 5. Ressources réutilisables potentielles et dépendances

1. **Sprites humains DS** : bibliothèque de personnages, classes de dresseurs, protagonistes de jeux tiers, objets et effets. Dépendances : choix artistique, sélection par rôle, mapping d'animation, vérification des droits et test du format moteur.
2. **Sprites Pokémon overworld Gen 9** : base potentielle pour les Pokémon visibles dans le monde. Dépendances : identification des formes, tailles, animation, alignement, performances et droits d'illustration.
3. **PokéSprite items** : icônes d'inventaire et metadata. Dépendances : correspondance avec les IDs d'objets du futur moteur, dimensions UI, licence et droits des images.
4. **UI Montmoguri** : éléments de sac, équipe, stockage, résumé et messages. Dépendances : format/palette, attribution, adaptation à l'identité visuelle et ergonomie mobile.
5. **PixLab/Tiled** : outils candidats de création de cartes, pas des cartes ou ressources déjà présentes. Dépendances : compatibilité d'import réelle, sauvegarde des projets et ergonomie sur iPhone.

Aucune de ces ressources ne doit être considérée comme définitivement adoptée pour le jeu avant validation du porteur et de la direction technique.

## 6. Lacunes prioritaires à signaler

### Priorité 1 — Contenu de monde propre à Sunset Arise
- Localiser et intégrer, sans réécriture, le scénario déjà préparé par le porteur.
- Établir à partir de ce scénario l'inventaire des lieux, cartes, intérieurs, connexions et transitions.
- Associer les personnages et PNJ du scénario à des ressources identifiées ou marquer ceux qui nécessitent une création/commande.

### Priorité 2 — Bibliothèque d'exploration utilisable
- Produire un index des sprites humains par pack, catégorie et animation.
- Vérifier les dimensions et exceptions des 2 726 sprites Pokémon d'exploration.
- Déterminer les conventions de frame et directions sans coder de lecteur avant validation du moteur.
- Distinguer les ressources de combat des ressources d'exploration afin d'éviter les conflits de périmètre avec IA1.

### Priorité 3 — Décors, interface et audio
- Définir les besoins en tilesets et décors à partir de la liste des lieux.
- Inventorier les écrans et éléments UI réellement nécessaires à la campagne et au mobile.
- Établir une liste de musiques, ambiances et SFX nécessaires, avec source/licence/provenance pour chaque piste.

### Priorité 4 — Métadonnées, droits et intégration
- Centraliser les sources, auteurs, crédits, licences et autorisations rapportées pour chaque collection.
- Ne pas confondre licence d'un dépôt de code avec droits des images Pokémon ou œuvres de tiers.
- Vérifier les formats, tailles, palettes, transparence, animation et poids avant toute intégration dans un moteur.
- Prévoir des tests de rendu et de performance sur navigateur mobile une fois le moteur choisi.

## 7. Décisions et limites

- Cet audit ne choisit aucun moteur, ne valide aucun pack comme contenu final et ne prend aucune décision créative à la place du porteur.
- Aucune ressource n'a été modifiée, déplacée, supprimée ou importée.
- Aucun prototype, code d'exploration ou pipeline d'assets n'a été créé.
- Aucun test sur iPhone ou autre appareil n'a été réalisé dans cette mission.
- Les mentions d'autorisations directes pour les packs DS, GameDataPacks et Montmoguri sont des déclarations consignées dans les documents du projet ; elles ne constituent pas une vérification juridique indépendante.
- Les ressources Pokémon officielles ou dérivées restent soumises à des droits distincts des licences MIT/BSD des outils, données ou codes associés.
- Les éléments absents de GitHub peuvent exister hors du dépôt : ils sont classés « à confirmer » lorsque la documentation indique qu'ils ont été préparés par le porteur.

## 8. Sources internes consultées

- `docs/coordination/AI_WORK_SPLIT.md`
- `AI_2_DEVELOPER_INSTRUCTIONS.md`
- `README.md`
- `docs/CHARTER.md`
- `docs/GLOBAL_INVENTORY_AND_ROADMAP.md`
- `docs/DATA_AND_MAP_TOOLS_AUDIT.md`
- `docs/third-party/ds-human-overworlds/IMPORT_AND_CREDITS.md`
- `docs/third-party/ds-human-overworlds/TECHNICAL_AUDIT.md`
- `docs/third-party/gamedatapacks-gen9/IMPORT_SOURCE.md`
- `docs/third-party/gamedatapacks-gen9/UPSTREAM_README.md`
- `docs/third-party/montmoguri/IMPORT_SOURCE.md`
- `docs/third-party/montmoguri/CREDITS.md`
- `docs/third-party/pokesprite/IMPORT_SOURCE.md`
- `docs/third-party/pokesprite/readme.md`
- `docs/third-party/pokesprite/license.md`

---

**État du livrable :** audit statique terminé pour la première passe. Les contrôles visuels exhaustifs, l'analyse technique de chaque image et les tests dans le moteur restent à faire après coordination et validation.
