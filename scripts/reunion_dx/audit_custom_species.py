#!/usr/bin/env python3
"""Read-only inventory of custom Re:Union DX species and their available graphics."""
from __future__ import annotations
import csv, json, re
from pathlib import Path

ROOT = Path(".")
DATA_DIR = ROOT / "assets/reunion-dx/data/source"
GRAPHICS = ROOT / "assets/reunion-dx/library/Graphics"
OUT = ROOT / "bibliotheque/01_POKEMON"
OFFICIAL = ROOT / "work/pokeapi/pokemon_species.csv"
KNOWN_PARADOX = ["SOUFFLEMIRACLE","DANSEMIRAGE","REGNECROC","CROQUEVENIN","CRETEVELOCE","GENOMEDEFER","FORGE","FAUXDEFER","PLASMADEFER","IRONASSAULT","IRONSNIPER"]
KNOWN_OTHER = ["IRONFAREWELL","CLONEDEFER","COUVETERREUR","CROQUEVIE","ECHODEFER","BOBINEDEFER","CRACHETOXINE","RONGEFUREUR","DENTDEFER","EXPX24"]
GMAX = re.compile(r"(?:GMAX|GIGANTAMAX|GIGAMAX|_GMAX)(?:$|[_-])", re.I)

def norm(s): return re.sub(r"[^A-Z0-9]", "", str(s).upper())
def strings(node, path="$"):
    if isinstance(node, dict):
        for k,v in node.items():
            yield from strings(v, path + "." + str(k))
    elif isinstance(node, list):
        for i,v in enumerate(node):
            yield from strings(v, f"{path}[{i}]")
    elif isinstance(node, str):
        yield node, path

def find_paradox_records(node, path="$", out=None):
    if out is None: out=[]
    if isinstance(node, dict):
        vals={str(k).lower():v for k,v in node.items()}
        cats=[v for k,v in vals.items() if "paradox" in str(v).lower() or "category" in k or "pokedex" in k]
        if any("paradox" in str(v).lower() for v in cats):
            out.append({"path":path,"record":node})
        for k,v in node.items(): find_paradox_records(v, path+"."+str(k), out)
    elif isinstance(node,list):
        for i,v in enumerate(node): find_paradox_records(v, f"{path}[{i}]", out)
    return out

def load_json_dump(filename):
    p=Path(filename)
    return json.loads(p.read_text(encoding="utf-8"))

decoded=[]
for p in [Path("species.dat.json"), Path("pokemon.ebdx.json")]:
    decoded.append(load_json_dump(p.name))
if len(decoded) < 2:
    raise SystemExit("Expected decoded species.dat and pokemon.ebdx JSON dumps.")

official=set()
with OFFICIAL.open(encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f): official.add(norm(row["identifier"]))

all_strings=[]
for item in decoded: all_strings.extend(strings(item.get("data",{}), item.get("source","$")))
asset_files=[p for p in GRAPHICS.rglob("*") if p.is_file() and p.suffix.lower() in {".png",".gif",".webp"}]
asset_stems={}
for p in asset_files:
    stem=norm(p.stem)
    if not GMAX.search(p.stem):
        asset_stems.setdefault(stem,[]).append(p)

# Names confirmed by both source data inspection and current graphics; keep broader name candidates for manual review.
candidate_names=set(KNOWN_PARADOX+KNOWN_OTHER)
for value,_ in all_strings:
    n=norm(value)
    if n and n in asset_stems and n not in official and len(n)>=4 and not GMAX.search(value):
        candidate_names.add(n)

categories={
 "battle_front_normal": re.compile(r"/EBDX/Battlers/Front/",re.I),
 "battle_back_normal": re.compile(r"/EBDX/Battlers/Back/",re.I),
 "battle_front_shiny": re.compile(r"/EBDX/Battlers/FrontShiny/",re.I),
 "battle_back_shiny": re.compile(r"/EBDX/Battlers/BackShiny/",re.I),
 "pc_icon_normal": re.compile(r"/Pokemon/Icons/",re.I),
 "pc_icon_shiny": re.compile(r"/Pokemon/Icons shiny/",re.I),
 "overworld_normal": re.compile(r"/Characters/Followers/",re.I),
 "overworld_shiny": re.compile(r"/Characters/Followers shiny/",re.I),
}
rows=[]
for name in sorted(candidate_names):
    found=asset_stems.get(norm(name),[])
    paths=[p.as_posix() for p in found]
    row={"internal_name":name,"official_species_name_match":norm(name) in official,
         "gigantamax_excluded":bool(GMAX.search(name)),"asset_files":paths}
    for label,rx in categories.items():
        row[label]=any(rx.search("/"+p.as_posix().replace("\\","/")) for p in found)
    rows.append(row)

paradox_records=[]
for item in decoded:
    paradox_records.extend(find_paradox_records(item.get("data",{}), item.get("source","$")))
payload={
 "title":"Re:Union DX — audit automatisé des créations et ressources graphiques",
 "source_files":[{"source":x["source"],"bytes":x["bytes"],"root_class":x["root_class"]} for x in decoded],
 "official_reference":"PokeAPI pokemon_species.csv (pinned by workflow)",
 "paradox_category_record_count":len(paradox_records),
 "paradox_category_records":paradox_records,
 "candidate_count":len(rows),
 "candidates":rows,
 "graphics_file_count":len(asset_files),
 "policy":{"gigantamax":"excluded","source_files":"read-only","library_copy":"not performed by this audit; missing assets are reported, not fabricated"},
 "limitations":["The report preserves the exact serialized record paths for manual interpretation.","A matching filename is not proof of species identity or correct animation; dimensions and visual content still require validation.","The official-name comparison is name-based and requires review for aliases/forms."]
}
(OUT/"REUNION_DX_CUSTOM_SPECIES_AUDIT.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# Re:Union DX — audit automatisé des créations originales","",
       f"- Fichiers sources décodés : **{len(decoded)}**",
       f"- Enregistrements portant une catégorie Paradoxe : **{len(paradox_records)}**",
       f"- Noms candidats à vérifier : **{len(rows)}**",
       f"- Fichiers graphiques examinés : **{len(asset_files)}**","",
       "| Nom interne | Officiel ? | Face | Dos | Face shiny | Dos shiny | Icône PC | Icône shiny | Overworld | Overworld shiny |",
       "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
for x in rows:
    def mark(k): return "oui" if x[k] else "non"
    lines.append("| "+x["internal_name"]+" | "+("oui" if x["official_species_name_match"] else "non")+" | "+ " | ".join(mark(k) for k in ["battle_front_normal","battle_back_normal","battle_front_shiny","battle_back_shiny","pc_icon_normal","pc_icon_shiny","overworld_normal","overworld_shiny"])+" |")
lines += ["","## Réserves","",
          "- Les formes Gigamax sont exclues du catalogue et ignorées par le contrôle.",
          "- Les correspondances de noms sont un premier filtre ; vérifier l'identité visuelle, les formes, les dimensions et les animations.",
          "- Les données sources sont décodées en lecture seule ; aucun fichier source n'est modifié.",
          "- Ce rapport ne crée pas artificiellement les sprites manquants et n'annonce pas une intégration moteur."]
(OUT/"REUNION_DX_CUSTOM_SPECIES_AUDIT.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(f"Decoded {len(decoded)} files; {len(paradox_records)} Paradox-category records; {len(rows)} candidates; {len(asset_files)} graphics.")
