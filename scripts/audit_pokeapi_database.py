#!/usr/bin/env python3
"""Validate and document the upstream PokéAPI CSV database snapshot."""
from __future__ import annotations

import csv
import hashlib
import json
import os
import sys
from pathlib import Path

SOURCE = Path(sys.argv[1])
DEST = Path(sys.argv[2])
UPSTREAM_COMMIT = os.environ.get("POKEAPI_COMMIT", "unknown")
REQUIRED = {
    "pokemon.csv", "pokemon_species.csv", "pokemon_forms.csv",
    "pokemon_stats.csv", "pokemon_types.csv", "pokemon_abilities.csv",
    "pokemon_moves.csv", "moves.csv", "abilities.csv", "items.csv",
    "evolution_chains.csv", "pokemon_evolution.csv", "pokemon_species_names.csv", "move_names.csv",
    "ability_names.csv", "item_names.csv", "types.csv", "stats.csv",
}

if not SOURCE.is_dir():
    raise SystemExit(f"Source CSV directory not found: {SOURCE}")
DEST.mkdir(parents=True, exist_ok=True)

csv_files = sorted(SOURCE.glob("*.csv"))
if not csv_files:
    raise SystemExit("No CSV files found in upstream source.")
missing = sorted(REQUIRED - {p.name for p in csv_files})
if missing:
    raise SystemExit("Required PokéAPI tables missing: " + ", ".join(missing))

rows: dict[str, int] = {}
hashes: dict[str, str] = {}
for path in csv_files:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    hashes[path.name] = digest.hexdigest()
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows[path.name] = max(sum(1 for _ in csv.reader(handle)) - 1, 0)

manifest = {
    "dataset": "PokéAPI v2 CSV database",
    "source_repository": "https://github.com/PokeAPI/pokeapi",
    "source_directory": "data/v2/csv/",
    "upstream_commit": UPSTREAM_COMMIT,
    "license": "BSD-3-Clause (see LICENSE.md copied from upstream)",
    "csv_file_count": len(csv_files),
    "tables": [
        {"file": name, "data_rows": rows[name], "sha256": hashes[name]}
        for name in sorted(rows)
    ],
}
(DEST / "MANIFEST.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)
lines = [
    "# PokéAPI database snapshot",
    "",
    f"- Upstream repository: https://github.com/PokeAPI/pokeapi",
    f"- Upstream source folder: `data/v2/csv/`",
    f"- Upstream commit: `{UPSTREAM_COMMIT}`",
    f"- CSV tables copied: **{len(csv_files)}**",
    "- License: BSD-3-Clause; see the preserved upstream `LICENSE.md`.",
    "- This import contains structured game data only; it does not import Pokémon artwork.",
    "- Pokémon/Nintendo trademarks and third-party media rights are not granted by the data repository's software license.",
    "",
    "## Table inventory",
    "",
    "| CSV table | Data rows | SHA-256 |",
    "|---|---:|---|",
]
for name in sorted(rows):
    lines.append(f"| `{name}` | {rows[name]} | `{hashes[name]}` |")
(DEST / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Validated {len(csv_files)} CSV tables.")
print(f"Required tables present: {len(REQUIRED)}.")
print(f"Total data rows: {sum(rows.values())}.")
