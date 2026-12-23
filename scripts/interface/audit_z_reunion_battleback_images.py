#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageDraw
import csv,json,hashlib,math
ROOT=Path(".")
SOURCES={"pokemon-z":ROOT/"assets/pokemon-z/interface/Battlebacks","reunion-dx":ROOT/"assets/reunion-dx/library/Graphics/Battlebacks"}
OUT=ROOT/"bibliotheque/03_INTERFACE/ENVIRONNEMENTS_COMBAT"; OUT.mkdir(parents=True,exist_ok=True)
rows=[]; sheets={}
def role(src,n):
 n=n.lower()
 if src=="pokemon-z":
  if n.startswith("battlebg"): return "background"
  if n.startswith("playerbase"): return "player_platform"
  if n.startswith("enemybase"): return "enemy_platform"
 if n.endswith("_bg.png"): return "background"
 if n.endswith("_base0.png"): return "base0_layer"
 if n.endswith("_base1.png"): return "base1_layer"
 if n.endswith("_message.png"): return "message_panel"
 return "other"
for src,folder in SOURCES.items():
 tiles=[]
 for p in sorted(folder.iterdir()):
  if not p.is_file() or p.suffix.lower() not in {".png",".jpg",".jpeg",".gif",".webp"}: continue
  try:
   raw=p.read_bytes()
   with Image.open(p) as im:
    im.load(); frames=getattr(im,"n_frames",1); rgba=im.convert("RGBA")
    alpha=rgba.getchannel("A"); extrema=alpha.getextrema(); bbox=alpha.getbbox()
    rows.append({"source":src,"file":p.name,"source_path":p.as_posix(),"role_by_name":role(src,p.name),"bytes":len(raw),"sha256":hashlib.sha256(raw).hexdigest(),"format":im.format,"width":im.width,"height":im.height,"mode":im.mode,"frames":frames,"animated":frames>1,"has_transparency":extrema[0]<255,"alpha_bbox":list(bbox) if bbox else None})
    im.seek(0); thumb=im.convert("RGBA"); thumb.thumbnail((240,180))
    tile=Image.new("RGB",(260,220),(220,220,220)); x=10+(240-thumb.width)//2; y=8+(180-thumb.height)//2
    tile.paste(thumb,(x,y),thumb); ImageDraw.Draw(tile).text((8,192),p.name[:38],fill=(0,0,0)); tiles.append(tile)
  except Exception as e: rows.append({"source":src,"file":p.name,"source_path":p.as_posix(),"error":str(e)})
 sheets[src]=tiles
fields=sorted({k for r in rows for k in r})
with (OUT/"AUDIT_TECHNIQUE_Z_REUNION_IMAGES.csv").open("w",newline="",encoding="utf-8-sig") as f:
 w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
(OUT/"AUDIT_TECHNIQUE_Z_REUNION_IMAGES.json").write_text(json.dumps({"files_examined":len(rows),"sources":{k:len(v) for k,v in sheets.items()},"files":rows},ensure_ascii=False,indent=2),encoding="utf-8")
for src,tiles in sheets.items():
 cols=4; tw,th=260,220; n=max(1,math.ceil(len(tiles)/cols)); sheet=Image.new("RGB",(cols*tw,n*th),(245,245,245))
 for i,t in enumerate(tiles): sheet.paste(t,((i%cols)*tw,(i//cols)*th))
 sheet.save(OUT/f"contact-sheet-{src}.jpg",quality=88)
errors=[r for r in rows if "error" in r]
md=["# Audit technique Pokémon Z et Re:Union DX","","Audit en lecture seule : dimensions, format, mode couleur, transparence effective, frames, poids et SHA-256.","",f"- Fichiers examinés : **{len(rows)}**",f"- Erreurs de lecture : **{len(errors)}**",f"- Pokémon Z : **{len(sheets.get('pokemon-z',[]))}**",f"- Re:Union DX : **{len(sheets.get('reunion-dx',[]))}**","","Les planches de contact sont des aperçus réduits. Les originaux ne sont ni convertis ni modifiés.","","Les dimensions seules ne valident pas l'échelle, la perspective ou le placement des Pokémon. Ces points nécessitent une scène de test Phaser."]
(OUT/"AUDIT_TECHNIQUE_Z_REUNION_IMAGES.md").write_text("\n".join(md)+"\n",encoding="utf-8")
