#!/usr/bin/env python3
"""Build complete, source-grounded playability dossiers for Pokémon Z originals and Re:Union Paradoxes."""
from __future__ import annotations
import csv,json,re,unicodedata
from pathlib import Path

ROOT=Path(".")
OUT=ROOT/"bibliotheque/01_POKEMON"
ZDIR=ROOT/"bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z"
PBS=ROOT/"bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/PBS/pokemon.txt"
REGISTRY=ROOT/"bibliotheque/01_POKEMON/CUSTOM_POKEMON_SPECIES_REGISTRY.json"
JUBILEE_MANIFEST=ROOT/"bibliotheque/01_POKEMON/fichiers/reunion-dx/REUNION_DX_PARADOX_IMPORT_MANIFEST.json"
Z_NAMES=["CEFIREON","MAIDIBLE","ZIPPECTRE","SOUNDOW","CHERRILIER","ROYALEON","GOURMAUS","HALCOMBATE","SERDUPLA","ZANGHOUL","FREYJYNX","FOBETO","CONSTELLAR","LUVOURNE","MAROLIER","SUDRASIL","AURETOSK"]
PARADOX_NAMES=["SOUFFLEMIRACLE","DANSEMIRAGE","REGNECROC","CROQUEVENIN","CRETEVELOCE","GENOMEDEFER","FORGE","FAUXDEFER","PLASMADEFER","IRONASSAULT","IRONSNIPER"]
STAT_NAMES=["HP","Attack","Defense","Speed","Special Attack","Special Defense"]
OFFICIAL_MOVES_CSV=ROOT/"work/pokeapi/moves.csv"

def load(path):
    p=Path(path)
    if not p.exists(): return None
    return json.loads(p.read_text(encoding="utf-8"))
def norm(s):
    t=unicodedata.normalize("NFKD",str(s or ""))
    return re.sub(r"[^A-Z0-9]","", "".join(c for c in t if not unicodedata.combining(c)).upper())
def walk(n,path="$"):
    yield n,path
    if isinstance(n,dict):
        for k,v in n.items(): yield from walk(v,path+"."+str(k))
    elif isinstance(n,list):
        for i,v in enumerate(n): yield from walk(v,f"{path}[{i}]")
def classes(doc,klass):
    if not doc:return []
    return [(x,p) for x,p in walk(doc.get("data",{}),doc.get("source","$")) if isinstance(x,dict) and x.get("__class__")==klass]
def attrs(obj): return obj.get("__attributes__",{}) if isinstance(obj,dict) else {}
def parse_pbs(path):
    out=[]; cur=None
    for line in Path(path).read_text(encoding="utf-8-sig").replace("\r","").splitlines():
        m=re.match(r"^\[(\d+)\]$",line.strip())
        if m:
            if cur: out.append(cur)
            cur={"id":int(m.group(1)),"fields":{}}
        elif cur and "=" in line:
            k,v=line.split("=",1);cur["fields"][k.strip()]=v.strip()
    if cur:out.append(cur)
    return out
def listcsv(s): return [x.strip() for x in str(s or "").split(",") if x.strip()]
def stats(s):
    vals=[int(x) for x in str(s or "").split(",") if x.strip().isdigit()]
    return dict(zip(STAT_NAMES,vals)) if len(vals)==6 else {"raw":s,"status":"unparsed"}
def int_or_none(value):
    try:return int(value)
    except (TypeError,ValueError):return None
def float_or_none(value):
    try:return float(value)
    except (TypeError,ValueError):return None
def z_metadata(p):
    ev=listcsv(p.get("EffortPoints"))
    ev_values=[int(x) for x in ev if x.isdigit()]
    ev_stats=["HP","Attack","Defense","Speed","Special Attack","Special Defense"]
    return {
      "growth_rate":p.get("GrowthRate"),
      "base_experience":int_or_none(p.get("BaseEXP")),
      "ev_yield":dict(zip(ev_stats,ev_values)) if len(ev_values)==6 else {"raw":p.get("EffortPoints"),"status":"unparsed"},
      "catch_rate":int_or_none(p.get("Rareness")),
      "friendship":int_or_none(p.get("Happiness")),
      "gender_ratio":p.get("GenderRate"),
      "egg_groups":listcsv(p.get("Compatibility")),
      "hatch_steps":int_or_none(p.get("StepsToHatch")),
      "height_m":float_or_none(p.get("Height")),
      "weight_kg":float_or_none(p.get("Weight")),
      "color":p.get("Color"),"habitat":p.get("Habitat"),
      "category":p.get("Kind"),"pokedex_entry":p.get("Pokedex"),
      "wild_held_items":{
        "common":p.get("WildItemCommon"),"uncommon":p.get("WildItemUncommon"),"rare":p.get("WildItemRare")
      },
      "evolution_source":p.get("Evolutions"),
      "forms_source":p.get("FormNames")
    }
def move_detail(key,move_map):
    return move_map.get(key,{"key":key,"status":"move_definition_missing"})
def ability_detail(key,ability_map):
    return ability_map.get(key,{"key":key,"status":"ability_definition_missing"})

# Pokémon Z: use the existing PBS and already extracted catalogs, never infer missing entries.
registry_doc=load(REGISTRY) or {}
registry_by_name={x.get("canonical_id"):x for x in registry_doc.get("species",[])}
pbs={x["fields"].get("InternalName"):x for x in parse_pbs(PBS) if x["fields"].get("InternalName")}
learn_rows=load(ZDIR/"APPRENTISSAGES_COMPLETS_POKEMON_Z.json") or []
abilities=load(ZDIR/"TALENTS.json") or []
moves=load(ZDIR/"CAPACITES.json") or []
tm_compat=load(ZDIR/"CT_COMPATIBILITE.json") or []
tm_inventory=load(ZDIR/"INVENTAIRE_CT_POKEMON_Z.json") or []
ability_map={x.get("key"):x for x in abilities}
move_map={x.get("key"):x for x in moves}
learn_map={x.get("pokemon"):x for x in learn_rows}
tm_map={}
for row in tm_compat:
    for name in row.get("pokemon",[]): tm_map.setdefault(name,[]).append(row.get("move"))
ct_by_species={}
for ct in tm_inventory:
    if not isinstance(ct,dict): continue
    for mon in ct.get("compatibility",[]) or []:
        ct_by_species.setdefault(mon,[]).append({"tm_label":ct.get("tm_label"),"move_key":ct.get("move_key"),"item_pbs_id":ct.get("item_pbs_id"),"item_name_source":ct.get("item_name_source")})
z_species=[]
for name in Z_NAMES:
    entry=pbs.get(name); p=entry["fields"] if entry else {}
    registry_entry=registry_by_name.get(name,{})
    l=learn_map.get(name,{})
    regular=listcsv(p.get("Abilities")) or l.get("regular_abilities",[])
    hidden=listcsv(p.get("HiddenAbility")) or l.get("hidden_abilities",[])
    level=l.get("level_up",[])
    egg=l.get("egg_moves",[])
    tutor=l.get("tutor_moves",[])
    machine=l.get("machine_moves",[])
    tm=sorted(set(tm_map.get(name,[])))
    custom_moves=sorted({m for m in [x.get("move") for x in level]+egg+tutor+machine+tm if m and m not in move_map})
    z_species.append({
      "internal_name":name,"display_name":p.get("Name"),"source":"Pokémon Z PBS + central extracted catalogues",
      "source_record_id":entry["id"] if entry else None,
      "types":[p.get("Type1"),p.get("Type2")] if p else [],
      "base_stats":stats(p.get("BaseStats")),"playability_metadata":z_metadata(p),
      "abilities":[ability_detail(x,ability_map) for x in regular],
      "hidden_abilities":[ability_detail(x,ability_map) for x in hidden],
      "level_up_moves":[{"level":x.get("level"),"move":x.get("move"),"definition":move_detail(x.get("move"),move_map)} for x in level],
      "egg_moves":[{"move":x,"definition":move_detail(x,move_map)} for x in egg],
      "tutor_moves":[{"move":x,"definition":move_detail(x,move_map)} for x in tutor],
      "machine_moves":[{"move":x,"definition":move_detail(x,move_map)} for x in machine],
      "tm_compatible_moves":[{"move":x,"definition":move_detail(x,move_map)} for x in tm],
      "tm_compatible_move_count":len(tm),"compatible_ct_count":len(ct_by_species.get(name,[])),"compatible_cts":ct_by_species.get(name,[]),
      "custom_move_candidates":custom_moves,
      "evolutions":p.get("Evolutions",""),
      "evolves_from":registry_entry.get("evolves_from",[]),
      "declared_forms":registry_entry.get("forms_declared",[]),
      "form_data_status":"form_names_declared_but_per_form_gameplay_data_not_found_in_PBS" if registry_entry.get("forms_declared") else "single_species_record",
      "asset_coverage":{k:registry_entry.get(k) for k in ["battle_sprites","pc_icons","overworld","footprint"] if k in registry_entry},
      "forms":p.get("FormNames",""),
      "source_fields":p,
      "coverage":{
       "types":"extracted" if p.get("Type1") else "missing",
       "capture_growth_breeding":"extracted" if all(p.get(k) for k in ["GrowthRate","Rareness","GenderRate","Compatibility","StepsToHatch"]) else "partial",
       "ev_yield":"extracted" if len(listcsv(p.get("EffortPoints")))==6 else "missing",
       "pokedex_metadata":"extracted" if p.get("Pokedex") else "missing",
       "base_stats":"extracted" if len(str(p.get("BaseStats","")).split(","))==6 else "missing",
       "abilities":"extracted" if regular else "missing",
       "level_up_moves":"extracted" if level else "missing",
       "tm_compatibility":"extracted" if name in tm_map else "no_compatibility_rows_found",
       "custom_move_effects":"requires_script_validation"
      }
    })

# Re:Union: Ruby Marshal dumps are decoded to plain JSON objects by the existing safe decoder.
decoded={}
for fn in ["species.dat","moves.dat","abilities.dat","types.dat","pokemon.ebdx","messages_french.dat_game.dat","items.dat"]:
    decoded[fn]=load(fn+".json")
species_nodes=classes(decoded["species.dat"],"GameData::Species")
move_nodes=classes(decoded["moves.dat"],"GameData::Move")
ability_nodes=classes(decoded["abilities.dat"],"GameData::Ability")
type_nodes=classes(decoded["types.dat"],"GameData::Type")
item_nodes=classes(decoded["items.dat"],"GameData::Item")
move_by_key={str(attrs(o).get("id") or attrs(o).get("real_name") or ""):attrs(o) for o,_ in move_nodes}
with OFFICIAL_MOVES_CSV.open(encoding="utf-8-sig",newline="") as f:
    official_move_ids={norm(row["identifier"]) for row in csv.DictReader(f)}
MOVE_ALIASES={"FAINTATTACK":"FEINTATTACK"}
ability_by_key={str(attrs(o).get("id") or attrs(o).get("real_name") or ""):attrs(o) for o,_ in ability_nodes}
type_by_key={str(attrs(o).get("id") or attrs(o).get("real_name") or ""):attrs(o) for o,_ in type_nodes}
item_records=[{"path":p,"attributes":attrs(o)} for o,p in item_nodes]
def index_by_base(nodes):
    result={}
    for obj,path in nodes:
        a=attrs(obj); base=str(a.get("species") or a.get("id") or "").upper()
        if base: result.setdefault(base,[]).append({"path":path,"attributes":a})
    return result
species_index=index_by_base(species_nodes)
ebdx_index={}
for obj,path in walk((decoded["pokemon.ebdx"] or {}).get("data",{}),"pokemon.ebdx"):
    if isinstance(obj,dict):
        a=attrs(obj)
        if a: ebdx_index.setdefault(norm(path.split(".")[-1]),[]).append({"path":path,"class":obj.get("__class__"),"attributes":a})
reunion=[]
for name in PARADOX_NAMES:
    records=species_index.get(name,[])
    registry_entry=registry_by_name.get(name,{})
    chosen=next((x for x in records if str(x["attributes"].get("form",0)) in ("0","None")),records[0] if records else None)
    a=chosen["attributes"] if chosen else {}
    ab_keys=a.get("abilities",[]) or []
    learnset={k:a.get(k) for k in ["moves","level_up_moves","egg_moves","compatible_moves","tutor_moves","machine_moves","tm_moves"] if k in a}
    related_moves=[]
    for k,v in learnset.items():
        for token in (v if isinstance(v,list) else []):
            mk=str(token[-1]) if isinstance(token,(list,tuple)) and token else str(token)
            if mk:
                related_moves.append({"source_field":k,"entry":token,"move":mk,"definition":move_by_key.get(mk) or move_by_key.get(norm(mk))})
    tutor_keys=set(a.get("tutor_moves") or [])
    tm_items=[]
    for item in item_records:
        ia=item["attributes"]
        item_id=str(ia.get("id") or "")
        item_name=str(ia.get("real_name") or "")
        move_id=str(ia.get("move") or ia.get("move_id") or ia.get("machine_move") or "")
        if move_id and move_id in tutor_keys and (item_id.upper().startswith("TM") and item_id[2:].isdigit()):
            tm_items.append({"item_id":item_id,"name":item_name,"move":move_id,"source_path":item["path"]})
    level_keys=sorted({str(x[-1]) for x in (a.get("moves") or []) if isinstance(x,(list,tuple)) and x})
    custom_move_candidates=[{"move":k,"definition":move_by_key.get(k) or move_by_key.get(norm(k))} for k in level_keys if MOVE_ALIASES.get(norm(k),norm(k)) not in official_move_ids]
    reunion.append({
      "internal_name":name,"display_name":a.get("real_name"),"source":"Re:Union DX species.dat / moves.dat / abilities.dat / types.dat / pokemon.ebdx",
      "source_record_path":chosen["path"] if chosen else None,
      "types":a.get("types"),"base_stats":a.get("base_stats") or a.get("baseStats") or a.get("stats"),
      "playability_metadata":{
        "ev_yield":a.get("evs"),"base_experience":a.get("base_exp"),"growth_rate":a.get("growth_rate"),
        "gender_ratio":a.get("gender_ratio"),"catch_rate":a.get("catch_rate"),"friendship":a.get("happiness"),
        "egg_groups":a.get("egg_groups"),"hatch_steps":a.get("hatch_steps"),"height":a.get("height"),"weight":a.get("weight"),
        "color":a.get("color"),"shape":a.get("shape"),"habitat":a.get("habitat"),"generation":a.get("generation"),
        "category":a.get("real_category"),"pokedex_entry":a.get("real_pokedex_entry"),
        "wild_held_items":{"common":a.get("wild_item_common"),"uncommon":a.get("wild_item_uncommon"),"rare":a.get("wild_item_rare")},
        "incense":a.get("incense"),"offspring":a.get("offspring")
      },
      "sunset_arise_target_rules": (
        {
          "capture": "capturable",
          "target_catch_rate": "to_be_balanced",
          "source_catch_rate": a.get("catch_rate"),
          "source_rate_must_not_be_reused_as_target": True
        } if name == "GENOMEDEFER" else {
          "capture": "not_decided_from_source_data",
          "target_catch_rate": "not_decided"
        }
      ),
      "abilities":[{"id":x,"definition":ability_by_key.get(str(x)) or ability_by_key.get(norm(x))} for x in ab_keys],
      "evolutions":a.get("evolutions"),"evolves_from":registry_entry.get("evolves_from",[]),
      "declared_forms":registry_entry.get("forms_declared",[]),
      "form_data_status":"form_names_declared_but_per_form_gameplay_data_not_found_in_PBS" if registry_entry.get("forms_declared") else "single_species_record",
      "asset_coverage":{k:registry_entry.get(k) for k in ["battle_sprites","pc_icons","overworld","footprint"] if k in registry_entry},
      "forms":[{"form":x["attributes"].get("form"),"form_id":x["attributes"].get("id"),"form_name":x["attributes"].get("real_form_name")} for x in records],
      "pokedex_entry":a.get("real_pokedex_entry"),"learnset_fields":learnset,"resolved_move_references":related_moves,"custom_move_candidates":custom_move_candidates,"machine_compatibility_items":tm_items,
      "ebdx_records":ebdx_index.get(name,[]),
      "raw_species_attributes":a,
      "coverage":{
        "species_record":"extracted" if chosen else "missing",
        "capture_growth_breeding":"extracted" if all(a.get(k) is not None for k in ["growth_rate","catch_rate","gender_ratio","egg_groups","hatch_steps"]) else "partial",
        "ev_yield":"extracted" if a.get("evs") is not None else "missing",
        "pokedex_metadata":"extracted" if a.get("real_pokedex_entry") else "missing",
        "types":"extracted" if a.get("types") else "missing",
        "base_stats":"extracted" if (a.get("base_stats") or a.get("baseStats") or a.get("stats")) else "requires_field_mapping",
        "abilities":"extracted" if ab_keys else "missing",
        "learnset":"extracted" if learnset else "requires_field_mapping",
        "signature_move_effects":"requires_move_script_validation",
        "tm_compatibility":"item_move_mapping_extracted" if tm_items else "tutor_moves_preserved; CT_item_mapping_pending"
      }
    })
# The import manifest explicitly identifies the ten additional original entries.
# A broader "Jubilee" source category also contains ordinary species (e.g. Togekiss);
# those are not silently promoted into the custom-species candidate list.
jubilee_manifest=load(JUBILEE_MANIFEST) or {}
jubilee_candidate_names=set(jubilee_manifest.get("additional_original_species",[]))
jubilee_category_names={
    name for name,records in species_index.items()
    if any(norm(x["attributes"].get("real_category"))=="JUBILEE" for x in records)
}
jubilee_names=sorted(
    name for name in jubilee_candidate_names
    if name in species_index and name in jubilee_category_names
)
jubilee_category_non_candidates=sorted(jubilee_category_names-jubilee_candidate_names)
reunion_jubilee=[]
for name in jubilee_names:
    records=species_index.get(name,[])
    chosen=next((x for x in records if str(x["attributes"].get("form",0)) in ("0","None")),records[0] if records else None)
    a=chosen["attributes"] if chosen else {}
    ab_keys=a.get("abilities",[]) or []
    learnset={k:a.get(k) for k in ["moves","level_up_moves","egg_moves","compatible_moves","tutor_moves","machine_moves","tm_moves"] if k in a}
    related_moves=[]
    for k,v in learnset.items():
        for token in (v if isinstance(v,list) else []):
            mk=str(token[-1]) if isinstance(token,(list,tuple)) and token else str(token)
            if mk:
                related_moves.append({"source_field":k,"entry":token,"move":mk,"definition":move_by_key.get(mk) or move_by_key.get(norm(mk))})
    tutor_keys=set(a.get("tutor_moves") or [])
    tm_items=[]
    for item in item_records:
        ia=item["attributes"]
        item_id=str(ia.get("id") or "")
        move_id=str(ia.get("move") or ia.get("move_id") or ia.get("machine_move") or "")
        if move_id and move_id in tutor_keys and item_id.upper().startswith("TM") and item_id[2:].isdigit():
            tm_items.append({"item_id":item_id,"name":str(ia.get("real_name") or ""),"move":move_id,"source_path":item["path"]})
    level_keys=sorted({str(x[-1]) for x in (a.get("moves") or []) if isinstance(x,(list,tuple)) and x})
    custom_move_candidates=[{"move":k,"definition":move_by_key.get(k) or move_by_key.get(norm(k))} for k in level_keys if MOVE_ALIASES.get(norm(k),norm(k)) not in official_move_ids]
    reunion_jubilee.append({
      "internal_name":name,"display_name":a.get("real_name"),"source_category":a.get("real_category"),
      "source":"Re:Union DX species.dat / moves.dat / abilities.dat / types.dat / pokemon.ebdx",
      "source_record_path":chosen["path"] if chosen else None,
      "forms":[{"form":x["attributes"].get("form"),"form_id":x["attributes"].get("id"),"form_name":x["attributes"].get("real_form_name")} for x in records],
      "types":a.get("types"),"base_stats":a.get("base_stats") or a.get("baseStats") or a.get("stats"),
      "playability_metadata":{
        "ev_yield":a.get("evs"),"base_experience":a.get("base_exp"),"growth_rate":a.get("growth_rate"),
        "gender_ratio":a.get("gender_ratio"),"catch_rate":a.get("catch_rate"),"friendship":a.get("happiness"),
        "egg_groups":a.get("egg_groups"),"hatch_steps":a.get("hatch_steps"),"height":a.get("height"),"weight":a.get("weight"),
        "color":a.get("color"),"shape":a.get("shape"),"habitat":a.get("habitat"),"generation":a.get("generation"),
        "category":a.get("real_category"),"pokedex_entry":a.get("real_pokedex_entry"),
        "wild_held_items":{"common":a.get("wild_item_common"),"uncommon":a.get("wild_item_uncommon"),"rare":a.get("wild_item_rare")},
        "incense":a.get("incense"),"offspring":a.get("offspring")
      },
      "abilities":[{"id":x,"definition":ability_by_key.get(str(x)) or ability_by_key.get(norm(x))} for x in ab_keys],
      "hidden_abilities":a.get("hidden_abilities",[]),
      "learnset_fields":learnset,"resolved_move_references":related_moves,
      "custom_move_candidates":custom_move_candidates,"machine_compatibility_items":tm_items,
      "ebdx_records":ebdx_index.get(name,[]),"raw_species_attributes":a,
      "coverage":{
        "species_record":"extracted" if chosen else "missing",
        "capture_growth_breeding":"extracted" if all(a.get(k) is not None for k in ["growth_rate","catch_rate","gender_ratio","egg_groups","hatch_steps"]) else "partial",
        "ev_yield":"extracted" if a.get("evs") is not None else "missing",
        "pokedex_metadata":"extracted" if a.get("real_pokedex_entry") else "missing",
        "types":"extracted" if a.get("types") else "missing",
        "base_stats":"extracted" if (a.get("base_stats") or a.get("baseStats") or a.get("stats")) else "requires_field_mapping",
        "abilities":"extracted" if ab_keys else "missing",
        "learnset":"extracted" if learnset else "requires_field_mapping",
        "signature_move_effects":"requires_move_script_validation",
        "tm_compatibility":"item_move_mapping_extracted" if tm_items else "tutor_moves_preserved; CT_item_mapping_pending"
      }
    })

payload={
 "title":"Pokémon Sunset Arise — dossier de jouabilité des espèces originales",
 "scope":{"pokemon_z_count":len(z_species),"reunion_paradox_count":len(reunion),"reunion_jubilee_review_candidates":len(reunion_jubilee),"jubilee_category_non_candidate_records":len(jubilee_category_non_candidates),"total_playability_dossiers":len(z_species)+len(reunion),"gigantamax":"explicitly excluded"},
 "method":"Extraction statique des PBS/catalogues Pokémon Z et des données Ruby Marshal Re:Union DX décodées sans exécuter le jeu. Les descriptions ne sont pas considérées comme preuve de l'effet exécuté.",
 "pokemon_z":z_species,"reunion_paradoxes":reunion,"reunion_jubilee_review_candidates":reunion_jubilee,"reunion_jubilee_category_non_candidates":jubilee_category_non_candidates,"reunion_tm_item_catalog":[{"path":x["path"],"attributes":x["attributes"]} for x in item_records if str(x["attributes"].get("id","")).upper().startswith("TM") and str(x["attributes"].get("id",""))[2:].isdigit()],
 "limitations":[
  "Les métadonnées de capture, croissance, élevage, EV, expérience, dimensions, habitat, entrées Pokédex et objets tenus sont maintenant extraites lorsque les sources les fournissent.",
  "Les effets des capacités et talents personnalisés doivent être confirmés dans les scripts de combat et callbacks.",
  "Les champs Ruby Marshal Re:Union sont conservés bruts si leur structure exacte reste à mapper.",
  "Les CT compatibles sont listées comme capacités machine-compatibles; la correspondance numéro/objet CT doit être rapprochée de l'inventaire d'objets.",
  "Aucune capacité ou talent manquant n'est inventé; les champs absents restent explicitement signalés."
 ]
}
(OUT/"CUSTOM_SPECIES_PLAYABILITY_DOSSIERS.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# Dossiers de jouabilité — 28 espèces personnalisées","",
f"- Pokémon Z : **{len(z_species)}/17 fiches produites**",
f"- Paradoxes Re:Union DX : **{len(reunion)}/11 fiches produites**",
f"- Créations originales du manifeste Re:Union classées Jubilee : **{len(reunion_jubilee)}/10**",
f"- Entrées non candidates également étiquetées Jubilee dans la source : **{len(jubilee_category_non_candidates)}**",
"- Gigamax : **exclu**",
f"- Métadonnées capture/croissance/élevage/EV/Pokédex : **{sum(1 for x in z_species+reunion if x['coverage'].get('capture_growth_breeding')=='extracted' and x['coverage'].get('ev_yield')=='extracted' and x['coverage'].get('pokedex_metadata')=='extracted')}/28 espèces complètes dans les sources**",
f"- Origines évolutives Pokémon Z documentées : **{sum(1 for x in z_species if x.get('evolves_from'))}/17**",
f"- Espèces Pokémon Z avec formes déclarées : **{sum(1 for x in z_species if x.get('declared_forms'))}**",
"",
"## Pokémon Z — données jouables extraites","",
"| Espèce | Types | Talents | Capacités niveau | CT | Capture source | Croissance | Groupes d'œufs | Évolue depuis | Formes |",
"|---|---|---:|---:|---:|---|---|---|---|---|"]
for x in z_species:
    meta=x["playability_metadata"]
    origins=", ".join(y.get("from_display_name",y.get("from_internal_name","?")) for y in x.get("evolves_from",[])) or "—"
    forms=", ".join(x.get("declared_forms",[])) or "—"
    lines.append(f"| {x['display_name'] or x['internal_name']} | {'/'.join([t for t in x['types'] if t])} | {len(x['abilities'])+len(x['hidden_abilities'])} | {len(x['level_up_moves'])} | {x['compatible_ct_count']} | {meta.get('catch_rate') if meta.get('catch_rate') is not None else '—'} | {meta.get('growth_rate') or '—'} | {', '.join(meta.get('egg_groups') or []) or '—'} | {origins} | {forms} |")
lines += ["","> Sudrasil et Auretosk ont 0 CT dans cette extraction parce qu'aucune ligne de compatibilité n'a été trouvée pour eux dans le PBS. Ce zéro décrit une lacune de source à vérifier, pas une preuve qu'ils ne peuvent apprendre aucune CT.","","## Paradoxes Re:Union DX — données jouables extraites","",
"| Espèce | Types | Stats | Talents | Capacités niveau | CT | Capacité personnalisée | Capture source | Croissance | Élevage |",
"|---|---|---:|---:|---:|---:|---|---:|---|---|"]
for x in reunion:
    meta=x["playability_metadata"]
    custom=", ".join(m.get("move","?") for m in x.get("custom_move_candidates",[])) or "—"
    lines.append(f"| {x['display_name'] or x['internal_name']} | {'/'.join(x['types'] or [])} | {'oui' if x['base_stats'] else 'à mapper'} | {len(x['abilities'])+len(x['raw_species_attributes'].get('hidden_abilities',[]))} | {len(x['raw_species_attributes'].get('moves') or [])} | {len(x['machine_compatibility_items'])} | {custom} | {meta.get('catch_rate') if meta.get('catch_rate') is not None else '—'} | {meta.get('growth_rate') or '—'} | {', '.join(meta.get('egg_groups') or []) or '—'} |")
lines += ["","**Règle Sunset Arise — Génome-de-fer :** il sera capturable dans Sunset Arise. Le taux source Re:Union DX de 0 reste conservé uniquement comme donnée du jeu d'origine ; le taux cible est à équilibrer et ne doit pas être réglé à 0.","","## Re:Union DX — entrées Jubilee à examiner séparément","",
"| ID interne | Nom source | Types | Stats | Talents | Enregistrements de forme | Capture source | État données |",
"|---|---|---|---|---:|---|---:|---|"]
for x in reunion_jubilee:
    meta=x["playability_metadata"]
    stat_status="oui" if x["base_stats"] else "à mapper"
    form_record_count=len(x["forms"])
    lines.append(f"| {x['internal_name']} | {x['display_name'] or '—'} | {'/'.join(x['types'] or [])} | {stat_status} | {len(x['abilities'])+len(x['hidden_abilities'])} | {form_record_count} | {meta.get('catch_rate') if meta.get('catch_rate') is not None else '—'} | {x['coverage']['species_record']} |")
lines += ["","> Ces dix entrées proviennent du champ `additional_original_species` du manifeste graphique Re:Union. Les autres entrées de catégorie Jubilee sont exclues de cette liste de créations candidates et restent consignées séparément dans le JSON.","",f"- Entrées de catégorie Jubilee non candidates : {', '.join(jubilee_category_non_candidates) or 'aucune'}","","> Ces entrées restent un lot de revue : leur présence dans la catégorie source Jubilee ne suffit pas à les sélectionner comme espèces/formes jouables de Sunset Arise.","","> Dans le JSON, `tm_compatible_move_count` compte les capacités présentes dans la table de compatibilité PBS ; `compatible_ct_count` compte uniquement les objets CT effectivement reliés à ces capacités dans `items.txt`. La colonne CT du tableau utilise ce second décompte.","","## Contenu complet des fiches JSON",
"",
"- Statistiques de base, types, talents normaux/cachés et descriptions source.",
"- Capacités par niveau avec niveau d'apprentissage et définitions : type, catégorie, puissance, précision, PP, cible, priorité, chance d'effet, flags, code de fonction et description.",
"- Capacités d'œuf, de tuteur et machine/CT ; compatibilités CT rapprochées des objets source quand disponibles.",
"- Métadonnées de capture, croissance, expérience de base, EV, amitié, genre, groupes d'œufs, éclosion, dimensions, couleur, habitat, catégorie, Pokédex et objets tenus.",
"- Évolutions entrantes et formes déclarées réconciliées avec le registre central ; état des sprites/icônes/overworld reporté depuis ce registre.",
"- Données brutes Re:Union conservées pour permettre un audit ultérieur ; aucun champ source n'est remplacé par une supposition.",
"",
"## Vérifications restantes avant intégration",
"",
"- Confirmer dans les scripts/callbacks les effets exécutés des talents personnalisés et des capacités à function_code spécifique ; les descriptions seules ne suffisent pas.",
"- Pour Cherrilier et Gourmaus, récupérer les données de gameplay propres à chaque forme : les noms de formes sont connus, mais aucune fiche PBS distincte par forme n’a été trouvée dans le fichier audité.",
"- Vérifier les compatibilités CT par forme et les objets CT réellement actifs dans la version source de Re:Union.",
"- Résoudre les éventuelles ressources graphiques manquantes et les formes qui ont des variantes de données.",
"- Ces fiches constituent la référence de bibliothèque ; elles ne signifient pas que les espèces sont déjà intégrées au moteur."] 
(OUT/"CUSTOM_SPECIES_PLAYABILITY_DOSSIERS.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(f"Built playability dossiers: {len(z_species)} Pokémon Z + {len(reunion)} Re:Union Paradoxes.")
