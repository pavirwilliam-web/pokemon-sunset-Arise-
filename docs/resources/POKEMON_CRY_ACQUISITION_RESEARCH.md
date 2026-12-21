# Pokémon cry acquisition research — Pokémon Sunset Arise

**Checked:** 21 December 2026  
**Purpose:** identify a source covering Pokémon cries from Generation I through Generation IX, with the project owner's authorization confirmation recorded and the imported files verified in the public repository.

## Best coverage candidate: PokeAPI/cries

Repository: https://github.com/PokeAPI/cries

The README states that the repository contains Pokémon cries from Generations 1–9 in OGG format, sourced from Pokémon Showdown, Veekun and The Sounds Resource. Files are keyed by PokéAPI Pokémon IDs.

Verified Git tree on 21 December 2026:
- `cries/pokemon/latest/`: 1,351 OGG files.
- `cries/pokemon/legacy/`: 673 OGG files.
- Total: 2,024 OGG files.
- The larger-than-species count reflects form/variant IDs as well as base Pokémon; it is not a claim of 1,351 distinct National Pokédex species.

Recommended technical candidate:
- Use `latest` as the default cry family for the modern game.
- Keep `legacy` as an optional archival/retro sound family, not as a required duplicate.
- Resolve files by PokéAPI ID rather than filename/species-name guessing.
- A shiny Pokémon normally reuses its species/form cry; do not duplicate audio solely for shiny status unless a genuinely distinct source recording exists.

## Authorization and import status

The project owner explicitly confirms that authorization has been received for use of the Pokémon cries in Pokémon Sunset Arise and instructed that they be imported. This authorization is recorded as owner-reported. The import workflow preserves the upstream README and license file alongside the audio and records the owner's confirmation in the provenance file.

**Import completed and verified:** GitHub Actions run [50873947070](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50873947070) succeeded on attempt 2. The repository tree contains 1,351 `latest` OGG files and 673 `legacy` OGG files (2,024 total), plus `IMPORT_COUNTS.txt`, `SHA256SUMS.txt`, `LICENSE-UPSTREAM.txt`, `README-UPSTREAM.md` and `PROVENANCE.txt`. The files are committed under `assets/audio/pokemon-cries/pokeapi/pokemon/`.

## Rights note

The repository includes a CC0 1.0 license file, but that same file explicitly states that the audio files are copyrighted by The Pokémon Company and warns that the person applying CC0 cannot clear rights belonging to other parties. The README also says the files were downloaded from third-party Pokémon audio sources.

Because the project owner confirms separate authorization has been obtained, the project is proceeding with the requested import. The upstream repository's CC0 statement is retained for provenance but is not treated as the sole basis for rights clearance; the owner's separate authorization is the stated basis for proceeding. Keep the authorization record with the project owner and ensure its scope covers the intended public repository and browser/Android distribution.

## Secondary candidate: dadams05/pokemon-cries

Repository: https://github.com/dadams05/pokemon-cries

This repository contains 1,155 MP3 files scraped from Pokémon Showdown. Its README warns that it may be outdated and may not contain every Pokémon cry. The GitHub repository metadata reports no license. It is less suitable than PokeAPI/cries and has the same underlying third-party audio rights issue. Do not import it.

## ROM extraction tool already vendored: platinvm/romkit

Repository: https://github.com/platinvm/romkit  
Pinned upstream commit: `b19d75fd180a2d09bd2fd5ba581c2ed6621818fb`

The project's README and source indicate:
- Gen 3: extracts cries as WAV.
- Gen 4 and Gen 5 DS games: extracts cries from SDAT by National Pokédex number, including forms with distinct cry archives.
- Gen 1 and Gen 2: the current extractor extracts species/sprites/data but does not document cry export.
- Gen 6 and Gen 7 3DS: the current extractor documents music/jingles for some titles but not Pokémon cry export.
- Gen 8 and Gen 9: not supported by this ROM Kit version.

ROM Kit is therefore useful for local inspection/extraction from supported DS/GBA ROMs, but it is not a complete Gen 1–9 cry source. Its successful WebAssembly build is recorded in the project Actions run below. ROM files and extracted Nintendo-owned files remain local and are not to be committed publicly without rights clearance.

## Related successful workflows

- Community battle SFX import: https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50873036473
- ROM Kit vendor + WebAssembly build: https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50873045768
- ROM Kit browser artifact: `romkit-browser-local-extractor`, expires 20 January 2027.

## Decision

**Preferred research source:** PokeAPI/cries.  
**Current integration status:** cry files imported and repository-tree verified; runtime playback integration in the game engine is still pending.  
**Extraction supplement:** ROM Kit for supported Gen 3–5 cries only.  
**Next technical step:** add a PokéAPI-ID-to-species/form lookup and connect the chosen `latest` cry to the audio playback system; retain `legacy` as an optional alternate set.
