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

## 17 espèces originales Pokémon Z
- Sections PBS trouvées : **17/17**
- Talents distincts attribués à ces espèces : **39**
- Références de talents sans définition : **0**
- 899 — Cefireon (CEFIREON) : LIGHTNINGROD ; caché : COMPOUNDEYES
- 900 — Maidible (MAIDIBLE) : HYPERCUTTER, INTIMIDATE ; caché : SHEERFORCE
- 901 — Zippectre (ZIPPECTRE) : PRANKSTER, FRISK ; caché : CURSEDBODY
- 902 — Soundow (SOUNDOW) : TRIAGE, REGENERATOR ; caché : NORMALIZE
- 996 — Cherrilier (CHERRILIER) : PEDANTE ; caché : BERSERK
- 997 — Royaleon (ROYALEON) : REALEZA ; caché : FURCOAT
- 998 — Gourmaus (GOURMAUS) : THICKFAT ; caché : GLUTTONY
- 1007 — Halcombate (HALCOMBATE) : AERILATE, LIMBER ; caché : MOLDBREAKER
- 1008 — Serdupla (SERDUPLA) : MERCILESS, PARENTALBOND ; caché : SHEDSKIN
- 1009 — Zanghoul (ZANGHOUL) : IMMUNITY, BRUTALIDAD ; caché : TOXICBOOST
- 1010 — Freyjynx (FREYJYNX) : VOZVALQUIRIA ; caché : DRYSKIN
- 1011 — Fobeto (FOBETO) : GRANPESADILLA ; caché : ESPANTO
- 1012 — Constellar (CONSTELLAR) : LEVITATE ; caché : —
- 1013 — Luvourne (LUVOURNE) : MULTISCALE ; caché : MARVELSCALE
- 1014 — Marolier (MAROLIER) : ROCKHEAD, BATTLEARMOR ; caché : SHEERFORCE
- 1015 — Sudrasil (SUDRASIL) : STURDY, RECKLESS ; caché : GRASSYSURGE
- 1018 — Auretosk (AURETOSK) : AURADORADA ; caché : —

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
