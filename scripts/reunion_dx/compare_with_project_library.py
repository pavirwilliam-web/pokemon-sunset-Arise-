#!/usr/bin/env python3
"""Compare Re:Union DX files with the project's existing library without copying either side."""
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

SOURCE_ROOTS = [("mega_download", Path("work/reunion-dx/download")), ("zip_extracted", Path("work/reunion-dx/extracted"))]
LIBRARY = Path("bibliotheque")
REPORTS = Path("work/reunion-dx/reports")
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".bmp", ".gif", ".webp"}
AUDIO_EXTS = {".ogg", ".wav", ".mp3", ".mid", ".midi", ".flac", ".m4a", ".aac"}
DEST = {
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
def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def norm_name(path):
    stem = path.stem.lower()
    stem = re.sub(r"^(front|back|shiny|normal|icon|sprite)[ _.-]+", "", stem)
    return re.sub(r"[^a-z0-9]+", "", stem)

def dhash(path):
    try:
        from PIL import Image
        with Image.open(path) as im:
            im.seek(0)
            im = im.convert("L").resize((9, 8))
            px = list(im.getdata())
        bits = 0
        for y in range(8):
            for x in range(8):
                bits = (bits << 1) | (1 if px[y * 9 + x] > px[y * 9 + x + 1] else 0)
        return bits
    except Exception:
        return None

def category_for(rel):
    p = Path(rel)
    ext = p.suffix.lower()
    if ext in AUDIO_EXTS:
        return "08_AUDIO"
    if ext in {".ttf", ".otf", ".woff", ".woff2", ".txt", ".md", ".csv", ".ini", ".xml", ".po", ".mo"}:
        return "10_TEXTES_POLICES"
    low = rel.lower()
    tests = [
        ("07_COMBATS_EFFETS", r"battle|battler|battleback|moveanim|animation|mega|evolution|status|effect"),
        ("06_INTERFACE", r"interface|(^|[/_. -])ui([/_. -]|$)|menu|window|hud|bag|storage|pcbox|party"),
        ("03_OBJETS", r"item|pokeball|ball|helditem|medicine|berry|tmhm|keyitem"),
        ("02_PERSONNAGES_PNJ", r"trainer|npc|character|charset|people|player|portrait|overworld|follower"),
        ("05_CARTES", r"(^|[/_. -])(map|maps|encounter|region|connection)([/_. -]|$)"),
        ("04_ENVIRONNEMENT_TILESETS", r"tileset|autotile|terrain|building|interior|exterior|house|cave|forest|tree|water|rock|ground|decor"),
        ("01_POKEMON", r"pokemon|pok[eé]mon|species|dex|pokedex|frontsprite|backsprite|shiny|regional|mega"),
        ("09_DONNEES_MECANIQUES", r"\.(rb|rxdata|rvdata|rvdata2|json|yaml|yml|dat|bin)$|script|plugin|ability|moves?|attack|types?"),
    ]
    for cat, pattern in tests:
        if re.search(pattern, low, re.I):
            return cat
    return "11_AUTRES_A_VERIFIER"

def main():
    available_roots = [(area, root) for area, root in SOURCE_ROOTS if root.is_dir()]
    if not available_roots:
        raise SystemExit("Missing both MEGA download and extracted resource directories.")
    if not LIBRARY.is_dir():
        raise SystemExit("Project library directory bibliotheque/ is missing from checkout.")
    REPORTS.mkdir(parents=True, exist_ok=True)
    source_files = [
        (p, area, p.relative_to(root).as_posix())
        for area, root in available_roots
        for p in root.rglob("*")
        if p.is_file() and not (area == "mega_download" and p.suffix.lower() == ".zip")
    ]
    library_files = [p for p in LIBRARY.rglob("*") if p.is_file()]
    by_hash, by_name, by_category = defaultdict(list), defaultdict(list), defaultdict(list)
    library_meta = {}
    for p in library_files:
        digest = sha256(p)
        category = next((k for k, v in DEST.items() if p.is_relative_to(LIBRARY / v)), "11_AUTRES_A_VERIFIER")
        meta = {"path": p.as_posix(), "sha256": digest, "size": p.stat().st_size, "category": category}
        library_meta[p] = meta
        by_hash[digest].append(meta)
        if norm_name(p):
            by_name[norm_name(p)].append(meta)
        by_category[category].append((p, dhash(p) if p.suffix.lower() in IMAGE_EXTS else None))

    results = []
    counts = Counter()
    for src, source_area, relative_path in source_files:
        rel = f"{source_area}/{relative_path}"
        cat = category_for(rel)
        digest = sha256(src)
        exact = by_hash.get(digest, [])
        name_matches = by_name.get(norm_name(src), []) if norm_name(src) else []
        visual_matches = []
        source_hash = dhash(src) if src.suffix.lower() in IMAGE_EXTS else None
        if source_hash is not None:
            dest_cat = DEST.get(cat)
            candidates = by_category.get(cat, [])
            # Restrict visual comparison to the matching library family when possible.
            for target, target_hash in candidates:
                if target_hash is None:
                    continue
                distance = (source_hash ^ target_hash).bit_count()
                if distance <= 8:
                    visual_matches.append({"path": target.as_posix(), "dhash_distance": distance})
            visual_matches.sort(key=lambda x: x["dhash_distance"])
            visual_matches = visual_matches[:10]
        if exact:
            status = "identical_sha256"
        elif name_matches:
            status = "same_normalized_filename"
        elif visual_matches:
            status = "visually_similar_image_candidate"
        else:
            status = "no_match_found_in_current_library"
        counts[status] += 1
        results.append({
            "source_path": rel,
            "category": cat,
            "sha256": digest,
            "size_bytes": src.stat().st_size,
            "comparison_status": status,
            "exact_matches": exact,
            "same_name_candidates": name_matches[:20],
            "visual_similarity_candidates": visual_matches,
            "manual_review_required": status != "identical_sha256",
        })

    payload = {
        "source": "loose files in work/reunion-dx/download plus safely extracted files in work/reunion-dx/extracted",
        "comparison_target": "bibliotheque/",
        "method": "SHA-256 exact comparison, normalized filename candidates, and perceptual dHash for images",
        "limits": [
            "No files are copied, overwritten, deleted, or published by this comparison.",
            "Visual similarity is a candidate signal, not proof that two sprites are equivalent.",
            "A missing match means only that no match was found in the currently checked-out bibliotheque/ folder.",
            "Only files present in the repository checkout are compared; untracked local files and external archives are not visible.",
        ],
        "counts": dict(sorted(counts.items())),
        "files": results,
    }
    (REPORTS / "RESOURCE_COMPARISON.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    with (REPORTS / "RESOURCE_COMPARISON.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["source_path", "category", "comparison_status", "size_bytes", "exact_matches", "same_name_candidates", "visual_similarity_candidates"])
        writer.writeheader()
        for item in results:
            writer.writerow({k: json.dumps(item[k], ensure_ascii=False) if isinstance(item[k], (list, dict)) else item[k] for k in writer.fieldnames})
    lines = [
        "# Re:Union DX — comparison with Pokémon Sunset Arise library", "",
        f"- Re:Union DX resource files checked (ZIP containers excluded): {len(source_files)}",
        f"- Existing library files checked: {len(library_files)}",
        "- Comparison target: bibliotheque/",
        "", "| Result | Files |", "|---|---:|",
    ]
    for key, value in sorted(counts.items()):
        lines.append(f"| {key} | {value} |")
    lines += [
        "", "## Interpretation",
        "- identical_sha256: byte-for-byte duplicate already present.",
        "- same_normalized_filename: same normalized filename; inspect content before deciding.",
        "- visually_similar_image_candidate: perceptual image candidate only; inspect sprites manually.",
        "- no_match_found_in_current_library: no match found in the checked-out library; candidate for further review, not automatic approval.",
        "", "No files are imported or replaced. Rights, credits, technical compatibility, dimensions, animation frames and visual quality require separate checks.",
        "Full per-file results: RESOURCE_COMPARISON.json and RESOURCE_COMPARISON.csv.",
    ]
    (REPORTS / "RESOURCE_COMPARISON.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Compared {len(source_files)} source files against {len(library_files)} project library files.")
    print(json.dumps(dict(counts), indent=2))

if __name__ == "__main__":
    main()
