# Pokémon box and menu sprites — Gen 8 source review

**Project:** Pokémon Sunset Arise  
**Owner:** P2 / ChatGPT  
**Review date:** 21 December 2026  
**Status:** Source research and documentation only. No asset files downloaded, copied, modified, integrated or tested. No permission to redistribute has been established by this review.

## 1. Purpose and terminology

This document records candidate small Pokémon representations for the game's interface: party summaries, PC boxes, Pokémon selection, Pokédex lists and item/target selection screens.

The owner's everyday term is **chibi Pokémon**. For asset selection, distinguish:
- **Box sprites:** compact character sprites designed to represent Pokémon in storage boxes and roster grids.
- **Menu icons:** smaller or square icons intended for menu/list presentation.
- **Battle sprites:** front/back combat artwork; not the target of this document.
- **Overworld sprites:** walking/following map sprites; not the target of this document.

The requested source scope is Pokémon content through **Generation VIII inclusive**. Generation IX is explicitly outside this request.

## 2. Preferred candidate — PokéSprite

- Repository: https://github.com/msikma/pokesprite
- Visual index, Gen 8: https://msikma.github.io/pokesprite/overview/dex-gen8
- New Gen 8 sprites index: https://msikma.github.io/pokesprite/overview/dex-gen8-new.html
- Main directory: `pokemon-gen8`
- Documented box-sprite canvas: **68 × 56 px**.
- The repository describes Gen 8 Sword/Shield coverage including DLC, with older-generation sprites reused/padded where no new Gen 8 sprite exists.
- It includes custom shiny box sprites, metadata for species/forms, and database files such as `data/pokemon.json`; the form metadata distinguishes aliases, previous-generation art, unofficial edits and gender variants.
- It also contains Gen 3–8 item sprites, but those are not the primary subject of this request.

**Assessment:** strongest candidate for PC boxes and compact party/selection representations because its box-sprite purpose, dimensions and form metadata are explicitly documented. It is not a claim that every sprite is newly drawn in Gen 8; many older species reuse earlier-generation art adapted to the Gen 8 canvas.

**Important layout note:** PokéSprite documents substantial transparent padding and recommends controlled overlap when displaying many box sprites in a grid. This must be considered later by UI layout, not silently baked into the source assets.

## 3. Complementary candidate — PokeAPI sprites

- Repository: https://github.com/PokeAPI/sprites
- Sprite browser: https://pokeapi.github.io/sprites/
- Sword/Shield directory family: `sprites/pokemon/versions/generation-viii/sword-shield/`
- Sword/Shield menu icons: PNG, **68 × 68 px**, with a female icon variant where available.
- Sword/Shield front/back sprites and female/shiny variants are also present, but those are separate from the compact menu-icon use case.
- The repository also lists Generation VIII sets for Brilliant Diamond/Shining Pearl and Legends: Arceus; these are game-specific variants and should not be mixed with the Sword/Shield style without an explicit UI decision.

**Assessment:** useful secondary source for square Sword/Shield menu icons. Do not assume that a 68 × 68 menu icon is interchangeable with PokéSprite's 68 × 56 box sprite; their silhouettes, padding and visual conventions differ.

## 4. Coverage and mapping requirements

Before any import, a later resource audit must verify:
1. Species coverage through the approved Gen 8 roster, including DLC additions.
2. Regional forms and other forms that are actually part of the game's approved Pokédex.
3. Gender variants only where the appearance differs and the source provides them.
4. Normal and shiny variants, while marking custom shiny artwork as community-created rather than original game extraction.
5. Stable mapping from the project's species/form identifiers to source filenames and metadata keys.
6. Missing, aliased, duplicated, unofficial or legacy-reused sprites.
7. Image dimensions, transparency, canvas alignment and visual consistency at the intended UI scale.

The final species/form roster is content-owned and must be reconciled with the approved regional Pokédex. This review does not create or imply that roster.

## 5. Rights, attribution and redistribution gate

**PokéSprite:** its repository explicitly states that sprite images are © Nintendo / Creatures Inc. / GAME FREAK Inc.; the MIT license applies to the code and other non-image project material, not to the Pokémon sprite images. Therefore the repository's MIT badge is not permission to republish the artwork in Sunset Arise.

**PokeAPI sprites:** the repository provides sprite files and a repository-level license link, but the existence of that code/repository license must not be treated as proof that the underlying Pokémon artwork is independently licensed for redistribution. The individual source/contributor and underlying rights must be checked before copying assets into the public Sunset Arise repository or distributing them with a browser/APK build.

Current decision:
- Research/reference use: documented.
- Public re-upload, modification, repackaging, browser distribution or APK distribution: **not cleared by this review**.
- No permission from either source maintainer or relevant rights holder is recorded here.
- Preserve source links, contributor credits and any future written permission evidence if obtained.
- Do not copy asset binaries into Sunset Arise until the owner confirms the applicable permission/rights basis.

## 6. Provisional recommendation

1. Use **PokéSprite Gen 8 box sprites** as the primary visual candidate for PC boxes and compact party/selection rows.
2. Evaluate **PokeAPI Sword/Shield 68 × 68 menu icons** as a complementary candidate for square menu contexts, not as an automatic replacement for box sprites.
3. Keep the interface asset family separate from battle sprites and overworld walking sprites.
4. Keep Gen 9 out of this acquisition scope.
5. Treat both sources as research candidates only until rights and redistribution scope are explicitly cleared.

## 7. Deferred work

No bulk download, asset inventory, visual QA, format conversion, sprite-sheet generation, UI integration, runtime test or repository asset import was performed. These require a separate explicit authorization where they go beyond documentary research.

## 8. Sources checked

- PokéSprite repository and README: https://github.com/msikma/pokesprite
- PokéSprite Gen 8 overview: https://msikma.github.io/pokesprite/overview/dex-gen8
- PokéSprite Gen 8 new-sprites overview: https://msikma.github.io/pokesprite/overview/dex-gen8-new.html
- PokeAPI sprites repository: https://github.com/PokeAPI/sprites
- PokeAPI sprite browser: https://pokeapi.github.io/sprites/
