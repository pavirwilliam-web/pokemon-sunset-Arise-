#!/usr/bin/env python3
"""Stage approved Re:Union DX raster assets only; never copy code or audio."""
import hashlib, json, shutil
from pathlib import Path
from PIL import Image

REPORT = Path("work/reunion-dx/reports/RESOURCE_CLASSIFICATION.json")
SOURCE = Path("work/reunion-dx/extracted/archive_001")
DEST = Path("assets/reunion-dx/staging")
ALLOWED = {"01_POKEMON", "02_PERSONNAGES_PNJ", "03_OBJETS", "04_ENVIRONNEMENT_TILESETS", "06_INTERFACE", "07_COMBATS_EFFETS"}
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"}
MAX_FILE = 50 * 1024 * 1024
MAX_TOTAL = 320 * 1024 * 1024

def main():
    data = json.loads(REPORT.read_text(encoding="utf-8"))
    staged, skipped, total = [], [], 0
    for row in data["files"]:
        if row.get("category") not in ALLOWED or row.get("source_area") != "zip_extracted":
            continue
        prefix = "zip_extracted/archive_001/"
        source_path = row["source_path"]
        if not source_path.startswith(prefix):
            continue
        rel = source_path[len(prefix):]
        src = SOURCE / rel
        if src.suffix.lower() not in IMAGE_EXT or not src.is_file():
            continue
        size = src.stat().st_size
        if size > MAX_FILE:
            skipped.append({"path": rel, "reason": "file_over_50MiB", "size": size})
            continue
        try:
            with Image.open(src) as im:
                im.verify()
        except Exception as exc:
            skipped.append({"path": rel, "reason": "invalid_or_unsupported_image", "detail": str(exc)[:160]})
            continue
        digest = hashlib.sha256(src.read_bytes()).hexdigest()
        target = DEST / row["category"] / rel
        if target.exists():
            skipped.append({"path": rel, "reason": "destination_already_exists"})
            continue
        if total + size > MAX_TOTAL:
            raise SystemExit(f"Safety stop: staging would exceed {MAX_TOTAL} bytes; nothing committed.")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, target)
        staged.append({"path": target.as_posix(), "source": rel, "category": row["category"], "size_bytes": size, "sha256": digest})
        total += size
    DEST.mkdir(parents=True, exist_ok=True)
    manifest = {
        "source": "Pokémon Re:Union DX archive supplied by project owner",
        "authorization": "Owner confirms permission to republish selected original resources in this public repository.",
        "scope": "Validated raster images only; no audio, scripts, plugins, executables, game data, or fonts.",
        "staged_files": len(staged), "staged_bytes": total, "skipped_files": len(skipped),
        "files": staged, "skipped": skipped,
    }
    (DEST / "IMPORT_MANIFEST.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (DEST / "README.md").write_text(
        "# Re:Union DX — staged raster assets\n\n"
        "Selected original raster images staged for compatibility review. These are not yet approved for direct engine use.\n\n"
        "The import includes validated PNG/JPEG/GIF/BMP/WebP files from Pokémon, characters/NPCs, items, environment/tilesets, interface, and battle/effects categories.\n\n"
        "Audio, scripts, plugins, executables, game data, maps/data files, and fonts are excluded. Source paths and SHA-256 hashes are recorded in IMPORT_MANIFEST.json.\n\n"
        "Credits and reuse conditions: Re:Union DX and the original contributors; use under the permission reported by the project owner. Preserve any source-specific notices when individual assets are integrated.\n",
        encoding="utf-8")
    print(f"Staged {len(staged)} images ({total} bytes); skipped {len(skipped)}.")
if __name__ == "__main__":
    main()
