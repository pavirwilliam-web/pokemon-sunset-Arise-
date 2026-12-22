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


## Comparaison avec les références Galar — premier contrôle


### Références consultées

- [Démonstration Montmoguri — SwSh Party Menu](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches) : trois images de démonstration sont répertoriées pour le menu d'équipe pixelisé.
- [Capture de l'écran Équipe officiel — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SwSh_Party.png) : capture 1 280 × 720 de l'écran d'équipe de Sword/Shield.
- [Description de l'écran d'équipe de génération VIII — Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/Party) : Sword/Shield présente l'équipe en une seule colonne ; la partie restante de l'écran affiche le modèle du Pokémon sélectionné ou ses capacités selon le contexte.

### Comparaison des éléments

| Élément de l'écran | Ressource Montmoguri déjà inspectée | Contrôle / amélioration à prévoir |
|---|---|---|
| Cadres et cases | `tiles.png` | Reconstituer la grille/liste complète selon la démo ; garder une hiérarchie claire entre Pokémon sélectionné et autres membres. |
| État de sélection | `select_frame.png` | Prévoir les états sélectionné, focus clavier/manette et tactile, avec un contraste suffisant. |
| Types des capacités | `move_types.png` | Vérifier la correspondance avec les types du jeu et la lisibilité à petite échelle. |
| Objet tenu / état associé | `held_item_info.png`, `hold_icons.png` | Garder l'information visible sans surcharger les lignes de l'équipe. |
| Fenêtre de message / action | `message_window.png` | Harmoniser les actions et confirmations avec les fenêtres communes du jeu. |

### Décisions de comparaison

- Conserver l'organisation en équipe de six et les informations dynamiques déjà prévues dans cette fiche.
- Prendre comme référence la lecture en une colonne de Sword/Shield, avec une zone de détail dédiée au Pokémon sélectionné ; vérifier la composition exacte dans les captures et la démo Montmoguri avant de modifier la disposition.
- Utiliser les sprites Pokémon de la bibliothèque centrale, sans les dupliquer dans les ressources de l'équipe.
- Prévoir des libellés de commandes adaptés au tactile en plus des repères manette/clavier.
- Ne pas importer les modèles 3D de la capture officielle : notre jeu conserve son rendu pixel art.

### Écarts et limites connus

Les six PNG sont des composants, pas un écran complet. Les données de niveau, PV, statut, surnom, objet tenu, capacités et actions doivent être rendues dynamiquement. Les sept BIN ne sont pas des ressources directement utilisables dans le navigateur/Android.

**Statut de comparaison :** les ressources PNG de Montmoguri ont été inspectées visuellement ; références officielles et démo identifiées ; recommandations structurelles consignées. L'écran final n'est pas encore assemblé ni testé sur téléphone.


## Contrôle fonctionnel de la démonstration Montmoguri (documentation source)

La documentation Montmoguri confirme que le menu équipe est une reproduction de celui de Sword/Shield. Elle précise deux relations importantes :

- le menu équipe peut être combiné avec le résumé Sword/Shield ; la documentation indique que les deux branches se combinent proprement depuis le 29 mai 2026 ;
- le menu équipe peut ouvrir directement le mode déplacement du PC avec la branche de stockage PC, puis revenir au menu équipe à la fermeture du PC.

**Conséquence pour Sunset Arise :** concevoir l'équipe, le résumé et le PC comme trois vues liées d'un même parcours, sans imposer le bouton R de la configuration GBA. Prévoir des commandes tactiles visibles pour ouvrir le résumé, gérer un Pokémon et accéder au PC. Cette note décrit le parcours fonctionnel annoncé par la documentation source ; les captures d'écran Montmoguri doivent encore être examinées visuellement pour valider les détails de présentation.

La source indique que la branche du menu équipe est à jour vers pokeemerald-expansion 1.15.0. Cela ne garantit pas la compatibilité de son code ou de ses graphismes avec notre application web/Android.

Référence : https://github-wiki-see.page/m/montmoguri/pokeemerald-expansion/wiki/Sword-%26-Shield-Party-Menu
