#!/usr/bin/env python3
"""Audit GameDataPacks Gen 9 PC/party icon candidates without republishing them."""
from __future__ import annotations

import hashlib
import os
import struct
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OWNER_REPO = "PokemonWorkshop/GameDataPacks"
SOURCE_COMMIT = "1fe96a463dad95e78eabad24601d4fdac7f8de08"
SOURCE_DIR = "Gen 9/scarlet-violet/graphics/pokedex/pokeicon"
BASE_URL = f"https://raw.githubusercontent.com/{OWNER_REPO}/{SOURCE_COMMIT}/"
IDS = range(906, 1026)
REPORT = Path("bibliotheque/01_POKEMON/GEN9_PC_ICONS_SOURCE_AUDIT.md")
CHECKSUMS = Path("bibliotheque/01_POKEMON/GEN9_PC_ICONS_SOURCE_AUDIT_SHA256.txt")


def fetch_png(name: str) -> tuple[bytes | None, str]:
    url = BASE_URL + urllib.parse.quote(f"{SOURCE_DIR}/{name}")
    request = urllib.request.Request(url, headers={"User-Agent": "Pokemon-Sunset-Arise-Asset-Audit"})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            data = response.read()
    except (urllib.error.URLError, TimeoutError) as exc:
        return None, f"download-error: {exc}"
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None, "invalid-png"
    width, height = struct.unpack(">II", data[16:24])
    if width <= 0 or height <= 0:
        return None, "invalid-dimensions"
    return data, f"ok:{width}x{height}"


def main() -> int:
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    checksum_lines = []
    for dex in IDS:
        for variant, suffix in (("normal", ""), ("shiny", "s")):
            filename = f"{dex:04d}{suffix}.png"
            data, status = fetch_png(filename)
            if data is not None:
                checksum_lines.append(f"{hashlib.sha256(data).hexdigest()}  {filename}")
            rows.append((dex, variant, filename, status))

    normal_ok = sum(1 for _, v, _, s in rows if v == "normal" and s.startswith("ok:"))
    shiny_ok = sum(1 for _, v, _, s in rows if v == "shiny" and s.startswith("ok:"))
    missing = [f"{dex} {variant} ({name}): {status}" for dex, variant, name, status in rows if not status.startswith("ok:")]

    lines = [
        "# Audit source — sprites PC/équipe Gen 9 (906–1025)",
        "",
        f"- Dépôt source : https://github.com/{OWNER_REPO}",
        f"- Révision épinglée : {SOURCE_COMMIT}",
        f"- Dossier source : {SOURCE_DIR}/",
        "- Crédits déclarés par GameDataPacks pour les icônes Gen 9 : ezerart, JordanosArt.",
        "- Contrôle : téléchargement temporaire, signature PNG, dimensions et SHA256.",
        "- Aucun fichier image n'est copié dans assets/ ni publié par ce workflow.",
        "- Motif : l'autorisation rapportée pour GameDataPacks couvre les overworlds ; elle ne confirme pas explicitement la republication des icônes PC/équipe.",
        "",
        "## Résultat",
        "",
        f"- Icônes normales valides : **{normal_ok}/120**",
        f"- Icônes shiny valides (inventaire informatif, non exigé pour le sprite PC) : **{shiny_ok}/120**",
        "- Fichiers binaires ajoutés au dépôt : **0** (audit seulement)",
        "",
        "| Dex | Variante | Fichier | Contrôle |",
        "|---:|---|---|---|",
    ]
    lines.extend(f"| {dex} | {variant} | {name} | {status} |" for dex, variant, name, status in rows)
    if missing:
        lines.extend(["", "## Fichiers à revoir", ""])
        lines.extend(f"- {item}" for item in missing)
    else:
        lines.extend(["", "## Conclusion", "", "Les 120 icônes normales et les 120 icônes shiny existent à cette révision et passent le contrôle PNG. Cela confirme la couverture de fichiers, pas encore l'inspection visuelle individuelle ni l'autorisation de republication."])
    REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    CHECKSUMS.write_text("\n".join(checksum_lines) + "\n", encoding="utf-8")
    print(f"normal_ok={normal_ok}/120 shiny_ok={shiny_ok}/120")
    if missing:
        print(f"files_with_errors={len(missing)}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
