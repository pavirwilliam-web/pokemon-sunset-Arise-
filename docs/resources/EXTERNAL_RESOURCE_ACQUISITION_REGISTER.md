# External Resource Acquisition Register — Pokémon Sunset Arise

**Status:** acquisition authorized by the project owner in chat on 21 December 2026; actual asset import is staged and must be evidenced file by file.  
**Scope:** candidate GitHub repositories for DS-era maps, graphics, audio, extraction tools and documentation.  
**Important:** an author's permission covers only material they own or are authorized to redistribute. It does not transfer Nintendo's rights in game-derived material. No commercial ROM/dump is stored in this repository.

## Acquisition rules

1. Preserve each source URL, author, original filename/path, checksum, license or written permission, required credit, modification permission and redistribution scope.
2. Import only files whose provenance and redistribution permission are established. Record owner-reported permission separately from independently inspectable license text.
3. Keep tools, original community-created assets, and game-derived Nintendo data in separate folders and records.
4. Do not commit ROM images, copyrighted game dumps, or extracted Nintendo-owned audio/graphics/models/maps to this public repository unless the project owner has documented a valid authorization from the relevant rights holder.
5. Do not treat a tool's open-source license as a license for the files it extracts.
6. Convert only after provenance and intended use are recorded. Preserve originals and credits; use checksums to detect accidental changes.

## Verified acquisition status — 21 December 2026

The current repository tree was inspected after the latest resource workflows:

- **1,067 DS human overworld files** are already committed under `assets/characters/overworld/ds/source-packs/`: 235 Gen 4 VanillaSunshine compilation files, 496 Gen 4 PurpleZaffre files, and 336 Gen 5 PurpleZaffre files. See `docs/third-party/ds-human-overworlds/IMPORT_AND_CREDITS.md` for the owner-reported permission scope and credits.
- **Four tileset PNGs** are already committed: Shade's Puny World and Puny Dungeon, MarmadileManteater's Puny Trees extension, and Ritpop's Modern Houses candidate. Their source records are under `docs/third-party/`.
- Successful Actions runs: [Puny World/Dungeon](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50868355217), [Puny Trees](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50868819156), and [Modern Houses candidate](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50869031054).
- A later repeat attempt of the DS human-overworld importer failed because the Eevee Expo Gen 5 download URL returned HTML instead of a ZIP. This did not remove the previously imported files; all 336 Gen 5 files remain in the repository.
- The battle SFX workflow completed successfully (run 50873036473), importing six documented third-party CC0 effects and the shiny discovery WAV. The generator now defines additional original super-effective and critical-hit WAV cues; a follow-up run is being triggered because those two files were not present in the first run's committed tree.
- No Nintendo music files have been imported. Music remains deferred for the owner to supply later.
- Pokémon cries are imported and tree-verified through `.github/workflows/import-pokemon-cries.yml`. Run [50873947070](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50873947070) succeeded on attempt 2. The pinned PokeAPI/cries commit is `b3a9044bb839b5e3152aaa536c7b463a0fcf0140`; the repository contains 1,351 `latest` and 673 `legacy` OGG files (2,024 total), plus upstream README/LICENSE, provenance, import counts and SHA-256 checksums. The project owner confirms authorization has been received; this is recorded as owner-reported in `PROVENANCE.txt`. Audio import is complete; engine playback integration remains pending. Research: [POKEMON_CRY_ACQUISITION_RESEARCH.md](POKEMON_CRY_ACQUISITION_RESEARCH.md).
- The current `assets/tilesets/` tree contains no complete Platinum/HGSS/BW/B2W2 map/environment extraction. Generic CC0 sheets are starter assets only, not substitutes for complete DS environment resources.

See [DS_ASSET_ACQUISITION_STATUS.md](DS_ASSET_ACQUISITION_STATUS.md) for the verified inventory, source links, workflow runs, and next actions.

## Tooling candidates

| Project | Intended role | What it provides | Acquisition status |
|---|---|---|---|
| https://github.com/platinvm/romkit | Local ROM inspection/extraction | Vendored source and successful browser/WASM build; extracts Gen 3 cries and Gen 4/5 DS SDAT cries, but not a complete Gen 1–9 set | Source pinned and vendored; code is dual-licensed MIT/Apache-2.0. Extracted game data remains separately rights-controlled. ROM files are user-supplied and must not be committed. |
| https://github.com/PokeAPI/cries | Pokémon cries | 2,024 OGG files across latest (1,351) and legacy (673) sets; README states Gen 1–9 coverage and files are keyed by PokéAPI IDs | Imported and tree-verified under `assets/audio/pokemon-cries/pokeapi/`; owner-reported authorization recorded in `PROVENANCE.txt`; upstream README/LICENSE and SHA-256 checksums retained. Engine playback integration remains pending. See [cry acquisition research](POKEMON_CRY_ACQUISITION_RESEARCH.md). |
| https://github.com/Gota7/NitroTools | DS audio/data tooling | Nintendo DS format utilities | Source identified; inspect current license and exact files before reuse. |
| https://github.com/Kermalis/VGMusicStudio | Audio inspection | Video-game audio format playback/conversion tooling | Source identified; inspect current license and exact files before reuse. |
| https://github.com/Trifindo/Pokemon-DS-Map-Studio | DS map editing | Map authoring/inspection workflow | Source identified; inspect current license and exact files before reuse. |
| https://github.com/DS-Pokemon-Rom-Editor/DSPRE | DS ROM/map editing | Platinum/HGSS-oriented editing tools | Source identified; inspect current license and exact files before reuse. |
| https://github.com/hzla/Pokeweb-Live | Gen 5 editing | Gen 5 data and map-related tooling | Source identified; inspect current license and exact files before reuse. |
| https://github.com/Project-Holon/kenon | Gen 5 modding | Black/White native-port modding tools | Source identified; MIT license reported by project; verify before vendoring. |
| https://github.com/969981/FrostsGen5Editor | Gen 5 editing | B2W2 and partial BW editing tools | Source identified; inspect current license and exact files before reuse. |
| https://github.com/pret/pokeplatinum | Platinum decompilation research | Decompiled project source, not a ready-to-use asset pack | Source identified; no ROM or extracted asset import planned. |
| https://github.com/pret/pokeheartgold | HGSS decompilation research | Disassembly/decompilation project | Source identified; no ROM or extracted asset import planned. |
| https://github.com/pret/pokegold | Gold/Silver research | Disassembly project | Source identified; no ROM or extracted asset import planned. |
| https://github.com/Trinsic64/Heartfelt-Gold | HGSS mapping research | Mapping documentation and project resources | Source identified; repository says resources are for study/troubleshooting/mapping; redistribution permission must be checked per file. |
| https://github.com/alpharemaster/pokebw2music | BW2 research | Decompilation project | Source identified; not presumed to contain redistributable soundtrack files. |
| https://github.com/booooorb/BW2-Trainer-Class-Music-Editor | BW2 audio tooling | Trainer music assignment patcher | Source identified; tool, not a soundtrack pack. |

## Asset families to inventory

- Black/White and Black 2/White 2: 2D tiles, map graphics, buildings/props, trainer/overworld graphics, icons and audio.
- Platinum: map/environment resources, textures/models, sprites and audio.
- HeartGold/SoulSilver: map/environment resources, textures/models, sprites and audio.
- Gold/Silver: Gen 2 map/tile resources and audio.
- Sound: distinguish original community-created compositions from Nintendo soundtrack recordings or extracted SDAT sequences.

## Current execution boundary

The owner has authorized beginning acquisition work. The DS human-overworld packs and CC0 tileset sheets listed in the verified status section are already imported. Further DS map/environment assets remain in research and rights review. ROM Kit may be used as a local/browser-side inspection tool with a legally obtained user-supplied dump; its extracted output is not automatically eligible for upload to this public repository. No music files have been imported.
