#!/usr/bin/env python3
"""Read-only PNG metadata and source/library integrity audit for custom Pokemon sprites.
Triggered by GitHub Actions after the workflow definition is installed.
"""
from __future__ import annotations
import csv, hashlib, json, struct
from pathlib import Path

ROOT=Path(".")
Z_INDEX=ROOT/"bibliotheque/01_POKEMON/POKEMON_Z_EXCLUSIVES_INDEX.json"
Z_ICON_MANIFEST=ROOT/"bibliotheque/01_POKEMON/POKEMON_Z_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json"
Z_FORM_REPORT=ROOT/"bibliotheque/01_POKEMON/POKEMON_Z_FORM_VARIANTS_SOURCE_AUDIT.json"
REGISTRY=ROOT/"bibliotheque/01_POKEMON/CUSTOM_POKEMON_SPECIES_REGISTRY.json"
OUT=ROOT/"bibliotheque/01_POKEMON"

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

def png_info(path):
    with path.open("rb") as f:
        sig=f.read(8)
        if sig!=b"\x89PNG\r\n\x1a\n":
            return {"format":"not_png","valid_png_signature":False}
        width=height=bit_depth=color_type=None
        has_trns=False
        apng_frames=0
        while True:
            head=f.read(8)
            if len(head)<8: break
            length,kind=struct.unpack(">I4s",head)
            if kind==b"IHDR":
                data=f.read(length)
                if len(data)==length and length>=13:
                    width,height,bit_depth,color_type=struct.unpack(">IIBB",data[:10])
                    f.read(4)
                    continue
            elif kind==b"tRNS":
                has_trns=True
            elif kind==b"fcTL":
                apng_frames+=1
            f.seek(length+4,1)
            if kind==b"IEND": break
        return {
            "format":"png","valid_png_signature":True,
            "width":width,"height":height,"bit_depth":bit_depth,"color_type":color_type,
            "has_alpha_channel":color_type in (4,6) or has_trns,
            "apng_frame_control_chunks":apng_frames
        }

rows=[]
def add_pair(group,species,role,source,library,expected_sha=None):
    sp=ROOT/source; lp=ROOT/library
    source_exists=sp.is_file(); library_exists=lp.is_file()
    source_sha=sha(sp) if source_exists else None
    library_sha=sha(lp) if library_exists else None
    info=png_info(sp) if source_exists else {"format":"missing","valid_png_signature":False}
    rows.append({
      "source_game":group,"species":species,"role":role,
      "source_path":source,"library_path":library,
      "source_exists":source_exists,"library_exists":library_exists,
      "source_sha256":source_sha,"library_sha256":library_sha,
      "expected_sha256":expected_sha,
      "source_library_sha_match":bool(source_exists and library_exists and source_sha==library_sha),
      **info
    })

z= json.loads(Z_INDEX.read_text(encoding="utf-8"))
zi=json.loads(Z_ICON_MANIFEST.read_text(encoding="utf-8"))
form_report=json.loads(Z_FORM_REPORT.read_text(encoding="utf-8")) if Z_FORM_REPORT.is_file() else {}
reg=json.loads(REGISTRY.read_text(encoding="utf-8"))
for s in z["original_exclusive_species"]:
    for a in s.get("battler_assets",[]):
        add_pair("Pokemon Z",s["name"],"battle_"+a.get("suffix","base"),a["source_path"],a["library_copy_path"],a.get("sha256"))
for a in zi.get("files",[]):
    add_pair("Pokemon Z",a.get("internal_name"),"pc_icon_"+Path(a["source_path"]).stem,a["source_path"],a["destination_path"],a.get("sha256"))
for a in form_report.get("pokemon_overworld_character_candidates",[]):
    add_pair("Pokemon Z",a.get("species"),"overworld_candidate_"+a.get("filename",""),a["asset_path"],a["library_path"],a.get("sha256"))
for a in form_report.get("pokemon_footprint_candidates",[]):
    if a.get("asset_path") and a.get("library_path"):
        add_pair("Pokemon Z",a.get("species"),"footprint_"+a.get("filename",""),a["asset_path"],a["library_path"],a.get("sha256"))
for s in reg["species"]:
    if s["source_game"]!="Pokemon ReUnion DX": continue
    for a in s.get("asset_files",[]):
        add_pair("Pokemon ReUnion DX",s["display_name"],Path(a["source"]).parent.name,a["source"],a["library"],a.get("sha256_source"))
for s in reg.get("review_candidates",[]):
    for a in s.get("asset_files",[]):
        if a.get("library"):
            add_pair("ReUnion Jubilee review",s["display_name"],Path(a["source"]).parent.name,a["source"],a["library"])

# Summarize by source family and image role without assuming every PNG is a single-frame sprite.
summary={}
for group in ("Pokemon Z","Pokemon ReUnion DX","ReUnion Jubilee review"):
    subset=[x for x in rows if x["source_game"]==group]
    summary[group]={
      "files_examined":len(subset),
      "source_files_present":sum(x["source_exists"] for x in subset),
      "library_files_present":sum(x["library_exists"] for x in subset),
      "source_library_sha_matches":sum(x["source_library_sha_match"] for x in subset),
      "invalid_or_unreadable_png":sum(not x.get("valid_png_signature",False) for x in subset),
      "dimension_pairs":sorted({f'{x.get("width")}x{x.get("height")}' for x in subset if x.get("width") and x.get("height")})
    }
payload={
 "title":"Custom Pokemon sprite PNG metadata and copy integrity",
 "method":"PNG header/chunk inspection only; no image pixels modified and no visual identity inferred.",
 "summary":summary,"files":rows
}
(OUT/"CUSTOM_POKEMON_SPRITE_IMAGE_METADATA.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
with (OUT/"CUSTOM_POKEMON_SPRITE_IMAGE_METADATA.csv").open("w",encoding="utf-8-sig",newline="") as f:
    fields=list(rows[0].keys()) if rows else []
    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
lines=[
 "# Métadonnées PNG — sprites des Pokémon personnalisés",
 "",
 "Contrôle technique des en-têtes PNG et de l’intégrité des copies source/bibliothèque. Ce contrôle ne remplace pas l’inspection visuelle.",
 "",
 f"- Pokémon Z : **{summary['Pokemon Z']['source_library_sha_matches']}/{summary['Pokemon Z']['files_examined']}** copies concordantes.",
 f"- ReUnion DX — Paradoxes confirmés : **{summary['Pokemon ReUnion DX']['source_library_sha_matches']}/{summary['Pokemon ReUnion DX']['files_examined']}** copies concordantes.",
 f"- ReUnion DX — candidats Jubilee en attente : **{summary['ReUnion Jubilee review']['source_library_sha_matches']}/{summary['ReUnion Jubilee review']['files_examined']}** copies concordantes.",
 f"- PNG invalides ou illisibles : **{sum(x['invalid_or_unreadable_png'] for x in summary.values())}**.",
 "",
 "## Dimensions observées",
 ""
]
for group,data in summary.items():
    lines.append(f"### {group}")
    lines.append("")
    lines.append("- " + (", ".join(data["dimension_pairs"]) if data["dimension_pairs"] else "Aucune dimension exploitable.") )
    lines.append("")
lines += [
 "## Points à vérifier visuellement",
 "",
 "- Pokémon Z — Cherrilier et Gourmaus déclarent chacun deux formes PBS, mais une seule série de quatre battlers est indexée pour chaque espèce.",
 "- Pokémon Z — Constellar possède un second ensemble numéroté `_1` pour ses quatre battlers et ses icônes ; son association à une forme ou variante doit être confirmée.",
 "- Pokémon Z — Sudrasil ne possède que deux battlers normaux ; les vues shiny avant et arrière sont absentes.",
 "- Pokémon Z — 31 fichiers Characters candidats sont présents et copiés pour les 17 espèces (17 normaux, 11 shiny, 2 variantes Constellar supplémentaires, avec un alias binaire Auretosk/1018). Six espèces n'ont pas de candidat shiny : Maidible, Zippectre, Soundow, Gourmaus, Marolier et Sudrasil. Aucune de ces feuilles n'est encore validée comme suiveur animé ; directions, cellules et frames restent à inspecter.",

 "- ReUnion DX — Génome-de-fer et Assaut-de-fer n’ont que les battlers avant/arrière normaux ; leurs fichiers arrière font 96x96 au lieu des bandes 1728x96 observées sur les autres battlers.",
 "- ReUnion DX — Règne Croc possède une face shiny de 3456x192, soit un canevas double par rapport aux bandes 1728x96 habituelles ; contrôler le découpage des frames.",
 "- ReUnion DX — les 11 Paradoxes n’ont pas d’icône PC shiny ; Génome-de-fer et Assaut-de-fer n’ont pas non plus d’icône PC normale ni d’overworld.",
 "",
 "## Limites",
 "",
 "- Les dimensions sont extraites de l’en-tête PNG ; aucun jugement de qualité artistique n’est porté.",
 "- Les feuilles overworld sont à distinguer des battlers et icônes ; leurs cellules/animations devront être examinées visuellement.",
 "- Les fichiers manquants sont conservés comme manquants dans le registre ; aucune ressource n’est créée."
]
(OUT/"CUSTOM_POKEMON_SPRITE_IMAGE_METADATA.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print("Custom sprite PNG metadata audit:",json.dumps(summary,ensure_ascii=False))
