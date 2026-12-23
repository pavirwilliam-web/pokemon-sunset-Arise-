#!/usr/bin/env python3
"""Import authorized Gen 9 PC/party icons from a pinned GameDataPacks revision."""
# Also mirror every validated icon into the central Pokémon asset library.
from __future__ import annotations
import hashlib, struct, urllib.error, urllib.parse, urllib.request
from pathlib import Path

OWNER_REPO = "PokemonWorkshop/GameDataPacks"
SOURCE_COMMIT = "1fe96a463dad95e78eabad24601d4fdac7f8de08"
SOURCE_DIR = "Gen 9/scarlet-violet/graphics/pokedex/pokeicon"
BASE_URL = f"https://raw.githubusercontent.com/{OWNER_REPO}/{SOURCE_COMMIT}/"
IDS = range(906, 1026)
DEST = Path("assets/pokemon/box/gamedatapacks/gen9")
REPORT = Path("bibliotheque/01_POKEMON/GEN9_PC_ICONS_IMPORT.md")
CHECKSUMS = Path("bibliotheque/01_POKEMON/GEN9_PC_ICONS_IMPORT_SHA256.txt")
CREDITS = DEST / "CREDITS.md"

def fetch_png(name):
    url = BASE_URL + urllib.parse.quote(f"{SOURCE_DIR}/{name}")
    req = urllib.request.Request(url, headers={"User-Agent": "Pokemon-Sunset-Arise-Asset-Importer"})
    try:
        with urllib.request.urlopen(req, timeout=45) as response:
            data = response.read()
    except (urllib.error.URLError, TimeoutError) as exc:
        return None, f"download-error: {exc}"
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None, "invalid-png"
    width, height = struct.unpack(">II", data[16:24])
    if not (1 <= width <= 2048 and 1 <= height <= 2048):
        return None, f"invalid-dimensions:{width}x{height}"
    return data, f"ok:{width}x{height}"

def main():
    (DEST / "regular").mkdir(parents=True, exist_ok=True)
    (DEST / "shiny").mkdir(parents=True, exist_ok=True)
    rows, checksums, errors = [], [], []
    imported = {"regular": 0, "shiny": 0}
    for dex in IDS:
        for variant, suffix in (("regular", ""), ("shiny", "s")):
            filename = f"{dex:04d}{suffix}.png"
            data, status = fetch_png(filename)
            if data is None:
                rows.append((dex, variant, filename, status))
                errors.append(f"{filename}: {status}")
                continue
            digest = hashlib.sha256(data).hexdigest()
            target = DEST / variant / filename
            if target.exists():
                if hashlib.sha256(target.read_bytes()).hexdigest() != digest:
                    status = "conflict-existing-file-not-overwritten"
                    errors.append(f"{target}: different file already exists")
                else:
                    status = "already-present-identical"
            else:
                target.write_bytes(data)
                imported[variant] += 1
                status = "imported"
            checksums.append(f"{digest}  {variant}/{filename}")
            rows.append((dex, variant, filename, status))

    # Mirror validated files into the central library without overwriting conflicts.
    lib_dest = Path("bibliotheque/01_POKEMON/fichiers/gamedatapacks/gen9")
    lib_counts = {"regular": 0, "shiny": 0}
    lib_identical = {"regular": 0, "shiny": 0}
    for variant in ("regular", "shiny"):
        for dex in IDS:
            suffix = "s" if variant == "shiny" else ""
            filename = f"{dex:04d}{suffix}.png"
            source_file = DEST / variant / filename
            target_file = lib_dest / variant / filename
            if not source_file.exists():
                errors.append(str(source_file) + ": source file missing for library copy")
                continue
            data = source_file.read_bytes()
            target_file.parent.mkdir(parents=True, exist_ok=True)
            if target_file.exists():
                if hashlib.sha256(target_file.read_bytes()).hexdigest() != hashlib.sha256(data).hexdigest():
                    errors.append(str(target_file) + ": conflict; not overwritten")
                    continue
                lib_identical[variant] += 1
            else:
                target_file.write_bytes(data)
                lib_counts[variant] += 1
    print("Library copies:", lib_counts, "already identical:", lib_identical)
    CREDITS.write_text(
        "# Credits — Gen 9 PC/party icons\n\n"
        f"Source: https://github.com/{OWNER_REPO}\n"
        f"Pinned source revision: {SOURCE_COMMIT}\n"
        f"Source directory: {SOURCE_DIR}/\n\n"
        "Gen 9 icon sprites credited by the source repository to ezerart and JordanosArt. "
        "The source repository credits shiny icons to StarrWolf and Pokemon Shattered Light Team. "
        "Retain these credits and the source pack's conditions when redistributing.\n",
        encoding="utf-8",
    )
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    normal_ok = sum(1 for _, v, _, s in rows if v == "regular" and s in ("imported", "already-present-identical"))
    shiny_ok = sum(1 for _, v, _, s in rows if v == "shiny" and s in ("imported", "already-present-identical"))
    lines = [
        "# Import des icônes PC/équipe Gen 9 (906–1025)", "",
        f"- Source : https://github.com/{OWNER_REPO}",
        f"- Révision source épinglée : {SOURCE_COMMIT}",
        f"- Dossier source : {SOURCE_DIR}/",
        "- Crédits icônes Gen 9 : ezerart, JordanosArt.",
        "- Crédits généraux des icônes shiny selon le dépôt source : StarrWolf, Pokemon Shattered Light Team.",
        "- Destination : assets/pokemon/box/gamedatapacks/gen9/regular/ et shiny/.",
        "- Contrôles : téléchargement, signature PNG, dimensions, SHA256 et protection contre l'écrasement.", "",
        "## Résultat", "",
        f"- Icônes normales validées : **{normal_ok}/120** (nouvelles importations : {imported['regular']})",
        f"- Icônes shiny validées : **{shiny_ok}/120** (nouvelles importations : {imported['shiny']})",
        f"- Erreurs/conflits : **{len(errors)}**", "",
        "| Dex | Variante | Fichier | Résultat |",
        "|---:|---|---|---|",
    ]
    lines.extend(f"| {dex} | {variant} | {name} | {status} |" for dex, variant, name, status in rows)
    if errors:
        lines.extend(["", "## Erreurs à corriger", ""])
        lines.extend(f"- {item}" for item in errors)
    else:
        lines.extend(["", "## Conclusion", "", "Les 120 icônes normales et les 120 icônes shiny ont été vérifiées et sont présentes dans le dépôt. La conformité visuelle individuelle reste à contrôler avant certification définitive des espèces."])
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    CHECKSUMS.write_text("\n".join(checksums) + "\n", encoding="utf-8")
    print(f"regular={normal_ok}/120 imported={imported['regular']}; shiny={shiny_ok}/120 imported={imported['shiny']}; errors={len(errors)}")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
