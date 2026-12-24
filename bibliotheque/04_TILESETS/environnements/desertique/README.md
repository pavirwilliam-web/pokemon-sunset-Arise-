# Biome désertique — index des ressources candidates

**Biome retenu pour Pokémon Sunset Arise.** Les binaires restent dans leurs bibliothèques sources ; ce dossier les référence sans duplication.

## Candidat inspecté visuellement
- `assets/reunion-dx/library/Graphics/Tilesets/Pokemon-Tilesets-Egypt001.png` — éléments de pierre et d'architecture antique, statues, palmiers et végétation. Candidat adapté à une zone désertique/antique, mais ne constitue pas à lui seul un désert naturel complet.
- `assets/reunion-dx/library/Graphics/Tilesets/Pokemon-Tilesets-Egypt001 (1).png` — variante à comparer pour doublons et différences.

## Autotiles inspectés
- `assets/reunion-dx/library/Graphics/Autotiles/Sand.png` — sol de sable clair confirmé.
- `Brown cave sand.png` — sable brun de grotte, sous-environnement souterrain.
- `Sand shore.png` — transition sable/eau, à référencer côté côtier.

## Éléments manquants à rechercher
Dunes, cactus, oasis, rochers secs, sols craquelés, végétation xérophyte et effets de chaleur. Les palmiers du tileset égyptien sont des éléments arides/tropicaux, mais ne suffisent pas à confirmer une oasis.

## Statut
Le thème désertique/antique est représenté par un candidat visuel et du sable. Un ensemble de désert naturel complet reste à trouver.


## Autotiles égyptiens — vérification visuelle

Les trois ressources `PokemonEgyptAutoTile-1.png`, `PokemonEgyptAutoTile-2.png` et `PokemonEgyptAutoTile-3.png` ont été ouvertes :
- `-1` : encadrement/bloc architectural turquoise et brun ;
- `-2` : dallage ou mur de pierre brun, avec encadrement ;
- `-3` : dallage clair encadré.

**Classement corrigé :** architecture/décor antique égyptien, pas sol de sable ni preuve d'un désert naturel. Elles peuvent accompagner une ruine ou un site antique dans le biome désertique, mais restent des composants architecturaux. Le sable naturel est confirmé séparément par `Sand.png`.


## Réinspection visuelle agrandie — Egypt001

`Pokemon-Tilesets-Egypt001.png` a été ouvert en grand. Il contient clairement plusieurs palmiers (individuels et en groupe), des rochers/reliefs bruns, des structures et murs de pierre sableuse, une façade de bâtiment avec auvent rouge, ainsi qu'un mobilier/statue de style antique.

**Classement affiné :** les palmiers et les éléments de pierre sont des composants utilisables pour un secteur désertique/antique ou une oasis construite. Cela confirme la présence de palmiers dans la bibliothèque, mais pas leur appartenance à une jungle tropicale. Le fichier ne montre pas un système complet de dunes/sols désertiques ; `Sand.png` reste la preuve séparée du sol sableux. La variante `Egypt001 (1)` n'a pas été comparée pixel par pixel et ne doit pas être déclarée doublon.


## Réinspection ciblée de la végétation désertique — Egypt001

La vue agrandie de `assets/reunion-dx/library/Graphics/Tilesets/Pokemon-Tilesets-Egypt001.png` confirme plusieurs palmiers isolés et un groupe de palmiers, avec rochers/reliefs bruns et constructions en pierre sableuse. **Palmier confirmé pour le thème désertique/antique ou oasis construite.** Aucun cactus n'est visible sur cette planche. Ne pas la présenter comme une jungle tropicale ni comme un désert naturel complet : le sable est fourni séparément par `Sand.png`.

## Réserve complémentaire — désert Analog Studios fantasy_ v2.0 (CC0)

- Source : `assets/tilesets/environment/candidates/cc0/analog-studios-fantasy-v2/desert_/`.
- Licence/provenance : `PROVENANCE.md` du pack fantasy_ indique CC0 1.0 Universal (Kevin's Mom's House / Analog Studios), grille 16×16.
- `desert_.png` inspectée visuellement : sols sableux jaunes, bordures et éléments de raccord/relief ; le dossier contient aussi `desertPath_.png`, ressources, murs/clôtures, fontaine, ponts statiques et animés, ainsi que `quickSand_.png`.
- Les planches de transition comprennent désert-forêt et désert-marais. Elles constituent des raccords de palettes/environnements, pas une obligation de fusionner les biomes.
- Classement : kit désertique secondaire candidat, distinct des planches égyptiennes/antiques déjà inventoriées. Compatibilité avec la direction artistique du jeu à tester ; ne pas remplacer le désert principal sur la seule base de sa licence.

### Inspection complémentaire — ressources désertiques CC0

- `desert_ [resources].png` inspectée : petits objets de décor et ressources, dont quelques éléments végétaux stylisés de petite taille ; impossible d'affirmer qu'il s'agit de cactus précis sans agrandissement.
- `quickSand_.png` inspectée : série de motifs de sol sableux encadrés, candidat pour des cases de sable mouvant ou des transitions de terrain. Animation/comportement en jeu non vérifiés.
- Les planches de clôtures/murs, fontaine et ponts complètent la famille de construction, mais ne constituent pas des éléments désertiques naturels.
