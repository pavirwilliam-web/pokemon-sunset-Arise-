#!/usr/bin/env python3
"""Inspect EBDX battleback images without modifying source assets."""
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw
import json, csv, hashlib, math

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "assets/reunion-dx/library/Graphics/EBDX/Battlebacks"
OUT = ROOT / "bibliotheque/03_INTERFACE/ENVIRONNEMENTS_COMBAT"
ART = ROOT / "artifacts/ebdx-battleback-audit"
ART.mkdir(parents=True, exist_ok=True)
records = []

def sha256(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

for group, folder in [("base", SOURCE/"base"), ("battlebg", SOURCE/"battlebg"), ("elements", SOURCE/"elements")]:
    for path in sorted(folder.iterdir()):
        if not path.is_file():
            continue
        rec={"group":group,"file":path.name,"source_path":path.relative_to(ROOT).as_posix(),
             "bytes":path.stat().st_size,"sha256":sha256(path)}
        try:
            with Image.open(path) as im:
                rec.update({"format":im.format,"width":im.width,"height":im.height,
                            "mode":im.mode,"frames":getattr(im,"n_frames",1),
                            "animated":bool(getattr(im,"is_animated",False)),
                            "has_alpha":("A" in im.getbands()) or ("transparency" in im.info),
                            "bit_depth":im.info.get("bitdepth"),
                            "loop":im.info.get("loop")})
                im.verify()
        except Exception as exc:
            rec["inspection_error"]=str(exc)
        records.append(rec)

json_path=OUT/"AUDIT_TECHNIQUE_EBDX_IMAGES.json"
json_path.write_text(json.dumps({"source_root":SOURCE.relative_to(ROOT).as_posix(),
                                 "file_count":len(records),"files":records},
                                ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
csv_path=OUT/"AUDIT_TECHNIQUE_EBDX_IMAGES.csv"
with csv_path.open("w",newline="",encoding="utf-8-sig") as f:
    w=csv.DictWriter(f,fieldnames=sorted({k for r in records for k in r}))
    w.writeheader();w.writerows(records)

def make_sheet(group, items):
    thumb_w,thumb_h=220,150
    cell_w,cell_h=260,195
    cols=4
    rows=math.ceil(len(items)/cols)
    sheet=Image.new("RGB",(cols*cell_w,rows*cell_h),(238,238,238))
    draw=ImageDraw.Draw(sheet)
    for i,rec in enumerate(items):
        p=ROOT/rec["source_path"]
        x=(i%cols)*cell_w;y=(i//cols)*cell_h
        draw.rectangle((x+4,y+4,x+cell_w-4,y+cell_h-4),fill=(255,255,255),outline=(190,190,190))
        try:
            with Image.open(p) as src:
                src.seek(0)
                im=src.convert("RGBA")
                im.thumbnail((thumb_w,thumb_h),Image.Resampling.LANCZOS)
                # checkerboard behind transparent pixels
                bg=Image.new("RGBA",im.size,(245,245,245,255))
                d=ImageDraw.Draw(bg)
                step=12
                for yy in range(0,im.height,step):
                    for xx in range(0,im.width,step):
                        if (xx//step+yy//step)%2:
                            d.rectangle((xx,yy,xx+step-1,yy+step-1),fill=(215,215,215,255))
                bg.alpha_composite(im)
                sheet.paste(bg.convert("RGB"),(x+(cell_w-im.width)//2,y+8))
        except Exception:
            draw.text((x+10,y+20),"PREVIEW ERROR",fill=(180,0,0))
        dims=f'{rec.get("width","?")}×{rec.get("height","?")} | {rec["bytes"]//1024} KB'
        draw.text((x+9,y+164),rec["file"][:36],fill=(20,20,20))
        draw.text((x+9,y+180),dims,fill=(80,80,80))
    sheet.save(ART/f"contact-sheet-{group}.jpg",quality=88)

for group in ("base","battlebg","elements"):
    make_sheet(group,[r for r in records if r["group"]==group])

errors=[r for r in records if r.get("inspection_error")]
large=[r for r in records if r["bytes"]>=1024*1024]
animated=[r for r in records if r.get("animated")]
alpha=[r for r in records if r.get("has_alpha")]
lines=["# Audit technique des images EBDX","",
"Rapport automatisé des propriétés réelles des fichiers sources. Les originaux sont ouverts en lecture seule ; aucune conversion ni modification n'est effectuée.","",
f"- Fichiers examinés : **{len(records)}**",
f"- Erreurs d'ouverture/lecture : **{len(errors)}**",
f"- Images animées : **{len(animated)}**",
f"- Fichiers avec transparence/alpha : **{len(alpha)}**",
f"- Fichiers de 1 Mio ou plus : **{len(large)}**","",
"## Répartition par dossier",""]
for group in ("base","battlebg","elements"):
    subset=[r for r in records if r["group"]==group]
    dims=sorted({f'{r.get("width","?")}×{r.get("height","?")}' for r in subset})
    lines.append(f"- **{group}** : {len(subset)} fichiers ; dimensions distinctes : {', '.join(dims) if dims else 'non lues'}.")
lines += ["","## Fichiers animés",""]
lines += [f'- `{r["source_path"]}` — {r.get("width")}×{r.get("height")}, {r.get("frames")} frames, {r["bytes"]} octets.' for r in animated] or ["- Aucun."]
lines += ["","## Fichiers volumineux (≥ 1 Mio)",""]
lines += [f'- `{r["source_path"]}` — {r.get("width")}×{r.get("height")}, {r["bytes"]} octets, mode {r.get("mode")}.' for r in large] or ["- Aucun."]
lines += ["","## Erreurs de lecture",""]
lines += [f'- `{r["source_path"]}` — {r["inspection_error"]}' for r in errors] or ["- Aucune."]
lines += ["","## Contrôle visuel","",
"Trois planches de contact sont générées en artefacts GitHub Actions : `contact-sheet-base.jpg`, `contact-sheet-battlebg.jpg` et `contact-sheet-elements.jpg`. Les transparences sont prévisualisées sur damier. Les planches sont des aperçus réduits et ne remplacent pas l'inspection à résolution native.",
"",
"Le JSON et le CSV contiennent les dimensions, le format, le mode couleur, l'indication de transparence, le nombre d'images/frames, la taille et le SHA-256 de chaque fichier.",
"",
"Cet audit technique ne valide pas les droits, l'adéquation artistique, les associations de couches ou les performances en jeu. Les originaux restent inchangés.",""]
(OUT/"AUDIT_TECHNIQUE_EBDX_IMAGES.md").write_text("\n".join(lines),encoding="utf-8")
print(f"Inspected {len(records)} files; errors={len(errors)}; animated={len(animated)}; large={len(large)}")
