#!/usr/bin/env python3
"""Import the pinned GameDataPacks Gen 9 static Pokémon battlers and PC icons.

Non-destructive: existing destination files are never overwritten.
"""
from pathlib import Path
import hashlib
import shutil
import subprocess
import sys

REPO = "https://github.com/PokemonWorkshop/GameDataPacks.git"
REV = "1fe96a463dad95e78eabad24601d4fdac7f8de08"
SOURCE_ROOT = Path("Gen 9/scarlet-violet/graphics/pokedex")
MAPPINGS = {
    "pokefront": ("assets/pokemon/battle/static/gamedatapacks/gen9/pokefront",
                  "bibliotheque/01_POKEMON/fichiers/gamedatapacks/gen9/static/pokefront"),
    "pokeback": ("assets/pokemon/battle/static/gamedatapacks/gen9/pokeback",
                 "bibliotheque/01_POKEMON/fichiers/gamedatapacks/gen9/static/pokeback"),
    "pokefrontshiny": ("assets/pokemon/battle/static/gamedatapacks/gen9/pokefrontshiny",
                       "bibliotheque/01_POKEMON/fichiers/gamedatapacks/gen9/static/pokefrontshiny"),
    "pokebackshiny": ("assets/pokemon/battle/static/gamedatapacks/gen9/pokebackshiny",
                      "bibliotheque/01_POKEMON/fichiers/gamedatapacks/gen9/static/pokebackshiny"),
    "pokeicon": ("assets/pokemon/box/gamedatapacks/gen9/pokeicon",
                 "bibliotheque/01_POKEMON/fichiers/gamedatapacks/gen9/pokeicon"),
}

def run(*args):
    subprocess.run(args, check=True)

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    work = Path(".gamedatapacks-source")
    if work.exists():
        shutil.rmtree(work)
    run("git", "clone", "--filter=blob:none", "--no-checkout", REPO, str(work))
    run("git", "-C", str(work), "sparse-checkout", "init", "--no-cone")
    sparse = "\n".join(f"/{SOURCE_ROOT}/{name}/" for name in MAPPINGS) + "\n"
    (work / ".git" / "info" / "sparse-checkout").write_text(sparse, encoding="utf-8")
    run("git", "-C", str(work), "checkout", REV)

    source_base = work / SOURCE_ROOT
    results = []
    for folder, (runtime_rel, library_rel) in MAPPINGS.items():
        source = source_base / folder
        if not source.is_dir():
            raise RuntimeError(f"Missing expected source directory: {source}")
        files = sorted(p for p in source.rglob("*") if p.is_file())
        if not files:
            raise RuntimeError(f"Empty source directory: {source}")
        for src in files:
            if src.suffix.lower() != ".png":
                continue
            with src.open("rb") as f:
                if f.read(8) != b"\x89PNG\r\n\x1a\n":
                    raise RuntimeError(f"Invalid PNG signature: {src}")
            rel = src.relative_to(source)
            digest = sha256(src)
            for base in (Path(runtime_rel), Path(library_rel)):
                dest = base / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                if dest.exists():
                    if sha256(dest) != digest:
                        results.append((folder, rel.as_posix(), "kept-existing-different"))
                    else:
                        results.append((folder, rel.as_posix(), "already-identical"))
                    continue
                shutil.copy2(src, dest)
                results.append((folder, rel.as_posix(), "imported"))
    imported = sum(1 for row in results if row[2] == "imported")
    manifest = Path("bibliotheque/01_POKEMON/GAMEDATAPACKS_GEN9_STATIC_IMPORT_SHA256.txt")
    manifest.parent.mkdir(parents=True, exist_ok=True)
    lines = []
    for folder, (runtime_rel, _) in MAPPINGS.items():
        root = Path(runtime_rel)
        for p in sorted(root.rglob("*.png")):
            lines.append(f"{sha256(p)}  {p.as_posix()}")
    manifest.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    report = Path("bibliotheque/01_POKEMON/GAMEDATAPACKS_GEN9_STATIC_IMPORT.md")
    report.write_text(
        "# Import des sprites Pokémon statiques GameDataPacks Gen 9\n\n"
        f"- Source : [{REPO}]({REPO})\n"
        f"- Révision épinglée : `{REV}`\n"
        f"- Répertoire source : `{SOURCE_ROOT.as_posix()}/`\n"
        "- Autorisation : périmètre de réutilisation des sprites de combat statiques et icônes confirmé par le propriétaire du projet dans la conversation du 23 décembre 2026.\n"
        "- Import non destructif : aucun fichier existant n'est écrasé. Les fichiers identiques sont laissés en place; les conflits sont conservés et signalés dans le résumé Actions.\n"
        "- Les catégories restent séparées des GIF animés Pokémon Showdown.\n"
        "- Les crédits et licences des auteurs tiers restent applicables; voir le README et les crédits du dépôt source.\n\n"
        "## Répertoires importés\n\n"
        + "".join(f"- `{name}/`\n" for name in MAPPINGS)
        + f"\nFichiers copiés (runtime + bibliothèque) : {imported}.\n",
        encoding="utf-8",
    )
    summary = Path(__import__("os").environ["GITHUB_STEP_SUMMARY"])
    summary.write_text(
        f"GameDataPacks Gen9 static import: {imported} files copied (runtime + library).\n"
        + "\n".join(f"{folder}/{path}: {status}" for folder, path, status in results if status == "kept-existing-different"),
        encoding="utf-8",
    )
    print(f"Imported copies: {imported}; source groups: {len(MAPPINGS)}")

if __name__ == "__main__":
    main()
