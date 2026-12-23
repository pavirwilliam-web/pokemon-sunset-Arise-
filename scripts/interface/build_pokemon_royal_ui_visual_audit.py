#!/usr/bin/env python3
"""Build contact sheets for Pokémon Royal graphics and font specimens."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import csv
import hashlib
import json
import math

ROOT = Path("assets/ui/pokemon-royal/extracted-staging")
MANIFEST = ROOT / "POKEMON_ROYAL_INTERFACE_MANIFEST.json"
OUT = Path("artifacts/pokemon-royal-ui-visual-audit")
CELL_W, CELL_H, COLS, PER_SHEET = 260, 220, 4, 28
BG = (36, 40, 48)
CHECK_A, CHECK_B = (70, 74, 82), (92, 96, 104)
SPECIMEN = "Pokémon Sunset Arise — Éé Àà Çç 0123456789"

def font(size=12):
    try:
        return ImageFont.truetype("DejaVuSans.ttf", size)
    except OSError:
        return ImageFont.load_default()

def checker(w, h):
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    step = 12
    for y in range(0, h, step):
        for x in range(0, w, step):
            color = CHECK_A if (x // step + y // step) % 2 == 0 else CHECK_B
            d.rectangle((x, y, x + step - 1, y + step - 1), fill=color)
    return im

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

data = json.loads(MANIFEST.read_text(encoding="utf-8"))
OUT.mkdir(parents=True, exist_ok=True)
rows = []
summary = {"source_manifest": str(MANIFEST), "families": {}}

# Include every extracted graphics family, including the already-excluded
# title/combat examples, so the visual audit can verify the separation.
families = [
    ("Graphics/Windowskins", "windowskins"),
    ("Graphics/Transitions", "transitions"),
    ("Graphics/Pictures", "pictures"),
    ("Graphics/Icons", "icons"),
    ("Graphics/Animations", "animations"),
]
for family, slug in families:
    entries = [item for item in data["files"] if item["family"] == family]
    summary["families"][family] = {"count": len(entries), "sheets": []}
    for page in range(math.ceil(len(entries) / PER_SHEET)):
        subset = entries[page * PER_SHEET:(page + 1) * PER_SHEET]
        row_count = math.ceil(len(subset) / COLS)
        sheet = Image.new("RGB", (COLS * CELL_W, row_count * CELL_H), BG)
        draw = ImageDraw.Draw(sheet)
        for idx, item in enumerate(subset):
            path = Path(item["staged_path"])
            if not path.is_file():
                rows.append({
                    "family": family, "source_path": item["source_path"],
                    "status": "MISSING", "sha256_expected": item["sha256"],
                })
                continue
            raw = path.read_bytes()
            actual_hash = hashlib.sha256(raw).hexdigest()
            with Image.open(path) as source_image:
                source_image.load()
                width, height = source_image.size
                thumb = source_image.convert("RGBA")
            thumb.thumbnail((CELL_W - 20, CELL_H - 58), Image.Resampling.NEAREST)
            x, y = (idx % COLS) * CELL_W, (idx // COLS) * CELL_H
            cell = checker(CELL_W - 16, CELL_H - 54)
            px, py = (cell.width - thumb.width) // 2, (cell.height - thumb.height) // 2
            cell.paste(thumb, (px, py), thumb)
            sheet.paste(cell, (x + 8, y + 8))
            label = item["source_path"].split("/")[-1]
            draw.text((x + 8, y + CELL_H - 43), label[:37], font=font(11), fill=(255, 255, 255))
            draw.text((x + 8, y + CELL_H - 26), f"{width}x{height} | {len(raw)} B", font=font(10), fill=(225, 225, 225))
            status = "OK" if actual_hash == item["sha256"] and len(raw) == item["size"] else "HASH_OR_SIZE_MISMATCH"
            draw.text((x + 8, y + CELL_H - 12), status, font=font(9),
                      fill=(120, 255, 150) if status == "OK" else (255, 110, 110))
            rows.append({
                "family": family, "source_path": item["source_path"], "status": status,
                "width": width, "height": height, "bytes": len(raw),
                "sha256_actual": actual_hash, "sha256_expected": item["sha256"],
            })
        outpath = OUT / f"{slug}_{page + 1:02d}.jpg"
        sheet.save(outpath, quality=92)
        summary["families"][family]["sheets"].append(str(outpath))

# Font specimen sheet: each font is rendered with French accents and digits.
font_entries = [item for item in data["files"] if item["family"] == "Fonts"]
summary["families"]["Fonts"] = {"count": len(font_entries), "sheets": []}
font_cols, font_cell_h = 2, 150
font_rows = math.ceil(len(font_entries) / font_cols)
font_sheet = Image.new("RGB", (font_cols * 900, max(1, font_rows) * font_cell_h), BG)
font_draw = ImageDraw.Draw(font_sheet)
for idx, item in enumerate(font_entries):
    path = Path(item["staged_path"])
    if not path.is_file():
        rows.append({"family": "Fonts", "source_path": item["source_path"],
                     "status": "MISSING", "sha256_expected": item["sha256"]})
        continue
    raw = path.read_bytes()
    actual_hash = hashlib.sha256(raw).hexdigest()
    try:
        sample_font = ImageFont.truetype(str(path), 26)
        font_status = "LOAD_OK"
    except Exception as exc:
        sample_font = font(20)
        font_status = f"FONT_LOAD_ERROR: {type(exc).__name__}"
    x, y = (idx % font_cols) * 900, (idx // font_cols) * font_cell_h
    font_draw.text((x + 18, y + 14), item["source_path"].split("/")[-1][:70],
                   font=font(16), fill=(255, 255, 255))
    font_draw.text((x + 18, y + 55), SPECIMEN, font=sample_font, fill=(245, 245, 245))
    hash_status = "OK" if actual_hash == item["sha256"] and len(raw) == item["size"] else "HASH_OR_SIZE_MISMATCH"
    font_draw.text((x + 18, y + 122), f"{font_status} | {hash_status}",
                   font=font(11), fill=(120, 255, 150) if hash_status == "OK" and font_status == "LOAD_OK" else (255, 170, 110))
    rows.append({
        "family": "Fonts", "source_path": item["source_path"],
        "status": hash_status if font_status == "LOAD_OK" else font_status,
        "bytes": len(raw), "sha256_actual": actual_hash,
        "sha256_expected": item["sha256"],
    })
font_path = OUT / "fonts_specimens.jpg"
font_sheet.save(font_path, quality=92)
summary["families"]["Fonts"]["sheets"].append(str(font_path))

with (OUT / "file-audit.csv").open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=sorted({key for row in rows for key in row}))
    writer.writeheader()
    writer.writerows(rows)
summary["files_checked"] = len(rows)
summary["hash_or_size_mismatch"] = sum(
    row["status"] not in {"OK"} for row in rows
)
(OUT / "summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
(OUT / "README.txt").write_text(
    "Contact sheets for visual inspection. Transparency is shown on a checkerboard. "
    "Source files are not modified. The animation sheets include all extracted animations, "
    "including the small number separately excluded from the active UI candidate set. "
    "The font sheet renders a French-accent specimen. file-audit.csv records dimensions, "
    "sizes and SHA-256 verification.\n",
    encoding="utf-8",
)
print(json.dumps(summary, indent=2))
if summary["hash_or_size_mismatch"]:
    raise SystemExit("One or more files are missing, unreadable or do not match the extraction manifest.")
