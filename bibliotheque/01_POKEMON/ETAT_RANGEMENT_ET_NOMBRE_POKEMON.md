# État du rangement Pokémon — ressources candidates et disponibilité stricte

Date du contrôle : 2026-12-22  
Branche contrôlée : `main`

## Règle de disponibilité

Une espèce ne peut être déclarée disponible que si **toutes ses formes officielles retenues dans le projet** possèdent :
1. GIF de combat normal face avant ;
2. GIF de combat normal dos ;
3. GIF de combat shiny face avant ;
4. GIF de combat shiny dos ;
5. overworld normal avec toutes les directions ;
6. overworld shiny avec toutes les directions ;
7. sprite PC/équipe normal ;
8. cri Pokémon.

Le style des GIF de combat doit également être confirmé comme pixel art 5G (Noir/Blanc et Noir 2/Blanc 2), sans modèle 3D ni conversion d'un rendu 3D. La présence d'un fichier ne prouve pas sa conformité visuelle. Les formes régionales, Méga, Primo-Résurgence, Gigamax et autres formes officielles pertinentes doivent être vérifiées séparément. Une forme obligatoire incomplète invalide la disponibilité de l'espèce entière.

## Résultat exact du contrôle de chemins pour les formes de base

Les chemins ont été comparés dans l'arbre Git de `main` avec les identifiants PokéSprite Gen 8.

| Périmètre | 4 GIF de combat présents | Overworld normal + shiny | PC/équipe normal | Cri | Tous les fichiers présents |
|---|---:|---:|---:|---:|---:|
| National Dex 001–905 | 905/905 | 905/905 | 905/905 | 905/905 | **905/905** |
| National Dex 906–1025 | 106/120 | 120/120 | 0/120 | 120/120 | **0/120** |
| National Dex 001–1025 | 1 011/1 025 | 1 025/1 025 | 905/1 025 | 1 025/1 025 | **905/1 025** |

Les 14 espèces 906–1025 sans quadruplet GIF trouvé dans le dossier Showdown sont :
- 990 Iron Treads
- 991 Iron Bundle
- 992 Iron Hands
- 993 Iron Jugulis
- 994 Iron Moth
- 995 Iron Thorns
- 1006 Iron Valiant
- 1008 Miraidon
- 1010 Iron Leaves
- 1017 Ogerpon
- 1022 Iron Boulder
- 1023 Iron Crown
- 1024 Terapagos
- 1025 Pecharunt

Les 120 espèces 906–1025 n'ont pas de sprite PC/équipe normal correspondant dans le catalogue PokéSprite Gen 8 actuellement présent. Les 905 premières ont ce sprite.

## Nombre exact déclaré disponible dans le jeu

**0 espèce ne peut encore être certifiée disponible selon la règle stricte complète.**

Ce zéro signifie « aucune espèce entièrement certifiée par tous les contrôles exigés », et non « aucun fichier Pokémon dans le dépôt ».

- **905 espèces de base (001–905)** sont des candidates dont les huit familles de fichiers sont présentes par chemin. Elles ne sont pas encore certifiées : l'apparence 5G de chaque animation et l'exhaustivité de toutes leurs formes alternatives restent à vérifier.
- **120 espèces (906–1025)** sont incomplètes au niveau de la forme de base : elles manquent toutes le sprite PC/équipe normal ; 14 manquent aussi le quadruplet GIF de combat.
- **Formes alternatives :** pas encore d'audit exhaustif forme par forme ; aucune espèce ne doit être promue « disponible » avant cet audit.

## Emplacements de bibliothèque et sources existantes

Les dossiers de classement existent déjà sous `bibliotheque/01_POKEMON/` :
- `combat/face/`
- `combat/dos/`
- `combat/animations/`
- `overworld/`
- `pc_et_equipe/`
- `cris/`
- `formes_regionales/`
- `formes_alternatives/`
- `mega_evolution/`
- `formes_shiny/`

Les fichiers source sont actuellement conservés dans leurs emplacements techniques :
- GIF Showdown : `assets/pokemon/showdown/`
- overworld GameDataPacks : `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/`
- sprites PC PokéSprite : `assets/pokemon/box/pokesprite/gen8/regular/`
- cris : `assets/audio/pokemon-cries/pokeapi/pokemon/latest/`

**Décision de rangement :** ne pas dupliquer des centaines ou milliers de fichiers binaires entre `assets/` et `bibliotheque/`. Les dossiers de bibliothèque servent au classement validé et à l'indexation ; les sources binaires restent en un seul exemplaire dans `assets/` jusqu'à ce que l'on dispose d'un pipeline de bibliothèque validé. Les fichiers candidats ne doivent pas être présentés comme « disponibles ».

## Prochaine opération requise

1. Construire le catalogue exhaustif des formes officielles et leurs identifiants techniques.
2. Contrôler visuellement et par provenance chaque animation candidate contre le filtre 5G.
3. Comparer chaque forme aux overworlds normal/shiny, icône PC et cri correspondant.
4. Générer un manifeste par espèce et par forme, puis classer uniquement les espèces dont toutes les formes requises passent les huit critères.
5. Récupérer les manques depuis des sources compatibles et autorisées ; les ressources Re:Union DX peuvent être examinées comme candidates, sans importer de binaires avant vérification de leurs droits.
