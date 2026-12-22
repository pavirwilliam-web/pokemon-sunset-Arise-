# PC et stockage — Interface Galar

Ressources sources : `assets/ui/galar/montmoguri/graphics/pokemon_storage/swsh/` (56 fichiers : 31 PNG, 24 BIN et 1 PAL, dont les fonds de boîtes par type).

Éléments repérés : grille de stockage, curseur, titre de boîte, icônes de sexe et shiny, marques, panneau d'informations et fonds de boîtes.

Les sprites PC normaux et shiny des Pokémon restent dans `assets/pokemon/box/` et ne sont pas dupliqués dans l'interface.

**À contrôler :** grille, navigation entre boîtes, déplacement/tri, taille des cases, fonds, contraste, interactions tactiles et adaptation du système de palettes. Les BIN/PAL sont des données de l'environnement GBA d'origine.


## Comparaison avec les références Sword/Shield — contrôle structurel

### Références visuelles

- [Capture officielle de la boîte PC — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:Boxes_SwSh.png) : écran de stockage en 1 280 × 720.
- [Galerie des captures Sword/Shield — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/Category:Pok%C3%A9mon_Sword_and_Shield_screenshots) : inventaire des captures de jeu disponibles.
- [Analyse illustrée de l'interface des boîtes Galar — Nose Club](https://www.noseclub.bluwiikoon.art/swshboxes.shtml) : montre une boîte Galar et décrit son choix de couleurs thématiques.
- [Explication de l'accès aux boîtes et de leur organisation — GamingScan](https://www.gamingscan.com/pokemon-sword-shield-beginners-guide/) : décrit les boîtes de 30 emplacements, accessibles depuis le menu de l'équipe.

### Comparaison des ressources existantes

| Élément attendu dans le PC | Ressources Montmoguri recensées | Contrôle / amélioration |
|---|---|---|
| Grille des Pokémon | `tiles.png` | Vérifier l'assemblage de la grille et l'espacement des cases ; conserver les sprites PC depuis la bibliothèque Pokémon centrale. |
| Titre et navigation des boîtes | `box_title_frame.png`, `box_title_arrow.png` | Vérifier lisibilité du nom de boîte, navigation précédente/suivante et état sélectionné. |
| Curseur et sélection | `cursor.png`, `choose_box_grid_hover.png` | Prévoir une sélection visible et des zones tactiles plus grandes que les pixels du curseur. |
| Informations Pokémon | `mon_info.png`, `stat_labels.png` | Contrôler la hiérarchie nom/niveau/genre/infos et la lisibilité des valeurs. |
| Icônes | `gender_icons.png`, `shiny_icon.png` | Garder les indicateurs discrets mais reconnaissables ; vérifier leur contraste sur chaque fond. |
| Marquages et actions | `markings_menu.png`, `message_window.png` | Prévoir les retours d'action, les confirmations et les états de marquage sans surcharger la boîte. |
| Fonds | 20 PNG du sous-dossier `wallpapers/` | Comparer les fonds par type à la capture Galar ; contrôler que les Pokémon restent très lisibles au premier plan. |

### Conclusions et décisions provisoires

- La capture officielle confirme la logique d'une boîte organisée en cases, avec le groupe actif et les informations du Pokémon dans l'écran de stockage. Le pack Montmoguri contient plusieurs composants correspondant à ces besoins.
- Sword/Shield utilise des fonds sobres et des couleurs associées aux types pour les boîtes. Les wallpapers Montmoguri recensés peuvent être comparés à cette approche, mais leur apparence n'a pas encore été vérifiée fichier par fichier.
- Les fonds Stellar et les fonds associés aux types sont uniquement des candidats décoratifs ; ils ne doivent pas activer une mécanique de combat ou une règle de type.
- Le déplacement, dépôt, retrait, échange, tri, recherche et marquage sont des fonctions à programmer ; les PNG ne les fournissent pas.
- Le modèle officiel est une référence de composition, pas une obligation de reproduire exactement toutes ses commandes. L'interface doit rester cohérente avec Montmoguri et utilisable au tactile.

**Limite de ce contrôle :** comparaison structurelle à partir des noms et chemins déjà inventoriés et des pages de référence. Les PNG du PC et des wallpapers n'ont toujours pas été ouverts visuellement dans cette étape. Aucun pixel, dimension, transparence ou découpage n'est déclaré validé.


## Inspection visuelle ciblée — PC

PNG récupéré depuis le dépôt et ouvert : `box_title_frame.png` (**32 × 80 px**, palette indexée). L'image montre un fragment de cadre très étroit avec un liseré vert et une zone claire ; ce n'est pas, à lui seul, un bandeau de titre complet ni un écran de boîte. Il faut l'assembler avec les autres éléments de la planche et vérifier son rôle dans la démo Montmoguri.

**Limite :** cette inspection porte sur un seul composant du PC. La planche `tiles.png`, les autres cadres, curseurs, icônes et wallpapers restent à inspecter visuellement. Le PC complet n'est donc pas validé.


## Inspection visuelle supplémentaire — planche PC

PNG récupéré depuis le dépôt et ouvert : `pokemon_storage/swsh/tiles.png` (**128 × 48 px**). La planche contient une bande horizontale de fragments graphiques/tuiles de l'interface Galar. Elle ne montre pas une boîte PC complète et ne permet pas, seule, de confirmer l'assemblage de la grille, du titre et du panneau d'informations.

**Bilan PC actualisé :** deux PNG ont maintenant été ouverts directement depuis le dépôt (`box_title_frame.png` et `tiles.png)). La planche principale est visuellement inspectée, mais son découpage et son rôle détaillé restent à établir à partir de la démonstration Montmoguri. Les autres PNG et les 20 wallpapers restent à inspecter individuellement. Aucune validation de l'écran PC complet ni de sa compatibilité web/Android n'est prononcée.
