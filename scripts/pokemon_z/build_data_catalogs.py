#!/usr/bin/env python3
"""Generate readable catalogs from Pokémon Z PBS source files."""
from pathlib import Path
import csv, json, re
ROOT=Path(__file__).resolve().parents[2]
SRC=ROOT/"assets/pokemon-z/source-data/PBS"
OUT=ROOT/"bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z"
OUT.mkdir(parents=True,exist_ok=True)
def readcsv(n):
    with (SRC/n).open(encoding="utf-8-sig",newline="") as f:return list(csv.reader(f))
def table(headers, data):
    esc=lambda x:str(x if x is not None else "").replace("|","\\|").replace("\n"," ")
    return ["| "+" | ".join(headers)+" |","|"+"|".join("---" for _ in headers)+"|"]+["| "+" | ".join(esc(v) for v in r)+" |" for r in data]
# Abilities: ID, internal key, localized name, description.
abilities=[{"id":int(r[0]),"key":r[1],"name":r[2],"description":r[3]} for r in readcsv("abilities.txt") if len(r)>=4 and r[0].strip().isdigit()]
(OUT/"TALENTS.json").write_text(json.dumps(abilities,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# Catalogue des talents — Pokémon Z v2.19.0","",f"Entrées PBS lues : {len(abilities)}. Noms et descriptions reproduits depuis PBS/abilities.txt, sans réécriture.",""]
lines+=table(["ID","Identifiant","Nom source","Description source"],[[a["id"],a["key"],a["name"],a["description"]] for a in abilities])
(OUT/"TALENTS.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
# Moves: retain source columns and their original technical codes.
moves=[]
for r in readcsv("moves.txt"):
    if len(r)>=14 and r[0].strip().isdigit():
        moves.append({"id":int(r[0]),"key":r[1],"name":r[2],"function_code":r[3],"power":r[4],"type":r[5],"category":r[6],"accuracy":r[7],"pp":r[8],"effect_chance":r[9],"target":r[10],"priority":r[11],"flags":r[12],"description":r[13],"raw_fields":r})
(OUT/"CAPACITES.json").write_text(json.dumps(moves,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# Catalogue des capacités — Pokémon Z v2.19.0","",f"Entrées PBS lues : {len(moves)}. Descriptions conservées depuis PBS/moves.txt ; codes techniques reportés sans interprétation spéculative.",""]
lines+=table(["ID","Identifiant","Nom source","Type","Catégorie","Puissance","Précision","PP","Effet %","Priorité","Code effet","Description source"],[[m[k] for k in ["id","key","name","type","category","power","accuracy","pp","effect_chance","priority","function_code","description"]] for m in moves])
(OUT/"CAPACITES.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
# Parse species records and level-up learnsets from PBS/pokemon.txt.
pokemon=[]; cur=None
for raw in (SRC/"pokemon.txt").read_text(encoding="utf-8-sig").splitlines():
    s=raw.strip()
    if not s or s.startswith("#"):continue
    if re.fullmatch(r"\[\d+\]",s):
        if cur:pokemon.append(cur)
        cur={"pbs_id":int(s[1:-1]),"fields":{}}
    elif cur and "=" in s:
        k,v=s.split("=",1);cur["fields"][k.strip()]=v.strip()
if cur:pokemon.append(cur)
learn=[]; summaries=[]
for p in pokemon:
    f=p["fields"]; vals=f.get("Moves","").split(","); pairs=[]
    for i in range(0,len(vals)-1,2):
        if vals[i].strip().isdigit():
            pair={"level":int(vals[i]),"move":vals[i+1].strip()};pairs.append(pair)
            learn.append([p["pbs_id"],f.get("Name",""),f.get("InternalName",""),pair["level"],pair["move"],"level"])
    summaries.append({"pbs_id":p["pbs_id"],"name":f.get("Name",""),"key":f.get("InternalName",""),"abilities":f.get("Abilities","").split(",") if f.get("Abilities") else [],"hidden_ability":f.get("HiddenAbility",""),"level_up":pairs,"egg_moves":[x for x in f.get("EggMoves","").split(",") if x],"tutor_moves":[x for x in f.get("TutorMoves","").split(",") if x],"machine_moves":[x for x in f.get("MachineMoves","").split(",") if x],"raw_moves_field":f.get("Moves","")})
(OUT/"APPRENTISSAGES_POKEMON.json").write_text(json.dumps(summaries,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# Apprentissages des Pokémon — Pokémon Z v2.19.0","",f"Sections Pokémon lues : {len(pokemon)}. Table issue des couples niveau/capacité du champ Moves de PBS/pokemon.txt. Autres champs conservés dans le JSON.",""]
lines+=table(["ID PBS","Nom source","Identifiant","Niveau","Capacité","Méthode"],learn)
(OUT/"APPRENTISSAGES_POKEMON.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
# Items: preserve all raw columns; do not guess undocumented numeric field labels.
items=[]
for r in readcsv("items.txt"):
    if len(r)>=4 and r[0].strip().isdigit():
        items.append({"id":int(r[0]),"key":r[1],"name":r[2],"plural_name":r[3],"raw_fields":r,"description":next((x.strip('"') for x in r[4:] if len(x.strip('"'))>35), "")})
(OUT/"OBJETS.json").write_text(json.dumps(items,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# Catalogue des objets — Pokémon Z v2.19.0","",f"Entrées PBS lues : {len(items)}. Les colonnes brutes sont conservées dans le JSON ; les champs numériques ne sont pas renommés sans schéma confirmé.",""]
lines+=table(["ID","Identifiant","Nom source","Nom pluriel source","Description extraite"],[[x["id"],x["key"],x["name"],x["plural_name"],x["description"]] for x in items])
(OUT/"OBJETS.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
# TM compatibility sections: [MOVE_KEY], then comma-separated species keys.
tm=[]; section=None
for raw in (SRC/"tm.txt").read_text(encoding="utf-8-sig").splitlines():
    s=raw.strip()
    if not s or s.startswith("#"):continue
    if s.startswith("[") and s.endswith("]"):section=s[1:-1]
    elif section:tm.append({"move":section,"pokemon":[x.strip() for x in s.split(",") if x.strip()]})
(OUT/"CT_COMPATIBILITE.json").write_text(json.dumps(tm,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# CT et compatibilité Pokémon — Pokémon Z v2.19.0","",f"Sections de compatibilité lues : {len(tm)}. Chaque section associe une capacité à des identifiants Pokémon.",""]
lines+=table(["CT / capacité","Nombre de Pokémon","Identifiants Pokémon"],[[x["move"],len(x["pokemon"]),", ".join(x["pokemon"])] for x in tm])
(OUT/"CT_COMPATIBILITE.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
# Cross-file referential integrity checks.
move_keys={m["key"] for m in moves}; species_keys={p["fields"].get("InternalName","") for p in pokemon}
unknown_tm_moves=sorted({x["move"] for x in tm}-move_keys)
unknown_tm_species=sorted({s for x in tm for s in x["pokemon"]}-species_keys)
unknown_learn=sorted({x[4] for x in learn}-move_keys)
report={"source_version":"Pokémon Z v2.19.0","counts":{"abilities":len(abilities),"moves":len(moves),"pokemon_sections":len(pokemon),"items":len(items),"tm_sections":len(tm),"level_up_learn_entries":len(learn)},"checks":{"duplicate_ability_ids":len(abilities)-len({x["id"] for x in abilities}),"duplicate_move_ids":len(moves)-len({x["id"] for x in moves}),"duplicate_item_ids":len(items)-len({x["id"] for x in items}),"unknown_tm_move_keys":unknown_tm_moves,"unknown_tm_species_keys":unknown_tm_species,"unknown_level_up_move_keys":unknown_learn},"notes":["PBS sources are preserved unchanged under assets/pokemon-z/source-data/.","Checks cover cross-references inside the extracted PBS files only.","This does not prove completeness against every Pokémon franchise release.","Runtime scripts and binary RXDATA/DAT behavior are not interpreted by this parser."]}
(OUT/"RAPPORT_CONTROLES.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# Rapport de contrôles croisés — Pokémon Z v2.19.0","","## Volumes"]+[f"- {k} : **{v}**" for k,v in report["counts"].items()]
lines+=["","## Cohérence des identifiants",f"- IDs talents en doublon : {report['checks']['duplicate_ability_ids']}",f"- IDs capacités en doublon : {report['checks']['duplicate_move_ids']}",f"- IDs objets en doublon : {report['checks']['duplicate_item_ids']}",f"- Capacités CT non résolues : {len(unknown_tm_moves)}",f"- Pokémon CT non résolus : {len(unknown_tm_species)}",f"- Capacités d’apprentissage par niveau non résolues : {len(unknown_learn)}"]
for title,vals in [("Capacités CT non résolues",unknown_tm_moves),("Pokémon CT non résolus",unknown_tm_species),("Capacités apprises non résolues",unknown_learn)]:
    lines+=["","### "+title]+([f"- {v}" for v in vals] if vals else ["- Aucun."])
lines+=["","## Limites"]+[f"- {x}" for x in report["notes"]]
(OUT/"RAPPORT_CONTROLES.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(json.dumps(report["counts"],ensure_ascii=False))
