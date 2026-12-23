#!/usr/bin/env python3
"""Import only additional graphics for Pokémon Z originals and the six playable protagonists."""
from __future__ import annotations
import hashlib, json, re, shutil
from collections import defaultdict
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
from PIL import Image

ROOT = Path(".")
ARCHIVE = ROOT / "work/pokemon-z/source.zip"
INDEX = ROOT / "bibliotheque/01_POKEMON/POKEMON_Z_EXCLUSIVES_INDEX.json"
METADATA = ROOT / "bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/PBS/metadata.txt"
OUT_SPECIES = ROOT / "assets/pokemon-z/exclusives"
OUT_PLAYERS = ROOT / "assets/pokemon-z/protagonists"
REPORT_SPECIES = ROOT / "bibliotheque/01_POKEMON/POKEMON_Z_EXCLUSIVES_ADDITIONAL_ASSETS.md"
REPORT_PLAYERS = ROOT / "bibliotheque/02_PERSONNAGES/POKEMON_Z_PROTAGONISTS_IMPORT.md"
MANIFEST_SPECIES = OUT_SPECIES / "IMPORT_MANIFEST.json"
MANIFEST_PLAYERS = OUT_PLAYERS / "IMPORT_MANIFEST.json"
IMAGE_EXTS = {".png", ".gif", ".webp", ".jpg", ".jpeg", ".bmp"}

def normalize(value: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", value.upper())

def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def parse_players(path: Path) -> list[dict]:
    players = []
    labels = ["trainer_type", "trainer_sprite", "bike", "surf_offset", "run", "dive_offset", "fish_offset", "fishsurf_offset"]
    for line in path.read_text(encoding="utf-8-sig").replace("\r", "").splitlines():
        match = re.match(r"^Player([A-F])=(.*)$", line.strip())
        if not match:
            continue
        values = [x.strip() for x in match.group(2).split(",")]
        row = {"slot": match.group(1), **dict(zip(labels, values))}
        players.append(row)
    if len(players) != 6:
        raise SystemExit(f"Expected six PlayerA-F metadata records, found {len(players)}")
    return players

def safe_relative_after_graphics(filename: str) -> str | None:
    parts = filename.replace("\\", "/").split("/")
    for i, part in enumerate(parts):
        if part.lower() == "graphics" and i + 1 < len(parts):
            return "/".join(parts[i + 1:])
    return None

if not ARCHIVE.is_file():
    raise SystemExit("Pokémon Z source archive is missing.")
if not INDEX.is_file():
    raise SystemExit("Pokémon Z exclusive species index is missing.")
index = json.loads(INDEX.read_text(encoding="utf-8"))
species = index.get("original_exclusive_species", [])
if len(species) != 17:
    raise SystemExit(f"Expected 17 original Pokémon Z species in index, found {len(species)}")
players = parse_players(METADATA)

# Explicit stems from metadata, plus conservative base-walk candidates for the six player variants.
player_refs = defaultdict(list)
expected_stems = {}
for player in players:
    for role in ("trainer_sprite", "bike", "surf_offset", "run", "dive_offset", "fish_offset", "fishsurf_offset"):
        stem = player.get(role, "")
        if stem:
            expected_stems[normalize(stem)] = stem
            player_refs[normalize(stem)].append({"slot": player["slot"], "role": role})
for stem in ("boy", "girl", "boy1", "girl1", "boy2", "girl2"):
    expected_stems.setdefault(normalize(stem), stem)
    player_refs[normalize(stem)].append({"slot": "A-F", "role": "base_walk_candidate"})

# Index existing content hashes so identical source files are referenced rather than duplicated.
existing_by_hash = defaultdict(list)
for base in (ROOT / "assets/pokemon-z", ROOT / "bibliotheque/01_POKEMON/fichiers/pokemon-z/battlers"):
    if not base.exists():
        continue
    for path in base.rglob("*"):
        if path.is_file() and path.suffix.lower() in IMAGE_EXTS:
            try:
                existing_by_hash[sha256_bytes(path.read_bytes())].append(path.as_posix())
            except OSError:
                pass

species_by_id = {int(x["pokemon_z_id"]): x for x in species}
species_by_name = {normalize(x["internal_name"]): x for x in species}
species_records = []
player_records = []
seen_source_paths = set()
seen_hashes_species = set()
seen_hashes_players = set()
species_missing_candidates = defaultdict(list)
player_found_stems = set()

with ZipFile(ARCHIVE) as zf:
    infos = zf.infolist()
    for info in infos:
        if info.is_dir():
            continue
        rel = safe_relative_after_graphics(info.filename)
        if not rel:
            continue
        rel_path = Path(rel)
        if rel_path.suffix.lower() not in IMAGE_EXTS:
            continue
        basename = rel_path.stem
        base_norm = normalize(basename)
        if not base_norm:
            continue

        # Match only the 17 confirmed original species by internal name or an exact numeric ID token.
        species_match = None
        for sid, item in species_by_id.items():
            if re.search(rf"(?<!\d){sid}(?!\d)", basename) or normalize(item["internal_name"]) in base_norm:
                species_match = item
                break

        # Match only the exact protagonist sprite stems declared in PBS metadata.
        matched_player_keys = []
        for key, stem in expected_stems.items():
            if base_norm == key or (key not in {normalize(x) for x in ("boy", "girl", "boy1", "girl1", "boy2", "girl2")} and base_norm.startswith(key)):
                matched_player_keys.append(key)
        is_player = bool(matched_player_keys)

        if not species_match and not is_player:
            continue
        if info.filename in seen_source_paths:
            continue
        seen_source_paths.add(info.filename)
        data = zf.read(info)
        try:
            with Image.open(BytesIO(data)) as image:
                width, height = image.size
                frames = getattr(image, "n_frames", 1)
                fmt = image.format
                image.verify()
        except Exception:
            continue
        digest = sha256_bytes(data)
        source_record = {
            "source_archive_path": info.filename.replace("\\", "/"),
            "graphics_relative_path": rel,
            "size_bytes": len(data),
            "width": width,
            "height": height,
            "frames": frames,
            "format": fmt,
            "sha256": digest,
        }

        if species_match:
            sid = int(species_match["pokemon_z_id"])
            source_record.update({
                "pokemon_z_id": sid,
                "species": species_match["internal_name"],
                "species_name": species_match["name"],
            })
            if digest in seen_hashes_species:
                source_record["status"] = "duplicate_content_in_this_batch"
                source_record["existing_path"] = ""
            elif digest in existing_by_hash:
                source_record["status"] = "already_present_same_hash"
                source_record["existing_path"] = existing_by_hash[digest][0]
            else:
                target = OUT_SPECIES / "graphics" / rel_path
                target.parent.mkdir(parents=True, exist_ok=True)
                if target.exists() and sha256_bytes(target.read_bytes()) != digest:
                    raise SystemExit(f"Refusing to overwrite a different existing file: {target}")
                if not target.exists():
                    target.write_bytes(data)
                source_record["status"] = "imported"
                source_record["existing_path"] = target.as_posix()
                existing_by_hash[digest].append(target.as_posix())
            seen_hashes_species.add(digest)
            species_records.append(source_record)

        if is_player:
            for key in matched_player_keys:
                player_found_stems.add(key)
            source_record.update({
                "player_stems": [expected_stems[k] for k in matched_player_keys],
                "player_references": [ref for key in matched_player_keys for ref in player_refs[key]],
            })
            if digest in seen_hashes_players:
                source_record["status"] = "duplicate_content_in_this_batch"
                source_record["existing_path"] = ""
            elif digest in existing_by_hash:
                source_record["status"] = "already_present_same_hash"
                source_record["existing_path"] = existing_by_hash[digest][0]
            else:
                target = OUT_PLAYERS / "graphics" / rel_path
                target.parent.mkdir(parents=True, exist_ok=True)
                if target.exists() and sha256_bytes(target.read_bytes()) != digest:
                    raise SystemExit(f"Refusing to overwrite a different existing file: {target}")
                if not target.exists():
                    target.write_bytes(data)
                source_record["status"] = "imported"
                source_record["existing_path"] = target.as_posix()
                existing_by_hash[digest].append(target.as_posix())
            seen_hashes_players.add(digest)
            player_records.append(source_record)

missing_player_stems = [stem for key, stem in expected_stems.items() if key not in player_found_stems]
# Only the 42 metadata-referenced stems are required; base-walk names remain optional candidates.
required_player_stems = {normalize(p.get(role, "")) for p in players for role in
                         ("trainer_sprite", "bike", "surf_offset", "run", "dive_offset", "fish_offset", "fishsurf_offset") if p.get(role)}
missing_required = [expected_stems[k] for k in sorted(required_player_stems) if k not in player_found_stems]

species_payload = {
    "source_archive": "Pokémon Z v2.19.0 MEGA archive",
    "scope": "Only graphics matching the 17 PBS-confirmed original Pokémon Z species",
    "species_count": len(species),
    "matching_graphics_found": len(species_records),
    "new_files_imported": sum(x.get("status") == "imported" for x in species_records),
    "already_present_same_hash": sum(x.get("status") == "already_present_same_hash" for x in species_records),
    "records": species_records,
}
player_payload = {
    "source_archive": "Pokémon Z v2.19.0 MEGA archive",
    "scope": "Only the six playable protagonist slots A-F and their metadata-referenced sprites",
    "player_slots": players,
    "expected_metadata_sprite_stems": [expected_stems[k] for k in sorted(required_player_stems)],
    "found_metadata_sprite_stems": [expected_stems[k] for k in sorted(required_player_stems) if k in player_found_stems],
    "missing_metadata_sprite_stems": missing_required,
    "optional_base_walk_candidates": ["boy", "girl", "boy1", "girl1", "boy2", "girl2"],
    "matching_graphics_found": len(player_records),
    "new_files_imported": sum(x.get("status") == "imported" for x in player_records),
    "already_present_same_hash": sum(x.get("status") == "already_present_same_hash" for x in player_records),
    "records": player_records,
}
OUT_SPECIES.mkdir(parents=True, exist_ok=True)
OUT_PLAYERS.mkdir(parents=True, exist_ok=True)
MANIFEST_SPECIES.write_text(json.dumps(species_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
MANIFEST_PLAYERS.write_text(json.dumps(player_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

species_lines = [
    "# Pokémon Z — ressources graphiques supplémentaires des espèces originales",
    "",
    f"- Espèces ciblées : **{len(species)}**",
    f"- Correspondances trouvées dans Graphics : **{len(species_records)}**",
    f"- Nouveaux fichiers importés : **{species_payload['new_files_imported']}**",
    f"- Fichiers déjà présents à SHA-256 identique : **{species_payload['already_present_same_hash']}**",
    "",
    "Les espèces officielles ne sont jamais ciblées. Les battlers déjà importés sont référencés par hash et ne sont pas dupliqués.",
    "",
]
for item in species:
    rows = [x for x in species_records if x.get("pokemon_z_id") == item["pokemon_z_id"]]
    species_lines.append(f"- {item['name']} (ID {item['pokemon_z_id']}) : {len(rows)} ressource(s) graphiques supplémentaires/correspondantes.")
REPORT_SPECIES.write_text("\n".join(species_lines) + "\n", encoding="utf-8")

player_lines = [
    "# Pokémon Z — sprites des six protagonistes",
    "",
    f"- Slots jouables identifiés : **{len(players)}/6**",
    f"- Correspondances graphiques trouvées : **{len(player_records)}**",
    f"- Nouveaux fichiers importés : **{player_payload['new_files_imported']}**",
    f"- Fichiers déjà présents à SHA-256 identique : **{player_payload['already_present_same_hash']}**",
    f"- Références de sprites metadata encore absentes : **{len(missing_required)}**",
    "",
    "| Slot | Type | Sprite dresseur |",
    "|---|---|---|",
]
for player in players:
    player_lines.append(f"| {player['slot']} | {player['trainer_type']} | {player['trainer_sprite']} |")
player_lines += ["", "## Références de sprites encore absentes"]
player_lines += [f"- {x}" for x in missing_required] or ["- Aucune."]
player_lines += [
    "",
    "Les ressources importées sont limitées aux six protagonistes et à leurs références explicites dans PBS/metadata.txt. Aucun sprite de PNJ ou dresseur générique n'est importé.",
]
REPORT_PLAYERS.write_text("\n".join(player_lines) + "\n", encoding="utf-8")

print(f"Pokémon Z originals: {len(species_records)} matching graphics; {species_payload['new_files_imported']} new.")
print(f"Protagonists: {len(player_records)} matching graphics; {player_payload['new_files_imported']} new; {len(missing_required)} metadata stems still missing.")
