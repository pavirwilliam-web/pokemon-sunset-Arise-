#!/usr/bin/env python3
"""Audit all learnset and ability references in the extracted Pokémon Z PBS catalogs."""
from pathlib import Path
import json
ROOT = Path(__file__).resolve().parents[2]
CAT = ROOT / "bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z"
OUT = CAT

def load(name):
    return json.loads((CAT / name).read_text(encoding="utf-8"))

abilities = load("TALENTS.json")
moves = load("CAPACITES.json")
pokemon = load("APPRENTISSAGES_POKEMON.json")
tm_sections = load("CT_COMPATIBILITE.json")

ability_keys = {x["key"] for x in abilities}
move_keys = {x["key"] for x in moves}
species_keys = [x.get("key", "") for x in pokemon]
species_set = set(species_keys)

# Normalize and validate each Pokémon's ability references and learn methods.
unknown_abilities = []
unknown_level_moves = []
unknown_egg_moves = []
unknown_tutor_moves = []
unknown_machine_moves = []
records = []
method_counts = {"level": 0, "egg": 0, "tutor": 0, "machine": 0, "tm": 0}
for p in pokemon:
    key = p.get("key", "")
    refs = []
    for raw in p.get("abilities", []):
        refs.extend(x.strip() for x in str(raw).split(",") if x.strip())
    hidden = [x.strip() for x in str(p.get("hidden_ability", "")).split(",") if x.strip()]
    for a in refs + hidden:
        if a not in ability_keys:
            unknown_abilities.append({"pokemon": key, "ability": a, "kind": "regular_or_hidden"})
    for method, field, errors in [
        ("level", "level_up", unknown_level_moves),
        ("egg", "egg_moves", unknown_egg_moves),
        ("tutor", "tutor_moves", unknown_tutor_moves),
        ("machine", "machine_moves", unknown_machine_moves),
    ]:
        vals = p.get(field, [])
        for entry in vals:
            move = entry.get("move", "") if isinstance(entry, dict) else str(entry).strip()
            if move:
                method_counts[method] += 1
                if move not in move_keys:
                    errors.append({"pokemon": key, "move": move})
    records.append({
        "pokemon": key,
        "name": p.get("name", ""),
        "regular_abilities": refs,
        "hidden_abilities": hidden,
        "level_up": p.get("level_up", []),
        "egg_moves": p.get("egg_moves", []),
        "tutor_moves": p.get("tutor_moves", []),
        "machine_moves": p.get("machine_moves", []),
        "tm_moves": [],
        "all_learnable_moves": [],
    })

# Merge repeated TM sections by move; retain all unique Pokémon associations.
tm_map = {}
for section in tm_sections:
    move = section.get("move", "")
    tm_map.setdefault(move, set()).update(section.get("pokemon", []))
tm_unknown_moves = sorted(m for m in tm_map if m not in move_keys)
tm_unknown_species = sorted({s for species in tm_map.values() for s in species if s not in species_set})
tm_by_species = {key: [] for key in species_set}
for move, species in tm_map.items():
    method_counts["tm"] += len(species)
    for species_key in species:
        if species_key in tm_by_species:
            tm_by_species[species_key].append(move)
for record in records:
    record["tm_moves"] = sorted(tm_by_species.get(record["pokemon"], []))
    record["all_learnable_moves"] = sorted(
        {e.get("move", "") for e in record["level_up"] if isinstance(e, dict)}
        | set(record["egg_moves"])
        | set(record["tutor_moves"])
        | set(record["machine_moves"])
        | set(record["tm_moves"])
    )

duplicate_species_keys = sorted(k for k in species_set if k and species_keys.count(k) > 1)
missing_species_keys = sum(1 for k in species_keys if not k)
referenced_abilities = {a for p in records for a in p["regular_abilities"] + p["hidden_abilities"]}
unassigned_abilities = sorted(ability_keys - referenced_abilities)
referenced_moves = set()
for p in pokemon:
    for e in p.get("level_up", []):
        if isinstance(e, dict): referenced_moves.add(e.get("move", ""))
    for field in ("egg_moves", "tutor_moves", "machine_moves"):
        referenced_moves.update(str(x).strip() for x in p.get(field, []) if str(x).strip())
referenced_moves.update(tm_map)
unreferenced_moves = sorted(move_keys - referenced_moves)

report = {
    "source_version": "Pokémon Z v2.19.0",
    "counts": {
        "pokemon_sections": len(pokemon), "unique_pokemon_keys": len(species_set),
        "abilities": len(abilities), "moves": len(moves),
        "tm_sections_raw": len(tm_sections), "unique_tm_moves": len(tm_map),
        "learnset_entries": method_counts,
        "pokemon_with_egg_moves": sum(bool(p.get("egg_moves")) for p in pokemon),
        "pokemon_with_tutor_moves": sum(bool(p.get("tutor_moves")) for p in pokemon),
        "pokemon_with_machine_moves": sum(bool(p.get("machine_moves")) for p in pokemon),
    },
    "checks": {
        "duplicate_pokemon_keys": duplicate_species_keys,
        "missing_pokemon_keys": missing_species_keys,
        "unknown_ability_references": unknown_abilities,
        "unknown_level_up_moves": unknown_level_moves,
        "unknown_egg_moves": unknown_egg_moves,
        "unknown_tutor_moves": unknown_tutor_moves,
        "unknown_machine_moves": unknown_machine_moves,
        "unknown_tm_moves": tm_unknown_moves,
        "unknown_tm_species": tm_unknown_species,
        "unassigned_abilities": unassigned_abilities,
        "unreferenced_moves": unreferenced_moves,
    },
    "limitations": [
        "Audit based on the extracted PBS catalogs only; it does not interpret runtime scripts or binary data.",
        "The source catalog contains no populated TutorMoves or MachineMoves fields in the parsed Pokémon records; CT compatibility is audited separately from PBS/tm.txt.",
        "A move or ability not referenced by a Pokémon is flagged for review, not automatically considered invalid.",
        "Completeness against every official Pokémon game or every intended Sunset Arise species/form requires a separately approved target roster."
    ]
}
(OUT / "AUDIT_APPRENTISSAGES_POKEMON_Z.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
(OUT / "APPRENTISSAGES_COMPLETS_POKEMON_Z.json").write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def md_list(title, values, render):
    lines = ["", "## " + title]
    if values:
        lines += [render(x) for x in values[:250]]
        if len(values) > 250:
            lines.append(f"- … et {len(values)-250} autres (détail complet dans le JSON).")
    else:
        lines.append("- Aucun.")
    return lines

lines = [
    "# Audit des talents et apprentissages Pokémon — Pokémon Z v2.19.0", "",
    "Audit des références entre les fiches Pokémon, les talents, les capacités et les CT. Les identifiants source sont conservés.", "",
    "## Volumes",
]
for k, v in report["counts"].items():
    lines.append(f"- {k} : **{v}**")
lines += ["", "## Contrôles", ""]
for k, v in report["checks"].items():
    lines.append(f"- {k} : **{len(v) if isinstance(v, list) else v}**")
lines += ["", "## Détails des anomalies"]
lines += md_list("Identifiants Pokémon en double", duplicate_species_keys, lambda x: f"- {x}")
lines += md_list("Références de talents inconnues", unknown_abilities, lambda x: f"- {x['pokemon']} → {x['ability']}")
lines += md_list("Capacités de niveau inconnues", unknown_level_moves, lambda x: f"- {x['pokemon']} → {x['move']}")
lines += md_list("Capacités œuf inconnues", unknown_egg_moves, lambda x: f"- {x['pokemon']} → {x['move']}")
lines += md_list("Capacités tuteur inconnues", unknown_tutor_moves, lambda x: f"- {x['pokemon']} → {x['move']}")
lines += md_list("Capacités machine inconnues", unknown_machine_moves, lambda x: f"- {x['pokemon']} → {x['move']}")
lines += md_list("Capacités CT inconnues", tm_unknown_moves, lambda x: f"- {x}")
lines += md_list("Pokémon CT inconnus", tm_unknown_species, lambda x: f"- {x}")
lines += md_list("Talents non attribués", unassigned_abilities, lambda x: f"- {x}")
lines += md_list("Capacités sans apprentissage référencé", unreferenced_moves, lambda x: f"- {x}")
lines += ["", "## Limites"] + [f"- {x}" for x in report["limitations"]]
(OUT / "AUDIT_APPRENTISSAGES_POKEMON_Z.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(json.dumps({"counts": report["counts"], "checks": {k: len(v) if isinstance(v, list) else v for k, v in report["checks"].items()}}, ensure_ascii=False))
