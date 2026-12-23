#!/usr/bin/env python3
"""Create a sanitized index of Pokémon Royal animation references.

Only metadata is emitted: source path, line number, asset filename, likely
animation API names and a SHA-256 of the matching line. No source code is copied.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
from collections import Counter
from pathlib import Path

TEXT_EXTENSIONS = {
    ".rb", ".txt", ".ini", ".yaml", ".yml", ".json", ".xml", ".csv",
    ".js", ".ts", ".py", ".md",
}
API_RE = re.compile(
    r"(?i)\b(pb(?:common)?animation|show_animation|display_animation|"
    r"animation(?:_id|_name)?|sprite_animation|play_animation|"
    r"pb(?:show|display)animation)\b"
)
SKIP_DIRS = {".git", "node_modules", "vendor", "cache", "tmp", "temp"}


def sha(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--project-root", required=True, type=Path)
    ap.add_argument("--script-root", action="append", default=[], type=Path)
    ap.add_argument("--output", required=True, type=Path)
    args = ap.parse_args()

    project = args.project_root.resolve()
    roots = [project] + [p.resolve() for p in args.script_root if p.exists()]
    animation_files = sorted(
        p for p in project.rglob("*")
        if p.is_file() and "graphics/animations/" in p.as_posix().lower()
    )
    asset_names = {p.name.lower(): p.relative_to(project).as_posix()
                   for p in animation_files}
    name_patterns = [
        (name, path, re.compile(re.escape(name), re.IGNORECASE))
        for name, path in sorted(asset_names.items(), key=lambda x: -len(x[0]))
    ]

    hits = []
    scanned = []
    seen = set()
    for root in roots:
        if not root.exists():
            continue
        for source in root.rglob("*"):
            if not source.is_file():
                continue
            # Check only paths relative to the scanned root. Absolute runner paths
            # commonly contain /tmp/, which must not suppress every source file.
            try:
                relative_parts = source.relative_to(root).parts
            except ValueError:
                relative_parts = source.parts
            if any(part.lower() in SKIP_DIRS for part in relative_parts):
                continue
            if source.suffix.lower() not in TEXT_EXTENSIONS:
                continue
            try:
                raw = source.read_bytes()
                text = raw.decode("utf-8-sig")
            except (OSError, UnicodeDecodeError):
                continue
            if "\x00" in text[:4096]:
                continue
            identity = (str(source), sha(text))
            if identity in seen:
                continue
            seen.add(identity)
            try:
                rel = source.relative_to(project).as_posix()
            except ValueError:
                rel = "temporary_scripts/" + source.name
            scanned.append({"source": rel, "bytes": len(raw), "lines": text.count("\n") + 1})
            for line_no, line in enumerate(text.splitlines(), 1):
                found = []
                for name, asset_path, pattern in name_patterns:
                    if pattern.search(line):
                        found.append((name, asset_path))
                api = sorted(set(API_RE.findall(line)), key=str.lower)
                if found:
                    for name, asset_path in found:
                        hits.append({
                            "source": rel,
                            "line": line_no,
                            "asset": asset_path,
                            "api_candidates": ";".join(api),
                            "line_sha256": sha(line.strip()),
                        })
                elif api:
                    hits.append({
                        "source": rel,
                        "line": line_no,
                        "asset": "",
                        "api_candidates": ";".join(api),
                        "line_sha256": sha(line.strip()),
                    })

    args.output.mkdir(parents=True, exist_ok=True)
    hits.sort(key=lambda x: (x["source"].lower(), x["line"], x["asset"].lower()))
    with (args.output / "animation-reference-hits.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["source", "line", "asset", "api_candidates", "line_sha256"])
        writer.writeheader()
        writer.writerows(hits)

    per_asset = Counter(h["asset"] for h in hits if h["asset"])
    per_source = Counter(h["source"] for h in hits)
    report = {
        "project": "Pokémon Royal",
        "mode": "sanitized_metadata_only",
        "source_code_included": False,
        "animation_asset_count": len(animation_files),
        "text_source_files_scanned": len(scanned),
        "reference_rows": len(hits),
        "distinct_assets_referenced": len(per_asset),
        "assets_without_filename_reference": sorted(
            set(asset_names.values()) - {h["asset"] for h in hits if h["asset"]}
        ),
        "assets_with_most_references": [
            {"asset": k, "references": v} for k, v in per_asset.most_common(100)
        ],
        "sources_with_most_hits": [
            {"source": k, "hits": v} for k, v in per_source.most_common(100)
        ],
        "scanned_sources": sorted(scanned, key=lambda x: x["source"].lower()),
        "notes": [
            "A matching filename proves a textual reference, not runtime execution.",
            "API candidates are heuristic names; validate them against surrounding script structure.",
            "No source-code lines or script contents are emitted."
        ],
    }
    (args.output / "summary.json").write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    print(json.dumps({
        "animation_asset_count": len(animation_files),
        "text_source_files_scanned": len(scanned),
        "reference_rows": len(hits),
        "distinct_assets_referenced": len(per_asset),
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
