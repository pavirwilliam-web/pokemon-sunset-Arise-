#!/usr/bin/env python3
"""Readability and exact-copy validation for Pokémon Z original species battlers."""
from __future__ import annotations
import hashlib,json
from pathlib import Path
from PIL import Image

INDEX=Path("bibliotheque/01_POKEMON/POKEMON_Z_EXCLUSIVES_INDEX.json")
ICON_MANIFEST=Path("bibliotheque/01_POKEMON/POKEMON_Z_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json")
OUT=Path("bibliotheque/01_POKEMON")

def git_blob_sha(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()

def sha256(data):
    return hashlib.sha256(data).hexdigest()

index=json.loads(INDEX.read_text(encoding="utf-8"))
assets=[]
species=[]
for entry in index["original_exclusive_species"]:
    checks=[]
    for row in entry["battler_assets"]:
        src=Path(row["source_path"])
        dst=Path(row["library_copy_path"])
        source=src.read_bytes() if src.is_file() else None
        mirror=dst.read_bytes() if dst.is_file() else None
        item={
            "file":row["file"],"source_path":row["source_path"],"library_copy_path":row["library_copy_path"],
            "expected_sha256":row["sha256"],
            "source_sha256":sha256(source) if source is not None else None,
            "library_sha256":sha256(mirror) if mirror is not None else None,
            "source_git_blob_sha":git_blob_sha(source) if source is not None else None,
            "library_git_blob_sha":git_blob_sha(mirror) if mirror is not None else None,
            "source_and_library_identical":source is not None and mirror is not None and source==mirror,
        }
        try:
            with Image.open(src) as im:
                im.verify()
            with Image.open(src) as im:
                item.update({"readable":True,"format":im.format,"width":im.width,"height":im.height,
                             "mode":im.mode,"frames":getattr(im,"n_frames",1),
                             "has_alpha":("A" in im.getbands()) or ("transparency" in im.info)})
        except Exception as e:
            item.update({"readable":False,"error":f"{type(e).__name__}: {e}"})
        assets.append(item)
        checks.append(item)
    species.append({
        "pokemon_z_id":entry["pokemon_z_id"],"name":entry["name"],"internal_name":entry["internal_name"],
        "battler_file_count":len(checks),
        "readable_files":sum(1 for x in checks if x.get("readable")),
        "identical_library_copies":sum(1 for x in checks if x["source_and_library_identical"]),
        "coverage":entry["battler_coverage"],
        "missing_categories":entry["missing_battler_categories"]
    })
# Validate PC icons as well as battle sprites, including shiny variants where present.
ICON_MANIFEST=OUT/"POKEMON_Z_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json"
icon_manifest=json.loads(ICON_MANIFEST.read_text(encoding="utf-8"))
icon_assets=[]
for row in icon_manifest.get("files",[]):
    src=Path(row["source_path"])
    dst=Path(row["destination_path"])
    source=src.read_bytes() if src.is_file() else None
    mirror=dst.read_bytes() if dst.is_file() else None
    item={
        "source_path":row["source_path"],"destination_path":row["destination_path"],
        "expected_sha256":row["sha256"],
        "source_sha256":sha256(source) if source is not None else None,
        "library_sha256":sha256(mirror) if mirror is not None else None,
        "source_and_library_identical":source is not None and mirror is not None and source==mirror,
    }
    try:
        with Image.open(src) as im:
            im.verify()
        with Image.open(src) as im:
            item.update({"readable":True,"format":im.format,"width":im.width,"height":im.height,
                         "mode":im.mode,"frames":getattr(im,"n_frames",1),
                         "has_alpha":("A" in im.getbands()) or ("transparency" in im.info)})
    except Exception as e:
        item.update({"readable":False,"error":f"{type(e).__name__}: {e}"})
    icon_assets.append(item)

icon_manifest=json.loads(ICON_MANIFEST.read_text(encoding="utf-8"))
icon_assets=[]
for row in icon_manifest.get("files",[]):
    src=Path(row["source_path"])
    dst=Path(row["destination_path"])
    source=src.read_bytes() if src.is_file() else None
    mirror=dst.read_bytes() if dst.is_file() else None
    item={
        "pokemon_z_id":row["pokemon_z_id"],"internal_name":row["internal_name"],
        "source_path":row["source_path"],"destination_path":row["destination_path"],
        "expected_sha256":row["sha256"],
        "source_sha256":sha256(source) if source is not None else None,
        "library_sha256":sha256(mirror) if mirror is not None else None,
        "source_and_library_identical":source is not None and mirror is not None and source==mirror
    }
    try:
        with Image.open(src) as im: im.verify()
        with Image.open(src) as im:
            item.update({"readable":True,"format":im.format,"width":im.width,"height":im.height,"mode":im.mode,"has_alpha":("A" in im.getbands()) or ("transparency" in im.info)})
    except Exception as e:
        item.update({"readable":False,"error":f"{type(e).__name__}: {e}"})
    icon_assets.append(item)

payload={
    "title":"Pokémon Z original species battler and PC icon validation",
    "species_count":len(species),
    "battler_files_checked":len(assets),
    "pc_icon_files_checked":len(icon_assets),
    "readable_pc_icons":sum(1 for x in icon_assets if x.get("readable")),
    "identical_pc_icon_copies":sum(1 for x in icon_assets if x["source_and_library_identical"]),
    "unreadable_pc_icons":[x for x in icon_assets if not x.get("readable")],
    "pc_icon_copy_mismatches":[x for x in icon_assets if not x["source_and_library_identical"]],
    "pc_icon_files_checked":len(icon_assets),
    "pc_icon_readable":sum(1 for x in icon_assets if x.get("readable")),
    "pc_icon_copies_identical":sum(1 for x in icon_assets if x["source_and_library_identical"]),
    "unreadable_pc_icons":[x for x in icon_assets if not x.get("readable")],
    "pc_icon_copy_mismatches":[x for x in icon_assets if not x["source_and_library_identical"]],
    "pc_icon_assets":icon_assets,
    "readable_images":sum(1 for x in assets if x.get("readable")),
    "identical_source_library_copies":sum(1 for x in assets if x["source_and_library_identical"]),
    "unreadable_files":[x for x in assets if not x.get("readable")],
    "copy_mismatches":[x for x in assets if not x["source_and_library_identical"]],
    "species":species,
    "assets":assets,
    "pc_icons":icon_assets
}
(OUT/"POKEMON_Z_EXCLUSIVE_BATTLER_VALIDATION.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=[
 "# Pokémon Z — validation technique des battlers originaux",
 "",
 f"- Espèces originales : **{len(species)}**",
 f"- Battlers examinés : **{len(assets)}**",
 f"- Images lisibles : **{payload['readable_images']}/{len(assets)}**",
 f"- Copies battlers source/bibliothèque identiques : **{payload['identical_source_library_copies']}/{len(assets)}**",
 f"- Icônes PC lisibles : **{payload['readable_pc_icons']}/{len(icon_assets)}**",
 f"- Copies icônes PC identiques : **{payload['identical_pc_icon_copies']}/{len(icon_assets)}**",
 f"- Icônes PC lisibles : **{payload['pc_icon_readable']}/{len(icon_assets)}**",
 f"- Copies d’icônes PC identiques : **{payload['pc_icon_copies_identical']}/{len(icon_assets)}**",
 "",
 "| Espèce | Battlers | Lisibles | Copies identiques | Face normal | Dos normal | Face shiny | Dos shiny |",
 "|---|---:|---:|---:|---|---|---|---|"
]
for row in species:
    c=row["coverage"]
    lines.append(f"| {row['name']} ({row['internal_name']}) | {row['battler_file_count']} | {row['readable_files']} | {row['identical_library_copies']} | {'oui' if c['front_normal'] else 'non'} | {'oui' if c['back_normal'] else 'non'} | {'oui' if c['front_shiny'] else 'non'} | {'oui' if c['back_shiny'] else 'non'} |")
lines += ["","## Icônes PC — échecs de lecture",""]
lines += ["- "+x["source_path"]+": "+x.get("error","illisible") for x in payload["unreadable_pc_icons"]] if payload["unreadable_pc_icons"] else ["Aucune icône PC illisible."]
lines += ["","## Icônes PC — écarts de copie",""]
lines += ["- "+x["source_path"] for x in payload["pc_icon_copy_mismatches"]] if payload["pc_icon_copy_mismatches"] else ["Aucun écart de copie pour les icônes PC."]
lines += ["","## Échecs de lecture",""]
lines += ["- "+x["source_path"]+": "+x.get("error","illisible") for x in payload["unreadable_files"]] if payload["unreadable_files"] else ["Aucun battler illisible."]
lines += ["","## Écarts de copie",""]
lines += ["- "+x["file"] for x in payload["copy_mismatches"]] if payload["copy_mismatches"] else ["Aucun écart : chaque copie de la bibliothèque est identique à sa source."]
lines += ["","Les dimensions, modes, transparences et frames par fichier sont détaillés dans le JSON. Cette validation confirme la lisibilité et l'identité binaire, pas le rendu en jeu ni l'animation attendue."]
(OUT/"POKEMON_Z_EXCLUSIVE_BATTLER_VALIDATION.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(f"Validated {len(species)} original species, {len(assets)} battlers and {len(icon_assets)} PC icons; {payload['readable_images']} battlers readable; {payload['pc_icon_readable']} icons readable.")
