# Menus et éléments communs — Interface Galar

Ressources sources :
- `assets/ui/galar/montmoguri/graphics/interface/swsh/`
- `assets/ui/galar/montmoguri/graphics/map_popup/`
- `assets/ui/galar/montmoguri/graphics/text_window/`

Éléments repérés : curseur, icônes de catégories et statuts, indicateurs de quantité, flèche de chargement, popup de carte et fenêtres de dialogue.

**À contrôler :** cohérence entre écrans, états de focus, contraste, animations éventuelles, tailles d'affichage et comportement sur navigateur/mobile. Les ressources PNG sont des sources graphiques, pas des écrans fonctionnels complets.


## Menu principal — contrôle de couverture

Référence de comparaison : [capture du menu Pokémon Épée/Bouclier — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SwSh_Menu.png) et [galerie officielle de presse Pokémon Sword / Shield](https://pokemon.gamespress.com/Pokemon-Sword-and-Pokemon-Shield/Focus/VG-Screenshots).

Le pack importé contient des éléments communs (curseur, icônes de catégories, cadre de quantité, flèches et icônes de statut) dans `assets/ui/galar/montmoguri/graphics/interface/swsh/`. L'inventaire actuel ne confirme toutefois pas la présence d'un écran complet de menu principal ni de toutes ses entrées et panneaux.

**À faire lors de l'intégration :** comparer la composition de la démo Montmoguri à la capture de référence, puis identifier les composants réellement fournis. Ne pas fabriquer un écran final à partir de la seule capture et ne pas supposer que chaque entrée de Sword/Shield doit exister dans Sunset Arise. Les fonctions affichées doivent correspondre aux systèmes documentés du projet.

**Statut :** référence identifiée ; composants communs inventoriés ; écran complet non confirmé et comparaison visuelle détaillée non effectuée.


## Inspection visuelle effective — éléments communs

Les cinq PNG suivants ont été récupérés depuis le dépôt, décodés et ouverts :

| Fichier | Dimensions | Observation vérifiée |
|---|---:|---|
| `category_icons.png` | 16 × 48 px | Petite bande verticale d'icônes de catégories ; ressource compacte, pas un menu complet. |
| `cursor.png` | 16 × 16 px | Petit curseur directionnel vert/noir. |
| `quantity_frame.png` | 64 × 64 px | Tuile/cadre carré orange ; à vérifier en assemblage avant de conclure à son rendu final. |
| `spinner_arrow.png` | 16 × 8 px | Petite flèche/chevron de réglage. |
| `status_icons.png` | 32 × 72 px | Bande verticale d'indicateurs de statut compacts. |

Ces dimensions et apparences confirment qu'il s'agit de petites ressources graphiques à assembler. Elles ne suffisent pas à reconstituer le menu principal complet. La planche et les autres éléments du pack doivent être confrontés à la démo avant de décider des améliorations.
