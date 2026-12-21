from __future__ import annotations

import hashlib
import json
from pathlib import Path

from PIL import Image, ImageOps, ImageDraw

ROOT = Path("work/reunion-dx/extracted")
OUT = Path("work/reunion-dx/reports/private-visual-inspection")
OUT.mkdir(parents=True, exist_ok=True)

# Narrow whitelist: only the candidates worth visually checking first.
CANDIDATES = [
    "Graphics/Characters/Mega_Rayquaza_Idle_OW.png",
    "Graphics/Characters/Mega_Rayquaza_Roaring_OW.png",
    "Graphics/Characters/mega blastoise.png",
    "Graphics/EBDX/Pictures/UI/megaButton.png",
    "Graphics/EBDX/Pictures/UI/megaButton_en.png",
    "Graphics/EBDX/Pictures/UI/symMega.png",
    "Graphics/EBDX/Pictures/mega_sym.png",
    "Graphics/UI/Battle/cursor_mega.png",
    "Graphics/UI/Battle/icon_mega.png",
    "Graphics/EBDX/Animations/Moves/ebMega001.png",
    "Graphics/EBDX/Animations/Moves/ebMega002.png",
    "Graphics/EBDX/Animations/Moves/ebMega003.png",
    "Graphics/EBDX/Animations/Moves/ebMega004.png",
    "Graphics/EBDX/Animations/Moves/ebMega005.png",
    "Graphics/EBDX/Animations/Moves/ebMega006.png",
    "Graphics/EBDX/Animations/Moves/ebMega007.png",
    "Graphics/EBDX/Animations/Moves/ebMegaBg.png",
    "Graphics/EBDX/Pictures/Evolution/evobg.png",
    "Graphics/EBDX/Pictures/Evolution/line.png",
    "Graphics/EBDX/Pictures/Evolution/overlay.png",
    "Graphics/EBDX/Pictures/Evolution/ray.png",
    "Graphics/EBDX/Pictures/Evolution/shine1.png",
    "Graphics/EBDX/Pictures/Evolution/shine2.png",
    "Graphics/EBDX/Pictures/Evolution/shine3.png",
    "Graphics/EBDX/Pictures/Evolution/shine4.png",
    "Graphics/EBDX/Pictures/Evolution/shine5.png",
]

# Locate extracted archive roots without assuming a fixed archive number.
roots = sorted(p for p in ROOT.glob("archive_*") if p.is_dir())
if not roots:
    raise SystemExit("No extracted archive found. Run analyze_resources.py first.")

records = []
tiles = []
for relative in CANDIDATES:
    matches = [root / relative for root in roots if (root / relative).is_file()]
    if not matches:
        records.append({"path": relative, "status": "missing"})
        continue
    source = matches[0]
    raw = source.read_bytes()
    try:
        with Image.open(source) as image:
            image.load()
            has_alpha = "A" in image.getbands() or "transparency" in image.info
            record = {
                "path": relative,
                "status": "inspected",
                "size_bytes": len(raw),
                "sha256": hashlib.sha256(raw).hexdigest(),
                "width_px": image.width,
                "height_px": image.height,
                "mode": image.mode,
                "format": image.format,
                "has_transparency": bool(has_alpha),
                "frames": getattr(image, "n_frames", 1),
                "frame_duration_ms": image.info.get("duration"),
            }
            thumb = image.convert("RGBA")
            thumb.thumbnail((360, 220), Image.Resampling.NEAREST)
            canvas = Image.new("RGBA", (400, 270), (235, 235, 235, 255))
            x = (400 - thumb.width) // 2
            y = 8 + (220 - thumb.height) // 2
            canvas.alpha_composite(thumb, (x, y))
            draw = ImageDraw.Draw(canvas)
            draw.text((8, 234), relative[-52:], fill=(20, 20, 20, 255))
            draw.text((8, 250), f"{image.width}x{image.height} | frames={record['frames']} | alpha={has_alpha}", fill=(20, 20, 20, 255))
            tiles.append(canvas.convert("RGB"))
            records.append(record)
    except Exception as exc:
        records.append({"path": relative, "status": "image_decode_error", "error": str(exc)})

(OUT / "VISUAL_CANDIDATES_METADATA.json").write_text(
    json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
)

if tiles:
    columns = 3
    rows = (len(tiles) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * 400, rows * 270), (210, 210, 210))
    for index, tile in enumerate(tiles):
        sheet.paste(tile, ((index % columns) * 400, (index // columns) * 270))
    sheet.save(OUT / "VISUAL_CANDIDATES_CONTACT_SHEET.jpg", quality=92)

print(f"Inspected {sum(r.get('status') == 'inspected' for r in records)} / {len(CANDIDATES)} candidate files.")
print(f"Private inspection output: {OUT}")
print("Do not commit or publish the source images, thumbnails, or contact sheet without explicit redistribution permission.")
