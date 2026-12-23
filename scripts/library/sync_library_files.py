#!/usr/bin/env python3
"""Mirror already imported resource families into their matching library sections.

Original assets/ files remain canonical and untouched. Copies are placed under
bibliotheque/<section>/fichiers/<family>/ with their source-relative paths.
"""
from __future__ import annotations
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAPPINGS = [
    ("assets/ui/galar", "bibliotheque/03_INTERFACE/fichiers/galar"),
    ("assets/pokemon-z/interface", "bibliotheque/03_INTERFACE/fichiers/pokemon-z"),
    ("assets/ui/sunset-arise/complements/pokemon-z", "bibliotheque/03_INTERFACE/fichiers/complements-pokemon-z"),
    ("assets/characters/overworld", "bibliotheque/02_PERSONNAGES/fichiers/characters-overworld"),
    ("assets/pokemon-z/characters", "bibliotheque/02_PERSONNAGES/fichiers/pokemon-z-characters"),
    ("assets/pokemon/overworld", "bibliotheque/02_PERSONNAGES/fichiers/pokemon-overworld"),
    ("assets/tilesets/environment", "bibliotheque/04_TILESETS/fichiers/environment"),
    ("assets/tilesets/candidates", "bibliotheque/04_TILESETS/fichiers/candidates"),
    ("assets/tilesets/interiors", "bibliotheque/04_TILESETS/fichiers/interiors"),
    ("assets/pokemon-z/world", "bibliotheque/04_TILESETS/fichiers/pokemon-z-world"),
    ("assets/items/pokesprite", "bibliotheque/06_OBJETS/fichiers/pokesprite"),
    ("assets/pokemon-z/items", "bibliotheque/06_OBJETS/fichiers/pokemon-z-items"),
    ("assets/audio/pokemon-cries", "bibliotheque/07_AUDIO/fichiers/pokemon-cries"),
    ("assets/audio/sfx", "bibliotheque/07_AUDIO/fichiers/sfx"),
    ("assets/pokemon-z/pokemon", "bibliotheque/01_POKEMON/fichiers/pokemon-z"),
    ("assets/pokemon-z/battle", "bibliotheque/08_EFFETS_VISUELS/fichiers/pokemon-z-battle"),
    ("assets/pokemon/battle", "bibliotheque/08_EFFETS_VISUELS/fichiers/pokemon-battle"),
    # Re:Union DX: selected original visual resources; its interface is intentionally excluded.
    ("assets/reunion-dx/staging/01_POKEMON", "bibliotheque/01_POKEMON/fichiers/reunion-dx"),
    ("assets/reunion-dx/staging/02_PERSONNAGES_PNJ", "bibliotheque/02_PERSONNAGES/fichiers/reunion-dx"),
    ("assets/reunion-dx/staging/04_ENVIRONNEMENT_TILESETS", "bibliotheque/04_TILESETS/fichiers/reunion-dx"),
    ("assets/reunion-dx/staging/03_OBJETS", "bibliotheque/06_OBJETS/fichiers/reunion-dx"),
    ("assets/reunion-dx/staging/07_COMBATS_EFFETS", "bibliotheque/08_EFFETS_VISUELS/fichiers/reunion-dx"),
    # Re:Union DX combat environments: mirror only the selected source folders.
    ("assets/reunion-dx/library/Graphics/Battlebacks", "bibliotheque/03_INTERFACE/fichiers/reunion-dx/Graphics/Battlebacks"),
    ("assets/reunion-dx/library/Graphics/EBDX/Battlebacks/base", "bibliotheque/03_INTERFACE/fichiers/reunion-dx/Graphics/EBDX/Battlebacks/base"),
    ("assets/reunion-dx/library/Graphics/EBDX/Battlebacks/battlebg", "bibliotheque/03_INTERFACE/fichiers/reunion-dx/Graphics/EBDX/Battlebacks/battlebg"),
    ("assets/reunion-dx/library/Graphics/EBDX/Battlebacks/elements", "bibliotheque/03_INTERFACE/fichiers/reunion-dx/Graphics/EBDX/Battlebacks/elements"),
    # Original structured source data is preserved separately from graphics.
    ("assets/reunion-dx/data/source", "bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/reunion-dx/source"),
]

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()

def main() -> None:
    records = []
    missing_roots = []
    for source_rel, dest_rel in MAPPINGS:
        source = ROOT / source_rel
        destination = ROOT / dest_rel
        if not source.exists():
            missing_roots.append(source_rel)
            continue
        for src in sorted(p for p in source.rglob("*") if p.is_file()):
            rel = src.relative_to(source)
            # The unused Re:Union DX battleback alternatives are not part of the 402-file selection.
            if source_rel == "assets/reunion-dx/library/Graphics/Battlebacks" and rel.parts and rel.parts[0] == "unused":
                continue
            dst = destination / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.exists() or sha256(dst) != sha256(src):
                shutil.copy2(src, dst)
            records.append({
                "source": src.relative_to(ROOT).as_posix(),
                "library_path": dst.relative_to(ROOT).as_posix(),
                "size_bytes": src.stat().st_size,
                "sha256": sha256(src),
            })

    manifest_path = ROOT / "bibliotheque/INVENTAIRE_COPIES_PHYSIQUES.json"
    manifest_path.write_text(json.dumps({
        "purpose": "Copies physiques des ressources déjà intégrées. Les originaux assets/ restent canoniques.",
        "mapping_version": 2,
        "copied_file_count": len(records),
        "missing_source_roots": missing_roots,
        "files": records,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    counts = {}
    for item in records:
        section = item["library_path"].split("/")[1]
        counts[section] = counts.get(section, 0) + 1
    lines = [
        "# Inventaire des copies physiques de la bibliothèque",
        "",
        "Les originaux restent dans `assets/`. Les copies ci-dessous sont rangées dans les rubriques correspondantes sous `fichiers/`. Aucun contrôle de compatibilité ou de qualité n'est impliqué.",
        "",
        f"- Total de fichiers copiés : **{len(records)}**",
        "- Manifest détaillé : [INVENTAIRE_COPIES_PHYSIQUES.json](INVENTAIRE_COPIES_PHYSIQUES.json)",
        "",
        "## Répartition par rubrique",
        "",
    ]
    for section, count in sorted(counts.items()):
        lines.append(f"- `{section}` : **{count}** fichiers")
    lines += ["", "## Sources absentes", ""]
    lines += [f"- `{p}`" for p in missing_roots] or ["- Aucune."]
    lines += ["", "Le manifeste JSON donne pour chaque fichier le chemin source exact, le chemin dans la bibliothèque, la taille et le SHA-256.", ""]
    (ROOT / "bibliotheque/INVENTAIRE_COPIES_PHYSIQUES.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Copied {len(records)} files; missing roots: {len(missing_roots)}")
    for section, count in sorted(counts.items()):
        print(f"{section}: {count}")

if __name__ == "__main__":
    main()
