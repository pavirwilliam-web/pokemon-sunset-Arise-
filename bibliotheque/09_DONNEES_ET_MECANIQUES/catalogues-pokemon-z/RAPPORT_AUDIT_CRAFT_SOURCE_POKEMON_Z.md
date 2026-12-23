# Audit des sources de craft — Pokémon Z v2.19.0

- Scripts RXDATA analysés : 255
- Scripts contenant des termes liés au craft : 38
- Entrées PBS items contenant des termes d'ingrédients/fabrication : 69
- Entrées de culture de baies : 64
- Le fichier brut Scripts.rxdata n'est pas ajouté au dépôt.
- Méthodes runtime de craft ciblées : pbItemCrafter, pbCraftItem.
- Constantes d'objets citées par le script : 0.

## Scripts candidats
### Settings (ID 3136021)
- 3 correspondance(s), 389 lignes.
- Ligne 31 — portée non identifiée — creación
- Ligne 33 — portée non identifiée — creación
- Ligne 155 — def pbPocketNames; return ["", — Ingredien

### PBEffects (ID 82042322)
- 1 correspondance(s), 170 lignes.
- Ligne 119 — module PBEffects — Craft

### PokeBattle_ActiveSideField (ID 94514945)
- 1 correspondance(s), 59 lignes.
- Ligne 7 — def initialize — Craft

### PokeBattle_Battler (ID 45323307)
- 1 correspondance(s), 3922 lignes.
- Ligne 2804 — def pbSuccessCheck(thismove,user,target,turneffects,accuracy=true) — Craft

### PokeBattle_Move (ID 5818042)
- 1 correspondance(s), 1745 lignes.
- Ligne 25 — class PokeBattle_Move — Creación

### PokeBattle_MoveEffects (ID 81220597)
- 19 correspondance(s), 10784 lignes.
- Ligne 1514 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 2309 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 2527 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 2603 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 2826 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 2873 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 3006 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 4498 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 4519 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 4695 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 5880 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 7200 — def pbMoveFailed(attacker,opponent) — PokeBall
- Ligne 8074 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — crear
- Ligne 8101 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 9356 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 9360 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 9377 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 9516 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft
- Ligne 10392 — def pbEffect(attacker,opponent,hitnum=0,alltargets=nil,showanimation=true) — Craft

### PokeBattle_Battle (ID 37140976)
- 15 correspondance(s), 4554 lignes.
- Ligne 58 — def pbThrowPokeBall(idxPokemon,ball,rareness=nil,showplayer=false) — PokeBall
- Ligne 591 — def pbIsUnlosableItem(pkmn,item) — CRAFT
- Ligne 3176 — def pbAttackPhase — pokeBall
- Ligne 3179 — def pbAttackPhase — pokeBall
- Ligne 3181 — def pbAttackPhase — POKEBALL
- Ligne 3182 — def pbAttackPhase — pokeBall, POKEBALL
- Ligne 3183 — def pbAttackPhase — POKEBALL
- Ligne 3185 — def pbAttackPhase — pokeBall
- Ligne 3188 — def pbAttackPhase — pokeBall
- Ligne 3190 — def pbAttackPhase — POKEBALL
- Ligne 3191 — def pbAttackPhase — pokeBall, POKEBALL
- Ligne 3192 — def pbAttackPhase — POKEBALL
- Ligne 3194 — def pbAttackPhase — pokeBall
- Ligne 3195 — def pbAttackPhase — PokeBall, pokeBall
- Ligne 4394 — def pbEndOfRoundPhase — Craft

### PokeBattle_AI (ID 87222320)
- 1 correspondance(s), 4418 lignes.
- Ligne 2046 — def pbGetMoveScore(move,attacker,opponent,skill=100) — PokeBall

### PokeBattle_Scene (ID 76643829)
- 16 correspondance(s), 3499 lignes.
- Ligne 802 — class PokeballSendOutAnimation — Pokeball
- Ligne 816 — def initialize(sprite,spritehash,pkmn,illusionpoke,doublebattle) — pokeball
- Ligne 817 — def initialize(sprite,spritehash,pkmn,illusionpoke,doublebattle) — pokeball
- Ligne 840 — def initialize(sprite,spritehash,pkmn,illusionpoke,doublebattle) — pokeball
- Ligne 841 — def initialize(sprite,spritehash,pkmn,illusionpoke,doublebattle) — pokeball
- Ligne 842 — def initialize(sprite,spritehash,pkmn,illusionpoke,doublebattle) — pokeball
- Ligne 870 — def dispose — pokeball
- Ligne 876 — def update — pokeball
- Ligne 891 — def update — pokeball
- Ligne 894 — def update — pokeball
- Ligne 944 — class PokeballPlayerSendOutAnimation — Pokeball
- Ligne 1156 — def pokeballThrow(ball,shakes,critical,targetBattler,scene,battler,burst=-1,showplayer=false) — pokeball
- Ligne 2163 — def pbTrainerSendOut(battlerindex,pkmn) — Pokeball
- Ligne 2238 — def pbSendOut(battlerindex,pkmn) # Player sending out Pokémon — Pokeball
- Ligne 2361 — def pbCommandMenuEx(index,texts,mode=0)      # Mode: 0 - regular battle — POKEBALL
- Ligne 3269 — def pbThrow(ball,shakes,critical,targetBattler,showplayer=false) — pokeball

### PokeBattle_SafariZone (ID 28830674)
- 1 correspondance(s), 235 lignes.
- Ligne 134 — def pbStartBattle — PokeBall

### PItem_Items (ID 91695940)
- 2 correspondance(s), 851 lignes.
- Ligne 64 — def pbIsPokeBall?(item) — PokeBall
- Ligne 112 — def pbIsMegaStone?(item)   # Does NOT include Red Orb/Blue Orb — CRAFT

### PItem_ItemEffects (ID 98118426)
- 3 correspondance(s), 2537 lignes.
- Ligne 2508 — def pbAmuleto(item,steps) — PokeBall
- Ligne 2534 — def pbAmuleto(item,steps) — PokeBall
- Ligne 2536 — def pbAmuleto(item,steps) — PokeBall

### PItem_PokeBalls (ID 71716027)
- 4 correspondance(s), 247 lignes.
- Ligne 39 — def pbBallTypeToBall(balltype) — POKEBALL
- Ligne 53 — def pbGetBallType(ball) — POKEBALL
- Ligne 78 — def pbGetBallType(ball) — POKEBALL
- Ligne 84 — def pbGetBallType(ball) — POKEBALL

### PokeBattle_Pokemon (ID 12627955)
- 2 correspondance(s), 987 lignes.
- Ligne 821 — def changeHappiness(method) — creación
- Ligne 883 — def calcStats — Creación

### Pokemon_MegaEvolution (ID 99154456)
- 2 correspondance(s), 2895 lignes.
- Ligne 1607 — def getBustedForm — CRAFT
- Ligne 1609 — def getBustedForm — CRAFT

### Pokemon_Evolution (ID 24965382)
- 2 correspondance(s), 992 lignes.
- Ligne 817 — def pbEvolution(cancancel=true) — POKEBALL
- Ligne 855 — def pbEvolution(cancancel=true) — POKEBALL

### PScreen_Pokedex (ID 45632055)
- 6 correspondance(s), 1134 lignes.
- Ligne 134 — def initialize(x,y,width,height) — pokeball
- Ligne 135 — def initialize(x,y,width,height) — pokeball
- Ligne 157 — def dispose — pokeball
- Ligne 158 — def dispose — pokeball
- Ligne 177 — def drawItem(index,count,rect) — pokeball
- Ligne 179 — def drawItem(index,count,rect) — pokeball

### PScreen_Party (ID 91591553)
- 13 correspondance(s), 1999 lignes.
- Ligne 217 — def initialize(pokemon,index,viewport=nil) — pokeball
- Ligne 218 — def initialize(pokemon,index,viewport=nil) — pokeball
- Ligne 244 — def initialize(pokemon,index,viewport=nil) — pokeball
- Ligne 245 — def initialize(pokemon,index,viewport=nil) — pokeball
- Ligne 246 — def initialize(pokemon,index,viewport=nil) — pokeball
- Ligne 260 — def initialize(pokemon,index,viewport=nil) — pokeball
- Ligne 274 — def dispose — pokeball
- Ligne 346 — def refresh — pokeball
- Ligne 347 — def refresh — pokeball
- Ligne 348 — def refresh — pokeball
- Ligne 349 — def refresh — pokeball
- Ligne 350 — def refresh — pokeball
- Ligne 440 — def update — pokeball

### PScreen_Mart (ID 23986370)
- 1 correspondance(s), 927 lignes.
- Ligne 742 — def pbBuyScreen — PokeBall

### Debug (ID 62327845)
- 2 correspondance(s), 965 lignes.
- Ligne 823 — def pbDebugMenu — crear
- Ligne 824 — def pbDebugMenu — crear

### Editor (ID 35205096)
- 2 correspondance(s), 4039 lignes.
- Ligne 2431 — def pbTrainerTypeEditorNew(trconst) — crear
- Ligne 2727 — def pbTrainerBattleEditor — crear

### Titulo (ID 83242313)
- 13 correspondance(s), 2793 lignes.
- Ligne 2219 — def initialize(bgm=EB_DEMO_BGM) — pokeball
- Ligne 2220 — def initialize(bgm=EB_DEMO_BGM) — pokeball
- Ligne 2221 — def initialize(bgm=EB_DEMO_BGM) — pokeball
- Ligne 2222 — def initialize(bgm=EB_DEMO_BGM) — pokeball
- Ligne 2223 — def initialize(bgm=EB_DEMO_BGM) — pokeball
- Ligne 2224 — def initialize(bgm=EB_DEMO_BGM) — pokeball
- Ligne 2225 — def initialize(bgm=EB_DEMO_BGM) — pokeball
- Ligne 2226 — def initialize(bgm=EB_DEMO_BGM) — pokeball
- Ligne 2227 — def initialize(bgm=EB_DEMO_BGM) — pokeball
- Ligne 2228 — def initialize(bgm=EB_DEMO_BGM) — pokeball
- Ligne 2280 — def play — pokeball
- Ligne 2285 — def play — pokeball
- Ligne 2288 — def play — pokeball

### Following (ID 67016850)
- 1 correspondance(s), 658 lignes.
- Ligne 16 — portée non identifiée — Crear

### Transiciones (ID 79263878)
- 1 correspondance(s), 3718 lignes.
- Ligne 1268 — def checkEBFolderPath — pokeball

### Cartelitos (ID 16717240)
- 1 correspondance(s), 573 lignes.
- Ligne 51 — portée non identifiée — crear

### Menu Mejorado (ID 87351322)
- 2 correspondance(s), 1679 lignes.
- Ligne 1372 — def initialize — Crear, craft
- Ligne 1375 — def initialize — Craft

### Crafteo (ID 76115243)
- 118 correspondance(s), 820 lignes.
- Ligne 2 — portée non identifiée — Craft
- Ligne 8 — portée non identifiée — receta
- Ligne 9 — portée non identifiée — RECETA, CRAFT
- Ligne 14 — portée non identifiée — receta
- Ligne 17 — def pbItemCrafter() — Craft
- Ligne 19 — def pbItemCrafter() — RECETA
- Ligne 21 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 22 — def pbItemCrafter() — POKEBALL
- Ligne 28 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 35 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 42 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 49 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 56 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 63 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 70 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 77 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 84 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 91 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 98 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 106 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 113 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 120 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 127 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 134 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 141 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 148 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 155 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 162 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 169 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 176 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 183 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 190 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 197 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 204 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 211 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 218 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 225 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 232 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 239 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 245 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 251 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 257 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 263 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 269 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 275 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 282 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 289 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 296 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 303 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 310 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 317 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 324 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 331 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 338 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 345 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 353 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 362 — def pbItemCrafter() — RECETA, CRAFT
- Ligne 370 — def pbItemCrafter() — receta
- Ligne 372 — def pbItemCrafter() — receta
- Ligne 382 — def pbItemCrafter() — ingredien
- Ligne 388 — def pbItemCrafter() — Craft
- Ligne 389 — def pbItemCrafter() — Craft
- Ligne 395 — class ItemCraft_Screen — Craft
- Ligne 404 — def pbStartScreen — Craft
- Ligne 411 — def pbStartScreen — RECETA
- Ligne 413 — class ItemCraft_Scene — Craft
- Ligne 433 — def pbStartScene(stock) — Craft
- Ligne 435 — def pbStartScene(stock) — Craft, craft
- Ligne 474 — def pbStartScene(stock) — RECETA
- Ligne 477 — def pbStartScene(stock) — RECETA
- Ligne 486 — def pbStartScene(stock) — Craft
- Ligne 488 — def pbStartScene(stock) — Craft
- Ligne 510 — def pbCraftItem(stock) — Craft
- Ligne 511 — def pbCraftItem(stock) — Receta
- Ligne 516 — def pbCraftItem(stock) — receta
- Ligne 527 — def pbCraftItem(stock) — receta
- Ligne 550 — def pbCraftItem(stock) — receta
- Ligne 564 — def pbCraftItem(stock) — receta
- Ligne 579 — def pbCraftItem(stock) — receta
- Ligne 593 — def pbCraftItem(stock) — receta

### Atajo Ball (ID 21105938)
- 2 correspondance(s), 186 lignes.
- Ligne 22 — def initialize(viewport=nil) — POKEBALL
- Ligne 24 — def initialize(viewport=nil) — POKEBALL

### Guia Personajes (ID 93171719)
- 20 correspondance(s), 466 lignes.
- Ligne 13 — portée non identifiée — receta
- Ligne 206 — def pbStartScreen — RECETA
- Ligne 228 — def pbStartScene(lista_infog) — Craft
- Ligne 230 — def pbStartScene(lista_infog) — Craft, craft
- Ligne 268 — def pbStartScene(lista_infog) — RECETA
- Ligne 271 — def pbStartScene(lista_infog) — RECETA
- Ligne 280 — def pbStartScene(lista_infog) — Craft
- Ligne 282 — def pbStartScene(lista_infog) — Craft
- Ligne 304 — def pbMenuInfog(lista_infog) — Receta
- Ligne 309 — def pbMenuInfog(lista_infog) — receta
- Ligne 320 — def pbMenuInfog(lista_infog) — receta
- Ligne 346 — def pbMenuInfog(lista_infog) — receta
- Ligne 364 — def pbMenuInfog(lista_infog) — receta
- Ligne 381 — def pbMenuInfog(lista_infog) — receta
- Ligne 389 — def pbMenuInfog(lista_infog) — receta
- Ligne 395 — def pbMenuInfog(lista_infog) — Craft
- Ligne 397 — def pbMenuInfog(lista_infog) — Craft
- Ligne 402 — def pbMenuInfog(lista_infog) — receta
- Ligne 437 — def pbRedrawMenu(index,volume) — Craft
- Ligne 439 — def pbRedrawMenu(index,volume) — Craft

### Objetos Batalla (ID 22274482)
- 3 correspondance(s), 709 lignes.
- Ligne 16 — class NewBattleBag — Pokéball
- Ligne 140 — def drawPocket(pocket,index) — Pokeball
- Ligne 141 — def drawPocket(pocket,index) — PokeBall

### Export to Showdown (ID 22994041)
- 1 correspondance(s), 159 lignes.
- Ligne 158 — def pbShowdown — crear

### Evolucion (ID 18130705)
- 3 correspondance(s), 928 lignes.
- Ligne 378 — def createEvolved — Pokeball
- Ligne 379 — def createEvolved — POKEBALL
- Ligne 418 — def createEvolved — POKEBALL

### Logros (ID 65572933)
- 1 correspondance(s), 551 lignes.
- Ligne 74 — portée non identifiée — receta

### Cambia Habilidades (ID 67738162)
- 1 correspondance(s), 121 lignes.
- Ligne 12 — def pbChangeAbility — Crear

### MostrarInicial (ID 41831845)
- 1 correspondance(s), 180 lignes.
- Ligne 63 — def mostrar_poke_animado — crear

### RandomObjects (ID 32065036)
- 5 correspondance(s), 517 lignes.
- Ligne 64 — module RandomizedChallenge — INGREDIEN
- Ligne 74 — module RandomizedChallenge — CRAFT
- Ligne 98 — module RandomizedChallenge — INGREDIEN
- Ligne 108 — module RandomizedChallenge — CRAFT
- Ligne 285 — def self.determine_random_item(original_item = PBItems::POKEBALL) — POKEBALL

### RandomMain (ID 73830048)
- 2 correspondance(s), 1575 lignes.
- Ligne 304 — module RandomizedChallenge — CRAFT
- Ligne 1005 — def random_form — Creación

### TorreBatalla (ID 64555967)
- 13 correspondance(s), 9659 lignes.
- Ligne 280 — portée non identifiée — CRAFT
- Ligne 1351 — portée non identifiée — CRAFT
- Ligne 3457 — portée non identifiée — CRAFT
- Ligne 3770 — portée non identifiée — CRAFT
- Ligne 5437 — portée non identifiée — CRAFT
- Ligne 6776 — portée non identifiée — CRAFT
- Ligne 7217 — portée non identifiée — CRAFT
- Ligne 7434 — portée non identifiée — CRAFT
- Ligne 7642 — portée non identifiée — CRAFT
- Ligne 8812 — portée non identifiée — CRAFT
- Ligne 8874 — portée non identifiée — CRAFT
- Ligne 9181 — portée non identifiée — CRAFT
- Ligne 9307 — portée non identifiée — CRAFT

## Éléments runtime extraits
### pbItemCrafter (ligne 17)
- Ligne 17 — 'def pbItemCrafter()'
- Ligne 21 — 'if $game_variables[RECETAS_CRAFTEO]>=0'
- Ligne 28 — 'if $game_variables[RECETAS_CRAFTEO]>=1'
- Ligne 35 — 'if $game_variables[RECETAS_CRAFTEO]>=2'
- Ligne 42 — 'if $game_variables[RECETAS_CRAFTEO]>=3'
- Ligne 49 — 'if $game_variables[RECETAS_CRAFTEO]>=4'
- Ligne 56 — 'if $game_variables[RECETAS_CRAFTEO]>=5'
- Ligne 63 — 'if $game_variables[RECETAS_CRAFTEO]>=6'
- Ligne 70 — 'if $game_variables[RECETAS_CRAFTEO]>=7'
- Ligne 77 — 'if $game_variables[RECETAS_CRAFTEO]>=8'
- Ligne 84 — 'if $game_variables[RECETAS_CRAFTEO]>=9'
- Ligne 91 — 'if $game_variables[RECETAS_CRAFTEO]>=10'
- Ligne 98 — 'if $game_variables[RECETAS_CRAFTEO]>=11'
- Ligne 106 — 'if $game_variables[RECETAS_CRAFTEO]>=12'
- Ligne 113 — 'if $game_variables[RECETAS_CRAFTEO]>=13'
- Ligne 120 — 'if $game_variables[RECETAS_CRAFTEO]>=14'
- Ligne 127 — 'if $game_variables[RECETAS_CRAFTEO]>=15'
- Ligne 134 — 'if $game_variables[RECETAS_CRAFTEO]>=16'
- Ligne 141 — 'if $game_variables[RECETAS_CRAFTEO]>=17'
- Ligne 148 — 'if $game_variables[RECETAS_CRAFTEO]>=18'
- Ligne 155 — 'if $game_variables[RECETAS_CRAFTEO]>=19'
- Ligne 162 — 'if $game_variables[RECETAS_CRAFTEO]>=20'
- Ligne 169 — 'if $game_variables[RECETAS_CRAFTEO]>=21'
- Ligne 176 — 'if $game_variables[RECETAS_CRAFTEO]>=22'
- Ligne 183 — 'if $game_variables[RECETAS_CRAFTEO]>=23'
- Ligne 190 — 'if $game_variables[RECETAS_CRAFTEO]>=24'
- Ligne 197 — 'if $game_variables[RECETAS_CRAFTEO]>=25'
- Ligne 204 — 'if $game_variables[RECETAS_CRAFTEO]>=26'
- Ligne 211 — 'if $game_variables[RECETAS_CRAFTEO]>=27'
- Ligne 218 — 'if $game_variables[RECETAS_CRAFTEO]>=28'
- Ligne 225 — 'if $game_variables[RECETAS_CRAFTEO]>=29'
- Ligne 232 — 'if $game_variables[RECETAS_CRAFTEO]>=30'
- Ligne 239 — 'if $game_variables[RECETAS_CRAFTEO]>=31'
- Ligne 245 — 'if $game_variables[RECETAS_CRAFTEO]>=32'
- Ligne 251 — 'if $game_variables[RECETAS_CRAFTEO]>=33'
- Ligne 257 — 'if $game_variables[RECETAS_CRAFTEO]>=34'
- Ligne 263 — 'if $game_variables[RECETAS_CRAFTEO]>=35'
- Ligne 269 — 'if $game_variables[RECETAS_CRAFTEO]>=36'
- Ligne 275 — 'if $game_variables[RECETAS_CRAFTEO]>=37'
- Ligne 282 — 'if $game_variables[RECETAS_CRAFTEO]>=38'
- Ligne 289 — 'if $game_variables[RECETAS_CRAFTEO]>=39'
- Ligne 296 — 'if $game_variables[RECETAS_CRAFTEO]>=40'
- Ligne 303 — 'if $game_variables[RECETAS_CRAFTEO]>=41'
- Ligne 310 — 'if $game_variables[RECETAS_CRAFTEO]>=42'
- Ligne 317 — 'if $game_variables[RECETAS_CRAFTEO]>=43'
- Ligne 324 — 'if $game_variables[RECETAS_CRAFTEO]>=44'
- Ligne 331 — 'if $game_variables[RECETAS_CRAFTEO]>=45'
- Ligne 338 — 'if $game_variables[RECETAS_CRAFTEO]>=46'
- Ligne 345 — 'if $game_variables[RECETAS_CRAFTEO]>=47'
- Ligne 353 — 'if $game_variables[RECETAS_CRAFTEO]>=48'
- Ligne 362 — 'if $game_variables[RECETAS_CRAFTEO]>=49'
- Ligne 378 — 'if !stock[i][0] || stock[i][0]==0'
- Ligne 381 — 'if !stock[i].nil? && stock[i][1].include?(0)'
### pbCraftItem (ligne 510)
- Ligne 510 — 'def pbCraftItem(stock)'
- Ligne 526 — 'if Input.trigger?(Input::UP)'
- Ligne 528 — 'if @pantalla == 0'
- Ligne 530 — 'if index > 0'
- Ligne 539 — 'if @stock.length-1 == 0'
- Ligne 541 — 'elsif @stock.length-1 == 1'
- Ligne 543 — 'elsif @stock.length-1 == 2'
- Ligne 551 — 'elsif @pantalla == 1'
- Ligne 552 — 'if volume < 99'
- Ligne 556 — 'elsif volume == 99'
- Ligne 563 — 'if Input.trigger?(Input::DOWN)'
- Ligne 565 — 'if @pantalla == 0'
- Ligne 567 — 'if index < @stock.length-1'
- Ligne 580 — 'elsif @pantalla == 1'
- Ligne 581 — 'if volume > 1'
- Ligne 585 — 'elsif volume == 1'
- Ligne 592 — 'if Input.trigger?(Input::C)'
- Ligne 594 — 'if @pantalla == 0'
- Ligne 609 — 'elsif @pantalla == 1'
- Ligne 613 — 'if Kernel.pbConfirmMessage(_INTL("¿Quieres crear {1} {2}?",volume,itemname))'
- Ligne 614 — 'if canCraft?(index,volume)'
- Ligne 615 — 'if $PokemonBag.pbCanStore?(item,volume)'
- Ligne 616 — '$PokemonBag.pbStoreItem(item,volume)'
- Ligne 619 — 'Kernel.pbMessage(_INTL("Guardas {1} en\\nel bolsillo <icon=bagPocket{2}>\\c[1]{3}\\c[0].",'
- Ligne 624 — 'Kernel.pbMessage(_INTL("Qué mal...\nLa mochila está llena..."))'
- Ligne 628 — 'Kernel.pbMessage(_INTL("Te faltan materiales."))'
- Ligne 633 — 'if Input.trigger?(Input::B)'
- Ligne 635 — 'if @pantalla == 0'
- Ligne 637 — 'break'
- Ligne 639 — 'elsif @pantalla == 1'
- Ligne 647 — 'if i == 0'

### Constantes d'objets associées

## Limites
- Keyword matches identify candidate script sections; they do not by themselves prove runtime behavior.
- Map event pages and common events are not decoded by this first pass.
- Recipe quantities, unlock conditions and effects require follow-up inspection of the identified code and event data.
