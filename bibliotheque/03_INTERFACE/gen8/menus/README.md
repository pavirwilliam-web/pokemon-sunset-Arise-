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


## Adaptation tactile et cohérence des menus

Les cinq PNG communs inspectés restent des composants isolés, pas un menu complet. Pour leur adaptation dans Sunset Arise :

- Le curseur graphique doit être accompagné d'un état de focus visible qui ne dépend pas du survol souris.
- Les lignes et icônes de catégorie doivent disposer de zones tactiles plus grandes que leur empreinte pixelisée.
- Les commandes d'incrémentation utilisant `spinner_arrow.png` doivent aussi accepter une sélection directe ou une commande tactile compréhensible.
- Les cadres de quantité doivent afficher les nombres sans rognage et rester lisibles en portrait comme en paysage.
- Les icônes de statut doivent être accompagnées d'une explication accessible au toucher ou par sélection ; leur couleur seule ne doit pas porter toute l'information.
- Les menus doivent conserver une navigation clavier/manette équivalente, avec retour et annulation explicites.
- Les composants doivent partager les mêmes états visuels (normal, sélectionné, désactivé, focus, confirmation) sans inventer une fonction pour une icône dont le rôle n'est pas confirmé.

## Mise à jour — démonstration Message Box et limites des captures

La galerie [Feature Branches — Team Aqua's Asset Repo](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches) répertorie également la démonstration « SwSh Message Box ». La pièce jointe a été identifiée, mais son URL directe n'a pas pu être ouverte ni récupérée lors de cette passe. Elle ne doit donc pas être décrite comme visuellement inspectée.

La même page référence les trois images de démonstration de chaque famille Résumé, Équipe et PC, ainsi qu'une démonstration Sac et une démonstration Message Box. Les liens directs Résumé/Équipe/PC testés lors des passes précédentes, et le lien Message Box testé ici, restent inaccessibles au lecteur/récupérateur. Les captures officielles de Sword/Shield restent des références séparées ; elles ne remplacent pas ces démonstrations.

**Statut :** cinq PNG communs inspectés ; spécification tactile des composants communs ajoutée ; écran complet et démo Montmoguri non inspectés visuellement.


## Comparaison visuelle avec le menu officiel Sword/Shield

La capture officielle [SwSh Menu — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SwSh_Menu.png) a été ouverte en pleine résolution (1 919 × 1 079) et inspectée directement.

Constats visibles :
- fond rouge composé de grandes bandes diagonales ;
- grille de dix entrées circulaires réparties sur deux rangées ;
- icône active dans un cercle noir avec un chevron de sélection à gauche ;
- pictogrammes colorés et libellés blancs sous chaque entrée ;
- panneau d'information contextuelle centré en bas, au-dessus de la barre de commandes ;
- barre noire inférieure indiquant les commandes de confirmation, échange, sauvegarde et sortie.

**Conséquence pour Sunset Arise :** comparer cette hiérarchie (fond, grille, sélection, aide contextuelle, commandes) à la composition de la reproduction Montmoguri avant de conclure sur les composants manquants. Les cinq PNG communs inspectés ne constituent pas, à eux seuls, cette grille complète ; il faut retrouver les ressources et la composition propres à la démo de menu si elles existent dans le pack.

La capture officielle est une référence de comparaison uniquement, pas une ressource autorisée à importer. La galerie Montmoguri accessible répertorie les composants communs et la démo Message Box, mais aucune démo complète du menu principal n'a encore été identifiée dans la liste consultée.

## Contrôle ciblé — popup de carte

Ressource : `assets/ui/galar/montmoguri/graphics/map_popup/swsh.png`.

- Fichier PNG présent dans le pack ; dimensions relevées lors de l'inspection précédente : **112 × 32 px**.
- Il s'agit d'un élément graphique horizontal pixelisé, avec une zone rouge/rose et un motif diagonal sur sa partie gauche.
- La ressource est conservée dans la famille Galar. **Sa fonction exacte dans l'interface n'est pas encore confirmée par une démonstration consultée** : ne pas la réduire arbitrairement à un simple bandeau, ni lui attribuer un rôle d'écran ou de notification sans preuve.
- Avant intégration, il faudra retrouver son contexte d'affichage, déterminer si le graphisme se répète ou s'étire, identifier les états éventuels et vérifier son association aux transitions de carte.
- Pour le navigateur et Android, conserver les pixels nets, définir une zone d'affichage responsive et prévoir une zone tactile uniquement si la fonction confirmée implique une interaction.

**Statut :** fichier et dimensions consignés ; rôle fonctionnel et assemblage encore à confirmer. Aucune fonction n'est décidée sur la seule apparence du PNG.

## Inspection visuelle complémentaire — curseur, quantité et flèche

Trois PNG du dossier `assets/ui/galar/montmoguri/graphics/interface/swsh/` ont été récupérés et ouverts individuellement pendant cette passe :

| Fichier | Dimensions de l'inventaire | Observation visuelle |
|---|---:|---|
| `cursor.png` | 16 × 16 px | Petit chevron/pointeur vert orienté vers la droite, sur fond transparent. |
| `quantity_frame.png` | 64 × 64 px | Tuile carrée orange uniforme dans l'aperçu ; son rendu en cadre dépend de l'assemblage et de la transparence/découpe exacte. |
| `spinner_arrow.png` | 16 × 8 px | Petit chevron jaune orienté vers le haut. |

Ces observations précisent l'apparence des composants, mais ne prouvent pas à elles seules les états d'usage ni les règles d'assemblage. Le curseur doit être complété par un focus accessible au clavier/manette et un retour tactile ; la flèche ne doit pas être le seul moyen de modifier une quantité. Le cadre doit être testé avec plusieurs valeurs et tailles d'écran avant validation.

**Statut actualisé :** les cinq PNG du dossier interface/swsh ont maintenant tous été ouverts individuellement (category_icons, cursor, quantity_frame, spinner_arrow, status_icons). Écran complet et intégration web/Android non validés.


## Registre complet des fichiers et compléments Pokémon Z

La liste exhaustive des fichiers Galar de cette rubrique et les ressources Pokémon Z correspondantes sont centralisées dans [INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md](../../INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md). Les fichiers Z restent dans `assets/pokemon-z/interface/` ; ils sont référencés comme compléments de cette rubrique, sans déplacer ni dupliquer les sources. Les remarques de compatibilité présentes dans cette fiche sont conservées pour la phase ultérieure de conception des écrans et ne retirent aucun fichier du registre.
