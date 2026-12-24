# Dossiers de jouabilité — 28 espèces personnalisées

- Pokémon Z : **17/17 fiches produites**
- Paradoxes Re:Union DX : **11/11 fiches produites**
- Gigamax : **exclu**

## Pokémon Z — couverture extraite

| Espèce | Types | Stats | Talents | Capacités niveau | CT compatibles |
|---|---|---:|---:|---:|---:|
| Cefireon | FLYING | oui | 2 | 16 | 21 |
| Maidible | STEEL/FAIRY | oui | 3 | 17 | 35 |
| Zippectre | GHOST | oui | 3 | 19 | 21 |
| Soundow | NORMAL/FAIRY | oui | 3 | 16 | 20 |
| Cherrilier | POISON/GRASS | oui | 2 | 20 | 25 |
| Royaleon | NORMAL | oui | 2 | 19 | 24 |
| Gourmaus | NORMAL/FAIRY | oui | 2 | 19 | 32 |
| Halcombate | FIGHTING/FLYING | oui | 3 | 19 | 40 |
| Serdupla | POISON/DRAGON | oui | 3 | 20 | 32 |
| Zanghoul | NORMAL/GHOST | oui | 3 | 19 | 37 |
| Freyjynx | PSYCHIC/ICE | oui | 2 | 20 | 37 |
| Fobeto | PSYCHIC/DARK | oui | 2 | 26 | 34 |
| Constellar | ROCK/PSYCHIC | oui | 1 | 24 | 42 |
| Luvourne | WATER/DARK | oui | 2 | 21 | 29 |
| Marolier | GROUND/STEEL | oui | 3 | 21 | 30 |
| Sudrasil | ROCK/GRASS | oui | 3 | 23 | 0 |
| Auretosk | ELECTRIC/GHOST | oui | 1 | 21 | 0 |

## Paradoxes Re:Union DX — champs extraits / à mapper

| Espèce | Types | Stats de base | Talents | Apprentissage | Particularités |
|---|---|---|---|---|---|
| Souffle Miracle | ['DRAGON', 'FAIRY'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |
| Danse Mirage | ['ICE', 'FIRE'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |
| Règne Croc | ['STEEL', 'FIRE'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |
| Faufile Dard | ['GROUND', 'POISON'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |
| Crête Véloce | ['FLYING', 'GROUND'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |
| Génome-de-fer | ['PSYCHIC', 'ELECTRIC'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |
| Forge-de-fer | ['STEEL', 'FIRE'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |
| Faux-de-fer | ['DARK', 'PSYCHIC'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |
| Plasma-de-fer | ['ELECTRIC', 'GHOST'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |
| Assaut-de-fer | ['STEEL', 'FIGHTING'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |
| Canon-de-fer | ['WATER', 'STEEL'] | extraites | 1 | données brutes conservées | EBDX: à vérifier |

## Contrôles restant à effectuer

- Relier les identifiants de talents et capacités aux définitions exactes, puis inspecter les scripts/callbacks qui implémentent leurs effets.
- Confirmer quelles capacités personnalisées sont réellement signature (et non simplement rares ou exclusives dans le learnset).
- Mapper les compatibilités de CT vers les objets/numéros de CT et conserver les éventuelles CT personnalisées.
- Vérifier formes, évolutions, capacités initiales, apprentissages par reproduction/tuteur et éventuels mouvements de forme.
- Ne pas considérer ce dossier comme une intégration moteur : il s'agit de données de référence pour la bibliothèque.

## Dossiers complémentaires

- [Audit des capacités personnalisées candidates, effets et talents](CUSTOM_SPECIES_SIGNATURE_MOVES_AUDIT.md) — 21 identifiants de capacités personnalisées candidates pour Pokémon Z, 7 talents personnalisés, et 11 capacités personnalisées candidates pour les Paradoxes Re:Union DX. Les effets source et codes de fonction sont conservés.
- [Compatibilité CT des 28 espèces](CUSTOM_SPECIES_TM_COMPATIBILITY.md) — correspondances détaillées entre CT et capacités pour chaque espèce, avec les identifiants exacts des objets CT.
- Les listes CT de Re:Union préservent les identifiants TM historiques et à trois chiffres lorsqu'ils existent ; leur activation dans la version du jeu d'origine reste à confirmer.

