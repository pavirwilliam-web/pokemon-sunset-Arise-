# Pokémon Z — revue visuelle des sprites Characters

## Portée et méthode

Les **31 PNG** du dossier `Graphics/Characters` ont été ouverts et examinés visuellement, en complément du contrôle technique déjà réalisé : signature PNG valide, canal alpha présent et SHA de la copie bibliothèque identique à la source pour les 31 fichiers.

Les feuilles montrent une organisation visuelle en **4 colonnes × 4 rangées** (quatre poses/directions apparentes, avec quatre cellules horizontales par rangée). C'est un candidat de spritesheet personnage cohérent avec une feuille 4×4, mais le sens exact des rangées, la cadence et la compatibilité avec le lecteur d'overworld de Sunset Arise restent à tester dans le moteur. La revue visuelle n'est pas une validation en jeu.

## Couverture par espèce

| ID | Espèce | Feuille | Cellule estimée* | Normal | Shiny | Observation |
|---:|---|---:|---:|:---:|:---:|---|
| 899 | Cefireon | 256×256 | 64×64 | oui | oui | Feuille 4×4 lisible |
| 900 | Maidible | 256×256 | 64×64 | oui | non | Feuille 4×4 lisible |
| 901 | Zippectre | 256×256 | 64×64 | oui | non | Feuille 4×4 lisible |
| 902 | Soundow | 256×256 | 64×64 | oui | non | Feuille 4×4 lisible |
| 996 | Cherrilier | 256×256 | 64×64 | oui | oui | Feuille 4×4 lisible |
| 997 | Royaleon | 256×256 | 64×64 | oui | oui | Feuille 4×4 lisible |
| 998 | Gourmaus | 256×288 | 64×72 | oui | non | Cellules plus hautes ; découpage à paramétrer |
| 1007 | Halcombate | 256×256 | 64×64 | oui | oui | Feuille 4×4 lisible |
| 1008 | Serdupla | 256×256 | 64×64 | oui | oui | Feuille 4×4 lisible |
| 1009 | Zanghoul | 256×256 | 64×64 | oui | oui | Feuille 4×4 lisible |
| 1010 | Freyjynx | 256×256 | 64×64 | oui | oui | Feuille 4×4 lisible |
| 1011 | Fobeto | 320×320 | 80×80 | oui | oui | Cellules plus grandes ; découpage à paramétrer |
| 1012 | Constellar | 256×384 | 64×96 | oui | oui | Deuxième paire de variante `_1` |
| 1013 | Luvourne | 256×256 | 64×64 | oui | oui | Anomalies de blocs rouges/noirs visibles |
| 1014 | Marolier | 256×384 | 64×96 | oui | non | Cellules plus hautes ; découpage à paramétrer |
| 1015 | Sudrasil | 256×256 | 64×64 | oui | non | Feuille 4×4 lisible |
| 1018 | Auretosk | 256×384 | 64×96 | oui | oui | `auretosk.png` est un alias de `1018.png` |

*Dimensions estimées en supposant une grille de 4 colonnes × 4 rangées, conformément à la structure observée à l'écran. À confirmer avec les conventions de lecture du moteur.

## Anomalies et points à confirmer

### Constellar — deux ensembles visuels

- `1012.png` et `1012s.png` forment la paire de base, avec une palette rose/violette.
- `1012_1.png` et `1012s_1.png` forment une seconde paire, avec une palette bleu/doré.
- Les quatre fichiers sont visuellement cohérents en paires normal/shiny, mais le PBS ne déclare pas de `FormNames` pour Constellar. Impossible d'attribuer la seconde paire à une forme précise sans autre référence.

### Luvourne — blocs de couleur

`1013.png` et `1013s.png` montrent des blocs rouges et noirs autour de plusieurs cellules, contrairement aux autres feuilles examinées. Ils sont conservés tels quels, mais doivent être contrôlés sur fond transparent et dans le moteur avant validation. Ne pas les nettoyer automatiquement ni supposer qu'il s'agit d'un simple fond transparent.

### Dimensions hétérogènes

Les feuilles ne partagent pas toutes la même hauteur ni la même taille de cellule. Un import uniforme en supposant 64×64 pixels par cellule serait incorrect pour Gourmaus, Fobeto, Constellar, Marolier et Auretosk. Le moteur devra lire les dimensions réelles ou utiliser des métadonnées par feuille.

## Bilan de validation

- **31/31** fichiers ouverts et examinés visuellement.
- **31/31** PNG techniquement valides avec canal alpha.
- **31/31** copies bibliothèque concordantes par SHA.
- **17/17** espèces ont une feuille normale candidate.
- **11/17** espèces ont une feuille shiny candidate.
- **0/17** feuilles déclarées comme suiveur jouable validé dans Sunset Arise : le mapping des directions, la cadence, les dimensions de cellule et les comportements de déplacement ne sont pas encore testés en jeu.

Les feuilles sont donc des **candidats visuels solides**, pas encore des ressources overworld intégrées et validées.
