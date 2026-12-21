# Audit approfondi des ressources Pokémon

Date de vérification : 21 décembre 2026  
Branche examinée : `main`  
Commit examiné : `083edae619e89bd27f035a0986c31d061bdf9459`

## 1. Portée et méthode

Analyse de l'arborescence Git récursive du dépôt. Le scan a recensé **18 323 fichiers suivis** et l'arborescence n'était pas tronquée. Les chiffres ci-dessous sont des nombres de fichiers et de chemins ; ils ne prouvent pas à eux seuls que chaque image est visuellement correcte, animée, lisible en jeu ou correctement associée à une espèce.

## 2. Sprites de combat Showdown

- **6 296 GIF** dans `assets/pokemon/showdown/`.
- Répartition des chemins :
  - racine : 1476
  - `back/` : 1468
  - `back/shiny/` : 1468
  - `shiny/` : 1476
  - `female/` : 102
- Les noms de fichiers sont majoritairement des identifiants numériques, avec suffixes de formes (ex. `201-b.gif`, `211-hisui.gif`, `550-blue-striped.gif`, `666-archipelago.gif`, `869-...gif`).
- Cela confirme une organisation front/back et shiny par répertoires, ainsi que de nombreuses variantes de formes.
- **Limite :** le scan des noms ne démontre pas que chaque espèce possède les quatre combinaisons attendues (avant/arrière × normal/shiny). Il faut comparer les identifiants entre les répertoires et contrôler les fichiers manquants.

## 3. Sprites de boîte / PC PokéSprite

- **2 710 PNG** dans `assets/pokemon/box/pokesprite/`.
- La collection Gen 8 comporte un répertoire `regular/` et des variantes nommées explicitement : Méga, Alola, Galar, Hisui, formes femelles et autres formes.
- Exemples constatés : `abomasnow-mega.png`, `charizard-mega-x.png`, `arcanine-hisui.png`, `articuno-galar.png`, ainsi que des sous-répertoires `female/`.
- Présence confirmée d'éléments d'interface PokéSprite comme `mega.png` et `egg.png`.
- **Limite :** le total de 2 710 couvre les fichiers du dossier complet, pas 2 710 Pokémon distincts. La complétude exacte des variantes normales/shiny et de chaque forme n'est pas encore certifiée.

## 4. Pokémon d'overworld GameDataPacks

- **2 726 PNG** dans `assets/pokemon/overworld/`.
- La collection repérée est sous `gamedatapacks/gen9/scarlet-violet/characters/`.
- Les exemples montrent une convention de nommage numérique avec suffixe `s` pour des variantes shiny, et des variantes supplémentaires suffixées `_01`.
- **Limite :** la présence des fichiers n'établit pas que chaque sprite est une spritesheet complète, que toutes les directions/animations sont incluses, ni que les dimensions et le format conviennent directement au moteur prévu.

## 5. Cris Pokémon

- **1 351 OGG** dans `assets/audio/pokemon-cries/pokeapi/pokemon/latest/`.
- Identifiants numériques présents : **1 351**.
- Identifiants de base du Pokédex national 1 à 1 025 : **1 025/1 025 présents**.
- Identifiants de base manquants : **aucun**.
- **326 identifiants supplémentaires** au-delà de 1 025.
- Cette vérification porte sur les noms et la présence des fichiers, pas sur l'écoute, la qualité audio ou la correspondance sonore.

## 6. Conclusion provisoire

| Famille | Présence | Ce qui reste à valider |
|---|---:|---|
| Showdown combat | 6 296 GIF | Couverture croisée avant/arrière, shiny et formes |
| Overworld Gen 9 | 2 726 PNG | Espèces/formes, spritesheets, directions, dimensions |
| Boîte/PC PokéSprite | 2 710 PNG | Couverture exacte par espèce et variantes |
| Cris PokeAPI | 1 351 OGG | Écoute et mapping ; présence des 1 025 IDs de base confirmée |

## 7. Décision de classement

Aucun déplacement d'assets n'a été effectué. Les sources restent dans leurs dossiers actuels. Après validation des couvertures, les ressources seront classées dans `bibliotheque/01_POKEMON/` en conservant les variantes et animations avec leur famille d'origine. Les ressources audio restent dans `bibliotheque/07_AUDIO/`.

## 8. Prochaine vérification utile

Produire un contrôle de couverture par identifiant pour Showdown (front/back/shiny), overworld (normal/shiny) et box sprites (normal/shiny/formes), puis relever les dimensions des échantillons représentatifs et les éventuels fichiers manquants.

## 7. Contrôle comparatif par identifiants (scan du commit `915883eace15c04278eafb91b878cfb4737d11d9`)

Le scan récursif du commit examiné a recensé **18 326 fichiers suivis**, sans troncature de l'arborescence.

### Overworld Scarlet/Violet
- 2 726 fichiers PNG dans `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/`.
- Les noms permettent d'identifier **1 025 identifiants de Pokédex distincts** : 1 à 1 025, sans identifiant de base manquant.
- Le suffixe `s` est présent pour les **1 025 identifiants** en variante shiny.
- Conclusion limitée : couverture des identifiants de base et shiny confirmée par nommage. Cela ne certifie pas les animations, directions, dimensions, ni la présence de chaque forme régionale ou spéciale.

### Showdown — comparaison des quatre répertoires
- Racine (avant normal) : 1 476 GIF.
- `back/` : 1 468 GIF.
- `shiny/` : 1 476 GIF.
- `back/shiny/` : 1 468 GIF.
- `female/` : 102 GIF ; `back/female/` : 102 GIF ; les dossiers femelles shiny correspondants contiennent également 102 GIF.
- La comparaison des noms de fichiers montre 8 fichiers présents à la racine mais absents de `back/` : `10084.gif`, `10195.gif`, `10197.gif`, `10209.gif`, `10210.gif`, `10211.gif`, `10226.gif`, `10227.gif`.
- Les répertoires `shiny/` et la racine ont les mêmes noms de fichiers ; même constat entre `back/shiny/` et `back/`.
- Le contrôle strict des noms numériques 1–1025 trouve 1 011 identifiants et 14 absences : 990–995, 1006, 1008, 1010, 1017 et 1022–1025. Aucune correspondance par nom alternatif simple n'a été trouvée pour ces 14 numéros dans l'arborescence Showdown.
- **Interprétation prudente :** ce sont des absences de fichiers portant directement ces identifiants numériques, pas encore une preuve d'absence des espèces dans tous les formats ou sous des noms alternatifs. Les identifiants de formes et la convention de nommage Showdown doivent être rapprochés d'une table d'espèces avant de déclarer des manques définitifs.

### PokéSprite — sprites PC
- 2 710 PNG dans `assets/pokemon/box/pokesprite/gen8/`.
- Répartition : 1 332 dans `regular/`, 1 333 dans `shiny/`, 40 dans `female/`, plus 5 PNG au niveau supérieur.
- Les comptes de dossiers ne sont pas additionnables comme espèces uniques : les variantes se recoupent. La complétude espèce par espèce reste à établir à partir du manifeste PokéSprite et des noms de fichiers.

### Cris
- Les 1 351 fichiers OGG numérotés contiennent les 1 025 identifiants de base, sans absence.
- Le résultat vérifie les noms et la présence des fichiers, pas l'écoute ni l'intégrité acoustique.

## 8. Décision pour la bibliothèque
Aucun fichier n'a été déplacé. La couverture des identifiants overworld et des cris est confirmée au niveau des noms. Le point prioritaire restant est la validation Showdown (mapping des identifiants de formes et des 14 numéros absents) puis le manifeste PokéSprite. Ne pas recopier les ressources dans `bibliotheque/` avant d'avoir dédoublonné et validé les catégories.
