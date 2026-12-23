from pathlib import Path
from zipfile import ZipFile
import json

archive = Path("work/pokemon-z/source.zip")
out = Path("work/pokemon-z/craft-audit")
out.mkdir(parents=True, exist_ok=True)
if not archive.is_file():
    raise SystemExit("Pokémon Z source archive is missing.")

wanted = {
    "scripts.rxdata": None,
    "items.txt": None,
    "berryplants.txt": None,
}
with ZipFile(archive) as zf:
    matches = {}
    for info in zf.infolist():
        if info.is_dir():
            continue
        normalized = info.filename.replace("\\", "/")
        base = normalized.rsplit("/", 1)[-1].lower()
        if base in wanted and base not in matches:
            matches[base] = info
    missing = sorted(set(wanted) - set(matches))
    if missing:
        raise SystemExit("Required craft-audit source files missing: " + ", ".join(missing))
    manifest = []
    for base, info in matches.items():
        target_name = "Scripts.rxdata" if base == "scripts.rxdata" else base
        target = out / target_name
        data = zf.read(info)
        target.write_bytes(data)
        manifest.append({
            "archive_path": info.filename,
            "temporary_path": str(target),
            "size_bytes": len(data)
        })

(out / "EXTRACTION_MANIFEST.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8"
)
print("Prepared temporary craft audit inputs:", ", ".join(x["archive_path"] for x in manifest))
