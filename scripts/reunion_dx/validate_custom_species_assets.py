#!/usr/bin/env python3
"""Validate readability, dimensions and exact library copies for custom ReUnion species art."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
from PIL import Image, UnidentifiedImageError

ROOT=Path(".")
AUDIT=ROOT/"bibliotheque/01_POKEMON/REUNION_DX_CUSTOM_SPECIES_AUDIT.json"
MANIFEST=ROOT/"bibliotheque/01_POKEMON/REUNION_DX_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json"
OUT=ROOT/"bibliotheque/01_POKEMON"
PARADOX_IDS=set()
JUBILEE_IDS=set()

def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def category(path: str) -> str:
    p=path.replace("\\","/").lower()
    if "/ebdx/battlers/frontshiny/" in p: return "battle_front_shiny"
    if "/ebdx/battlers/backshiny/" in p: return "battle_back_shiny"
    if "/ebdx/battlers/front/" in p: return "battle_front_normal"
    if "/ebdx/battlers/back/" in p: return "battle_back_normal"
    if "/pokemon/icons shiny/" in p: return "pc_icon_shiny"
    if "/pokemon/icons/" in p: return "pc_icon_normal"
    if "/pokemon/footprints/" in p: return "footprint"
    if "/characters/followers shiny/" in p: return "overworld_shiny"
    if "/characters/followers/" in p: return "overworld_normal"
    if "/characters/" in p: return "character_sprite"
    return "other"

audit=json.loads(AUDIT.read_text(encoding="utf-8"))
manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
PARADOX_IDS=set(audit.get("paradox_custom_species_names_union",[]))
JUBILEE_IDS={x["internal_name"] for x in audit.get("candidates",[]) if "Jubilee" in x.get("categories",[])}
target_ids=sorted(x["internal_name"] for x in audit.get("candidates",[]))
candidate_by_id={x["internal_name"]:x for x in audit.get("candidates",[])}
asset_paths=set()
for name in target_ids:
    asset_paths.update(candidate_by_id.get(name,{}).get("asset_files",[]))

def norm(value: str) -> str:
    import re
    return re.sub(r"[^A-Z0-9]", "", value.upper())

assets=[]
for rel in sorted(asset_paths):
    path=ROOT/rel
    item={"path":rel,"category":category(rel),"exists":path.is_file()}
    if path.is_file():
        data=path.read_bytes()
        item.update({"bytes":len(data),"sha256":sha256(data),"git_blob_sha":git_blob_sha(data)})
        try:
            with Image.open(path) as im:
                im.verify()
            with Image.open(path) as im:
                item.update({
                    "readable":True,"format":im.format,"width":im.width,"height":im.height,
                    "mode":im.mode,"frames":getattr(im,"n_frames",1),
                    "has_alpha":("A" in im.getbands()) or ("transparency" in im.info)
                })
        except Exception as e:
            item.update({"readable":False,"error":f"{type(e).__name__}: {e}"})
    else:
        item["readable"]=False
    assets.append(item)

copies=[]
for entry in manifest.get("files",[]):
    src=ROOT/entry["source"]
    dst=ROOT/entry["destination"]
    src_bytes=src.read_bytes() if src.is_file() else None
    dst_bytes=dst.read_bytes() if dst.is_file() else None
    copies.append({
        "source":entry["source"],"destination":entry["destination"],
        "expected_git_blob_sha":entry["sha"],
        "source_git_blob_sha":git_blob_sha(src_bytes) if src_bytes is not None else None,
        "destination_git_blob_sha":git_blob_sha(dst_bytes) if dst_bytes is not None else None,
        "source_ok":src_bytes is not None and git_blob_sha(src_bytes)==entry["sha"],
        "destination_ok":dst_bytes is not None and git_blob_sha(dst_bytes)==entry["sha"],
        "byte_identical":src_bytes is not None and dst_bytes is not None and src_bytes==dst_bytes
    })

species=[]
for name in target_ids:
    row=candidate_by_id.get(name,{})
    files=[x for x in assets if norm(Path(x["path"]).stem)==norm(name)]
    species.append({
        "internal_name":name,
        "display_names":row.get("display_names",[]),
        "categories":row.get("categories",[]),
        "asset_count":len(files),
        "assets":files,
        "unreadable_assets":[x["path"] for x in files if not x.get("readable")],
        "missing_source_graphics_categories":[k for k in [
            "battle_front_normal","battle_back_normal","battle_front_shiny","battle_back_shiny",
            "pc_icon_normal","pc_icon_shiny","overworld_normal","overworld_shiny"
        ] if not row.get(k,False)]
    })

payload={
 "title":"ReUnion DX custom species image validation",
 "target_species_count":len(target_ids),
 "paradox_union_count":len(PARADOX_IDS),
 "jubilee_count":len(JUBILEE_IDS),
 "unique_image_files_checked":len(assets),
 "custom_species_from_species_dat":len(target_ids),
 "readable_images":sum(1 for x in assets if x.get("readable")),
 "unreadable_images":[x for x in assets if not x.get("readable")],
 "central_manifest_file_count":len(copies),
 "central_manifest_exact_copies":sum(1 for x in copies if x["source_ok"] and x["destination_ok"] and x["byte_identical"]),
 "central_manifest_copy_failures":[x for x in copies if not (x["source_ok"] and x["destination_ok"] and x["byte_identical"])],
 "species":species,
 "images":assets
}
(OUT/"REUNION_DX_CUSTOM_SPECIES_IMAGE_VALIDATION.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=[
 "# ReUnion DX — validation des images des espèces personnalisées",
 "",
 f"- Espèces personnalisées contrôlées : **{len(target_ids)}** (Paradoxe : {len(PARADOX_IDS)} ; Jubilee : {len(JUBILEE_IDS)})",
 f"- Fichiers image uniques ouverts : **{len(assets)}**",
 f"- Images lisibles : **{payload['readable_images']}/{len(assets)}**",
 f"- Copies centrales identiques au manifeste : **{payload['central_manifest_exact_copies']}/{len(copies)}**",
 "",
 "| Espèce | Fichiers image | Face | Dos | Face shiny | Dos shiny | Icône PC | Icône shiny | Overworld | Overworld shiny |",
 "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
]
for name in target_ids:
    row=candidate_by_id.get(name,{})
    mark=lambda k:"oui" if row.get(k,False) else "non"
    lines.append("| "+name+" | "+str(len([x for x in assets if norm(Path(x["path"]).stem)==norm(name)]))+" | "+" | ".join(mark(k) for k in [
        "battle_front_normal","battle_back_normal","battle_front_shiny","battle_back_shiny",
        "pc_icon_normal","pc_icon_shiny","overworld_normal","overworld_shiny"])+" |")
lines += ["","## Images illisibles",""]
if payload["unreadable_images"]:
    lines += ["- "+x["path"]+": "+x.get("error","introuvable") for x in payload["unreadable_images"]]
else:
    lines.append("Aucune image illisible parmi les fichiers contrôlés.")
lines += ["","## Copies centrales",""]
if payload["central_manifest_copy_failures"]:
    lines += ["- Échec : "+x["destination"] for x in payload["central_manifest_copy_failures"]]
else:
    lines.append(f"Les {len(copies)} fichiers du manifeste global sont présents, lisibles en octets et identiques à leur source (SHA Git et comparaison binaire).")
lines += ["","## Métadonnées","",
"Les dimensions, modes colorimétriques, transparences et nombres de frames de chaque image sont détaillés dans le JSON. Cette validation confirme l'ouverture technique des fichiers, pas leur qualité artistique, le bon cadrage, les directions ou la compatibilité avec le moteur.",
"Les images shiny PC distinctes sont simplement signalées lorsqu'elles existent ; leur nécessité fonctionnelle reste à confirmer."]
(OUT/"REUNION_DX_CUSTOM_SPECIES_IMAGE_VALIDATION.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(f"Checked {len(target_ids)} species, {len(assets)} images; {payload['readable_images']} readable; exact library copies {payload['central_manifest_exact_copies']}/{len(copies)}.")
