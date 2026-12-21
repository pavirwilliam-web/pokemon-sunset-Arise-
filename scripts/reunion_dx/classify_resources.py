#!/usr/bin/env python3
"""Classify recovered Re:Union DX files by path/name and extension; never execute them."""
import json
import re
from collections import Counter
from pathlib import Path

ROOTS = [("mega_download", Path("work/reunion-dx/download")), ("zip_extracted", Path("work/reunion-dx/extracted"))]
OUT = Path("work/reunion-dx/reports")
CATEGORIES = {
    "01_POKEMON": "Pokémon: species sprites, forms, icons and Pokémon data",
    "02_PERSONNAGES_PNJ": "Player characters, trainers, NPCs, portraits and character animations",
    "03_OBJETS": "Items, Poké Balls, held items, item icons and item data",
    "04_ENVIRONNEMENT_TILESETS": "Tilesets, terrain, buildings, interiors, plants and map scenery",
    "05_CARTES": "Maps, map metadata, encounters and map connections",
    "06_INTERFACE": "Menus, windows, HUD, bag, PC, box and interface graphics",
    "07_COMBATS_EFFETS": "Battlebacks, move animations, status effects, Mega Evolution and battle UI effects",
    "08_AUDIO": "Music, sound effects, cries and voice/audio files",
    "09_DONNEES_MECANIQUES": "Scripts and structured game data; retained as inert files, never executed",
    "10_TEXTES_POLICES": "Text, localization, message files and fonts",
    "11_AUTRES_A_VERIFIER": "Unclassified or ambiguous files requiring human review",
}
AUDIO = {".ogg", ".wav", ".mp3", ".mid", ".midi", ".flac", ".m4a", ".aac"}
IMAGE = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"}
DATA = {".rxdata", ".rb", ".json", ".yaml", ".yml", ".dat", ".bin", ".marshal", ".rvdata", ".rvdata2"}
TEXT = {".txt", ".md", ".csv", ".ini", ".xml", ".po", ".mo"}
SCRIPT = {".rb", ".js", ".py", ".dll", ".so", ".exe", ".bat", ".cmd", ".ps1"}
DESTINATIONS = {
    "01_POKEMON": "01_POKEMON",
    "02_PERSONNAGES_PNJ": "02_PERSONNAGES",
    "03_OBJETS": "06_OBJETS",
    "04_ENVIRONNEMENT_TILESETS": "04_TILESETS",
    "05_CARTES": "05_CARTES",
    "06_INTERFACE": "03_INTERFACE",
    "07_COMBATS_EFFETS": "08_EFFETS_VISUELS",
    "08_AUDIO": "07_AUDIO",
    "09_DONNEES_MECANIQUES": "09_DONNEES_ET_MECANIQUES",
    "10_TEXTES_POLICES": "10_TEXTES_ET_POLICES",
}
RULES = [
    ("07_COMBATS_EFFETS", re.compile(r"(battle|battler|battleback|moveanim|animation|anim|mega|evolution|status|damage|hitfx|effect)", re.I)),
    ("06_INTERFACE", re.compile(r"(interface|(^|[/_. -])ui([/_. -]|$)|menu|window|hud|bag|storage|pcbox|boxscreen|party|command)", re.I)),
    ("03_OBJETS", re.compile(r"(item|items|pokeball|ball[s]?|helditem|medicine|berry|tmhm|keyitem|itemicon)", re.I)),
    ("02_PERSONNAGES_PNJ", re.compile(r"(trainer|npc|character|charset|people|player|portrait|overworld|follower)", re.I)),
    ("05_CARTES", re.compile(r"(^|[/_. -])(map|maps|encounter|region|connection|metadata)([/_. -]|$)", re.I)),
    ("04_ENVIRONNEMENT_TILESETS", re.compile(r"(tileset|autotile|terrain|building|interior|exterior|house|cave|forest|tree|water|rock|ground|decor)", re.I)),
    ("01_POKEMON", re.compile(r"(pokemon|pok[eé]mon|species|dex|pokedex|frontsprite|backsprite|shiny|form|regional)", re.I)),
    ("09_DONNEES_MECANIQUES", re.compile(r"(script|plugin|mechanic|ability|abilities|moves?|attack|types?|growth|experience|evolutiondata|rxdata|marshal)", re.I)),
    ("10_TEXTES_POLICES", re.compile(r"(font|language|locale|text|message|dialog|translation|string)", re.I)),
]
def classify(rel):
    ext = Path(rel).suffix.lower()
    if ext in AUDIO:
        return "08_AUDIO", "audio-extension"
    if ext in {".ttf", ".otf", ".woff", ".woff2"}:
        return "10_TEXTES_POLICES", "font-extension"
    if ext in {".rb", ".js", ".py", ".dll", ".so", ".exe", ".bat", ".cmd", ".ps1", ".rxdata", ".rvdata", ".rvdata2", ".json", ".yaml", ".yml"}:
        for category, pattern in RULES:
            if category == "09_DONNEES_MECANIQUES" and pattern.search(rel):
                return category, "data-name"
        return "09_DONNEES_MECANIQUES", "data-extension"
    if ext in TEXT:
        return "10_TEXTES_POLICES", "text-extension"
    for category, pattern in RULES:
        if pattern.search(rel):
            return category, "path-or-name"
    if ext in IMAGE:
        return "11_AUTRES_A_VERIFIER", "image-needs-visual-review"
    return "11_AUTRES_A_VERIFIER", "no-rule-match"

def main():
    available_roots = [(area, root) for area, root in ROOTS if root.is_dir()]
    if not available_roots:
        raise SystemExit("Missing both MEGA download and extracted resource directories.")
    OUT.mkdir(parents=True, exist_ok=True)
    records, totals, reasons = [], Counter(), Counter()
    for area, root in available_roots:
        for path in sorted(p for p in root.rglob("*") if p.is_file()):
            if area == "mega_download" and path.suffix.lower() == ".zip":
                continue
            rel = path.relative_to(root).as_posix()
            category, reason = classify(rel)
            size = path.stat().st_size
            records.append({
                "source_path": f"{area}/{rel}", "source_area": area, "category": category,
                "classification_basis": reason, "size_bytes": size,
                "review_required": category == "11_AUTRES_A_VERIFIER",
                "proposed_library_destination": (
                    f"bibliotheque/{DESTINATIONS[category]}/"
                    if category in DESTINATIONS
                    else "bibliotheque/11_DOCUMENTATION/a_verifier/"
                ),
            })
            totals[category] += 1
            reasons[reason] += 1
    result = {
        "source": "Re:Union DX MEGA download",
        "method": "filename/path/extension heuristics over loose downloads and safely extracted ZIP contents; no file execution or content mutation",
        "categories": CATEGORIES,
        "counts": dict(sorted(totals.items())),
        "classification_reasons": dict(sorted(reasons.items())),
        "files": records,
    }
    (OUT / "RESOURCE_CLASSIFICATION.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    lines = [
        "# Re:Union DX — resource classification", "",
        "First-pass routing aid based on extensions and names/paths; not a compatibility verdict or redistribution authorization.", "",
        "| Category | Files |", "|---|---:|",
    ]
    for key, description in CATEGORIES.items():
        lines.append(f"| {key} — {description} | {totals[key]} |")
    lines += [
        "", "## Safety and review rules",
        "- Original files remain unchanged in work/reunion-dx/download/.",
        "- ZIP contents are extracted by the separate path-safe inspection step; no script execution, plugin loading, or executable launch.",
        "- Audio extensions take precedence over name matching, so cries and music remain audio.",
        "- Unmatched images require visual inspection.",
        "- Classification does not prove RPG Maker XP compatibility, ownership, or permission to publish.",
        "- Proposed library destinations are metadata only; no resources are copied into the public repository.",
        "", "Detailed per-file paths, sizes, categories and review flags are in RESOURCE_CLASSIFICATION.json.",
    ]
    (OUT / "RESOURCE_CLASSIFICATION.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Classified {len(records)} files into {len(CATEGORIES)} categories.")
    for key, count in sorted(totals.items()):
        print(f"{key}: {count}")

if __name__ == "__main__":
    main()
