# Équipe Pokémon — Interface Galar

Ressources sources : `assets/ui/galar/montmoguri/graphics/party_menu/swsh/` (13 fichiers : 6 PNG et 7 BIN).

## Contrôle visuel des PNG

Les 6 PNG du dossier ont été ouverts et examinés :
- `held_item_info.png` : bandeau d'information d'objet tenu ;
- `hold_icons.png` : petite planche d'icônes d'objets/états ;
- `message_window.png` : élément de fenêtre de message ;
- `move_types.png` : planche d'icônes de types de capacités ;
- `select_frame.png` : éléments de cadre et de sélection ;
- `tiles.png` : planche de tuiles et fragments d'interface.

**Décision :** conserver ces éléments comme candidats graphiques de référence à adapter. Aucun de ces fichiers ne forme seul un écran d'équipe complet.

## Intégration prévue dans Sunset Arise

- Afficher jusqu'à six membres de l'équipe, avec leurs sprites référencés depuis la bibliothèque Pokémon centrale ; ne pas dupliquer les sprites ici.
- Rendre dynamiquement nom, niveau, PV, statut et objet tenu à partir des données du Pokémon.
- Prévoir les cases occupées et vides, la sélection, le focus clavier/manette et les zones tactiles.
- Garder les icônes de types cohérentes avec la liste officielle des types utilisée dans le jeu.
- Adapter l'échelle pour téléphone sans flou ni perte de lisibilité.

Les 7 fichiers BIN restent des données propres au moteur GBA source : ils ne sont pas directement utilisables dans le navigateur ou Android. Leur contenu doit être reconstruit ou converti selon une procédure documentée.

**Statut :** 6/6 PNG examinés visuellement ; composants retenus comme références candidates ; écran final, comportement et adaptation mobile non validés.
