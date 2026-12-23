# Audit interne des talents — Pokémon Z v2.19.0

> Contrôle des définitions et attributions PBS uniquement. Ce rapport ne confirme ni les effets runtime ni une conformité aux jeux Pokémon officiels.

## Volumes
- ability_definitions : **256**
- unique_ability_ids : **256**
- unique_ability_keys : **256**
- pokemon_sections : **1018**
- normal_ability_assignments : **1500**
- hidden_ability_assignments : **870**
- unique_normal_ability_keys : **227**
- unique_hidden_ability_keys : **174**
- unique_assigned_ability_keys : **243**
- unassigned_ability_definitions : **13**
- species_without_normal_ability : **0**
- same_ability_in_normal_and_hidden_fields : **13**
- unknown_ability_assignments : **0**

## Cohérence des références
- duplicate_ability_ids : **0**
- duplicate_ability_keys : **0**
- unknown_ability_assignments : **0**
- species_without_normal_ability : **0**

## Talents présents à la fois dans Abilities et HiddenAbility

| Pokémon | Talents normaux | Talent caché | Statut |
|---|---|---|---|
| SLOWBRO | OBLIVIOUS, REGENERATOR | REGENERATOR | REVIEW_REQUIRED |
| DITTO | IMPOSTER | IMPOSTER | REVIEW_REQUIRED |
| CACTURNE | WATERABSORB | WATERABSORB | REVIEW_REQUIRED |
| CORPHISH | HYPERCUTTER, ADAPTABILITY | ADAPTABILITY | REVIEW_REQUIRED |
| CRAWDAUNT | HYPERCUTTER, ADAPTABILITY | ADAPTABILITY | REVIEW_REQUIRED |
| BANETTE | CURSEDBODY, FRISK | CURSEDBODY | REVIEW_REQUIRED |
| LILLIPUP | RUNAWAY, PICKUP | RUNAWAY | REVIEW_REQUIRED |
| DARMANITAN | SHEERFORCE | SHEERFORCE | REVIEW_REQUIRED |
| ELGYEM | TELEPATHY, ANALYTIC | ANALYTIC | REVIEW_REQUIRED |
| BEHEEYEM | TELEPATHY, ANALYTIC | ANALYTIC | REVIEW_REQUIRED |
| MIENFOO | RECKLESS, REGENERATOR | RECKLESS | REVIEW_REQUIRED |
| MIENSHAO | RECKLESS, REGENERATOR | RECKLESS | REVIEW_REQUIRED |
| ARBOLIVA | GRASSYSURGE | GRASSYSURGE | REVIEW_REQUIRED |

## Définitions sans attribution dans pokemon.txt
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

## Limites
- This report describes the internal Pokémon Z PBS dataset only; it does not compare ability availability or effects with an official Pokémon game.
- Ability descriptions are copied from PBS/abilities.txt and are not proof of actual runtime behavior.
- The PBS assignment fields are checked for references and overlaps only; no gameplay behavior is inferred.
- Runtime scripts and plugins were not included in the imported source-data scope, so actual ability effects and conditions cannot be verified here.
- No source file under assets/pokemon-z/source-data/PBS/ is modified.
