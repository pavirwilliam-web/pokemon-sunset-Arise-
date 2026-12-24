# Formes alternatives — premiers relevés de ressources

Mise à jour : 24 décembre 2026

Ce document ouvre le classement des formes alternatives dans la bibliothèque principale. Il référence les ressources déjà présentes dans `assets/` sans les dupliquer. Les suffixes numériques sont conservés tels quels tant que leur correspondance exacte avec une forme officielle n'a pas été confirmée.

## Pikachu — Pokédex 0025

Dossier overworld source :
`assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/`

Fichiers repérés :
- Base et sexe : `0025.png`, `0025f.png`
- Variantes supplémentaires : `0025_09.png` à `0025_14.png`
- Shiny : `0025s.png`, `0025s_02.png` à `0025s_15.png`
- Variantes féminines/shiny : `0025sf.png`, `0025sf_03.png` à `0025sf_08.png`

Les suffixes ne sont pas encore associés individuellement aux costumes/casquettes officiels. Ne pas renommer ni fusionner ces fichiers avant rapprochement avec la nomenclature du pack.

Ressources de combat statiques repérées dans :
`assets/pokemon/battle/static/gamedatapacks/gen9/`
- Face : `pokefront/0025*.png`, `pokefrontshiny/0025s*.png`
- Dos : `pokeback/0025*.png`, `pokebackshiny/0025s*.png`

Ressources PC Gen 9 : dossiers `assets/pokemon/box/gamedatapacks/gen9/regular/` et `shiny/`. Les variantes exactes doivent être rapprochées des formes avant classement définitif.

## Zygarde — Pokédex 0718

Overworld repéré :
- Normal : `0718.png`, `0718_01.png`
- Shiny : `0718s.png`, `0718s_01.png`

Combat statique repéré :
- Face : `pokefront/0718.png`, `0718_01.png`, `0718_02.png`, `0718_03.png`
- Dos : `pokeback/0718.png`, `0718_01.png`, `0718_02.png`
- Face shiny : `pokefrontshiny/0718s.png`, `0718s_01.png`, `0718s_02.png`, `0718s_03.png`
- Dos shiny : `pokebackshiny/0718s.png`, `0718s_01.png`, `0718s_02.png`, `0718s_03.png`

Le dépôt contient donc plusieurs variantes candidates pour Zygarde, mais le nommage seul ne suffit pas à affecter chaque fichier aux formes 10 %, 50 % et Forme Parfaite. Le cas `0718_03` est notamment à vérifier : il existe côté face avant sans homonyme normal côté dos ; les fichiers shiny correspondants sont présents, avec une égalité de SHA entre certaines entrées suffixées.

## Règles de classement

- Conserver les originaux dans `assets/` et référencer leur chemin canonique.
- Ne pas recopier les mêmes binaires dans plusieurs catégories.
- Une forme ne sera marquée « complète » qu'après correspondance forme/fichier pour combat face/dos normal et shiny, overworld normal/shiny, sprite PC et données de forme.
- Les formes Gigamax sont exclues du projet.
- Ce relevé est un point de départ de rangement, pas une validation visuelle ou moteur.


## Autres familles de formes alternatives — candidats repérés

Contrôle des noms de fichiers dans les dossiers de combat statique Gen 9. Pour chaque famille ci-dessous, les mêmes séries de noms ont été repérées dans les quatre vues :
- `pokefront/` (face normale)
- `pokeback/` (dos normal)
- `pokefrontshiny/` (face shiny)
- `pokebackshiny/` (dos shiny)

Les fichiers shiny portent le suffixe `s` après le numéro Pokédex et conservent les suffixes de variante. Les suffixes numériques restent des identifiants techniques : leur association précise à une forme ne doit pas être déduite du seul nom.

| Espèce | N° Pokédex | Fichiers normaux repérés par vue | Fichiers shiny repérés par vue |
|---|---:|---|---|
| Deoxys | 0386 | `0386.png`, `0386_01.png` à `0386_03.png` | `0386s.png`, `0386s_01.png` à `0386s_03.png` |
| Motisma | 0479 | `0479.png`, `0479_01.png` à `0479_05.png` | `0479s.png`, `0479_01s`* à `0479_05s`* |
| Giratina | 0487 | `0487.png`, `0487_01.png` | `0487s.png`, `0487_01s`* |
| Shaymin | 0492 | `0492.png`, `0492_01.png` | `0492s.png`, `0492_01s`* |
| Arceus | 0493 | `0493.png`, `0493_01.png` à `0493_17.png` | `0493s.png`, `0493_01s`* à `0493_17s`* |
| Kyurem | 0646 | `0646.png`, `0646_01.png` à `0646_04.png` | `0646s.png`, `0646s_01.png` à `0646s_04.png` |
| Keldeo | 0647 | `0647.png`, `0647_01.png` | `0647s.png`, `0647s_01.png` |
| Meloetta | 0648 | `0648.png`, `0648_01.png` | `0648s.png`, `0648s_01.png` |
| Genesect | 0649 | `0649.png`, `0649_01.png` à `0649_04.png` | `0649s.png`, `0649s_01.png` à `0649s_04.png` |

*Pour Motisma, Giratina, Shaymin et Arceus, les noms shiny réellement retournés par le dépôt suivent le motif du dossier `pokefrontshiny/` et `pokebackshiny/` ; les suffixes ci-dessus sont une notation de famille, pas une liste de chemins à utiliser telle quelle. Vérifier le nom exact avant toute référence individuelle.*

### Lecture prudente de ces résultats

- Les séries Deoxys, Motisma, Giratina, Shaymin, Arceus et 0646–0649 ont des candidats face/dos normaux et shiny dans les dossiers de combat.
- La présence de plusieurs fichiers ne prouve pas que chaque fichier correspond à une forme officielle distincte : certaines variantes peuvent être des poses, tailles ou variantes techniques du pack.
- Les ressources overworld et box de ces espèces ne sont pas encore établies par ce relevé. Ne pas les déclarer complètes.
- Les formes de Kyurem, Keldeo, Meloetta et Genesect sont incluses comme familles à rapprocher, sans interprétation des suffixes.
