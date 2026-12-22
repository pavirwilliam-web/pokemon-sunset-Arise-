from pathlib import Path
from zipfile import ZipFile
import hashlib
import json
import shutil

EXTRACT_ROOT = Path("work/pokemon-z/extracted")
DEST_ROOT = Path("assets/pokemon-z/source-data")
LIBRARY_ROOT = Path("bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data")
ALLOWED_TOP_LEVEL = {"data", "pbs"}
ALLOWED_EXTENSIONS = {
    ".rxdata", ".dat", ".txt", ".json", ".csv", ".ini", ".yaml", ".yml",
    ".xml", ".list", ".ebdx"
}
MAX_FILE_BYTES = 25 * 1024 * 1024
MAX_TOTAL_BYTES = 300 * 1024 * 1024
MAX_FILES = 20000

def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

if not EXTRACT_ROOT.is_dir():
    raise SystemExit("Pokémon Z extracted archive directory is missing.")

candidates = []
for path in EXTRACT_ROOT.rglob("*"):
    if not path.is_file():
        continue
    rel = path.relative_to(EXTRACT_ROOT)
    parts = rel.parts
    if not parts:
        continue
    # The archive nests the game under a folder such as "Pokemon Z v2.19".
    # Locate only Data/ or PBS/ folders; ignore anything inside Plugins/.
    lower_parts = [part.lower() for part in parts]
    if any(part in {"plugin", "plugins"} for part in lower_parts[:-1]):
        continue
    data_index = next(
        (i for i, part in enumerate(lower_parts[:-1]) if part in ALLOWED_TOP_LEVEL),
        None
    )
    if data_index is None:
        continue
    if path.name.lower() == "scripts.rxdata":
        continue
    if path.suffix.lower() not in ALLOWED_EXTENSIONS:
        continue
    size = path.stat().st_size
    if size == 0 or size > MAX_FILE_BYTES:
        continue
    source_rel = Path(*parts[data_index:])
    candidates.append((path, source_rel, size))

candidates.sort(key=lambda item: str(item[1]).lower())
if len(candidates) > MAX_FILES:
    raise SystemExit(f"Refusing to import {len(candidates)} data files (limit {MAX_FILES}).")
total = sum(size for _, _, size in candidates)
if total > MAX_TOTAL_BYTES:
    raise SystemExit(f"Refusing to import {total} bytes of data (limit {MAX_TOTAL_BYTES}).")

if not candidates:
    raise SystemExit("No eligible PBS/Data source files were found in the Pokémon Z archive.")

DEST_ROOT.mkdir(parents=True, exist_ok=True)
LIBRARY_ROOT.mkdir(parents=True, exist_ok=True)
manifest = []
for source, rel, size in candidates:
    target = DEST_ROOT / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    library_target = LIBRARY_ROOT / rel
    library_target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, library_target)
    manifest.append({
        "source_archive_path": str(rel).replace("\\", "/"),
        "project_path": str(target).replace("\\", "/"),
        "library_path": str(library_target).replace("\\", "/"),
        "size_bytes": size,
        "sha256": sha256(target),
        "extension": target.suffix.lower()
    })

payload = {
    "source": "Pokémon Z v2.19.0 archive downloaded by the repository workflow",
    "scope": "PBS and Data files only; raw data preserved unchanged",
    "scripts_rxdata_imported": False,
    "executables_plugins_audio_imported": False,
    "file_count": len(manifest),
    "total_bytes": total,
    "files": manifest
}
for root in (DEST_ROOT, LIBRARY_ROOT):
    (root / "SOURCE_DATA_MANIFEST.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8"
    )
    (root / "README.md").write_text(
        "# Pokémon Z — données source\n\n"
        "Fichiers PBS/Data copiés sans modification depuis l'archive Pokémon Z v2.19.0. "
        "Les chemins, tailles et empreintes SHA-256 sont consignés dans "
        "SOURCE_DATA_MANIFEST.json. Les fichiers binaires RXDATA/DAT sont conservés "
        "comme données brutes et ne sont ni exécutés ni désérialisés ici. "
        "Scripts.rxdata, plugins, exécutables et fichiers audio sont exclus de cet import.\n",
        encoding="utf-8"
    )
print(f"Imported {len(manifest)} PBS/Data files ({total} bytes).")
