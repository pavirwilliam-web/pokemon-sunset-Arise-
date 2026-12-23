#!/usr/bin/env python3
from pathlib import Path
import csv, hashlib, json

ROOT = Path(".")
REG = ROOT / "assets/pokemon/box/pokesprite/gen8/regular"
SHINY = ROOT / "assets/pokemon/box/pokesprite/gen8/shiny"
MEGA_GIFS = ROOT / "assets/pokemon/battle/mega/animated"
PRIMAL_REG = ["groudon-primal", "kyogre-primal"]
OUT = ROOT / "bibliotheque/01_POKEMON/MEGA_COUVERTURE"
MANIFEST_PATH = OUT / "IMPORT_EBDX_MEGA_MANIFEST.json"
OUT.mkdir(parents=True, exist_ok=True)

ROSTER = [
 "venusaur-mega","charizard-mega-x","charizard-mega-y","blastoise-mega","alakazam-mega","gengar-mega","kangaskhan-mega","pinsir-mega","gyarados-mega","aerodactyl-mega","mewtwo-mega-x","mewtwo-mega-y","ampharos-mega","scizor-mega","heracross-mega","houndoom-mega","tyranitar-mega","blaziken-mega","gardevoir-mega","mawile-mega","aggron-mega","medicham-mega","manectric-mega","banette-mega","absol-mega","latias-mega","latios-mega","garchomp-mega","lucario-mega","abomasnow-mega",
 "beedrill-mega","pidgeot-mega","slowbro-mega","steelix-mega","sceptile-mega","swampert-mega","sableye-mega","sharpedo-mega","camerupt-mega","altaria-mega","glalie-mega","salamence-mega","metagross-mega","rayquaza-mega","lopunny-mega","gallade-mega","audino-mega","diancie-mega",
 "clefable-mega","victreebel-mega","starmie-mega","dragonite-mega","meganium-mega","feraligatr-mega","skarmory-mega","froslass-mega","emboar-mega","excadrill-mega","scolipede-mega","scrafty-mega","eelektross-mega","chandelure-mega","chesnaught-mega","delphox-mega","greninja-mega","pyroar-mega","floette-eternal-mega","malamar-mega","barbaracle-mega","dragalge-mega","hawlucha-mega","zygarde-complete-mega","drampa-mega","falinks-mega",
 "raichu-mega-x","raichu-mega-y","chimecho-mega","absol-mega-z","staraptor-mega","garchomp-mega-z","lucario-mega-z","heatran-mega","darkrai-mega","golurk-mega","meowstic-mega","crabominable-mega","golisopod-mega","magearna-mega","zeraora-mega","scovillain-mega","glimmora-mega","tatsugiri-mega","baxcalibur-mega"
]
if len(ROSTER) != 93 or len(set(ROSTER)) != 93:
    raise SystemExit(f"Expected 93 unique Mega Dex entries, got {len(ROSTER)}")

def file_hash(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def form_slug(name: str) -> str:
    n = name.removeprefix("Mega ").strip()
    special = {
        "Charizard X": "charizard-mega-x", "Charizard Y": "charizard-mega-y",
        "Mewtwo X": "mewtwo-mega-x", "Mewtwo Y": "mewtwo-mega-y",
        "Raichu X": "raichu-mega-x", "Raichu Y": "raichu-mega-y",
        "Absol Z": "absol-mega-z", "Garchomp Z": "garchomp-mega-z", "Lucario Z": "lucario-mega-z",
        "Floette": "floette-eternal-mega", "Zygarde": "zygarde-complete-mega",
    }
    if n in special:
        return special[n]
    if n.startswith("Magearna"):
        return "magearna-mega"
    if n.startswith("Tatsugiri"):
        return "tatsugiri-mega"
    return n.split(" (", 1)[0].lower().replace(" ", "-") + "-mega"

manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8")) if MANIFEST_PATH.is_file() else {}
asset_records = manifest.get("asset_files", [])
verified_records = []
for record in asset_records:
    path = ROOT / record["destination"]
    valid = path.is_file() and file_hash(path) == record["sha256"]
    verified_records.append({**record, "verified": valid})

by_form = {}
by_slug = {}
for record in verified_records:
    key = (record.get("species"), record.get("form"))
    by_form.setdefault(key, set())
    if record["verified"]:
        by_form[key].add(record.get("asset_kind"))
    by_slug.setdefault(form_slug(record.get("form_name", "")), set())
    if record["verified"] and record.get("asset_kind") in ("icon_regular", "icon_shiny"):
        by_slug[form_slug(record.get("form_name", ""))].add(record["asset_kind"])

rows = []
for index, slug in enumerate(ROSTER):
    legacy_reg = REG / f"{slug}.png"
    legacy_shiny = SHINY / f"{slug}.png"
    ebdx_kinds = by_slug.get(slug, set())
    regular_ok = legacy_reg.is_file() or "icon_regular" in ebdx_kinds
    shiny_ok = legacy_shiny.is_file() or "icon_shiny" in ebdx_kinds
    regular_source = "PokéSprite Gen 8" if legacy_reg.is_file() else "EBDX Renovation" if "icon_regular" in ebdx_kinds else ""
    shiny_source = "PokéSprite Gen 8" if legacy_shiny.is_file() else "EBDX Renovation" if "icon_shiny" in ebdx_kinds else ""
    era = "XY" if index < 30 else "ORAS" if index < 48 else "ZA" if index < 74 else "DLC"
    rows.append({
        "slug": slug, "name": slug.replace("-", " ").title(), "era": era,
        "pc_regular": regular_ok, "pc_shiny": shiny_ok,
        "pc_regular_source": regular_source, "pc_shiny_source": shiny_source,
    })

battle_kinds = ("front", "back", "front_shiny", "back_shiny")
battle_complete = sum(1 for kinds in by_form.values() if all(k in kinds for k in battle_kinds))
battle_files = {k: sum(1 for r in verified_records if r.get("asset_kind") == k and r["verified"]) for k in battle_kinds}
gen9_regular_icons = sum(1 for r in verified_records if r.get("asset_kind") == "icon_regular" and r.get("source_group") == "legends_ZA_and_Mega_Dimension" and r["verified"])
gen9_shiny_icons = sum(1 for r in verified_records if r.get("asset_kind") == "icon_shiny" and r.get("source_group") == "legends_ZA_and_Mega_Dimension" and r["verified"])
gen9_icon_forms = {
    (r.get("species"), r.get("form")) for r in verified_records
    if r.get("source_group") == "legends_ZA_and_Mega_Dimension" and r.get("asset_kind") == "icon_regular" and r["verified"]
}
actual_gifs = sorted(p.name for p in MEGA_GIFS.glob("*.gif")) if MEGA_GIFS.exists() else []
readme = MEGA_GIFS / "README.md"
declared_gifs = sum(1 for line in readme.read_text(encoding="utf-8").splitlines() if line.startswith("|") and ".gif" in line.lower()) if readme.exists() else 0
primal_regular = sum(1 for slug in PRIMAL_REG if (REG / f"{slug}.png").is_file())
primal_shiny = sum(1 for slug in PRIMAL_REG if (SHINY / f"{slug}.png").is_file())

with (OUT / "COUVERTURE_MEGA_93_FORMES.csv").open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

payload = {
    "reference": "https://bulbapedia.bulbagarden.net/wiki/Mega_Evolution",
    "reference_accessed": "2026-12-23",
    "official_mega_dex_entries": 93,
    "visual_mega_forms": manifest.get("visual_mega_forms_in_source", len(by_form)),
    "regular_icons": sum(x["pc_regular"] for x in rows),
    "shiny_icons": sum(x["pc_shiny"] for x in rows),
    "missing_regular": [x["slug"] for x in rows if not x["pc_regular"]],
    "missing_shiny": [x["slug"] for x in rows if not x["pc_shiny"]],
    "verified_ebdx_assets": sum(1 for r in verified_records if r["verified"]),
    "expected_ebdx_assets": len(asset_records),
    "battle_forms_complete": battle_complete,
    "battle_sprite_files": battle_files,
    "gen9_visual_forms_with_pc_icons": len(gen9_icon_forms),
    "gen9_pc_icon_regular_files": gen9_regular_icons,
    "gen9_pc_icon_shiny_files": gen9_shiny_icons,
    "declared_received_gifs": declared_gifs,
    "actual_gif_files": actual_gifs,
    "actual_gif_count": len(actual_gifs),
    "primal_reversion_regular_icons": primal_regular,
    "primal_reversion_shiny_icons": primal_shiny,
    "forms": rows,
    "limits": [
        "Path and SHA-256 validation is automated; manual visual and animation review remains for later engine integration.",
        "The official Mega Evolution Pokédex has 93 entries; the EBDX source contains 96 visual forms because Magearna and Tatsugiri have separately represented visual variants.",
        "The 16 owner-provided GIFs are present in the repository and archived in the library; they cover four complete visual Mega forms (Eelektross, Hawlucha, Drampa and Eternal Floette). The other 92 of 96 visual Mega forms do not yet have owner-provided animated GIF sets in this folder.",
        "Primal Reversion is tracked separately and is not counted among Mega forms.",
    ],
}
(OUT / "COUVERTURE_MEGA_93_FORMES.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

lines = [
    "# Couverture des Méga-Évolutions — 93 entrées / 96 formes visuelles",
    "",
    f"- Icônes PC normales : **{payload['regular_icons']}/93 entrées**",
    f"- Icônes PC shiny : **{payload['shiny_icons']}/93 entrées**",
    f"- Formes visuelles avec les 4 sprites de combat : **{battle_complete}/96**",
    f"- Sprites de combat vérifiés : front {battle_files['front']}/96, back {battle_files['back']}/96, front shiny {battle_files['front_shiny']}/96, back shiny {battle_files['back_shiny']}/96",
    f"- Icônes EBDX Gen 9 : **{gen9_regular_icons}/48 normales, {gen9_shiny_icons}/48 shiny**",
    f"- Fichiers EBDX vérifiés SHA-256 : **{payload['verified_ebdx_assets']}/{payload['expected_ebdx_assets']}**",
    f"- GIF notés comme reçus : {declared_gifs}; binaires présents : {len(actual_gifs)}",
    f"- Primo-Résurgence (icônes PokéSprite) : {primal_regular}/2 normales, {primal_shiny}/2 shiny",
    "",
    "## Entrées encore sans icône normale",
]
lines += [f"- {x['slug']}" for x in rows if not x["pc_regular"]]
lines += ["", "## Entrées encore sans icône shiny"]
lines += [f"- {x['slug']}" for x in rows if not x["pc_shiny"]]
lines += ["", "## Limites"] + ["- " + x for x in payload["limits"]]
(OUT / "COUVERTURE_MEGA_93_FORMES.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Mega coverage: {payload['regular_icons']}/93 Dex entries, {battle_complete}/96 battle forms, {payload['verified_ebdx_assets']}/{payload['expected_ebdx_assets']} EBDX assets verified.")
