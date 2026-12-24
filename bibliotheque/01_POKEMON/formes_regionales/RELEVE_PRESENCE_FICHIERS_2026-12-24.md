# Formes régionales — relevé de présence des fichiers

Date du relevé : 24 décembre 2026  
Branche : `main`

Ce relevé vérifie uniquement la présence de noms de fichiers dans les répertoires d'assets du dépôt. Il ne constitue ni une identification visuelle des suffixes, ni une validation de chaque forme, ni une intégration au moteur.

## Répertoires contrôlés

- Overworld : `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/`
- Combat face : `assets/pokemon/battle/static/gamedatapacks/gen9/pokefront/`
- Combat dos : `assets/pokemon/battle/static/gamedatapacks/gen9/pokeback/`
- Combat face shiny : `assets/pokemon/battle/static/gamedatapacks/gen9/pokefrontshiny/`
- Combat dos shiny : `assets/pokemon/battle/static/gamedatapacks/gen9/pokebackshiny/`

## Présence vérifiée dans les quatre dossiers de combat

Les identifiants ci-dessous ont des fichiers correspondants dans les quatre dossiers de combat (face, dos, face shiny, dos shiny) lors du relevé :

- Alola : 0019 Rattata, 0020 Rattatac, 0026 Raichu, 0027 Sabelette, 0028 Sablaireau, 0037 Goupix, 0038 Feunard, 0050 Taupiqueur, 0051 Triopikeur, 0052 Miaouss, 0053 Persian, 0074 Racaillou, 0075 Gravalanch, 0076 Grolem, 0088 Tadmorv, 0089 Grotadmorv, 0103 Noadkoko, 0105 Ossatueur.
- Galar : 0052 Miaouss, 0554 Darumarond, 0555 Darumacho, 0562 Tutafeh, 0618 Limonde.
- Hisui : 0100 Voltorbe, 0157 Typhlosion, 0211 Qwilfish, 0215 Farfuret, 0503 Clamiral, 0549 Fragilady, 0570 Zorua, 0571 Zoroark, 0628 Gueriaigle.
- Paldea : 0128 Tauros, 0194 Axoloto.

Les fichiers observés incluent des noms de base et, selon l'espèce, des variantes suffixées (`_01`, `_02`, `_03`, etc.). Ces suffixes ne sont pas attribués à une forme précise sans comparaison visuelle ou source de correspondance.

## Présence overworld vérifiée dans la réponse de répertoire disponible

Pour les espèces régionales dont les identifiants sont dans la portion consultée du répertoire (liste API limitée aux 1 000 premières entrées), des fichiers normaux et shiny ont été trouvés pour :

- Alola : 0019, 0020, 0026, 0027, 0028, 0037, 0038, 0050, 0051, 0052, 0053, 0074, 0075, 0076, 0088, 0089, 0103, 0105.
- Hisui : 0100, 0157, 0211, 0215.
- Paldea : 0128, 0194.

Les fichiers overworld de formes régionales dont l'identifiant se situe au-delà de cette portion n'ont pas été vérifiés dans ce relevé. Leur absence de cette liste ne signifie pas qu'ils sont absents du dépôt.

## À faire ensuite

1. Parcourir le reste du répertoire overworld par pages ou sous-ensembles pour couvrir les identifiants supérieurs.
2. Vérifier les sprites PC/box et les éventuels fichiers animés.
3. Rapprocher visuellement les suffixes des formes exactes.
4. Ne déclarer une forme complète qu'après présence et correspondance des ressources normal/shiny, face/dos, overworld, sprite PC et données de forme.

## Règles de séparation

- Pikachu officiel (Pokédex 0025) reste distinct de Pikachu Z, création originale de Pokémon Z avec une forme alternative de type Poison.
- Pikachu Z ne doit pas être ajouté à l'index des formes régionales officielles.
- Gigamax est exclu du projet.
- Les binaires restent dans leurs dossiers d'assets d'origine : aucun doublon n'est créé dans la bibliothèque.
