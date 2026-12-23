#!/usr/bin/env python3
from pathlib import Path
import csv, json, re

ROOT=Path('.')
REG=ROOT/'assets/pokemon/box/pokesprite/gen8/regular'
SHINY=ROOT/'assets/pokemon/box/pokesprite/gen8/shiny'
MEGA=ROOT/'assets/pokemon/battle/mega/animated'
OUT=ROOT/'bibliotheque/01_POKEMON/MEGA_COUVERTURE'
OUT.mkdir(parents=True, exist_ok=True)

ROSTER = [
 'venusaur-mega','charizard-mega-x','charizard-mega-y','blastoise-mega','alakazam-mega','gengar-mega','kangaskhan-mega','pinsir-mega','gyarados-mega','aerodactyl-mega','mewtwo-mega-x','mewtwo-mega-y','ampharos-mega','scizor-mega','heracross-mega','houndoom-mega','tyranitar-mega','blaziken-mega','gardevoir-mega','mawile-mega','aggron-mega','medicham-mega','manectric-mega','banette-mega','absol-mega','latias-mega','latios-mega','garchomp-mega','lucario-mega','abomasnow-mega',
 'beedrill-mega','pidgeot-mega','slowbro-mega','steelix-mega','sceptile-mega','swampert-mega','sableye-mega','sharpedo-mega','camerupt-mega','altaria-mega','glalie-mega','salamence-mega','metagross-mega','rayquaza-mega','lopunny-mega','gallade-mega','audino-mega','diancie-mega',
 'clefable-mega','victreebel-mega','starmie-mega','dragonite-mega','meganium-mega','feraligatr-mega','skarmory-mega','froslass-mega','emboar-mega','excadrill-mega','scolipede-mega','scrafty-mega','eelektross-mega','chandelure-mega','chesnaught-mega','delphox-mega','greninja-mega','pyroar-mega','floette-eternal-mega','malamar-mega','barbaracle-mega','dragalge-mega','hawlucha-mega','zygarde-complete-mega','drampa-mega','falinks-mega',
 'raichu-mega-x','raichu-mega-y','chimecho-mega','absol-mega-z','staraptor-mega','garchomp-mega-z','lucario-mega-z','heatran-mega','darkrai-mega','golurk-mega','meowstic-mega','crabominable-mega','golisopod-mega','magearna-mega','zeraora-mega','scovillain-mega','glimmora-mega','tatsugiri-mega','baxcalibur-mega'
]
if len(ROSTER)!=93 or len(set(ROSTER))!=93: raise SystemExit(f'Expected 93 unique Mega entries, got {len(ROSTER)}')
rows=[]
for slug in ROSTER:
    rp=REG/f'{slug}.png'; sp=SHINY/f'{slug}.png'
    rows.append({'slug':slug,'name':slug.replace('-',' ').title(),'era':'XY' if ROSTER.index(slug)<30 else 'ORAS' if ROSTER.index(slug)<48 else 'ZA' if ROSTER.index(slug)<74 else 'DLC','pc_regular':rp.is_file(),'pc_shiny':sp.is_file(),'pc_regular_path':str(rp) if rp.is_file() else '', 'pc_shiny_path':str(sp) if sp.is_file() else ''})
actual=sorted(p.name for p in MEGA.glob('*.gif')) if MEGA.exists() else []
readme=MEGA/'README.md'
declared=sum(1 for line in readme.read_text(encoding='utf-8').splitlines() if line.startswith('|') and '.gif' in line.lower()) if readme.exists() else 0
with (OUT/'COUVERTURE_MEGA_93_FORMES.csv').open('w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
payload={'reference':'https://bulbapedia.bulbagarden.net/wiki/Mega_Evolution','reference_accessed':'2026-12-23','total':93,'regular_icons':sum(x['pc_regular'] for x in rows),'shiny_icons':sum(x['pc_shiny'] for x in rows),'missing_regular':[x['slug'] for x in rows if not x['pc_regular']],'missing_shiny':[x['slug'] for x in rows if not x['pc_shiny']],'declared_received_gifs':declared,'actual_gif_files':actual,'actual_gif_count':len(actual),'forms':rows,'limits':['Path-presence audit only; no visual validation.','The roster counts 93 Mega entries; Meowstic, Magearna and Tatsugiri have additional visual variants.','The ten GIF in the README are not considered imported unless their binary files exist.','No assets are copied or replaced by this workflow.','Primal Reversion is tracked separately.']}
(OUT/'COUVERTURE_MEGA_93_FORMES.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Mega Evolution coverage — 93 forms','',f"- Regular PC icons: {payload['regular_icons']}/93",f"- Shiny PC icons: {payload['shiny_icons']}/93",f"- GIF listed as received: {declared}",f"- Actual GIF binaries in dedicated folder: {len(actual)}",'','## Missing regular PC icons']
lines += [f"- {x['slug']}" for x in rows if not x['pc_regular']]
lines += ['','## Missing shiny PC icons']
lines += [f"- {x['slug']}" for x in rows if not x['pc_shiny']]
lines += ['','## Limits'] + ['- '+x for x in payload['limits']]
(OUT/'COUVERTURE_MEGA_93_FORMES.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f"Mega coverage: {payload['regular_icons']}/93 regular icons, {payload['shiny_icons']}/93 shiny icons, {len(actual)} actual GIFs.")