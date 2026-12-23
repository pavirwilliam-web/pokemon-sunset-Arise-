# Audit des sources de craft — Pokémon Z v2.19.0

- Scripts RXDATA analysés : 255
- Scripts contenant des termes liés au craft : 38
- Entrées PBS items contenant des termes d'ingrédients/fabrication : 69
- Entrées de culture de baies : 64
- Le fichier brut Scripts.rxdata n'est pas ajouté au dépôt.
- Méthodes runtime de craft ciblées : pbItemCrafter, initialize, pbStartScreen, pbStartScene, pbCraftItem, removeIngredients, canCraft?, disposeIcons, refreshNumbers, pbRedrawItem, pbRedrawMenu, pbUpdate, pbEndScene.
- Constantes d'objets citées par le script : 0.
- Recettes structurées extraites : 50.
- Références à RECETAS_CRAFTEO dans tous les scripts : 51.

## Références à la progression des recettes
- Crafteo (ID 76115243), ligne 9 — RECETAS_CRAFTEO = 926
- Crafteo (ID 76115243), ligne 21 — if $game_variables[RECETAS_CRAFTEO]>=0
- Crafteo (ID 76115243), ligne 28 — if $game_variables[RECETAS_CRAFTEO]>=1
- Crafteo (ID 76115243), ligne 35 — if $game_variables[RECETAS_CRAFTEO]>=2
- Crafteo (ID 76115243), ligne 42 — if $game_variables[RECETAS_CRAFTEO]>=3
- Crafteo (ID 76115243), ligne 49 — if $game_variables[RECETAS_CRAFTEO]>=4
- Crafteo (ID 76115243), ligne 56 — if $game_variables[RECETAS_CRAFTEO]>=5
- Crafteo (ID 76115243), ligne 63 — if $game_variables[RECETAS_CRAFTEO]>=6
- Crafteo (ID 76115243), ligne 70 — if $game_variables[RECETAS_CRAFTEO]>=7
- Crafteo (ID 76115243), ligne 77 — if $game_variables[RECETAS_CRAFTEO]>=8
- Crafteo (ID 76115243), ligne 84 — if $game_variables[RECETAS_CRAFTEO]>=9
- Crafteo (ID 76115243), ligne 91 — if $game_variables[RECETAS_CRAFTEO]>=10
- Crafteo (ID 76115243), ligne 98 — if $game_variables[RECETAS_CRAFTEO]>=11
- Crafteo (ID 76115243), ligne 106 — if $game_variables[RECETAS_CRAFTEO]>=12
- Crafteo (ID 76115243), ligne 113 — if $game_variables[RECETAS_CRAFTEO]>=13
- Crafteo (ID 76115243), ligne 120 — if $game_variables[RECETAS_CRAFTEO]>=14
- Crafteo (ID 76115243), ligne 127 — if $game_variables[RECETAS_CRAFTEO]>=15
- Crafteo (ID 76115243), ligne 134 — if $game_variables[RECETAS_CRAFTEO]>=16
- Crafteo (ID 76115243), ligne 141 — if $game_variables[RECETAS_CRAFTEO]>=17
- Crafteo (ID 76115243), ligne 148 — if $game_variables[RECETAS_CRAFTEO]>=18
- Crafteo (ID 76115243), ligne 155 — if $game_variables[RECETAS_CRAFTEO]>=19
- Crafteo (ID 76115243), ligne 162 — if $game_variables[RECETAS_CRAFTEO]>=20
- Crafteo (ID 76115243), ligne 169 — if $game_variables[RECETAS_CRAFTEO]>=21
- Crafteo (ID 76115243), ligne 176 — if $game_variables[RECETAS_CRAFTEO]>=22
- Crafteo (ID 76115243), ligne 183 — if $game_variables[RECETAS_CRAFTEO]>=23
- Crafteo (ID 76115243), ligne 190 — if $game_variables[RECETAS_CRAFTEO]>=24
- Crafteo (ID 76115243), ligne 197 — if $game_variables[RECETAS_CRAFTEO]>=25
- Crafteo (ID 76115243), ligne 204 — if $game_variables[RECETAS_CRAFTEO]>=26
- Crafteo (ID 76115243), ligne 211 — if $game_variables[RECETAS_CRAFTEO]>=27
- Crafteo (ID 76115243), ligne 218 — if $game_variables[RECETAS_CRAFTEO]>=28
- Crafteo (ID 76115243), ligne 225 — if $game_variables[RECETAS_CRAFTEO]>=29
- Crafteo (ID 76115243), ligne 232 — if $game_variables[RECETAS_CRAFTEO]>=30
- Crafteo (ID 76115243), ligne 239 — if $game_variables[RECETAS_CRAFTEO]>=31
- Crafteo (ID 76115243), ligne 245 — if $game_variables[RECETAS_CRAFTEO]>=32
- Crafteo (ID 76115243), ligne 251 — if $game_variables[RECETAS_CRAFTEO]>=33
- Crafteo (ID 76115243), ligne 257 — if $game_variables[RECETAS_CRAFTEO]>=34
- Crafteo (ID 76115243), ligne 263 — if $game_variables[RECETAS_CRAFTEO]>=35
- Crafteo (ID 76115243), ligne 269 — if $game_variables[RECETAS_CRAFTEO]>=36
- Crafteo (ID 76115243), ligne 275 — if $game_variables[RECETAS_CRAFTEO]>=37
- Crafteo (ID 76115243), ligne 282 — if $game_variables[RECETAS_CRAFTEO]>=38
- Crafteo (ID 76115243), ligne 289 — if $game_variables[RECETAS_CRAFTEO]>=39
- Crafteo (ID 76115243), ligne 296 — if $game_variables[RECETAS_CRAFTEO]>=40
- Crafteo (ID 76115243), ligne 303 — if $game_variables[RECETAS_CRAFTEO]>=41
- Crafteo (ID 76115243), ligne 310 — if $game_variables[RECETAS_CRAFTEO]>=42
- Crafteo (ID 76115243), ligne 317 — if $game_variables[RECETAS_CRAFTEO]>=43
- Crafteo (ID 76115243), ligne 324 — if $game_variables[RECETAS_CRAFTEO]>=44
- Crafteo (ID 76115243), ligne 331 — if $game_variables[RECETAS_CRAFTEO]>=45
- Crafteo (ID 76115243), ligne 338 — if $game_variables[RECETAS_CRAFTEO]>=46
- Crafteo (ID 76115243), ligne 345 — if $game_variables[RECETAS_CRAFTEO]>=47
- Crafteo (ID 76115243), ligne 353 — if $game_variables[RECETAS_CRAFTEO]>=48
- Crafteo (ID 76115243), ligne 362 — if $game_variables[RECETAS_CRAFTEO]>=49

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
- Ligne 1375 — def initialize — pbItemCrafter

### Crafteo (ID 76115243)
- 118 correspondance(s), 820 lignes.
- Ligne 2 — portée non identifiée — Craft
- Ligne 8 — portée non identifiée — receta
- Ligne 9 — portée non identifiée — RECETAS_CRAFTEO
- Ligne 14 — portée non identifiée — receta
- Ligne 17 — def pbItemCrafter() — pbItemCrafter
- Ligne 19 — def pbItemCrafter() — RECETA
- Ligne 21 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 22 — def pbItemCrafter() — POKEBALL
- Ligne 28 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 35 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 42 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 49 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 56 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 63 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 70 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 77 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 84 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 91 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 98 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 106 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 113 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 120 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 127 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 134 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 141 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 148 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 155 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 162 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 169 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 176 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 183 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 190 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 197 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 204 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 211 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 218 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 225 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 232 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 239 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 245 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 251 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 257 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 263 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 269 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 275 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 282 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 289 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 296 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 303 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 310 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 317 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 324 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 331 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 338 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 345 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 353 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 362 — def pbItemCrafter() — RECETAS_CRAFTEO
- Ligne 370 — def pbItemCrafter() — receta
- Ligne 372 — def pbItemCrafter() — receta
- Ligne 382 — def pbItemCrafter() — ingredien
- Ligne 388 — def pbItemCrafter() — Craft
- Ligne 389 — def pbItemCrafter() — Craft
- Ligne 395 — class ItemCraft_Screen — Craft
- Ligne 404 — def pbStartScreen — pbCraftItem
- Ligne 411 — def pbStartScreen — RECETA
- Ligne 413 — class ItemCraft_Scene — Craft
- Ligne 433 — def pbStartScene(stock) — Craft
- Ligne 435 — def pbStartScene(stock) — Craft, craft
- Ligne 474 — def pbStartScene(stock) — RECETA
- Ligne 477 — def pbStartScene(stock) — RECETA
- Ligne 486 — def pbStartScene(stock) — Craft
- Ligne 488 — def pbStartScene(stock) — Craft
- Ligne 510 — def pbCraftItem(stock) — pbCraftItem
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

## Recettes structurées et noms PBS
- Déblocage 0 — **Poké Ball Casera** : 1 x Guijarro + 1 x Baya Meloc (ligne 21).
- Déblocage 1 — **Amuleto Normal** : 1 x Pelaje Fino + 1 x Madera (ligne 28).
- Déblocage 2 — **Amuleto Volador** : 1 x Pluma Suave + 1 x Madera (ligne 35).
- Déblocage 3 — **Polvo Explosivo** : 1 x Brasa Candente + 1 x Polvo Brillante (ligne 42).
- Déblocage 4 — **Super Ball Casera** : 1 x Guijarro + 1 x Baya Aranja (ligne 49).
- Déblocage 5 — **Amuleto Bicho** : 1 x Rocío Matinal + 1 x Madera (ligne 56).
- Déblocage 6 — **Amuleto Veneno** : 1 x Pokétoxina + 1 x Madera (ligne 63).
- Déblocage 7 — **Amuleto Agua** : 1 x Agua Vital + 1 x Madera (ligne 70).
- Déblocage 8 — **Amuleto Fuego** : 1 x Brasa Candente + 1 x Madera (ligne 77).
- Déblocage 9 — **Amuleto Planta** : 1 x Musgo Aromático + 1 x Madera (ligne 84).
- Déblocage 10 — **Hachuela Endeble** : 1 x Madera + 1 x Virutas Férreas (ligne 91).
- Déblocage 11 — **Llave Mercúrica** : 1 x Polvo de Hueso + 1 x Extracto Sombrío + 1 x Ectoplasma (ligne 98).
- Déblocage 12 — **Amuleto Siniestro** : 1 x Extracto Sombrío + 1 x Madera (ligne 106).
- Déblocage 13 — **Amuleto Hielo** : 1 x Esquirlas Frías + 1 x Madera (ligne 113).
- Déblocage 14 — **Hierba Revivir** : 1 x Musgo Aromático + 1 x Fibra Elástica (ligne 120).
- Déblocage 15 — **Amuleto Tierra** : 1 x Grava Seca + 1 x Madera (ligne 127).
- Déblocage 16 — **Amuleto Psíquico** : 1 x Fluido Onírico + 1 x Madera (ligne 134).
- Déblocage 17 — **Ultra Ball Casera** : 1 x Guijarro + 1 x Baya Zidra (ligne 141).
- Déblocage 18 — **Amuleto Eléctrico** : 1 x Polvo Brillante + 1 x Madera (ligne 148).
- Déblocage 19 — **Amuleto Lucha** : 1 x Fibra Elástica + 1 x Madera (ligne 155).
- Déblocage 20 — **Piedra Hoja Imbuida** : 1 x Mineral Extraño + 1 x Musgo Aromático (ligne 162).
- Déblocage 21 — **Piedra Fuego Imbuida** : 1 x Mineral Extraño + 1 x Brasa Candente (ligne 169).
- Déblocage 22 — **Piedra Agua Imbuida** : 1 x Mineral Extraño + 1 x Agua Vital (ligne 176).
- Déblocage 23 — **Piedra Trueno Imbuida** : 1 x Mineral Extraño + 1 x Polvo Brillante (ligne 183).
- Déblocage 24 — **Piedra Lunar Imbuida** : 1 x Mineral Extraño + 1 x Fluido Onírico (ligne 190).
- Déblocage 25 — **Piedra Alba Imbuida** : 1 x Mineral Extraño + 1 x Rocío Matinal (ligne 197).
- Déblocage 26 — **Piedra Día Imbuida** : 1 x Mineral Extraño + 1 x Azúcar Meloso (ligne 204).
- Déblocage 27 — **Piedra Noche Imbuida** : 1 x Mineral Extraño + 1 x Extracto Sombrío (ligne 211).
- Déblocage 28 — **Piedra Solar Imbuida** : 1 x Mineral Extraño + 1 x Grava Seca (ligne 218).
- Déblocage 29 — **Amuleto Roca** : 1 x Mineral Extraño + 1 x Madera (ligne 225).
- Déblocage 30 — **Amuleto Hada** : 1 x Azúcar Meloso + 1 x Madera (ligne 232).
- Déblocage 31 — **Inyección PS** : 1 x Azúcar Meloso (ligne 239).
- Déblocage 32 — **Inyección Proteína** : 1 x Fibra Elástica (ligne 245).
- Déblocage 33 — **Inyección Hierro** : 1 x Virutas Férreas (ligne 251).
- Déblocage 34 — **Inyección Calcio** : 1 x Fluido Onírico (ligne 257).
- Déblocage 35 — **Inyección Zinc** : 1 x Esquirlas Frías (ligne 263).
- Déblocage 36 — **Inyección Carburante** : 1 x Pluma Suave (ligne 269).
- Déblocage 37 — **Amuleto Fantasma** : 1 x Ectoplasma + 1 x Madera (ligne 275).
- Déblocage 38 — **Amuleto Acero** : 1 x Virutas Férreas + 1 x Madera (ligne 282).
- Déblocage 39 — **Chapa Vigor** : 1 x Grava Seca + 1 x Azúcar Meloso (ligne 289).
- Déblocage 40 — **Chapa Fuerte** : 1 x Grava Seca + 1 x Fibra Elástica (ligne 296).
- Déblocage 41 — **Chapa Robusta** : 1 x Grava Seca + 1 x Virutas Férreas (ligne 303).
- Déblocage 42 — **Amuleto Dragón** : 1 x Escama Dura + 1 x Madera (ligne 310).
- Déblocage 43 — **PP Máximos** : 1 x Agua Vital + 1 x Pelaje Fino (ligne 317).
- Déblocage 44 — **Chapa Sabia** : 1 x Grava Seca + 1 x Rocío Matinal (ligne 324).
- Déblocage 45 — **Chapa Espíritu** : 1 x Grava Seca + 1 x Fluido Onírico (ligne 331).
- Déblocage 46 — **Chapa Ímpetu** : 1 x Grava Seca + 1 x Pluma Suave (ligne 338).
- Déblocage 47 — **Master Ball** : 3 x Baya Zidra + 1 x Guijarro + 1 x Escama Dura (ligne 345).
- Déblocage 48 — **Poción Brillante** : 1 x Polvo Brillante + 1 x Rocío Matinal + 1 x Escama Dura (ligne 353).
- Déblocage 49 — **Embrión M** : 3 x Polvo de Hueso + 3 x Fluido Onírico + 1 x Gen Misterioso (ligne 362).

## Code complet des méthodes du système de craft
### pbItemCrafter (lignes 17–395)
```ruby
def pbItemCrafter()
  stock = []
  # CARGAMOS LAS RECETAS EN BASE A CUÁNTAS HAS DESBLOQUEADO.
                
  if $game_variables[RECETAS_CRAFTEO]>=0
      stock.push([:POKEBALLCASERA,[
                  :GUIJARRO,1,
                  :PECHABERRY,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=1
      stock.push([:AMULETONORMAL,[
                  :PELAJEFINO,1,
                  :MADERA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=2
      stock.push([:AMULETOVOLADOR,[
                  :PLUMASUAVE,1,
                  :MADERA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=3
      stock.push([:POLVOEXPLOSIVO,[
                  :BRASACANDENTE,1,
                  :POLVOBRILLANTE,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=4
      stock.push([:SUPERBALLCASERA,[
                  :GUIJARRO,1,
                  :ORANBERRY,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=5
      stock.push([:AMULETOBICHO,[
                  :ROCIOMATINAL,1,
                  :MADERA,1
                  ]])
                end   
                
  if $game_variables[RECETAS_CRAFTEO]>=6
      stock.push([:AMULETOVENENO,[
                  :POKETOXINA,1,
                  :MADERA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=7
      stock.push([:AMULETOAGUA,[
                  :AGUAVITAL,1,
                  :MADERA,1
                  ]])
                end           
                
  if $game_variables[RECETAS_CRAFTEO]>=8
      stock.push([:AMULETOFUEGO,[
                  :BRASACANDENTE,1,
                  :MADERA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=9
      stock.push([:AMULETOPLANTA,[
                  :MUSGOAROMATICO,1,
                  :MADERA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=10
      stock.push([:HACHAENDEBLE,[
                  :MADERA,1,
                  :VIRUTASFERREAS,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=11
      stock.push([:LLAVEMERCURICA,[
                  :POLVODEHUESO,1,
                  :EXTRACTOSOMBRIO,1,
                  :ECTOPLASMA,1,
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=12
      stock.push([:AMULETOSINIESTRO,[
                  :EXTRACTOSOMBRIO,1,
                  :MADERA,1
                  ]])
                end                    
                
  if $game_variables[RECETAS_CRAFTEO]>=13
      stock.push([:AMULETOHIELO,[
                  :ESQUIRLASFRIAS,1,
                  :MADERA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=14
      stock.push([:REVIVALHERB,[
                  :MUSGOAROMATICO,1,
                  :FIBRAELASTICA,1
                  ]])
                end     
                
  if $game_variables[RECETAS_CRAFTEO]>=15
      stock.push([:AMULETOTIERRA,[
                  :GRAVASECA,1,
                  :MADERA,1
                  ]])
                end   
                
  if $game_variables[RECETAS_CRAFTEO]>=16
      stock.push([:AMULETOPSIQUICO,[
                  :FLUIDOONIRICO,1,
                  :MADERA,1
                  ]])
                end   
                
  if $game_variables[RECETAS_CRAFTEO]>=17
      stock.push([:ULTRABALLCASERA,[
                  :GUIJARRO,1,
                  :SITRUSBERRY,1
                  ]])
                end                
                
  if $game_variables[RECETAS_CRAFTEO]>=18
      stock.push([:AMULETOELECTRICO,[
                  :POLVOBRILLANTE,1,
                  :MADERA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=19
      stock.push([:AMULETOLUCHA,[
                  :FIBRAELASTICA,1,
                  :MADERA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=20
      stock.push([:LEAFSTONEIMBUIDA,[
                  :MINERALEXTRANO,1,
                  :MUSGOAROMATICO,1
                  ]])
                end  
                
  if $game_variables[RECETAS_CRAFTEO]>=21
      stock.push([:FIRESTONEIMBUIDA,[
                  :MINERALEXTRANO,1,
                  :BRASACANDENTE,1
                  ]])
                end  
                
  if $game_variables[RECETAS_CRAFTEO]>=22
      stock.push([:WATERSTONEIMBUIDA,[
                  :MINERALEXTRANO,1,
                  :AGUAVITAL,1
                  ]])
                end  
                
  if $game_variables[RECETAS_CRAFTEO]>=23
      stock.push([:THUNDERSTONEIMBUIDA,[
                  :MINERALEXTRANO,1,
                  :POLVOBRILLANTE,1
                  ]])
                end  
                
  if $game_variables[RECETAS_CRAFTEO]>=24
      stock.push([:MOONSTONEIMBUIDA,[
                  :MINERALEXTRANO,1,
                  :FLUIDOONIRICO,1
                  ]])
                end  
                
  if $game_variables[RECETAS_CRAFTEO]>=25
      stock.push([:DAWNSTONEIMBUIDA,[
                  :MINERALEXTRANO,1,
                  :ROCIOMATINAL,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=26
      stock.push([:SHINYSTONEIMBUIDA,[
                  :MINERALEXTRANO,1,
                  :AZUCARMELOSO,1
                  ]])
                end    
                
  if $game_variables[RECETAS_CRAFTEO]>=27
      stock.push([:DUSKSTONEIMBUIDA,[
                  :MINERALEXTRANO,1,
                  :EXTRACTOSOMBRIO,1
                  ]])
                end    
                
  if $game_variables[RECETAS_CRAFTEO]>=28
      stock.push([:SUNSTONEIMBUIDA,[
                  :MINERALEXTRANO,1,
                  :GRAVASECA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=29
      stock.push([:AMULETOROCA,[
                  :MINERALEXTRANO,1,
                  :MADERA,1
                  ]])
                end                    
                
  if $game_variables[RECETAS_CRAFTEO]>=30
      stock.push([:AMULETOHADA,[
                  :AZUCARMELOSO,1,
                  :MADERA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=31
      stock.push([:SUPERHPUP,[
                  :AZUCARMELOSO,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=32
      stock.push([:SUPERPROTEIN,[
                  :FIBRAELASTICA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=33
      stock.push([:SUPERIRON,[
                  :VIRUTASFERREAS,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=34
      stock.push([:SUPERCALCIUM,[
                  :FLUIDOONIRICO,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=35
      stock.push([:SUPERZINC,[
                  :ESQUIRLASFRIAS,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=36
      stock.push([:SUPERCARBOS,[
                  :PLUMASUAVE,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=37
      stock.push([:AMULETOFANTASMA,[
                  :ECTOPLASMA,1,
                  :MADERA,1
                  ]])
                end   
                
  if $game_variables[RECETAS_CRAFTEO]>=38
      stock.push([:AMULETOACERO,[
                  :VIRUTASFERREAS,1,
                  :MADERA,1
                  ]])
                end   
                
  if $game_variables[RECETAS_CRAFTEO]>=39
      stock.push([:SCapsula,[
                  :GRAVASECA,1,
                  :AZUCARMELOSO,1
                  ]])
                end     
                
  if $game_variables[RECETAS_CRAFTEO]>=40
      stock.push([:ACapsula,[
                  :GRAVASECA,1,
                  :FIBRAELASTICA,1
                  ]])
                end      
                
  if $game_variables[RECETAS_CRAFTEO]>=41
      stock.push([:DCapsula,[
                  :GRAVASECA,1,
                  :VIRUTASFERREAS,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=42
      stock.push([:AMULETODRAGON,[
                  :ESCAMADURA,1,
                  :MADERA,1
                  ]])
                end   
                
  if $game_variables[RECETAS_CRAFTEO]>=43
      stock.push([:PPMAX,[
                  :AGUAVITAL,1,
                  :PELAJEFINO,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=44
      stock.push([:AECapsula,[
                  :GRAVASECA,1,
                  :ROCIOMATINAL,1
                  ]])
                end                  
                
  if $game_variables[RECETAS_CRAFTEO]>=45
      stock.push([:DECapsula,[
                  :GRAVASECA,1,
                  :FLUIDOONIRICO,1
                  ]])
                end    
                
  if $game_variables[RECETAS_CRAFTEO]>=46
      stock.push([:VCapsula,[
                  :GRAVASECA,1,
                  :PLUMASUAVE,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=47
      stock.push([:MASTERBALL,[
                  :SITRUSBERRY,3,
                  :GUIJARRO,1,
                  :ESCAMADURA,1
                  ]])
                end
                
  if $game_variables[RECETAS_CRAFTEO]>=48
      stock.push([:SHINYZADOR,[
                  :POLVOBRILLANTE,1,
                  :ROCIOMATINAL,1,
                  :ESCAMADURA,1
                  ]])
                end
                
                
  if $game_variables[RECETAS_CRAFTEO]>=49
      stock.push([:EMBRIONM,[
                  :POLVODEHUESO,3,
                  :FLUIDOONIRICO,3,
                  :GENMISTERIOSO,1
                  ]])
                end                  
                
  # Comprobamos que las recetas se han creado bien.
  for i in 0...stock.length
    raise _INTL("Hay una receta que no está bien definida.") if stock[i][1].length%2 !=0
    stock[i][0] = getID(PBItems,stock[i][0])
    for j in 0...stock[i][1].length/2
      k = 2*j
      stock[i][1][k] = getID(PBItems,stock[i][1][k])
    end
    if !stock[i][0] || stock[i][0]==0
      stock[i] = nil
    end
    if !stock[i].nil? && stock[i][1].include?(0)
      raise _INTL("Hay un ingrediente o cantidad de ingredientes no válido.")
    end
  end
  stock.compact!
  # EMPEZAR ESCENA
  pbFadeOutIn(99999) {
    scene = ItemCraft_Scene.new # Creamos el viewport de la escena
    screen = ItemCraft_Screen.new(scene,stock) # Cargamos el viewport y la lista.
    screen.pbStartScreen # Comenzamos la lógica del script.
  }
end


class ItemCraft_Screen
```

### initialize (lignes 423–431)
```ruby
  def initialize
    @viewport = Viewport.new(0,0,Graphics.width,Graphics.height)
    @viewport.z = 99999
    @sprites = {}
    @adapter = PokemonMartAdapter.new
  end
  
  
  # COMIENZO DE LA ESCENA
```

### pbStartScreen (lignes 402–422)
```ruby
  def pbStartScreen
    @scene.pbStartScene(@stock)# Inicialización
    @scene.pbCraftItem(@stock) # Gestión de acciones
    @scene.pbEndScene          # Finalizar
  end
end


#*******************************************************************************
# CLASE QUE GESTIONA LA VISUALIZACIÓN DE LAS RECETAS
#*******************************************************************************
class ItemCraft_Scene
  
  BASELIGHT        = MessageConfig::LIGHTTEXTBASE
  SHADOWLIGHT      = MessageConfig::LIGHTTEXTSHADOW
  BASEDARK         = MessageConfig::DARKTEXTBASE
  SHADOWDARK       = MessageConfig::DARKTEXTSHADOW
  MOVINGBACKGROUND = true
  
  
  # Inicialización.
```

### pbStartScene (lignes 432–509)
```ruby
  def pbStartScene(stock)
    addBackgroundPlane(@sprites,"bg","Crafting/bg",@viewport)
    @sprites["base"] = IconSprite.new(0,0,@viewport)
    @sprites["base"].setBitmap("Graphics/Pictures/Crafting/menu_craft")
    @sprites["base"].ox = @sprites["base"].bitmap.width/2
    @sprites["base"].oy = @sprites["base"].bitmap.height/2
    @sprites["base"].x = Graphics.width/2; @sprites["base"].y = Graphics.height/2 - 16
    @h = @sprites["base"].y - @sprites["base"].oy
    @w = @sprites["base"].x - @sprites["base"].ox
    @xPos = [@w + 70,
             @w + 256]
    @yPos = [@h + 166,
             @h + 218,
             @h + 268]
    @sprites["item"] = ItemIconSprite.new(@w+44,@h+68,nil,@viewport)
    @sprites["itemtext"] = Window_UnformattedTextPokemon.new("")
    @sprites["itemtext"].x = @w + 82
    @sprites["itemtext"].y = @h + 20
    @sprites["itemtext"].width = 360
    @sprites["itemtext"].height = 160
    @sprites["itemtext"].baseColor = BASEDARK
    @sprites["itemtext"].shadowColor = SHADOWDARK
    @sprites["itemtext"].visible = true
    @sprites["itemtext"].viewport = @viewport
    @sprites["itemtext"].windowskin = nil
    
    # Flechas verticales
    @sprites["uparrow"] = AnimatedSprite.new("Graphics/Pictures/uparrow",8,28,40,2,@viewport)
    @sprites["uparrow"].x = Graphics.width/2 - @sprites["uparrow"].bitmap.width/16
    @sprites["uparrow"].y = 46+4
    @sprites["uparrow"].visible = false
    @sprites["uparrow"].play
    @sprites["downarrow"] = AnimatedSprite.new("Graphics/Pictures/downarrow",8,28,40,2,@viewport)
    @sprites["downarrow"].x = Graphics.width/2 - @sprites["uparrow"].bitmap.width/16
    @sprites["downarrow"].y = 296
    @sprites["downarrow"].visible = false
    @sprites["downarrow"].play
    
    @stock = stock
    # Opciones del menú
    if @stock.length==2
      @tam_menu = 2
    # SOLO 3 RECETAS
    elsif @stock.length==3
      @tam_menu = 3
    # 4 RECETAS O MÁS
    elsif @stock.length>=4
      @tam_menu = 4
    else
      @tam_menu = 1
    end
    for i in 0...@tam_menu
      @sprites["selecc#{i}"] = IconSprite.new(0,0,@viewport)
      if i == 0
        @sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador_sel")
      else
        @sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador")
      end
      @sprites["selecc#{i}"].x = 44
      @sprites["selecc#{i}"].y = 84 + i * 56
      @sprites["item#{i}"] = ItemIconSprite.new(60,90+i*56,nil,@viewport)
    end

    # Barra con textos de abajo
    @sprites["bottombar"] = BitmapSprite.new(Graphics.width,Graphics.height,@viewport)
    @sprites["bottombar"].bitmap.fill_rect(0,Graphics.height-32,Graphics.width,32,Color.new(230,168,97))
    @sprites["bottombar"].visible = false
    
    @sprites["overlay1"] = BitmapSprite.new(Graphics.width,Graphics.height,@viewport)
    @overlay1 = @sprites["overlay1"].bitmap
    pbSetSystemFont(@overlay1)
    
    @sprites["overlay2"] = BitmapSprite.new(Graphics.width,Graphics.height,@viewport)
    @overlay2 = @sprites["overlay2"].bitmap
    pbSetSystemFont(@overlay2)
  end
  
  
```

### pbCraftItem (lignes 510–672)
```ruby
  def pbCraftItem(stock)
    index = 0 # Receta seleccionada de la lista
    @menu_selecc = 0 # Indica cuál de las 4 opciones visibles del menú tienes marcada
    volume = 1
    @stock = stock
    @switching = false
    @pantalla = 0 # 0 = Menú inicial, 1 = visualización de la receta.
    
    # DIBUJAR LO QUE SALE AL PRINCIPIO
    pbRedrawMenu(index,volume)
    
    pbFadeInAndShow(@sprites) { pbUpdate }
    loop do
      Graphics.update
      Input.update
      pbUpdate
      if Input.trigger?(Input::UP)
        # Pantalla elección de receta
        if @pantalla == 0
          # Mientras no estés en la primera posición.
          if index > 0
            pbPlayCursorSE
            index -= 1
            @menu_selecc -= 1 if @menu_selecc > 0
            pbRedrawMenu(index,volume)
          # Pasar de la primera a la última posición.
          else
            pbPlayCursorSE
            index = @stock.length-1
            if @stock.length-1 == 0
              @menu_selecc = 0
            elsif @stock.length-1 == 1
              @menu_selecc = 1
            elsif @stock.length-1 == 2
              @menu_selecc = 2
            else
              @menu_selecc = 3
            end
            pbRedrawMenu(index,volume)
          end
        # Pantalla info de la receta
        elsif @pantalla == 1
          if volume < 99
            pbPlayCursorSE
            volume += 1
            refreshNumbers(index,volume)
          elsif volume == 99
            pbPlayCursorSE
            volume = 1
            refreshNumbers(index,volume)
          end
        end
      end
      if Input.trigger?(Input::DOWN)
        # Pantalla elección de receta
        if @pantalla == 0
          # Mientras no estés en la última posición.
          if index < @stock.length-1 
            pbPlayCursorSE
            index += 1
            @menu_selecc += 1 if @menu_selecc < 3
            pbRedrawMenu(index,volume)
          # Pasar de la última posición a la primera.
          else
            pbPlayCursorSE
            index = 0
            @menu_selecc = 0
            pbRedrawMenu(index,volume)
          end
        # Pantalla info de la receta
        elsif @pantalla == 1
          if volume > 1
            pbPlayCursorSE
            volume -= 1
            refreshNumbers(index,volume)
          elsif volume == 1
            pbPlayCursorSE
            volume = 99
            refreshNumbers(index,volume)
          end
        end
      end
      if Input.trigger?(Input::C)
        # Pantalla elección de receta
        if @pantalla == 0
          @pantalla = 1
          @sprites["base"].setBitmap("Graphics/Pictures/Crafting/base")
          for i in 0...@tam_menu
            @sprites["selecc#{i}"].dispose
            @sprites["item#{i}"].dispose
          end    
          # Ocultamos las flechas
          @sprites["uparrow"].visible = false
          @sprites["downarrow"].visible = false
          # Cargamos todo.
          refreshNumbers(index,volume)
          pbRedrawItem(index,volume)
          
        # Pantalla info de la receta
        elsif @pantalla == 1
          item = @stock[index][0]
          itemname = (volume>1) ? PBItems.getNamePlural(item) : PBItems.getName(item)
          pocket = pbGetPocket(item)
          if Kernel.pbConfirmMessage(_INTL("¿Quieres crear {1} {2}?",volume,itemname))
            if canCraft?(index,volume)
              if $PokemonBag.pbCanStore?(item,volume) 
                $PokemonBag.pbStoreItem(item,volume)
                pbSEPlay("Pkmn move learnt")
                removeIngredients(index,volume)
                Kernel.pbMessage(_INTL("Guardas {1} en\\nel bolsillo <icon=bagPocket{2}>\\c[1]{3}\\c[0].",
                  itemname,pocket,PokemonBag.pocketNames()[pocket]))
                refreshNumbers(index,volume)
              else
                pbPlayBuzzerSE
                Kernel.pbMessage(_INTL("Qué mal...\nLa mochila está llena..."))
              end
            else
              pbPlayBuzzerSE
              Kernel.pbMessage(_INTL("Te faltan materiales."))
            end
          end
        end
      end
      if Input.trigger?(Input::B)
        # Pantalla elección de receta
        if @pantalla == 0
          #pbPlayCloseMenuSE
          break
        # Pantalla info de la receta
        elsif @pantalla == 1
          @pantalla = 0
          volume = 1 # Reseteamos la cantidad de las recetas.
          refreshNumbers(index,volume)
          @sprites["base"].setBitmap("Graphics/Pictures/Crafting/menu_craft")
          
          for i in 0...@tam_menu
            @sprites["selecc#{i}"] = IconSprite.new(0,0,@viewport)
            if i == 0
              @sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador_sel")
            else
              @sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador")
            end
            @sprites["selecc#{i}"].x = 44
            @sprites["selecc#{i}"].y = 84 + i * 56
            @sprites["item#{i}"] = ItemIconSprite.new(60,90+i*56,nil,@viewport)
          end
          # Eliminamos elementos de la visualización de una receta.
          @overlay1.clear
          for i in 0...4
            @sprites["ingredient_#{i}"].dispose if @sprites["ingredient_#{i}"]
          end
          @sprites["item"].dispose
          @sprites["item"] = ItemIconSprite.new(@w+44,@h+68,nil,@viewport)
          @sprites["itemtext"].text = ""
          # Cargamos de nuevo el menú.
          pbRedrawMenu(index,volume)
        end
      end
    end
  end
  
  
  # Eliminar de la mochila los materiales que usas.
```

### removeIngredients (lignes 673–682)
```ruby
  def removeIngredients(index,volume)
    for i in 0...@stock[index][1].length/2
      item = @stock[index][1][2*i]
      cost = @stock[index][1][2*i+1]
      $PokemonBag.pbDeleteItem(item,volume*cost)
    end
  end
  
  
  # Comprobar que puedes hacer el crafteo.
```

### canCraft? (lignes 683–698)
```ruby
  def canCraft?(index,volume)
    ret = []
    for i in 0...@stock[index][1].length/2
      have = @stock[index][1][2*i]
      cost = @stock[index][1][2*i+1]
      if @adapter.getQuantity(have) >= volume*cost
        ret.push(true)
      else
        ret.push(false)
      end
    end
    return ret.include?(false) ? false : true
  end
  
  
  # Eliminar gráficos de los ingredientes.
```

### disposeIcons (lignes 699–707)
```ruby
  def disposeIcons(index)
    num = @stock[index][1].length/2
    num.times do |i|
      @sprites["ingredient_#{i}"].dispose
    end
  end
  
  
  # ACTUALIZAR PANTALLA DE INGREDIENTES.
```

### refreshNumbers (lignes 708–729)
```ruby
  def refreshNumbers(index,volume)
    @overlay2.clear # Limpiamos lo que había antes para poner lo nuevo.
    num = @stock[index][1].length/2
    textpos = []
    textpos.push([_INTL("x{1}",volume),@w+26,@h+100,0,BASEDARK,SHADOWDARK])
    
    num.times do |i|
      ingredient = @stock[index][1][2*i]
      quantity = @stock[index][1][2*i+1]
      text = sprintf("% 3d /% 3d",@adapter.getQuantity(ingredient),volume*quantity)
      textpos.push([text,
      @xPos[i/3],
      @yPos[i%3] + 26,
      0,
      (@adapter.getQuantity(ingredient) >= volume*quantity) ? BASEDARK : Color.new(248,192,0),
      (@adapter.getQuantity(ingredient) >= volume*quantity) ? SHADOWDARK : Color.new(144,104,0)])
    end
    pbDrawTextPositions(@overlay2,textpos)
  end
  
  
  # DIBUJAR LA INFO DE UNA RECETA ABIERTA
```

### pbRedrawItem (lignes 730–765)
```ruby
  def pbRedrawItem(index,volume)
    refreshNumbers(index,volume) if @switching
    @overlay1.clear
    item =  @stock[index][0]
    @sprites["item"].item = item
    @sprites["itemtext"].text = @adapter.getDescription(item)
    num = @stock[index][1].length/2
    
    # Textos de la barra inferior.
    textpos = [
    ["C: Combinar",4,Graphics.height-32,0,BASELIGHT,SHADOWLIGHT],
    ["Arriba/Abajo: Cantidad",Graphics.width/2,Graphics.height-32,2,BASELIGHT,SHADOWLIGHT],
    ["X: Salir",Graphics.width-4,Graphics.height-32,1,BASELIGHT,SHADOWLIGHT]
    ]
    textpos.push([@adapter.getName(item),@w+98,@h+6,0,BASEDARK,SHADOWDARK])
    
    # Dibujamos los ingredientes
    num.times do |i|
      ingredient = @stock[index][1][2*i]
      quantity = @stock[index][1][2*i+1]
      @sprites["ingredient_#{i}"] = ItemIconSprite.new(0,0,ingredient,@viewport)
      @sprites["ingredient_#{i}"].x = @w + 38
      @sprites["ingredient_#{i}"].x += 186 if i>2
      @sprites["ingredient_#{i}"].y = @h + 198 + (i%3)*48# Graphics.height/2 + @w + (i%3)*48
      textpos.push([@adapter.getName(ingredient),
      @xPos[i/3],
      @yPos[i%3],
      0,BASEDARK,SHADOWDARK])
    end
    # Dibujamos los textos.
    pbDrawTextPositions(@overlay1,textpos)
    @switching = false
  end
  
  
  # DIBUJAR EL MENÚ DEL COMIENZO
```

### pbRedrawMenu (lignes 766–804)
```ruby
  def pbRedrawMenu(index,volume)  #pbRedrawItem(index,volume)
    @overlay2.clear
    ## FLECHAS
    # Visible si la opción más arriba no es la primera
    @sprites["uparrow"].visible = (index-@menu_selecc > 0) ? true : false
    # Visible si la opción más abajo no es la última.
    @sprites["downarrow"].visible = ((index + (3-@menu_selecc)) < @stock.length-1) ? true : false
    @overlay2.clear
    @sprites["overlay1"].dispose if @sprites["overlay1"]
    @sprites["overlay1"] = BitmapSprite.new(Graphics.width,Graphics.height,@viewport)
    @overlay1 = @sprites["overlay1"].bitmap
    pbSetSystemFont(@overlay1)
    # TEXTOS.
    textpos = []
    textpos.push(["LISTA DE RECETAS",Graphics.width/2,@h+6+6+4,2,BASEDARK,SHADOWDARK])
    textpos.push(["Arriba/Abajo: Elegir receta",4,Graphics.height-32,0,BASELIGHT,SHADOWLIGHT],
    ["C: Abrir receta",Graphics.width-4,Graphics.height-32,1,BASELIGHT,SHADOWLIGHT]
    )
    # Actualizamos las opciones del menú según cuál se ha seleccionado.
    for i in 0...@tam_menu
      item =  @stock[index - @menu_selecc + i][0]
      if i == @menu_selecc
        @sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador_sel")
      else
        @sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador")
      end
      @sprites["item#{i}"].item = item
      @sprites["item#{i}"].x = 86
      @sprites["item#{i}"].y = 104+i*56
      # Escribimos el nombre de cada item.
      textpos.push([@adapter.getName(item),126,90+i*56,0,BASEDARK,SHADOWDARK])
    end
    # Dibujamos los textos.   
    pbDrawTextPositions(@overlay1,textpos)
    @switching = false
  end
  
  
  # Actualiar los gráficos.
```

### pbUpdate (lignes 805–814)
```ruby
  def pbUpdate
    pbUpdateSpriteHash(@sprites)
    if @sprites["bg"] && MOVINGBACKGROUND
      @sprites["bg"].ox-=1
      @sprites["bg"].oy-=1
    end
  end
  
  
  # Fin de la escena.
```

### pbEndScene (lignes 815–820)
```ruby
  def pbEndScene
    pbFadeOutAndHide(@sprites) { pbUpdate }
    pbDisposeSpriteHash(@sprites)
    @viewport.dispose
  end
end
```

## Lignes structurelles liées aux recettes et matériaux
- Ligne 9 — `RECETAS_CRAFTEO = 926`
- Ligne 18 — `stock = []`
- Ligne 21 — `if $game_variables[RECETAS_CRAFTEO]>=0`
- Ligne 22 — `stock.push([:POKEBALLCASERA,[`
- Ligne 28 — `if $game_variables[RECETAS_CRAFTEO]>=1`
- Ligne 29 — `stock.push([:AMULETONORMAL,[`
- Ligne 35 — `if $game_variables[RECETAS_CRAFTEO]>=2`
- Ligne 36 — `stock.push([:AMULETOVOLADOR,[`
- Ligne 42 — `if $game_variables[RECETAS_CRAFTEO]>=3`
- Ligne 43 — `stock.push([:POLVOEXPLOSIVO,[`
- Ligne 49 — `if $game_variables[RECETAS_CRAFTEO]>=4`
- Ligne 50 — `stock.push([:SUPERBALLCASERA,[`
- Ligne 56 — `if $game_variables[RECETAS_CRAFTEO]>=5`
- Ligne 57 — `stock.push([:AMULETOBICHO,[`
- Ligne 63 — `if $game_variables[RECETAS_CRAFTEO]>=6`
- Ligne 64 — `stock.push([:AMULETOVENENO,[`
- Ligne 70 — `if $game_variables[RECETAS_CRAFTEO]>=7`
- Ligne 71 — `stock.push([:AMULETOAGUA,[`
- Ligne 77 — `if $game_variables[RECETAS_CRAFTEO]>=8`
- Ligne 78 — `stock.push([:AMULETOFUEGO,[`
- Ligne 84 — `if $game_variables[RECETAS_CRAFTEO]>=9`
- Ligne 85 — `stock.push([:AMULETOPLANTA,[`
- Ligne 91 — `if $game_variables[RECETAS_CRAFTEO]>=10`
- Ligne 92 — `stock.push([:HACHAENDEBLE,[`
- Ligne 98 — `if $game_variables[RECETAS_CRAFTEO]>=11`
- Ligne 99 — `stock.push([:LLAVEMERCURICA,[`
- Ligne 106 — `if $game_variables[RECETAS_CRAFTEO]>=12`
- Ligne 107 — `stock.push([:AMULETOSINIESTRO,[`
- Ligne 113 — `if $game_variables[RECETAS_CRAFTEO]>=13`
- Ligne 114 — `stock.push([:AMULETOHIELO,[`
- Ligne 120 — `if $game_variables[RECETAS_CRAFTEO]>=14`
- Ligne 121 — `stock.push([:REVIVALHERB,[`
- Ligne 127 — `if $game_variables[RECETAS_CRAFTEO]>=15`
- Ligne 128 — `stock.push([:AMULETOTIERRA,[`
- Ligne 134 — `if $game_variables[RECETAS_CRAFTEO]>=16`
- Ligne 135 — `stock.push([:AMULETOPSIQUICO,[`
- Ligne 141 — `if $game_variables[RECETAS_CRAFTEO]>=17`
- Ligne 142 — `stock.push([:ULTRABALLCASERA,[`
- Ligne 148 — `if $game_variables[RECETAS_CRAFTEO]>=18`
- Ligne 149 — `stock.push([:AMULETOELECTRICO,[`
- Ligne 155 — `if $game_variables[RECETAS_CRAFTEO]>=19`
- Ligne 156 — `stock.push([:AMULETOLUCHA,[`
- Ligne 162 — `if $game_variables[RECETAS_CRAFTEO]>=20`
- Ligne 163 — `stock.push([:LEAFSTONEIMBUIDA,[`
- Ligne 169 — `if $game_variables[RECETAS_CRAFTEO]>=21`
- Ligne 170 — `stock.push([:FIRESTONEIMBUIDA,[`
- Ligne 176 — `if $game_variables[RECETAS_CRAFTEO]>=22`
- Ligne 177 — `stock.push([:WATERSTONEIMBUIDA,[`
- Ligne 183 — `if $game_variables[RECETAS_CRAFTEO]>=23`
- Ligne 184 — `stock.push([:THUNDERSTONEIMBUIDA,[`
- Ligne 190 — `if $game_variables[RECETAS_CRAFTEO]>=24`
- Ligne 191 — `stock.push([:MOONSTONEIMBUIDA,[`
- Ligne 197 — `if $game_variables[RECETAS_CRAFTEO]>=25`
- Ligne 198 — `stock.push([:DAWNSTONEIMBUIDA,[`
- Ligne 204 — `if $game_variables[RECETAS_CRAFTEO]>=26`
- Ligne 205 — `stock.push([:SHINYSTONEIMBUIDA,[`
- Ligne 211 — `if $game_variables[RECETAS_CRAFTEO]>=27`
- Ligne 212 — `stock.push([:DUSKSTONEIMBUIDA,[`
- Ligne 218 — `if $game_variables[RECETAS_CRAFTEO]>=28`
- Ligne 219 — `stock.push([:SUNSTONEIMBUIDA,[`
- Ligne 225 — `if $game_variables[RECETAS_CRAFTEO]>=29`
- Ligne 226 — `stock.push([:AMULETOROCA,[`
- Ligne 232 — `if $game_variables[RECETAS_CRAFTEO]>=30`
- Ligne 233 — `stock.push([:AMULETOHADA,[`
- Ligne 239 — `if $game_variables[RECETAS_CRAFTEO]>=31`
- Ligne 240 — `stock.push([:SUPERHPUP,[`
- Ligne 245 — `if $game_variables[RECETAS_CRAFTEO]>=32`
- Ligne 246 — `stock.push([:SUPERPROTEIN,[`
- Ligne 251 — `if $game_variables[RECETAS_CRAFTEO]>=33`
- Ligne 252 — `stock.push([:SUPERIRON,[`
- Ligne 257 — `if $game_variables[RECETAS_CRAFTEO]>=34`
- Ligne 258 — `stock.push([:SUPERCALCIUM,[`
- Ligne 263 — `if $game_variables[RECETAS_CRAFTEO]>=35`
- Ligne 264 — `stock.push([:SUPERZINC,[`
- Ligne 269 — `if $game_variables[RECETAS_CRAFTEO]>=36`
- Ligne 270 — `stock.push([:SUPERCARBOS,[`
- Ligne 275 — `if $game_variables[RECETAS_CRAFTEO]>=37`
- Ligne 276 — `stock.push([:AMULETOFANTASMA,[`
- Ligne 282 — `if $game_variables[RECETAS_CRAFTEO]>=38`
- Ligne 283 — `stock.push([:AMULETOACERO,[`
- Ligne 289 — `if $game_variables[RECETAS_CRAFTEO]>=39`
- Ligne 290 — `stock.push([:SCapsula,[`
- Ligne 296 — `if $game_variables[RECETAS_CRAFTEO]>=40`
- Ligne 297 — `stock.push([:ACapsula,[`
- Ligne 303 — `if $game_variables[RECETAS_CRAFTEO]>=41`
- Ligne 304 — `stock.push([:DCapsula,[`
- Ligne 310 — `if $game_variables[RECETAS_CRAFTEO]>=42`
- Ligne 311 — `stock.push([:AMULETODRAGON,[`
- Ligne 317 — `if $game_variables[RECETAS_CRAFTEO]>=43`
- Ligne 318 — `stock.push([:PPMAX,[`
- Ligne 324 — `if $game_variables[RECETAS_CRAFTEO]>=44`
- Ligne 325 — `stock.push([:AECapsula,[`
- Ligne 331 — `if $game_variables[RECETAS_CRAFTEO]>=45`
- Ligne 332 — `stock.push([:DECapsula,[`
- Ligne 338 — `if $game_variables[RECETAS_CRAFTEO]>=46`
- Ligne 339 — `stock.push([:VCapsula,[`
- Ligne 345 — `if $game_variables[RECETAS_CRAFTEO]>=47`
- Ligne 346 — `stock.push([:MASTERBALL,[`
- Ligne 353 — `if $game_variables[RECETAS_CRAFTEO]>=48`
- Ligne 354 — `stock.push([:SHINYZADOR,[`
- Ligne 362 — `if $game_variables[RECETAS_CRAFTEO]>=49`
- Ligne 363 — `stock.push([:EMBRIONM,[`
- Ligne 371 — `for i in 0...stock.length`
- Ligne 372 — `raise _INTL("Hay una receta que no está bien definida.") if stock[i][1].length%2 !=0`
- Ligne 373 — `stock[i][0] = getID(PBItems,stock[i][0])`
- Ligne 374 — `for j in 0...stock[i][1].length/2`
- Ligne 376 — `stock[i][1][k] = getID(PBItems,stock[i][1][k])`
- Ligne 378 — `if !stock[i][0] || stock[i][0]==0`
- Ligne 379 — `stock[i] = nil`
- Ligne 381 — `if !stock[i].nil? && stock[i][1].include?(0)`
- Ligne 382 — `raise _INTL("Hay un ingrediente o cantidad de ingredientes no válido.")`
- Ligne 385 — `stock.compact!`
- Ligne 389 — `screen = ItemCraft_Screen.new(scene,stock) # Cargamos el viewport y la lista.`
- Ligne 396 — `def initialize(scene,stock)`
- Ligne 398 — `@stock = stock`
- Ligne 403 — `@scene.pbStartScene(@stock)# Inicialización`
- Ligne 404 — `@scene.pbCraftItem(@stock) # Gestión de acciones`
- Ligne 432 — `def pbStartScene(stock)`
- Ligne 470 — `@stock = stock`
- Ligne 472 — `if @stock.length==2`
- Ligne 475 — `elsif @stock.length==3`
- Ligne 478 — `elsif @stock.length>=4`
- Ligne 510 — `def pbCraftItem(stock)`
- Ligne 514 — `@stock = stock`
- Ligne 538 — `index = @stock.length-1`
- Ligne 539 — `if @stock.length-1 == 0`
- Ligne 541 — `elsif @stock.length-1 == 1`
- Ligne 543 — `elsif @stock.length-1 == 2`
- Ligne 567 — `if index < @stock.length-1`
- Ligne 610 — `item = @stock[index][0]`
- Ligne 611 — `itemname = (volume>1) ? PBItems.getNamePlural(item) : PBItems.getName(item)`
- Ligne 613 — `if Kernel.pbConfirmMessage(_INTL("¿Quieres crear {1} {2}?",volume,itemname))`
- Ligne 614 — `if canCraft?(index,volume)`
- Ligne 616 — `$PokemonBag.pbStoreItem(item,volume)`
- Ligne 618 — `removeIngredients(index,volume)`
- Ligne 620 — `itemname,pocket,PokemonBag.pocketNames()[pocket]))`
- Ligne 628 — `Kernel.pbMessage(_INTL("Te faltan materiales."))`
- Ligne 659 — `@sprites["ingredient_#{i}"].dispose if @sprites["ingredient_#{i}"]`
- Ligne 672 — `# Eliminar de la mochila los materiales que usas.`
- Ligne 673 — `def removeIngredients(index,volume)`
- Ligne 674 — `for i in 0...@stock[index][1].length/2`
- Ligne 675 — `item = @stock[index][1][2*i]`
- Ligne 676 — `cost = @stock[index][1][2*i+1]`
- Ligne 677 — `$PokemonBag.pbDeleteItem(item,volume*cost)`
- Ligne 683 — `def canCraft?(index,volume)`
- Ligne 685 — `for i in 0...@stock[index][1].length/2`
- Ligne 686 — `have = @stock[index][1][2*i]`
- Ligne 687 — `cost = @stock[index][1][2*i+1]`
- Ligne 698 — `# Eliminar gráficos de los ingredientes.`
- Ligne 700 — `num = @stock[index][1].length/2`
- Ligne 702 — `@sprites["ingredient_#{i}"].dispose`
- Ligne 707 — `# ACTUALIZAR PANTALLA DE INGREDIENTES.`
- Ligne 710 — `num = @stock[index][1].length/2`
- Ligne 715 — `ingredient = @stock[index][1][2*i]`
- Ligne 716 — `quantity = @stock[index][1][2*i+1]`
- Ligne 717 — `text = sprintf("% 3d /% 3d",@adapter.getQuantity(ingredient),volume*quantity)`
- Ligne 722 — `(@adapter.getQuantity(ingredient) >= volume*quantity) ? BASEDARK : Color.new(248,192,0),`
- Ligne 723 — `(@adapter.getQuantity(ingredient) >= volume*quantity) ? SHADOWDARK : Color.new(144,104,0)])`
- Ligne 733 — `item =  @stock[index][0]`
- Ligne 736 — `num = @stock[index][1].length/2`
- Ligne 746 — `# Dibujamos los ingredientes`
- Ligne 748 — `ingredient = @stock[index][1][2*i]`
- Ligne 749 — `quantity = @stock[index][1][2*i+1]`
- Ligne 750 — `@sprites["ingredient_#{i}"] = ItemIconSprite.new(0,0,ingredient,@viewport)`
- Ligne 751 — `@sprites["ingredient_#{i}"].x = @w + 38`
- Ligne 752 — `@sprites["ingredient_#{i}"].x += 186 if i>2`
- Ligne 753 — `@sprites["ingredient_#{i}"].y = @h + 198 + (i%3)*48# Graphics.height/2 + @w + (i%3)*48`
- Ligne 754 — `textpos.push([@adapter.getName(ingredient),`
- Ligne 772 — `@sprites["downarrow"].visible = ((index + (3-@menu_selecc)) < @stock.length-1) ? true : false`
- Ligne 786 — `item =  @stock[index - @menu_selecc + i][0]`

## Éléments runtime extraits
### pbItemCrafter (ligne 17)
- Ligne 17 — 'def pbItemCrafter()'
- Ligne 18 — 'stock = []'
- Ligne 19 — '# CARGAMOS LAS RECETAS EN BASE A CUÁNTAS HAS DESBLOQUEADO.'
- Ligne 20 — ''
- Ligne 21 — 'if $game_variables[RECETAS_CRAFTEO]>=0'
- Ligne 22 — 'stock.push([:POKEBALLCASERA,['
- Ligne 23 — ':GUIJARRO,1,'
- Ligne 24 — ':PECHABERRY,1'
- Ligne 25 — ']])'
- Ligne 26 — 'end'
- Ligne 27 — ''
- Ligne 28 — 'if $game_variables[RECETAS_CRAFTEO]>=1'
- Ligne 29 — 'stock.push([:AMULETONORMAL,['
- Ligne 30 — ':PELAJEFINO,1,'
- Ligne 31 — ':MADERA,1'
- Ligne 32 — ']])'
- Ligne 33 — 'end'
- Ligne 34 — ''
- Ligne 35 — 'if $game_variables[RECETAS_CRAFTEO]>=2'
- Ligne 36 — 'stock.push([:AMULETOVOLADOR,['
- Ligne 37 — ':PLUMASUAVE,1,'
- Ligne 38 — ':MADERA,1'
- Ligne 39 — ']])'
- Ligne 40 — 'end'
- Ligne 41 — ''
- Ligne 42 — 'if $game_variables[RECETAS_CRAFTEO]>=3'
- Ligne 43 — 'stock.push([:POLVOEXPLOSIVO,['
- Ligne 44 — ':BRASACANDENTE,1,'
- Ligne 45 — ':POLVOBRILLANTE,1'
- Ligne 46 — ']])'
- Ligne 47 — 'end'
- Ligne 48 — ''
- Ligne 49 — 'if $game_variables[RECETAS_CRAFTEO]>=4'
- Ligne 50 — 'stock.push([:SUPERBALLCASERA,['
- Ligne 51 — ':GUIJARRO,1,'
- Ligne 52 — ':ORANBERRY,1'
- Ligne 53 — ']])'
- Ligne 54 — 'end'
- Ligne 55 — ''
- Ligne 56 — 'if $game_variables[RECETAS_CRAFTEO]>=5'
- Ligne 57 — 'stock.push([:AMULETOBICHO,['
- Ligne 58 — ':ROCIOMATINAL,1,'
- Ligne 59 — ':MADERA,1'
- Ligne 60 — ']])'
- Ligne 61 — 'end'
- Ligne 62 — ''
- Ligne 63 — 'if $game_variables[RECETAS_CRAFTEO]>=6'
- Ligne 64 — 'stock.push([:AMULETOVENENO,['
- Ligne 65 — ':POKETOXINA,1,'
- Ligne 66 — ':MADERA,1'
- Ligne 67 — ']])'
- Ligne 68 — 'end'
- Ligne 69 — ''
- Ligne 70 — 'if $game_variables[RECETAS_CRAFTEO]>=7'
- Ligne 71 — 'stock.push([:AMULETOAGUA,['
- Ligne 72 — ':AGUAVITAL,1,'
- Ligne 73 — ':MADERA,1'
- Ligne 74 — ']])'
- Ligne 75 — 'end'
- Ligne 76 — ''
- Ligne 77 — 'if $game_variables[RECETAS_CRAFTEO]>=8'
- Ligne 78 — 'stock.push([:AMULETOFUEGO,['
- Ligne 79 — ':BRASACANDENTE,1,'
- Ligne 80 — ':MADERA,1'
- Ligne 81 — ']])'
- Ligne 82 — 'end'
- Ligne 83 — ''
- Ligne 84 — 'if $game_variables[RECETAS_CRAFTEO]>=9'
- Ligne 85 — 'stock.push([:AMULETOPLANTA,['
- Ligne 86 — ':MUSGOAROMATICO,1,'
- Ligne 87 — ':MADERA,1'
- Ligne 88 — ']])'
- Ligne 89 — 'end'
- Ligne 90 — ''
- Ligne 91 — 'if $game_variables[RECETAS_CRAFTEO]>=10'
- Ligne 92 — 'stock.push([:HACHAENDEBLE,['
- Ligne 93 — ':MADERA,1,'
- Ligne 94 — ':VIRUTASFERREAS,1'
- Ligne 95 — ']])'
- Ligne 96 — 'end'
- Ligne 97 — ''
- Ligne 98 — 'if $game_variables[RECETAS_CRAFTEO]>=11'
- Ligne 99 — 'stock.push([:LLAVEMERCURICA,['
- Ligne 100 — ':POLVODEHUESO,1,'
- Ligne 101 — ':EXTRACTOSOMBRIO,1,'
- Ligne 102 — ':ECTOPLASMA,1,'
- Ligne 103 — ']])'
- Ligne 104 — 'end'
- Ligne 105 — ''
- Ligne 106 — 'if $game_variables[RECETAS_CRAFTEO]>=12'
- Ligne 107 — 'stock.push([:AMULETOSINIESTRO,['
- Ligne 108 — ':EXTRACTOSOMBRIO,1,'
- Ligne 109 — ':MADERA,1'
- Ligne 110 — ']])'
- Ligne 111 — 'end'
- Ligne 112 — ''
- Ligne 113 — 'if $game_variables[RECETAS_CRAFTEO]>=13'
- Ligne 114 — 'stock.push([:AMULETOHIELO,['
- Ligne 115 — ':ESQUIRLASFRIAS,1,'
- Ligne 116 — ':MADERA,1'
- Ligne 117 — ']])'
- Ligne 118 — 'end'
- Ligne 119 — ''
- Ligne 120 — 'if $game_variables[RECETAS_CRAFTEO]>=14'
- Ligne 121 — 'stock.push([:REVIVALHERB,['
- Ligne 122 — ':MUSGOAROMATICO,1,'
- Ligne 123 — ':FIBRAELASTICA,1'
- Ligne 124 — ']])'
- Ligne 125 — 'end'
- Ligne 126 — ''
- Ligne 127 — 'if $game_variables[RECETAS_CRAFTEO]>=15'
- Ligne 128 — 'stock.push([:AMULETOTIERRA,['
- Ligne 129 — ':GRAVASECA,1,'
- Ligne 130 — ':MADERA,1'
- Ligne 131 — ']])'
- Ligne 132 — 'end'
- Ligne 133 — ''
- Ligne 134 — 'if $game_variables[RECETAS_CRAFTEO]>=16'
- Ligne 135 — 'stock.push([:AMULETOPSIQUICO,['
- Ligne 136 — ':FLUIDOONIRICO,1,'
- Ligne 137 — ':MADERA,1'
- Ligne 138 — ']])'
- Ligne 139 — 'end'
- Ligne 140 — ''
- Ligne 141 — 'if $game_variables[RECETAS_CRAFTEO]>=17'
- Ligne 142 — 'stock.push([:ULTRABALLCASERA,['
- Ligne 143 — ':GUIJARRO,1,'
- Ligne 144 — ':SITRUSBERRY,1'
- Ligne 145 — ']])'
- Ligne 146 — 'end'
- Ligne 147 — ''
- Ligne 148 — 'if $game_variables[RECETAS_CRAFTEO]>=18'
- Ligne 149 — 'stock.push([:AMULETOELECTRICO,['
- Ligne 150 — ':POLVOBRILLANTE,1,'
- Ligne 151 — ':MADERA,1'
- Ligne 152 — ']])'
- Ligne 153 — 'end'
- Ligne 154 — ''
- Ligne 155 — 'if $game_variables[RECETAS_CRAFTEO]>=19'
- Ligne 156 — 'stock.push([:AMULETOLUCHA,['
- Ligne 157 — ':FIBRAELASTICA,1,'
- Ligne 158 — ':MADERA,1'
- Ligne 159 — ']])'
- Ligne 160 — 'end'
- Ligne 161 — ''
- Ligne 162 — 'if $game_variables[RECETAS_CRAFTEO]>=20'
- Ligne 163 — 'stock.push([:LEAFSTONEIMBUIDA,['
- Ligne 164 — ':MINERALEXTRANO,1,'
- Ligne 165 — ':MUSGOAROMATICO,1'
- Ligne 166 — ']])'
- Ligne 167 — 'end'
- Ligne 168 — ''
- Ligne 169 — 'if $game_variables[RECETAS_CRAFTEO]>=21'
- Ligne 170 — 'stock.push([:FIRESTONEIMBUIDA,['
- Ligne 171 — ':MINERALEXTRANO,1,'
- Ligne 172 — ':BRASACANDENTE,1'
- Ligne 173 — ']])'
- Ligne 174 — 'end'
- Ligne 175 — ''
- Ligne 176 — 'if $game_variables[RECETAS_CRAFTEO]>=22'
- Ligne 177 — 'stock.push([:WATERSTONEIMBUIDA,['
- Ligne 178 — ':MINERALEXTRANO,1,'
- Ligne 179 — ':AGUAVITAL,1'
- Ligne 180 — ']])'
- Ligne 181 — 'end'
- Ligne 182 — ''
- Ligne 183 — 'if $game_variables[RECETAS_CRAFTEO]>=23'
- Ligne 184 — 'stock.push([:THUNDERSTONEIMBUIDA,['
- Ligne 185 — ':MINERALEXTRANO,1,'
- Ligne 186 — ':POLVOBRILLANTE,1'
- Ligne 187 — ']])'
- Ligne 188 — 'end'
- Ligne 189 — ''
- Ligne 190 — 'if $game_variables[RECETAS_CRAFTEO]>=24'
- Ligne 191 — 'stock.push([:MOONSTONEIMBUIDA,['
- Ligne 192 — ':MINERALEXTRANO,1,'
- Ligne 193 — ':FLUIDOONIRICO,1'
- Ligne 194 — ']])'
- Ligne 195 — 'end'
- Ligne 196 — ''
- Ligne 197 — 'if $game_variables[RECETAS_CRAFTEO]>=25'
- Ligne 198 — 'stock.push([:DAWNSTONEIMBUIDA,['
- Ligne 199 — ':MINERALEXTRANO,1,'
- Ligne 200 — ':ROCIOMATINAL,1'
- Ligne 201 — ']])'
- Ligne 202 — 'end'
- Ligne 203 — ''
- Ligne 204 — 'if $game_variables[RECETAS_CRAFTEO]>=26'
- Ligne 205 — 'stock.push([:SHINYSTONEIMBUIDA,['
- Ligne 206 — ':MINERALEXTRANO,1,'
- Ligne 207 — ':AZUCARMELOSO,1'
- Ligne 208 — ']])'
- Ligne 209 — 'end'
- Ligne 210 — ''
- Ligne 211 — 'if $game_variables[RECETAS_CRAFTEO]>=27'
- Ligne 212 — 'stock.push([:DUSKSTONEIMBUIDA,['
- Ligne 213 — ':MINERALEXTRANO,1,'
- Ligne 214 — ':EXTRACTOSOMBRIO,1'
- Ligne 215 — ']])'
- Ligne 216 — 'end'
- Ligne 217 — ''
- Ligne 218 — 'if $game_variables[RECETAS_CRAFTEO]>=28'
- Ligne 219 — 'stock.push([:SUNSTONEIMBUIDA,['
- Ligne 220 — ':MINERALEXTRANO,1,'
- Ligne 221 — ':GRAVASECA,1'
- Ligne 222 — ']])'
- Ligne 223 — 'end'
- Ligne 224 — ''
- Ligne 225 — 'if $game_variables[RECETAS_CRAFTEO]>=29'
- Ligne 226 — 'stock.push([:AMULETOROCA,['
- Ligne 227 — ':MINERALEXTRANO,1,'
- Ligne 228 — ':MADERA,1'
- Ligne 229 — ']])'
- Ligne 230 — 'end'
- Ligne 231 — ''
- Ligne 232 — 'if $game_variables[RECETAS_CRAFTEO]>=30'
- Ligne 233 — 'stock.push([:AMULETOHADA,['
- Ligne 234 — ':AZUCARMELOSO,1,'
- Ligne 235 — ':MADERA,1'
- Ligne 236 — ']])'
- Ligne 237 — 'end'
- Ligne 238 — ''
- Ligne 239 — 'if $game_variables[RECETAS_CRAFTEO]>=31'
- Ligne 240 — 'stock.push([:SUPERHPUP,['
- Ligne 241 — ':AZUCARMELOSO,1'
- Ligne 242 — ']])'
- Ligne 243 — 'end'
- Ligne 244 — ''
- Ligne 245 — 'if $game_variables[RECETAS_CRAFTEO]>=32'
- Ligne 246 — 'stock.push([:SUPERPROTEIN,['
- Ligne 247 — ':FIBRAELASTICA,1'
- Ligne 248 — ']])'
- Ligne 249 — 'end'
- Ligne 250 — ''
- Ligne 251 — 'if $game_variables[RECETAS_CRAFTEO]>=33'
- Ligne 252 — 'stock.push([:SUPERIRON,['
- Ligne 253 — ':VIRUTASFERREAS,1'
- Ligne 254 — ']])'
- Ligne 255 — 'end'
- Ligne 256 — ''
- Ligne 257 — 'if $game_variables[RECETAS_CRAFTEO]>=34'
- Ligne 258 — 'stock.push([:SUPERCALCIUM,['
- Ligne 259 — ':FLUIDOONIRICO,1'
- Ligne 260 — ']])'
- Ligne 261 — 'end'
- Ligne 262 — ''
- Ligne 263 — 'if $game_variables[RECETAS_CRAFTEO]>=35'
- Ligne 264 — 'stock.push([:SUPERZINC,['
- Ligne 265 — ':ESQUIRLASFRIAS,1'
- Ligne 266 — ']])'
- Ligne 267 — 'end'
- Ligne 268 — ''
- Ligne 269 — 'if $game_variables[RECETAS_CRAFTEO]>=36'
- Ligne 270 — 'stock.push([:SUPERCARBOS,['
- Ligne 271 — ':PLUMASUAVE,1'
- Ligne 272 — ']])'
- Ligne 273 — 'end'
- Ligne 274 — ''
- Ligne 275 — 'if $game_variables[RECETAS_CRAFTEO]>=37'
- Ligne 276 — 'stock.push([:AMULETOFANTASMA,['
- Ligne 277 — ':ECTOPLASMA,1,'
- Ligne 278 — ':MADERA,1'
- Ligne 279 — ']])'
- Ligne 280 — 'end'
- Ligne 281 — ''
- Ligne 282 — 'if $game_variables[RECETAS_CRAFTEO]>=38'
- Ligne 283 — 'stock.push([:AMULETOACERO,['
- Ligne 284 — ':VIRUTASFERREAS,1,'
- Ligne 285 — ':MADERA,1'
- Ligne 286 — ']])'
- Ligne 287 — 'end'
- Ligne 288 — ''
- Ligne 289 — 'if $game_variables[RECETAS_CRAFTEO]>=39'
- Ligne 290 — 'stock.push([:SCapsula,['
- Ligne 291 — ':GRAVASECA,1,'
- Ligne 292 — ':AZUCARMELOSO,1'
- Ligne 293 — ']])'
- Ligne 294 — 'end'
- Ligne 295 — ''
- Ligne 296 — 'if $game_variables[RECETAS_CRAFTEO]>=40'
- Ligne 297 — 'stock.push([:ACapsula,['
- Ligne 298 — ':GRAVASECA,1,'
- Ligne 299 — ':FIBRAELASTICA,1'
- Ligne 300 — ']])'
- Ligne 301 — 'end'
- Ligne 302 — ''
- Ligne 303 — 'if $game_variables[RECETAS_CRAFTEO]>=41'
- Ligne 304 — 'stock.push([:DCapsula,['
- Ligne 305 — ':GRAVASECA,1,'
- Ligne 306 — ':VIRUTASFERREAS,1'
- Ligne 307 — ']])'
- Ligne 308 — 'end'
- Ligne 309 — ''
- Ligne 310 — 'if $game_variables[RECETAS_CRAFTEO]>=42'
- Ligne 311 — 'stock.push([:AMULETODRAGON,['
- Ligne 312 — ':ESCAMADURA,1,'
- Ligne 313 — ':MADERA,1'
- Ligne 314 — ']])'
- Ligne 315 — 'end'
- Ligne 316 — ''
- Ligne 317 — 'if $game_variables[RECETAS_CRAFTEO]>=43'
- Ligne 318 — 'stock.push([:PPMAX,['
- Ligne 319 — ':AGUAVITAL,1,'
- Ligne 320 — ':PELAJEFINO,1'
- Ligne 321 — ']])'
- Ligne 322 — 'end'
- Ligne 323 — ''
- Ligne 324 — 'if $game_variables[RECETAS_CRAFTEO]>=44'
- Ligne 325 — 'stock.push([:AECapsula,['
- Ligne 326 — ':GRAVASECA,1,'
- Ligne 327 — ':ROCIOMATINAL,1'
- Ligne 328 — ']])'
- Ligne 329 — 'end'
- Ligne 330 — ''
- Ligne 331 — 'if $game_variables[RECETAS_CRAFTEO]>=45'
- Ligne 332 — 'stock.push([:DECapsula,['
- Ligne 333 — ':GRAVASECA,1,'
- Ligne 334 — ':FLUIDOONIRICO,1'
- Ligne 335 — ']])'
- Ligne 336 — 'end'
- Ligne 337 — ''
- Ligne 338 — 'if $game_variables[RECETAS_CRAFTEO]>=46'
- Ligne 339 — 'stock.push([:VCapsula,['
- Ligne 340 — ':GRAVASECA,1,'
- Ligne 341 — ':PLUMASUAVE,1'
- Ligne 342 — ']])'
- Ligne 343 — 'end'
- Ligne 344 — ''
- Ligne 345 — 'if $game_variables[RECETAS_CRAFTEO]>=47'
- Ligne 346 — 'stock.push([:MASTERBALL,['
- Ligne 347 — ':SITRUSBERRY,3,'
- Ligne 348 — ':GUIJARRO,1,'
- Ligne 349 — ':ESCAMADURA,1'
- Ligne 350 — ']])'
- Ligne 351 — 'end'
- Ligne 352 — ''
- Ligne 353 — 'if $game_variables[RECETAS_CRAFTEO]>=48'
- Ligne 354 — 'stock.push([:SHINYZADOR,['
- Ligne 355 — ':POLVOBRILLANTE,1,'
- Ligne 356 — ':ROCIOMATINAL,1,'
- Ligne 357 — ':ESCAMADURA,1'
- Ligne 358 — ']])'
- Ligne 359 — 'end'
- Ligne 360 — ''
- Ligne 361 — ''
- Ligne 362 — 'if $game_variables[RECETAS_CRAFTEO]>=49'
- Ligne 363 — 'stock.push([:EMBRIONM,['
- Ligne 364 — ':POLVODEHUESO,3,'
- Ligne 365 — ':FLUIDOONIRICO,3,'
- Ligne 366 — ':GENMISTERIOSO,1'
- Ligne 367 — ']])'
- Ligne 368 — 'end'
- Ligne 369 — ''
- Ligne 370 — '# Comprobamos que las recetas se han creado bien.'
- Ligne 371 — 'for i in 0...stock.length'
- Ligne 372 — 'raise _INTL("Hay una receta que no está bien definida.") if stock[i][1].length%2 !=0'
- Ligne 373 — 'stock[i][0] = getID(PBItems,stock[i][0])'
- Ligne 374 — 'for j in 0...stock[i][1].length/2'
- Ligne 375 — 'k = 2*j'
- Ligne 376 — 'stock[i][1][k] = getID(PBItems,stock[i][1][k])'
- Ligne 377 — 'end'
- Ligne 378 — 'if !stock[i][0] || stock[i][0]==0'
- Ligne 379 — 'stock[i] = nil'
- Ligne 380 — 'end'
- Ligne 381 — 'if !stock[i].nil? && stock[i][1].include?(0)'
- Ligne 382 — 'raise _INTL("Hay un ingrediente o cantidad de ingredientes no válido.")'
- Ligne 383 — 'end'
- Ligne 384 — 'end'
- Ligne 385 — 'stock.compact!'
- Ligne 386 — '# EMPEZAR ESCENA'
- Ligne 387 — 'pbFadeOutIn(99999) {'
- Ligne 388 — 'scene = ItemCraft_Scene.new # Creamos el viewport de la escena'
- Ligne 389 — 'screen = ItemCraft_Screen.new(scene,stock) # Cargamos el viewport y la lista.'
- Ligne 390 — 'screen.pbStartScreen # Comenzamos la lógica del script.'
- Ligne 391 — '}'
- Ligne 392 — 'end'
- Ligne 393 — ''
- Ligne 394 — ''
- Ligne 395 — 'class ItemCraft_Screen'
### initialize (ligne 423)
- Ligne 423 — 'def initialize'
- Ligne 424 — '@viewport = Viewport.new(0,0,Graphics.width,Graphics.height)'
- Ligne 425 — '@viewport.z = 99999'
- Ligne 426 — '@sprites = {}'
- Ligne 427 — '@adapter = PokemonMartAdapter.new'
- Ligne 428 — 'end'
- Ligne 429 — ''
- Ligne 430 — ''
- Ligne 431 — '# COMIENZO DE LA ESCENA'
### pbStartScreen (ligne 402)
- Ligne 402 — 'def pbStartScreen'
- Ligne 403 — '@scene.pbStartScene(@stock)# Inicialización'
- Ligne 404 — '@scene.pbCraftItem(@stock) # Gestión de acciones'
- Ligne 405 — '@scene.pbEndScene          # Finalizar'
- Ligne 406 — 'end'
- Ligne 407 — 'end'
- Ligne 408 — ''
- Ligne 409 — ''
- Ligne 410 — '#*******************************************************************************'
- Ligne 411 — '# CLASE QUE GESTIONA LA VISUALIZACIÓN DE LAS RECETAS'
- Ligne 412 — '#*******************************************************************************'
- Ligne 413 — 'class ItemCraft_Scene'
- Ligne 414 — ''
- Ligne 415 — 'BASELIGHT        = MessageConfig::LIGHTTEXTBASE'
- Ligne 416 — 'SHADOWLIGHT      = MessageConfig::LIGHTTEXTSHADOW'
- Ligne 417 — 'BASEDARK         = MessageConfig::DARKTEXTBASE'
- Ligne 418 — 'SHADOWDARK       = MessageConfig::DARKTEXTSHADOW'
- Ligne 419 — 'MOVINGBACKGROUND = true'
- Ligne 420 — ''
- Ligne 421 — ''
- Ligne 422 — '# Inicialización.'
### pbStartScene (ligne 432)
- Ligne 432 — 'def pbStartScene(stock)'
- Ligne 433 — 'addBackgroundPlane(@sprites,"bg","Crafting/bg",@viewport)'
- Ligne 434 — '@sprites["base"] = IconSprite.new(0,0,@viewport)'
- Ligne 435 — '@sprites["base"].setBitmap("Graphics/Pictures/Crafting/menu_craft")'
- Ligne 436 — '@sprites["base"].ox = @sprites["base"].bitmap.width/2'
- Ligne 437 — '@sprites["base"].oy = @sprites["base"].bitmap.height/2'
- Ligne 438 — '@sprites["base"].x = Graphics.width/2; @sprites["base"].y = Graphics.height/2 - 16'
- Ligne 439 — '@h = @sprites["base"].y - @sprites["base"].oy'
- Ligne 440 — '@w = @sprites["base"].x - @sprites["base"].ox'
- Ligne 441 — '@xPos = [@w + 70,'
- Ligne 442 — '@w + 256]'
- Ligne 443 — '@yPos = [@h + 166,'
- Ligne 444 — '@h + 218,'
- Ligne 445 — '@h + 268]'
- Ligne 446 — '@sprites["item"] = ItemIconSprite.new(@w+44,@h+68,nil,@viewport)'
- Ligne 447 — '@sprites["itemtext"] = Window_UnformattedTextPokemon.new("")'
- Ligne 448 — '@sprites["itemtext"].x = @w + 82'
- Ligne 449 — '@sprites["itemtext"].y = @h + 20'
- Ligne 450 — '@sprites["itemtext"].width = 360'
- Ligne 451 — '@sprites["itemtext"].height = 160'
- Ligne 452 — '@sprites["itemtext"].baseColor = BASEDARK'
- Ligne 453 — '@sprites["itemtext"].shadowColor = SHADOWDARK'
- Ligne 454 — '@sprites["itemtext"].visible = true'
- Ligne 455 — '@sprites["itemtext"].viewport = @viewport'
- Ligne 456 — '@sprites["itemtext"].windowskin = nil'
- Ligne 457 — ''
- Ligne 458 — '# Flechas verticales'
- Ligne 459 — '@sprites["uparrow"] = AnimatedSprite.new("Graphics/Pictures/uparrow",8,28,40,2,@viewport)'
- Ligne 460 — '@sprites["uparrow"].x = Graphics.width/2 - @sprites["uparrow"].bitmap.width/16'
- Ligne 461 — '@sprites["uparrow"].y = 46+4'
- Ligne 462 — '@sprites["uparrow"].visible = false'
- Ligne 463 — '@sprites["uparrow"].play'
- Ligne 464 — '@sprites["downarrow"] = AnimatedSprite.new("Graphics/Pictures/downarrow",8,28,40,2,@viewport)'
- Ligne 465 — '@sprites["downarrow"].x = Graphics.width/2 - @sprites["uparrow"].bitmap.width/16'
- Ligne 466 — '@sprites["downarrow"].y = 296'
- Ligne 467 — '@sprites["downarrow"].visible = false'
- Ligne 468 — '@sprites["downarrow"].play'
- Ligne 469 — ''
- Ligne 470 — '@stock = stock'
- Ligne 471 — '# Opciones del menú'
- Ligne 472 — 'if @stock.length==2'
- Ligne 473 — '@tam_menu = 2'
- Ligne 474 — '# SOLO 3 RECETAS'
- Ligne 475 — 'elsif @stock.length==3'
- Ligne 476 — '@tam_menu = 3'
- Ligne 477 — '# 4 RECETAS O MÁS'
- Ligne 478 — 'elsif @stock.length>=4'
- Ligne 479 — '@tam_menu = 4'
- Ligne 480 — 'else'
- Ligne 481 — '@tam_menu = 1'
- Ligne 482 — 'end'
- Ligne 483 — 'for i in 0...@tam_menu'
- Ligne 484 — '@sprites["selecc#{i}"] = IconSprite.new(0,0,@viewport)'
- Ligne 485 — 'if i == 0'
- Ligne 486 — '@sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador_sel")'
- Ligne 487 — 'else'
- Ligne 488 — '@sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador")'
- Ligne 489 — 'end'
- Ligne 490 — '@sprites["selecc#{i}"].x = 44'
- Ligne 491 — '@sprites["selecc#{i}"].y = 84 + i * 56'
- Ligne 492 — '@sprites["item#{i}"] = ItemIconSprite.new(60,90+i*56,nil,@viewport)'
- Ligne 493 — 'end'
- Ligne 494 — ''
- Ligne 495 — '# Barra con textos de abajo'
- Ligne 496 — '@sprites["bottombar"] = BitmapSprite.new(Graphics.width,Graphics.height,@viewport)'
- Ligne 497 — '@sprites["bottombar"].bitmap.fill_rect(0,Graphics.height-32,Graphics.width,32,Color.new(230,168,97))'
- Ligne 498 — '@sprites["bottombar"].visible = false'
- Ligne 499 — ''
- Ligne 500 — '@sprites["overlay1"] = BitmapSprite.new(Graphics.width,Graphics.height,@viewport)'
- Ligne 501 — '@overlay1 = @sprites["overlay1"].bitmap'
- Ligne 502 — 'pbSetSystemFont(@overlay1)'
- Ligne 503 — ''
- Ligne 504 — '@sprites["overlay2"] = BitmapSprite.new(Graphics.width,Graphics.height,@viewport)'
- Ligne 505 — '@overlay2 = @sprites["overlay2"].bitmap'
- Ligne 506 — 'pbSetSystemFont(@overlay2)'
- Ligne 507 — 'end'
- Ligne 508 — ''
- Ligne 509 — ''
### pbCraftItem (ligne 510)
- Ligne 510 — 'def pbCraftItem(stock)'
- Ligne 511 — 'index = 0 # Receta seleccionada de la lista'
- Ligne 512 — '@menu_selecc = 0 # Indica cuál de las 4 opciones visibles del menú tienes marcada'
- Ligne 513 — 'volume = 1'
- Ligne 514 — '@stock = stock'
- Ligne 515 — '@switching = false'
- Ligne 516 — '@pantalla = 0 # 0 = Menú inicial, 1 = visualización de la receta.'
- Ligne 517 — ''
- Ligne 518 — '# DIBUJAR LO QUE SALE AL PRINCIPIO'
- Ligne 519 — 'pbRedrawMenu(index,volume)'
- Ligne 520 — ''
- Ligne 521 — 'pbFadeInAndShow(@sprites) { pbUpdate }'
- Ligne 522 — 'loop do'
- Ligne 523 — 'Graphics.update'
- Ligne 524 — 'Input.update'
- Ligne 525 — 'pbUpdate'
- Ligne 526 — 'if Input.trigger?(Input::UP)'
- Ligne 527 — '# Pantalla elección de receta'
- Ligne 528 — 'if @pantalla == 0'
- Ligne 529 — '# Mientras no estés en la primera posición.'
- Ligne 530 — 'if index > 0'
- Ligne 531 — 'pbPlayCursorSE'
- Ligne 532 — 'index -= 1'
- Ligne 533 — '@menu_selecc -= 1 if @menu_selecc > 0'
- Ligne 534 — 'pbRedrawMenu(index,volume)'
- Ligne 535 — '# Pasar de la primera a la última posición.'
- Ligne 536 — 'else'
- Ligne 537 — 'pbPlayCursorSE'
- Ligne 538 — 'index = @stock.length-1'
- Ligne 539 — 'if @stock.length-1 == 0'
- Ligne 540 — '@menu_selecc = 0'
- Ligne 541 — 'elsif @stock.length-1 == 1'
- Ligne 542 — '@menu_selecc = 1'
- Ligne 543 — 'elsif @stock.length-1 == 2'
- Ligne 544 — '@menu_selecc = 2'
- Ligne 545 — 'else'
- Ligne 546 — '@menu_selecc = 3'
- Ligne 547 — 'end'
- Ligne 548 — 'pbRedrawMenu(index,volume)'
- Ligne 549 — 'end'
- Ligne 550 — '# Pantalla info de la receta'
- Ligne 551 — 'elsif @pantalla == 1'
- Ligne 552 — 'if volume < 99'
- Ligne 553 — 'pbPlayCursorSE'
- Ligne 554 — 'volume += 1'
- Ligne 555 — 'refreshNumbers(index,volume)'
- Ligne 556 — 'elsif volume == 99'
- Ligne 557 — 'pbPlayCursorSE'
- Ligne 558 — 'volume = 1'
- Ligne 559 — 'refreshNumbers(index,volume)'
- Ligne 560 — 'end'
- Ligne 561 — 'end'
- Ligne 562 — 'end'
- Ligne 563 — 'if Input.trigger?(Input::DOWN)'
- Ligne 564 — '# Pantalla elección de receta'
- Ligne 565 — 'if @pantalla == 0'
- Ligne 566 — '# Mientras no estés en la última posición.'
- Ligne 567 — 'if index < @stock.length-1'
- Ligne 568 — 'pbPlayCursorSE'
- Ligne 569 — 'index += 1'
- Ligne 570 — '@menu_selecc += 1 if @menu_selecc < 3'
- Ligne 571 — 'pbRedrawMenu(index,volume)'
- Ligne 572 — '# Pasar de la última posición a la primera.'
- Ligne 573 — 'else'
- Ligne 574 — 'pbPlayCursorSE'
- Ligne 575 — 'index = 0'
- Ligne 576 — '@menu_selecc = 0'
- Ligne 577 — 'pbRedrawMenu(index,volume)'
- Ligne 578 — 'end'
- Ligne 579 — '# Pantalla info de la receta'
- Ligne 580 — 'elsif @pantalla == 1'
- Ligne 581 — 'if volume > 1'
- Ligne 582 — 'pbPlayCursorSE'
- Ligne 583 — 'volume -= 1'
- Ligne 584 — 'refreshNumbers(index,volume)'
- Ligne 585 — 'elsif volume == 1'
- Ligne 586 — 'pbPlayCursorSE'
- Ligne 587 — 'volume = 99'
- Ligne 588 — 'refreshNumbers(index,volume)'
- Ligne 589 — 'end'
- Ligne 590 — 'end'
- Ligne 591 — 'end'
- Ligne 592 — 'if Input.trigger?(Input::C)'
- Ligne 593 — '# Pantalla elección de receta'
- Ligne 594 — 'if @pantalla == 0'
- Ligne 595 — '@pantalla = 1'
- Ligne 596 — '@sprites["base"].setBitmap("Graphics/Pictures/Crafting/base")'
- Ligne 597 — 'for i in 0...@tam_menu'
- Ligne 598 — '@sprites["selecc#{i}"].dispose'
- Ligne 599 — '@sprites["item#{i}"].dispose'
- Ligne 600 — 'end'
- Ligne 601 — '# Ocultamos las flechas'
- Ligne 602 — '@sprites["uparrow"].visible = false'
- Ligne 603 — '@sprites["downarrow"].visible = false'
- Ligne 604 — '# Cargamos todo.'
- Ligne 605 — 'refreshNumbers(index,volume)'
- Ligne 606 — 'pbRedrawItem(index,volume)'
- Ligne 607 — ''
- Ligne 608 — '# Pantalla info de la receta'
- Ligne 609 — 'elsif @pantalla == 1'
- Ligne 610 — 'item = @stock[index][0]'
- Ligne 611 — 'itemname = (volume>1) ? PBItems.getNamePlural(item) : PBItems.getName(item)'
- Ligne 612 — 'pocket = pbGetPocket(item)'
- Ligne 613 — 'if Kernel.pbConfirmMessage(_INTL("¿Quieres crear {1} {2}?",volume,itemname))'
- Ligne 614 — 'if canCraft?(index,volume)'
- Ligne 615 — 'if $PokemonBag.pbCanStore?(item,volume)'
- Ligne 616 — '$PokemonBag.pbStoreItem(item,volume)'
- Ligne 617 — 'pbSEPlay("Pkmn move learnt")'
- Ligne 618 — 'removeIngredients(index,volume)'
- Ligne 619 — 'Kernel.pbMessage(_INTL("Guardas {1} en\\nel bolsillo <icon=bagPocket{2}>\\c[1]{3}\\c[0].",'
- Ligne 620 — 'itemname,pocket,PokemonBag.pocketNames()[pocket]))'
- Ligne 621 — 'refreshNumbers(index,volume)'
- Ligne 622 — 'else'
- Ligne 623 — 'pbPlayBuzzerSE'
- Ligne 624 — 'Kernel.pbMessage(_INTL("Qué mal...\nLa mochila está llena..."))'
- Ligne 625 — 'end'
- Ligne 626 — 'else'
- Ligne 627 — 'pbPlayBuzzerSE'
- Ligne 628 — 'Kernel.pbMessage(_INTL("Te faltan materiales."))'
- Ligne 629 — 'end'
- Ligne 630 — 'end'
- Ligne 631 — 'end'
- Ligne 632 — 'end'
- Ligne 633 — 'if Input.trigger?(Input::B)'
- Ligne 634 — '# Pantalla elección de receta'
- Ligne 635 — 'if @pantalla == 0'
- Ligne 636 — '#pbPlayCloseMenuSE'
- Ligne 637 — 'break'
- Ligne 638 — '# Pantalla info de la receta'
- Ligne 639 — 'elsif @pantalla == 1'
- Ligne 640 — '@pantalla = 0'
- Ligne 641 — 'volume = 1 # Reseteamos la cantidad de las recetas.'
- Ligne 642 — 'refreshNumbers(index,volume)'
- Ligne 643 — '@sprites["base"].setBitmap("Graphics/Pictures/Crafting/menu_craft")'
- Ligne 644 — ''
- Ligne 645 — 'for i in 0...@tam_menu'
- Ligne 646 — '@sprites["selecc#{i}"] = IconSprite.new(0,0,@viewport)'
- Ligne 647 — 'if i == 0'
- Ligne 648 — '@sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador_sel")'
- Ligne 649 — 'else'
- Ligne 650 — '@sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador")'
- Ligne 651 — 'end'
- Ligne 652 — '@sprites["selecc#{i}"].x = 44'
- Ligne 653 — '@sprites["selecc#{i}"].y = 84 + i * 56'
- Ligne 654 — '@sprites["item#{i}"] = ItemIconSprite.new(60,90+i*56,nil,@viewport)'
- Ligne 655 — 'end'
- Ligne 656 — '# Eliminamos elementos de la visualización de una receta.'
- Ligne 657 — '@overlay1.clear'
- Ligne 658 — 'for i in 0...4'
- Ligne 659 — '@sprites["ingredient_#{i}"].dispose if @sprites["ingredient_#{i}"]'
- Ligne 660 — 'end'
- Ligne 661 — '@sprites["item"].dispose'
- Ligne 662 — '@sprites["item"] = ItemIconSprite.new(@w+44,@h+68,nil,@viewport)'
- Ligne 663 — '@sprites["itemtext"].text = ""'
- Ligne 664 — '# Cargamos de nuevo el menú.'
- Ligne 665 — 'pbRedrawMenu(index,volume)'
- Ligne 666 — 'end'
- Ligne 667 — 'end'
- Ligne 668 — 'end'
- Ligne 669 — 'end'
- Ligne 670 — ''
- Ligne 671 — ''
- Ligne 672 — '# Eliminar de la mochila los materiales que usas.'
### removeIngredients (ligne 673)
- Ligne 673 — 'def removeIngredients(index,volume)'
- Ligne 674 — 'for i in 0...@stock[index][1].length/2'
- Ligne 675 — 'item = @stock[index][1][2*i]'
- Ligne 676 — 'cost = @stock[index][1][2*i+1]'
- Ligne 677 — '$PokemonBag.pbDeleteItem(item,volume*cost)'
- Ligne 678 — 'end'
- Ligne 679 — 'end'
- Ligne 680 — ''
- Ligne 681 — ''
- Ligne 682 — '# Comprobar que puedes hacer el crafteo.'
### canCraft? (ligne 683)
- Ligne 683 — 'def canCraft?(index,volume)'
- Ligne 684 — 'ret = []'
- Ligne 685 — 'for i in 0...@stock[index][1].length/2'
- Ligne 686 — 'have = @stock[index][1][2*i]'
- Ligne 687 — 'cost = @stock[index][1][2*i+1]'
- Ligne 688 — 'if @adapter.getQuantity(have) >= volume*cost'
- Ligne 689 — 'ret.push(true)'
- Ligne 690 — 'else'
- Ligne 691 — 'ret.push(false)'
- Ligne 692 — 'end'
- Ligne 693 — 'end'
- Ligne 694 — 'return ret.include?(false) ? false : true'
- Ligne 695 — 'end'
- Ligne 696 — ''
- Ligne 697 — ''
- Ligne 698 — '# Eliminar gráficos de los ingredientes.'
### disposeIcons (ligne 699)
- Ligne 699 — 'def disposeIcons(index)'
- Ligne 700 — 'num = @stock[index][1].length/2'
- Ligne 701 — 'num.times do |i|'
- Ligne 702 — '@sprites["ingredient_#{i}"].dispose'
- Ligne 703 — 'end'
- Ligne 704 — 'end'
- Ligne 705 — ''
- Ligne 706 — ''
- Ligne 707 — '# ACTUALIZAR PANTALLA DE INGREDIENTES.'
### refreshNumbers (ligne 708)
- Ligne 708 — 'def refreshNumbers(index,volume)'
- Ligne 709 — '@overlay2.clear # Limpiamos lo que había antes para poner lo nuevo.'
- Ligne 710 — 'num = @stock[index][1].length/2'
- Ligne 711 — 'textpos = []'
- Ligne 712 — 'textpos.push([_INTL("x{1}",volume),@w+26,@h+100,0,BASEDARK,SHADOWDARK])'
- Ligne 713 — ''
- Ligne 714 — 'num.times do |i|'
- Ligne 715 — 'ingredient = @stock[index][1][2*i]'
- Ligne 716 — 'quantity = @stock[index][1][2*i+1]'
- Ligne 717 — 'text = sprintf("% 3d /% 3d",@adapter.getQuantity(ingredient),volume*quantity)'
- Ligne 718 — 'textpos.push([text,'
- Ligne 719 — '@xPos[i/3],'
- Ligne 720 — '@yPos[i%3] + 26,'
- Ligne 721 — '0,'
- Ligne 722 — '(@adapter.getQuantity(ingredient) >= volume*quantity) ? BASEDARK : Color.new(248,192,0),'
- Ligne 723 — '(@adapter.getQuantity(ingredient) >= volume*quantity) ? SHADOWDARK : Color.new(144,104,0)])'
- Ligne 724 — 'end'
- Ligne 725 — 'pbDrawTextPositions(@overlay2,textpos)'
- Ligne 726 — 'end'
- Ligne 727 — ''
- Ligne 728 — ''
- Ligne 729 — '# DIBUJAR LA INFO DE UNA RECETA ABIERTA'
### pbRedrawItem (ligne 730)
- Ligne 730 — 'def pbRedrawItem(index,volume)'
- Ligne 731 — 'refreshNumbers(index,volume) if @switching'
- Ligne 732 — '@overlay1.clear'
- Ligne 733 — 'item =  @stock[index][0]'
- Ligne 734 — '@sprites["item"].item = item'
- Ligne 735 — '@sprites["itemtext"].text = @adapter.getDescription(item)'
- Ligne 736 — 'num = @stock[index][1].length/2'
- Ligne 737 — ''
- Ligne 738 — '# Textos de la barra inferior.'
- Ligne 739 — 'textpos = ['
- Ligne 740 — '["C: Combinar",4,Graphics.height-32,0,BASELIGHT,SHADOWLIGHT],'
- Ligne 741 — '["Arriba/Abajo: Cantidad",Graphics.width/2,Graphics.height-32,2,BASELIGHT,SHADOWLIGHT],'
- Ligne 742 — '["X: Salir",Graphics.width-4,Graphics.height-32,1,BASELIGHT,SHADOWLIGHT]'
- Ligne 743 — ']'
- Ligne 744 — 'textpos.push([@adapter.getName(item),@w+98,@h+6,0,BASEDARK,SHADOWDARK])'
- Ligne 745 — ''
- Ligne 746 — '# Dibujamos los ingredientes'
- Ligne 747 — 'num.times do |i|'
- Ligne 748 — 'ingredient = @stock[index][1][2*i]'
- Ligne 749 — 'quantity = @stock[index][1][2*i+1]'
- Ligne 750 — '@sprites["ingredient_#{i}"] = ItemIconSprite.new(0,0,ingredient,@viewport)'
- Ligne 751 — '@sprites["ingredient_#{i}"].x = @w + 38'
- Ligne 752 — '@sprites["ingredient_#{i}"].x += 186 if i>2'
- Ligne 753 — '@sprites["ingredient_#{i}"].y = @h + 198 + (i%3)*48# Graphics.height/2 + @w + (i%3)*48'
- Ligne 754 — 'textpos.push([@adapter.getName(ingredient),'
- Ligne 755 — '@xPos[i/3],'
- Ligne 756 — '@yPos[i%3],'
- Ligne 757 — '0,BASEDARK,SHADOWDARK])'
- Ligne 758 — 'end'
- Ligne 759 — '# Dibujamos los textos.'
- Ligne 760 — 'pbDrawTextPositions(@overlay1,textpos)'
- Ligne 761 — '@switching = false'
- Ligne 762 — 'end'
- Ligne 763 — ''
- Ligne 764 — ''
- Ligne 765 — '# DIBUJAR EL MENÚ DEL COMIENZO'
### pbRedrawMenu (ligne 766)
- Ligne 766 — 'def pbRedrawMenu(index,volume)  #pbRedrawItem(index,volume)'
- Ligne 767 — '@overlay2.clear'
- Ligne 768 — '## FLECHAS'
- Ligne 769 — '# Visible si la opción más arriba no es la primera'
- Ligne 770 — '@sprites["uparrow"].visible = (index-@menu_selecc > 0) ? true : false'
- Ligne 771 — '# Visible si la opción más abajo no es la última.'
- Ligne 772 — '@sprites["downarrow"].visible = ((index + (3-@menu_selecc)) < @stock.length-1) ? true : false'
- Ligne 773 — '@overlay2.clear'
- Ligne 774 — '@sprites["overlay1"].dispose if @sprites["overlay1"]'
- Ligne 775 — '@sprites["overlay1"] = BitmapSprite.new(Graphics.width,Graphics.height,@viewport)'
- Ligne 776 — '@overlay1 = @sprites["overlay1"].bitmap'
- Ligne 777 — 'pbSetSystemFont(@overlay1)'
- Ligne 778 — '# TEXTOS.'
- Ligne 779 — 'textpos = []'
- Ligne 780 — 'textpos.push(["LISTA DE RECETAS",Graphics.width/2,@h+6+6+4,2,BASEDARK,SHADOWDARK])'
- Ligne 781 — 'textpos.push(["Arriba/Abajo: Elegir receta",4,Graphics.height-32,0,BASELIGHT,SHADOWLIGHT],'
- Ligne 782 — '["C: Abrir receta",Graphics.width-4,Graphics.height-32,1,BASELIGHT,SHADOWLIGHT]'
- Ligne 783 — ')'
- Ligne 784 — '# Actualizamos las opciones del menú según cuál se ha seleccionado.'
- Ligne 785 — 'for i in 0...@tam_menu'
- Ligne 786 — 'item =  @stock[index - @menu_selecc + i][0]'
- Ligne 787 — 'if i == @menu_selecc'
- Ligne 788 — '@sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador_sel")'
- Ligne 789 — 'else'
- Ligne 790 — '@sprites["selecc#{i}"].setBitmap("Graphics/Pictures/Crafting/seleccionador")'
- Ligne 791 — 'end'
- Ligne 792 — '@sprites["item#{i}"].item = item'
- Ligne 793 — '@sprites["item#{i}"].x = 86'
- Ligne 794 — '@sprites["item#{i}"].y = 104+i*56'
- Ligne 795 — '# Escribimos el nombre de cada item.'
- Ligne 796 — 'textpos.push([@adapter.getName(item),126,90+i*56,0,BASEDARK,SHADOWDARK])'
- Ligne 797 — 'end'
- Ligne 798 — '# Dibujamos los textos.'
- Ligne 799 — 'pbDrawTextPositions(@overlay1,textpos)'
- Ligne 800 — '@switching = false'
- Ligne 801 — 'end'
- Ligne 802 — ''
- Ligne 803 — ''
- Ligne 804 — '# Actualiar los gráficos.'
### pbUpdate (ligne 805)
- Ligne 805 — 'def pbUpdate'
- Ligne 806 — 'pbUpdateSpriteHash(@sprites)'
- Ligne 807 — 'if @sprites["bg"] && MOVINGBACKGROUND'
- Ligne 808 — '@sprites["bg"].ox-=1'
- Ligne 809 — '@sprites["bg"].oy-=1'
- Ligne 810 — 'end'
- Ligne 811 — 'end'
- Ligne 812 — ''
- Ligne 813 — ''
- Ligne 814 — '# Fin de la escena.'
### pbEndScene (ligne 815)
- Ligne 815 — 'def pbEndScene'
- Ligne 816 — 'pbFadeOutAndHide(@sprites) { pbUpdate }'
- Ligne 817 — 'pbDisposeSpriteHash(@sprites)'
- Ligne 818 — '@viewport.dispose'
- Ligne 819 — 'end'
- Ligne 820 — 'end'

### Constantes d'objets associées

## Limites
- Keyword matches identify candidate script sections; they do not by themselves prove runtime behavior.
- Map event pages and common events are not decoded by this first pass.
- Recipe quantities, unlock conditions and effects require follow-up inspection of the identified code and event data.
