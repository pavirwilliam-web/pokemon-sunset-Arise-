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

## Tooling candidates

| Project | Intended role | What it provides | Acquisition status |
|---|---|---|---|
| https://github.com/platinvm/romkit | DS data inspection/extraction | Source code and browser/WASM toolchain; supports Gen 4/5 Pokémon formats and DS SDAT/Nitro formats | Source identified. Code is dual-licensed MIT/Apache-2.0; extracted game data remains separately rights-controlled. ROM files are user-supplied and must not be committed. |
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

The owner has authorized beginning acquisition work. The next operation is to verify the exact source files and permission scope, then import eligible original/community-created assets with credits and checksums. ROM Kit may be used as a local/browser-side inspection tool with a legally obtained user-supplied dump; its extracted output is not automatically eligible for upload to this public repository.

No asset files are marked as imported or tested by this register alone.
