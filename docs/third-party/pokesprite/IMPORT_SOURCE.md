# PokéSprite item resources

Source repository: https://github.com/msikma/pokesprite

Imported directories: `items/`, `items-outline/`, `data/`, and `pokemon-gen8/` (regular and shiny box sprites). The Gen 8 Pokémon sprites are stored in `assets/pokemon/box/pokesprite/gen8/`; item graphics are stored in `assets/items/pokesprite/`.
The repository's license file and contributor information are preserved here.
Pokémon artwork rights and the repository code license are separate matters; the project owner has directly authorized the public redistribution described for Pokémon Sunset Arise.


## Import execution — 21 December 2026

GitHub Actions workflow: `.github/workflows/import-galar-ui-and-pokesprite.yml`  
Successful run: https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50868236401

Imported Gen 8 box-sprite counts from the upstream `pokemon-gen8` directory:
- 1,352 regular PNG files.
- 1,353 shiny PNG files.
- 2,710 files total, including 5 top-level support images.

The same workflow also imported Galar-inspired party, PC storage, summary and bag UI graphics, plus PokéSprite item graphics. These are source assets only; no engine integration or runtime test was performed.
