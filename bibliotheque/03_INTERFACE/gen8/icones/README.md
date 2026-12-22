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
