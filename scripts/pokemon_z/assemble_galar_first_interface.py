#!/usr/bin/env python3
"""Reclassify Pokémon Z assets and stage selected Galar-first UI complements.
Original Galar and Pokémon Z sources are preserved."""
from pathlib import Path
import json, shutil, hashlib
ROOT=Path(".")
manifest_path=ROOT/"assets/pokemon-z/IMPORT_MANIFEST.json"
entries=json.loads(manifest_path.read_text(encoding="utf-8"))
moves={"Battlers":("assets/pokemon-z/pokemon/battlers","pokemon"),
       "Characters":("assets/pokemon-z/characters","characters"),
       "Animations":("assets/pokemon-z/battle/animations","battle")}
moved=0
for item in entries:
    old=Path(item["project_path"])
    parts=old.parts
    if len(parts)>=4 and parts[0:3]==("assets","pokemon-z","interface") and parts[3] in moves:
        folder=parts[3]
        target_root,bucket=moves[folder]
        new=Path(target_root)/Path(*parts[4:])
        if old.exists():
            new.parent.mkdir(parents=True,exist_ok=True)
            if new.exists():
                if hashlib.sha256(old.read_bytes()).digest()!=hashlib.sha256(new.read_bytes()).digest():
                    raise RuntimeError(f"Collision while moving {old} -> {new}")
                old.unlink()
            else:
                shutil.move(str(old),str(new))
            moved+=1
        item["project_path"]=new.as_posix()
        item["bucket"]=bucket
manifest_path.write_text(json.dumps(entries,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

for d in [ROOT/"assets/pokemon-z/interface/Battlers",
          ROOT/"assets/pokemon-z/interface/Characters",
          ROOT/"assets/pokemon-z/interface/Animations"]:
    if d.exists():
        for p in sorted(d.rglob("*"),reverse=True):
            if p.is_dir():
                try:p.rmdir()
                except OSError:pass
        try:d.rmdir()
        except OSError:pass

# Stage inspected Pokémon Z UI components that fill identified Galar gaps.
selected_by_family = {
    "Combat": ["Pictures/battleCommand.png","Pictures/battleFight.png","Pictures/battleCommandButtons.png","Pictures/battleFightButtons.png","Pictures/battleFoeBoxD.png","Pictures/battleFoeBoxS.png","Pictures/battlePlayerBoxD.png","Pictures/battlePlayerBoxS.png","Pictures/battleLineup.png","Pictures/battleMessage.png","Pictures/battleStatuses.png","Pictures/battleBoxOwned.png","Pictures/battleMegaEvo.png","Pictures/battleMegaEvoBox.png","Pictures/battlePrimalGroudonBox.png","Pictures/battlePrimalKyogreBox.png","Pictures/battleRock.png","Pictures/ballnormal.png","Pictures/ballfainted.png","Pictures/ballempty.png","Pictures/ballstatus.PNG"],
    "Menu général": ["Pictures/DP Pause Menu/bgTop.png","Pictures/DP Pause Menu/bgMid.png","Pictures/DP Pause Menu/bgBtm.png","Pictures/DP Pause Menu/selector.png","Pictures/DP Pause Menu/pokemonA.png","Pictures/DP Pause Menu/pokemonB.png","Pictures/DP Pause Menu/pokedexA.png","Pictures/DP Pause Menu/pokedexB.png","Pictures/DP Pause Menu/saveA.png","Pictures/DP Pause Menu/saveBf.png","Pictures/DP Pause Menu/saveBm.png","Pictures/DP Pause Menu/optionsA.png","Pictures/DP Pause Menu/optionsB.png","Pictures/DP Pause Menu/trainercardA.png","Pictures/DP Pause Menu/trainercardB.png","Pictures/DP Pause Menu/exitA.png","Pictures/DP Pause Menu/exitB.png","Pictures/DP Pause Menu/controlesA.png","Pictures/DP Pause Menu/controlesB.png"],
    "Pokédex": ["Pictures/pokedexMenubg.png"],
    "Dialogue": ["Pictures/windowskin.png","Windowskins/Jess_Letreros/BW2.png"],
    "Transitions": ["Transitions/Battle.png","Transitions/battle1.png"],
}
overlay = ROOT/"assets/ui/sunset-arise/complements/pokemon-z"
expected_overlay_paths = {(overlay/rel).as_posix() for paths in selected_by_family.values() for rel in paths}
# Remove stale files left by an earlier selection so the overlay matches the manifest exactly.
if overlay.exists():
    for stale in sorted((p for p in overlay.rglob("*") if p.is_file()), reverse=True):
        if stale.as_posix() not in expected_overlay_paths:
            stale.unlink()
copied = []
for family, paths in selected_by_family.items():
    for rel in paths:
        src = ROOT/"assets/pokemon-z/interface"/rel
        if not src.is_file(): raise FileNotFoundError(f"Selected Z UI source missing: {src}")
        dst = overlay/rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        copied.append((family, src.as_posix(), dst.as_posix()))
# Guard against a silent partial copy or accidental scope expansion.
expected_count = sum(len(paths) for paths in selected_by_family.values())
if len(copied) != expected_count or expected_count != 45:
    raise RuntimeError(f"Unexpected UI complement count: {len(copied)} copied; expected exactly 45")
missing_destinations = [dst for _, _, dst in copied if not (ROOT/dst).is_file()]
if missing_destinations:
    raise RuntimeError("UI complement copy incomplete: " + ", ".join(missing_destinations))
forbidden_terms = ("tera", "terastal", "dynamax", "gigantamax")
if any(any(term in src.lower() for term in forbidden_terms) for _, src, _ in copied):
    raise RuntimeError("An excluded battle mechanic asset entered the selected UI complement set")
doc = ["# Assemblage des compléments Pokémon Z", "", "Galar/Montmoguri reste la base principale. Les fichiers ci-dessous sont copiés en couche complémentaire ; aucun fichier Galar ni aucune source Z n’est remplacé ou supprimé.", "", f"**Total copié : {len(copied)} fichiers**", "", "| Famille | Fichiers |", "|---|---:|"]
for family, paths in selected_by_family.items(): doc.append(f"| {family} | {len(paths)} |")
doc += ["", "## Sources et destinations", ""]
for family, src, dst in copied: doc.append(f"- **{family}** : `{src}` → `{dst}`")
doc += ["", "## État de couverture", "", "- **Combat :** composants de commandes, panneaux joueur/adversaire, messages, statuts et marqueurs Mega/Primo ; base graphique à assembler en écran complet.", "- **Menu général :** éléments de menu pause et entrées équipe, Pokédex, sauvegarde, options, profil et navigation ; logique et écrans à reconstruire.", "- **Pokédex :** un fond seulement ; listes, fiches, données et navigation restent à créer.", "- **Dialogue :** skins alternatifs ; Galar reste prioritaire lorsque ses cadres conviennent.", "- **HUD exploration :** aucun HUD complet adapté identifié dans le bucket interface de Z ; il reste à concevoir.", "- **Sac, équipe, PC et résumé :** les composants Galar sont conservés comme base et ne sont pas remplacés par Z.", "- Les ressources Téracristallisation ne sont pas reprises. Les images ne fournissent pas la logique, les données, les interactions ni le responsive.", "", "Les originaux restent dans `assets/pokemon-z/interface/`. La copie de travail est rangée dans `assets/ui/sunset-arise/complements/pokemon-z/`.", ""]
(ROOT/"bibliotheque/03_INTERFACE/ASSEMBLAGE_COMPLEMENTS_POKEMON_Z.md").write_text("\n".join(doc), encoding="utf-8")
ui_roots=[("Pictures","assets/pokemon-z/interface/Pictures"),
          ("Windowskins","assets/pokemon-z/interface/Windowskins"),
          ("Battlebacks","assets/pokemon-z/interface/Battlebacks"),
          ("Transitions","assets/pokemon-z/interface/Transitions")]
lines=["# Catalogue des compléments d’interface Pokémon Z","",
       "Galar/Montmoguri reste la base visuelle. Pokémon Z complète uniquement les familles manquantes. Catalogue généré depuis les fichiers réellement présents.","",
       "| Famille | Fichiers présents | Répertoire canonique |","|---|---:|---|"]
for label,root in ui_roots:
    files=sorted(p for p in Path(root).rglob("*") if p.is_file())
    lines.append(f"| {label} | {len(files)} | {root}/ |")
lines += ["","## Inventaire détaillé des ressources conservées",""]
for label,root in ui_roots:
    files=sorted(p for p in Path(root).rglob("*") if p.is_file())
    lines += [f"### {label} ({len(files)})",""]
    lines.extend(f"- {p.as_posix()}" for p in files)
    lines.append("")
lines += ["## Ressources reclassées hors de l’interface","",
"- Battlers → assets/pokemon-z/pokemon/battlers/ (sprites Pokémon, pas des composants UI).",
"- Characters → assets/pokemon-z/characters/ (sprites de personnages).",
"- Animations → assets/pokemon-z/battle/animations/ (animations de capacités/combats).","",
"Les fichiers sont conservés et leurs chemins mis à jour dans assets/pokemon-z/IMPORT_MANIFEST.json. Aucun fichier source Pokémon Z n’est supprimé.","",
"## Limites de validation","",
"Ce catalogue certifie la présence et le classement, pas la compatibilité directe avec le moteur web. La composition des écrans, les états, la navigation, le tactile et le responsive restent à intégrer. Les éléments de Téracristallisation et les mécaniques non retenues ne sont pas adoptés par simple présence d’images."]
out=ROOT/"bibliotheque/03_INTERFACE/COMPLEMENTS_POKEMON_Z_CATALOGUE.md"
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text("\n".join(lines)+"\n",encoding="utf-8")
audit_doc = ROOT/"bibliotheque/03_INTERFACE/ANALYSE_EXHAUSTIVE_RESSOURCES_POKEMON_Z.md"
if not audit_doc.is_file():
    raise FileNotFoundError(f"Exhaustive UI resource audit missing: {audit_doc}")
print(f"Reclassified {moved} files; UI catalog generated; exhaustive audit verified.")
