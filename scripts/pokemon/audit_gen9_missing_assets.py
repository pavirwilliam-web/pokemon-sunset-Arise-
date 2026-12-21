#!/usr/bin/env python3
"""Audit the remaining Gen 9 base-species asset gaps without inventing substitutes."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
IDS = [990, 991, 992, 993, 994, 995, 1006, 1008, 1010, 1017, 1022, 1023, 1024, 1025]
BOX = ROOT / "assets/pokemon/box/pokesprite/gen8/regular"
SHOWDOWN = ROOT / "assets/pokemon/showdown"
OVERWORLD = ROOT / "assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters"
CRIES = ROOT / "assets/audio/pokemon-cries/pokeapi/pokemon/latest"

def expected_gifs(dex):
    return {
        "front_normal": SHOWDOWN / f"{dex}.gif",
        "back_normal": SHOWDOWN / "back" / f"{dex}.gif",
        "front_shiny": SHOWDOWN / "shiny" / f"{dex}.gif",
        "back_shiny": SHOWDOWN / "back" / "shiny" / f"{dex}.gif",
    }

report = {
    "scope": "National Dex 906-1025 base species",
    "identified_battle_gif_gaps": {},
    "missing_box_sprite_candidates": [],
    "overworld_path_presence_only": [],
    "cry_path_presence_only": [],
    "warning": "Path presence does not establish visual style, correct association, or full directional coverage."
}
for dex in range(906, 1026):
    slug_candidates = []
    # PokéSprite filename slugs are data-driven; do not guess slug from the English name.
    # This script deliberately reports the expected source gap rather than fabricating files.
    if not BOX.exists():
        report["missing_box_sprite_candidates"].append({"dex": dex, "status": "box directory absent"})
    if not any(BOX.glob("*.png")) if BOX.exists() else True:
        report["missing_box_sprite_candidates"].append({"dex": dex, "status": "no verified Gen 9 box sprite candidate"})
    report["overworld_path_presence_only"].append({
        "dex": dex,
        "normal": (OVERWORLD / f"{dex:04d}.png").is_file(),
        "shiny": (OVERWORLD / f"{dex:04d}s.png").is_file(),
    })
    report["cry_path_presence_only"].append({"dex": dex, "cry": (CRIES / f"{dex}.ogg").is_file()})
for dex in IDS:
    report["identified_battle_gif_gaps"][str(dex)] = {
        key: path.is_file() for key, path in expected_gifs(dex).items()
    }
out = ROOT / "bibliotheque/01_POKEMON/RECUPERATION_GEN9_906_1025_AUDIT.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(json.dumps({"report": str(out), "species": 120, "battle_gap_species": len(IDS)}, ensure_ascii=False))
