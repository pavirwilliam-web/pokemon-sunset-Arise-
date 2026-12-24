#!/usr/bin/env python3
"""Validate Pokémon Z original species PC icons and exact central copies."""
from __future__ import annotations
import hashlib,json
from pathlib import Path
from PIL import Image

MANIFEST=Path("bibliotheque/01_POKEMON/POKEMON_Z_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json")
OUT=Path("bibliotheque/01_POKEMON")

def git_blob_sha(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def sha256(data):
    return hashlib.sha256(data).hexdigest()

manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))
files=[]
for row in manifest["files"]:
    src=Path(row["source_path"])
    dst=Path(row["destination_path"])
    source=src.read_bytes() if src.is_file() else None
    mirror=dst.read_bytes() if dst.is_file() else None
    item={
        "pokemon_z_id":row["pokemon_z_id"],"internal_name":row["internal_name"],
        "file":src.name,"source_path":row["source_path"],"destination_path":row["destination_path"],
        "expected_sha256":row["sha256"],
        "source_sha256":sha256(source) if source is not None else None,
        "destination_sha256":sha256(mirror) if mirror is not None else None,
        "source_git_blob_sha":git_blob_sha(source) if source is not None else None,
        "destination_git_blob_sha":git_blob_sha(mirror) if mirror is not None else None,
        "source_and_library_identical":source is not None and mirror is not None and source==mirror
    }
    try:
        with Image.open(src) as im: im.verify()
        with Image.open(src) as im:
            item.update({"readable":True,"format":im.format,"width":im.width,"height":im.height,
                         "mode":im.mode,"has_alpha":("A" in im.getbands()) or ("transparency" in im.info)})
    except Exception as e:
        item.update({"readable":False,"error":f"{type(e).__name__}: {e}"})
    files.append(item)

payload={
    "title":"Pokémon Z original species PC icon validation",
    "icon_files_checked":len(files),
    "readable_icons":sum(1 for x in files if x.get("readable")),
    "identical_source_library_copies":sum(1 for x in files if x["source_and_library_identical"]),
    "unreadable_icons":[x for x in files if not x.get("readable")],
    "copy_mismatches":[x for x in files if not x["source_and_library_identical"]],
    "icons":files
}
(OUT/"POKEMON_Z_EXCLUSIVE_ICON_VALIDATION.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=[
 "# Pokémon Z — validation technique des icônes PC originales",
 "",
 f"- Icônes PC examinées : **{len(files)}**",
 f"- Icônes lisibles : **{payload['readable_icons']}/{len(files)}**",
 f"- Copies source/bibliothèque identiques : **{payload['identical_source_library_copies']}/{len(files)}**",
 "",
 "| ID | Espèce | Fichier | Dimensions | Lisible | Copie identique |",
 "|---:|---|---|---|---|---|"
]
for x in files:
    size=f"{x.get('width','?')}×{x.get('height','?')}"
    lines.append(f"| {x['pokemon_z_id']} | {x['internal_name']} | {x['file']} | {size} | {'oui' if x.get('readable') else 'non'} | {'oui' if x['source_and_library_identical'] else 'non'} |")
lines += ["","## Erreurs",""]
lines += ["- "+x["source_path"]+": "+x.get("error","illisible") for x in payload["unreadable_icons"]] if payload["unreadable_icons"] else ["Aucune icône illisible."]
lines += ["","Les dimensions, modes et transparences sont consignés dans le JSON. Cette validation ne remplace pas l'inspection visuelle."]
(OUT/"POKEMON_Z_EXCLUSIVE_ICON_VALIDATION.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(f"Validated {len(files)} PC icons; {payload['readable_icons']} readable; {payload['identical_source_library_copies']} identical copies.")
