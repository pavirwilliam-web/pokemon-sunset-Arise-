#!/usr/bin/env python3
"""Create human-review contact sheets and metadata for the 56 recovered Gen 9 battle GIFs."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import csv
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "assets/pokemon/showdown"
OUT = ROOT / "artifacts/gen9-visual-audit"
SPECIES = [990, 991, 992, 993, 994, 995, 1006, 1008, 1010, 1017, 1022, 1023, 1024, 1025]
VARIANTS = {
    "front_normal": (lambda n: SOURCE / f"{n}.gif", "Front normal"),
    "back_normal": (lambda n: SOURCE / "back" / f"{n}.gif", "Back normal"),
    "front_shiny": (lambda n: SOURCE / "shiny" / f"{n}.gif", "Front shiny"),
    "back_shiny": (lambda n: SOURCE / "back" / "shiny" / f"{n}.gif", "Back shiny"),
}
CELL_W, CELL_H = 150, 150
LABEL_H, GAP = 30, 12
COLS = 2
ROWS = (len(SPECIES) + COLS - 1) // COLS
FONT = ImageFont.load_default()

def sample_indices(count):
    if count <= 1:
        return [0, 0, 0]
    return [0, (count - 1) // 2, count - 1]

def checkerboard(size):
    tile = Image.new("RGBA", size, (238, 238, 238, 255))
    d = ImageDraw.Draw(tile)
    step = 12
    for y in range(0, size[1], step):
        for x in range(0, size[0], step):
            if (x // step + y // step) % 2:
                d.rectangle((x, y, x + step - 1, y + step - 1), fill=(205, 205, 205, 255))
    return tile

OUT.mkdir(parents=True, exist_ok=True)
rows = []
missing = []
for key, (path_fn, title) in VARIANTS.items():
    sheet_w = COLS * (CELL_W * 3 + GAP * 2 + 24) + GAP
    sheet_h = ROWS * (CELL_H + LABEL_H + GAP) + GAP + 34
    sheet = Image.new("RGB", (sheet_w, sheet_h), "white")
    draw = ImageDraw.Draw(sheet)
    draw.text((GAP, 8), f"{title} — 3 frames (début / milieu / fin)", fill="black", font=FONT)
    for idx, dex in enumerate(SPECIES):
        path = path_fn(dex)
        col, row = idx % COLS, idx // COLS
        x0 = GAP + col * (CELL_W * 3 + GAP * 2 + 24)
        y0 = 34 + GAP + row * (CELL_H + LABEL_H + GAP)
        draw.text((x0, y0), f"National Dex {dex}", fill="black", font=FONT)
        if not path.is_file():
            missing.append(str(path.relative_to(ROOT)))
            draw.text((x0, y0 + LABEL_H), "FICHIER MANQUANT", fill="red", font=FONT)
            continue
        try:
            with Image.open(path) as gif:
                count = getattr(gif, "n_frames", 1)
                width, height = gif.size
                mode = gif.mode
                duration = 0
                for frame_index in range(count):
                    gif.seek(frame_index)
                    duration += int(gif.info.get("duration", 0) or 0)
                frames = []
                for frame_no in sample_indices(count):
                    gif.seek(frame_no)
                    frame = gif.convert("RGBA")
                    frame.thumbnail((CELL_W - 8, CELL_H - 8), Image.Resampling.NEAREST)
                    canvas = checkerboard((CELL_W, CELL_H))
                    px = (CELL_W - frame.width) // 2
                    py = (CELL_H - frame.height) // 2
                    canvas.alpha_composite(frame, (px, py))
                    frames.append(canvas.convert("RGB"))
                for j, frame in enumerate(frames):
                    xx = x0 + j * (CELL_W + GAP)
                    yy = y0 + LABEL_H
                    sheet.paste(frame, (xx, yy))
                    draw.rectangle((xx, yy, xx + CELL_W - 1, yy + CELL_H - 1), outline=(100, 100, 100))
                rows.append({
                    "dex": dex, "variant": key, "path": str(path.relative_to(ROOT)),
                    "frames": count, "width": width, "height": height, "mode": mode,
                    "duration_ms_total": duration, "bytes": path.stat().st_size, "status": "readable"
                })
        except Exception as exc:
            rows.append({"dex": dex, "variant": key, "path": str(path.relative_to(ROOT)),
                         "status": f"error: {exc}"})
            draw.text((x0, y0 + LABEL_H), f"ERREUR: {exc}", fill="red", font=FONT)
    sheet.save(OUT / f"{key}.png", optimize=True)

with (OUT / "metadata.csv").open("w", newline="", encoding="utf-8") as f:
    fields = sorted({k for row in rows for k in row})
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)

summary = {
    "expected_files": len(SPECIES) * len(VARIANTS),
    "readable_files": sum(1 for r in rows if r.get("status") == "readable"),
    "missing_files": missing,
    "metadata_rows": len(rows),
    "visual_style_certified": False,
    "note": "Les planches facilitent un contrôle humain. La conformité pixel art 5G ne peut pas être certifiée automatiquement."
}
(OUT / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
with (OUT / "README.txt").open("w", encoding="utf-8") as f:
    f.write("AUDIT VISUEL GEN 9 — 56 GIF CANDIDATS\n\n")
    f.write("Ouvrir les quatre planches PNG. Chaque espèce affiche trois images : début, milieu et fin de l'animation.\n")
    f.write("Le damier indique la transparence. metadata.csv donne dimensions, nombre d'images et poids.\n")
    f.write("Cet audit ne certifie pas automatiquement le style 5G : une vérification visuelle humaine reste obligatoire.\n")
    f.write(f"\nFichiers attendus : {summary['expected_files']}\nFichiers lisibles : {summary['readable_files']}\n")
    f.write(f"Fichiers manquants : {len(missing)}\n")
if missing or len(rows) != summary["expected_files"] or summary["readable_files"] != summary["expected_files"]:
    raise SystemExit("Audit incomplet : vérifier summary.json et metadata.csv.")
print(json.dumps(summary, ensure_ascii=False, indent=2))
