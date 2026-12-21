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


## 9. Complément d'analyse statique des noms et variantes — 20 décembre 2026

Cette passe approfondit les conventions de nommage et les sous-catégories des bibliothèques d'exploration. Elle reste une inspection de l'arbre Git : aucune image n'a été modifiée, et les fichiers binaires n'ont pas pu être ouverts individuellement dans cet environnement. Les décomptes reposent sur les chemins et noms de fichiers.

### 9.1 Personnages humains DS : répartition vérifiée

Le décompte exact des PNG par pack est :

| Pack | PNG |
|---|---:|
| Gen 4 PurpleZaffre | 495 |
| Gen 5 PurpleZaffre | 335 |
| Gen 4 VanillaSunshine | 234 |
| **Total** | **1 064** |

La recherche par noms confirme une variété de catégories au-delà des PNJ génériques :
- classes de dresseurs et PNJ nommés ;
- protagonistes de jeux existants et variantes de leurs états ;
- personnages de scénario de jeux tiers (professeurs, champions, chefs d'arène, membres de groupes antagonistes) ;
- objets de décor et Pokémon d'exploration ;
- variantes de déplacement ou d'action.

Des noms tels que `NPC_198_Lucas_bike.png`, `NPC_198_Lucas_run.png`, `NPC_198_Lucas_surf.png`, `NPC_201_Dawn_fishing.png`, `NPC_201_Dawn_heal.png` et `NPC_201_Dawn_save.png` montrent que plusieurs états du joueur sont fournis séparément. Cela ne prouve pas que les animations sont automatiquement compatibles entre elles : l'ordre des frames, les directions, les offsets et les transitions restent à contrôler visuellement et dans le moteur.

**Point de vigilance :** la collection est hétérogène. Elle contient des ressources de générations différentes et des personnages reconnaissables de jeux Pokémon existants. Elle ne constitue pas une sélection prête à l'emploi pour les personnages propres à Sunset Arise.

### 9.2 Sprites Pokémon Gen 9 : composition du dossier

Le dossier `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/` contient 2 726 PNG. La classification des noms de fichiers donne :

| Convention observée | Fichiers |
|---|---:|
| Identifiant numérique de base ou shiny (4 chiffres, suffixe éventuel `s`) | 2 050 |
| Formes/variantes numérotées (suffixe `_NN`, avec ou sans `s`) | 638 |
| Variantes féminines et shiny féminines explicites (`f` / `sf`) | 30 |
| Ombres utilitaires nommées | 2 |
| Autres exceptions | 6 |
| **Total** | **2 726** |

Les fichiers de base et shiny utilisent des identifiants numériques ; les variantes utilisent des suffixes de forme numérotés. Il ne faut donc pas supposer qu'un nom de fichier correspond directement à un nom d'espèce ou à une forme métier sans table de correspondance.

**Dépendances avant utilisation :**
- établir la correspondance entre identifiant, espèce, forme et variante ;
- vérifier les conventions de nommage et les doublons de formes ;
- inspecter visuellement les dimensions, l'alpha, l'alignement et les éventuelles ombres ;
- déterminer si les sprites sont des images statiques ou des planches d'animation et, le cas échéant, documenter les frames et directions ;
- tester le poids mémoire et le rendu sur navigateur mobile.

Le comptage par nom ne permet pas de confirmer que chaque espèce ou forme attendue par le jeu est couverte.

### 9.3 Interface Montmoguri : catégories réellement présentes

Les 71 PNG présents dans `assets/ui/galar/montmoguri/graphics/` se répartissent comme suit :

| Sous-dossier | PNG |
|---|---:|
| `pokemon_storage` | 31 |
| `summary_screen` | 11 |
| `bag` | 8 |
| `party_menu` | 6 |
| `fonts` | 5 |
| `interface` | 5 |
| `text_window` | 3 |
| `map_popup` | 1 |
| `types` | 1 |
| **Total** | **71** |

Le total de 122 fichiers annoncé dans la section précédente correspond au sous-arbre plus large `assets/ui/galar/montmoguri/`, qui inclut les fichiers hors du seul répertoire `graphics/`. Cette distinction évite de confondre nombre total de fichiers et nombre de PNG graphiques.

La couverture constatée est orientée vers le sac, l'équipe, le résumé et le stockage Pokémon. Elle ne démontre pas la présence d'une interface complète pour le menu principal, les options, les dialogues scénarisés, la carte régionale ou la navigation tactile mobile.

### 9.4 Résultat de cette passe et limites

- Les noms et chemins confirment une bibliothèque de personnages DS riche mais composite, comprenant des personnages de jeux tiers et des variantes de mouvements.
- Le dossier Gen 9 contient un grand nombre de formes numérotées ; une table de correspondance est indispensable avant toute sélection fiable.
- L'interface Montmoguri est concentrée sur des écrans Pokémon spécifiques et ne doit pas être présentée comme un kit UI complet.
- Cette passe ne constitue pas un contrôle visuel exhaustif : dimensions, transparence, qualité des frames, alignement et animation restent non vérifiés pour la plupart des images.
- Aucun changement n'a été apporté aux ressources sources. Aucun import, conversion ou test dans un moteur n'a été réalisé.

## 10. Troisième mission IA2 — audit ciblé des lacunes et des sources amont (20 décembre 2026)

Cette passe complète le présent audit sans refaire les inventaires détaillés déjà établis. L'arbre GitHub main a été relu récursivement : **13 377 entrées**, dont **13 128 fichiers**, avec truncated=false. Les constats ci-dessous distinguent les fichiers présents, les métadonnées contrôlées, les fonctions non testées et les dépendances qui ne peuvent être validées avant le choix du moteur.

### 10.1 Interface Galar / Montmoguri : couverture réelle et compatibilité

Chemin contrôlé : **assets/ui/galar/montmoguri/graphics/**.

Les **122 fichiers** du sous-arbre sont tous des ressources graphiques, réparties en :
- **71 PNG** : 37 001 octets cumulés ; en-têtes IHDR lus pour les 71 fichiers. Les dimensions vont de 8 × 8 à 256 × 512 et couvrent 40 combinaisons largeur/hauteur.
- **48 BIN** : 74 866 octets cumulés ; fichiers binaires bruts, non décodés dans cette passe.
- **3 PAL** : 495 octets cumulés ; palettes, non interprétées dans cette passe.
- Taille totale des 122 fichiers : **112 362 octets**.

Répartition par famille de chemins :
| Famille | Fichiers | Constat |
|---|---:|---|
| bag/swsh/ | 13 | éléments graphiques du sac |
| party_menu/swsh/ | 13 | éléments du menu d'équipe |
| pokemon_storage/swsh/ et wallpapers | 56 | stockage/boîtes et fonds |
| summary_screen/swsh/ | 23 | résumé et pages d'informations Pokémon |
| fonts/ | 5 | petits éléments graphiques de police/flèches, pas une police complète vérifiée |
| interface/ et interface/swsh/ | 6 | curseur, icônes, cadres et éléments génériques |
| map_popup/ | 1 | popup de lieu, pas une carte régionale |
| text_window/ et text_window/swsh/ | 4 | fenêtres et cadres de message |
| types/swsh/ | 1 | icônes de types d'attaques |

**Matrice de couverture constatée :**

| Besoin du jeu | Ressource locale | Couverture | Compatibilité vérifiable maintenant | Réserve |
|---|---|---|---|---|
| Sac / inventaire | graphics/bag/swsh/ | Partielle au niveau des images | Présence et formats vérifiés | logique, textes, catégories et interactions absents de ce pack graphique |
| Équipe Pokémon | graphics/party_menu/swsh/ | Partielle | Présence et formats vérifiés | code du menu non importé |
| Stockage / boîtes | graphics/pokemon_storage/swsh/ | Partielle | Présence, PNG/BIN/PAL et dimensions PNG vérifiés | dépendances au système de stockage et aux données non importées |
| Résumé Pokémon | graphics/summary_screen/swsh/ | Partielle | Présence et formats vérifiés | pages et fonctions dépendent du code amont non importé |
| Dialogues / fenêtres | graphics/text_window/ | Graphismes de fenêtres seulement | Présence vérifiée | aucun script de dialogue Sunset Arise ni moteur de texte importé |
| Popup de carte | graphics/map_popup/swsh.png | Un popup | PNG présent | ne constitue ni une carte du monde ni une navigation |
| Pokédex | aucun sous-dossier dédié identifié dans ce pack | Non couvert par le lot Galar importé | absence dans ce sous-arbre | à fournir ou concevoir si le besoin est retenu |
| Menu principal / options / boutique | aucun écran dédié identifié dans ce pack | Non couvert par le lot Galar importé | absence dans ce sous-arbre | besoins à confirmer selon l'architecture et le parcours |
| Navigation tactile mobile | aucun ensemble d'éléments tactiles ou layout mobile identifié | Non vérifiée / non couverte par les fichiers observés | non testable sans application | adaptation ergonomique et essais sur téléphone nécessaires |

Les familles présentes couvrent donc des écrans Pokémon ciblés, pas une interface complète d'aventure. Les noms de dossiers et fichiers sont des indices de destination graphique, pas la preuve d'écrans fonctionnels.

**Dépendance amont vérifiée :** la source indiquée dans docs/third-party/montmoguri/IMPORT_SOURCE.md est https://github.com/montmoguri/pokeemerald-expansion. Le README amont conservé dans docs/third-party/montmoguri/README.md présente pokeemerald-expansion comme une base de ROM hack GBA construite sur la décompilation de pret/pokeemerald, et précise que ce n'est pas un jeu jouable autonome. Les branches graphiques citées dans la notice (bag, party, storage, summary, map popups et message box) possèdent aussi des fichiers C et des en-têtes associés dans le projet source, notamment src/party_menu.c, src/pokemon_storage_system.c, src/pokemon_summary_screen.c, src/field_message_box.c et des variantes src/swsh_*.c. **Ces systèmes de code ne sont pas importés dans Sunset Arise** : seule une sélection de graphismes l'est.

Conséquence technique : les PNG peuvent être inspectés comme images, mais les BIN et PAL relèvent du pipeline graphique GBA d'origine et ne sont pas démontrés comme directement utilisables dans un moteur web. La compatibilité visuelle, les palettes, l'assemblage des tuiles, les polices, les états interactifs, le rendu responsive et les performances mobiles restent **à tester après choix du moteur**. Aucun test d'intégration n'a été effectué.

**Crédits et droits :** conserver docs/third-party/montmoguri/CREDITS.md et IMPORT_SOURCE.md. Le README amont demande de créditer RHH / pokeemerald-expansion et propose d'indiquer la version de référence. L'autorisation de redistribution mentionnée dans la notice locale reste une déclaration du propriétaire, non une vérification juridique indépendante. La notice locale ne fixe pas de SHA immuable pour chacun des six heads de branche importés ; la provenance exacte fichier-par-fichier et les révisions de départ sont donc à mieux tracer avant toute redistribution publique.

### 10.2 Documentation des projets externes déjà réutilisés

**GameDataPacks Gen 9**
- Ressources locales : assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/, déjà inventoriées à **2 726 PNG** dans la passe précédente.
- Documentation locale : docs/third-party/gamedatapacks-gen9/IMPORT_SOURCE.md et UPSTREAM_README.md.
- L'UPSTREAM README décrit GameDataPacks comme un ensemble de données destiné à Pokémon Studio, organisé en audio, Data/Studio (JSON), textes CSV et graphiques. Il avertit que l'installation complète dans un projet Pokémon Studio modifié peut créer des conflits d'ID ; Sunset Arise n'a toutefois importé ici que le sous-ensemble graphique characters/, pas le datapack complet ni son audio.
- **Vérification de provenance approfondie (21 décembre 2026) : confirmée.** Le premier contrôle avait conclu à tort à une incohérence parce que l'API GitHub renvoyait un arbre récursif tronqué avant le dossier Gen 9. Le contrôle corrigé a parcouru successivement les sous-arbres non récursifs du commit épinglé 1fe96a463dad95e78eabad24601d4fdac7f8de08 jusqu'à Gen 9/scarlet-violet/graphics/characters/. Le sous-arbre terminal a exactement 2 726 entrées, sans troncature. Comparaison exhaustive des noms et SHA Git blob : 2 726/2 726 identiques au répertoire local, zéro fichier manquant, zéro fichier différent, zéro fichier supplémentaire. La source exacte du lot est donc confirmée au commit épinglé ; aucune action sur les assets n'est requise.
- Le README amont signale la licence Pokémon Studio ; la notice locale conserve les crédits et une autorisation directe rapportée par le propriétaire. Les droits des illustrations Pokémon restent distincts de la licence du dépôt.

**PokéSprite**
- Ressources locales : assets/items/pokesprite/items/, items-outline/ et data/ ; l'inventaire existant compte 1 074 images d'objets par variante (avec/sans contour) et 11 fichiers de données, soit 2 159 fichiers.
- Le README amont conservé dans docs/third-party/pokesprite/readme.md décrit des icônes d'objets de 32 × 32 pixels, avec et sans contour, ainsi que des fichiers de métadonnées/correspondances. Les sprites Pokémon de boîte décrits par l'amont ne sont pas la partie importée par la notice locale, qui limite l'import à items/, items-outline/ et data/.
- La licence MIT et le fichier contributeurs sont conservés dans docs/third-party/pokesprite/license.md et contributors.md. Le README indique que le crédit est apprécié mais non obligatoire. La licence du dépôt ne règle pas à elle seule les droits sur les illustrations Pokémon d'origine.

**PokéAPI**
- Ressources locales : data/pokemon/pokeapi/v2/csv/ : 187 CSV, plus deux JSON voisins dans data/ liés au domaine battle.
- Les notices docs/third-party/pokeapi/README.md, LICENSE.md et FUNCTIONAL_AUDIT.md identifient un snapshot PokéAPI épinglé et sous BSD-3-Clause. Les tables couvrent notamment espèces, formes, noms multilingues, stats, types, attaques, capacités, objets, évolutions, lieux et rencontres.
- Les tables locations.csv, location_names.csv, regions.csv et encounters.csv décrivent le référentiel Pokémon des jeux sources ; elles ne fournissent pas la géométrie, les cartes, les routes, les événements ou les rencontres personnalisées de Sunset Arise.
- L'audit fonctionnel local signale que les 187 tables n'ont pas été toutes chargées dans une base relationnelle et que les clés étrangères ne sont pas validées exhaustivement. Les groupes de versions des apprentissages d'attaques doivent être filtrés explicitement. La licence BSD-3-Clause doit être conservée ; elle ne concède pas les droits sur les marques ou illustrations Pokémon.

**Sprites humains DS**
- Les notices docs/third-party/ds-human-overworlds/IMPORT_AND_CREDITS.md, TECHNICAL_AUDIT_IA2.md et l'index central documentent les trois packs, leurs auteurs et les limites techniques.
- La passe visuelle IA2 est maintenant inscrite comme complète pour 1 064/1 064 PNG ; les mesures IHDR sont disponibles pour les 1 064. Le décodage exhaustif IDAT et la transparence effective pixel par pixel restent ouverts. Les autorisations rapportées sont non commerciales et non vérifiées juridiquement.

**Pokémon Showdown**
- Le dépôt contient third_party/pokemon-showdown/ et une notice docs/third-party/pokemon-showdown/LICENSE.md qui épingle la révision utilisée, identifie les fichiers de données extraits et le script scripts/build_gen9_battle_database.js.
- Le code/données de simulation de combat sont hors du périmètre de cette mission IA2 ; la licence MIT et les limites relatives aux marques et illustrations doivent rester attachées à cette provenance. Ce dépôt tiers ne constitue pas un moteur d'exploration.

### 10.3 Cartes, monde, audio et systèmes hors combat : recontrôle du dépôt

- Arbre actuel : assets/ contient les familles racines characters/, items/, pokemon/ et ui/. Aucun sous-arbre de cartes, tilesets de terrain, cartes de villes ou cartes de routes Sunset Arise n'a été identifié.
- Aucun fichier .tmx, .tmj, .tsx ou projet Tiled n'a été trouvé dans l'arbre suivi par Git.
- Aucun fichier audio courant (.wav, .mp3, .ogg, .m4a, .flac, .mid, .midi, .opus, .aac) ni dossier audio/musique/SFX n'a été identifié. La documentation amont GameDataPacks décrit des cris audio, mais aucun dossier audio de ce pack n'est présent dans l'import local Gen 9 vérifié.
- data/ contient 187 CSV PokéAPI et deux JSON du domaine battle ; les données de régions/lieux/rencontres sont des références structurées, pas des cartes Sunset Arise.
- Le dépôt racine ne présente pas de projet applicatif d'aventure : pas de package.json, index.html, projet moteur ou scène jouable à la racine. Quatre scripts Python/JavaScript d'audit et de génération de données sont présents sous scripts/. Le sous-arbre third_party/pokemon-showdown/ contient du code tiers de simulation, à ne pas confondre avec un moteur de jeu d'exploration.
- Le scénario, les dialogues, les quêtes, les événements, les connexions de cartes, les boutiques, les soins et les sauvegardes propres à Sunset Arise restent non trouvés dans le dépôt. Le scénario est toutefois déclaré comme déjà préparé par le propriétaire dans docs/CHARTER.md et docs/GLOBAL_INVENTORY_AND_ROADMAP.md : sa présence hors dépôt est à confirmer/intégrer, pas à réinventer.

### 10.4 Synthèse priorisée des décisions et dépendances

| Priorité | Sujet | État | Quand le traiter |
|---|---|---|---|
| P0 | Confirmer la source exacte des sprites Gen 9 GameDataPacks | **Résolu le 21-12-2026 : 2 726/2 726 noms et SHA Git blob identiques au dossier amont du commit épinglé** | Vérification terminée ; conserver le commit et les crédits dans la provenance |
| P1 | Scénario et liste des lieux/cartes/connexions | Déclarés existants hors dépôt, non intégrés | Avant architecture des cartes et événements |
| P1 | Choisir la structure de données des cartes et événements | Aucun format de carte ou graphe de région propre au jeu trouvé | Avant architecture du monde |
| P1 | Confirmer les besoins UI indispensables (Pokédex, menu principal, carte, options, tactile) | Le pack Galar ne couvre qu'une sélection d'écrans | Avant architecture UI ; intégration plus tard |
| P2 | Décoder/interpréter les BIN/PAL Galar et vérifier la conversion possible | Métadonnées de fichiers relevées, contenu brut non décodé | Après choix du moteur, avant intégration UI |
| P2 | Tester les écrans sur navigateur mobile/iPhone et Android | Aucun test d'application ni rendu responsive effectué | Après choix du moteur et prototype autorisé |
| P2 | Définir et sourcer musique, ambiances et SFX | Aucun fichier audio trouvé ; contenu hors dépôt à confirmer | Avant production audio, pas bloquant pour l'architecture initiale |
| P3 | Finaliser les mappings d'animations, dimensions et transparence des bibliothèques d'images | Audits partiels déjà disponibles | Avant intégration des ressources concernées |
| P3 | Compléter les contrôles relationnels PokéAPI et les règles de versions | Audit structurel préliminaire, non chargé en base | Avant intégration runtime des données Pokémon |
| Documentation amont | Montmoguri, PokéSprite, PokéAPI, DS et GameDataPacks | Notices amont locales disponibles ; lacunes précisées ci-dessus | Conserver les notices et crédits pendant toute réutilisation |

### 10.5 Sources consultées pour cette passe

Sources internes :
- docs/coordination/AI_WORK_SPLIT.md
- docs/CHARTER.md
- docs/GLOBAL_INVENTORY_AND_ROADMAP.md
- docs/DATA_AND_MAP_TOOLS_AUDIT.md
- docs/third-party/montmoguri/README.md, IMPORT_SOURCE.md, CREDITS.md
- docs/third-party/gamedatapacks-gen9/UPSTREAM_README.md, IMPORT_SOURCE.md
- docs/third-party/pokesprite/readme.md, license.md, contributors.md, IMPORT_SOURCE.md
- docs/third-party/pokeapi/README.md, LICENSE.md, FUNCTIONAL_AUDIT.md
- docs/third-party/ds-human-overworlds/IMPORT_AND_CREDITS.md, TECHNICAL_AUDIT_IA2.md
- docs/third-party/pokemon-showdown/LICENSE.md

Sources amont consultées en lecture seule :
- Montmoguri / pokeemerald-expansion : https://github.com/montmoguri/pokeemerald-expansion (README, branches graphiques SWSH et arborescences des branches citées dans la notice locale).
- GameDataPacks : https://github.com/PokemonWorkshop/GameDataPacks et l'arbre du commit 1fe96a463dad95e78eabad24601d4fdac7f8de08.
- PokéSprite : https://github.com/msikma/pokesprite, en complément du README et de la licence conservés localement.
- PokéAPI : https://github.com/PokeAPI/pokeapi, en complément du snapshot et de l'audit locaux.

**Bilan de la troisième mission IA2 :** la couverture réelle de l'UI Galar est caractérisée au niveau des fichiers et des familles d'écrans ; les limites de compatibilité GBA/web sont explicites ; les documentations des ressources réutilisées ont été rapprochées des imports locaux ; la provenance GameDataPacks Gen 9 est confirmée par comparaison exhaustive des 2 726 SHA Git blob ; les absences de cartes et d'audio ont été recontrôlées sur l'arbre Git courant. Aucun asset n'a été modifié, converti, déplacé ou importé. Aucun code de jeu ni fichier de combat n'a été modifié. Les tests d'intégration restent interdits tant que le moteur n'est pas choisi et autorisé.
