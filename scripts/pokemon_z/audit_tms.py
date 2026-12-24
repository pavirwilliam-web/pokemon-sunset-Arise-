#!/usr/bin/env python3
"""Build a traceable internal audit of Pokémon Z technical machines (PBS only)."""
from pathlib import Path
import csv
import json
import re
from collections import Counter, defaultdict

ROOT = Path(__file__).resolve().parents[2]
PBS = ROOT / "assets/pokemon-z/source-data/PBS"
OUT = ROOT / "bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z"
OUT.mkdir(parents=True, exist_ok=True)

def read_csv(name):
    with (PBS / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))

# Move definitions: keep the original PBS fields and expose only known columns.
moves = {}
move_id_counts = Counter()
for row in read_csv("moves.txt"):
    if len(row) < 14 or not row[0].strip().isdigit():
        continue
    move_id = int(row[0])
    key = row[1].strip()
    move_id_counts[move_id] += 1
    moves[key] = {
        "pbs_id": move_id, "key": key, "name_source": row[2].strip(),
        "function_code": row[3].strip(), "power": row[4].strip(),
        "type": row[5].strip(), "category": row[6].strip(),
        "accuracy": row[7].strip(), "pp": row[8].strip(),
        "effect_chance": row[9].strip(), "target": row[10].strip(),
        "priority": row[11].strip(), "flags": row[12].strip(),
        "description_source": row[13].strip(),
    }

# TM items provide the actual TM number -> move mapping in this PBS dataset.
tm_items = []
tm_item_counts = Counter()
for row in read_csv("items.txt"):
    if len(row) < 10:
        continue
    item_key = row[1].strip()
    match = re.fullmatch(r"TM(\d{2,3})", item_key)
    if not match:
        continue
    tm_number = int(match.group(1))
    move_key = row[-1].strip()
    tm_item_counts[tm_number] += 1
    tm_items.append({
        "tm_number": tm_number, "tm_label": item_key,
        "item_pbs_id": int(row[0]) if row[0].strip().isdigit() else None,
        "item_name_source": row[2].strip(),
        "description_source": row[6].strip().strip('"'),
        "move_key": move_key,
    })

# Compatibility file: section key is a move, followed by compatible species keys.
compat_sections = []
compat_by_move = defaultdict(set)
compat_section_counts = Counter()
current_move = None
for raw in (PBS / "tm.txt").read_text(encoding="utf-8-sig").splitlines():
    line = raw.strip()
    if not line or line.startswith("#"):
        continue
    if line.startswith("[") and line.endswith("]"):
        current_move = line[1:-1].strip()
        compat_section_counts[current_move] += 1
    elif current_move:
        for species in line.split(","):
            species = species.strip()
            if species:
                compat_by_move[current_move].add(species)
                compat_sections.append({"move_key": current_move, "pokemon_key": species})

# Species keys from PBS/pokemon.txt.
species_keys = []
species_records = []
current = None
for raw in (PBS / "pokemon.txt").read_text(encoding="utf-8-sig").splitlines():
    line = raw.strip()
    if not line or line.startswith("#"):
        continue
    if re.fullmatch(r"\[\d+\]", line):
        if current is not None:
            species_keys.append(current.get("InternalName", ""))
            species_records.append({"pbs_id": current.get("_PBSID"), "internal_name": current.get("InternalName", "")})
        current = {"_PBSID": int(line[1:-1])}
    elif current is not None and "=" in line:
        k, v = line.split("=", 1)
        current[k.strip()] = v.strip()
if current is not None:
    species_keys.append(current.get("InternalName", ""))
    species_records.append({"pbs_id": current.get("_PBSID"), "internal_name": current.get("InternalName", "")})
species_set = {x for x in species_keys if x}
species_counts = Counter(species_keys)

# Build one ordered record per TM item, retaining missing/ambiguous references.
tms = []
unknown_tm_moves = []
for item in sorted(tm_items, key=lambda x: x["tm_number"]):
    key = item["move_key"]
    move = moves.get(key)
    if not move:
        unknown_tm_moves.append({"tm": item["tm_label"], "move_key": key})
    compatible = sorted(compat_by_move.get(key, set()))
    unknown_species = sorted(set(compatible) - species_set)
    tms.append({
        **item,
        "move": move,
        "compatibility": compatible,
        "compatibility_count": len(compatible),
        "unknown_pokemon_keys": unknown_species,
        "status": "REVIEW_REQUIRED" if (not move or unknown_species) else "PBS_INTERNAL_MATCH",
        "evidence": [
            "assets/pokemon-z/source-data/PBS/items.txt",
            "assets/pokemon-z/source-data/PBS/moves.txt",
            "assets/pokemon-z/source-data/PBS/tm.txt",
            "assets/pokemon-z/source-data/PBS/pokemon.txt",
        ],
    })

item_tm_numbers = {x["tm_number"] for x in tm_items}
compat_move_keys = set(compat_by_move)
item_move_keys = {x["move_key"] for x in tm_items}
compat_without_item = sorted(compat_move_keys - item_move_keys)
items_without_compat = sorted(item_move_keys - compat_move_keys)
unknown_compat_moves = sorted(compat_move_keys - set(moves))
unknown_compat_species = sorted({p for values in compat_by_move.values() for p in values} - species_set)
duplicate_tm_numbers = sorted(n for n, count in tm_item_counts.items() if count > 1)
duplicate_species = sorted(k for k, count in species_counts.items() if k and count > 1)
duplicate_move_ids = sorted(i for i, count in move_id_counts.items() if count > 1)
duplicate_compat_sections = sorted(k for k, count in compat_section_counts.items() if count > 1)

# Dedicated TM compatibility matrix for the 17 original Pokémon Z species.
CUSTOM_POKEMON_Z_IDS = {899, 900, 901, 902, 996, 997, 998, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1018}
tm_by_move = defaultdict(list)
for item in tm_items:
    tm_by_move[item["move_key"]].append(item["tm_label"])
custom_tm_matrix = []
for record in sorted(species_records, key=lambda x: x["pbs_id"] or 0):
    if record["pbs_id"] not in CUSTOM_POKEMON_Z_IDS:
        continue
    compatible_moves = sorted(move for move, pokemon_set in compat_by_move.items() if record["internal_name"] in pokemon_set)
    compatible_tms = []
    for move_key in compatible_moves:
        for tm_label in tm_by_move.get(move_key, []):
            compatible_tms.append({"tm": tm_label, "move_key": move_key})
    custom_tm_matrix.append({
        "pbs_id": record["pbs_id"],
        "internal_name": record["internal_name"],
        "compatible_tm_count": len(compatible_tms),
        "compatibility_source_status": (
            "PBS_COMPATIBILITY_ENTRIES_FOUND"
            if any(record["internal_name"] in pokemon_set for pokemon_set in compat_by_move.values())
            else "NO_COMPATIBILITY_ENTRY_IN_tm.txt"
        ),
        "compatible_tms": sorted(compatible_tms, key=lambda x: (int(x["tm"][2:]), x["move_key"]))
    })

report = {
    "source": "Pokémon Z v2.19.0 PBS",
    "scope": "Internal PBS inventory and referential checks only; no official-game comparison and no runtime interpretation.",
    "counts": {
        "tm_items": len(tm_items),
        "unique_tm_numbers": len(item_tm_numbers),
        "move_definitions": len(moves),
        "compatibility_sections_raw": sum(compat_section_counts.values()),
        "unique_moves_with_compatibility": len(compat_by_move),
        "compatibility_pairs": len(compat_sections),
        "pokemon_sections": len(species_keys),
        "unique_pokemon_keys": len(species_set),
    },
    "pokemon_z_original_species_tm_compatibility": {
        "expected_species_count": len(CUSTOM_POKEMON_Z_IDS),
        "found_species_count": len(custom_tm_matrix),
        "species": custom_tm_matrix,
        "missing_species_ids": sorted(CUSTOM_POKEMON_Z_IDS - {x["pbs_id"] for x in custom_tm_matrix})
    },
    "checks": {
        "duplicate_tm_numbers": duplicate_tm_numbers,
        "duplicate_move_ids": duplicate_move_ids,
        "duplicate_pokemon_keys": duplicate_species,
        "duplicate_compatibility_sections": duplicate_compat_sections,
        "tm_items_with_unknown_move": unknown_tm_moves,
        "compatibility_moves_without_tm_item": compat_without_item,
        "tm_items_without_compatibility_section": items_without_compat,
        "compatibility_unknown_move_keys": unknown_compat_moves,
        "compatibility_unknown_pokemon_keys": unknown_compat_species,
    },
    "limitations": [
        "This report describes the internal Pokémon Z PBS dataset only; it does not assert that its TM list matches any official game.",
        "TM numbers are read from PBS/items.txt item keys (TM01, TM02, etc.); tm.txt compatibility sections are keyed by move and do not themselves provide TM numbers.",
        "PBS compatibility is compared against PBS species keys, not against official compatibility for Scarlet/Violet or another game.",
        "Move descriptions are copied from PBS and are not treated as proof of actual move behavior.",
        "FunctionCode values are identifiers only; runtime scripts/plugins are not included in the imported source-data scope and no actual effects are inferred here.",
        "No source file under assets/pokemon-z/source-data/PBS/ is modified."
    ]
}

(OUT / "INVENTAIRE_CT_POKEMON_Z.json").write_text(json.dumps(tms, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(OUT / "POKEMON_Z_EXCLUSIVE_TM_COMPATIBILITY.json").write_text(
    json.dumps(custom_tm_matrix, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
(OUT / "RAPPORT_AUDIT_CT_INTERNE.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

lines = [
    "# Audit interne des CT — Pokémon Z v2.19.0", "",
    "> Inventaire PBS interne uniquement. Ce rapport ne constitue pas encore une comparaison avec les CT officielles d'un jeu précis.", "",
    "## Volumes"
]
for key, value in report["counts"].items():
    lines.append(f"- {key} : **{value}**")
lines += ["", "## CT déclarées dans items.txt", "", "| CT | Capacité | Type | Catégorie | Puissance | Précision | PP | Effet PBS | Pokémon compatibles PBS | Statut |", "|---|---|---|---|---:|---:|---:|---:|---:|---|"]
for x in tms:
    m = x["move"] or {}
    vals = [x["tm_label"], x["move_key"], m.get("type", ""), m.get("category", ""), m.get("power", ""), m.get("accuracy", ""), m.get("pp", ""), m.get("effect_chance", ""), str(x["compatibility_count"]), x["status"]]
    lines.append("| " + " | ".join(str(v).replace("|", "\\|").replace("\n", " ") for v in vals) + " |")
lines += [
    "",
    "## Matrice CT des 17 créations originales Pokémon Z",
    f"- Espèces couvertes : **{len(custom_tm_matrix)}/{len(CUSTOM_POKEMON_Z_IDS)}**"
]
for item in custom_tm_matrix:
    labels = ", ".join(x["tm"] + "→" + x["move_key"] for x in item["compatible_tms"]) or "aucune CT déclarée"
    lines.append(f"- {item['pbs_id']} — {item['internal_name']} ({item['compatible_tm_count']} CT) : {labels}")
lines += ["", "## Contrôles de cohérence"]
for key, values in report["checks"].items():
    lines.append(f"- {key} : **{len(values)}**")
    if values:
        for value in values[:30]:
            lines.append(f"  - {value}")
        if len(values) > 30:
            lines.append(f"  - … et {len(values)-30} autres (voir JSON).")
lines += ["", "## Limites et interprétation"] + [f"- {x}" for x in report["limitations"]]
(OUT / "RAPPORT_AUDIT_CT_INTERNE.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(json.dumps({"counts": report["counts"], "check_counts": {k: len(v) for k, v in report["checks"].items()}}, ensure_ascii=False))
