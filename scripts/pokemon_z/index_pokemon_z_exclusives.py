#!/usr/bin/env python3
"""Index only Pokémon Z original species; keep official species out and avoid binary duplication."""
from __future__ import annotations
import csv, hashlib, json, re, shutil
from pathlib import Path

ROOT = Path(".")
PBS = ROOT / "bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/PBS/pokemon.txt"
METADATA = ROOT / "bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/PBS/metadata.txt"
OFFICIAL_CSV = ROOT / "work/pokeapi/pokemon_species.csv"
BATTLERS = ROOT / "assets/pokemon-z/pokemon/battlers"
LIBRARY_BATTLERS = ROOT / "bibliotheque/01_POKEMON/fichiers/pokemon-z/battlers"
ICONS = ROOT / "assets/pokemon-z/items/Icons"
FOOTPRINTS = ICONS / "Footprints"
LIBRARY_ICONS = ROOT / "bibliotheque/01_POKEMON/fichiers/pokemon-z/icons"
LIBRARY_FOOTPRINTS = LIBRARY_ICONS / "Footprints"
ICON_MANIFEST = ROOT / "bibliotheque/01_POKEMON/POKEMON_Z_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json"
FORM_VARIANT_REPORT = ROOT / "bibliotheque/01_POKEMON/POKEMON_Z_FORM_VARIANTS_SOURCE_AUDIT.json"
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

def icon_files_for(species_id: int) -> list[Path]:
    pattern = re.compile(rf"^icon{species_id}(?:s)?(?:_[0-9]+)?\.png$", re.IGNORECASE)
    return sorted([p for p in ICONS.iterdir() if p.is_file() and pattern.fullmatch(p.name)], key=lambda p: p.name.lower())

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

# Reverse-map all evolution declarations, including official species that evolve into a Pokémon Z original.
custom_internal_names = {normalize(x["fields"].get("InternalName", "")): x["fields"].get("Name", x["fields"].get("InternalName", "")) for x in custom}
evolution_incoming = {key: [] for key in custom_internal_names}
for source_entry in entries:
    source_fields = source_entry["fields"]
    raw_evolutions = source_fields.get("Evolutions", "").strip()
    if not raw_evolutions:
        continue
    tokens = [x.strip() for x in raw_evolutions.split(",")]
    for offset in range(0, len(tokens) - 2, 3):
        target, method, parameter = tokens[offset:offset + 3]
        target_key = normalize(target)
        if target_key in evolution_incoming:
            evolution_incoming[target_key].append({
                "from_species_id": source_entry["id"],
                "from_internal_name": source_fields.get("InternalName", ""),
                "from_display_name": source_fields.get("Name", ""),
                "method": method,
                "parameter": parameter
            })

form_variant_report = json.loads(FORM_VARIANT_REPORT.read_text(encoding="utf-8")) if FORM_VARIANT_REPORT.is_file() else {}
overworld_candidate_rows = form_variant_report.get("pokemon_overworld_character_candidates", [])
overworld_candidates_by_id = {}
for candidate in overworld_candidate_rows:
    overworld_candidates_by_id.setdefault(int(candidate["pokemon_z_id"]), []).append(candidate)

species_rows, file_rows, icon_manifest_rows = [], [], []
LIBRARY_ICONS.mkdir(parents=True, exist_ok=True)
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
    icon_files = icon_files_for(sid)
    icon_normal = [p for p in icon_files if re.fullmatch(rf"icon{sid}(?:_[0-9]+)?\.png", p.name, re.IGNORECASE)]
    icon_shiny = [p for p in icon_files if re.fullmatch(rf"icon{sid}s(?:_[0-9]+)?\.png", p.name, re.IGNORECASE)]
    for icon_path in icon_files:
        library_icon = LIBRARY_ICONS / icon_path.name
        source_hash = sha256(icon_path)
        if library_icon.exists() and sha256(library_icon) != source_hash:
            raise SystemExit(f"Refusing to overwrite mismatched Pokémon Z icon: {library_icon}")
        if not library_icon.exists():
            shutil.copy2(icon_path, library_icon)
        if sha256(library_icon) != source_hash:
            raise SystemExit(f"Icon copy verification failed: {library_icon}")
        icon_manifest_rows.append({
            "pokemon_z_id": sid, "internal_name": internal,
            "source_path": icon_path.as_posix(), "destination_path": library_icon.as_posix(),
            "size_bytes": icon_path.stat().st_size, "sha256": source_hash,
            "library_copy_status": "matching"
        })
    footprint_path = FOOTPRINTS / f"footprint{sid:03d}.png"
    footprint_library_path = LIBRARY_FOOTPRINTS / footprint_path.name
    footprint_library_copy_status = "missing"
    if footprint_path.is_file():
        LIBRARY_FOOTPRINTS.mkdir(parents=True, exist_ok=True)
        footprint_hash = sha256(footprint_path)
        if footprint_library_path.exists() and sha256(footprint_library_path) != footprint_hash:
            raise SystemExit(f"Refusing to overwrite mismatched Pokémon Z footprint: {footprint_library_path}")
        if not footprint_library_path.exists():
            shutil.copy2(footprint_path, footprint_library_path)
        if sha256(footprint_library_path) != footprint_hash:
            raise SystemExit(f"Footprint copy verification failed: {footprint_library_path}")
        footprint_library_copy_status = "matching"
    follower_roots = [ROOT / "assets/pokemon-z", ROOT / "assets/reunion-dx/library/Graphics/Characters"]
    follower_files = []
    for follower_root in follower_roots:
        if follower_root.exists():
            follower_files.extend(
                q for q in follower_root.rglob("*")
                if q.is_file() and q.suffix.lower() == ".png"
                and any("follower" in part.lower() or "overworld" in part.lower() for part in q.parts)
                and normalize(q.stem) == normalize(internal)
            )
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
        "pc_icon_file_count": len(icon_files),
        "pc_icon_files": [p.name for p in icon_files],
        "pc_icon_coverage": {"normal": bool(icon_normal), "shiny": bool(icon_shiny)},
        "pc_icon_library_copy_status": "matching" if len(icon_files) == len([x for x in icon_manifest_rows if x["pokemon_z_id"] == sid]) else "missing_or_mismatch",
        "footprint_file": footprint_path.as_posix() if footprint_path.is_file() else None,
        "footprint_library_file": footprint_library_path.as_posix() if footprint_path.is_file() else None,
        "footprint_library_copy_status": footprint_library_copy_status,
        "overworld_follower_files": [p.as_posix() for p in follower_files],
        "overworld_character_candidates": overworld_candidates_by_id.get(sid, []),
        "pbs_data": fields,
        "evolves_from": evolution_incoming.get(normalize(internal), []),
    })

icon_manifest = {
    "title": "Pokémon Z — icônes PC des espèces originales",
    "source_root": ICONS.as_posix(),
    "destination_root": LIBRARY_ICONS.as_posix(),
    "file_count": len(icon_manifest_rows),
    "all_library_copies_match": all(x["library_copy_status"] == "matching" for x in icon_manifest_rows),
    "files": icon_manifest_rows,
}
ICON_MANIFEST.write_text(json.dumps(icon_manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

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
    "form_variant_source_report": FORM_VARIANT_REPORT.as_posix() if FORM_VARIANT_REPORT.is_file() else None,
    "original_exclusive_species_count": len(species_rows),
    "original_exclusive_species": species_rows,
    "official_aliases_excluded": official_aliases,
    "non_species_auxiliary_excluded": [{"id": x["id"], "name": x["fields"].get("Name"), "internal_name": x["fields"].get("InternalName"), "battler_files": missingno_files} for x in missingno],
    "protagonists": protagonists,
    "battler_files_indexed": len(file_rows),
    "all_library_battler_copies_match": all(x["library_copy_status"] == "matching" for x in file_rows),
    "pc_icon_files_imported": len(icon_manifest_rows),
    "all_library_icon_copies_match": all(x["library_copy_status"] == "matching" for x in icon_manifest_rows),
    "custom_species_pc_icon_coverage": {
        "normal": sum(1 for x in species_rows if x["pc_icon_coverage"]["normal"]),
        "shiny": sum(1 for x in species_rows if x["pc_icon_coverage"]["shiny"]),
    },
    "custom_species_footprints_found": sum(1 for x in species_rows if x["footprint_file"]),
    "custom_species_footprints_copied": sum(1 for x in species_rows if x["footprint_file"] and x["footprint_library_copy_status"] == "matching"),
    "custom_species_overworld_followers_found": sum(1 for x in species_rows if x["overworld_follower_files"]),
    "pokemon_z_overworld_character_candidate_files": sum(len(x["overworld_character_candidates"]) for x in species_rows),
    "custom_species_evolution_incoming": evolution_incoming,
    "notes": [
        "Evolution relations are reverse-mapped from every PBS entry, including official species entries that evolve into a Pokémon Z original.",
        "Only PBS entries whose internal names do not match the official PokeAPI species reference are included as original Pokémon Z species.",
        "Nidoran female/male internal-name aliases are normalized and excluded as official species.",
        "Missingno is excluded from the Pokémon roster and retained only as an auxiliary/test asset.",
        "All indexed battler binaries remain in their existing canonical source/library locations; this workflow creates indexes and does not duplicate or move them.",
        "Cherrilier and Gourmaus each declare two PBS forms. Seven Graphics/Characters candidates are copied for Cherrilier (normal/shiny), Gourmaus (normal only) and Constellar (two normal/shiny pairs); all remain unconfirmed overworld candidates until visually mapped.",
        "Constellar has two distinct Graphics/Characters pairs, including _1 variants; PBS declares no FormNames for it, so their exact role remains unknown.",
        "Sudrasil currently lacks shiny front/back files in the imported battler set.",
        "The targeted Pokémon Z archive extraction found 36 of 42 unique protagonist graphics; the six unresolved files are the dive offsets. Details are in EXTRACTION_CIBLEE_PROTAGONISTES_POKEMON_Z.json.",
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
    f"- Icônes PC normales : **{sum(1 for x in species_rows if x['pc_icon_coverage']['normal'])}/17**",
    f"- Icônes PC shiny : **{sum(1 for x in species_rows if x['pc_icon_coverage']['shiny'])}/17**",
    f"- Icônes copiées et vérifiées dans la bibliothèque centrale : **{len(icon_manifest_rows)}/{len(icon_manifest_rows)}**",
    f"- Empreintes identifiées : **{sum(1 for x in species_rows if x['footprint_file'])}/17**",
    f"- Sprites overworld/suiveurs identifiés : **{sum(1 for x in species_rows if x['overworld_follower_files'])}/17**",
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
    "## Relations d’évolution entrantes",
    "",
]
for species_name, relations in evolution_incoming.items():
    for relation in relations:
        lines.append(f"- {relation['from_display_name']} ({relation['from_internal_name']}) → {species_name} : {relation['method']} / {relation['parameter']}")
if not any(evolution_incoming.values()):
    lines.append("- Aucune entrée PBS ne déclare actuellement une évolution vers ces 17 espèces originales.")
lines += [
    "",
    "## Candidats de sprites Pokémon dans Graphics/Characters",
    "",
    "Ces fichiers proviennent de l’archive source et sont classés comme candidats overworld. Leur correspondance exacte avec les formes PBS n’est pas encore confirmée ; ils ne sont pas comptés comme overworld validé.",
    "",
]
for species in species_rows:
    if species["overworld_character_candidates"]:
        for candidate in species["overworld_character_candidates"]:
            lines.append(f"- {species['name']} ({species['pokemon_z_id']}) — {candidate['filename']} — {candidate['library_status']} — mapping de forme non confirmé.")
if not any(x["overworld_character_candidates"] for x in species_rows):
    lines.append("- Aucun fichier Characters Pokémon n'a encore été extrait.")
lines += [
    "",
    "## Protagonistes et animations de déplacement",
    "",
    "Les six protagonistes A–F sont déclarés dans metadata.txt. Leurs sprites dresseurs et la majorité de leurs animations de déplacement ont été retrouvés dans l'extraction Pokémon Z v2.19 ; seuls les fichiers de plongée référencés restent absents.",
    "",
]
for x in protagonists:
    found_assets = [a["stem"] for a in x["referenced_assets"] if a["found_in_current_pokemon_z_import"]]
    missing_assets = [a["stem"] for a in x["referenced_assets"] if not a["found_in_current_pokemon_z_import"]]
    lines.append(f"- Player {x['slot']} — {x['trainer_type']} — sprite dresseur {x['trainer_sprite']}.")
    lines.append(f"  - Fichiers Pokémon Z retrouvés : {', '.join(found_assets) if found_assets else 'aucun'}.")
    lines.append(f"  - Fichiers absents de l'extraction : {', '.join(missing_assets) if missing_assets else 'aucun'}.")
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
    "Les battlers restent à leurs emplacements existants. Les icônes PC correspondantes sont copiées à l'identique dans la bibliothèque centrale ; le manifeste POKEMON_Z_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json consigne leurs SHA-256. Les empreintes et suiveurs absents restent à rechercher.",
]
(OUT / "POKEMON_Z_EXCLUSIVES_INDEX.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Indexed {len(species_rows)} original Pokémon Z species and {len(file_rows)} battler files.")
