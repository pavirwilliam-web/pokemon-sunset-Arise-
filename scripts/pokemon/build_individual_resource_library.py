#!/usr/bin/env python3
"""Build one non-certifying resource manifest per National Dex entry (001-1025)."""
import csv, json, re, urllib.request
from pathlib import Path

ROOT = Path(".")
OUT = ROOT / "bibliotheque/01_POKEMON/INDIVIDUELS"
DEX_MAX = 1025

# PokéSprite Gen 8 uses base species filenames for these alternate-form Pokédex slugs.
PC_SPRITE_ALIASES = {
    386: "deoxys", 413: "wormadam", 487: "giratina", 492: "shaymin",
    550: "basculin", 555: "darmanitan", 592: "frillish", 593: "jellicent",
    641: "tornadus", 642: "thundurus", 645: "landorus", 647: "keldeo",
    648: "meloetta", 668: "pyroar", 678: "meowstic", 681: "aegislash",
    710: "pumpkaboo", 711: "gourgeist", 718: "zygarde", 741: "oricorio",
    745: "lycanroc", 746: "wishiwashi", 774: "minior", 778: "mimikyu",
    849: "toxtricity", 875: "eiscue", 876: "indeedee", 877: "morpeko",
    892: "urshifu", 902: "basculegion", 905: "enamorus",
}
SHOWDOWN = ROOT / "assets/pokemon/showdown"
OVERWORLD = ROOT / "assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters"
PC_ROOT = ROOT / "assets/pokemon/box"
CRIES = ROOT / "assets/audio/pokemon-cries/pokeapi/pokemon/latest"

def files_under(path):
    return sorted(p.as_posix() for p in path.rglob("*") if p.is_file()) if path.exists() else []

def species_slugs():
    url = "https://raw.githubusercontent.com/PokeAPI/pokeapi/master/data/v2/csv/pokemon.csv"
    with urllib.request.urlopen(url, timeout=45) as response:
        rows = csv.DictReader(response.read().decode("utf-8").splitlines())
        found = {}
        for row in rows:
            sid = int(row["species_id"])
            pid = int(row["id"])
            if 1 <= sid <= DEX_MAX and sid not in found:
                found[sid] = row["identifier"]
            if pid == sid and 1 <= sid <= DEX_MAX:
                found[sid] = row["identifier"]
        if len(found) != DEX_MAX:
            raise RuntimeError(f"Expected 1025 species slugs, got {len(found)}")
        return found

def starts_with_dex_id(path, dex):
    name = Path(path).name
    return re.match(rf"^{dex}(?:[-_.]|$)", name) is not None

def main():
    slugs = species_slugs()
    showdown = files_under(SHOWDOWN)
    overworld = files_under(OVERWORLD)
    pc = files_under(PC_ROOT)
    cries = files_under(CRIES)
    summary = {"dex_entries": DEX_MAX, "entries": [], "warning": "Inventory of file paths only; no visual, animation, directional, audio, form-completeness or style certification."}
    OUT.mkdir(parents=True, exist_ok=True)
    for dex in range(1, DEX_MAX + 1):
        slug = slugs[dex]
        key = f"{dex:04d}"
        battle = [p for p in showdown if starts_with_dex_id(p, dex)]
        ow = [p for p in overworld if re.match(rf"^{key}(?:[a-z0-9_-]*)?\.png$", Path(p).name, re.I)]
        pc_files = [p for p in pc if p.lower().endswith(".png") and (
            Path(p).stem.lower() == slug or Path(p).stem.lower().startswith(slug + "-") or
            Path(p).stem.lower() == PC_SPRITE_ALIASES.get(dex, "") or
            Path(p).stem.lower() == key or Path(p).stem.lower().startswith(key + "-")
        )]
        cry = [p for p in cries if Path(p).stem == str(dex)]
        resources = {
            "battle_gif_candidates": battle,
            "overworld_png_candidates": ow,
            "pc_sprite_candidates": sorted(pc_files),
            "cry_candidates": cry,
        }
        categories = {
            "GIF combat avant/arrière normal + shiny": bool(battle),
            "Overworld normal + shiny": bool(ow),
            "Sprite PC/équipe normal": bool(pc_files),
            "Cri": bool(cry),
        }
        record = {
            "national_dex": dex, "slug": slug,
            "status": "CANDIDAT — CONTRÔLE FINAL EN ATTENTE",
            "certified_available": False,
            "resource_path_inventory": resources,
            "path_presence_only": categories,
            "required_manual_checks": [
                "Vérifier chaque forme officielle séparément (formes régionales, Méga, Primo-Résurgence, Gigamax, Paradoxe, sexe, motifs et autres formes pertinentes).",
                "Vérifier les 4 variantes GIF : face avant normal, face arrière normal, face avant shiny, face arrière shiny.",
                "Confirmer visuellement le style pixel art 5G pour les GIF de combat.",
                "Vérifier les overworlds normal et shiny, toutes les directions et les formes requises.",
                "Vérifier le sprite PC/équipe normal et le cri correspondant.",
            ],
            "notes": "Les chemins listés sont des candidats repérés dans assets/. Leur présence ne prouve ni leur conformité, ni leur intégrité, ni la couverture complète des formes."
        }
        folder = OUT / f"{key}-{slug}"
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "manifest.json").write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        summary["entries"].append({
            "national_dex": dex, "slug": slug, "folder": folder.as_posix(),
            "battle_gif_candidates": len(battle), "overworld_png_candidates": len(ow),
            "pc_sprite_candidates": len(pc_files), "cry_candidates": len(cry),
            "status": record["status"]
        })
    (OUT / "INDEX.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = [
        "# Registre individuel des 1 025 Pokémon",
        "",
        "Chaque dossier contient un inventaire de chemins candidats vers les ressources déjà présentes dans `assets/`. Les binaires ne sont pas dupliqués.",
        "",
        "**Statut commun : CANDIDAT — CONTRÔLE FINAL EN ATTENTE. Aucune espèce n'est certifiée disponible par ce registre.**",
        "",
        "| N° | Espèce | GIF candidats | Overworld candidats | PC candidats | Cri candidat | Fiche |",
        "|---:|---|---:|---:|---:|---:|---|"
    ]
    for e in summary["entries"]:
        lines.append(f"| {e['national_dex']:04d} | {e['slug']} | {e['battle_gif_candidates']} | {e['overworld_png_candidates']} | {e['pc_sprite_candidates']} | {e['cry_candidates']} | [Ouvrir]({e['folder']}/manifest.json) |")
    lines += [
        "",
        "## Limites",
        "- Inventaire fondé sur les noms et chemins uniquement.",
        "- Il ne confirme pas les variantes avant/arrière, shiny, directions, animations, style 5G, qualité audio ou correspondance exacte.",
        "- Les formes officielles doivent être contrôlées séparément. Une seule forme requise incomplète rend l'espèce entière incomplète.",
        "- Les ressources restent dans leurs dossiers sources sous `assets/`; les fiches individuelles évitent les copies binaires et conservent les chemins d'origine.",
    ]
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Generated {DEX_MAX} individual Pokémon manifests.")
if __name__ == "__main__":
    main()
