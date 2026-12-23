#!/usr/bin/env python3
"""Reconcile Re:Union DX staging and source library without copying or duplicating assets."""
from __future__ import annotations
import csv, hashlib, json
from pathlib import Path

ROOT = Path(".")
STAGING_MANIFEST = ROOT / "assets/reunion-dx/staging/IMPORT_MANIFEST.json"
LIBRARY_MANIFEST = ROOT / "assets/reunion-dx/library/IMPORT_MANIFEST.json"
REPORT_MD = ROOT / "assets/reunion-dx/RECONCILIATION_STAGING_VS_LIBRARY.md"
REPORT_JSON = ROOT / "assets/reunion-dx/RECONCILIATION_STAGING_VS_LIBRARY.json"
TILESET_INDEX = ROOT / "bibliotheque/04_TILESETS/REUNION_DX_IMPORT_INDEX.csv"
TILESET_REFERENCE = ROOT / "bibliotheque/04_TILESETS/REUNION_DX_IMPORT_REFERENCE.md"

def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

staging = json.loads(STAGING_MANIFEST.read_text(encoding="utf-8"))
library = json.loads(LIBRARY_MANIFEST.read_text(encoding="utf-8"))
staged_rows = staging.get("files", [])
library_rows = library.get("files", [])
excluded_rows = library.get("excluded", [])
lib_by_source = {row["source"]: row for row in library_rows}
excluded_by_source = {row["source"]: row for row in excluded_rows}

if len(staged_rows) != int(staging.get("staged_files", -1)):
    raise SystemExit("Staging manifest count does not match its files array.")
if len(library_rows) != int(library.get("imported_files", -1)):
    raise SystemExit("Library manifest count does not match its files array.")
if len(excluded_rows) != int(library.get("excluded_ui_files", -1)):
    raise SystemExit("Excluded UI count does not match its excluded array.")

category_stats = {}
missing = []
mismatches = []
for row in staged_rows:
    category = row["category"]
    stats = category_stats.setdefault(category, {"staged": 0, "imported": 0, "excluded_by_policy": 0, "missing": 0, "hash_mismatch": 0})
    stats["staged"] += 1
    imported = lib_by_source.get(row["source"])
    excluded = excluded_by_source.get(row["source"])
    if imported:
        if imported.get("sha256") != row.get("sha256") or int(imported.get("size_bytes", -1)) != int(row.get("size_bytes", -2)):
            stats["hash_mismatch"] += 1
            mismatches.append({"source": row["source"], "category": category, "staging_sha256": row.get("sha256"), "library_sha256": imported.get("sha256")})
            continue
        library_path = ROOT / imported["path"]
        if not library_path.is_file() or library_path.stat().st_size != int(row["size_bytes"]) or sha256(library_path) != row["sha256"]:
            stats["hash_mismatch"] += 1
            mismatches.append({"source": row["source"], "category": category, "path": imported["path"], "reason": "physical library file missing or hash mismatch"})
            continue
        stats["imported"] += 1
    elif excluded:
        if excluded.get("reason") != "Pokémon Z is the selected UI source":
            missing.append({"source": row["source"], "category": category, "reason": "excluded for an unrecognized reason"})
            stats["missing"] += 1
            continue
        staging_path = ROOT / row["path"]
        if not staging_path.is_file() or staging_path.stat().st_size != int(row["size_bytes"]) or sha256(staging_path) != row["sha256"]:
            stats["hash_mismatch"] += 1
            mismatches.append({"source": row["source"], "category": category, "path": row["path"], "reason": "excluded staging file missing or hash mismatch"})
            continue
        stats["excluded_by_policy"] += 1
    else:
        missing.append({"source": row["source"], "category": category})
        stats["missing"] += 1

staged_sources = {row["source"] for row in staged_rows}
orphan_library = sorted(set(lib_by_source) - staged_sources)
orphan_excluded = sorted(set(excluded_by_source) - staged_sources)
if missing or mismatches or orphan_library or orphan_excluded:
    raise SystemExit(json.dumps({
        "missing": missing[:20], "hash_mismatches": mismatches[:20],
        "orphan_library_entries": orphan_library[:20], "orphan_excluded_entries": orphan_excluded[:20]
    }, ensure_ascii=False, indent=2))

tiles = [row for row in staged_rows if row["category"] == "04_ENVIRONNEMENT_TILESETS"]
TILESET_INDEX.parent.mkdir(parents=True, exist_ok=True)
with TILESET_INDEX.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["source_path", "library_path", "size_bytes", "sha256"])
    writer.writeheader()
    for row in sorted(tiles, key=lambda x: x["source"].casefold()):
        writer.writerow({
            "source_path": row["source"],
            "library_path": "assets/reunion-dx/library/" + row["source"],
            "size_bytes": row["size_bytes"],
            "sha256": row["sha256"],
        })
TILESET_REFERENCE.write_text(
    "# Re:Union DX — référence des tilesets déjà importés\n\n"
    f"- Ressources environnement/tilesets recensées : **{len(tiles)}**.\n"
    "- Les fichiers sont déjà conservés dans assets/reunion-dx/library/ avec leurs chemins source d'origine.\n"
    "- L'index CSV associé permet de les retrouver sans recopier les binaires dans bibliotheque/04_TILESETS/.\n"
    "- La copie physique est volontairement évitée pour ne pas dupliquer les ressources entre catégories.\n"
    "- Les empreintes SHA-256 sont comparées entre les manifestes staging et library par le workflow de réconciliation.\n",
    encoding="utf-8",
)

payload = {
    "source": "Re:Union DX staging manifest compared with the promoted source library manifest",
    "staging_files": len(staged_rows),
    "library_imported_files": len(library_rows),
    "excluded_ui_files": len(excluded_rows),
    "accounted_for": sum(x["imported"] + x["excluded_by_policy"] for x in category_stats.values()),
    "missing_files": len(missing),
    "hash_mismatches": len(mismatches),
    "orphan_library_entries": len(orphan_library),
    "orphan_excluded_entries": len(orphan_excluded),
    "category_stats": category_stats,
    "tileset_index_rows": len(tiles),
    "policy": library.get("policy"),
    "authorization": library.get("authorization"),
    "notes": [
        "The 4,416 character/PNJ resources and 569 environment/tileset resources are already imported into assets/reunion-dx/library/ and hash-match the staging inventory.",
        "The 681 files not promoted to the source library are explicitly excluded by the existing policy because Pokémon Z is the selected UI source; they remain preserved in staging and are not missing.",
        "No binary assets are copied or overwritten by this reconciliation workflow.",
    ],
}
REPORT_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
lines = [
    "# Re:Union DX — réconciliation staging / bibliothèque source",
    "",
    f"- Fichiers dans le staging : **{len(staged_rows)}**",
    f"- Fichiers déjà importés dans la bibliothèque source : **{len(library_rows)}**",
    f"- Fichiers exclus par la politique UI : **{len(excluded_rows)}**",
    f"- Fichiers manquants : **{len(missing)}**",
    f"- Différences SHA-256 / taille : **{len(mismatches)}**",
    f"- Total pris en compte : **{payload['accounted_for']}/{len(staged_rows)}**",
    "",
    "## Détail par catégorie",
    "",
    "| Catégorie | Staging | Importés | Exclus par politique | Manquants |",
    "|---|---:|---:|---:|---:|",
]
for category, stats in sorted(category_stats.items()):
    lines.append(f"| {category} | {stats['staged']} | {stats['imported']} | {stats['excluded_by_policy']} | {stats['missing']} |")
lines += [
    "",
    "## Confirmation des ressources environnement",
    f"- **{len(tiles)} tilesets/autotiles** sont déjà présents dans la bibliothèque source et référencés dans bibliotheque/04_TILESETS/REUNION_DX_IMPORT_INDEX.csv.",
    "- Aucun binaire n'est recopié dans les dossiers de catégories : le chemin source est conservé pour éviter les doublons.",
    "",
    "## Politique",
    "- Les 681 ressources UI restent exclues de la bibliothèque source car Pokémon Z est la source UI retenue pour Sunset Arise.",
    "- Elles restent toutefois conservées dans le staging, avec leurs empreintes.",
    "- Aucun fichier n'est supprimé, déplacé ou écrasé par ce workflow.",
    "",
]
REPORT_MD.write_text("\n".join(lines), encoding="utf-8")
print(f"Re:Union DX reconciliation: {payload['accounted_for']}/{len(staged_rows)} accounted for; {len(tiles)} tilesets already imported; zero missing or mismatched.")
