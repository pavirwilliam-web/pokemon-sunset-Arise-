# PC et stockage — Interface Galar

Ressources sources : `assets/ui/galar/montmoguri/graphics/pokemon_storage/swsh/` (56 fichiers : 31 PNG, 24 BIN et 1 PAL, dont les fonds de boîtes par type).

Éléments repérés : grille de stockage, curseur, titre de boîte, icônes de sexe et shiny, marques, panneau d'informations et fonds de boîtes.

Les sprites PC normaux et shiny des Pokémon restent dans `assets/pokemon/box/` et ne sont pas dupliqués dans l'interface.

**À contrôler :** grille, navigation entre boîtes, déplacement/tri, taille des cases, fonds, contraste, interactions tactiles et adaptation du système de palettes. Les BIN/PAL sont des données de l'environnement GBA d'origine.


## Comparaison avec les références Sword/Shield — contrôle structurel

### Références visuelles

- [Capture officielle de la boîte PC — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:Boxes_SwSh.png) : écran de stockage en 1 280 × 720.
- [Galerie des captures Sword/Shield — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/Category:Pok%C3%A9mon_Sword_and_Shield_screenshots) : inventaire des captures de jeu disponibles.
- [Analyse illustrée de l'interface des boîtes Galar — Nose Club](https://www.noseclub.bluwiikoon.art/swshboxes.shtml) : montre une boîte Galar et décrit son choix de couleurs thématiques.
- [Explication de l'accès aux boîtes et de leur organisation — GamingScan](https://www.gamingscan.com/pokemon-sword-shield-beginners-guide/) : décrit les boîtes de 30 emplacements, accessibles depuis le menu de l'équipe.

### Comparaison des ressources existantes

| Élément attendu dans le PC | Ressources Montmoguri recensées | Contrôle / amélioration |
|---|---|---|
| Grille des Pokémon | `tiles.png` | Vérifier l'assemblage de la grille et l'espacement des cases ; conserver les sprites PC depuis la bibliothèque Pokémon centrale. |
| Titre et navigation des boîtes | `box_title_frame.png`, `box_title_arrow.png` | Vérifier lisibilité du nom de boîte, navigation précédente/suivante et état sélectionné. |
| Curseur et sélection | `cursor.png`, `choose_box_grid_hover.png` | Prévoir une sélection visible et des zones tactiles plus grandes que les pixels du curseur. |
| Informations Pokémon | `mon_info.png`, `stat_labels.png` | Contrôler la hiérarchie nom/niveau/genre/infos et la lisibilité des valeurs. |
| Icônes | `gender_icons.png`, `shiny_icon.png` | Garder les indicateurs discrets mais reconnaissables ; vérifier leur contraste sur chaque fond. |
| Marquages et actions | `markings_menu.png`, `message_window.png` | Prévoir les retours d'action, les confirmations et les états de marquage sans surcharger la boîte. |
| Fonds | 20 PNG du sous-dossier `wallpapers/` | Comparer les fonds par type à la capture Galar ; contrôler que les Pokémon restent très lisibles au premier plan. |

### Conclusions et décisions provisoires

- La capture officielle confirme la logique d'une boîte organisée en cases, avec le groupe actif et les informations du Pokémon dans l'écran de stockage. Le pack Montmoguri contient plusieurs composants correspondant à ces besoins.
- Les 20 wallpapers Montmoguri ont depuis été ouverts individuellement. Leur aspect est décrit dans le relevé visuel plus bas ; leur assemblage en fonds de boîte reste à vérifier.
- Les fonds Stellar et les fonds associés aux types sont uniquement des candidats décoratifs ; ils ne doivent pas activer une mécanique de combat ou une règle de type.
- Le déplacement, dépôt, retrait, échange, tri, recherche et marquage sont des fonctions à programmer ; les PNG ne les fournissent pas.
- Le modèle officiel est une référence de composition, pas une obligation de reproduire exactement toutes ses commandes. L'interface doit rester cohérente avec Montmoguri et utilisable au tactile.

**Mise à jour :** ce premier contrôle structurel a été complété par l'ouverture des 31 PNG du PC (11 fichiers principaux et 20 wallpapers). Les dimensions et observations sont détaillées ci-dessous. L'assemblage de l'écran et la compatibilité web/Android restent à valider.


## Inspection visuelle ciblée — PC

PNG récupéré depuis le dépôt et ouvert : `box_title_frame.png` (**32 × 80 px**, palette indexée). L'image montre un fragment de cadre très étroit avec un liseré vert et une zone claire ; ce n'est pas, à lui seul, un bandeau de titre complet ni un écran de boîte. Il faut l'assembler avec les autres éléments de la planche et vérifier son rôle dans la démo Montmoguri.

**Historique :** cette première inspection ne portait que sur `box_title_frame.png`. Les inspections ultérieures ont porté sur les 11 PNG principaux et les 20 wallpapers ; voir le bilan complet ci-dessous.


## Inspection visuelle supplémentaire — planche PC

PNG récupéré depuis le dépôt et ouvert : `pokemon_storage/swsh/tiles.png` (**128 × 48 px**). La planche contient une bande horizontale de fragments graphiques/tuiles de l'interface Galar. Elle ne montre pas une boîte PC complète et ne permet pas, seule, de confirmer l'assemblage de la grille, du titre et du panneau d'informations.

**Historique :** à cette étape intermédiaire, seuls `box_title_frame.png` et `tiles.png` avaient été ouverts. Cette inspection a depuis été complétée par les autres PNG et les 20 wallpapers. Voir le bilan de contrôle visuel complet plus bas.


## Inspection visuelle complète des wallpapers PC

Les 20 PNG du sous-dossier `pokemon_storage/swsh/wallpapers/` ont été récupérés depuis le dépôt, ouverts et contrôlés. Ils sont tous de très petites bandes pixelisées : le fond `base.png` mesure **128 × 24 px** ; les 19 variantes typées mesurent **8 px de haut**, avec une largeur variable selon le motif.

| Fichier | Dimensions | Observation visuelle |
|---|---:|---|
| `base.png` | 128 × 24 px | Motif géométrique clair/lavande, répétitif. |
| `bug.png` | 40 × 8 px | Motif jaune-vert en blocs. |
| `dark.png` | 40 × 8 px | Motif sombre rose/noir. |
| `dragon.png` | 64 × 8 px | Motif bleu et rouge. |
| `electric.png` | 32 × 8 px | Bande jaune pâle. |
| `fairy.png` | 48 × 8 px | Motif rose et cyan. |
| `fighting.png` | 64 × 8 px | Motif orange. |
| `fire.png` | 72 × 8 px | Motif rouge/orangé. |
| `flying.png` | 56 × 8 px | Motif bleu. |
| `ghost.png` | 56 × 8 px | Motif violet/gris. |
| `grass.png` | 24 × 8 px | Motif vert. |
| `ground.png` | 64 × 8 px | Motif ocre/brun. |
| `ice.png` | 64 × 8 px | Motif cyan très clair. |
| `normal.png` | 24 × 8 px | Motif gris. |
| `poison.png` | 64 × 8 px | Motif violet. |
| `psychic.png` | 56 × 8 px | Motif rose/corail. |
| `rock.png` | 72 × 8 px | Motif gris/brun. |
| `steel.png` | 112 × 8 px | Motif vert canard et gris. |
| `stellar.png` | 112 × 8 px | Motif vert/turquoise clair. |
| `water.png` | 48 × 8 px | Motif bleu. |

**Conclusion visuelle :** les variantes sont bien des motifs décoratifs extrêmement compacts, vraisemblablement destinés à être répétés ou assemblés dans les fonds de boîtes. Leur apparence seule ne prouve pas le mode de répétition ni le résultat final à l'écran ; cela doit être vérifié dans la démo d'origine. Les fonds restent purement cosmétiques : la présence de Stellar ne crée aucune mécanique Stellar/Téra dans Sunset Arise.

**Bilan final du contrôle des fichiers graphiques : les 31 PNG du PC ont été ouverts individuellement : 11 PNG principaux et 20 wallpapers.** Les dimensions et observations sont répertoriées dans cette fiche. Il reste à comparer l'assemblage complet à la démonstration Montmoguri, puis à définir et tester les interactions web/Android. Les fichiers BIN/PAL ne sont pas directement utilisables dans le navigateur ou l'application Android.


## Inspection visuelle — autres PNG du dossier PC

Les neuf autres PNG du dossier `pokemon_storage/swsh/` ont été récupérés et ouverts. Le dossier principal compte donc maintenant **11 PNG inspectés sur 11**.

| Fichier | Dimensions | Observation visuelle |
|---|---:|---|
| `box_title_arrow.png` | 8 × 8 px | Petite flèche triangulaire verte de navigation. |
| `choose_box_grid_hover.png` | 32 × 32 px | Tuile carrée verte avec effet de relief, état de survol/sélection. |
| `cursor.png` | 16 × 48 px | Trois marqueurs/flèches rouges empilés verticalement. |
| `gender_icons.png` | 8 × 32 px | Deux petits symboles de genre empilés. |
| `markings_menu.png` | 32 × 104 px | Planche verticale combinant pastilles colorées et marques graphiques. |
| `message_window.png` | 32 × 64 px | Fragment vertical de cadre/fenêtre, avec zones de bord et de remplissage. |
| `mon_info.png` | 128 × 24 px | Bande horizontale de fragments/libellés d'informations Pokémon. |
| `shiny_icon.png` | 8 × 8 px | Petit indicateur brillant vert/turquoise. |
| `stat_labels.png` | 16 × 80 px | Colonne de libellés de statistiques en très petits caractères. |

### Bilan visuel PC

Les 11 PNG du dossier principal et les 20 PNG de wallpapers ont tous été ouverts : **31 PNG sur 31**. Les éléments sont des tuiles, bandes, icônes ou fragments de cadres ; aucun fichier isolé ne constitue un écran PC complet. Les dimensions sont petites et cohérentes avec une source pixel art à assembler, mais le découpage précis et les règles d'assemblage doivent être retrouvés dans la démo Montmoguri. La compatibilité web/Android reste à traiter séparément.


## Contrôle fonctionnel de la démonstration Montmoguri (documentation source)

La documentation de la branche PC confirme qu'il s'agit d'une reproduction de l'interface de stockage Sword/Shield. Elle précise que le stockage PC et le menu équipe sont prévus pour fonctionner ensemble, avec une fonction d'accès au mode « déplacer les Pokémon » depuis le menu équipe et un retour vers le menu équipe à la fermeture du PC lorsque cette option est activée.

**Conséquence pour Sunset Arise :** retenir le parcours équipe → PC → retour équipe comme référence de navigation à évaluer. Sur téléphone, l'accès ne doit pas dépendre de la touche physique R utilisée par la configuration d'origine ; il faudra une commande tactile explicite. Le comportement précis des modes de déplacement et des boîtes devra être vérifié dans les captures de démonstration et ne doit pas être extrapolé des seuls PNG.

La documentation source indique une compatibilité avec la branche master de pokeemerald-expansion, à jour vers 1.15.2. C'est une information sur la dépendance du projet GBA d'origine, pas une preuve de compatibilité navigateur/Android.

Référence : https://github-wiki-see.page/m/montmoguri/pokeemerald-expansion/wiki/Sword-%26-Shield-Storage-System


## Adaptation tactile — spécification PC navigateur / Android

Cette spécification décrit les interactions à réaliser dans Sunset Arise. Elle ne signifie pas que les comportements sont déjà programmés.

### Navigation dans les boîtes

- Afficher clairement le nom de la boîte active et deux commandes tactiles distinctes pour passer à la boîte précédente ou suivante.
- La grille doit rester la zone principale ; chaque case possède une zone tactile régulière, même lorsque le sprite occupe peu de pixels.
- La sélection courante doit être visible sans dépendre d'un curseur GBA ou d'un état de survol souris.
- Prévoir un accès explicite à la liste des boîtes et à leurs noms, sans imposer un geste de glissement horizontal non signalé.

### Déplacement des Pokémon

- Le glisser-déposer peut être proposé sur les appareils tactiles, mais ne doit jamais être l'unique méthode.
- Prévoir un mode « sélectionner puis déposer » : toucher un Pokémon, toucher une case de destination, puis confirmer si l'action remplace ou échange un Pokémon.
- Distinguer visuellement les actions déplacer, échanger, retirer et déposer ; afficher un aperçu de la destination avant une opération ambiguë.
- Une opération annulable doit disposer d'une commande Annuler/Retour visible.
- Ne jamais supprimer ou écraser silencieusement un Pokémon à la suite d'un toucher imprécis.

### Modes et panneaux

- Le panneau d'informations du Pokémon sélectionné doit rester consultable sans masquer durablement la grille.
- Les actions de marquage doivent s'ouvrir dans un panneau dédié, avec les marques déjà actives clairement indiquées.
- Les messages de confirmation/erreur doivent être lisibles et ne pas masquer les commandes de sortie.
- Le parcours ouvert depuis le menu équipe conserve un retour explicite vers l'équipe ; le parcours ouvert depuis un PC du monde retourne à son contexte d'origine.

### Ergonomie téléphone

- Prévoir une grille adaptative : conserver autant que possible le nombre de colonnes de la composition source, mais réduire l'échelle ou utiliser un panneau de détail séparé si la largeur manque.
- Les boutons de navigation, de fermeture et de confirmation doivent avoir une zone tactile confortable.
- Ne pas utiliser le survol, les raccourcis R/L ou un glissement précis comme seules méthodes d'accès.
- Tester en portrait et paysage ; en portrait, privilégier une grille lisible et un panneau de détail repliable plutôt que des textes minuscules.
- Le zoom système ne doit pas rendre la grille inutilisable ; le rendu pixel art doit rester net.

### Points à trancher lors du prototype

- Taille de grille et nombre de colonnes sur mobile.
- Présentation du détail : panneau fixe, tiroir repliable ou vue dédiée.
- Gestes retenus en plus du mode sélectionner-déposer.
- Confirmation exacte lors d'un échange entre deux cases occupées.
- Règles d'accès à distance au PC selon le contexte de jeu.

**Statut :** spécification tactile rédigée ; aucune interaction PC n'est encore implémentée ni testée dans un navigateur ou sur Android.


## Comparaison visuelle avec la capture officielle Sword/Shield

La capture officielle [Boxes SwSh — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:Boxes_SwSh.png) a été ouverte en pleine résolution (1 280 × 720) et inspectée directement.

Constats visibles :
- colonne d'équipe à gauche, grille de stockage au centre et panneau d'informations détaillées à droite ;
- nom de la boîte et flèches de navigation dans la partie supérieure ;
- commandes de tri, modes de sélection et de jugement en haut ;
- Pokémon sélectionné identifiable dans la grille par un repère visuel net ;
- panneau latéral montrant nom, niveau, types, PV, statistiques, talent, objet tenu, capacités et marques ;
- commandes contextuelles regroupées dans une barre noire en bas.

**Pistes d'amélioration à confronter à Montmoguri :** vérifier si la démo reprend cette séparation en trois zones et si les composants importés permettent de préserver la lisibilité du panneau latéral. Sur téléphone, cette composition devra probablement devenir adaptative : grille prioritaire, panneau de détails repliable ou vue séparée, sans perdre le contexte de sélection.

Cette capture officielle n'est pas la démo Montmoguri. Les trois images PC répertoriées dans la galerie restent non récupérées et non inspectées.


## Registre complet des fichiers et compléments Pokémon Z

La liste exhaustive des fichiers Galar de cette rubrique et les ressources Pokémon Z correspondantes sont centralisées dans [INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md](../../INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md). Les fichiers Z restent dans `assets/pokemon-z/interface/` ; ils sont référencés comme compléments de cette rubrique, sans déplacer ni dupliquer les sources. Les remarques de compatibilité présentes dans cette fiche sont conservées pour la phase ultérieure de conception des écrans et ne retirent aucun fichier du registre.
