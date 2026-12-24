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

## Métadonnées nécessaires au fonctionnement Pokémon

- Les fiches JSON incluent maintenant, quand la source les fournit : croissance, expérience de base, rendement EV, taux de capture, amitié, ratio de genre, groupes d'œufs, pas d'éclosion, taille, poids, couleur, habitat, catégorie, entrée Pokédex et objets tenus.
- Les valeurs absentes restent explicitement nulles ou signalées comme partielles ; aucune valeur standard n'est injectée.

## Contrôles restant à effectuer

- Relier les identifiants de talents et capacités aux définitions exactes, puis inspecter les scripts/callbacks qui implémentent leurs effets.
- Confirmer quelles capacités personnalisées sont réellement signature (et non simplement rares ou exclusives dans le learnset).
- Mapper les compatibilités de CT vers les objets/numéros de CT et conserver les éventuelles CT personnalisées.
- Vérifier formes, évolutions, capacités initiales, apprentissages par reproduction/tuteur et éventuels mouvements de forme.
- Ne pas considérer ce dossier comme une intégration moteur : il s'agit de données de référence pour la bibliothèque.
