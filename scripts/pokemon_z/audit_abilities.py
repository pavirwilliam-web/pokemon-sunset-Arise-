#!/usr/bin/env python3
"""Audit internal Pokémon Z PBS ability definitions and species assignments."""
from pathlib import Path
import csv
import json
import re
from collections import Counter

ROOT = Path(__file__).resolve().parents[2]
PBS = ROOT / "assets/pokemon-z/source-data/PBS"
OUT = ROOT / "bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z"
OUT.mkdir(parents=True, exist_ok=True)

with (PBS / "abilities.txt").open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.reader(f))
abilities = [
    {"id": int(r[0]), "key": r[1].strip(), "name": r[2], "description": r[3]}
    for r in rows if len(r) >= 4 and r[0].strip().isdigit()
]

species = []
current = None
for raw in (PBS / "pokemon.txt").read_text(encoding="utf-8-sig").splitlines():
    line = raw.strip()
    if not line or line.startswith("#"):
        continue
    if re.fullmatch(r"\[\d+\]", line):
        if current:
            species.append(current)
        current = {"pbs_id": int(line[1:-1]), "fields": {}}
    elif current and "=" in line:
        key, value = line.split("=", 1)
        current["fields"][key.strip()] = value.strip()
if current:
    species.append(current)

keys = [a["key"] for a in abilities]
ids = [a["id"] for a in abilities]
key_set = set(keys)
normal_assignments = 0
hidden_assignments = 0
normal_keys = set()
hidden_keys = set()
unknown_assignments = []
species_without_normal = []
same_normal_hidden = []
normal_counts = Counter()
hidden_counts = Counter()

for entry in species:
    fields = entry["fields"]
    pokemon_key = fields.get("InternalName", "")
    normal = [x.strip() for x in fields.get("Abilities", "").split(",") if x.strip()]
    hidden = fields.get("HiddenAbility", "").strip()
    normal_assignments += len(normal)
    hidden_assignments += bool(hidden)
    normal_keys.update(normal)
    normal_counts.update(normal)
    if hidden:
        hidden_keys.add(hidden)
        hidden_counts.update([hidden])
    if not normal:
        species_without_normal.append(pokemon_key)
    for ability in normal + ([hidden] if hidden else []):
        if ability not in key_set:
            unknown_assignments.append({"pokemon": pokemon_key, "ability": ability})
    if hidden and hidden in normal:
        same_normal_hidden.append({
            "pokemon": pokemon_key,
            "normal_abilities": normal,
            "hidden_ability": hidden,
            "status": "REVIEW_REQUIRED"
        })

assigned_keys = normal_keys | hidden_keys
unassigned = sorted(key_set - assigned_keys)

# Dedicated source-data slice for the 17 original Pokémon Z species.
CUSTOM_POKEMON_Z_IDS = {899, 900, 901, 902, 996, 997, 998, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015, 1018}
custom_species = []
custom_ability_keys = set()
for entry in species:
    if entry["pbs_id"] not in CUSTOM_POKEMON_Z_IDS:
        continue
    fields = entry["fields"]
    normal = [x.strip() for x in fields.get("Abilities", "").split(",") if x.strip()]
    hidden = fields.get("HiddenAbility", "").strip()
    custom_ability_keys.update(normal)
    if hidden:
        custom_ability_keys.add(hidden)
    custom_species.append({
        "pbs_id": entry["pbs_id"],
        "name": fields.get("Name", ""),
        "internal_name": fields.get("InternalName", ""),
        "types": [x for x in (fields.get("Type1", ""), fields.get("Type2", "")) if x],
        "normal_abilities": normal,
        "hidden_ability": hidden or None,
        "ability_definitions_found": all(x in key_set for x in normal + ([hidden] if hidden else []))
    })
custom_species.sort(key=lambda x: x["pbs_id"])
custom_ability_details = [
    {"id": a["id"], "key": a["key"], "name_es": a["name"], "description_es": a["description"]}
    for a in abilities if a["key"] in custom_ability_keys
]
duplicate_ids = sorted(x for x, n in Counter(ids).items() if n > 1)
duplicate_keys = sorted(x for x, n in Counter(keys).items() if n > 1)

report = {
    "source": "Pokémon Z v2.19.0 PBS",
    "scope": "Internal PBS ability definitions and species assignments only; no official comparison and no runtime interpretation.",
    "counts": {
        "ability_definitions": len(abilities),
        "unique_ability_ids": len(set(ids)),
        "unique_ability_keys": len(key_set),
        "pokemon_sections": len(species),
        "normal_ability_assignments": normal_assignments,
        "hidden_ability_assignments": hidden_assignments,
        "unique_normal_ability_keys": len(normal_keys),
        "unique_hidden_ability_keys": len(hidden_keys),
        "unique_assigned_ability_keys": len(assigned_keys),
        "unassigned_ability_definitions": len(unassigned),
        "species_without_normal_ability": len(species_without_normal),
        "same_ability_in_normal_and_hidden_fields": len(same_normal_hidden),
        "unknown_ability_assignments": len(unknown_assignments)
    },
    "pokemon_z_original_species": {
        "expected_species_count": len(CUSTOM_POKEMON_Z_IDS),
        "found_species_count": len(custom_species),
        "species": custom_species,
        "unique_assigned_ability_count": len(custom_ability_keys),
        "ability_definitions": custom_ability_details,
        "missing_species_ids": sorted(CUSTOM_POKEMON_Z_IDS - {x["pbs_id"] for x in custom_species}),
        "unknown_ability_references": [
            x for x in custom_species if not x["ability_definitions_found"]
        ]
    },
    "checks": {
        "duplicate_ability_ids": duplicate_ids,
        "duplicate_ability_keys": duplicate_keys,
        "unknown_ability_assignments": unknown_assignments,
        "species_without_normal_ability": species_without_normal,
        "same_ability_in_normal_and_hidden_fields": same_normal_hidden,
        "defined_but_unassigned_abilities": unassigned
    },
    "limitations": [
        "This report describes the internal Pokémon Z PBS dataset only; it does not compare ability availability or effects with an official Pokémon game.",
        "Ability descriptions are copied from PBS/abilities.txt and are not proof of actual runtime behavior.",
        "The PBS assignment fields are checked for references and overlaps only; no gameplay behavior is inferred.",
        "Runtime scripts and plugins were not included in the imported source-data scope, so actual ability effects and conditions cannot be verified here.",
        "No source file under assets/pokemon-z/source-data/PBS/ is modified."
    ]
}
(OUT / "RAPPORT_AUDIT_TALENTS_INTERNE.json").write_text(
    json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)

lines = [
    "# Audit interne des talents — Pokémon Z v2.19.0",
    "",
    "> Contrôle des définitions et attributions PBS uniquement. Ce rapport ne confirme ni les effets runtime ni une conformité aux jeux Pokémon officiels.",
    "",
    "## Volumes"
]
for key, value in report["counts"].items():
    lines.append(f"- {key} : **{value}**")
lines += [
    "",
    "## 17 espèces originales Pokémon Z",
    f"- Sections PBS trouvées : **{len(custom_species)}/{len(CUSTOM_POKEMON_Z_IDS)}**",
    f"- Talents distincts attribués à ces espèces : **{len(custom_ability_keys)}**",
    f"- Références de talents sans définition : **{len(report['pokemon_z_original_species']['unknown_ability_references'])}**"
]
for item in custom_species:
    normal = ", ".join(item["normal_abilities"]) or "—"
    hidden = item["hidden_ability"] or "—"
    lines.append(f"- {item['pbs_id']} — {item['name']} ({item['internal_name']}) : {normal} ; caché : {hidden}")
lines += ["", "## Cohérence des références"]
for key in ("duplicate_ability_ids", "duplicate_ability_keys", "unknown_ability_assignments", "species_without_normal_ability"):
    values = report["checks"][key]
    lines.append(f"- {key} : **{len(values)}**")
lines += ["", "## Talents présents à la fois dans Abilities et HiddenAbility"]
if same_normal_hidden:
    lines += [
        "",
        "| Pokémon | Talents normaux | Talent caché | Statut |",
        "|---|---|---|---|"
    ]
    for item in same_normal_hidden:
        lines.append(
            f"| {item['pokemon']} | {', '.join(item['normal_abilities'])} | "
            f"{item['hidden_ability']} | {item['status']} |"
        )
else:
    lines.append("- Aucun.")
lines += ["", "## Définitions sans attribution dans pokemon.txt"]
lines += [f"- {x}" for x in unassigned] if unassigned else ["- Aucune."]
lines += ["", "## Limites"]
lines += [f"- {x}" for x in report["limitations"]]
(OUT / "RAPPORT_AUDIT_TALENTS_INTERNE.md").write_text(
    "\n".join(lines) + "\n", encoding="utf-8"
)
print(json.dumps(report["counts"], ensure_ascii=False))
