#!/usr/bin/env python3
"""Automated, read-only inventory of non-PokeAPI species in ReUnion DX."""
from __future__ import annotations
import csv, json, re
from pathlib import Path

DATA_FILES = [Path("species.dat.json"), Path("pokemon.ebdx.json")]
GRAPHICS = Path("assets/reunion-dx/library/Graphics")
OUT = Path("bibliotheque/01_POKEMON")
GMAX = re.compile(r"(?:GMAX|GIGANTAMAX|GIGAMAX)(?:$|[_-])", re.I)

def norm(value):
    return re.sub(r"[^A-Z0-9]", "", str(value).upper())

def flags_of(attrs):
    flags = attrs.get("flags", [])
    return [str(x) for x in flags] if isinstance(flags, list) else []

def graphics_categories(paths):
    normalized = [p.replace("\\", "/").lower() for p in paths]
    rules = {
        "battle_front_normal": ("/ebdx/battlers/front/",),
        "battle_back_normal": ("/ebdx/battlers/back/",),
        "battle_front_shiny": ("/ebdx/battlers/frontshiny/",),
        "battle_back_shiny": ("/ebdx/battlers/backshiny/",),
        "pc_icon_normal": ("/pokemon/icons/",),
        "pc_icon_shiny": ("/pokemon/icons shiny/", "/pokemon/icons_shiny/"),
        "overworld_normal": ("/characters/followers/",),
        "overworld_shiny": ("/characters/followers shiny/", "/characters/followers_shiny/"),
    }
    return {label: any(any(marker in p for marker in markers) for p in normalized)
            for label, markers in rules.items()}

decoded = []
for p in DATA_FILES:
    if not p.exists():
        raise SystemExit(f"Missing decoded source file: {p}")
    decoded.append({"source": p.name, "data": json.loads(p.read_text(encoding="utf-8"))})

official = set()
with Path("work/pokeapi/pokemon_species.csv").open(encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        official.add(norm(row["identifier"]))

species_root = next((x["data"] for x in decoded if x["source"] == "species.dat.json"), None)
if not isinstance(species_root, dict):
    raise SystemExit("species.dat root is not a Hash/object")

assets = [p for p in GRAPHICS.rglob("*") if p.is_file() and p.suffix.lower() in {".png", ".gif", ".webp"}]
asset_index = {}
for p in assets:
    if not GMAX.search(p.stem):
        asset_index.setdefault(norm(p.stem), []).append(p.as_posix())

custom, paradox = [], []
for internal_id, record in species_root.items():
    if not isinstance(record, dict) or record.get("__class__") != "GameData::Species":
        continue
    attrs = record.get("__attributes__", {})
    species_id = str(attrs.get("species") or attrs.get("id") or internal_id)
    species_norm = norm(species_id)
    if not species_norm or species_norm in official or GMAX.search(internal_id) or GMAX.search(species_id):
        continue
    files = asset_index.get(norm(internal_id), []) or asset_index.get(species_norm, [])
    item = {
        "internal_id": str(internal_id),
        "species_id": species_id,
        "name": attrs.get("real_name"),
        "category": attrs.get("real_category"),
        "types": attrs.get("types", []),
        "generation_field": attrs.get("generation"),
        "form": attrs.get("form"),
        "pokedex_entry": attrs.get("real_pokedex_entry"),
        "flags": flags_of(attrs),
        "abilities": attrs.get("abilities", []),
        "evolutions": attrs.get("evolutions", []),
        "asset_files": files,
        **graphics_categories(files),
    }
    custom.append(item)
    if "paradox" in str(attrs.get("real_category", "")).lower() or any("paradox" in x.lower() for x in item["flags"]):
        paradox.append(item)

custom.sort(key=lambda x: (x["species_id"], x["internal_id"]))
paradox.sort(key=lambda x: (x["species_id"], x["internal_id"]))
payload = {
    "title": "ReUnion DX — custom species absent from official reference",
    "source_files": [{"source": x["source"], "root_class": "Hash"} for x in decoded],
    "official_reference": "PokeAPI pokemon_species.csv (pinned by workflow)",
    "official_species_identifiers": len(official),
    "custom_species_record_count": len(custom),
    "custom_species_records": custom,
    "paradox_species_record_count": len(paradox),
    "paradox_species_records": paradox,
    "graphics_file_count": len(assets),
    "policy": {
        "gigantamax": "excluded",
        "source_files": "read-only",
        "missing_graphics": "reported as missing; never generated or fabricated",
        "matching": "exact normalized internal/species identifier; visual identity still requires review"
    }
}
(OUT / "REUNION_DX_CUSTOM_SPECIES_AUDIT.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

lines = [
    "# ReUnion DX — original creations and graphics coverage",
    "",
    f"- Official species identifiers in reference: **{len(official)}**",
    f"- Custom species records absent from reference: **{len(custom)}**",
    f"- Records classified as Paradox: **{len(paradox)}**",
    f"- Graphics files examined: **{len(assets)}**",
    "",
    "Gigantamax forms are excluded. Regional forms, costumes and variants are not classified as new species when their species field points to an official species.",
    "",
    "## Custom creations",
    "",
    "| Internal ID | Name | Category | Front | Back | Front shiny | Back shiny | PC icon | PC shiny | Overworld | Overworld shiny |",
    "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"
]
for x in custom:
    mark = lambda key: "yes" if x[key] else "no"
    lines.append("| " + " | ".join([
        x["internal_id"], str(x["name"] or ""), str(x["category"] or ""),
        mark("battle_front_normal"), mark("battle_back_normal"),
        mark("battle_front_shiny"), mark("battle_back_shiny"),
        mark("pc_icon_normal"), mark("pc_icon_shiny"),
        mark("overworld_normal"), mark("overworld_shiny")
    ]) + " |")
lines += [
    "",
    "## Paradox creations",
    "",
    "| Internal ID | Name | Type(s) | Front | Back | Front shiny | Back shiny | PC icon | PC shiny | Overworld | Overworld shiny |",
    "|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"
]
for x in paradox:
    mark = lambda key: "yes" if x[key] else "no"
    lines.append("| " + " | ".join([
        x["internal_id"], str(x["name"] or ""), "/".join(x["types"] or []),
        mark("battle_front_normal"), mark("battle_back_normal"),
        mark("battle_front_shiny"), mark("battle_back_shiny"),
        mark("pc_icon_normal"), mark("pc_icon_shiny"),
        mark("overworld_normal"), mark("overworld_shiny")
    ]) + " |")
lines += [
    "",
    "## Audit limits",
    "",
    "- Matching uses exact normalized identifiers; visual identity still requires inspection.",
    "- Animations, dimensions, palettes and form mapping still need validation.",
    "- Source files are decoded read-only; no original data is modified.",
    "- Missing files are reported, never invented.",
    "- This documents the library; it does not claim engine integration."
]
(OUT / "REUNION_DX_CUSTOM_SPECIES_AUDIT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Custom species records: {len(custom)}; Paradox: {len(paradox)}; graphics scanned: {len(assets)}")
