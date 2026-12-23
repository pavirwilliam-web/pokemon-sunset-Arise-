#!/usr/bin/env python3
"""Import only Mega Evolution battle sprites and missing Gen 9 Mega PC icons from EBDX Renovation."""
from __future__ import annotations
import argparse, hashlib, json, re, shutil
from pathlib import Path

ROOT = Path(".")
EXPECTED_CLASSIC = 48
EXPECTED_GEN9 = 48
SOURCE_MAP = {
    "front": ("Graphics/Pokemon/Front", "assets/pokemon/battle/mega/ebdx/front"),
    "back": ("Graphics/Pokemon/Back", "assets/pokemon/battle/mega/ebdx/back"),
    "front_shiny": ("Graphics/Pokemon/Front shiny", "assets/pokemon/battle/mega/ebdx/front_shiny"),
    "back_shiny": ("Graphics/Pokemon/Back shiny", "assets/pokemon/battle/mega/ebdx/back_shiny"),
    "icon_regular": ("Graphics/Pokemon/Icons", "assets/pokemon/box/mega/ebdx/regular"),
    "icon_shiny": ("Graphics/Pokemon/Icons shiny", "assets/pokemon/box/mega/ebdx/shiny"),
}

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def parse_mega_forms(path: Path, source_group: str) -> list[dict]:
    lines = path.read_text(encoding="utf-8-sig").replace("\r", "").splitlines()
    forms = []
    i = 0
    while i < len(lines):
        match = re.match(r"^\[([A-Z0-9_]+),(\d+)\]$", lines[i].strip())
        if not match:
            i += 1
            continue
        species, form = match.group(1), int(match.group(2))
        name = stone = ""
        j = i + 1
        while j < len(lines) and not re.match(r"^\[[A-Z0-9_]+,\d+\]$", lines[j].strip()) and not lines[j].startswith("#---"):
            line = lines[j].strip()
            if line.startswith("FormName = "):
                name = line.split("=", 1)[1].strip()
            elif line.startswith("MegaStone = "):
                stone = line.split("=", 1)[1].strip()
            j += 1
        if name.lower().startswith("mega "):
            forms.append({"species": species, "form": form, "name": name, "stone": stone, "source_group": source_group})
        i = j
    unique = {}
    for item in forms:
        unique[(item["species"], item["form"])] = item
    return list(unique.values())

def copy_checked(src: Path, dest: Path) -> dict:
    if not src.is_file():
        raise FileNotFoundError(f"Required Mega asset missing upstream: {src}")
    data = src.read_bytes()
    if len(data) < 8 or data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError(f"Not a valid PNG file: {src}")
    source_hash = sha256(src)
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        if sha256(dest) != source_hash:
            raise RuntimeError(f"Refusing to overwrite a different existing asset: {dest}")
        status = "already_present_identical"
    else:
        shutil.copy2(src, dest)
        status = "imported"
    return {"source": src.as_posix(), "destination": dest.as_posix(), "bytes": len(data), "sha256": source_hash, "status": status}

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, help="Path to pinned EBDX Renovation checkout")
    args = ap.parse_args()
    source = Path(args.source)
    classic = parse_mega_forms(source / "PBS/pokemon_forms.txt", "classic_XY_ORAS")
    gen9 = parse_mega_forms(source / "PBS/pokemon_forms_Gen_9_Pack.txt", "legends_ZA_and_Mega_Dimension")
    if len(classic) != EXPECTED_CLASSIC or len(gen9) != EXPECTED_GEN9:
        raise RuntimeError(f"Unexpected upstream roster: classic={len(classic)} (expected {EXPECTED_CLASSIC}), Gen9={len(gen9)} (expected {EXPECTED_GEN9})")
    forms = classic + gen9
    keys = [(x["species"], x["form"]) for x in forms]
    if len(keys) != len(set(keys)) or len(forms) != 96:
        raise RuntimeError("Mega form roster contains duplicates or does not total 96 visual forms")

    planned = []
    for item in forms:
        stem = f'{item["species"]}_{item["form"]}'
        for kind, (src_dir, dest_dir) in SOURCE_MAP.items():
            if kind.startswith("icon_") and item["source_group"] == "classic_XY_ORAS":
                continue
            src = source / src_dir / f"{stem}.png"
            dest = ROOT / dest_dir / f"{stem}.png"
            if not src.is_file():
                raise FileNotFoundError(f"Required asset missing for {item['name']} ({kind}): {src}")
            planned.append((item, kind, src, dest))

    imported = []
    for item, kind, src, dest in planned:
        record = copy_checked(src, dest)
        record.update({"species": item["species"], "form": item["form"], "form_name": item["name"], "mega_stone": item["stone"], "source_group": item["source_group"], "asset_kind": kind})
        imported.append(record)

    credits_dir = ROOT / "docs/third-party/ebdx-renovation-mega"
    credits_dir.mkdir(parents=True, exist_ok=True)
    upstream_readme = source / "README.md"
    if upstream_readme.is_file():
        shutil.copy2(upstream_readme, credits_dir / "UPSTREAM_README.md")
    (credits_dir / "README.md").write_text(
        "# EBDX Renovation — Mega Evolution sprite import\n\n"
        "- Upstream repository: https://github.com/ChromeValiant/Pokemon-Essentials-21-With-Unofficial-EBDX\n"
        "- Pinned source commit: 884b3c798e780a4403e997a83c65de2512da3c20\n"
        "- Imported scope: Mega Evolution front/back battle sprites, shiny variants, and Gen 9 Mega PC icons only. No game executable, scripts, plugins, maps, audio, or unrelated Pokémon resources are imported.\n"
        "- Source permission: the Pokémon Sunset Arise project owner reports having obtained permission to reuse the EBDX Mega sprites; credits and upstream attribution are retained.\n\n"
        "## Credits preserved from upstream\n"
        "- EBDX Renovation project: ChromeValiant / Hydreig3, building on the EBDX port by Manurocker95 and the original Elite Battle: DX work by Luka S.J.\n"
        "- Animated Pokémon system: Lucidious89 and contributors to the Spanish animated-sprites project, including La Base de Sky community contributors.\n"
        "- Mega Evolution sprites: Aronousqui20 (all Mega sprites except Manectric); Manectric Mega attribution is linked by the upstream README to Mangalos810.\n"
        "- Additional animation / system contributions: Ghasty_001 and other contributors named in the preserved upstream README.\n\n"
        "The full upstream README is preserved as UPSTREAM_README.md. Imported sprites are kept in a dedicated folder and do not replace existing PokéSprite assets.\n",
        encoding="utf-8",
    )

    manifest = {
        "source_repository": "ChromeValiant/Pokemon-Essentials-21-With-Unofficial-EBDX",
        "source_commit": "884b3c798e780a4403e997a83c65de2512da3c20",
        "source_accessed": "2026-12-23",
        "official_mega_dex_entries": 93,
        "visual_mega_forms_in_source": len(forms),
        "classic_forms": len(classic),
        "gen9_forms_including_visual_variants": len(gen9),
        "battle_sprite_files_expected": len(forms) * 4,
        "gen9_pc_icon_files_expected": len(gen9) * 2,
        "assets_imported_or_identical": len(imported),
        "asset_files": imported,
        "notes": [
            "The official Mega Evolution Pokédex has 93 entries; the source contains 96 visual forms because Magearna and Tatsugiri have separately represented visual variants.",
            "The 48 classic Mega PC icon pairs already in the project remain sourced from the existing PokéSprite Gen 8 import.",
            "Primal Reversion is not included in this Mega import and must be tracked separately.",
            "The ten user-provided GIFs recorded in the project README are not included here; their binary files are not present in the repository.",
            "No existing project asset is overwritten. Different existing files stop the workflow for manual review.",
        ],
    }
    out = ROOT / "bibliotheque/01_POKEMON/MEGA_COUVERTURE"
    out.mkdir(parents=True, exist_ok=True)
    (out / "IMPORT_EBDX_MEGA_MANIFEST.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    counts = {}
    for row in imported:
        counts[row["asset_kind"]] = counts.get(row["asset_kind"], 0) + 1
    report = [
        "# Import EBDX — ressources Méga-Évolution",
        "",
        "- Entrées du Pokédex Méga officiel : **93**",
        f"- Formes visuelles EBDX : **{len(forms)}** ({len(classic)} classiques + {len(gen9)} Gen 9, variantes incluses)",
        f"- Sprites de combat importés/identiques : **{sum(counts.get(k, 0) for k in ('front','back','front_shiny','back_shiny'))}/384**",
        f"- Icônes PC Gen 9 importées/identiques : **{counts.get('icon_regular', 0)}/48 normales, {counts.get('icon_shiny', 0)}/48 shiny**",
        "",
        "## Détail par catégorie",
    ]
    report += [f"- {kind}: {count}" for kind, count in sorted(counts.items())]
    report += [
        "",
        "## Dossiers de destination",
        "- assets/pokemon/battle/mega/ebdx/ : sprites front/back normaux et shiny.",
        "- assets/pokemon/box/mega/ebdx/ : icônes normales et shiny des formes Gen 9 absentes de l'ancien pack PokéSprite.",
        "- docs/third-party/ebdx-renovation-mega/ : provenance et crédits.",
        "",
        "## Garde-fous",
        "- Aucun fichier existant différent n'est écrasé.",
        "- Seules les ressources Mega ciblées sont copiées ; aucun script, plugin, exécutable ou autre ressource du jeu source n'est importé.",
        "- Primo-Résurgence et les dix GIF notés dans le README restent séparés.",
        "",
    ]
    (out / "IMPORT_EBDX_MEGA_REPORT.md").write_text("\n".join(report), encoding="utf-8")
    print(f"Imported/verified {len(imported)} Mega assets for {len(forms)} visual forms.")
    print(json.dumps(counts, ensure_ascii=False, sort_keys=True))

if __name__ == "__main__":
    main()
