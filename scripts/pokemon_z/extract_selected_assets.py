from pathlib import Path
from zipfile import ZipFile
import json, re, shutil
from PIL import Image

archive = Path("work/pokemon-z/source.zip")
extract_root = Path("work/pokemon-z/extracted")
if not archive.is_file():
    raise SystemExit("Source archive is missing.")
extract_root.mkdir(parents=True, exist_ok=True)

with ZipFile(archive) as zf:
    for info in zf.infolist():
        name = info.filename.replace("\\", "/")
        if name.startswith("/") or re.match(r"^[A-Za-z]:", name):
            raise SystemExit(f"Unsafe archive path: {name}")
        target = (extract_root / name).resolve()
        if extract_root.resolve() not in target.parents and target != extract_root.resolve():
            raise SystemExit(f"Path traversal rejected: {name}")
    zf.extractall(extract_root)

image_exts = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"}
ui_terms = ("ui", "menu", "bag", "craft", "battle", "command", "ball", "shortcut",
            "cursor", "item", "icon", "pocket", "party", "hud", "window", "frame")
world_terms = ("house", "building", "interior", "exterior", "furniture", "decoration",
               "decor", "tree", "rock", "flower", "sign", "bridge", "fence", "cave",
               "dungeon", "world", "map", "environment", "object")
graphics_roots = [p for p in extract_root.rglob("*") if p.is_dir() and p.name.lower() == "graphics"]
if not graphics_roots:
    raise SystemExit("No Graphics directory found in archive.")

dest_roots = {
    "tilesets": Path("assets/pokemon-z/tilesets"),
    "interface": Path("assets/pokemon-z/interface"),
    "items": Path("assets/pokemon-z/items"),
    "battle": Path("assets/pokemon-z/battle"),
    "world": Path("assets/pokemon-z/world"),
}
for p in dest_roots.values():
    p.mkdir(parents=True, exist_ok=True)

manifest, seen = [], set()
for graphics in graphics_roots:
    for file in graphics.rglob("*"):
        if not file.is_file() or file.suffix.lower() not in image_exts:
            continue
        rel = file.relative_to(graphics)
        lowparts = [part.lower() for part in rel.parts]
        lowpath = "/".join(lowparts)
        bucket = None
        if any(part in ("tilesets", "autotiles", "panoramas", "fogs") for part in lowparts):
            bucket = "world"
        elif "characters" in lowparts and any(term in lowpath for term in world_terms):
            bucket = "world"
        elif any(part in ("items", "item", "icons", "icon") for part in lowparts) or (
            "item" in file.stem.lower() and "battle" not in lowpath
        ):
            bucket = "items"
        elif "battle" in lowparts or "battles" in lowparts:
            bucket = "battle"
        elif any(term in lowpath for term in ui_terms):
            bucket = "interface"
        if bucket is None:
            continue
        try:
            with Image.open(file) as im:
                width, height = im.size
                frames = getattr(im, "n_frames", 1)
                fmt, mode = im.format, im.mode
                im.verify()
        except Exception:
            continue
        target = dest_roots[bucket] / Path(*rel.parts)
        key = (bucket, str(rel).lower(), file.stat().st_size)
        if key in seen:
            continue
        seen.add(key)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file, target)
        manifest.append({
            "bucket": bucket,
            "source_path": str(file.relative_to(extract_root)).replace("\\", "/"),
            "project_path": str(target).replace("\\", "/"),
            "size_bytes": file.stat().st_size,
            "width": width, "height": height, "frames": frames, "format": fmt, "mode": mode
        })

if not manifest:
    raise SystemExit("No matching image assets found. Do not commit an empty import.")

manifest.sort(key=lambda x: (x["bucket"], x["source_path"].lower()))
out_dirs = {
    "interface": Path("bibliotheque/03_INTERFACE/pokemon-z"),
    "tilesets": Path("bibliotheque/04_TILESETS/pokemon-z"),
    "items": Path("bibliotheque/06_OBJETS/pokemon-z"),
    "world": Path("bibliotheque/04_TILESETS/pokemon-z/world"),
}
for bucket, folder in out_dirs.items():
    folder.mkdir(parents=True, exist_ok=True)
    subset = [x for x in manifest if x["bucket"] == bucket]
    (folder / "IMPORT_MANIFEST.json").write_text(json.dumps(subset, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (folder / "README.md").write_text(
        "# Pokémon Z — " + bucket.title() + "\n\n"
        "Ressources visuelles extraites de l'archive officielle fournie au workflow. "
        "Les chemins sources, dimensions et formats sont consignés dans IMPORT_MANIFEST.json. "
        "Les scripts, exécutables, musiques et données de jeu ne sont pas importés ici. "
        "Conserver les crédits et conditions communiqués par le créateur.\n",
        encoding="utf-8"
    )
Path("assets/pokemon-z/IMPORT_MANIFEST.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print("Integrated", len(manifest), "validated images.")
for bucket in dest_roots:
    print(bucket, sum(1 for x in manifest if x["bucket"] == bucket))
