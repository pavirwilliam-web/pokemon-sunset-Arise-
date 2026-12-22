# Icônes d'interface — Galar

Ressources sources :
- `assets/ui/galar/montmoguri/graphics/interface/swsh/`
- `assets/ui/galar/montmoguri/graphics/party_menu/swsh/`
- `assets/ui/galar/montmoguri/graphics/pokemon_storage/swsh/`
- `assets/ui/galar/montmoguri/graphics/summary_screen/swsh/`
- `assets/ui/galar/montmoguri/graphics/types/swsh/`

Éléments repérés : icônes de statut, catégories, types d'attaques, sexe, shiny, objets tenus et marqueurs.

**Exclusion de conception :** `tera_types.png` est archivé comme ressource source, mais ne doit pas être intégré à l'interface du jeu, qui n'utilise pas la Téracristallisation.

Les icônes d'objets PokéSprite sont documentées dans `assets/items/pokesprite/` et ne sont pas copiées ici.

## Inspection visuelle ciblée — atlas des types

Fichier ouvert depuis le dépôt : `assets/ui/galar/montmoguri/graphics/types/swsh/move_types.png`.

L'image est une bande horizontale très compacte composée de pastilles/libellés de types Pokémon, avec les abréviations et couleurs distinctives visibles. Elle regroupe les types dans une seule planche plutôt que sous forme de fichiers séparés. L'aperçu permet de confirmer l'existence d'un atlas dédié aux types, mais ne suffit pas à établir précisément les coordonnées de découpe, l'ordre d'indexation, les dimensions logiques de chaque cellule ni le traitement des noms localisés.

**À vérifier avant intégration :**
- relever la grille exacte et l'ordre de tous les types, puis associer chaque cellule à l'identifiant de type interne du jeu ;
- vérifier la couverture des types utilisés par Sunset Arise et l'absence de dépendance à une mécanique exclue ;
- conserver les couleurs et contours sans interpolation floue, avec une taille d'affichage lisible sur téléphone ;
- ne pas confondre cet atlas de types d'attaques avec les icônes de types Pokémon du résumé ou les ressources Téra ;
- prévoir un libellé accessible en complément de la couleur.

**Statut :** atlas ouvert et nature générale confirmée ; découpage technique, correspondance exhaustive et rendu responsive encore à valider.

## Inspection visuelle complémentaire — planches d'icônes

Cinq PNG ont été récupérés depuis le dépôt et ouverts individuellement pendant cette passe :

| Fichier | Observation visuelle confirmée | Limite |
|---|---|---|
| `interface/swsh/category_icons.png` | Petite planche verticale de trois pictogrammes colorés. | Leur association exacte aux catégories/écrans doit être confirmée par le contexte d'affichage. |
| `interface/swsh/status_icons.png` | Bande verticale de petites icônes colorées avec abréviations. | Les abréviations et états doivent être associés à la nomenclature du jeu avant usage. |
| `party_menu/swsh/hold_icons.png` | Deux petits pictogrammes superposés, dont un élément de type objet/case et un symbole inférieur. | Ne pas attribuer de sens précis sans la démo ou le code de rendu source. |
| `pokemon_storage/swsh/gender_icons.png` | Deux symboles de genre, rouge et bleu. | Vérifier l'ordre d'indexation et les règles d'affichage des espèces sans genre. |
| `pokemon_storage/swsh/shiny_icon.png` | Petit symbole étoilé turquoise/vert. | Confirmer son placement et son état d'affichage dans la démo PC. |

Ces images sont des ressources d'interface minuscules : leur rendu final doit conserver le pixel art net, mais leurs zones d'interaction ne doivent pas se limiter à leurs dimensions natives. Pour l'accessibilité, chaque icône porteuse d'information devra avoir un libellé ou une explication accessible, et la couleur ne doit pas être le seul moyen de distinguer un état.

**Statut :** cinq PNG supplémentaires inspectés ; leur apparence générale est documentée ; les correspondances fonctionnelles précises, indexations et règles d'affichage restent à confirmer.
