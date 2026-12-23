#!/usr/bin/env python3
"""Audit physical library copies against canonical assets and their manifest."""
from __future__ import annotations

from pathlib import Path
import collections
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]
manifest_path = ROOT / "bibliotheque/INVENTAIRE_COPIES_PHYSIQUES.json"
data = json.loads(manifest_path.read_text(encoding="utf-8"))
records = data.get("files", [])
missing = []
mismatch = []
missing_sources = []
counts = collections.Counter()
classifications = collections.Counter()
bytes_total = 0


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


for rec in records:
    src = ROOT / rec["source"]
    dst = ROOT / rec["library_path"]
    parts = rec["library_path"].split("/")
    section = parts[1] if len(parts) > 1 else "unknown"
    counts[section] += 1
    classifications[rec.get("classification", "standard")] += 1
    bytes_total += int(rec.get("size_bytes", 0))
    if not src.is_file():
        missing_sources.append(rec["source"])
        continue
    if not dst.is_file():
        missing.append(rec["library_path"])
        continue
    if src.stat().st_size != dst.stat().st_size or sha(src) != sha(dst):
        mismatch.append({"source": rec["source"], "library": rec["library_path"]})

royal = [r for r in records if r["source"].startswith("assets/ui/pokemon-royal/extracted-staging/")]
royal_excluded = [r for r in royal if r.get("classification") == "excluded_combat_environment"]
royal_title = [r for r in royal if r.get("classification") == "excluded_title_screen"]
royal_candidates = [r for r in royal if r.get("classification") == "interface_candidate"]
report = {
    "manifest_mapping_version": data.get("mapping_version"),
    "manifest_file_count": len(records),
    "bytes_referenced": bytes_total,
    "missing_source_roots": data.get("missing_source_roots", []),
    "missing_source_files": missing_sources,
    "missing_library_copies": missing,
    "hash_or_size_mismatches": mismatch,
    "counts_by_section": dict(sorted(counts.items())),
    "counts_by_classification": dict(sorted(classifications.items())),
    "pokemon_royal": {
        "manifested_files": len(royal),
        "interface_candidates": len(royal_candidates),
        "excluded_combat_environment": len(royal_excluded),
        "excluded_title_screen": len(royal_title),
        "excluded_paths": [r["source"] for r in royal_excluded + royal_title],
    },
}
out = ROOT / "bibliotheque/AUDIT_INTEGRITE_BIBLIOTHEQUE.json"
out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
lines = [
    "# Audit d’intégrité des copies physiques de la bibliothèque",
    "",
    "Audit comparant chaque entrée de INVENTAIRE_COPIES_PHYSIQUES.json à son fichier source et à sa copie physique. Les empreintes SHA-256 sont recalculées.",
    "",
    f"- Entrées examinées : **{len(records)}**",
    f"- Sources absentes : **{len(missing_sources)}**",
    f"- Copies bibliothèque absentes : **{len(missing)}**",
    f"- Écarts de taille ou SHA-256 : **{len(mismatch)}**",
    "",
    "## Pokémon Royal",
    "",
    f"- Fichiers Royal inventoriés : **{len(royal)}**",
    f"- Candidats d’interface : **{len(royal_candidates)}**",
    f"- Ressources exclues (fonds/sols/plateformes de combat) archivées séparément : **{len(royal_excluded)}**",
    f"- Écrans titre exclus et archivés séparément : **{len(royal_title)}**",
    "",
    "## Répartition par rubrique",
    "",
]
lines += [f"- {key} : **{value}**" for key, value in sorted(counts.items())]
for title, items in [
    ("Racines sources absentes du mapping", report["missing_source_roots"]),
    ("Fichiers sources absents", missing_sources),
    ("Copies physiques absentes", missing),
    ("Fichiers dont le contenu diffère", mismatch),
]:
    lines += ["", "## " + title, ""]
    lines += [f"- {item}" for item in items] if items else ["- Aucun."]
lines += [
    "",
    "L’audit vérifie la fidélité des copies inventoriées ; il ne juge pas leur qualité artistique, leur compatibilité moteur ni l’exhaustivité de la source d’origine.",
    "",
]
(ROOT / "bibliotheque/AUDIT_INTEGRITE_BIBLIOTHEQUE.md").write_text("\n".join(lines), encoding="utf-8")
print(
    f"Examined {len(records)} copies; missing={len(missing)} "
    f"mismatches={len(mismatch)} source_missing={len(missing_sources)}"
)
if missing or mismatch or missing_sources:
    raise SystemExit("L’audit d’intégrité a détecté des anomalies.")
