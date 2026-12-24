#!/usr/bin/env python3
"""Species-level audit of Re:Union DX source records and graphics, excluding Gigantamax."""
from __future__ import annotations
import csv,json,re,hashlib,shutil,unicodedata
from pathlib import Path
GRAPHICS=Path("assets/reunion-dx/library/Graphics")
LIBRARY_GRAPHICS=Path("bibliotheque/01_POKEMON/fichiers/reunion-dx/Graphics")
IMPORT_MANIFEST=Path("bibliotheque/01_POKEMON/REUNION_DX_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json")
OUT=Path("bibliotheque/01_POKEMON")
OFFICIAL_CSV=Path("work/pokeapi/pokemon_species.csv")
KNOWN_PARADOX=["SOUFFLEMIRACLE","DANSEMIRAGE","REGNECROC","CROQUEVENIN","CRETEVELOCE","GENOMEDEFER","FORGE","FAUXDEFER","PLASMADEFER","IRONASSAULT","IRONSNIPER"]
KNOWN_OTHER=["IRONFAREWELL","CLONEDEFER","COUVETERREUR","CROQUEVIE","ECHODEFER","BOBINEDEFER","CRACHETOXINE","RONGEFUREUR","DENTDEFER","EXPX24"]
GMAX=re.compile(r"(?:GMAX|GIGANTAMAX|GIGAMAX)(?:$|[_-])",re.I)
GMAX_PATH=re.compile(r"(?:GMAX|GIGANTAMAX|GIGAMAX)",re.I)
ALIASES={"FORGEDEFER":"FORGE","REGNESABRE":"REGNECROC","NIDORANFE":"NIDORANF","NIDORANMA":"NIDORANM"}
def norm(s):
    text=unicodedata.normalize("NFKD",str(s))
    text="".join(ch for ch in text if not unicodedata.combining(ch))
    return re.sub(r"[^A-Z0-9]","",text.upper())
def walk(node,path="$"):
    yield node,path
    if isinstance(node,dict):
        for k,v in node.items(): yield from walk(v,path+"."+str(k))
    elif isinstance(node,list):
        for i,v in enumerate(node): yield from walk(v,f"{path}[{i}]")
def load_dump(p): return json.loads(Path(p).read_text(encoding="utf-8"))
decoded=[load_dump("species.dat.json"),load_dump("pokemon.ebdx.json")]
with OFFICIAL_CSV.open(encoding="utf-8-sig",newline="") as f:
    official={norm(row["identifier"]) for row in csv.DictReader(f)}
def canonical(name): return ALIASES.get(norm(name),norm(name))
species_records=[]
for obj,path in walk(decoded[0].get("data",{}),decoded[0].get("source","species.dat")):
    if not isinstance(obj,dict) or obj.get("__class__")!="GameData::Species": continue
    a=obj.get("__attributes__",{})
    base=a.get("species") or a.get("id")
    unique=a.get("id") or base
    if not isinstance(base,str) or not a.get("real_name"): continue
    species_records.append({
      "internal_name":base,"form_id":unique,"display_name":a.get("real_name"),
      "category":a.get("real_category"),"form":a.get("form"),
      "form_name":a.get("real_form_name"),"pbs_file_suffix":a.get("pbs_file_suffix"),
      "types":a.get("types",[]),"evolutions":a.get("evolutions",[]),
      "pokedex_entry":a.get("real_pokedex_entry"),"flags":a.get("flags",[]),"abilities":a.get("abilities",[]),
      "source_record_path":path,"official_species_name_match":canonical(base) in official
    })
unique={}
for x in species_records: unique[(norm(x["internal_name"]),str(x["form"]),norm(x["form_id"]))]=x
species_records=list(unique.values())
custom_records=[x for x in species_records if not x["official_species_name_match"] and not GMAX.search(x["internal_name"]) and ALIASES.get(norm(x["internal_name"]),norm(x["internal_name"])) not in official]
# Keep official species with non-base forms in a separate review queue; they are not new species by default.
def is_gigantamax_record(x):
    return any(GMAX.search(str(x.get(k,""))) for k in ("internal_name","form_id","display_name","form_name","category"))
gigantamax_excluded_forms=[x for x in species_records if is_gigantamax_record(x)]
custom_form_records=[x for x in species_records if x["official_species_name_match"] and str(x.get("form")) not in ("0","None","") and norm(x["form_id"])!=norm(x["internal_name"]) and not is_gigantamax_record(x)]
paradox_species=[x for x in custom_records if str(x.get("category","")).strip().lower()=="paradoxe" or str(x.get("category","")).strip().lower()=="paradox"]
custom_targets={norm(x["internal_name"]) for x in custom_records}
evolution_incoming={}
for source_record in species_records:
    for evo in source_record.get("evolutions",[]) or []:
        if isinstance(evo,(list,tuple)) and evo:
            target=norm(evo[0])
            if target in custom_targets:
                evolution_incoming.setdefault(target,[]).append({
                    "from_internal_name":source_record["internal_name"],
                    "from_display_name":source_record["display_name"],
                    "method":evo[1] if len(evo)>1 else None,
                    "parameter":evo[2] if len(evo)>2 else None,
                    "source_is_official":source_record["official_species_name_match"]
                })
custom_species_names={norm(x["internal_name"]) for x in custom_records}
custom_evolution_sources=[]
for x in species_records:
    for evo in x.get("evolutions",[]) or []:
        if isinstance(evo,(list,tuple)) and evo and norm(evo[0]) in custom_species_names:
            custom_evolution_sources.append({"source_species":x["internal_name"],"source_form_id":x["form_id"],"source_display_name":x["display_name"],"target_custom_species":norm(evo[0]),"evolution_data":evo,"source_record_path":x["source_record_path"]})
custom_species_outgoing_evolutions=[]
for x in custom_records:
    for evo in x.get("evolutions",[]) or []:
        if isinstance(evo,(list,tuple)) and evo:
            custom_species_outgoing_evolutions.append({"source_custom_species":norm(x["internal_name"]),"display_name":x["display_name"],"target_species":norm(evo[0]),"evolution_data":evo,"source_record_path":x["source_record_path"]})
paradox_text=[]
ebdx_paradox_names=set()
for node,path in walk(decoded[1].get("data",{}),decoded[1].get("source","pokemon.ebdx")):
    if isinstance(node,str) and "paradox" in node.lower():
        paradox_text.append({"path":path,"value":node[:300]})
        match=re.search(r"pokemon\.ebdx\.([A-Z0-9_]+)\.__pk__",path,re.I)
        if match and node.strip().lower()=="battle paradox pokemon" and canonical(match.group(1)) not in official: ebdx_paradox_names.add(match.group(1).upper())
    elif isinstance(node,dict):
        for k,v in node.items():
            if "paradox" in str(k).lower() or (isinstance(v,str) and "paradox" in v.lower()):
                paradox_text.append({"path":path,"field":str(k),"value":str(v)[:300]})
assets=[p for p in GRAPHICS.rglob("*") if p.is_file() and p.suffix.lower() in {".png",".gif",".webp"}]
gigantamax_excluded_assets=sorted(p.as_posix() for p in GRAPHICS.rglob("*") if p.is_file() and GMAX_PATH.search(p.as_posix()))
gigantamax_central_assets=sorted(p.as_posix() for p in LIBRARY_GRAPHICS.rglob("*") if p.is_file() and GMAX_PATH.search(p.as_posix())) if LIBRARY_GRAPHICS.exists() else []
asset_map={}
for p in assets:
    if GMAX_PATH.search(p.as_posix()): continue
    asset_map.setdefault(norm(p.stem),[]).append(p)
records_by_name={}
for x in species_records: records_by_name.setdefault(norm(x["internal_name"]),[]).append(x)
candidate_names={norm(x["internal_name"]) for x in custom_records}
candidate_names.update(norm(x) for x in KNOWN_PARADOX)
candidate_names.update(ebdx_paradox_names)
candidate_names={x for x in candidate_names if x in records_by_name or x in {norm(n) for n in KNOWN_PARADOX} or x in ebdx_paradox_names}

def aliases_for_species(name):
    aliases={name}
    for record in records_by_name.get(name,[]):
        for field in ("display_name","form_id"):
            value=record.get(field)
            if value:
                aliases.add(norm(value))
    return sorted(x for x in aliases if x)

def matched_assets_for_species(name):
    matches={}
    for alias in aliases_for_species(name):
        for path in asset_map.get(alias,[]):
            matches[path.as_posix()]={"path":path,"alias":alias}
    return matches

def file_sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

LIBRARY_GRAPHICS.mkdir(parents=True,exist_ok=True)
import_manifest_files=[]
for name in sorted(candidate_names):
    for match in matched_assets_for_species(name).values():
        source=match["path"]
        matched_alias=match["alias"]
        relative=source.relative_to(GRAPHICS)
        destination=LIBRARY_GRAPHICS/relative
        digest=file_sha(source)
        if destination.exists() and file_sha(destination)!=digest:
            raise SystemExit(f"Refusing to overwrite mismatched ReUnion graphics file: {destination}")
        if not destination.exists():
            destination.parent.mkdir(parents=True,exist_ok=True)
            shutil.copy2(source,destination)
        if file_sha(destination)!=digest:
            raise SystemExit(f"ReUnion graphics copy verification failed: {destination}")
        path_text=source.as_posix()
        if "/EBDX/Battlers/" in path_text: category="battle"
        elif "/Pokemon/Icons/" in path_text: category="pc_icon"
        elif "Followers shiny" in path_text: category="overworld_follower_shiny"
        elif "/Followers/" in path_text: category="overworld_follower"
        elif "/Characters/" in path_text: category="character_sprite"
        else: category="other_graphics"
        import_manifest_files.append({
          "species_internal_name":name,"matched_asset_alias":matched_alias,"source":source.as_posix(),
          "destination":destination.as_posix(),"size_bytes":source.stat().st_size,
          "sha256":digest,"category":category,"library_copy_status":"matching"
        })
import_manifest={
 "title":"Re:Union DX — ressources graphiques des espèces personnalisées",
 "source_root":GRAPHICS.as_posix(),"destination_root":LIBRARY_GRAPHICS.as_posix(),
 "species_count":len(candidate_names),"file_count":len(import_manifest_files),
 "all_library_copies_match":all(x["library_copy_status"]=="matching" for x in import_manifest_files),
 "category_counts":{cat:sum(1 for x in import_manifest_files if x["category"]==cat) for cat in sorted({x["category"] for x in import_manifest_files})},
 "files":import_manifest_files
}
IMPORT_MANIFEST.write_text(json.dumps(import_manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

categories={
 "battle_front_normal":re.compile(r"/EBDX/Battlers/Front/",re.I),
 "battle_back_normal":re.compile(r"/EBDX/Battlers/Back/",re.I),
 "battle_front_shiny":re.compile(r"/EBDX/Battlers/FrontShiny/",re.I),
 "battle_back_shiny":re.compile(r"/EBDX/Battlers/BackShiny/",re.I),
 "pc_icon_normal":re.compile(r"/Pokemon/Icons/",re.I),
 "pc_icon_shiny":re.compile(r"/Pokemon/Icons shiny/",re.I),
 "overworld_normal":re.compile(r"/Characters/Followers/",re.I),
 "overworld_shiny":re.compile(r"/Characters/Followers shiny/",re.I)}
rows=[]
for name in sorted(candidate_names):
    matched=matched_assets_for_species(name)
    found=[x["path"] for x in matched.values()]
    src=records_by_name.get(name,[])
    rows_for_name=[x for x in src if not x["official_species_name_match"]]
    rows.append({
      "internal_name":name,
      "display_names":sorted({str(x["display_name"]) for x in rows_for_name}),
      "categories":sorted({str(x["category"]) for x in rows_for_name}),
      "form_ids":sorted({str(x["form_id"]) for x in rows_for_name}),
      "types":sorted({"/".join(x["types"]) for x in rows_for_name if x["types"]}),
      "evolutions":sorted({json.dumps(x["evolutions"],ensure_ascii=False) for x in rows_for_name}),
      "evolves_from":evolution_incoming.get(name,[]),
      "pokedex_entries":sorted({str(x.get("pokedex_entry") or "") for x in rows_for_name}),
      "asset_files":[p.as_posix() for p in found],\n      "matched_asset_aliases":{alias:[p.as_posix() for p in asset_map.get(alias,[])] for alias in aliases_for_species(name) if asset_map.get(alias,[])},
      "library_graphics_files":[x["destination"] for x in import_manifest_files if x["species_internal_name"]==name],
      "library_graphics_copy_status":"matching" if all(x["library_copy_status"]=="matching" for x in import_manifest_files if x["species_internal_name"]==name) else "missing_or_mismatch",
      **{label:any(rx.search("/"+p.as_posix()) for p in found) for label,rx in categories.items()}
    })
payload={
 "title":"Re:Union DX — espèces originales et couverture graphique",
 "source_files":[{"source":x["source"],"bytes":x["bytes"],"root_class":x["root_class"]} for x in decoded],
 "official_reference":"PokeAPI pokemon_species.csv pinned in workflow",
 "species_records_decoded":len(species_records),
 "custom_species_record_count":len(custom_records),
 "custom_species_unique_count":len(custom_species_names),
 "custom_evolution_relationships":custom_evolution_sources,
 "custom_species_outgoing_evolutions":custom_species_outgoing_evolutions,
 "paradox_custom_species_count":len({norm(x["internal_name"]) for x in paradox_species}|ebdx_paradox_names),
 "paradox_names_from_species_dat":sorted({norm(x["internal_name"]) for x in paradox_species}),
 "paradox_names_from_ebdx":sorted(ebdx_paradox_names),
 "paradox_custom_species_names_union":sorted({norm(x["internal_name"]) for x in paradox_species}|ebdx_paradox_names),
 "paradox_custom_species":paradox_species,
 "custom_species_evolution_incoming":evolution_incoming,
 "official_species_custom_form_review_count":len(custom_form_records),
 "official_species_custom_form_review":custom_form_records,
 "gigantamax_excluded_form_count":len(gigantamax_excluded_forms),
 "gigantamax_excluded_forms":gigantamax_excluded_forms,
 "gigantamax_excluded_asset_count":len(gigantamax_excluded_assets),
 "gigantamax_excluded_assets":gigantamax_excluded_assets,
 "gigantamax_central_asset_count":len(gigantamax_central_assets),
 "gigantamax_central_assets":gigantamax_central_assets,
 "paradox_mentions_in_ebdx":paradox_text,
 "candidate_count":len(rows),"candidates":rows,
 "graphics_file_count":len(assets),"library_graphics_import_count":len(import_manifest_files),"library_graphics_import_manifest":IMPORT_MANIFEST.as_posix(),"all_library_graphics_copies_match":import_manifest["all_library_copies_match"],"gigantamax_excluded":True,
 "notes":["Species identity is compared using GameData::Species#species, not the per-form #id; this prevents official forms such as ABOMASNOW1 from being miscounted as new species.",
 "Nonzero forms of official species are listed separately for review and are not automatically treated as original species.",
 "Gigantamax forms and graphics are excluded by form label or any GMAX/GIGAMAX path marker; original source files remain untouched and are not copied to the central Pokémon library.",
 "Only species records are used to identify original Pokémon; items, moves, abilities and arbitrary filenames are excluded.",
 "Filename matches indicate physical presence only; visual identity, dimensions, frames and animations remain to be checked."]
}
(OUT/"REUNION_DX_CUSTOM_SPECIES_AUDIT.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# Re:Union DX — espèces originales et couverture graphique","",
f"- Enregistrements GameData::Species décodés : **{len(species_records)}**",
f"- Espèces personnalisées distinctes : **{len({norm(x['internal_name']) for x in custom_records})}**",
f"- Créations Paradoxe identifiées par union species.dat + pokemon.ebdx : **{len({norm(x['internal_name']) for x in paradox_species}|ebdx_paradox_names)}**",
f"- Formes non-base de Pokémon officiels à examiner séparément : **{len(custom_form_records)} enregistrements**",
f"- Formes Gigamax explicitement exclues des données : **{len(gigantamax_excluded_forms)}**",
f"- Fichiers Gigamax repérés dans la bibliothèque source mais exclus du miroir central : **{len(gigantamax_excluded_assets)} source(s) / {len(gigantamax_central_assets)} copiée(s)**",
f"- Noms personnalisés classés Battle Paradox Pokemon dans pokemon.ebdx : **{len(ebdx_paradox_names)}**",
f"- Fichiers graphiques examinés : **{len(assets)}**",
f"- Ressources graphiques copiées et SHA-256 vérifiées dans la bibliothèque : **{len(import_manifest_files)}**","",
"| Nom interne | Nom affiché | Catégorie | Face | Dos | Face shiny | Dos shiny | Icône PC | Icône PC shiny | Overworld | Overworld shiny |",
"|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
for x in rows:
    mark=lambda k:"oui" if x[k] else "non"
    lines.append("| "+x["internal_name"]+" | "+", ".join(x["display_names"])+" | "+", ".join(x["categories"])+" | "+" | ".join(mark(k) for k in ["battle_front_normal","battle_back_normal","battle_front_shiny","battle_back_shiny","pc_icon_normal","pc_icon_shiny","overworld_normal","overworld_shiny"])+" |")
lines += ["","## Évolutions et branches personnalisées","",
 f"- Évolutions entrantes depuis une espèce existante vers une création : **{len(custom_evolution_sources)}**",
 f"- Évolutions déclarées par une création personnalisée : **{len(custom_species_outgoing_evolutions)}**",""]
for evo in custom_evolution_sources:
    lines.append("- {} ({}) → {} : {}".format(evo["source_display_name"],evo["source_species"],evo["target_custom_species"],evo["evolution_data"]))
for evo in custom_species_outgoing_evolutions:
    lines.append("- {} ({}) → {} : {}".format(evo["display_name"],evo["source_custom_species"],evo["target_species"],evo["evolution_data"]))
lines += ["","## Formes originales de Pokémon officiels","",
"Les enregistrements de formes non-base sont conservés dans le JSON avec leur identifiant, nom de forme et catégorie. Ils ne sont pas encore promus comme nouvelles espèces : il faut les comparer au catalogue des formes officielles et vérifier leurs relations de forme.",
"",
"## Règles et réserves","",
"- Gigamax est exclu des candidats et des fichiers examinés.",
"- Les noms internes de base sont utilisés pour distinguer une espèce d'une simple forme.",
"- Les mentions Paradoxe trouvées dans pokemon.ebdx sont conservées avec leur chemin exact pour classifier la structure EBDX.",
"- Les correspondances de fichiers sont des contrôles de présence, pas une validation visuelle/animation.",
"- Les données sources sont décodées en lecture seule ; aucun sprite manquant n'est inventé et aucune intégration moteur n'est déclarée."]
(OUT/"REUNION_DX_CUSTOM_SPECIES_AUDIT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(f"Species records {len(species_records)}; custom species {len({norm(x['internal_name']) for x in custom_records})}; Paradox {len({norm(x['internal_name']) for x in paradox_species})}; official form review {len(custom_form_records)}; EBDX Paradox mentions {len(paradox_text)}; graphics {len(assets)}")
