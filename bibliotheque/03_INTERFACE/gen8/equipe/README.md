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


## Adaptation tactile — spécification de conception

Cette section traduit le parcours documenté en exigences pour la version navigateur et Android. Elle ne prétend pas décrire des contrôles déjà programmés.

### Organisation et sélection

- Conserver une liste verticale de six emplacements maximum, cohérente avec la composition Sword/Shield décrite dans la référence officielle.
- La sélection d'un Pokémon doit être immédiatement visible ; toucher une ligne sélectionne ce Pokémon et actualise sa zone de détails.
- Les informations de base visibles dans la liste restent nom, niveau, PV et état de statut. Les données doivent provenir de l'objet Pokémon, pas d'une image précomposée.
- La zone de détails peut afficher le sprite pixel art et les informations contextuelles du Pokémon sélectionné. En contexte de combat, prévoir l'accès rapide aux capacités et aux informations utiles sans confondre cette vue avec le résumé complet.

### Actions contextuelles

- Un bouton d'action clairement identifié ouvre les actions disponibles pour le Pokémon sélectionné.
- Les actions possibles doivent dépendre du contexte : hors combat, accès au résumé, déplacement dans l'équipe, objet tenu et accès PC si débloqué ; en combat, seules les actions autorisées dans ce contexte sont proposées.
- Les actions destructrices ou ayant un effet durable demandent une confirmation explicite.
- Les actions ne doivent pas dépendre d'un survol souris ni d'un bouton physique R. Le raccourci PC de la branche GBA est remplacé par une commande visible et tactile.
- Depuis l'équipe, l'accès PC ouvre directement le mode de déplacement ; quitter ce mode ramène à l'équipe si l'accès a été initié depuis celle-ci. Ce parcours est décrit dans les notes d'intégration des branches Montmoguri.

### Ergonomie téléphone

- Toute ligne et tout bouton doivent avoir une zone tactile confortable, plus grande que le dessin pixelisé lui-même.
- La liste doit rester utilisable avec défilement si l'écran est trop étroit ; les actions ne doivent pas être accessibles uniquement par glisser-déposer.
- Prévoir une commande Retour visible et un moyen clair de fermer le sous-menu courant.
- Éviter qu'un panneau d'actions masque le Pokémon sélectionné ou les informations essentielles.
- Garder les commandes clavier/manette comme alternatives, sans les rendre obligatoires.

### Références et niveau de preuve

- La page Montmoguri [Sword & Shield Party Menu](https://github-wiki-see.page/m/montmoguri/pokeemerald-expansion/wiki/Sword-%26-Shield-Party-Menu) décrit le menu comme un demake de l'écran d'équipe Sword/Shield, répertorie trois images de démonstration et documente la compatibilité avec le résumé et le PC.
- La page de démonstration répertorie les images `swsh_party_screen_demo_1`, `_2` et `_3`. Leur présence est confirmée, mais les fichiers image n'ont pas pu être récupérés et ouverts dans cette passe. Aucune observation pixel par pixel de ces trois images n'est donc ajoutée.
- La capture officielle [SwSh Party — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SwSh_Party.png) et la description de l'écran d'équipe de génération VIII indiquent une liste en colonne et une zone de présentation/détails à côté. Cette capture est une référence officielle, pas une capture de la démo Montmoguri.
- La documentation Montmoguri indique que les branches équipe et résumé se combinent proprement depuis le 29 mai 2026 et décrit le retour équipe ↔ PC. Cela documente la compatibilité fonctionnelle de leurs branches sources, pas un portage déjà réalisé dans Sunset Arise.

**Statut :** parcours et exigences tactiles documentés ; six PNG de l'équipe déjà inspectés ; trois images de démo répertoriées mais non inspectées directement ; écran final et adaptation web/Android non validés.


## Comparaison visuelle avec la capture officielle Sword/Shield

La capture officielle [SwSh Party — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SwSh_Party.png) a été ouverte en pleine résolution (1 280 × 720) et inspectée directement.

Constats visibles sur cette capture :
- bande verticale rouge à gauche avec six entrées d'équipe blanches arrondies ;
- Pokémon sélectionné en noir, avec chevron blanc à gauche ;
- chaque ligne rassemble sprite, nom, genre, barre de PV, PV actuels/max et niveau ;
- grande zone claire à droite dédiée à la présentation du Pokémon sélectionné ;
- commandes de confirmation, échange d'objet, échange de Pokémon et retour alignées dans une barre noire en bas ;
- raccourci « To Boxes » en bas à droite.

**À comparer avec Montmoguri :** conserver la hiérarchie liste / sélection / zone de présentation / barre de commandes comme repère fonctionnel, puis vérifier dans la démo pixel art la traduction graphique exacte. La capture officielle ne prouve pas que Montmoguri reproduit chaque détail à l'identique et ne remplace pas ses trois images de démonstration, qui restent inaccessibles.

La barre de commandes officielle devra être adaptée à un écran tactile : actions visibles, zones de contact suffisantes et aucune dépendance obligatoire aux touches A/X/Y/B ou R.


## Registre complet des fichiers et compléments Pokémon Z

La liste exhaustive des fichiers Galar de cette rubrique et les ressources Pokémon Z correspondantes sont centralisées dans [INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md](../../INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md). Les fichiers Z restent dans `assets/pokemon-z/interface/` ; ils sont référencés comme compléments de cette rubrique, sans déplacer ni dupliquer les sources. Les remarques de compatibilité présentes dans cette fiche sont conservées pour la phase ultérieure de conception des écrans et ne retirent aucun fichier du registre.
