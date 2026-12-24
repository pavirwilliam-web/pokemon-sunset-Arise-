#!/usr/bin/env python3
"""Search existing asset trees for alternative files matching custom Pokemon species.
This report is read-only, excludes known imports and ambiguous numeric-only matches.
"""
from __future__ import annotations
import json,re
from pathlib import Path

ROOT=Path(".")
REG=ROOT/"bibliotheque/01_POKEMON/CUSTOM_POKEMON_SPECIES_REGISTRY.json"
ZIDX=ROOT/"bibliotheque/01_POKEMON/POKEMON_Z_EXCLUSIVES_INDEX.json"
ZICON=ROOT/"bibliotheque/01_POKEMON/POKEMON_Z_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json"
OUT=ROOT/"bibliotheque/01_POKEMON"
SEARCH_ROOTS=[
 ROOT/"assets/pokemon",
 ROOT/"assets/pokemon-z",
 ROOT/"assets/reunion-dx/library/Graphics",
 ROOT/"bibliotheque/01_POKEMON/fichiers",
]
EXTS={".png",".gif",".webp"}
def norm(s): return re.sub(r"[^A-Z0-9]","",str(s).upper())
reg=json.loads(REG.read_text(encoding="utf-8"))
zidx=json.loads(ZIDX.read_text(encoding="utf-8"))
zicon=json.loads(ZICON.read_text(encoding="utf-8"))
known_paths=set()
for species in zidx["original_exclusive_species"]:
    for asset in species.get("battler_assets",[]):
        known_paths.add(asset.get("source_path","")); known_paths.add(asset.get("library_copy_path",""))
for asset in zicon.get("files",[]):
    known_paths.add(asset.get("source_path","")); known_paths.add(asset.get("destination_path",""))
for species in reg["species"]:
    for asset in species.get("asset_files",[]):
        known_paths.add(asset.get("source","")); known_paths.add(asset.get("library",""))
for species in reg.get("review_candidates",[]):
    for asset in species.get("asset_files",[]):
        known_paths.add(asset.get("source","")); known_paths.add(asset.get("library",""))
targets=[]
for s in zidx["original_exclusive_species"]:
    targets.append({"id":s["internal_name"],"name":s["name"],"source":"Pokemon Z","aliases":[s["internal_name"]],"numeric_id":s["pokemon_z_id"],"missing":[k for k,v in s.get("battler_coverage",{}).items() if not v]+[k for k,v in s.get("pc_icon_coverage",{}).items() if not v]+(["footprint"] if not s.get("footprint_file") else [])+(["overworld"] if not s.get("overworld_follower_files") else [])})
for s in reg["species"]:
    if s["source_game"]!="Pokemon ReUnion DX": continue
    targets.append({"id":s["canonical_id"],"name":s["display_name"],"source":"Pokemon ReUnion DX","aliases":[s["canonical_id"]],"missing":s.get("missing_categories",[])})
for s in reg.get("review_candidates",[]):
    targets.append({"id":s["canonical_id"],"name":s["display_name"],"source":"ReUnion Jubilee review","aliases":[s["canonical_id"]],"missing":[k for k,v in {**{f"battle_{a}":b for a,b in s.get("battle_sprites",{}).items()},**{f"pc_{a}":b for a,b in s.get("pc_icons",{}).items()},**{f"overworld_{a}":b for a,b in s.get("overworld",{}).items()}}.items() if not v]})

files=[]
for base in SEARCH_ROOTS:
    if not base.exists(): continue
    for p in base.rglob("*"):
        if p.is_file() and p.suffix.lower() in EXTS:
            files.append(p)
indexed=[]
for t in targets:
    aliases={norm(x) for x in t["aliases"]+[t["id"]]}
    matches=[]
    for p in files:
        if norm(p.stem) in aliases and p.as_posix() not in known_paths:
            matches.append(p.as_posix())
    indexed.append({
      "id":t["id"],"name":t["name"],"source":t["source"],
      "missing_categories":t.get("missing",[]),
      "exact_name_matches":sorted(set(matches)),
      "match_count":len(set(matches))
    })
payload={
 "title":"Custom Pokemon — search for additional sprite files outside known imports",
 "method":"Exact normalized filename stem matching across selected asset/library trees, excluding every already indexed source and library copy. Numeric national IDs are deliberately not treated as matches because Pokemon Z reuses official Pokédex numbers.",
 "search_roots":[x.as_posix() for x in SEARCH_ROOTS],
 "image_files_scanned":len(files),
 "targets":indexed,
 "totals":{
  "target_count":len(indexed),
  "targets_with_exact_name_matches":sum(bool(x["exact_name_matches"]) for x in indexed),
  "targets_without_exact_name_matches":sum(not x["exact_name_matches"] for x in indexed)
 }
}
(OUT/"CUSTOM_POKEMON_ALTERNATIVE_ASSET_SEARCH.json").write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=[
 "# Recherche d’autres sprites existants — Pokémon personnalisés",
 "",
 f"- Fichiers image examinés : **{len(files)}**",
 f"- Espèces/candidats examinés : **{len(indexed)}**",
 f"- Cibles avec correspondance exacte par nom : **{payload['totals']['targets_with_exact_name_matches']}**",
 "",
 "Les identifiants numériques seuls sont volontairement exclus : les numéros Pokémon Z chevauchent des espèces officielles et pourraient produire de faux positifs.",
 "",
 "| Cible | Source | Fichiers supplémentaires exacts |",
 "|---|---|---:|"
]
for x in indexed:
    lines.append(f"| {x['name']} | {x['source']} | {x['match_count']} |")
lines += ["","## Correspondances trouvées",""]
for x in indexed:
    if x["exact_name_matches"]:
        lines.append(f"### {x['name']}")
        lines.extend(f"- {p}" for p in x["exact_name_matches"])
        lines.append("")
lines += [
 "## Limites",
 "",
 "- Une correspondance de nom n’est pas une validation visuelle ni une autorisation de réutilisation.",
 "- Les fichiers déjà indexés comme sources ou copies de bibliothèque sont exclus des résultats ; seuls les chemins supplémentaires sont listés.",
 "- Aucune ressource n’est copiée, modifiée ou générée par cette recherche."
]
(OUT/"CUSTOM_POKEMON_ALTERNATIVE_ASSET_SEARCH.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print(json.dumps(payload["totals"],ensure_ascii=False))
