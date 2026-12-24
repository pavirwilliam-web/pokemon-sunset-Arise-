# Métadonnées PNG — sprites des Pokémon personnalisés

Contrôle technique des en-têtes PNG et de l’intégrité des copies source/bibliothèque. Ce contrôle ne remplace pas l’inspection visuelle.

- Pokémon Z : **134/134** copies concordantes.
- ReUnion DX — Paradoxes confirmés : **72/72** copies concordantes.
- ReUnion DX — candidats Jubilee en attente : **17/17** copies concordantes.
- PNG invalides ou illisibles : **0**.

## Dimensions observées

### Pokemon Z

- 1152x96, 1200x100, 12690x141, 12736x64, 128x64, 1440x96, 1536x96, 1680x168, 1728x96, 2000x80, 2304x96, 256x256, 256x288, 256x384, 2880x80, 320x320, 3360x96, 3420x90, 3900x100, 4608x96, 5500x100, 5664x96, 576x96, 6000x120, 6048x96, 6363x101, 6528x96, 7680x96, 7784x139, 904x113, 9240x110, 9720x135

### Pokemon ReUnion DX

- 1152x96, 128x64, 1728x96, 256x256, 3456x192, 96x96

### ReUnion Jubilee review

- 1152x96, 128x64, 1296x48, 1728x96, 2016x96, 256x256, 384x384

## Points à vérifier visuellement

- Pokémon Z — Cherrilier et Gourmaus déclarent chacun deux formes PBS, mais une seule série de quatre battlers est indexée pour chaque espèce.
- Pokémon Z — Constellar possède un second ensemble numéroté `_1` pour ses quatre battlers et ses icônes ; son association à une forme ou variante doit être confirmée.
- Pokémon Z — Sudrasil ne possède que deux battlers normaux ; les vues shiny avant et arrière sont absentes.
- Pokémon Z — 31 fichiers Characters candidats sont présents et copiés pour les 17 espèces (17 normaux, 11 shiny, 2 variantes Constellar supplémentaires, avec un alias binaire Auretosk/1018). Six espèces n'ont pas de candidat shiny : Maidible, Zippectre, Soundow, Gourmaus, Marolier et Sudrasil. Aucune de ces feuilles n'est encore validée comme suiveur animé ; directions, cellules et frames restent à inspecter.
- ReUnion DX — Génome-de-fer et Assaut-de-fer n’ont que les battlers avant/arrière normaux ; leurs fichiers arrière font 96x96 au lieu des bandes 1728x96 observées sur les autres battlers.
- ReUnion DX — Règne Croc possède une face shiny de 3456x192, soit un canevas double par rapport aux bandes 1728x96 habituelles ; contrôler le découpage des frames.
- ReUnion DX — les 11 Paradoxes n’ont pas d’icône PC shiny ; Génome-de-fer et Assaut-de-fer n’ont pas non plus d’icône PC normale ni d’overworld.

## Limites

- Les dimensions sont extraites de l’en-tête PNG ; aucun jugement de qualité artistique n’est porté.
- Les feuilles overworld sont à distinguer des battlers et icônes ; leurs cellules/animations devront être examinées visuellement.
- Les fichiers manquants sont conservés comme manquants dans le registre ; aucune ressource n’est créée.
