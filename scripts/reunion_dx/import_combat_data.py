#!/usr/bin/env python3
"""Copy Re:Union combat/species source data files without executing game code."""
from __future__ import annotations
import hashlib, json, shutil
from pathlib import Path

SOURCE = Path("work/reunion-dx/extracted/archive_001/Data")
DEST = Path("assets/reunion-dx/data/source")
ALLOWED = {".dat", ".ebdx", ".list", ".txt"}
EXCLUDED_NAMES = {"debuglog.txt"}

def digest(path: Path) -> str:
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    if not SOURCE.is_dir():
        raise SystemExit(f"Expected extracted source directory is missing: {SOURCE}")
    rows=[]
    for src in sorted(p for p in SOURCE.rglob("*") if p.is_file()):
        if src.suffix.lower() not in ALLOWED or src.name.lower() in EXCLUDED_NAMES:
            continue
        rel=src.relative_to(SOURCE)
        dst=DEST/rel
        dst.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(src,dst)
        rows.append({"path":dst.as_posix(),"source":"Data/"+rel.as_posix(),
                     "size_bytes":dst.stat().st_size,"sha256":digest(dst),
                     "format":src.suffix.lower()})
    if not rows:
        raise SystemExit("No allowed Data/*.dat, *.ebdx, *.list or *.txt files were found.")
    DEST.mkdir(parents=True,exist_ok=True)
    manifest={"source":"Pokémon Re:Union DX original archive supplied by project owner",
              "purpose":"Preserve source species, forms, items, moves, abilities, descriptions, animation maps and related game data.",
              "policy":"Raw source data copied unchanged. No scripts, plugins, executables, RXDATA or runtime libraries copied or executed.",
              "files_count":len(rows),"files":rows}
    root=DEST.parent
    (root/"DATA_IMPORT_MANIFEST.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    (root/"DATA_README.md").write_text(
      "# Re:Union DX — données source Pokémon et combat\n\n"
      "Fichiers de données originaux copiés sans modification depuis Data/. Ils servent de source de référence pour extraire "
      "les espèces/formes, objets, descriptions, effets, capacités, talents, types, associations capacité-animation et textes.\n\n"
      "Les fichiers ne sont pas exécutés. Les RXDATA, scripts, plugins, exécutables et bibliothèques du moteur sont exclus. "
      "Le manifeste DATA_IMPORT_MANIFEST.json conserve chemins, tailles et SHA-256.\n",encoding="utf-8")
    print(f"Copied {len(rows)} source data files ({sum(x['size_bytes'] for x in rows)} bytes).")
if __name__=="__main__": main()
