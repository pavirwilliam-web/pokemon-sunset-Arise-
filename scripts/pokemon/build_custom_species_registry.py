#!/usr/bin/env python3
"""Build the current source-traceable roster of Pokémon Z originals and ReUnion Paradox.
This is regenerated after source audits publish their latest manifests.
"""
from __future__ import annotations
import json, hashlib
from pathlib import Path

ROOT=Path(".")
POKEZ=ROOT/"bibliotheque/01_POKEMON/POKEMON_Z_EXCLUSIVES_INDEX.json"
REUNION=ROOT/"bibliotheque/01_POKEMON/REUNION_DX_CUSTOM_SPECIES_AUDIT.json"
REUNION_MANIFEST=ROOT/"bibliotheque/01_POKEMON/REUNION_DX_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json"
POKEZ_ICON_MANIFEST=ROOT/"bibliotheque/01_POKEMON/POKEMON_Z_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json"
OUT=ROOT/"bibliotheque/01_POKEMON"

def load(p):
    if not p.is_file(): raise SystemExit(f"Required input missing: {p}")
    return json.loads(p.read_text(encoding="utf-8"))

def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()

z=load(POKEZ)
r=load(REUNION)
rm=load(REUNION_MANIFEST)
zim=load(POKEZ_ICON_MANIFEST)
registry=[]

for s in z["original_exclusive_species"]:
    pbs=s.get("pbs_data",{})
    registry.append({
      "canonical_id":s["internal_name"],
      "display_name":s["name"],
      "source_game":"Pokemon Z",
      "classification":"original_species",
      "creation_type":"new_evolution" if s.get("evolves_from") else "original_species",
      "types":s.get("types",[]),
      "pokemon_z_id":s.get("pokemon_z_id"),
      "forms_declared":s.get("form_names",[]),
      "evolution_data":pbs.get("Evolutions",""),
      "evolves_from":s.get("evolves_from",[]),
      "battle_sprites":s.get("battler_coverage",{}),
      "battle_files":[{"source":x["source_path"],"library":x["library_copy_path"],"sha256":x["sha256"],"copy_status":x["library_copy_status"]} for x in s.get("battler_assets",[])],
      "pc_icons":s.get("pc_icon_coverage",{}),
      "pc_icon_files":s.get("pc_icon_files",[]),
      "pc_icon_library_copy_status":s.get("pc_icon_library_copy_status"),
      "footprint":s.get("footprint_file"),
      "overworld_files":s.get("overworld_follower_files",[]),
      "overworld_character_candidates":s.get("overworld_character_candidates",[]),
      "missing_battle_categories":s.get("missing_battler_categories",[]),
      "missing_pc_icon_categories":[k for k,v in s.get("pc_icon_coverage",{}).items() if not v],
      "forms_need_review":len(s.get("form_names",[]))>1,
      "notes":[
        "All four battle poses are not yet guaranteed; consult coverage fields.",
        "No evolution relation is declared in the current PBS record." if not pbs.get("Evolutions") else "PBS evolution data is retained verbatim.",
      ]
    })

candidate_by_name={x["internal_name"]:x for x in r.get("candidates",[])}
species_by_name={x["internal_name"]:x for x in r.get("paradox_custom_species",[])}
manifest_files={x["source"]:x for x in rm.get("files",[])}
for name in r.get("paradox_custom_species_names_union",[]):
    c=candidate_by_name.get(name,{})
    s=species_by_name.get(name,{})
    files=[]
    for source in c.get("asset_files",[]):
        rel=source.removeprefix("assets/reunion-dx/library/Graphics/")
        dest="bibliotheque/01_POKEMON/fichiers/reunion-dx/Graphics/"+rel
        entry=manifest_files.get(source)
        path=ROOT/dest
        source_path=ROOT/source
        exists=path.is_file()
        source_exists=source_path.is_file()
        actual_sha=sha(path) if exists else None
        source_sha=sha(source_path) if source_exists else None
        expected_sha=entry.get("sha256") if entry else None
        files.append({"source":source,"library":dest,"exists":exists,"source_exists":source_exists,"sha256_manifest":expected_sha,"sha256_source":source_sha,"sha256_library":actual_sha,"copy_matches":bool(exists and source_exists and actual_sha==source_sha)})
    registry.append({
      "canonical_id":name,
      "display_name":(s.get("display_name") or (c.get("display_names") or [name])[0]),
      "source_game":"Pokemon ReUnion DX",
      "classification":"paradox_species",
      "creation_type":"paradox_custom_species",
      "classification_sources":{
        "species_dat_category":s.get("category"),
        "pokemon_ebdx_paradox_tag":name in r.get("paradox_names_from_ebdx",[])
      },
      "types":s.get("types") or ((c.get("types") or [""])[0].split("/") if c.get("types") else []),
      "battle_sprites":{
        "front_normal":c.get("battle_front_normal",False),
        "back_normal":c.get("battle_back_normal",False),
        "front_shiny":c.get("battle_front_shiny",False),
        "back_shiny":c.get("battle_back_shiny",False)
      },
      "pc_icons":{"normal":c.get("pc_icon_normal",False),"shiny":c.get("pc_icon_shiny",False)},
      "overworld":{"normal":c.get("overworld_normal",False),"shiny":c.get("overworld_shiny",False)},
      "asset_files":files,
      "central_library_files_verified":sum(x["copy_matches"] for x in files),
      "central_library_files_total":len(files),
      "evolutions":s.get("evolutions",[]),
      "evolves_from":c.get("evolves_from",[]),
      "missing_categories":[k for k,v in {
        "battle_front_normal":c.get("battle_front_normal",False),
        "battle_back_normal":c.get("battle_back_normal",False),
        "battle_front_shiny":c.get("battle_front_shiny",False),
        "battle_back_shiny":c.get("battle_back_shiny",False),
        "pc_icon_normal":c.get("pc_icon_normal",False),
        "pc_icon_shiny":c.get("pc_icon_shiny",False),
        "overworld_normal":c.get("overworld_normal",False),
        "overworld_shiny":c.get("overworld_shiny",False)
      }.items() if not v],
      "notes":["The classification includes the EBDX Paradox tag where species.dat category differs.","Gigantamax is excluded from the registry."]
    })

review_candidates=[]
for candidate in r.get("candidates",[]):
    if "Jubilee" not in candidate.get("categories",[]): continue
    source_files=candidate.get("asset_files",[])
    library_files=candidate.get("library_graphics_files",[])
    review_candidates.append({
      "canonical_id":candidate["internal_name"],
      "display_name":(candidate.get("display_names") or [candidate["internal_name"]])[0],
      "source_game":"Pokemon ReUnion DX",
      "classification":"non_paradox_jubilee_candidate_pending_review",
      "source_categories":candidate.get("categories",[]),
      "types":candidate.get("types",[]),
      "pokedex_entries":candidate.get("pokedex_entries",[]),
      "battle_sprites":{
        "front_normal":candidate.get("battle_front_normal",False),
        "back_normal":candidate.get("battle_back_normal",False),
        "front_shiny":candidate.get("battle_front_shiny",False),
        "back_shiny":candidate.get("battle_back_shiny",False)
      },
      "pc_icons":{"normal":candidate.get("pc_icon_normal",False),"shiny":candidate.get("pc_icon_shiny",False)},
      "overworld":{"normal":candidate.get("overworld_normal",False),"shiny":candidate.get("overworld_shiny",False)},
      "asset_files":[{"source":source,"library":library_files[i] if i<len(library_files) else None} for i,source in enumerate(source_files)],
      "library_graphics_copy_status":candidate.get("library_graphics_copy_status")
    })
review_candidates.sort(key=lambda x:x["canonical_id"])

registry.sort(key=lambda x:(x["source_game"],x["canonical_id"]))
summary={
 "title":"Pokémon Sunset Arise — registre des espèces originales Pokémon Z et Paradoxe ReUnion",
 "policy":{"gigantamax":"excluded","official_species":"not duplicated as new species","missing_assets":"reported, never fabricated","engine_integration":"not implied"},
 "counts":{
   "pokemon_z_original_species":sum(x["source_game"]=="Pokemon Z" for x in registry),
   "reunion_paradox_species":sum(x["source_game"]=="Pokemon ReUnion DX" for x in registry),
   "total_custom_species":len(registry),
   "reunion_jubilee_candidates_pending_review":len(review_candidates),
   "reunion_jubilee_full_battle_sets":sum(all(x["battle_sprites"].get(k,False) for k in ("front_normal","back_normal","front_shiny","back_shiny")) for x in review_candidates),
   "reunion_jubilee_pc_icon_normal":sum(bool(x["pc_icons"].get("normal")) for x in review_candidates),
   "reunion_jubilee_overworld_sets":sum(bool(x["overworld"].get("normal") and x["overworld"].get("shiny")) for x in review_candidates),
   "pokemon_z_species_with_missing_battle_sprites":sum(bool(x.get("missing_battle_categories")) for x in registry if x["source_game"]=="Pokemon Z"),
   "pokemon_z_evolution_relationships":sum(len(x.get("evolves_from",[])) for x in registry if x["source_game"]=="Pokemon Z"),
   "pokemon_z_species_with_evolution_origin":sum(bool(x.get("evolves_from")) for x in registry if x["source_game"]=="Pokemon Z"),
   "pokemon_z_species_with_multiple_declared_forms":sum(bool(x.get("forms_declared")) for x in registry if x["source_game"]=="Pokemon Z"),
   "reunion_paradox_with_missing_categories":sum(bool(x.get("missing_categories")) for x in registry if x["source_game"]=="Pokemon ReUnion DX"),
   "pokemon_z_full_battle_sets":sum(all(x.get("battle_sprites",{}).get(k,False) for k in ("front_normal","back_normal","front_shiny","back_shiny")) for x in registry if x["source_game"]=="Pokemon Z"),
   "pokemon_z_pc_icon_normal":sum(bool(x.get("pc_icons",{}).get("normal")) for x in registry if x["source_game"]=="Pokemon Z"),
   "pokemon_z_pc_icon_shiny":sum(bool(x.get("pc_icons",{}).get("shiny")) for x in registry if x["source_game"]=="Pokemon Z"),
   "pokemon_z_footprints":sum(bool(x.get("footprint")) for x in registry if x["source_game"]=="Pokemon Z"),
   "pokemon_z_overworld_species":sum(bool(x.get("overworld_files")) for x in registry if x["source_game"]=="Pokemon Z"),
   "pokemon_z_overworld_candidate_species":sum(bool(x.get("overworld_character_candidates")) for x in registry if x["source_game"]=="Pokemon Z"),
   "pokemon_z_overworld_candidate_files":sum(len(x.get("overworld_character_candidates",[])) for x in registry if x["source_game"]=="Pokemon Z"),
   "reunion_paradox_full_battle_sets":sum(all(x.get("battle_sprites",{}).get(k,False) for k in ("front_normal","back_normal","front_shiny","back_shiny")) for x in registry if x["source_game"]=="Pokemon ReUnion DX"),
   "reunion_paradox_pc_icon_normal":sum(bool(x.get("pc_icons",{}).get("normal")) for x in registry if x["source_game"]=="Pokemon ReUnion DX"),
   "reunion_paradox_pc_icon_shiny":sum(bool(x.get("pc_icons",{}).get("shiny")) for x in registry if x["source_game"]=="Pokemon ReUnion DX"),
   "reunion_paradox_overworld_species":sum(bool(x.get("overworld",{}).get("normal") and x.get("overworld",{}).get("shiny")) for x in registry if x["source_game"]=="Pokemon ReUnion DX"),
   "reunion_paradox_verified_asset_files":sum(x.get("central_library_files_verified",0) for x in registry if x["source_game"]=="Pokemon ReUnion DX"),
   "reunion_paradox_total_asset_files":sum(x.get("central_library_files_total",0) for x in registry if x["source_game"]=="Pokemon ReUnion DX"),
   "reunion_jubilee_candidates_pending_review":len(review_candidates),
   "reunion_jubilee_full_battle_sets":sum(all(x["battle_sprites"].get(k,False) for k in ("front_normal","back_normal","front_shiny","back_shiny")) for x in review_candidates),
   "reunion_jubilee_pc_icon_normal":sum(bool(x["pc_icons"].get("normal")) for x in review_candidates),
   "reunion_jubilee_overworld_sets":sum(bool(x["overworld"].get("normal") and x["overworld"].get("shiny")) for x in review_candidates)
 },
 "exclusions":{"gigantamax_included":False,"gigantamax_excluded_form_count":r.get("gigantamax_excluded_form_count",0),"gigantamax_excluded_asset_count":r.get("gigantamax_excluded_asset_count",0),"gigantamax_central_asset_count":r.get("gigantamax_central_asset_count",0)},
 "source_reports":[str(POKEZ),str(REUNION),str(REUNION_MANIFEST),str(POKEZ_ICON_MANIFEST)],
 "species":registry,
 "review_candidates":review_candidates
}
(OUT/"CUSTOM_POKEMON_SPECIES_REGISTRY.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=[
 "# Registre central — Pokémon originaux et Paradoxe",
 "",
 f"- Gigamax : **exclu** — {summary['exclusions']['gigantamax_excluded_form_count']} forme source et {summary['exclusions']['gigantamax_excluded_asset_count']} fichiers source écartés ; {summary['exclusions']['gigantamax_central_asset_count']} copié dans la bibliothèque Pokémon.",
 "- Les espèces officielles ne sont pas recréées comme nouvelles espèces.",
 "- Les créations Pokémon Z et les Paradoxes ReUnion sont inclus séparément.",
 "- Les ressources manquantes restent signalées ; aucune image n'est fabriquée.",
 "",
 f"- Pokémon originaux Pokémon Z : **{summary['counts']['pokemon_z_original_species']}**",
 f"- Pokémon Paradoxe ReUnion : **{summary['counts']['reunion_paradox_species']}**",
 f"- Total des espèces personnalisées listées : **{summary['counts']['total_custom_species']}**",
 f"- Pokémon Z : **{summary['counts']['pokemon_z_species_with_evolution_origin']}/17** ont une origine évolutive officielle (**{summary['counts']['pokemon_z_evolution_relationships']} relations**).",
 f"- Pokémon Z : **{summary['counts']['pokemon_z_full_battle_sets']}/17** séries de combat complètes ; icônes PC normales **{summary['counts']['pokemon_z_pc_icon_normal']}/17**, shiny **{summary['counts']['pokemon_z_pc_icon_shiny']}/17** ; empreintes **{summary['counts']['pokemon_z_footprints']}/17**, overworld validé **{summary['counts']['pokemon_z_overworld_species']}/17**.",
 f"- Candidats overworld Pokémon Z : **{summary['counts']['pokemon_z_overworld_candidate_files']} fichiers** sur **{summary['counts']['pokemon_z_overworld_candidate_species']} espèces**, mapping à confirmer.",
 f"- Paradoxes ReUnion : **{summary['counts']['reunion_paradox_full_battle_sets']}/11** séries de combat complètes ; icônes PC normales **{summary['counts']['reunion_paradox_pc_icon_normal']}/11**, shiny **{summary['counts']['reunion_paradox_pc_icon_shiny']}/11** ; overworld normal + shiny **{summary['counts']['reunion_paradox_overworld_species']}/11**.",
 f"- Copies des fichiers graphiques Paradoxe déjà classés dans la bibliothèque : **{summary['counts']['reunion_paradox_verified_asset_files']}/{summary['counts']['reunion_paradox_total_asset_files']}** vérifiées par comparaison des SHA-256.",
 "",
 "## Origine évolutive des créations Pokémon Z",
 "",
 "| Nouvelle espèce | Pokémon d’origine | Méthode | Paramètre |",
 "|---|---|---|---|"
]
for x in registry:
 if x["source_game"]!="Pokemon Z": continue
 for e in x.get("evolves_from",[]):
  lines.append("| "+" | ".join([x["display_name"],e.get("from_display_name",""),e.get("method",""),e.get("parameter","")])+" |")
lines += [
 "",
 "## Candidats overworld Pokémon Z",
 "",
 "Les sprites Graphics/Characters sont conservés séparément comme candidats tant que leur correspondance de forme n’est pas confirmée.",
 ""
]
candidate_count=0
for x in registry:
 if x["source_game"]!="Pokemon Z": continue
 for candidate in x.get("overworld_character_candidates",[]):
  candidate_count+=1
  lines.append(f"- {x['display_name']} ({x.get('pokemon_z_id')}) — {candidate['filename']} — {candidate.get('library_status','status à vérifier')} — mapping de forme non confirmé.")
if candidate_count==0:
 lines.append("- Aucun fichier Graphics/Characters Pokémon extrait pour le moment.")
lines += [
 "",
 "## Couverture des espèces Pokémon Z",
 "",
 "| Espèce | Face | Dos | Face shiny | Dos shiny | Icône PC | Icône PC shiny | Empreinte | Overworld |",
 "|---|---:|---:|---:|---:|---:|---:|---:|---:|"
]
for x in registry:
 if x["source_game"]!="Pokemon Z": continue
 b=x["battle_sprites"]; pc=x["pc_icons"]
 yes=lambda v:"oui" if v else "non"
 lines.append("| "+" | ".join([x["display_name"],yes(b.get("front_normal")),yes(b.get("back_normal")),yes(b.get("front_shiny")),yes(b.get("back_shiny")),yes(pc.get("normal")),yes(pc.get("shiny")),yes(bool(x.get("footprint"))),yes(bool(x.get("overworld_files")))])+" |")
lines += [
 "",
 "## Couverture des Paradoxes ReUnion",
 "",
 "| Espèce | Face | Dos | Face shiny | Dos shiny | Icône PC | Icône PC shiny | Overworld | Overworld shiny | Copies centrales vérifiées |",
 "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"
]
for x in registry:
 if x["source_game"]!="Pokemon ReUnion DX": continue
 b=x["battle_sprites"]; pc=x["pc_icons"]; ow=x["overworld"]
 yes=lambda v:"oui" if v else "non"
 lines.append("| "+" | ".join([x["display_name"],yes(b.get("front_normal")),yes(b.get("back_normal")),yes(b.get("front_shiny")),yes(b.get("back_shiny")),yes(pc.get("normal")),yes(pc.get("shiny")),yes(ow.get("normal")),yes(ow.get("shiny")),f"{x['central_library_files_verified']}/{x['central_library_files_total']}"])+" |")
lines += [
 "",
 "## Autres candidats personnalisés ReUnion — catégorie Jubilee",
 "",
 "Ces entrées sont distinctes des 11 Paradoxes confirmés. Leurs fiches PBS les classent en catégorie Jubilee ; elles sont conservées à part et ne sont pas comptées dans les 28 espèces de la liste principale.",
 "",
 "| Candidat | Type(s) | Face | Dos | Face shiny | Dos shiny | Icône PC | Overworld | Fichiers présents |",
 "|---|---|---:|---:|---:|---:|---:|---:|---:|"
]
for x in review_candidates:
 b=x["battle_sprites"]; pc=x["pc_icons"]; ow=x["overworld"]
 yes=lambda v:"oui" if v else "non"
 lines.append("| "+" | ".join([x["display_name"],"/".join(x["types"] or []),yes(b.get("front_normal")),yes(b.get("back_normal")),yes(b.get("front_shiny")),yes(b.get("back_shiny")),yes(pc.get("normal")),yes(ow.get("normal") and ow.get("shiny")),str(len(x["asset_files"]))])+" |")
lines += [
 "",
 "## À traiter ensuite",
 "",
 "- Soundow, Gourmaus et Sudrasil n’ont pas d’icône PC shiny dans le pack indexé ; rechercher dans les autres sources autorisées.",
 "- Les relations d’évolution entrantes sont reprises du champ custom_species_evolution_incoming du PBS index Pokémon Z.",
 "- Cherrilier et Gourmaus déclarent chacun deux formes ; les battlers actuellement indexés ne fournissent qu’une série par espèce, à examiner avant toute réutilisation entre formes.",
 "- Sudrasil nécessite ses deux battlers shiny.",
 "- Les 17 espèces Pokémon Z ont encore leurs empreintes et sprites overworld à rechercher dans les archives et packs compatibles.",
 "- Cherrilier et Gourmaus ont plusieurs formes PBS : vérifier que chaque forme possède sa propre série de sprites ou une règle de réutilisation.",
 "- Les créations Paradoxe ReUnion sans icône PC shiny ou sans overworld doivent être complétées à partir de ressources autorisées, si elles existent.",
 "- Les chaînes d'évolution déclarées par les sources doivent être conservées ; aucune nouvelle relation n'est inventée.",
 "",
 "Ce registre documente les données et fichiers dans la bibliothèque. Il ne signifie pas que les espèces sont intégrées au moteur."
]
(OUT/"CUSTOM_POKEMON_SPECIES_REGISTRY.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
print("Built combined custom Pokémon registry:",summary["counts"])
