#!/usr/bin/env python3
"""Extract only missing Pokémon Z protagonist assets and Sudrasil shiny battlers."""
from __future__ import annotations
import hashlib, json, re, shutil
from pathlib import Path
from zipfile import ZipFile

ARCHIVE = Path("work/pokemon-z/source.zip")
METADATA = Path("bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/PBS/metadata.txt")
ASSET_ROOT = Path("assets/pokemon-z")
LIB_TRAINERS = Path("bibliotheque/02_PERSONNAGES/fichiers/pokemon-z/targeted-extraction")
LIB_BATTLERS = Path("bibliotheque/01_POKEMON/fichiers/pokemon-z/battlers")
LIB_POKEMON_CHARACTERS = Path("bibliotheque/01_POKEMON/fichiers/pokemon-z/characters/targeted-extraction")
ASSET_ICONS = Path("assets/pokemon-z/items/Icons")
LIB_ICONS = Path("bibliotheque/01_POKEMON/fichiers/pokemon-z/icons")
ASSET_FOOTPRINTS = ASSET_ICONS / "Footprints"
LIB_FOOTPRINTS = LIB_ICONS / "Footprints"
REPORT = Path("bibliotheque/02_PERSONNAGES/EXTRACTION_CIBLEE_PROTAGONISTES_POKEMON_Z.json")
REPORT_MD = Path("bibliotheque/02_PERSONNAGES/EXTRACTION_CIBLEE_PROTAGONISTES_POKEMON_Z.md")
SUDRASIL_REPORT = Path("bibliotheque/01_POKEMON/EXTRACTION_CIBLEE_SUDRASIL_SHINY.json")
FORM_REPORT = Path("bibliotheque/01_POKEMON/POKEMON_Z_FORM_VARIANTS_SOURCE_AUDIT.json")

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def safe_copy(data: bytes, target: Path) -> str:
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if sha(target.read_bytes()) != sha(data):
            raise SystemExit(f"Refusing to overwrite different existing file: {target}")
        return "already_present_identical"
    target.write_bytes(data)
    return "imported"

metadata = METADATA.read_text(encoding="utf-8-sig").replace("\r", "").splitlines()
requested = {}
for line in metadata:
    m = re.match(r"^Player([A-F])=(.*)$", line.strip())
    if not m:
        continue
    values = [x.strip() for x in m.group(2).split(",")]
    labels = ["trainer_type", "trainer_sprite", "bike", "surf_offset", "run", "dive_offset", "fish_offset", "fishsurf_offset"]
    for label, stem in zip(labels[1:], values[1:]):
        if stem:
            requested.setdefault(stem.lower(), []).append({"slot": m.group(1), "role": label, "stem": stem})
if len({x["slot"] for values in requested.values() for x in values}) != 6:
    raise SystemExit("Expected protagonist definitions for all six metadata slots A-F.")

wanted_sudrasil = {"1015s.png", "1015sb.png"}
all_wanted = set(requested) | {Path(x).stem.lower() for x in wanted_sudrasil}
with ZipFile(ARCHIVE) as zf:
    candidates = {}
    for info in zf.infolist():
        if info.is_dir() or Path(info.filename).suffix.lower() != ".png":
            continue
        stem = Path(info.filename).stem.lower()
        if stem in all_wanted:
            candidates.setdefault(stem, []).append(info)
    rows, unresolved = [], []
    for stem, uses in requested.items():
        matches = candidates.get(stem, [])
        if len(matches) != 1:
            unresolved.append({"stem": stem, "roles": uses, "candidate_paths": [x.filename for x in matches], "reason": "missing" if not matches else "ambiguous"})
            continue
        info = matches[0]
        data = zf.read(info)
        relative = Path(info.filename)
        # Keep the original relative path in a dedicated folder so no same-name resource is silently conflated.
        target = Path("assets/pokemon-z/characters/targeted-extraction") / relative
        library = LIB_TRAINERS / relative
        status_asset = safe_copy(data, target)
        status_library = safe_copy(data, library)
        rows.append({"stem": stem, "roles": uses, "source": info.filename, "asset_path": target.as_posix(), "library_path": library.as_posix(), "bytes": len(data), "sha256": sha(data), "asset_status": status_asset, "library_status": status_library})
    sudrasil_rows = []
    for filename in sorted(wanted_sudrasil):
        stem = Path(filename).stem.lower()
        matches = candidates.get(stem, [])
        if len(matches) != 1:
            sudrasil_rows.append({"filename": filename, "status": "missing" if not matches else "ambiguous", "candidate_paths": [x.filename for x in matches]})
            continue
        info = matches[0]
        data = zf.read(info)
        asset_target = Path("assets/pokemon-z/pokemon/battlers") / filename
        library_target = LIB_BATTLERS / filename
        sudrasil_rows.append({"filename": filename, "source": info.filename, "asset_path": asset_target.as_posix(), "library_path": library_target.as_posix(), "bytes": len(data), "sha256": sha(data), "asset_status": safe_copy(data, asset_target), "library_status": safe_copy(data, library_target)})
    # Keep the focused form-variant inventory for the three already-known multi-file species.
    form_variant_rows = {}
    for species_id in (996, 998, 1012):
        pattern = re.compile(rf"^{species_id}(?:[A-Za-z]*)(?:_[0-9]+[A-Za-z]*)*\.png$", re.IGNORECASE)
        found = []
        for info in zf.infolist():
            if info.is_dir() or not pattern.fullmatch(Path(info.filename).name):
                continue
            data = zf.read(info)
            found.append({"filename": Path(info.filename).name, "source": info.filename, "bytes": len(data), "sha256": sha(data)})
        form_variant_rows[str(species_id)] = found

    species_by_id = {
        899:"Cefireon", 900:"Maidible", 901:"Zippectre", 902:"Soundow",
        996:"Cherrilier", 997:"Royaleon", 998:"Gourmaus",
        1007:"Halcombate", 1008:"Serdupla", 1009:"Zanghoul",
        1010:"Freyjynx", 1011:"Fobeto", 1012:"Constellar",
        1013:"Luvourne", 1014:"Marolier", 1015:"Sudrasil", 1018:"Auretosk",
    }
    character_asset_rows = []
    character_seen = set()
    for info in zf.infolist():
        if info.is_dir() or Path(info.filename).suffix.lower() != ".png":
            continue
        normalized_path = info.filename.replace("\\", "/")
        if "/Graphics/Characters/" not in normalized_path:
            continue
        stem = Path(info.filename).stem
        for species_id, species_name in species_by_id.items():
            numeric_match = re.fullmatch(rf"{species_id}(?:[A-Za-z]*)(?:_[0-9]+[A-Za-z]*)*", stem, re.IGNORECASE)
            name_match = re.fullmatch(rf"{re.escape(species_name)}(?:[A-Za-z]*)(?:_[0-9]+[A-Za-z]*)*", stem, re.IGNORECASE)
            if not (numeric_match or name_match) or info.filename in character_seen:
                continue
            character_seen.add(info.filename)
            data = zf.read(info)
            relative = Path(info.filename)
            asset_target = Path("assets/pokemon-z/characters/targeted-extraction") / relative
            library_target = LIB_POKEMON_CHARACTERS / relative
            suffix = stem[len(str(species_id)):] if numeric_match else stem[len(species_name):]
            character_asset_rows.append({
                "pokemon_z_id": species_id,
                "species": species_name,
                "filename": relative.name,
                "source": info.filename,
                "asset_path": asset_target.as_posix(),
                "library_path": library_target.as_posix(),
                "bytes": len(data),
                "sha256": sha(data),
                "asset_status": safe_copy(data, asset_target),
                "library_status": safe_copy(data, library_target),
                "classification": "overworld_character_candidate",
                "shiny_candidate": "s" in suffix.lower(),
                "variant_suffix": suffix,
                "form_mapping": "unconfirmed"
            })
            break

    # Search only the three currently missing shiny PC icons; do not replace existing icons.
    pc_icon_rows = []
    for species_id in (902, 998, 1015):
        expected_name = f"icon{species_id}s.png"
        matches = []
        for info in zf.infolist():
            if info.is_dir() or Path(info.filename).suffix.lower() != ".png":
                continue
            normalized_path = info.filename.replace("\\", "/").lower()
            if "/graphics/pokemon/icons" not in normalized_path:
                continue
            stem = Path(info.filename).stem.lower()
            shiny_folder = "icons shiny" in normalized_path or "icons_shiny" in normalized_path
            if stem == f"icon{species_id}s" or (shiny_folder and stem == f"icon{species_id}"):
                matches.append(info)
        if len(matches) != 1:
            pc_icon_rows.append({
                "pokemon_z_id": species_id,
                "species": species_by_id[species_id],
                "expected_filename": expected_name,
                "status": "missing" if not matches else "ambiguous",
                "candidate_paths": [x.filename for x in matches]
            })
            continue
        info = matches[0]
        data = zf.read(info)
        asset_target = ASSET_ICONS / expected_name
        library_target = LIB_ICONS / expected_name
        pc_icon_rows.append({
            "pokemon_z_id": species_id,
            "species": species_by_id[species_id],
            "filename": expected_name,
            "source": info.filename,
            "asset_path": asset_target.as_posix(),
            "library_path": library_target.as_posix(),
            "bytes": len(data),
            "sha256": sha(data),
            "asset_status": safe_copy(data, asset_target),
            "library_status": safe_copy(data, library_target),
            "status": "imported_or_identical"
        })

    # Search likely footprint directories for all 17 original Pokémon Z species.
    footprint_rows = []
    for species_id, species_name in species_by_id.items():
        expected_name = f"footprint{species_id:03d}.png"
        aliases = {
            expected_name[:-4].lower(),
            f"footprint{species_id}".lower(),
            str(species_id).lower(),
            species_name.lower(),
            f"footprint{species_name}".lower()
        }
        matches = []
        for info in zf.infolist():
            if info.is_dir() or Path(info.filename).suffix.lower() != ".png":
                continue
            normalized_path = info.filename.replace("\\", "/").lower()
            if "footprint" not in normalized_path:
                continue
            if Path(info.filename).stem.lower() in aliases:
                matches.append(info)
        if len(matches) != 1:
            footprint_rows.append({
                "pokemon_z_id": species_id,
                "species": species_name,
                "expected_filename": expected_name,
                "status": "missing" if not matches else "ambiguous",
                "candidate_paths": [x.filename for x in matches]
            })
            continue
        info = matches[0]
        data = zf.read(info)
        asset_target = ASSET_FOOTPRINTS / expected_name
        library_target = LIB_FOOTPRINTS / expected_name
        footprint_rows.append({
            "pokemon_z_id": species_id,
            "species": species_name,
            "filename": expected_name,
            "source": info.filename,
            "asset_path": asset_target.as_posix(),
            "library_path": library_target.as_posix(),
            "bytes": len(data),
            "sha256": sha(data),
            "asset_status": safe_copy(data, asset_target),
            "library_status": safe_copy(data, library_target),
            "status": "imported_or_identical"
        })

payload = {
    "source_archive": "Pokémon Z v2.19.0",
    "protagonist_stems_requested": len(requested),
    "protagonist_assets_imported_or_identical": len(rows),
    "protagonist_assets_unresolved": unresolved,
    "protagonist_assets": rows,
    "sudrasil_shiny_files": sudrasil_rows,
    "multi_form_source_candidates": form_variant_rows,
    "pokemon_overworld_character_candidates": character_asset_rows,
    "pokemon_pc_icon_candidates": pc_icon_rows,
    "pokemon_footprint_candidates": footprint_rows,
    "notes": [
        "The archive is scanned for six protagonist metadata entries, missing Sudrasil shiny battlers, Graphics/Characters candidates for all 17 Pokémon Z originals, the three missing shiny PC icons, and all 17 footprints.",
        "Ambiguous same-basename matches are not imported; their candidate paths are reported for manual source selection.",
        "Existing different files are never overwritten.",
        "Original archive-relative paths are retained for protagonist graphics and Pokémon character candidates.",
        "Graphics/Characters numeric or internal-name species files are preserved as overworld candidates; their exact form mapping is not assigned without visual confirmation.",
        "Missing shiny PC icons and footprints are imported only when exactly one matching source file is found; ambiguous matches are reported without importing."
    ]
}
REPORT.parent.mkdir(parents=True, exist_ok=True)
REPORT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
REPORT_MD.write_text(
    "# Extraction ciblée — protagonistes Pokémon Z\n\n"
    f"- Ressources protagonistes uniques importées/identiques : **{len(rows)}/{len(requested)}**\n"
    f"- Ressources manquantes ou ambiguës : **{len(unresolved)}**\n\n"
    + "\n".join(f"- {x['stem']} — {x['reason']} — {', '.join(x['candidate_paths']) or 'aucun chemin trouvé'}" for x in unresolved)
    + "\n\nLes fichiers existants différents ne sont jamais écrasés. Les chemins source sont conservés.\n",
    encoding="utf-8",
)
SUDRASIL_REPORT.parent.mkdir(parents=True, exist_ok=True)
SUDRASIL_REPORT.write_text(json.dumps({"pokemon": "Sudrasil", "pokemon_z_id": 1015, "files": sudrasil_rows}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
FORM_REPORT.parent.mkdir(parents=True, exist_ok=True)
FORM_REPORT.write_text(json.dumps({
    "source_archive": "Pokémon Z v2.19.0",
    "species": {str(k): v for k, v in species_by_id.items()},
    "candidates": form_variant_rows,
    "pokemon_overworld_character_candidates": character_asset_rows,
    "pokemon_pc_icon_candidates": pc_icon_rows,
    "pokemon_footprint_candidates": footprint_rows,
    "note": "All 17 original Pokémon Z species were scanned in Graphics/Characters and likely PC-icon/footprint source folders. Character candidates remain unconfirmed until their form mapping and animation behavior are checked."
}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Protagonists: {len(rows)}/{len(requested)}; Sudrasil shiny: {sum(x.get('asset_status') in ('imported','already_present_identical') for x in sudrasil_rows)}/2; Character candidates: {len(character_asset_rows)}; PC icon candidates: {len(pc_icon_rows)}; footprint candidates: {len(footprint_rows)}.")
