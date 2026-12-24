#!/usr/bin/env python3
"""Read-only species-level audit of Re:Union DX Marshal data and graphics."""
from __future__ import annotations
import csv, json, re
from pathlib import Path

ROOT=Path(".")
GRAPHICS=ROOT/"assets/reunion-dx/library/Graphics"
OUT=ROOT/"bibliotheque/01_POKEMON"
OFFICIAL=ROOT/"work/pokeapi/pokemon_species.csv"
KNOWN_PARADOX=["SOUFFLEMIRACLE","DANSEMIRAGE","REGNECROC","CROQUEVENIN","CRETEVELOCE","GENOMEDEFER","FORGE","FAUXDEFER","PLASMADEFER","IRONASSAULT","IRONSNIPER"]
KNOWN_OTHER=["IRONFAREWELL","CLONEDEFER","COUVETERREUR","CROQUEVIE","ECHODEFER","BOBINEDEFER","CRACHETOXINE","RONGEFUREUR","DENTDEFER","EXPX24"]
GMAX=re.compile(r"(?:GMAX|GIGANTAMAX|GIGAMAX)(?:$|[_-])",re.I)
ALIASES={"FORGEDEFER":"FORGE","REGNESABRE":"REGNECROC"}

def norm(s): return re.sub(r"[^A-Z0-9]","",str(s).upper())
def walk(node,path="$"):
    if isinstance(node,dict):
        yield node,path
        for k,v in node.items(): yield from walk(v,path+"."+str(k))
    elif isinstance(node,list):
        for i,v in enumerate(node): yield from walk(v,f"{path}[{i}]")

def load_dump(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

decoded=[load_dump("species.dat.json"),load_dump("pokemon.ebdx.json")]
official=set()
with OFFICIAL.open(encoding="utf-8-sig",newline="") as f:
    official={norm(row["identifier"]) for row in csv.DictReader(f)}

species_records=[]
for obj,path in walk(decoded[0].get("data",{}),decoded[0].get("source","species.dat")):
    if obj.get("__class__")!="GameData::Species": continue
    a=obj.get("__attributes__",{})
    internal=a.get("id") or a.get("species")
    if not isinstance(internal,str) or not a.get("real_name"): continue
    species_records.append({
      "internal_name":internal,"display_name":a.get("real_name"),
      "category":a.get("real_category"),"form":a.get("form"),
      "form_name":a.get("real_form_name"),"types":a.get("types",[]),
      "evolutions":a.get("evolutions",[]),"source_record_path":path,
      "official_species_name_match":norm(internal) in official
    })
# Collapse duplicate object references while retaining distinct forms.
unique={}
for x in species_records: unique[(norm(x["internal_name"]),str(x["form"]))]=x
species_records=list(unique.values())
custom_records=[x for x in species_records if not x["official_species_name_match"] and not GMAX.search(x["internal_name"])]
paradox_species=[x for x in species_records if str(x.get("category","")).strip().lower()=="paradox" and not GMAX.search(x["internal_name"])]

# EBDX classification: exact category values only, not any prose containing the word.
ebdx_paradox=[]
for obj,path in walk(decoded[1].get("data",{}),decoded[1].get("source","pokemon.ebdx")):
    for k,v in obj.items():
        if isinstance(v,str) and v.strip().lower()=="battle paradox pokemon":
            ebdx_paradox.append({"source_record_path":path,"category_field":str(k),"record":obj})
            break

asset_files=[p for p in GRAPHICS.rglob("*") if p.is_file() and p.suffix.lower() in {".png",".gif",".webp"}]
asset_map={}
for p in asset_files:
    stem=norm(p.stem)
    if GMAX.search(p.stem): continue
    asset_map.setdefault(stem,[]).append(p)

candidate_names={norm(x["internal_name"]) for x in custom_records}
candidate_names.update(norm(x) for x in KNOWN_PARADOX+KNOWN_OTHER)
# Only keep candidates that are real species records or explicitly cross-confirmed names.
record_names={norm(x["internal_name"]) for x in species_records}
candidate_names={x for x in candidate_names if x in record_names or x in {norm(n) for n in KNOWN_PARADOX}}

categories={
 "battle_front_normal":re.compile(r"/EBDX/Battlers/Front/",re.I),
 "battle_back_normal":re.compile(r"/EBDX/Battlers/Back/",re.I),
 "battle_front_shiny":re.compile(r"/EBDX/Battlers/FrontShiny/",re.I),
 "battle_back_shiny":re.compile(r"/EBDX/Battlers/BackShiny/",re.I),
 "pc_icon_normal":re.compile(r"/Pokemon/Icons/",re.I),
 "pc_icon_shiny":re.compile(r"/Pokemon/Icons shiny/",re.I),
 "overworld_normal":re.compile(r"/Characters/Followers/",re.I),
 "overworld_shiny":re.compile(r"/Characters/Followers shiny/",re.I),
}
records_by_name={}
for x in species_records: records_by_name.setdefault(norm(x["internal_name"]),[]).append(x)
rows=[]
for name in sorted(candidate_names):
    lookup=ALIASES.get(name,name)
    found=asset_map.get(lookup,[])
    paths=[p.as_posix() for p in found]
    src_records=records_by_name.get(name,[])
    is_official=all(x["official_species_name_match"] for x in src_records) if src_records else False
    row={"internal_name":name,"display_names":sorted({str(x["display_name"]) for x in src_records}),
         "species_categories":sorted({str(x["category"]) for x in src_records}),
         "forms":sorted({str(x["form"]) for x in src_records}),
         "types":sorted({"/".join(x["types"]) for x in src_records if x["types"]}),
         "evolutions":sorted({json.dumps(x["evolutions"],ensure_ascii=False) for x in src_records}),
         "official_species_name_match":is_official,"asset_files":paths}
    for label,rx in categories.items(): row[label]=any(rx.search("/"+p.as_posix()) for p in found)
    rows.append(row)

payload={
 "title":"Re:Union DX — species originales et couverture graphique",
 "source_files":[{"source":x["source"],"bytes":x["bytes"],"root_class":x["root_class"]} for x in decoded],
 "official_reference":"PokeAPI pokemon_species.csv pinned in workflow",
 "species_records_decoded":len(species_records),
 "custom_species_record_count":len(custom_records),
 "paradox_category_species_count":len(paradox_species),
 "paradox_category_species":paradox_species,
 "ebdx_battle_paradox_record_count":len(ebdx_paradox),
 "ebdx_battle_paradox_records":ebdx_paradox,
 "candidate_count":len(rows),"candidates":rows,
 "graphics_file_count":len(asset_files),
 "excluded_gigantamax":True,
 "notes":["Only GameData::Species records are treated as species; items, moves, abilities and arbitrary graphic filenames are not counted as Pokémon.",
 "The 11 named Paradox candidates are retained for cross-checking between species.dat and pokemon.ebdx.",
 "Exact file-name matching is a presence test only; sprite identity, dimensions, frames and animation still require validation.",
 "Raw Marshal files are decoded read-only and never modified."]
}
(OUT/"REUNION_DX_CUSTOM_SPECIES_AUDIT.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# Re:Union DX — espèces originales et couverture graphique","",
f"- Enregistrements GameData::Species décodés : **{len(species_records)}**",
f"- Espèces personnalisées hors Pokédex officiel : **{len(custom_records)}**",
f"- Espèces classées Paradoxe dans species.dat : **{len(paradox_species)}**",
f"- Enregistrements Battle Paradox Pokemon dans pokemon.ebdx : **{len(ebdx_paradox)}**",
f"- Noms candidats contrôlés : **{len(rows)}**",
f"- Fichiers graphiques examinés : **{len(asset_files)}**","",
"| Nom interne | Nom affiché | Catégorie | Face | Dos | Face shiny | Dos shiny | Icône PC | Icône PC shiny | Overworld | Overworld shiny |",
"|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
for x in rows:
    def mark(k): return "oui" if x[k] else "non"
    lines.append("| "+x["internal_name"]+" | "+", ".join(x["display_names"])+" | "+", ".join(x["species_categories"])+" | "+" | ".join(mark(k) for k in ["battle_front_normal","battle_back_normal","battle_front_shiny","battle_back_shiny","pc_icon_normal","pc_icon_shiny","overworld_normal","overworld_shiny"])+" |")
lines += ["","## Règles et réserves","",
"- Les formes Gigamax sont exclues du catalogue et du contrôle.",
"- Les objets, capacités, talents, attaques et noms de fichiers sans enregistrement GameData::Species ne sont pas comptés comme Pokémon.",
"- Les correspondances de fichiers sont basées sur les noms internes ; l'identité visuelle et les animations doivent encore être vérifiées.",
"- Les données sources sont décodées en lecture seule. Aucun sprite manquant n'est inventé et aucune intégration moteur n'est déclarée."]
(OUT/"REUNION_DX_CUSTOM_SPECIES_AUDIT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(f"Species records: {len(species_records)}; custom: {len(custom_records)}; Paradox category: {len(paradox_species)}; EBDX battle paradox records: {len(ebdx_paradox)}; candidates: {len(rows)}; graphics: {len(asset_files)}")
