from __future__ import annotations

import csv
import json
import zipfile
from pathlib import Path, PurePosixPath

ROOT = Path("work/reunion-dx/download")
REPORTS = Path("work/reunion-dx/reports")
EXTRACTED = Path("work/reunion-dx/extracted")
MAX_UNPACKED_BYTES = 10 * 1024**3
MAX_ARCHIVES = 100
REPORTS.mkdir(parents=True, exist_ok=True)
EXTRACTED.mkdir(parents=True, exist_ok=True)

CATEGORIES = {
    "pokemon_sprites": ("pokemon", "front", "back", "icon", "animated", "egg", "species"),
    "characters_npc": ("character", "trainer", "npc", "player", "overworld"),
    "tilesets_maps": ("tileset", "autotile", "map", "tile", "terrain", "building"),
    "interface_ui": ("interface", "ui", "menu", "bag", "item", "button", "window", "font"),
    "audio_music": ("audio", "music", "sound", "cry", "bgm", "se", "voice"),
    "battle_effects": ("animation", "effect", "battle", "move", "vfx", "particle"),
    "game_data": ("pbs", "moves", "abilities", "items", "type", "encounter"),
    "scripts_plugins": ("script", "plugin", "dll", "exe", "rgss", "ruby"),
}

def classify(relative: str, suffix: str) -> str:
    text = relative.lower().replace("\\", "/")
    for category, keywords in CATEGORIES.items():
        if any(word in text for word in keywords):
            return category
    if suffix in {".rb", ".js", ".dll", ".exe", ".so", ".bat", ".cmd"}:
        return "scripts_plugins"
    if suffix in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"}:
        return "image_other"
    if suffix in {".ogg", ".wav", ".mp3", ".mid", ".midi", ".flac"}:
        return "audio_other"
    if suffix in {".rxdata", ".dat", ".json", ".yaml", ".yml", ".csv", ".txt"}:
        return "data_other"
    return "other"

def safe_extract(zf: zipfile.ZipFile, destination: Path, budget: list[int]) -> list[Path]:
    extracted = []
    for info in zf.infolist():
        if info.is_dir():
            continue
        member = PurePosixPath(info.filename)
        if member.is_absolute() or ".." in member.parts:
            raise ValueError("Unsafe ZIP path rejected: " + info.filename)
        budget[0] += info.file_size
        if budget[0] > MAX_UNPACKED_BYTES:
            raise ValueError("Combined ZIP extraction limit exceeded (10 GiB).")
        target = (destination / Path(*member.parts)).resolve()
        if not target.is_relative_to(destination.resolve()):
            raise ValueError("ZIP path escapes extraction directory: " + info.filename)
        target.parent.mkdir(parents=True, exist_ok=True)
        with zf.open(info) as source, target.open("wb") as output:
            while True:
                chunk = source.read(1024 * 1024)
                if not chunk:
                    break
                output.write(chunk)
        extracted.append(target)
    return extracted

records = []
archive_notes = []
archive_count = 0
unpacked_budget = [0]

def inventory_tree(base: Path, source_area: str) -> None:
    for file_path in sorted(p for p in base.rglob("*") if p.is_file()):
        relative = file_path.relative_to(base).as_posix()
        suffix = file_path.suffix.lower()
        records.append({
            "path": relative,
            "extension": suffix,
            "size_bytes": file_path.stat().st_size,
            "category": classify(relative, suffix),
            "source_area": source_area,
        })

inventory_tree(ROOT, "mega_download")

for archive in sorted(p for p in ROOT.rglob("*.zip") if p.is_file())[:MAX_ARCHIVES]:
    archive_count += 1
    relative = archive.relative_to(ROOT).as_posix()
    extract_target = EXTRACTED / ("archive_%03d" % archive_count)
    extract_target.mkdir(parents=True, exist_ok=True)
    try:
        with zipfile.ZipFile(archive) as zf:
            bad_member = zf.testzip()
            if bad_member:
                raise ValueError("CRC check failed at " + bad_member)
            extracted = safe_extract(zf, extract_target, unpacked_budget)
        archive_notes.append({
            "archive": relative,
            "status": "extracted_for_inspection",
            "files_extracted": len(extracted),
            "uncompressed_bytes": sum(p.stat().st_size for p in extracted),
        })
        inventory_tree(extract_target, "zip_extracted")
    except Exception as exc:
        archive_notes.append({"archive": relative, "status": "not_extracted", "reason": str(exc)})

inventory_path = REPORTS / "REUNION_DX_FULL_INVENTORY.csv"
with inventory_path.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=["path", "extension", "size_bytes", "category", "source_area"])
    writer.writeheader()
    writer.writerows(records)

counts = {}
extensions = {}
for item in records:
    counts[item["category"]] = counts.get(item["category"], 0) + 1
    ext = item["extension"] or "[no extension]"
    extensions[ext] = extensions.get(ext, 0) + 1

compatibility = {
    "status": "preliminary_static_inventory_only",
    "engine_signatures": {
        "rpg_maker_xp_rgss": any(Path(r["path"]).suffix.lower() in {".rxdata", ".rgssad"} for r in records),
        "pokemon_essentials_hints": any("pbs/" in r["path"].lower() or "pokemon essentials" in r["path"].lower() for r in records),
        "web_assets": any(Path(r["path"]).suffix.lower() in {".js", ".html", ".css"} for r in records),
        "unity_hints": any(Path(r["path"]).suffix.lower() in {".assets", ".bundle"} for r in records),
    },
    "category_counts": counts,
    "extension_counts": extensions,
    "archives": archive_notes,
    "limits": {
        "zip_archives_processed": archive_count,
        "max_archives": MAX_ARCHIVES,
        "max_combined_unpacked_bytes": MAX_UNPACKED_BYTES,
    },
    "warnings": [
        "This report does not establish compatibility with Pokémon Sunset Arise.",
        "No executable, script or plugin is run.",
        "No encryption, DRM or access control is bypassed.",
        "The inventory does not grant permission to reuse or republish third-party assets.",
        "Only ZIP archives are extracted; other archive formats are listed but not unpacked.",
    ],
}
(REPORTS / "REUNION_DX_COMPATIBILITY.json").write_text(
    json.dumps(compatibility, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)

lines = [
    "# Pokémon Re:Union DX — resource inventory",
    "",
    "## Scan summary",
    "- Files inventoried: **%d**" % len(records),
    "- ZIP archives inspected: **%d**" % archive_count,
    "- Total extracted ZIP data: **%d bytes**" % unpacked_budget[0],
    "",
    "## Resource categories",
]
for category, count in sorted(counts.items()):
    lines.append("- `%s`: %d" % (category, count))
lines += ["", "## Archive inspection"]
if archive_notes:
    for note in archive_notes:
        line = "- `%s` — %s" % (note["archive"], note["status"])
        if note["status"] == "extracted_for_inspection":
            line += " (%d files)" % note.get("files_extracted", 0)
        elif note.get("reason"):
            line += ": " + note["reason"]
        lines.append(line)
else:
    lines.append("- No ZIP archive was found in the downloaded folder.")
lines += [
    "",
    "## Important limits",
    "- Static inventory only: no executable or plugin was launched.",
    "- ZIP extraction is path-traversal protected and capped at 10 GiB combined uncompressed data.",
    "- Non-ZIP formats are listed, not extracted.",
    "- Raw downloads and extracted media are intentionally **not uploaded** as GitHub Actions artifacts because this repository is public.",
    "- Compatibility and reuse rights require separate manual review.",
    "",
    "## Detailed data",
    "- `REUNION_DX_FULL_INVENTORY.csv`",
    "- `REUNION_DX_COMPATIBILITY.json`",
    "- `MEGA_DOWNLOAD_MANIFEST.json`",
]
(REPORTS / "REUNION_DX_RESOURCE_REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("Inventory complete: %d records." % len(records))
