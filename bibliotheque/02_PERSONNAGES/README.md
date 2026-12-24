# Dossier de bibliothèque

Emplacement réservé aux ressources de cette catégorie. Déposer uniquement les fichiers validés, avec provenance, crédits, dimensions, format et compatibilité documentés. Les animations restent intégrées au dossier de la ressource à laquelle elles appartiennent. Ne pas dupliquer les fichiers entre catégories.

## Revue Pokémon Z

- [Revue des personnages, PNJ et sprites de monde Pokémon Z](REVUE_PERSONNAGES_PNJS_POKEMON_Z.md)
- Les 16 fichiers PNG de premier niveau de `assets/pokemon-z/characters/` sont copiés sous `fichiers/pokemon-z-characters/` (16/16, SHA concordants) ; le 17e élément du dossier source est le sous-dossier `targeted-extraction`.
- L'extraction ciblée `Graphics/Characters` contient 67 PNG : 31 candidats de sprites Pokémon, référencés dans `01_POKEMON`, et 36 ressources de protagonistes/dresseurs, déjà présentes dans deux chemins de la bibliothèque Personnages. Les 36/36 correspondent à la source par SHA-256 ; les deux copies de bibliothèque sont elles-mêmes identiques.
- Les 36 ressources protagonistes se répartissent en 30 fichiers de déplacement (marche/course, vélo, surf, pêche et pêche en surf, deux genres × trois poses) et six sprites `trchar000` à `trchar005`. Les six variantes de plongée attendues restent absentes.
- [Bilan détaillé de l'extraction ciblée](EXTRACTION_CIBLEE_PROTAGONISTES_POKEMON_Z.md). Les ressources sont récupérées, mais leur validation visuelle et leur compatibilité avec le jeu cible ne sont pas acquises.

- [Recherche des données source Pokémon Z (cartes, événements et graphismes référencés)](RECHERCHE_DONNEES_SOURCE_POKEMON_Z.md)


## Import Re:Union DX — personnages et dresseurs

Le lot graphique Re:Union DX a été complété dans cette catégorie à partir de `assets/reunion-dx/library/Graphics/` :

- **990 sprites de personnages** importés dans `fichiers/reunion-dx/Graphics/Characters/` ; les 6 contenus binaires déjà présents dans les bibliothèques Pokémon/Personnages n'ont pas été dupliqués.
- **316 sprites de dresseurs** importés dans `fichiers/reunion-dx/Graphics/Trainers/`.
- **8 ressources de déplacement** (`MSteps`) et **2 ombres** importées dans les sous-dossiers correspondants.
- Les fichiers ont été ajoutés en réutilisant leurs blobs Git source : aucune image n'a été redimensionnée, convertie ou retouchée.
- Les followers Pokémon normaux et shiny restent classés dans `01_POKEMON`, et ne sont pas mélangés à ce lot de personnages humains/génériques.

Manifeste détaillé des 1 316 fichiers importés : [REUNION_DX_PERSONNAGES_IMPORT_MANIFEST.json](REUNION_DX_PERSONNAGES_IMPORT_MANIFEST.json).


## Suiveurs Pokémon — classement séparé

Les dossiers Re:Union DX `Graphics/Characters/Followers` et `Followers shiny` sont classés dans `01_POKEMON/fichiers/reunion-dx/Graphics/Characters/`, car il s'agit de sprites Pokémon suiveurs, pas de personnages humains. Leur import unique et les alias sont consignés dans `01_POKEMON/REUNION_DX_FOLLOWER_SPRITES_IMPORT_MANIFEST.json`.


## Couverture des ressources overworld

- `assets/characters/overworld/` : **1 070 fichiers** de sprites humains et candidats de personnages. Les 1 070 contenus sont déjà représentés dans la catégorie 02 par SHA Git, notamment sous `characters-overworld/` et `ds-human-overworlds/`. Aucun contenu source ne manque ; les chemins de destination sont organisés par familles de ressources plutôt que recopiés à la racine source.
- `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/` : **2 726 sprites Pokémon overworld**. Ils sont classés dans `fichiers/pokemon-overworld/gamedatapacks/gen9/scarlet-violet/characters/` ; contrôle exact : 2 726/2 726 chemins et SHA identiques.
- La bibliothèque conserve séparément les personnages humains, les Pokémon suiveurs et les sprites Pokémon overworld. Ne pas mélanger ces trois familles.

## Couverture finale Graphics/Characters Re:Union DX

Le dossier source `assets/reunion-dx/library/Graphics/Characters/` contient **4 230 fichiers** : 1 461 fichiers directs, 1 383 Followers, 1 376 Followers shiny, 8 MSteps et 2 Shadows. Tous les contenus et chemins source sont maintenant représentés dans les catégories 01_POKEMON et 02_PERSONNAGES :

- 990 sprites de personnages du premier import ; 378 compléments importés ensuite (334 blobs uniques).
- 87 alias de chemins ajoutés pour préserver les noms source sans dupliquer les contenus déjà présents.
- 6 chemins étaient déjà présents à l'identique dans les catégories Pokémon/Personnages.
- Les 77 chemins Followers manquants à leur emplacement source ont été rétablis dans 01_POKEMON ; MSteps 8/8 et Shadows 2/2 sont exacts.
- Vérification finale : 1 461/1 461 fichiers directs, 1 383/1 383 Followers, 1 376/1 376 Followers shiny, 8/8 MSteps et 2/2 Shadows correspondent à la source par SHA Git.

Le manifeste transversal des alias est disponible ici : [REUNION_DX_CHARACTERS_PATH_ALIASES_IMPORT_MANIFEST.json](REUNION_DX_CHARACTERS_PATH_ALIASES_IMPORT_MANIFEST.json).


## Chemins Characters Re:Union DX préservés

En complément des 378 sprites importés, **87 chemins source supplémentaires** à la racine de `Graphics/Characters` ont été ajoutés comme alias de contenu déjà présent dans la bibliothèque. Cela préserve les noms de fichiers source pour les sprites de personnages, les dresseurs, les arbres à baies et autres éléments animés classés dans ce dossier source.

- Manifeste transversal des alias (87 chemins Characters + 77 chemins Followers) : [REUNION_DX_CHARACTERS_PATH_ALIASES_IMPORT_MANIFEST.json](REUNION_DX_CHARACTERS_PATH_ALIASES_IMPORT_MANIFEST.json).
- Vérification finale : 1 461/1 461 fichiers à la racine de Characters et tous les chemins Followers/Followers shiny correspondent aux SHA source.
