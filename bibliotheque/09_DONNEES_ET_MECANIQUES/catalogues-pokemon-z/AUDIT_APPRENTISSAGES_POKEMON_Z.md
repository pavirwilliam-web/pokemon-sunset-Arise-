# Audit des talents et apprentissages Pokémon — Pokémon Z v2.19.0

Audit des références entre les fiches Pokémon, les talents, les capacités et les CT. Les identifiants source sont conservés.

## Volumes
- pokemon_sections : **1018**
- unique_pokemon_keys : **1018**
- abilities : **256**
- moves : **731**
- tm_sections_raw : **119**
- unique_tm_moves : **114**
- learnset_entries : **{'level': 16201, 'egg': 3397, 'tutor': 0, 'machine': 0, 'tm': 26802}**
- pokemon_with_egg_moves : **389**
- pokemon_with_tutor_moves : **0**
- pokemon_with_machine_moves : **0**

## Contrôles

- duplicate_pokemon_keys : **0**
- missing_pokemon_keys : **0**
- unknown_ability_references : **0**
- unknown_level_up_moves : **0**
- unknown_egg_moves : **0**
- unknown_tutor_moves : **0**
- unknown_machine_moves : **0**
- unknown_tm_moves : **0**
- unknown_tm_species : **0**
- unassigned_abilities : **13**
- unreferenced_moves : **23**

## Détails des anomalies

## Identifiants Pokémon en double
- Aucun.

## Références de talents inconnues
- Aucun.

## Capacités de niveau inconnues
- Aucun.

## Capacités œuf inconnues
- Aucun.

## Capacités tuteur inconnues
- Aucun.

## Capacités machine inconnues
- Aucun.

## Capacités CT inconnues
- Aucun.

## Pokémon CT inconnus
- Aucun.

## Talents non attribués
- ALBINISMO
- BABAMAGICA
- CABEZAHIELO
- CUTECHARM
- FLOWERGIFT
- HARVEST
- INFLAMABLE
- MAGMAARMOR
- PIELDRAGONTINA
- PIELELECTRICA
- PIELMALDITA
- SOBRECARGA
- ZENMODE

## Capacités sans apprentissage référencé
- BANEFULBUNKER
- BLASTBURN
- BONEMERANG
- CEASELESSEDGE
- DRAGONASCENT
- FELLSTINGER
- FIREPLEDGE
- FREEZESHOCK
- FRENZYPLANT
- FROSTBREATH
- GRASSPLEDGE
- HYDROCANNON
- ICEBURN
- LIGHTOFRUIN
- LUZDECADENTE
- NATURALGIFT
- ORIGINPULSE
- RELICSONG
- STRUGGLE
- TELEPORT
- THOUSANDWAVES
- VCREATE
- WATERSHURIKEN

## Limites
- Audit based on the extracted PBS catalogs only; it does not interpret runtime scripts or binary data.
- The source catalog contains no populated TutorMoves or MachineMoves fields in the parsed Pokémon records; CT compatibility is audited separately from PBS/tm.txt.
- A move or ability not referenced by a Pokémon is flagged for review, not automatically considered invalid.
- Completeness against every official Pokémon game or every intended Sunset Arise species/form requires a separately approved target roster.
