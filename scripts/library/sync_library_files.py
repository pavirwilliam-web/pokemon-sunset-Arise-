#!/usr/bin/env python3
"""Mirror canonical resources into library sections and classify Pokémon Royal UI.

Original assets/ files remain canonical. Royal combat arena/floor resources are
kept as separately archived library copies, never promoted as UI candidates.
"""
from __future__ import annotations

import hashlib
import json
import shutil
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ROYAL_SOURCE = "assets/ui/pokemon-royal/extracted-staging"
ROYAL_ACTIVE = "bibliotheque/03_INTERFACE/fichiers/pokemon-royal/extracted-staging"
ROYAL_EXCLUDED = "bibliotheque/03_INTERFACE/archives/pokemon-royal-exclus-combat/extracted-staging"
ROYAL_TITLE_EXCLUDED = "bibliotheque/03_INTERFACE/archives/pokemon-royal-exclus-titre/extracted-staging"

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
    ("assets/reunion-dx/staging/01_POKEMON", "bibliotheque/01_POKEMON/fichiers/reunion-dx"),
    ("assets/reunion-dx/staging/02_PERSONNAGES_PNJ", "bibliotheque/02_PERSONNAGES/fichiers/reunion-dx"),
    ("assets/reunion-dx/staging/04_ENVIRONNEMENT_TILESETS", "bibliotheque/04_TILESETS/fichiers/reunion-dx"),
    ("assets/reunion-dx/staging/03_OBJETS", "bibliotheque/06_OBJETS/fichiers/reunion-dx"),
    ("assets/reunion-dx/staging/07_COMBATS_EFFETS", "bibliotheque/08_EFFETS_VISUELS/fichiers/reunion-dx"),
    ("assets/reunion-dx/library/Graphics/Battlebacks", "bibliotheque/03_INTERFACE/fichiers/reunion-dx/Graphics/Battlebacks"),
    ("assets/reunion-dx/library/Graphics/EBDX/Battlebacks/base", "bibliotheque/03_INTERFACE/fichiers/reunion-dx/Graphics/EBDX/Battlebacks/base"),
    ("assets/reunion-dx/library/Graphics/EBDX/Battlebacks/battlebg", "bibliotheque/03_INTERFACE/fichiers/reunion-dx/Graphics/EBDX/Battlebacks/battlebg"),
    ("assets/reunion-dx/library/Graphics/EBDX/Battlebacks/elements", "bibliotheque/03_INTERFACE/fichiers/reunion-dx/Graphics/EBDX/Battlebacks/elements"),
    ("assets/reunion-dx/data/source", "bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/reunion-dx/source"),
]


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def royal_classification(relative_path: Path) -> tuple[str, str | None]:
    """Return classification and exclusion reason for a Royal staged file."""
    normalized = relative_path.as_posix().lower()
    filename = relative_path.name.lower()
    excluded_tokens = (
        "battleback",
        "battleground",
        "battle_bg",
        "battlebg",
        "playerbase",
        "enemybase",
        "league_ground_bg",
        "league_ground_logo",
        "custom_background_",
    )
    if any(token in normalized for token in excluded_tokens):
        return "excluded_combat_environment", "combat_background_or_battle_platform"
    if any(part in {"battlebacks", "battlegrounds", "battle_floors"} for part in normalized.split("/")):
        return "excluded_combat_environment", "combat_background_or_battle_platform"
    if ("titlescreen" in filename or "titulo" in filename or "iniciovideo" in filename
            or filename in {"title.png", "title.jpg", "title.jpeg"}):
        return "excluded_title_screen", "title_screen_excluded"
    return "interface_candidate", None


def mirror_file(src: Path, dst: Path) -> str:
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not dst.is_file() or sha256(dst) != sha256(src):
        shutil.copy2(src, dst)
    expected = sha256(src)
    if dst.stat().st_size != src.stat().st_size or sha256(dst) != expected:
        raise SystemExit(f"SHA-256 ou taille différente après copie: {dst}")
    return expected


def remove_empty_parents(path: Path, stop: Path) -> None:
    parent = path.parent
    while parent != stop and stop in parent.parents:
        try:
            parent.rmdir()
        except OSError:
            break
        parent = parent.parent


def main() -> None:
    records = []
    missing_roots = []

    # Existing source families retain their established mappings.
    for source_rel, dest_rel in MAPPINGS:
        source = ROOT / source_rel
        destination = ROOT / dest_rel
        if not source.exists():
            missing_roots.append(source_rel)
            continue
        for src in sorted(path for path in source.rglob("*") if path.is_file()):
            relative = src.relative_to(source)
            if source_rel == "assets/reunion-dx/library/Graphics/Battlebacks" and relative.parts and relative.parts[0] == "unused":
                continue
            dst = destination / relative
            digest = mirror_file(src, dst)
            records.append({
                "source": src.relative_to(ROOT).as_posix(),
                "library_path": dst.relative_to(ROOT).as_posix(),
                "size_bytes": src.stat().st_size,
                "sha256": digest,
                "classification": "standard",
            })

    # Royal's full staging is retained under assets/. Only excluded combat
    # environments are moved to a clearly marked archive within the library.
    royal_root = ROOT / ROYAL_SOURCE
    if not royal_root.is_dir():
        missing_roots.append(ROYAL_SOURCE)
    else:
        old_mirror_root = ROOT / "bibliotheque/03_INTERFACE/fichiers/pokemon-royal/extracted-staging"
        for src in sorted(path for path in royal_root.rglob("*") if path.is_file()):
            relative = src.relative_to(royal_root)
            classification, reason = royal_classification(relative)
            if classification == "excluded_combat_environment":
                destination_root = ROOT / ROYAL_EXCLUDED
            elif classification == "excluded_title_screen":
                destination_root = ROOT / ROYAL_TITLE_EXCLUDED
            else:
                destination_root = ROOT / ROYAL_ACTIVE
            dst = destination_root / relative
            digest = mirror_file(src, dst)

            # Reclassify the former mirror only after the new archive copy has
            # been written and hash-verified. The canonical assets/ file stays.
            old_copy = old_mirror_root / relative
            if old_copy != dst and old_copy.is_file():
                if sha256(old_copy) != digest or old_copy.stat().st_size != src.stat().st_size:
                    raise SystemExit(f"Ancienne copie Royal différente; conservation et arrêt: {old_copy}")
                old_copy.unlink()
                remove_empty_parents(old_copy, old_mirror_root)

            record = {
                "source": src.relative_to(ROOT).as_posix(),
                "library_path": dst.relative_to(ROOT).as_posix(),
                "size_bytes": src.stat().st_size,
                "sha256": digest,
                "classification": classification,
            }
            if reason:
                record["classification_reason"] = reason
            records.append(record)

    manifest_path = ROOT / "bibliotheque/INVENTAIRE_COPIES_PHYSIQUES.json"
    manifest_path.write_text(json.dumps({
        "purpose": "Copies physiques des ressources intégrées. Les originaux assets/ restent canoniques. Les ressources Royal de combat exclues sont archivées et explicitement classées.",
        "mapping_version": 3,
        "copied_file_count": len(records),
        "missing_source_roots": missing_roots,
        "files": records,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    counts = Counter()
    classifications = Counter()
    for item in records:
        section = item["library_path"].split("/")[1]
        counts[section] += 1
        classifications[item.get("classification", "standard")] += 1

    lines = [
        "# Inventaire des copies physiques de la bibliothèque",
        "",
        "Les originaux restent dans assets/. Les copies sont rangées dans les rubriques correspondantes. Les ressources Royal exclues du périmètre UI (fonds, sols et plateformes de combat) sont archivées séparément et restent vérifiables.",
        "",
        f"- Total de fichiers copiés : **{len(records)}**",
        "- Manifeste détaillé : [INVENTAIRE_COPIES_PHYSIQUES.json](INVENTAIRE_COPIES_PHYSIQUES.json)",
        "",
        "## Répartition par rubrique",
        "",
    ]
    lines += [f"- {section} : **{count}** fichiers" for section, count in sorted(counts.items())]
    lines += ["", "## Répartition par classification", ""]
    lines += [f"- {kind} : **{count}** fichiers" for kind, count in sorted(classifications.items())]
    lines += ["", "## Sources absentes", ""]
    lines += [f"- {path}" for path in missing_roots] or ["- Aucune."]
    lines += [
        "",
        "Le manifeste JSON donne pour chaque fichier le chemin source exact, le chemin dans la bibliothèque, la taille, le SHA-256 et, pour Royal, la classification.",
        "",
    ]
    (ROOT / "bibliotheque/INVENTAIRE_COPIES_PHYSIQUES.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"Copied {len(records)} files; missing roots: {len(missing_roots)}")
    for section, count in sorted(counts.items()):
        print(f"{section}: {count}")
    for kind, count in sorted(classifications.items()):
        print(f"{kind}: {count}")


if __name__ == "__main__":
    main()
