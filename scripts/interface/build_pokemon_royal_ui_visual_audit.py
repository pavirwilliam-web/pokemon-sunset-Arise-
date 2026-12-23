#!/usr/bin/env python3
"""Build contact sheets for the staged Pokémon Royal Windowskins and Transitions."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import csv, hashlib, json, math

ROOT = Path("assets/ui/pokemon-royal/extracted-staging")
MANIFEST = ROOT / "POKEMON_ROYAL_INTERFACE_MANIFEST.json"
OUT = Path("artifacts/pokemon-royal-ui-visual-audit")
CELL_W, CELL_H, COLS, PER_SHEET = 260, 220, 4, 28
BG = (36, 40, 48)
CHECK_A, CHECK_B = (70, 74, 82), (92, 96, 104)

def font(size=12):
    try: return ImageFont.truetype("DejaVuSans.ttf", size)
    except OSError: return ImageFont.load_default()

def checker(w, h):
    im = Image.new("RGB", (w, h), BG)
    d = ImageDraw.Draw(im)
    step = 12
    for y in range(0, h, step):
        for x in range(0, w, step):
            if (x//step + y//step) % 2 == 0:
                d.rectangle((x,y,x+step-1,y+step-1), fill=CHECK_A)
            else:
                d.rectangle((x,y,x+step-1,y+step-1), fill=CHECK_B)
    return im

data = json.loads(MANIFEST.read_text(encoding="utf-8"))
OUT.mkdir(parents=True, exist_ok=True)
rows = []
summary = {"source_manifest": str(MANIFEST), "families": {}}
for family, slug in [
    ("Graphics/Windowskins","windowskins"),
    ("Graphics/Transitions","transitions"),
    ("Graphics/Pictures","pictures"),
    ("Graphics/Icons","icons"),
]:
    entries = [f for f in data["files"] if f["family"] == family]
    summary["families"][family] = {"count": len(entries), "sheets": []}
    for page in range(math.ceil(len(entries)/PER_SHEET)):
        subset = entries[page*PER_SHEET:(page+1)*PER_SHEET]
        rows_count = math.ceil(len(subset)/COLS)
        sheet = Image.new("RGB",(COLS*CELL_W, rows_count*CELL_H), BG)
        draw = ImageDraw.Draw(sheet)
        for idx, item in enumerate(subset):
            p = Path(item["staged_path"])
            if not p.is_file():
                rows.append({"family":family,"source_path":item["source_path"],"status":"MISSING","sha256_expected":item["sha256"]})
                continue
            raw = p.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            im = Image.open(p)
            im.load()
            width,height = im.size
            thumb = im.convert("RGBA")
            thumb.thumbnail((CELL_W-20,CELL_H-58),Image.Resampling.NEAREST)
            x=(idx%COLS)*CELL_W
            y=(idx//COLS)*CELL_H
            cell=checker(CELL_W-16,CELL_H-54)
            px=(cell.width-thumb.width)//2
            py=(cell.height-thumb.height)//2
            cell.paste(thumb,(px,py),thumb)
            sheet.paste(cell,(x+8,y+8))
            label=item["source_path"].split("/")[-1]
            draw.text((x+8,y+CELL_H-43),label[:37],font=font(11),fill=(255,255,255))
            draw.text((x+8,y+CELL_H-26),f"{width}x{height} | {len(raw)} B",font=font(10),fill=(225,225,225))
            status="OK" if digest==item["sha256"] and len(raw)==item["size"] else "HASH_OR_SIZE_MISMATCH"
            draw.text((x+8,y+CELL_H-12),status,font=font(9),fill=(120,255,150) if status=="OK" else (255,110,110))
            rows.append({"family":family,"source_path":item["source_path"],"status":status,"width":width,"height":height,"bytes":len(raw),"sha256_actual":digest,"sha256_expected":item["sha256"]})
        outpath=OUT/f"{slug}_{page+1:02d}.jpg"
        sheet.save(outpath,quality=92)
        summary["families"][family]["sheets"].append(str(outpath))
with (OUT/"file-audit.csv").open("w",newline="",encoding="utf-8") as f:
    writer=csv.DictWriter(f,fieldnames=sorted({k for row in rows for k in row}))
    writer.writeheader(); writer.writerows(rows)
summary["files_checked"]=len(rows)
summary["hash_or_size_mismatch"]=sum(r["status"]!="OK" for r in rows)
(OUT/"summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding="utf-8")
(OUT/"README.txt").write_text("Contact sheets for visual inspection. Transparency is shown on a checkerboard. These are previews only; source files are not modified. file-audit.csv records dimensions, sizes and SHA-256 verification.\n",encoding="utf-8")
print(json.dumps(summary,indent=2))
if summary["hash_or_size_mismatch"]:
    raise SystemExit("One or more files are missing or do not match the extraction manifest.")
