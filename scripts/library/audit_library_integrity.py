#!/usr/bin/env python3
"""Audit physical library copies against canonical assets and their manifest."""
from pathlib import Path
import hashlib,json,collections
ROOT=Path(__file__).resolve().parents[2]
manifest_path=ROOT/"bibliotheque/INVENTAIRE_COPIES_PHYSIQUES.json"
data=json.loads(manifest_path.read_text(encoding="utf-8"))
records=data.get("files",[])
missing=[];mismatch=[];missing_sources=[];counts=collections.Counter();bytes_total=0
def sha(p):
 h=hashlib.sha256()
 with p.open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
 return h.hexdigest()
for rec in records:
 src=ROOT/rec["source"];dst=ROOT/rec["library_path"]
 section=rec["library_path"].split("/")[1] if len(rec["library_path"].split("/"))>1 else "unknown"
 counts[section]+=1;bytes_total+=int(rec.get("size_bytes",0))
 if not src.is_file():missing_sources.append(rec["source"]);continue
 if not dst.is_file():missing.append(rec["library_path"]);continue
 if src.stat().st_size!=dst.stat().st_size or sha(src)!=sha(dst):mismatch.append({"source":rec["source"],"library":rec["library_path"]})
report={"manifest_mapping_version":data.get("mapping_version"),"manifest_file_count":len(records),"bytes_referenced":bytes_total,"missing_source_roots":data.get("missing_source_roots",[]),"missing_source_files":missing_sources,"missing_library_copies":missing,"hash_or_size_mismatches":mismatch,"counts_by_section":dict(sorted(counts.items()))}
out=ROOT/"bibliotheque/AUDIT_INTEGRITE_BIBLIOTHEQUE.json"
out.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
lines=["# Audit d’intégrité des copies physiques de la bibliothèque","","Audit comparant chaque entrée de INVENTAIRE_COPIES_PHYSIQUES.json à son fichier source et à sa copie physique. Les empreintes SHA-256 sont recalculées.","",f"- Entrées examinées : **{len(records)}**",f"- Sources absentes : **{len(missing_sources)}**",f"- Copies bibliothèque absentes : **{len(missing)}**",f"- Écarts de taille ou SHA-256 : **{len(mismatch)}**","", "## Répartition par rubrique",""]
lines += [f"- {k} : **{v}**" for k,v in sorted(counts.items())]
for title,items in [("Racines sources absentes du mapping",report["missing_source_roots"]),("Fichiers sources absents",missing_sources),("Copies physiques absentes",missing),("Fichiers dont le contenu diffère",mismatch)]:
 lines += ["","## "+title,""] + ([f"- {x}" for x in items] if items else ["- Aucun."])
lines += ["","Le rapport JSON contient le détail complet. Cet audit vérifie la fidélité des copies inventoriées ; il ne juge pas leur qualité artistique, leur compatibilité moteur ni l’exhaustivité des ressources d’origine.",""]
(ROOT/"bibliotheque/AUDIT_INTEGRITE_BIBLIOTHEQUE.md").write_text("\n".join(lines),encoding="utf-8")
print(f"Examined {len(records)} copies; missing={len(missing)} mismatches={len(mismatch)} source_missing={len(missing_sources)}")
