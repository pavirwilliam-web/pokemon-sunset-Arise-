# Revue globale des ressources extraites de Pokémon Z

Contrôle de l'extraction et du rangement physique dans la bibliothèque — 22 décembre 2026.

## Périmètre de l'extraction

Le manifeste `assets/pokemon-z/IMPORT_MANIFEST.json` recense **10 120 fichiers** répartis dans six familles. Les copies correspondantes sont présentes dans les catégories de la bibliothèque via `scripts/library/sync_library_files.py`. Les originaux `assets/pokemon-z/` sont conservés.

| Famille du manifeste | Fichiers | Destination de bibliothèque |
|---|---:|---|
| Pokémon battlers | 5 659 | `01_POKEMON/fichiers/pokemon-z/` |
| Interface | 595 | `03_INTERFACE/fichiers/pokemon-z/` |
| Personnages | 16 | `02_PERSONNAGES/fichiers/pokemon-z-characters/` |
| Objets / icônes et images associées | 3 628 | `06_OBJETS/fichiers/pokemon-z-items/` |
| Monde / carte | 210 | `04_TILESETS/fichiers/pokemon-z-world/` |
| Animations de combat | 12 | `08_EFFETS_VISUELS/fichiers/pokemon-z-battle/` |
| **Total** | **10 120** | |

Dans les ressources Monde, 66 fichiers sont dans `world/Characters/`, en plus des 16 fichiers de `characters/`. Ils sont donc bien rangés avec les ressources de carte et de personnages correspondantes. Les 210 fichiers Monde comprennent également 24 Autotiles, 49 Tilesets, 39 Fogs et 32 Panoramas.

## Contrôle des doublons binaires

Comparaison SHA-256 des 10 120 copies Pokémon Z :

- **192 groupes** contiennent plusieurs chemins ayant exactement la même empreinte.
- Cela représente **522 copies supplémentaires** au-delà d'un exemplaire par empreinte.
- Les groupes se répartissent entre Pokémon (84), objets/icônes (81), interface (24), personnages (2) et monde (1).
- **Aucun groupe de doublon exact ne traverse deux familles** du manifeste.
- Les répétitions sont conservées : elles peuvent être des alias intentionnels, des ressources référencées par plusieurs identifiants ou des variantes de chemins nécessaires au jeu source.

Comparaison avec les ressources déjà présentes hors Pokémon Z :

- Aucun fichier du lot Pokémon Z `items` ne partage une empreinte SHA-256 avec les 2 159 fichiers de la famille PokéSprite.
- Cela confirme l'absence de doublon binaire entre ces deux lots, mais ne permet pas de conclure qu'ils représentent des objets visuellement différents ou des objets différents en jeu.
- Un contrôle visuel et une table de correspondance ID/nom/fonction restent nécessaires, notamment pour distinguer les Poké Balls remasterisées de style Légendes Pokémon : Arceus des Balls classiques.

## Ce qui est déjà récupéré en tant que fichiers

- Battlers Pokémon : 5 659 PNG copiés, mais la sélection finale reste limitée aux Pokémon originaux/exclusifs de Pokémon Z et à leurs ressources associées. Les espèces officielles déjà existantes ne doivent pas être ajoutées simplement parce qu'elles figurent dans le lot.
- Personnages : les 16 fichiers de `characters/` et les 66 ressources de `world/Characters/` sont présents dans la bibliothèque. Il reste à identifier les protagonistes, PNJ, animations, variantes et éventuelles ressources manquantes.
- Monde : les autotiles, tilesets, panoramas, brouillards et ressources de personnages du monde sont copiés.
- Interface : les images de crafting sont présentes dans le sous-dossier `Pictures/Crafting/`, avec le reste des ressources d'interface.
- Objets : les 3 628 fichiers sont copiés, mais leur contenu doit encore être relié aux véritables entrées d'objets du jeu. Les icônes numérotées ne sont pas toutes identifiées.
- Animations de combat : 12 images sont copiées dans la rubrique des effets visuels. Leur contrôle SHA-256 donne 12 empreintes uniques, aucun doublon exact interne et aucun doublon exact avec les 13 autres fichiers d'animations/combats comparés. Les deux fichiers Shadow Ball aux noms proches sont distincts et conservés. Voir [REVUE_ANIMATIONS_COMBAT_POKEMON_Z.md](08_EFFETS_VISUELS/REVUE_ANIMATIONS_COMBAT_POKEMON_Z.md).

## Lacunes de données à ne pas confondre avec des fichiers graphiques

Le manifeste extrait ne contient que six familles de ressources graphiques listées ci-dessus. Le contrôle des animations porte sur les 12 PNG importés ; il ne certifie pas les séquences, timings, sons ni références de mouvements, qui dépendent encore des données/scripts source. Il ne contient pas de fichiers de données ou de scripts décrivant :

- le système de fabrication complet, les recettes, ingrédients, quantités, conditions et stations ;
- la base structurée des objets, leurs noms, descriptions, catégories, effets et prix ;
- le système de monture et ses règles, déclencheurs, animations et restrictions ;
- les descriptions et données structurées des capacités et talents ;
- les associations complètes entre Pokémon originaux de Z, formes, sprites, animations et données de jeu.

Ces éléments ne doivent pas être considérés comme récupérés sur la seule présence d'icônes ou d'images d'interface. Il faudra les retrouver dans les données complètes du jeu source ou dans les fichiers de documentation associés, puis les importer séparément.

## Règles de sélection à appliquer ensuite

1. Pokémon : retenir exclusivement les créations originales de Pokémon Z et toutes leurs ressources associées ; exclure les espèces officielles déjà existantes.
2. Personnages : retenir les protagonistes et l'ensemble des PNJ/personnages du jeu, avec toutes les vues, animations et variantes disponibles.
3. Objets : constituer un catalogue complet et différencier les versions graphiques distinctes même si leur fonction ou leur nom est identique.
4. Craft : récupérer le système et les données de recettes, pas seulement les images.
5. Carte : garder les tuiles, autotiles, tilesets, panoramas, brouillards, décors et ressources de construction du monde.
6. Données de combat : récupérer les descriptions et données des capacités et talents lorsqu'elles sont disponibles dans les fichiers source.
7. Montures : récupérer le système et les ressources si leur présence est confirmée dans les données complètes de Pokémon Z.

## État

Le rangement physique des 10 120 fichiers extraits est vérifié par le manifeste de copies. Ce rapport ne certifie ni l'intégralité des systèmes de jeu ni la compatibilité finale avec Sunset Arise. Aucune ressource originale n'a été supprimée, et aucun fichier n'a été fusionné ou remplacé sur la seule base d'un nom similaire.
