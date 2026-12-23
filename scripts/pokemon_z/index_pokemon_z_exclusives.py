#!/usr/bin/env python3
"""Index only Pokémon Z original species; keep official species out and avoid binary duplication."""
from __future__ import annotations
import csv, hashlib, json, re
from pathlib import Path

ROOT = Path(".")
PBS = ROOT / "bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/PBS/pokemon.txt"
METADATA = ROOT / "bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/PBS/metadata.txt"
OFFICIAL_CSV = ROOT / "work/pokeapi/pokemon_species.csv"
BATTLERS = ROOT / "assets/pokemon-z/pokemon/battlers"
LIBRARY_BATTLERS = ROOT / "bibliotheque/01_POKEMON/fichiers/pokemon-z/battlers"
OUT = ROOT / "bibliotheque/01_POKEMON"
DATA_OUT = ROOT / "bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z"
EXPECTED = {
    899: "CEFIREON", 900: "MAIDIBLE", 901: "ZIPPECTRE", 902: "SOUNDOW",
    996: "CHERRILIER", 997: "ROYALEON", 998: "GOURMAUS",
    1007: "HALCOMBATE", 1008: "SERDUPLA", 1009: "ZANGHOUL",
    1010: "FREYJYNX", 1011: "FOBETO", 1012: "CONSTELLAR",
    1013: "LUVOURNE", 1014: "MAROLIER", 1015: "SUDRASIL", 1018: "AURETOSK",
}
EXCLUDED_NON_SPECIES = {"MISSINGNO"}
ALIASES = {"NIDORANFE": "NIDORANF", "NIDORANMA": "NIDORANM"}

def normalize(value: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", value.upper())

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def parse_pbs(path: Path) -> list[dict]:
    entries, current = [], None
    for raw in path.read_text(encoding="utf-8-sig").replace("\r", "").splitlines():
        match = re.match(r"^\[(\d+)\]$", raw.strip())
        if match:
            if current:
                entries.append(current)
            current = {"id": int(match.group(1)), "fields": {}}
        elif current and "=" in raw:
            key, value = raw.split("=", 1)
            current["fields"][key.strip()] = value.strip()
    if current:
        entries.append(current)
    return entries

def suffix_info(stem: str, species_id: int) -> dict:
    suffix = stem[len(str(species_id)):]
    low = suffix.lower()
    return {
        "suffix": suffix,
        "back": "b" in low,
        "shiny": "s" in low,
        "female": "f" in low,
        "extra_variant_numbers": re.findall(r"_(\d+)", suffix),
    }

official_rows = list(csv.DictReader(OFFICIAL_CSV.open(encoding="utf-8-sig", newline="")))
official_names = {normalize(row["identifier"]) for row in official_rows}
if len(official_names) < 1025:
    raise SystemExit(f"Official PokéAPI species list unexpectedly short: {len(official_names)}")
entries = parse_pbs(PBS)
if len(entries) != 1018:
    raise SystemExit(f"Unexpected Pokémon Z PBS species count: {len(entries)}")

custom = []
missingno = []
official_aliases = []
for entry in entries:
    fields = entry["fields"]
    internal = fields.get("InternalName", "")
    norm = normalize(internal)
    canonical = ALIASES.get(norm, norm)
    if canonical in official_names:
        if norm != canonical:
            official_aliases.append({"id": entry["id"], "internal_name": internal, "official_identifier": canonical})
        continue
    if norm in EXCLUDED_NON_SPECIES:
        missingno.append(entry)
        continue
    custom.append(entry)

observed = {entry["id"]: entry["fields"].get("InternalName", "") for entry in custom}
if observed != EXPECTED:
    raise SystemExit("Custom Pokémon Z roster changed; expected review required. Observed: " + json.dumps(observed, ensure_ascii=False, sort_keys=True))

species_rows, file_rows = [], []
for entry in custom:
    sid = entry["id"]
    fields = entry["fields"]
    internal = fields["InternalName"]
    pattern = re.compile(rf"^{sid}(?:[A-Za-z]*)(?:_[0-9]+[A-Za-z]*)*\.png$", re.IGNORECASE)
    files = sorted([p for p in BATTLERS.iterdir() if p.is_file() and pattern.fullmatch(p.name)], key=lambda p: p.name.lower())
    if not files:
        raise SystemExit(f"No battler files found for original species {internal} ({sid}).")
    suffixes = [suffix_info(p.stem, sid) for p in files]
    categories = {
        "front_normal": any(not x["back"] and not x["shiny"] for x in suffixes),
        "back_normal": any(x["back"] and not x["shiny"] for x in suffixes),
        "front_shiny": any(not x["back"] and x["shiny"] for x in suffixes),
        "back_shiny": any(x["back"] and x["shiny"] for x in suffixes),
    }
    form_names = [x.strip() for x in fields.get("FormNames", "").split(",") if x.strip()]
    extra_variants = sorted({n for x in suffixes for n in x["extra_variant_numbers"]})
    species_files = []
    for path, suffix in zip(files, suffixes):
        library_copy = LIBRARY_BATTLERS / path.name
        source_hash = sha256(path)
        copy_status = "matching" if library_copy.is_file() and sha256(library_copy) == source_hash else "missing_or_mismatch"
        row = {
            "pokemon_z_id": sid, "name": fields.get("Name", internal),
            "internal_name": internal, "file": path.name,
            "source_path": path.as_posix(), "library_copy_path": library_copy.as_posix(),
            "size_bytes": path.stat().st_size, "sha256": source_hash,
            **suffix, "library_copy_status": copy_status,
        }
        file_rows.append(row)
        species_files.append(row)
    if any(x["library_copy_status"] != "matching" for x in species_files):
        raise SystemExit(f"Library copies missing or mismatched for {internal}.")
    species_rows.append({
        "pokemon_z_id": sid,
        "name": fields.get("Name", internal),
        "internal_name": internal,
        "types": [fields.get("Type1", ""), fields.get("Type2", "")] if fields.get("Type2") else [fields.get("Type1", "")],
        "form_names": form_names,
        "form_count_declared": len(form_names) if form_names else 1,
        "battler_file_count": len(files),
        "battler_files": [x["file"] for x in species_files],
        "battler_coverage": categories,
        "missing_battler_categories": [k for k, v in categories.items() if not v],
        "extra_variant_numbers_unclassified": extra_variants,
        "battler_assets": species_files,
        "pbs_data": fields,
    })

# Identify the six playable protagonist definitions and filename candidates across existing asset packs.
metadata_lines = METADATA.read_text(encoding="utf-8-sig").replace("\r", "").splitlines()
search_roots = [
    ("pokemon_z_import", ROOT / "assets/pokemon-z"),
    ("reunion_dx_library", ROOT / "assets/reunion-dx/library/Graphics/Characters"),
    ("vanillasunshine_pack", ROOT / "assets/characters/overworld/ds/source-packs/gen4-vanillasunshine"),
]
asset_index = []
for source_name, base in search_roots:
    if not base.exists():
        continue
    for candidate in base.rglob("*"):
        if candidate.is_file() and candidate.suffix.lower() in (".png", ".gif", ".webp"):
            asset_index.append((source_name, candidate))
protagonists = []
for line in metadata_lines:
    match = re.match(r"^Player([A-F])=(.*)$", line.strip())
    if not match:
        continue
    values = [x.strip() for x in match.group(2).split(",")]
    labels = ["trainer_type", "trainer_sprite", "bike", "surf_offset", "run", "dive_offset", "fish_offset", "fishsurf_offset"]
    assets = []
    for label, stem in zip(labels[1:], values[1:]):
        if not stem:
            continue
        candidates = [
            {"source": source_name, "path": candidate.as_posix(), "sha256": sha256(candidate)}
            for source_name, candidate in asset_index
            if candidate.stem.lower() == stem.lower()
        ]
        current = [x["path"] for x in candidates if x["source"] == "pokemon_z_import"]
        elsewhere = [x for x in candidates if x["source"] != "pokemon_z_import"]
        assets.append({
            "role": label,
            "stem": stem,
            "found_in_current_pokemon_z_import": current,
            "found_elsewhere_candidates": elsewhere,
            "source_identity_verified": False,
        })
    protagonists.append({"slot": match.group(1), **dict(zip(labels, values)), "referenced_assets": assets})
if len(protagonists) != 6:
    raise SystemExit(f"Expected six playable protagonist definitions in metadata.txt, found {len(protagonists)}")

# Keep Missingno as a separate auxiliary/test record, never as an original Pokémon.
missingno_files = sorted(p.name for p in BATTLERS.iterdir() if p.is_file() and re.fullmatch(r"908(?:[A-Za-z]*)(?:_[0-9]+[A-Za-z]*)*\.png", p.name, re.IGNORECASE))

payload = {
    "source_pbs": PBS.as_posix(),
    "official_species_reference": "PokeAPI/pokeapi@acf7a9d3a061c6865648e8dc6ce970ae664962fc/data/v2/csv/pokemon_species.csv",
    "pbs_species_records": len(entries),
    "official_species_reference_count": len(official_names),
    "original_exclusive_species_count": len(species_rows),
    "original_exclusive_species": species_rows,
    "official_aliases_excluded": official_aliases,
    "non_species_auxiliary_excluded": [{"id": x["id"], "name": x["fields"].get("Name"), "internal_name": x["fields"].get("InternalName"), "battler_files": missingno_files} for x in missingno],
    "protagonists": protagonists,
    "battler_files_indexed": len(file_rows),
    "all_library_copies_match": all(x["library_copy_status"] == "matching" for x in file_rows),
    "notes": [
        "Only PBS entries whose internal names do not match the official PokeAPI species reference are included as original Pokémon Z species.",
        "Nidoran female/male internal-name aliases are normalized and excluded as official species.",
        "Missingno is excluded from the Pokémon roster and retained only as an auxiliary/test asset.",
        "All indexed battler binaries remain in their existing canonical source/library locations; this workflow creates indexes and does not duplicate or move them.",
        "Cherrilier and Gourmaus declare multiple PBS forms but their separate sprite mapping still needs visual confirmation.",
        "Constellar has additional _1 battler variants whose exact form meaning is not defined in PBS.",
        "Sudrasil currently lacks shiny front/back files in the imported battler set.",
        "Six protagonist slots are defined in metadata.txt, but their referenced sprite files are not yet found in the currently imported Pokémon Z visual assets; a targeted archive extraction workflow remains necessary.",
    ],
}
(OUT / "POKEMON_Z_EXCLUSIVES_INDEX.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
with (OUT / "POKEMON_Z_EXCLUSIVES_FILES.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(file_rows[0]))
    writer.writeheader()
    writer.writerows(file_rows)
DATA_OUT.mkdir(parents=True, exist_ok=True)
(DATA_OUT / "POKEMON_Z_EXCLUSIVE_SPECIES_DATA.json").write_text(
    json.dumps([{k: v for k, v in x.items() if k != "battler_assets"} for x in species_rows], ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)
lines = [
    "# Pokémon Z — espèces originales/exclusives",
    "",
    f"- Entrées PBS Pokémon analysées : **{len(entries)}**",
    f"- Espèces originales/exclusives identifiées : **{len(species_rows)}**",
    f"- Fichiers battlers associés : **{len(file_rows)}**",
    f"- Copies bibliothèque vérifiées : **{sum(x['library_copy_status'] == 'matching' for x in file_rows)}/{len(file_rows)}**",
    f"- Espèces officielles exclues : **{len(official_matches := [x for x in entries if ALIASES.get(normalize(x['fields'].get('InternalName','')), normalize(x['fields'].get('InternalName',''))) in official_names])}**",
    f"- Missingno exclu comme ressource auxiliaire : **{len(missingno_files)} fichier(s)**",
    "",
    "| ID Pokémon Z | Espèce originale | Formes PBS | Battlers | Front normal | Dos normal | Front shiny | Dos shiny |",
    "|---:|---|---|---:|---|---|---|---|",
]
for x in species_rows:
    c = x["battler_coverage"]
    lines.append(f"| {x['pokemon_z_id']} | {x['name']} | {', '.join(x['form_names']) if x['form_names'] else '—'} | {x['battler_file_count']} | {'oui' if c['front_normal'] else 'non'} | {'oui' if c['back_normal'] else 'non'} | {'oui' if c['front_shiny'] else 'non'} | {'oui' if c['back_shiny'] else 'non'} |")
lines += [
    "",
    "## Protagonistes",
    "",
    "Six slots jouables A–F sont déclarés dans metadata.txt. Les fichiers référencés ne sont pas encore trouvés dans les ressources Pokémon Z actuellement importées : une extraction ciblée depuis l'archive source est à faire.",
    "",
]
for x in protagonists:
    missing_assets = [a["stem"] for a in x["referenced_assets"] if not a["found_in_current_pokemon_z_import"]]
    candidate_assets = [a["stem"] for a in x["referenced_assets"] if a["found_elsewhere_candidates"]]
    nowhere = [a["stem"] for a in x["referenced_assets"] if not a["found_in_current_pokemon_z_import"] and not a["found_elsewhere_candidates"]]
    lines.append(f"- Player {x['slot']} — {x['trainer_type']} — sprite dresseur {x['trainer_sprite']} — absents de l'import Pokémon Z : {', '.join(missing_assets)}")
    lines.append(f"  - Candidats portant le même nom dans d'autres packs (identité Pokémon Z non confirmée) : {', '.join(candidate_assets) if candidate_assets else 'aucun'}.")
    lines.append(f"  - Références sans fichier candidat dans le dépôt : {', '.join(nowhere) if nowhere else 'aucune'}.")
lines += [
    "",
    "## Points de complétude",
    "",
    "- Cherrilier et Gourmaus déclarent chacun deux formes PBS, mais une seule série de battlers est actuellement identifiée pour chacun ; confirmer si les fichiers couvrent les deux formes ou s'il manque une variante.",
    "- Constellar possède des variantes de fichiers suffixées _1 dont la signification n'est pas documentée.",
    "- Sudrasil ne possède actuellement que les battlers front/dos normaux ; les deux variantes shiny sont absentes du lot importé.",
    "- Les espèces officielles, dont Nidoran femelle/mâle et les espèces officielles de Paldea, sont exclues de cet index.",
    "- Missingno reste une ressource auxiliaire et n'est pas déclaré comme espèce originale.",
    "",
    "Les fichiers binaires restent à leurs emplacements existants : aucun doublon n'est créé. Le manifeste JSON et le CSV servent d'index canonique pour les ressources Pokémon Z originales.",
]
(OUT / "POKEMON_Z_EXCLUSIVES_INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Indexed {len(species_rows)} original Pokémon Z species and {len(file_rows)} battler files.")
