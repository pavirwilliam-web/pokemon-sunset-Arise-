#!/usr/bin/env python3
"""Fetch and safely unpack the three user-authorized Nintendo DS overworld packs."""
from __future__ import annotations
import html, os, re, shutil, urllib.request, zipfile
from pathlib import Path
from urllib.parse import urlencode

ROOT = Path(os.environ.get("GITHUB_WORKSPACE", ".")).resolve()
TMP = ROOT / "ds-human-overworld-downloads"
DEST = ROOT / "sunset-arise" / "assets" / "characters" / "overworld" / "ds" / "source-packs"
UA = "Mozilla/5.0 (compatible; PokemonSunsetAriseAssetImporter/1.0)"
PACKS = [
    {"key":"gen4-vanillasunshine","name":"ALL Official Gen 4 Overworld Sprites v1.5","author":"VanillaSunshine",
     "url":"https://drive.google.com/uc?"+urlencode({"export":"download","id":"1dAEg4aCqC1kYqR3NHgVAoWGHB-sMjWS-"}),
     "credits":["Neo-Spriteman","VanillaSunshine","PurpleZaffre","Maicerochico","AtomicReactor"],"source":"https://www.eeveeexpo.com/resources/404/"},
    {"key":"gen4-purplezaffre","name":"ULTIMATE Gen 4 Overworlds Pack","author":"PurpleZaffre",
     "url":"https://www.mediafire.com/file/vmrjeckhz5dclzr/Ultimate_Gen_4_Overworlds_Pack.zip/file",
     "credits":["PurpleZaffre"],"source":"https://www.eeveeexpo.com/resources/609/"},
    {"key":"gen5-purplezaffre","name":"ULTIMATE Gen 5 Overworlds Pack","author":"PurpleZaffre",
     "url":"https://mail.eeveeexpo.com/resources/619/download",
     "credits":["PurpleZaffre"],"source":"https://www.eeveeexpo.com/resources/619/"},
]

def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":UA})
    with urllib.request.urlopen(req,timeout=90) as r:
        return r.read(),r.headers.get("Content-Type",""),r.geturl()

def is_zip(data):
    return data.startswith((b"PK\x03\x04",b"PK\x05\x06",b"PK\x07\x08"))

def obtain_zip(url,target,depth=0):
    if depth>5: raise RuntimeError("Too many download redirects: "+url)
    data,ctype,final=get(url)
    if is_zip(data):
        target.write_bytes(data); return
    page=data.decode("utf-8",errors="replace")
    page=html.unescape(page)
    links=re.findall(r'https?://download\d+\.mediafire\.com/[^\s"\'<>]+',page)
    if links:
        obtain_zip(links[0],target,depth+1); return
    if "drive.google.com" in final or "drive.google.com" in url:
        token=re.search(r'name="confirm" value="([^"]+)"',page)
        fid=re.search(r'[?&]id=([^&]+)',url)
        if token and fid:
            next_url="https://drive.google.com/uc?"+urlencode({"export":"download","confirm":token.group(1),"id":fid.group(1)})
            obtain_zip(next_url,target,depth+1); return
    mf=re.search(r'https?://(?:www\.)?mediafire\.com/file/[^\s"\'<>]+',page)
    if mf:
        obtain_zip(mf.group(0),target,depth+1); return
    raise RuntimeError(f"Could not resolve ZIP: {url}; final={final}; type={ctype}; preview={page[:180]!r}")

def extract_safe(archive,destination):
    destination.mkdir(parents=True,exist_ok=True)
    count=0
    with zipfile.ZipFile(archive) as z:
        bad=z.testzip()
        if bad: raise RuntimeError("Corrupt ZIP member: "+bad)
        for info in z.infolist():
            name=info.filename.replace("\\","/")
            parts=Path(name).parts
            if name.startswith("/") or ".." in parts: raise RuntimeError("Unsafe ZIP path: "+info.filename)
            if info.is_dir(): continue
            out=(destination/name).resolve()
            if destination.resolve() not in out.parents: raise RuntimeError("ZIP path escapes destination: "+info.filename)
            out.parent.mkdir(parents=True,exist_ok=True)
            with z.open(info) as src,out.open("wb") as dst: shutil.copyfileobj(src,dst)
            count+=1
    return count

def main():
    TMP.mkdir(parents=True,exist_ok=True); DEST.mkdir(parents=True,exist_ok=True)
    results=[]
    for p in PACKS:
        archive=TMP/(p["key"]+".zip")
        target=DEST/p["key"]
        print("Downloading "+p["name"])
        obtain_zip(p["url"],archive)
        with zipfile.ZipFile(archive) as z:
            members=len([x for x in z.infolist() if not x.is_dir()])
            if z.testzip(): raise RuntimeError("ZIP integrity check failed: "+p["name"])
        if target.exists(): shutil.rmtree(target)
        count=extract_safe(archive,target)
        if count!=members: raise RuntimeError(f"Extraction mismatch for {p['name']}: {count}/{members}")
        results.append((p,archive.stat().st_size,count))
        print(f"Verified {p['name']}: {count} files")
    docs=ROOT/"sunset-arise"/"docs"/"third-party"/"ds-human-overworlds"
    docs.mkdir(parents=True,exist_ok=True)
    lines=[
      "# Nintendo DS human overworld sprite source packs","",
      "Imported following the project owner's report of direct oral permission from the named pack authors.",
      "Reported permission covers download, extraction, modification, conversion, resizing, renaming, reorganization, integration in Pokémon Sunset Arise, and public GitHub redistribution for this free, non-commercial fan game on browser and Android.",
      "No commercial-use permission was requested or granted. Do not monetize these assets or the game on the basis of these permissions.","",
      "## Required credits and source pages",""
    ]
    for p,size,count in results:
        lines += [f"### {p['name']}",f"- Author/compiler: {p['author']}",f"- Source page: {p['source']}",
                  f"- Credits to preserve: {', '.join(p['credits'])}",f"- ZIP size: {size} bytes",f"- Extracted files: {count}",""]
    lines += [
      "## Style separation",
      "- Gen 4 (DPPt/HGSS) packs remain separate from Gen 5 (BW/B2W2).",
      "- The two Gen 4 packs remain separate to preserve original structure and provenance.",
      "- This import does not resize, recolor, rename, or reinterpret animations.",
      "",
      "## Provenance",
      "- Original archive structures are preserved under assets/characters/overworld/ds/source-packs/.",
      "- Permission status is user-reported, not independently verified by the importer."
    ]
    (docs/"IMPORT_AND_CREDITS.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    (docs/"IMPORT_AUDIT.txt").write_text("\n".join(f"{p['key']}: {count} files; {size} archive bytes" for p,size,count in results)+"\n",encoding="utf-8")

if __name__=="__main__": main()
