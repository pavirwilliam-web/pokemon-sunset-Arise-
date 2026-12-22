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
