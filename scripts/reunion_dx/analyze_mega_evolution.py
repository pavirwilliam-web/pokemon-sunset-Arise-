from __future__ import annotations

import csv
import json
from pathlib import Path

ROOTS = [Path("work/reunion-dx/download"), Path("work/reunion-dx/extracted")]
REPORTS = Path("work/reunion-dx/reports")
REPORTS.mkdir(parents=True, exist_ok=True)

MEGA_TERMS = (
    "mega evolution", "mega-evolution", "mega_evolution", "megaevolution",
    "mega stone", "mega-stone", "mega_stone", "mega ring", "mega-ring",
    "mega_ring", "keystone", "mega", "evolution",
)
MECHANIC_TERMS = (
    "mega evolution", "mega-evolution", "mega_evolution", "megaevolution",
    "mega stone", "mega-stone", "mega_stone", "mega ring", "mega-ring",
    "mega_ring", "keystone", "mega evolve", "megaevolve", "mega_form",
    "mega form", "megaform", "canmegaevolve",
)
TEXT_EXTENSIONS = {
    ".rb", ".py", ".js", ".ts", ".json", ".yaml", ".yml", ".ini", ".cfg",
    ".txt", ".csv", ".xml", ".toml", ".md", ".dat", ".asm",
}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp"}
AUDIO_EXTENSIONS = {".ogg", ".wav", ".mp3", ".mid", ".midi", ".flac", ".m4a"}
MAX_TEXT_BYTES = 3 * 1024 * 1024
MAX_SNIPPETS_PER_FILE = 30
MAX_TOTAL_SNIPPETS = 2500

def image_size(path: Path):
    try:
        from PIL import Image
        with Image.open(path) as img:
            return img.width, img.height, getattr(img, "n_frames", 1), img.format
    except Exception:
        return None, None, None, None

def text_snippets(path: Path):
    try:
        if path.stat().st_size > MAX_TEXT_BYTES:
            return []
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception:
        return []
    found = []
    for line_no, line in enumerate(text.splitlines(), 1):
        if any(term in line.lower() for term in MECHANIC_TERMS):
            found.append({"line": line_no, "text": line.strip()[:500]})
            if len(found) >= MAX_SNIPPETS_PER_FILE:
                break
    return found

records = []
evidence = []
seen = set()
for root in ROOTS:
    if not root.exists():
        continue
    for path in sorted(p for p in root.rglob("*") if p.is_file()):
        try:
            rel = path.relative_to(root).as_posix()
            identity = (str(root), rel)
            if identity in seen:
                continue
            seen.add(identity)
            lower = (rel + " " + path.name).lower()
            suffix = path.suffix.lower()
            path_match = any(term in lower for term in MEGA_TERMS)
            pokemon_context = any(term in lower for term in ("pokemon", "species", "pbs", "forms", "form"))
            snippets = text_snippets(path) if suffix in TEXT_EXTENSIONS else []
            text_match = bool(snippets)
            if not (path_match or text_match):
                continue

            width = height = frames = image_format = None
            if suffix in IMAGE_EXTENSIONS:
                width, height, frames, image_format = image_size(path)

            kind = "data_or_script"
            if suffix in IMAGE_EXTENSIONS:
                kind = "image_or_sprite"
            elif suffix in AUDIO_EXTENSIONS:
                kind = "audio_or_sound"
            elif suffix in {".rxdata", ".dat", ".bin", ".rgssad"}:
                kind = "packed_or_binary_data"

            row = {
                "source_area": root.as_posix(),
                "path": rel,
                "extension": suffix,
                "size_bytes": path.stat().st_size,
                "match_type": "path_and_content" if path_match and text_match else
                              "path_name" if path_match else "text_content",
                "resource_kind": kind,
                "pokemon_context_hint": pokemon_context,
                "width_px": width,
                "height_px": height,
                "frames": frames,
                "image_format": image_format,
                "evidence_snippets": snippets,
            }
            records.append(row)
            if snippets:
                evidence.append({
                    "source_area": root.as_posix(),
                    "path": rel,
                    "snippets": snippets,
                })
        except OSError as exc:
            records.append({
                "source_area": root.as_posix(),
                "path": str(path),
                "match_type": "read_error",
                "error": str(exc),
            })

records.sort(key=lambda x: (x.get("resource_kind", ""), x.get("path", "").lower()))
csv_path = REPORTS / "REUNION_DX_MEGA_EVOLUTION_ASSETS.csv"
fields = [
    "source_area", "path", "extension", "size_bytes", "match_type",
    "resource_kind", "pokemon_context_hint", "width_px", "height_px",
    "frames", "image_format",
]
with csv_path.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=fields)
    writer.writeheader()
    for row in records:
        writer.writerow({key: row.get(key) for key in fields})

json_path = REPORTS / "REUNION_DX_MEGA_EVOLUTION_EVIDENCE.json"
json_path.write_text(
    json.dumps({
        "status": "static_mechanics_and_asset_audit",
        "matched_files": len(records),
        "text_files_with_mechanic_evidence": len(evidence),
        "records": records,
        "text_evidence": evidence[:MAX_TOTAL_SNIPPETS],
        "limits": [
            "No downloaded executable, script, plugin, or game is run.",
            "Packed or encrypted data is not decrypted or reverse engineered.",
            "Text evidence is keyword-based and requires human review.",
            "Image dimensions and frame counts do not establish visual compatibility.",
            "An inventory match does not establish permission to reuse or republish assets.",
            "The audit reports candidate resources; it does not import them into Sunset Arise.",
        ],
    }, indent=2, ensure_ascii=False) + "\n",
    encoding="utf-8",
)

counts = {}
for row in records:
    kind = row.get("resource_kind", "unknown")
    counts[kind] = counts.get(kind, 0) + 1

lines = [
    "# Re:Union DX — Mega Evolution audit",
    "",
    "## Purpose",
    "Identify candidate resources and static code/data evidence relevant to implementing Mega Evolution in Pokémon Sunset Arise.",
    "",
    "## Results",
    "- Candidate files: **%d**" % len(records),
    "- Text files containing Mega Evolution-related terms: **%d**" % len(evidence),
    "",
    "### Candidate types",
]
for kind, count in sorted(counts.items()):
    lines.append("- %s: %d" % (kind, count))
lines += [
    "",
    "## What this audit looks for",
    "- Mega Evolution rules and battle flow: activation conditions, once-per-battle limits, form changes, turn timing, reversion, restrictions and edge cases.",
    "- Mega Stones, Key Stones, Mega Ring and other related items or data records.",
    "- Mega Pokémon species/form data, stats, types, abilities, learnsets and form identifiers when exposed in readable files.",
    "- Mega Evolution cut-ins, transformation animations, battle sprites, back sprites, icons, particles, backgrounds and sound effects.",
    "- Image width, height, format and animation frame count where the image can be decoded.",
    "",
    "## Review cautions",
    "- A keyword match is a candidate, not proof that the file implements Mega Evolution.",
    "- Proprietary packed data may not expose its contents to this static audit.",
    "- No game code, executable, plugin or script is executed.",
    "- No assets are copied into the Sunset Arise game by this workflow.",
    "- Reuse rights must be checked separately; public download access is not a reuse licence.",
    "",
    "## Files",
    "- REUNION_DX_MEGA_EVOLUTION_ASSETS.csv — candidate files and technical image dimensions.",
    "- REUNION_DX_MEGA_EVOLUTION_EVIDENCE.json — file-level details and matching text snippets.",
    "- REUNION_DX_MEGA_EVOLUTION_REPORT.md — this summary.",
]
(REPORTS / "REUNION_DX_MEGA_EVOLUTION_REPORT.md").write_text(
    "\n".join(lines) + "\n", encoding="utf-8"
)
print("Mega Evolution audit complete: %d candidate files, %d text-evidence files." %
      (len(records), len(evidence)))
