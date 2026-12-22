#!/usr/bin/env python3
"""Reclassify Pokémon Z assets and assemble a clean Galar-first UI source catalog.
Triggered automatically on the script update; all source files are preserved."""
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
print(f"Reclassified {moved} files; UI catalog generated.")
