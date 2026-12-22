# Audit interne des CT — Pokémon Z v2.19.0

> Inventaire PBS interne uniquement. Ce rapport ne constitue pas encore une comparaison avec les CT officielles d'un jeu précis.

## Volumes
- tm_items : **108**
- unique_tm_numbers : **108**
- move_definitions : **730**
- compatibility_sections_raw : **26811**
- unique_moves_with_compatibility : **114**
- pokemon_sections : **1018**
- unique_pokemon_keys : **1018**
- total_tm_compatibility_pairs : **26802**

## CT déclarées dans items.txt

| CT | Capacité | Type | Catégorie | Puissance | Précision | PP | Effet PBS | Pokémon compatibles PBS | Statut |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| TM01 | BLIZZARD | ICE | Special | 110 | 70 | 5 | 10 | 239 | PBS_INTERNAL_MATCH |
| TM02 | DRAGONCLAW | DRAGON | Physical | 80 | 100 | 15 | 0 | 79 | PBS_INTERNAL_MATCH |
| TM03 | PSYSHOCK | PSYCHIC | Special | 80 | 100 | 10 | 0 | 130 | PBS_INTERNAL_MATCH |
| TM04 | CALMMIND | PSYCHIC | Status | 0 | 0 | 20 | 0 | 193 | PBS_INTERNAL_MATCH |
| TM05 | VENOSHOCK | POISON | Special | 65 | 100 | 10 | 0 | 132 | PBS_INTERNAL_MATCH |
| TM06 | IRONHEAD | STEEL | Physical | 80 | 100 | 15 | 20 | 161 | PBS_INTERNAL_MATCH |
| TM07 | HAIL | ICE | Status | 0 | 0 | 10 | 0 | 164 | PBS_INTERNAL_MATCH |
| TM08 | BULKUP | FIGHTING | Status | 0 | 0 | 20 | 0 | 129 | PBS_INTERNAL_MATCH |
| TM09 | HIDROARIETE | WATER | Physical | 85 | 100 | 10 | 20 | 73 | PBS_INTERNAL_MATCH |
| TM10 | STEALTHROCK | ROCK | Status | 0 | 0 | 20 | 0 | 156 | PBS_INTERNAL_MATCH |
| TM11 | SUNNYDAY | FIRE | Status | 0 | 0 | 5 | 0 | 559 | PBS_INTERNAL_MATCH |
| TM12 | TAUNT | DARK | Status | 0 | 100 | 20 | 0 | 295 | PBS_INTERNAL_MATCH |
| TM13 | ICEBEAM | ICE | Special | 90 | 100 | 10 | 10 | 269 | PBS_INTERNAL_MATCH |
| TM14 | DREAMEATER | PSYCHIC | Special | 110 | 100 | 15 | 0 | 187 | PBS_INTERNAL_MATCH |
| TM15 | SURF | WATER | Special | 90 | 100 | 15 | 0 | 227 | PBS_INTERNAL_MATCH |
| TM16 | LIGHTSCREEN | PSYCHIC | Status | 0 | 0 | 30 | 0 | 257 | PBS_INTERNAL_MATCH |
| TM17 | PROTECT | NORMAL | Status | 0 | 0 | 10 | 0 | 955 | PBS_INTERNAL_MATCH |
| TM18 | RAINDANCE | WATER | Status | 0 | 0 | 5 | 0 | 568 | PBS_INTERNAL_MATCH |
| TM19 | ABRECAMINOS | GRASS | Physical | 50 | 100 | 20 | 100 | 254 | PBS_INTERNAL_MATCH |
| TM20 | SCALD | WATER | Special | 70 | 100 | 15 | 30 | 145 | PBS_INTERNAL_MATCH |
| TM21 | SIGNALBEAM | BUG | Special | 75 | 100 | 15 | 10 | 238 | PBS_INTERNAL_MATCH |
| TM22 | SOLARBEAM | GRASS | Special | 140 | 100 | 10 | 0 | 283 | PBS_INTERNAL_MATCH |
| TM23 | AIRCUTTER | FLYING | Special | 60 | 95 | 25 | 30 | 108 | PBS_INTERNAL_MATCH |
| TM24 | THUNDERBOLT | ELECTRIC | Special | 90 | 100 | 15 | 10 | 242 | PBS_INTERNAL_MATCH |
| TM25 | SEEDBOMB | GRASS | Physical | 80 | 100 | 15 | 0 | 146 | PBS_INTERNAL_MATCH |
| TM26 | EARTHQUAKE | GROUND | Physical | 100 | 100 | 10 | 0 | 294 | PBS_INTERNAL_MATCH |
| TM27 | RETURN | NORMAL | Physical | 1 | 100 | 20 | 0 | 965 | PBS_INTERNAL_MATCH |
| TM28 | FLY | FLYING | Physical | 90 | 100 | 15 | 0 | 119 | PBS_INTERNAL_MATCH |
| TM29 | PSYCHIC | PSYCHIC | Special | 90 | 100 | 10 | 10 | 211 | PBS_INTERNAL_MATCH |
| TM30 | SHADOWBALL | GHOST | Special | 80 | 100 | 15 | 20 | 321 | PBS_INTERNAL_MATCH |
| TM31 | BRICKBREAK | FIGHTING | Physical | 75 | 100 | 15 | 0 | 325 | PBS_INTERNAL_MATCH |
| TM32 | AQUATAIL | WATER | Physical | 90 | 90 | 10 | 0 | 210 | PBS_INTERNAL_MATCH |
| TM33 | REFLECT | PSYCHIC | Status | 0 | 0 | 20 | 0 | 186 | PBS_INTERNAL_MATCH |
| TM34 | POWERGEM | ROCK | Special | 80 | 100 | 20 | 0 | 35 | PBS_INTERNAL_MATCH |
| TM35 | LOWKICK | FIGHTING | Physical | 1 | 100 | 20 | 0 | 152 | PBS_INTERNAL_MATCH |
| TM36 | SLUDGEBOMB | POISON | Special | 90 | 100 | 10 | 30 | 167 | PBS_INTERNAL_MATCH |
| TM37 | SANDSTORM | ROCK | Status | 0 | 0 | 10 | 0 | 194 | PBS_INTERNAL_MATCH |
| TM38 | FIREBLAST | FIRE | Special | 110 | 85 | 5 | 10 | 181 | PBS_INTERNAL_MATCH |
| TM39 | ROCKTOMB | ROCK | Physical | 60 | 95 | 10 | 100 | 385 | PBS_INTERNAL_MATCH |
| TM40 | AERIALACE | FLYING | Physical | 60 | 0 | 20 | 0 | 340 | PBS_INTERNAL_MATCH |
| TM41 | FIREPUNCH | FIRE | Physical | 75 | 100 | 15 | 10 | 167 | PBS_INTERNAL_MATCH |
| TM42 | FACADE | NORMAL | Physical | 70 | 100 | 20 | 0 | 764 | PBS_INTERNAL_MATCH |
| TM43 | FLAMECHARGE | FIRE | Physical | 50 | 100 | 20 | 100 | 91 | PBS_INTERNAL_MATCH |
| TM44 | REST | PSYCHIC | Status | 0 | 0 | 10 | 0 | 944 | PBS_INTERNAL_MATCH |
| TM45 | MYSTICALFIRE | FIRE | Special | 75 | 100 | 10 | 100 | 60 | PBS_INTERNAL_MATCH |
| TM46 | THIEF | DARK | Physical | 60 | 100 | 10 | 0 | 397 | PBS_INTERNAL_MATCH |
| TM47 | HIDDENPOWER | NORMAL | Special | 70 | 100 | 15 | 0 | 955 | PBS_INTERNAL_MATCH |
| TM48 | THUNDERPUNCH | ELECTRIC | Physical | 75 | 100 | 15 | 10 | 201 | PBS_INTERNAL_MATCH |
| TM49 | ICEPUNCH | ICE | Physical | 75 | 100 | 15 | 10 | 186 | PBS_INTERNAL_MATCH |
| TM50 | ZENHEADBUTT | PSYCHIC | Physical | 90 | 90 | 15 | 20 | 231 | PBS_INTERNAL_MATCH |
| TM51 | WATERPULSE | WATER | Special | 60 | 100 | 20 | 20 | 240 | PBS_INTERNAL_MATCH |
| TM52 | FOCUSBLAST | FIGHTING | Special | 120 | 75 | 5 | 10 | 211 | PBS_INTERNAL_MATCH |
| TM53 | ENERGYBALL | GRASS | Special | 90 | 100 | 10 | 10 | 228 | PBS_INTERNAL_MATCH |
| TM54 | FALSESWIPE | NORMAL | Physical | 40 | 100 | 40 | 0 | 98 | PBS_INTERNAL_MATCH |
| TM55 | AGUAFRIA | WATER | Special | 50 | 100 | 15 | 100 | 154 | PBS_INTERNAL_MATCH |
| TM56 | IRONTAIL | STEEL | Physical | 110 | 85 | 15 | 30 | 297 | PBS_INTERNAL_MATCH |
| TM57 | CUT | NORMAL | Physical | 60 | 95 | 30 | 70 | 303 | PBS_INTERNAL_MATCH |
| TM58 | FLAMETHROWER | FIRE | Special | 90 | 100 | 15 | 10 | 204 | PBS_INTERNAL_MATCH |
| TM59 | INCINERATE | FIRE | Special | 60 | 100 | 15 | 0 | 185 | PBS_INTERNAL_MATCH |
| TM60 | STEELWING | STEEL | Physical | 70 | 100 | 15 | 30 | 99 | PBS_INTERNAL_MATCH |
| TM61 | WILLOWISP | FIRE | Status | 0 | 85 | 15 | 0 | 129 | PBS_INTERNAL_MATCH |
| TM62 | ACROBATICS | FLYING | Physical | 55 | 100 | 15 | 0 | 109 | PBS_INTERNAL_MATCH |
| TM63 | GIGADRAIN | GRASS | Special | 75 | 100 | 10 | 0 | 192 | PBS_INTERNAL_MATCH |
| TM64 | DRAGONPULSE | DRAGON | Special | 85 | 100 | 10 | 0 | 106 | PBS_INTERNAL_MATCH |
| TM65 | SHADOWCLAW | GHOST | Physical | 70 | 100 | 15 | 0 | 196 | PBS_INTERNAL_MATCH |
| TM66 | PAYBACK | DARK | Physical | 50 | 100 | 10 | 0 | 279 | PBS_INTERNAL_MATCH |
| TM67 | ALABIS | FLYING | Physical | 40 | 90 | 10 | 100 | 59 | PBS_INTERNAL_MATCH |
| TM68 | PLAYROUGH | FAIRY | Physical | 90 | 90 | 10 | 10 | 102 | PBS_INTERNAL_MATCH |
| TM69 | SHOCKWAVE | ELECTRIC | Special | 65 | 0 | 20 | 0 | 261 | PBS_INTERNAL_MATCH |
| TM70 | HYPERVOICE | NORMAL | Special | 90 | 100 | 10 | 0 | 143 | PBS_INTERNAL_MATCH |
| TM71 | STONEEDGE | ROCK | Physical | 100 | 80 | 5 | 0 | 208 | PBS_INTERNAL_MATCH |
| TM72 | VOLTSWITCH | ELECTRIC | Special | 70 | 100 | 20 | 0 | 66 | PBS_INTERNAL_MATCH |
| TM73 | THUNDERWAVE | ELECTRIC | Status | 0 | 90 | 20 | 0 | 218 | PBS_INTERNAL_MATCH |
| TM74 | GYROBALL | STEEL | Physical | 1 | 100 | 5 | 0 | 99 | PBS_INTERNAL_MATCH |
| TM75 | SWORDSDANCE | NORMAL | Status | 0 | 0 | 30 | 0 | 213 | PBS_INTERNAL_MATCH |
| TM76 | THUNDER | ELECTRIC | Special | 110 | 70 | 10 | 30 | 181 | PBS_INTERNAL_MATCH |
| TM77 | DAZZLINGGLEAM | FAIRY | Special | 80 | 100 | 10 | 0 | 153 | PBS_INTERNAL_MATCH |
| TM78 | BULLDOZE | GROUND | Physical | 60 | 100 | 20 | 100 | 335 | PBS_INTERNAL_MATCH |
| TM79 | NASTYPLOT | DARK | Status | 0 | 0 | 20 | 0 | 63 | PBS_INTERNAL_MATCH |
| TM80 | ROCKSLIDE | ROCK | Physical | 80 | 95 | 10 | 30 | 362 | PBS_INTERNAL_MATCH |
| TM81 | XSCISSOR | BUG | Physical | 80 | 100 | 15 | 20 | 114 | PBS_INTERNAL_MATCH |
| TM82 | MEGAHORN | BUG | Physical | 120 | 85 | 10 | 20 | 6 | PBS_INTERNAL_MATCH |
| TM83 | WORKUP | NORMAL | Status | 0 | 0 | 30 | 0 | 950 | PBS_INTERNAL_MATCH |
| TM84 | POISONJAB | POISON | Physical | 80 | 100 | 20 | 30 | 202 | PBS_INTERNAL_MATCH |
| TM85 | ICYWIND | ICE | Special | 55 | 95 | 15 | 100 | 183 | PBS_INTERNAL_MATCH |
| TM86 | GRASSKNOT | GRASS | Special | 1 | 100 | 20 | 0 | 282 | PBS_INTERNAL_MATCH |
| TM87 | DARKPULSE | DARK | Special | 80 | 100 | 15 | 20 | 179 | PBS_INTERNAL_MATCH |
| TM88 | EARTHPOWER | GROUND | Special | 90 | 100 | 10 | 10 | 147 | PBS_INTERNAL_MATCH |
| TM89 | UTURN | BUG | Physical | 70 | 100 | 20 | 0 | 193 | PBS_INTERNAL_MATCH |
| TM90 | SUBSTITUTE | NORMAL | Status | 0 | 0 | 10 | 0 | 897 | PBS_INTERNAL_MATCH |
| TM91 | FLASHCANNON | STEEL | Special | 80 | 100 | 10 | 10 | 94 | PBS_INTERNAL_MATCH |
| TM92 | HEATWAVE | FIRE | Special | 95 | 90 | 10 | 10 | 126 | PBS_INTERNAL_MATCH |
| TM93 | WILDCHARGE | ELECTRIC | Physical | 90 | 100 | 15 | 0 | 115 | PBS_INTERNAL_MATCH |
| TM94 | ROCKSMASH | FIGHTING | Physical | 50 | 100 | 15 | 50 | 517 | PBS_INTERNAL_MATCH |
| TM95 | PSICOCOLMILLO | PSYCHIC | Physical | 85 | 100 | 10 | 100 | 55 | PBS_INTERNAL_MATCH |
| TM96 | DRAINPUNCH | FIGHTING | Physical | 75 | 100 | 10 | 0 | 98 | PBS_INTERNAL_MATCH |
| TM97 | ARENASARDIENTES | GROUND | Special | 70 | 100 | 10 | 30 | 74 | PBS_INTERNAL_MATCH |
| TM98 | TOXICSPIKES | POISON | Status | 0 | 0 | 20 | 0 | 51 | PBS_INTERNAL_MATCH |
| TM99 | TRIPLEAXEL | ICE | Physical | 20 | 90 | 10 | 100 | 40 | PBS_INTERNAL_MATCH |
| TM100 | DRACOMETEOR | DRAGON | Special | 130 | 90 | 5 | 100 | 48 | PBS_INTERNAL_MATCH |
| TM101 | BRINCO | BUG | Physical | 50 | 100 | 20 | 100 | 136 | PBS_INTERNAL_MATCH |
| TM102 | VIRAJE | WATER | Physical | 70 | 100 | 20 | 100 | 72 | PBS_INTERNAL_MATCH |
| TM103 | PIRUETAHELADA | ICE | Physical | 80 | 100 | 15 | 0 | 46 | PBS_INTERNAL_MATCH |
| TM104 | SNARL | DARK | Special | 55 | 95 | 15 | 100 | 94 | PBS_INTERNAL_MATCH |
| TM105 | ROOST | FLYING | Status | 0 | 0 | 5 | 0 | 106 | PBS_INTERNAL_MATCH |
| TM106 | SUPERPOWER | FIGHTING | Physical | 120 | 100 | 5 | 0 | 154 | PBS_INTERNAL_MATCH |
| TM107 | TRICKROOM | PSYCHIC | Status | 0 | 0 | 5 | 0 | 109 | PBS_INTERNAL_MATCH |
| TM108 | STRENGTH | ROCK | Physical | 100 | 100 | 5 | 0 | 408 | PBS_INTERNAL_MATCH |

## Contrôles de cohérence
- duplicate_tm_numbers : **0**
- duplicate_move_ids : **0**
- duplicate_pokemon_keys : **0**
- duplicate_compatibility_sections : **0**
- tm_items_with_unknown_move : **0**
- compatibility_moves_without_tm_item : **6**
  - ATTRACT
  - BRINE
  - CHARGEBEAM
  - ECHOEDVOICE
  - FURYCUTTER
  - MIST
- tm_items_without_compatibility_section : **0**
- compatibility_unknown_move_keys : **0**
- compatibility_unknown_pokemon_keys : **0**

## Limites et interprétation
- This report describes the internal Pokémon Z PBS dataset only; it does not assert that its TM list matches any official game.
- TM numbers are read from PBS/items.txt item keys (TM01, TM02, etc.); tm.txt compatibility sections are keyed by move and do not themselves provide TM numbers.
- PBS compatibility is compared against PBS species keys, not against official compatibility for Scarlet/Violet or another game.
- Move descriptions are copied from PBS and are not treated as proof of actual move behavior.
- FunctionCode values are identifiers only; runtime scripts/plugins are not included in the imported source-data scope and no actual effects are inferred here.
- No source file under assets/pokemon-z/source-data/PBS/ is modified.
