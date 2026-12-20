# Audit des effets secondaires des attaques Gen9

Date : 20 décembre 2026

## 1. Objet et périmètre

Audit statique des 685 attaques du catalogue central Gen9 de Pokémon Sunset Arise, construit depuis le snapshot Pokémon Showdown `fffbaec21d70695badea6bdf6b6c2d2747c56954`. L’objectif est d’identifier les effets secondaires déclarés, les effets sur le lanceur, les effets principaux distincts et les comportements codés par callbacks. Cette référence décrit le profil Gen9 choisi pour le projet, pas une preuve d’équivalence certifiée avec les cartouches.

Fichiers inspectés : `data/battle/gen9_battle_database.json`, `data/battle/gen9_behavior_source_map.json`, `data/moves.ts`, `data/abilities.ts`, `data/items.ts`, `sim/battle-actions.ts` et `sim/battle.ts` dans le snapshot épinglé.

## 2. Résultats quantitatifs

| Indicateur | Nombre |
|---|---:|
| Attaques du catalogue | 685 |
| Attaques avec au moins un effet secondaire sérialisé | 170 |
| Entrées d’effets secondaires individuelles | 174 |
| Attaques avec effet `self` déclaré | 34 |
| Attaques avec `selfBoost` | 2 |
| Attaques avec boosts directs `boosts` | 63 |
| Attaques avec statut principal `status` | 13 |
| Attaques avec volatile principal `volatileStatus` | 50 |
| Attaques avec condition de côté `sideCondition` | 12 |
| Attaques avec pseudo-météo `pseudoWeather` | 5 |
| Attaques avec météo `weather` | 5 |
| Attaques avec terrain `terrain` | 4 |
| Attaques avec changement forcé `forceSwitch` | 4 |
| Attaques ayant au moins un hook spécifique dans la source map | 284 |
| Références de hooks spécifiques à des attaques | 591 |
| Familles distinctes de hooks dans ces attaques | 79 |

Les champs `secondary` et `secondaries` ne doivent pas être additionnés : `secondary` est le premier effet de la liste `secondaries`. Contrôle effectué : 166 fiches possèdent les deux champs et concordent exactement sur le premier effet ; 4 fiches n’ont que `secondaries`. Aucune fiche du catalogue ne possède uniquement `secondary`.

### Nature des 174 effets secondaires

| Propriété d’effet | Nombre d’occurrences |
|---|---:|
| `status` | 61 |
| `volatileStatus` | 36 |
| `boosts` | 52 |
| `self` | 15 |

Une entrée peut combiner plusieurs propriétés ; les occurrences de ce tableau ne sont donc pas des catégories exclusives.

### Chances déclarées

| Chance | Nombre d’entrées |
|---:|---:|
| 10 % | 45 |
| 20 % | 19 |
| 30 % | 40 |
| 40 % | 3 |
| 50 % | 12 |
| 70 % | 1 |
| 100 % | 51 |

## 3. Catalogue exhaustif des attaques ayant des effets secondaires

Chaque ligne décrit les effets déclarés dans `secondaries`, dans l’ordre de la fiche source. Les probabilités s’appliquent à chaque effet séparément. Les identifiants techniques restent la référence stable ; les noms affichés ci-dessous sont ceux de la source anglaise.

| Attaque | Effets secondaires déclarés |
|---|---|
| Fire Punch (`firepunch`) | 10 % — statut : brûlure |
| Ice Punch (`icepunch`) | 10 % — statut : gel |
| Thunder Punch (`thunderpunch`) | 10 % — statut : paralysie |
| Stomp (`stomp`) | 30 % — volatile : apeurement |
| Headbutt (`headbutt`) | 30 % — volatile : apeurement |
| Body Slam (`bodyslam`) | 30 % — statut : paralysie |
| Poison Sting (`poisonsting`) | 30 % — statut : poison |
| Bite (`bite`) | 30 % — volatile : apeurement |
| Acid (`acid`) | 10 % — stats : Défense Spéciale -1 |
| Ember (`ember`) | 10 % — statut : brûlure |
| Flamethrower (`flamethrower`) | 10 % — statut : brûlure |
| Ice Beam (`icebeam`) | 10 % — statut : gel |
| Blizzard (`blizzard`) | 10 % — statut : gel |
| Psybeam (`psybeam`) | 10 % — volatile : confusion |
| Bubble Beam (`bubblebeam`) | 10 % — stats : Vitesse -1 |
| Aurora Beam (`aurorabeam`) | 10 % — stats : Attaque -1 |
| Thunder Shock (`thundershock`) | 10 % — statut : paralysie |
| Thunderbolt (`thunderbolt`) | 10 % — statut : paralysie |
| Thunder (`thunder`) | 30 % — statut : paralysie |
| Confusion (`confusion`) | 10 % — volatile : confusion |
| Psychic (`psychic`) | 10 % — stats : Défense Spéciale -1 |
| Lick (`lick`) | 30 % — statut : paralysie |
| Smog (`smog`) | 40 % — statut : poison |
| Sludge (`sludge`) | 30 % — statut : poison |
| Fire Blast (`fireblast`) | 10 % — statut : brûlure |
| Waterfall (`waterfall`) | 20 % — volatile : apeurement |
| Sky Attack (`skyattack`) | 30 % — volatile : apeurement |
| Rock Slide (`rockslide`) | 30 % — volatile : apeurement |
| Tri Attack (`triattack`) | 20 % — effet spécial (voir données source) |
| Flame Wheel (`flamewheel`) | 10 % — statut : brûlure |
| Snore (`snore`) | 30 % — volatile : apeurement |
| Powder Snow (`powdersnow`) | 10 % — statut : gel |
| Sludge Bomb (`sludgebomb`) | 30 % — statut : poison |
| Mud-Slap (`mudslap`) | 100 % — stats : Précision -1 |
| Zap Cannon (`zapcannon`) | 100 % — statut : paralysie |
| Icy Wind (`icywind`) | 100 % — stats : Vitesse -1 |
| Spark (`spark`) | 30 % — statut : paralysie |
| Steel Wing (`steelwing`) | 10 % — effet sur lanceur |
| Sacred Fire (`sacredfire`) | 50 % — statut : brûlure |
| Dynamic Punch (`dynamicpunch`) | 100 % — volatile : confusion |
| Dragon Breath (`dragonbreath`) | 30 % — statut : paralysie |
| Rapid Spin (`rapidspin`) | 100 % — effet sur lanceur |
| Iron Tail (`irontail`) | 30 % — stats : Défense -1 |
| Metal Claw (`metalclaw`) | 10 % — effet sur lanceur |
| Twister (`twister`) | 20 % — volatile : apeurement |
| Crunch (`crunch`) | 20 % — stats : Défense -1 |
| Ancient Power (`ancientpower`) | 10 % — effet sur lanceur |
| Shadow Ball (`shadowball`) | 20 % — stats : Défense Spéciale -1 |
| Rock Smash (`rocksmash`) | 50 % — stats : Défense -1 |
| Fake Out (`fakeout`) | 100 % — volatile : apeurement |
| Heat Wave (`heatwave`) | 10 % — statut : brûlure |
| Luster Purge (`lusterpurge`) | 50 % — stats : Défense Spéciale -1 |
| Mist Ball (`mistball`) | 50 % — stats : Attaque Spéciale -1 |
| Blaze Kick (`blazekick`) | 10 % — statut : brûlure |
| Poison Fang (`poisonfang`) | 50 % — statut : poison grave |
| Crush Claw (`crushclaw`) | 50 % — stats : Défense -1 |
| Meteor Mash (`meteormash`) | 20 % — effet sur lanceur |
| Astonish (`astonish`) | 30 % — volatile : apeurement |
| Rock Tomb (`rocktomb`) | 100 % — stats : Vitesse -1 |
| Extrasensory (`extrasensory`) | 10 % — volatile : apeurement |
| Muddy Water (`muddywater`) | 30 % — stats : Précision -1 |
| Bounce (`bounce`) | 30 % — statut : paralysie |
| Mud Shot (`mudshot`) | 100 % — stats : Vitesse -1 |
| Poison Tail (`poisontail`) | 10 % — statut : poison |
| Volt Tackle (`volttackle`) | 10 % — statut : paralysie |
| Water Pulse (`waterpulse`) | 20 % — volatile : confusion |
| Flare Blitz (`flareblitz`) | 10 % — statut : brûlure |
| Force Palm (`forcepalm`) | 30 % — statut : paralysie |
| Poison Jab (`poisonjab`) | 30 % — statut : poison |
| Dark Pulse (`darkpulse`) | 20 % — volatile : apeurement |
| Air Slash (`airslash`) | 30 % — volatile : apeurement |
| Bug Buzz (`bugbuzz`) | 10 % — stats : Défense Spéciale -1 |
| Dragon Rush (`dragonrush`) | 20 % — volatile : apeurement |
| Focus Blast (`focusblast`) | 10 % — stats : Défense Spéciale -1 |
| Energy Ball (`energyball`) | 10 % — stats : Défense Spéciale -1 |
| Earth Power (`earthpower`) | 10 % — stats : Défense Spéciale -1 |
| Thunder Fang (`thunderfang`) | 10 % — statut : paralysie<br>10 % — volatile : apeurement |
| Ice Fang (`icefang`) | 10 % — statut : gel<br>10 % — volatile : apeurement |
| Fire Fang (`firefang`) | 10 % — statut : brûlure<br>10 % — volatile : apeurement |
| Zen Headbutt (`zenheadbutt`) | 20 % — volatile : apeurement |
| Flash Cannon (`flashcannon`) | 10 % — stats : Défense Spéciale -1 |
| Discharge (`discharge`) | 30 % — statut : paralysie |
| Lava Plume (`lavaplume`) | 30 % — statut : brûlure |
| Cross Poison (`crosspoison`) | 10 % — statut : poison |
| Gunk Shot (`gunkshot`) | 30 % — statut : poison |
| Iron Head (`ironhead`) | 30 % — volatile : apeurement |
| Charge Beam (`chargebeam`) | 70 % — effet sur lanceur |
| Seed Flare (`seedflare`) | 40 % — stats : Défense Spéciale -2 |
| Sludge Wave (`sludgewave`) | 10 % — statut : poison |
| Flame Charge (`flamecharge`) | 100 % — effet sur lanceur |
| Low Sweep (`lowsweep`) | 100 % — stats : Vitesse -1 |
| Acid Spray (`acidspray`) | 100 % — stats : Défense Spéciale -2 |
| Scald (`scald`) | 30 % — statut : brûlure |
| Inferno (`inferno`) | 100 % — statut : brûlure |
| Struggle Bug (`strugglebug`) | 100 % — stats : Attaque Spéciale -1 |
| Bulldoze (`bulldoze`) | 100 % — stats : Vitesse -1 |
| Electroweb (`electroweb`) | 100 % — stats : Vitesse -1 |
| Razor Shell (`razorshell`) | 50 % — stats : Défense -1 |
| Night Daze (`nightdaze`) | 40 % — stats : Précision -1 |
| Hurricane (`hurricane`) | 30 % — volatile : confusion |
| Relic Song (`relicsong`) | 10 % — statut : sommeil |
| Glaciate (`glaciate`) | 100 % — stats : Vitesse -1 |
| Bolt Strike (`boltstrike`) | 20 % — statut : paralysie |
| Blue Flare (`blueflare`) | 20 % — statut : brûlure |
| Fiery Dance (`fierydance`) | 50 % — effet sur lanceur |
| Freeze Shock (`freezeshock`) | 30 % — statut : paralysie |
| Ice Burn (`iceburn`) | 30 % — statut : brûlure |
| Snarl (`snarl`) | 100 % — stats : Attaque Spéciale -1 |
| Icicle Crash (`iciclecrash`) | 30 % — volatile : apeurement |
| Freeze-Dry (`freezedry`) | 10 % — statut : gel |
| Play Rough (`playrough`) | 10 % — stats : Attaque -1 |
| Moonblast (`moonblast`) | 30 % — stats : Attaque Spéciale -1 |
| Diamond Storm (`diamondstorm`) | sans chance déclarée — effet spécial (voir données source) |
| Steam Eruption (`steameruption`) | 30 % — statut : brûlure |
| Mystical Fire (`mysticalfire`) | 100 % — stats : Attaque Spéciale -1 |
| Nuzzle (`nuzzle`) | 100 % — statut : paralysie |
| Spirit Shackle (`spiritshackle`) | 100 % — effet spécial (voir données source) |
| Sparkling Aria (`sparklingaria`) | 100 % — volatile : sparklingaria |
| Throat Chop (`throatchop`) | 100 % — effet spécial (voir données source) |
| Lunge (`lunge`) | 100 % — stats : Attaque -1 |
| Fire Lash (`firelash`) | 100 % — stats : Défense -1 |
| Trop Kick (`tropkick`) | 100 % — stats : Attaque -1 |
| Liquidation (`liquidation`) | 20 % — stats : Défense -1 |
| Zing Zap (`zingzap`) | 30 % — volatile : apeurement |
| Drum Beating (`drumbeating`) | 100 % — stats : Vitesse -1 |
| Pyro Ball (`pyroball`) | 10 % — statut : brûlure |
| Aura Wheel (`aurawheel`) | 100 % — effet sur lanceur |
| Breaking Swipe (`breakingswipe`) | 100 % — stats : Attaque -1 |
| Apple Acid (`appleacid`) | 100 % — stats : Défense Spéciale -1 |
| Grav Apple (`gravapple`) | 100 % — stats : Défense -1 |
| Spirit Break (`spiritbreak`) | 100 % — stats : Attaque Spéciale -1 |
| Strange Steam (`strangesteam`) | 20 % — volatile : confusion |
| Shell Side Arm (`shellsidearm`) | 20 % — statut : poison |
| Skitter Smack (`skittersmack`) | 100 % — stats : Attaque Spéciale -1 |
| Burning Jealousy (`burningjealousy`) | 100 % — effet spécial (voir données source) |
| Scorching Sands (`scorchingsands`) | 30 % — statut : brûlure |
| Freezing Glare (`freezingglare`) | 10 % — statut : gel |
| Fiery Wrath (`fierywrath`) | 20 % — volatile : apeurement |
| Thunderous Kick (`thunderouskick`) | 100 % — stats : Défense -1 |
| Eerie Spell (`eeriespell`) | 100 % — effet spécial (voir données source) |
| Dire Claw (`direclaw`) | 50 % — effet spécial (voir données source) |
| Psyshield Bash (`psyshieldbash`) | 100 % — effet sur lanceur |
| Stone Axe (`stoneaxe`) | sans chance déclarée — effet spécial (voir données source) |
| Springtide Storm (`springtidestorm`) | 30 % — stats : Attaque -1 |
| Mystical Power (`mysticalpower`) | 100 % — effet sur lanceur |
| Mountain Gale (`mountaingale`) | 30 % — volatile : apeurement |
| Barb Barrage (`barbbarrage`) | 50 % — statut : poison |
| Esper Wing (`esperwing`) | 100 % — effet sur lanceur |
| Bitter Malice (`bittermalice`) | 100 % — stats : Attaque -1 |
| Triple Arrows (`triplearrows`) | 50 % — stats : Défense -1<br>30 % — volatile : apeurement |
| Infernal Parade (`infernalparade`) | 30 % — statut : brûlure |
| Ceaseless Edge (`ceaselessedge`) | sans chance déclarée — effet spécial (voir données source) |
| Bleakwind Storm (`bleakwindstorm`) | 30 % — stats : Vitesse -1 |
| Wildbolt Storm (`wildboltstorm`) | 20 % — statut : paralysie |
| Sandsear Storm (`sandsearstorm`) | 20 % — statut : brûlure |
| Axe Kick (`axekick`) | 30 % — volatile : confusion |
| Lumina Crash (`luminacrash`) | 100 % — stats : Défense Spéciale -2 |
| Salt Cure (`saltcure`) | 100 % — volatile : saltcure |
| Mortal Spin (`mortalspin`) | 100 % — statut : poison |
| Torch Song (`torchsong`) | 100 % — effet sur lanceur |
| Aqua Step (`aquastep`) | 100 % — effet sur lanceur |
| Pounce (`pounce`) | 100 % — stats : Vitesse -1 |
| Trailblaze (`trailblaze`) | 100 % — effet sur lanceur |
| Chilling Water (`chillingwater`) | 100 % — stats : Attaque -1 |
| Matcha Gotcha (`matchagotcha`) | 20 % — statut : brûlure |
| Syrup Bomb (`syrupbomb`) | 100 % — volatile : syrupbomb |
| Alluring Voice (`alluringvoice`) | 100 % — effet spécial (voir données source) |
| Psychic Noise (`psychicnoise`) | 100 % — volatile : healblock |
| Upper Hand (`upperhand`) | 100 % — volatile : apeurement |
| Malignant Chain (`malignantchain`) | 50 % — statut : poison grave |

## 4. Effets principaux distincts des effets secondaires

Les effets suivants sont des propriétés de l’attaque elle-même et ne doivent pas être mélangés à une chance secondaire :

| Famille | Attaques |
|---|---:|
| Effet `self` | 34 |
| Boost `selfBoost` | 2 |
| Modifications directes `boosts` | 63 |
| Statut principal | 13 |
| Condition volatile principale | 50 |
| Condition de côté | 12 |
| Pseudo-météo / champ | 5 |
| Météo | 5 |
| Terrain | 4 |
| Changement forcé | 4 |

Les effets de lancement, de cible, de champ et de changement sont à traiter dans leur propre branche de résolution. Une attaque qui pose un terrain ou un écran n’est pas une attaque à effet secondaire simplement parce que son résultat intervient après la sélection.

## 5. Résolution des effets secondaires dans la source

Le chemin observé dans `sim/battle-actions.ts` distingue plusieurs étapes :

1. Le moteur valide la tentative, les cibles, l’immunité, la précision et la protection.
2. Il calcule et applique les dégâts de l’impact.
3. Il traite les effets `onHit` et autres effets propres à l’attaque.
4. Il traite les effets `self` prévus par la fiche.
5. Il appelle `secondaries()` pour chaque cible encore valide ; les effets passent d’abord par l’événement `ModifySecondaries`, puis chaque entrée reçoit son propre tirage aléatoire.
6. Les changements forcés et les événements après impact poursuivent ensuite la résolution.

Conséquences à préserver :
- un effet secondaire ne se déclenche que pour une cible qui a passé les étapes précédentes ;
- les effets multiples d’une même attaque ont des tirages distincts ;
- les attaques de zone traitent les cibles séparément ;
- un effet sur le lanceur (`self`) n’est pas un effet infligé à la cible ;
- les effets secondaires sont supprimés lorsque `suppressingSecondaries()` est actif ;
- l’état de l’attaque, du lanceur, de la cible et du coup doit rester disponible pour les événements qui suivent.

## 6. Interactions transversales confirmées

### Capacités

- **Sheer Force / Sans Limite** : si l’attaque possède des effets secondaires admissibles, la capacité retire de la fiche active `secondaries` et `self` (avec une exception dédiée pour `Clangorous Soulblaze`), marque l’attaque, puis augmente sa puissance. Les événements secondaires après l’attaque sont également supprimés via `suppressingSecondaries()`. Il faut reproduire ensemble le bonus de puissance et la suppression des effets concernés.
- **Serene Grace / Sérénité** : double les chances de chaque entrée de `secondaries` et, séparément, la chance d’un effet `self` lorsqu’une chance est définie. Cette modification se fait sur la fiche active de l’attaque.
- **Shield Dust / Écran Poudre** : `onModifySecondaries` filtre les effets pour ne conserver que ceux qui sont marqués `self` ; les effets dirigés contre la cible sont donc neutralisés.

### Objets

- **Covert Cloak / Cape Obscure** : applique le même filtrage des effets secondaires que Shield Dust, en préservant les effets `self`.
- **King’s Rock / Roche Royale** et **Razor Fang / Croc Rasoir** : chacun peut ajouter un effet secondaire d’apeurement à 10 % aux attaques non statut admissibles via `onModifyMove`, sauf si un effet d’apeurement existe déjà. Ce comportement est dynamique et n’est pas nécessairement écrit dans la fiche de base de chaque attaque.

### Événements après l’attaque

Les événements `AfterMoveSecondary`, `AfterMoveSecondarySelf` et leurs variantes permettent à des capacités et objets de réagir après l’impact, même si ces réactions ne sont pas des effets secondaires sérialisés dans la fiche d’attaque. Ils couvrent notamment des réactions d’objet, des capacités déclenchées après avoir été touché et des changements d’état. Ils doivent rester distincts des 174 entrées de `secondaries`.

## 7. Hooks spécifiques des attaques

La source map existante contient 284 attaques avec au moins un hook spécifique, soit 591 références réparties en 79 familles de hooks ; toutes les références présentes dans cette map sont marquées comme reliées à une occurrence source. Cela représente une correspondance textuelle, pas une validation sémantique exhaustive de chaque branche.

Les comportements spécifiques couvrent notamment : `onHit`, `onTry`, `onModifyMove`, `onPrepareHit`, `onTryHit`, `onAfterHit`, `onMoveFail`, `basePowerCallback`, `damageCallback`, `beforeTurnCallback`, `priorityChargeCallback`, `onHitField`, `onHitSide` et les hooks de conditions temporaires associés aux attaques.

Les 401 autres fiches sans hook spécifique dans cette source map ne sont pas pour autant garanties sans comportement spécial : elles peuvent utiliser les champs déclaratifs, des événements communs, les capacités/objets/conditions, ou des règles partagées du moteur.

## 8. Données et architecture à conserver

Pour chaque attaque, conserver au minimum :
- l’identifiant stable et les propriétés de base ;
- la liste ordonnée `secondaries[]`, avec chance et payload complet (`status`, `volatileStatus`, `boosts`, `self` et tout champ supplémentaire) ;
- les propriétés d’effet principal (`self`, `selfBoost`, `boosts`, `status`, `volatileStatus`, conditions de côté/champ/météo/terrain) ;
- les hooks spécifiques et leurs dépendances source ;
- la distinction entre effets déclarés statiquement et effets ajoutés/modifiés par capacités ou objets ;
- le contexte d’impact, la cible individuelle, le lanceur, les dégâts et les événements après impact.

Ne pas transformer la liste secondaire en simple champ texte ou en un unique statut. Le modèle doit accepter plusieurs effets, plusieurs cibles, effets sur soi, modifications de chances et suppressions dynamiques.

## 9. Limites et statut de vérification

- Audit statique du catalogue central complet : 685/685 fiches parcourues.
- Catalogue exhaustif généré pour les 170 attaques ayant 174 entrées secondaires.
- Interactions de suppression et d’ajout dynamique vérifiées par inspection ciblée des sources Showdown.
- Source map : 284/284 attaques qui déclarent des hooks spécifiques sont textuellement reliées à la source ; cette méthode n’analyse pas toutes les dépendances ni ne prouve le comportement en jeu.
- Pas de simulation exhaustive des 685 attaques, pas de test de probabilité statistique, pas de certification d’équivalence avec les cartouches.
- Aucun moteur de combat Sunset Arise n’a été programmé.

## 10. Sources internes

- `data/battle/gen9_battle_database.json`
- `data/battle/gen9_behavior_source_map.json`
- `third_party/pokemon-showdown/snapshot/data/moves.ts`
- `third_party/pokemon-showdown/snapshot/data/abilities.ts`
- `third_party/pokemon-showdown/snapshot/data/items.ts`
- `third_party/pokemon-showdown/snapshot/sim/battle-actions.ts`
- `third_party/pokemon-showdown/snapshot/sim/battle.ts`
- `docs/battle/GEN9_MOVE_RESOLUTION_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/GEN9_ABILITIES_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/GEN9_HELD_ITEMS_FUNCTIONAL_SPECIFICATION.md`
- `docs/battle/GEN9_CROSS_SYSTEM_INTERACTIONS_AUDIT.md`

Snapshot Showdown : `fffbaec21d70695badea6bdf6b6c2d2747c56954`.