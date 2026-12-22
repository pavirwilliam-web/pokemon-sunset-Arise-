#!/usr/bin/env python3
"""Promote owner-approved Re:Union raster assets into the runtime asset library.

The source archive is not executed. Files are moved from staging while preserving
their original Graphics/... paths. Re:Union UI is deliberately excluded because
Pokémon Z is the chosen UI source for Sunset Arise.
"""
from __future__ import annotations
import hashlib, json, shutil
from pathlib import Path

STAGING = Path("assets/reunion-dx/staging")
LIBRARY = Path("assets/reunion-dx/library")
MANIFEST = STAGING / "IMPORT_MANIFEST.json"
EXCLUDED_PREFIXES = (
    "Graphics/UI/",
    "Graphics/Pictures/VPM/",
    "Graphics/EBDX/Pictures/UI/",
)
EXCLUDED_CATEGORIES = {"06_INTERFACE"}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> None:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    imported, excluded, skipped = [], [], []
    for row in data.get("files", []):
        source_rel = row.get("source", "")
        staged_path = Path(row.get("path", ""))
        if row.get("category") in EXCLUDED_CATEGORIES or source_rel.startswith(EXCLUDED_PREFIXES):
            excluded.append({"source": source_rel, "reason": "Pokémon Z is the selected UI source"})
            continue
        if not staged_path.is_file():
            skipped.append({"source": source_rel, "reason": "staged file missing"})
            continue
        target = LIBRARY / source_rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if target.exists():
            old_hash = sha256(target)
            new_hash = sha256(staged_path)
            if old_hash == new_hash:
                staged_path.unlink()
                imported.append({"path": target.as_posix(), "source": source_rel,
                                 "sha256": new_hash, "status": "already_present_identical"})
                continue
            target = LIBRARY / "source_path_collisions" / source_rel
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.exists():
                skipped.append({"source": source_rel, "reason": "collision destination already exists"})
                continue
        digest = sha256(staged_path)
        shutil.move(str(staged_path), str(target))
        imported.append({"path": target.as_posix(), "source": source_rel,
                         "size_bytes": target.stat().st_size, "sha256": digest,
                         "status": "imported"})
    out = {
        "source": data.get("source"),
        "authorization": data.get("authorization"),
        "import_status": "promoted_to_game_asset_library",
        "policy": "Original source paths preserved. Re:Union UI excluded; Pokémon Z remains the selected UI source.",
        "imported_files": len(imported),
        "excluded_ui_files": len(excluded),
        "skipped_files": len(skipped),
        "files": imported,
        "excluded": excluded,
        "skipped": skipped,
    }
    LIBRARY.mkdir(parents=True, exist_ok=True)
    (LIBRARY / "IMPORT_MANIFEST.json").write_text(
        json.dumps(out, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (LIBRARY / "README.md").write_text(
        "# Re:Union DX — imported game asset library\n\n"
        "Owner-approved visual resources promoted from staging. Original Graphics/... paths are preserved. "
        "The Re:Union interface is intentionally excluded; Pokémon Z is the selected UI source.\n\n"
        "The import manifest records original paths, SHA-256 hashes, and import status. "
        "No scripts, plugins, executables, audio, or proprietary runtime files are imported by this workflow.\n",
        encoding="utf-8")
    # Remove now-empty staging folders; keep its README as a pointer.
    for p in sorted(STAGING.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if p.is_dir():
            try: p.rmdir()
            except OSError: pass
    print(f"Imported {len(imported)} visual assets; excluded {len(excluded)} UI assets; skipped {len(skipped)}.")
    print(f"Library manifest: {LIBRARY / 'IMPORT_MANIFEST.json'}")

if __name__ == "__main__":
    main()
