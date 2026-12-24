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


## Ressources source non sélectionnées

Le sous-dossier source Graphics/Characters contient 1 461 fichiers directs hors followers : 990 ont été importés dans ce lot Personnages, et 471 restent conservés dans assets/reunion-dx/library/Graphics/Characters/ sans copie automatique. Ce reliquat mélange plusieurs types de sprites et styles ; il devra être sélectionné visuellement avant un éventuel import, afin de ne pas réintroduire des personnages de qualité ou de style non retenus.

Le relevé transversal est disponible dans [REUNION_DX_GRAPHICS_SOURCE_COVERAGE_2026-12-24.md](../11_DOCUMENTATION/REUNION_DX_GRAPHICS_SOURCE_COVERAGE_2026-12-24.md).


## Complément Re:Union DX — Graphics/Characters

Le contrôle transversal a identifié **378 chemins PNG** à la racine de `assets/reunion-dx/library/Graphics/Characters/` qui n'étaient pas encore représentés dans les catégories 01_POKEMON et 02_PERSONNAGES. Ils ont été importés sans modification dans `fichiers/reunion-dx/Graphics/Characters/`, en conservant les noms source.

- [Manifeste du complément](REUNION_DX_CHARACTERS_COMPLEMENT_IMPORT_MANIFEST.json) : 378 chemins, 334 blobs uniques, SHA Git et tailles.
- Les sous-dossiers `Followers`, `Followers shiny`, `MSteps` et `Shadows` étaient déjà couverts ; ils n'ont pas été copiés une seconde fois.
- Vérification après import : 1 380 fichiers dans le dossier Characters de destination ; les 378 entrées du manifeste correspondent toutes à leur SHA Git attendu.


## Chemins Characters Re:Union DX préservés

En complément des 378 sprites importés, **87 chemins source supplémentaires** à la racine de `Graphics/Characters` ont été ajoutés comme alias de contenu déjà présent dans la bibliothèque. Cela préserve les noms de fichiers source pour les sprites de personnages, les dresseurs, les arbres à baies et autres éléments animés classés dans ce dossier source.

- Manifeste transversal des alias (87 chemins Characters + 77 chemins Followers) : [REUNION_DX_CHARACTERS_PATH_ALIASES_IMPORT_MANIFEST.json](REUNION_DX_CHARACTERS_PATH_ALIASES_IMPORT_MANIFEST.json).
- Vérification finale : 1 461/1 461 fichiers à la racine de Characters et tous les chemins Followers/Followers shiny correspondent aux SHA source.
