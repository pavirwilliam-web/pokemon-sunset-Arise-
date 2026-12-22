# Cadres et fenêtres — Interface Galar

Ressources sources :
- `assets/ui/galar/montmoguri/graphics/text_window/`
- cadres et éléments de panneaux dans `assets/ui/galar/montmoguri/graphics/bag/swsh/`, `party_menu/swsh/` et `pokemon_storage/swsh/`.

Éléments repérés : fenêtres de message, cadres de nom, panneaux d'information, cadres de quantité et cadres de sélection.

**À contrôler :** marges, coins, étirement sans déformation, lisibilité du texte et adaptation aux différentes résolutions. Les fichiers BIN associés aux fenêtres doivent être reconstruits ou remplacés par des composants compatibles web.


## Fenêtres de dialogue — comparaison de couverture

Références : [démonstrations Montmoguri](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches) et [guide illustré Sword/Shield](https://pdfteca.com/wp-content/uploads/2024/12/Detonado-Sword-Shield.pdf#page=58).

Les ressources sources déjà recensées sont `message_box.png`, `name_box.png` et `swsh/1.png`, avec `message_box.bin` comme donnée du moteur d'origine. Les trois PNG n'ont pas encore été inspectés visuellement dans ce contrôle. Il n'est donc pas possible de confirmer ici leur forme exacte, leurs marges, leur découpage ou leur fidélité à la démo.

**Éléments à vérifier sur l'écran complet :** cadre de texte, cartouche de nom si présent, indicateur de progression, choix multiples, mise en évidence du choix actif, et comportement des dialogues longs. L'adaptation doit préserver la présentation Montmoguri tout en rendant les zones tactiles accessibles et le texte français lisible.

**Statut :** ressources repérées par inventaire ; référence de dialogue identifiée ; comparaison visuelle des PNG et validation de l'écran complet en attente.
