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
