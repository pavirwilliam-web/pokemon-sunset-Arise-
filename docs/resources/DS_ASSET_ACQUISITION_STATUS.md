# DS Resource Acquisition Status — Pokémon Sunset Arise

**Checked:** 21 December 2026  
**Repository:** https://github.com/pavirwilliam-web/pokemon-sunset-Arise-

## Confirmed resources already present

### Human overworld sprites

The public repository already contains **1,067 files** across three separately preserved source packs:

| Pack | Generation/style | Files | Provenance |
|---|---:|---:|---|
| ALL Official Gen 4 Overworld Sprites v1.5 | Gen 4 / DPPt-HGSS | 235 | VanillaSunshine compilation; credits include Neo-Spriteman, PurpleZaffre, Maicerochico and AtomicReactor |
| ULTIMATE Gen 4 Overworlds Pack | Gen 4 / DPPt-HGSS | 496 | PurpleZaffre |
| ULTIMATE Gen 5 Overworlds Pack | Gen 5 / BW-B2W2 | 336 | PurpleZaffre |

Files are under `assets/characters/overworld/ds/source-packs/`. The importer preserved the three archives separately and recorded the owner's report of direct permission from the pack authors in `docs/third-party/ds-human-overworlds/IMPORT_AND_CREDITS.md`. This permission record is owner-reported and is not an independent legal opinion about any underlying third-party game-derived content.

A second attempt of the DS import workflow failed when the Eevee Expo Gen 5 download endpoint returned an HTML page instead of a ZIP. The earlier successful import is intact: all 336 Gen 5 files are present. Do not re-run the broken downloader just to duplicate those files; fix the endpoint only if a future source update is required.

## Confirmed tilesets already present

There are **four PNG sheets** under `assets/tilesets/`:

| Asset | Location | Status |
|---|---|---|
| Shade — Puny World | `environment/cc0/puny-world/` | CC0 source recorded; base overworld candidate |
| Shade — Puny Dungeon | `interiors/cc0/puny-dungeon/` | CC0 source recorded; dungeon/interior candidate |
| MarmadileManteater — Puny Trees | `environment/cc0/puny-trees/` | CC0 source recorded; supplementary tree sheet |
| Ritpop — Modern Houses | `candidates/cc0/ritpop-modern-houses/` | CC0 candidate only; grid/palette compatibility not yet validated |

Successful GitHub Actions runs:
- Puny World + Dungeon: https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50868355217
- Puny Trees: https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50868819156
- Modern Houses candidate: https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50869031054

These are useful starter sheets, not complete DS town/route/cave tilesets and not a final art-direction decision.

## DS map/environment resources still missing

No Platinum, HGSS, BW or B2W2 map tilesets, buildings, props, terrain textures, map chunks or complete environment packs were found in the project's current `assets/tilesets/` directory. The four sheets above are generic community CC0 assets, not extracted DS maps.

Potential research leads:
- https://github.com/Trinsic64/Heartfelt-Gold — HGSS map research and Pokémon DS Map Studio project material; inspect file-level terms before copying.
- https://github.com/jls-dchrn/HGSS_pokemon_tileset — reformatted HGSS-style tileset credited to SirMalo; no repository license was established in the checked README, so do not copy it to the public repo until all relevant rights are documented.
- https://www.pokecommunity.com/threads/elite-tile-sets-pok%C3%A9mon-bw-tilesets.436022/ — BW RPG Maker XP tileset pack; it appears to include game tiles, so author permission alone may not clear the underlying Nintendo-owned graphics.
- https://github.com/Project-Holon/aletheia and https://github.com/Project-Holon/eidos — BW source/port research projects; their README states they do not distribute copyrighted game assets. They are not tileset packs.

## Extraction and inspection tools

- https://github.com/platinvm/romkit — best cross-generation candidate for browser/WASM inspection and extraction of Gen 4/5 resources, including DS NitroFS/NARC and audio formats. Its own code is dual-licensed MIT/Apache-2.0; files extracted from a user-supplied ROM remain game-derived and are not automatically cleared for public redistribution.
- https://github.com/Gota7/NitroTools — DS Nitro/SDAT tooling; tool, not a music collection.
- https://github.com/Kermalis/VGMusicStudio — audio inspection/conversion tool; not a soundtrack pack.
- https://github.com/Trifindo/Pokemon-DS-Map-Studio and https://github.com/DS-Pokemon-Rom-Editor/DSPRE — map editing/inspection tools; not ready-made map packs.
- https://github.com/hzla/Pokeweb-Live and https://github.com/969981/FrostsGen5Editor — Gen 5 editing tools.
- https://github.com/Project-Holon/kenon — Gen 5 modding research/tooling.

These tools have not been vendored into the game repository. Their source trees, dependencies, target platforms and individual licenses must be reviewed before choosing which one to maintain. ROM Kit is the strongest initial candidate for a browser-first workflow because it supports WASM and local user-selected ROM input.

## Audio

The community battle SFX workflow completed successfully (run 50873036473): six third-party CC0 OGG effects and the original shiny discovery WAV are committed under `assets/audio/sfx/`, with `SHA256SUMS.txt`. The generator script now defines three original WAV cues (shiny discovery, super-effective, critical hit); the first completed run appears to have used the earlier script revision, so a follow-up run is being triggered to verify that all three generated WAVs are committed.

No Nintendo music files are in this repository. Music remains deferred for the owner to supply separately. No ROM, music dump or SDAT archive is to be uploaded as part of this acquisition pass.

Pokémon cries are imported and verified from PokeAPI/cries through `.github/workflows/import-pokemon-cries.yml`. GitHub Actions run [50873947070](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50873947070) succeeded on attempt 2. The repository contains 1,351 `latest` OGG files and 673 `legacy` OGG files (2,024 total) under `assets/audio/pokemon-cries/pokeapi/pokemon/`. `IMPORT_COUNTS.txt`, `SHA256SUMS.txt`, upstream README/LICENSE and `PROVENANCE.txt` are present. The project owner confirms that authorization has been received; the provenance file records this as owner-reported. The audio files are imported, but playback is not yet wired into the game engine. See [POKEMON_CRY_ACQUISITION_RESEARCH.md](POKEMON_CRY_ACQUISITION_RESEARCH.md). ROM Kit can extract cries from supported Gen 3–5 games as a local supplement.

## Next concrete work

1. Complete visual review of the four current CC0 tileset sheets and decide which can be promoted from candidate to usable source.
2. Build a browser-based local extraction/inspection path around ROM Kit, with no ROM upload or storage on GitHub.
3. Research original community-made DS-inspired tilesets that are independently created and explicitly redistributable; keep Nintendo-derived tiles in a separate rights-review queue.
4. When the owner supplies audio, record provenance and the exact scope of any relevant rights-holder authorization before integration.
