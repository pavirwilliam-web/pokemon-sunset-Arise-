# Formes régionales — index initial des ressources

Ce dossier recense les formes régionales et leurs ressources déjà présentes dans `assets/`. Les fichiers ne sont pas dupliqués : cet index sert de point d'entrée vers les originaux.

## Règle d'identification

Les suffixes numériques (`_01`, `_02`, etc.) sont des variantes de fichiers à rapprocher de leur forme exacte. Tant que la correspondance n'a pas été vérifiée, ne pas attribuer arbitrairement un suffixe à Alola, Galar, Hisui ou Paldea.

Les fichiers de Pikachu officiel (Pokédex 0025) ne doivent jamais être confondus avec **Pikachu Z**, création de Pokémon Z dotée d'une forme alternative de type Poison. Pikachu Z reste dans la documentation des créations originales ; il ne fait pas partie de cet index des formes régionales officielles.

## Sources d'assets

- Overworld : `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/`
- Combat face : `assets/pokemon/battle/static/gamedatapacks/gen9/pokefront/`
- Combat dos : `assets/pokemon/battle/static/gamedatapacks/gen9/pokeback/`
- Combat face shiny : `assets/pokemon/battle/static/gamedatapacks/gen9/pokefrontshiny/`
- Combat dos shiny : `assets/pokemon/battle/static/gamedatapacks/gen9/pokebackshiny/`

## Candidats repérés dans les ressources de combat et/ou overworld

Les numéros ci-dessous sont des numéros de Pokédex national. Ils indiquent des espèces possédant une ou plusieurs formes régionales officielles ; ils ne certifient pas à eux seuls que chaque forme est complète.

### Alola
- 0019 Rattata, 0020 Rattatac
- 0026 Raichu
- 0027 Sabelette, 0028 Sablaireau
- 0037 Goupix, 0038 Feunard
- 0050 Taupiqueur, 0051 Triopikeur
- 0052 Miaouss, 0053 Persian
- 0074 Racaillou, 0075 Gravalanch, 0076 Grolem
- 0088 Tadmorv, 0089 Grotadmorv
- 0103 Noadkoko, 0105 Ossatueur

### Galar
- 0052 Miaouss
- 0199 Roigada
- 0554 Darumarond, 0555 Darumacho
- 0562 Tutafeh
- 0618 Limonde

### Hisui
- 0058 Caninos
- 0100 Voltorbe
- 0157 Typhlosion
- 0211 Qwilfish
- 0215 Farfuret
- 0503 Clamiral
- 0549 Fragilady
- 0570 Zorua, 0571 Zoroark
- 0628 Gueriaigle

### Paldea
- 0128 Tauros
- 0194 Axoloto

## État de couverture observé

- Overworld : variantes normales et shiny repérées pour les candidats listés dans le relevé initial, avec suffixes à rapprocher.
- Combat statique : pour les candidats listés, des fichiers sont présents dans les quatre dossiers face/dos et normal/shiny. Certains ont plusieurs suffixes ; leur attribution exacte reste à confirmer.
- Cette présence de fichiers ne garantit pas encore que chaque forme dispose de toutes les vues, variantes shiny, sprites PC ou données de forme nécessaires.
- Les formes régionales d'espèces dont les fichiers n'ont pas encore été vérifiés individuellement restent à rechercher dans les ressources complètes.

## Règles de classement

1. Conserver les binaires dans leurs dossiers d'assets d'origine ; ne pas les recopier ici.
2. Ne déclarer une forme comme complète qu'après rapprochement des fichiers normal/shiny, face/dos, overworld, sprite PC et données de forme.
3. Garder les suffixes non identifiés comme « à rapprocher ».
4. Gigamax est exclu du projet.
5. Les créations originales (dont Pikachu Z) restent séparées des formes régionales officielles.

## Prochaine étape

Poursuivre le rapprochement des suffixes et vérifier les espèces régionales restantes dans les répertoires d'assets, sans lancer d'intégration moteur.


## Relevé de présence daté

- [Relevé de présence des fichiers — 24 décembre 2026](RELEVE_PRESENCE_FICHIERS_2026-12-24.md) : vérification des noms présents dans les quatre dossiers de combat et dans la portion consultée du dossier overworld. Les limites de pagination et les suffixes non identifiés y sont explicitement signalés.

## Espèces régionales officielles à couvrir

Cette liste sert de contrôle de couverture du Pokédex régional. Elle ne signifie pas que les ressources de chaque forme ont déjà été trouvées ou validées.

### Alola
- 0019 Rattata, 0020 Rattatac, 0026 Raichu, 0027 Sabelette, 0028 Sablaireau, 0037 Goupix, 0038 Feunard.
- 0050 Taupiqueur, 0051 Triopikeur, 0052 Miaouss, 0053 Persian, 0074 Racaillou, 0075 Gravalanch, 0076 Grolem.
- 0088 Tadmorv, 0089 Grotadmorv, 0103 Noadkoko, 0105 Ossatueur.

### Galar
- 0052 Miaouss, 0077 Ponyta, 0078 Galopa, 0079 Ramoloss, 0080 Flagadoss, 0083 Canarticho.
- 0110 Smogogo, 0122 M. Mime, 0144 Artikodin, 0145 Électhor, 0146 Sulfura, 0199 Roigada.
- 0222 Corayon, 0263 Zigzaton, 0264 Linéon, 0554 Darumarond, 0555 Darumacho, 0562 Tutafeh, 0618 Limonde.

### Hisui
- 0058 Caninos, 0059 Arcanin, 0100 Voltorbe, 0101 Électrode, 0157 Typhlosion.
- 0211 Qwilfish, 0215 Farfuret, 0503 Clamiral, 0549 Fragilady, 0550 Bargantua (forme à rayures blanches), 0570 Zorua, 0571 Zoroark.
- 0628 Gueriaigle, 0705 Colimucus, 0706 Muplodocus, 0713 Séracrawl, 0724 Archéduc.

### Paldea
- 0128 Tauros (formes de Paldea), 0194 Axoloto (forme de Paldea).

## État de la suite du classement

- Les identifiants déjà confirmés dans les quatre répertoires de combat restent ceux du relevé daté ci-dessus.
- Les autres espèces de cette liste sont conservées comme cibles de recherche ; aucune présence de fichier ni complétude ne leur est attribuée sans vérification des répertoires.
- Les évolutions régionales exclusives (par exemple les espèces qui n'ont pas de forme régionale d'un Pokémon préexistant) seront classées dans la bibliothèque principale des espèces, avec leur lien d'évolution, et non artificiellement comme une forme alternative d'un numéro national existant.
