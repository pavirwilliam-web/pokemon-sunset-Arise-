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


## Inspection visuelle effective — fenêtres de dialogue

Deux PNG ont été récupérés et ouverts :

- `message_box.png` (**40 × 40 px**) : petite ressource en tuiles/couleurs, pas une fenêtre de dialogue complète.
- `swsh/1.png` (**24 × 24 px**) : petite ressource carrée arrondie, dont le rôle précis doit être confirmé dans l'assemblage d'origine.

Le fichier `name_box.png` a bien été récupéré depuis le dépôt, mais le décodage local a échoué ; son apparence et ses dimensions ne sont donc pas validées ici. Il faut le re-télécharger ou l'inspecter via la démo avant de statuer.

**Bilan :** deux ressources visualisées, une ressource non décodable. Aucun écran complet de dialogue n'est validé par cette inspection.


## Inspection visuelle complémentaire — cartouche de nom

Le fichier `text_window/name_box.png` a été récupéré de nouveau depuis le dépôt et correctement décodé cette fois : **40 × 24 px**. Il montre un petit cartouche rectangulaire arrondi avec bordure verte et intérieur sombre. Il s'agit d'un fragment d'interface, pas d'une fenêtre de dialogue complète.

**Bilan dialogues actualisé :** les trois PNG de la famille (`message_box.png`, `swsh/1.png` et `name_box.png`) ont désormais été ouverts. Leur fonction précise et leur assemblage restent à confronter à la démonstration Montmoguri. Aucun écran complet de dialogue n'est encore validé.


## Registre complet des fichiers et compléments Pokémon Z

La liste exhaustive des fichiers Galar de cette rubrique et les ressources Pokémon Z correspondantes sont centralisées dans [INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md](../../INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md). Les fichiers Z restent dans `assets/pokemon-z/interface/` ; ils sont référencés comme compléments de cette rubrique, sans déplacer ni dupliquer les sources. Les remarques de compatibilité présentes dans cette fiche sont conservées pour la phase ultérieure de conception des écrans et ne retirent aucun fichier du registre.
