#!/usr/bin/env python3
"""Import the ten owner-provided Mega GIFs after upload to incoming/mega-gifs/."""
from __future__ import annotations
import hashlib, json, shutil
from pathlib import Path
from PIL import Image

SOURCE = Path("incoming/mega-gifs")
DEST = Path("assets/pokemon/battle/mega/animated")
OUT = Path("bibliotheque/01_POKEMON/MEGA_COUVERTURE")
EXPECTED = {
    "IMG_1964(1).gif": (90, 73, 17),
    "IMG_1963(1).gif": (88, 80, 64),
    "IMG_1965.gif": (87, 73, 10),
    "IMG_1962(1).gif": (90, 73, 17),
    "IMG_1961(1).gif": (88, 80, 64),
    "IMG_1960(1).gif": (92, 94, 6),
    "IMG_1957(1).gif": (72, 87, 22),
    "IMG_1958(1).gif": (92, 94, 6),
    "IMG_1959(1).gif": (72, 87, 22),
    "IMG_1956(1).gif": (87, 71, 9),
}

def digest(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> None:
    names = list(EXPECTED)
    missing = [name for i, name in enumerate(names, start=1)
               if not (SOURCE / name).is_file()
               and not (DEST / f"mega_sprite_{i:02d}.gif").is_file()]
    if missing:
        print("Waiting for the complete owner-provided GIF set; still missing: " + ", ".join(missing))
        return
    DEST.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for index, (name, expected) in enumerate(EXPECTED.items(), start=1):
        src = SOURCE / name
        target = DEST / f"mega_sprite_{index:02d}.gif"
        if src.is_file():
            with Image.open(src) as im:
                actual = (im.size[0], im.size[1], getattr(im, "n_frames", 1))
                if im.format != "GIF" or actual != expected:
                    raise SystemExit(f"Unexpected GIF metadata for {name}: format={im.format}, size/frames={actual}, expected={expected}")
            source_hash = digest(src)
            if target.exists():
                if digest(target) != source_hash:
                    raise SystemExit(f"Refusing to overwrite a different existing GIF: {target}")
                src.unlink()
                status = "already_present_identical"
            else:
                shutil.move(str(src), str(target))
                status = "imported"
        else:
            with Image.open(target) as im:
                actual = (im.size[0], im.size[1], getattr(im, "n_frames", 1))
                if im.format != "GIF" or actual != expected:
                    raise SystemExit(f"Existing target failed validation: {target}")
            source_hash = digest(target)
            status = "already_imported"
        rows.append({
            "order": index, "source_filename": name,
            "destination": target.as_posix(), "width": expected[0],
            "height": expected[1], "frames": expected[2],
            "sha256": source_hash, "status": status,
            "identity": "unidentified; do not infer a Pokémon species from order",
        })
    manifest = {
        "source": "owner-provided conversation uploads",
        "imported_gifs": len(rows),
        "files": rows,
        "notes": [
            "Original GIF animation is preserved without conversion.",
            "The exact Pokémon/form identity of each GIF remains unconfirmed.",
            "Do not associate GIFs with species until visual identification is completed.",
            "Battle sprites and Mega transformation effects remain separate resource types.",
        ],
    }
    (OUT / "IMPORT_GIFS_MEGA_MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    report = [
        "# Import des GIF Méga fournis par le propriétaire", "",
        f"- GIF importés et validés : **{len(rows)}/10**",
        "- Les fichiers originaux sont conservés en GIF animé, sans conversion.",
        "- Leur identité Pokémon/formes reste à confirmer ; aucun nom d'espèce n'est déduit de l'ordre des fichiers.",
        "- Les sprites de combat et les animations de transformation sont suivis séparément.", "",
    ]
    report.extend(f"- mega_sprite_{r['order']:02d}.gif — {r['width']}×{r['height']}, {r['frames']} frames — SHA-256 {r['sha256']}" for r in rows)
    (OUT / "IMPORT_GIFS_MEGA_REPORT.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Imported and validated {len(rows)} owner-provided Mega GIFs.")

if __name__ == "__main__":
    main()
