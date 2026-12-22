# Contrôle de la sélection d'interface — Galar / Montblanc

Date du contrôle : 22 décembre 2026  
Projet : Pokémon Sunset Arise  
Dossier de bibliothèque : `bibliotheque/03_INTERFACE/`

## Décision de sélection

La direction retenue pour l'interface est **une inspiration Pokémon Épée / Bouclier (Galar), en pixel art**. Le pack de ressources graphiques Montblanc / montmoguri déjà importé est conservé comme **base de référence visuelle et matière première d'adaptation**.

Cela ne signifie pas que l'interface du jeu est terminée, ni que les fichiers du pack sont déjà intégrables tels quels dans le moteur navigateur/Android.

## Contrôle du dépôt

Le dépôt contient bien le dossier source : `assets/ui/galar/montmoguri/`

Inventaire antérieur : 122 fichiers au total (71 PNG, 48 BIN, 3 PAL), pour 112 362 octets.

Le workflow d'import antérieur est confirmé réussi :
- Workflow : `.github/workflows/import-galar-ui-and-pokesprite.yml`
- Exécution : [50868236401](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50868236401)
- Conclusion GitHub : success.
- Commit de l'exécution : `ac4943be0e229e08e79eb1f321f7f193fd9733b4`.

## Contrôle visuel ciblé — sac Galar

Premier lot : `assets/ui/galar/montmoguri/graphics/bag/swsh/`. Les 8 PNG de ce sous-dossier ont été visualisés.

| Fichier | Observation | Décision provisoire |
|---|---|---|
| `tiles.png` | Planche de petites tuiles graphiques. | Référence ; découpage et rendu à reconstruire. |
| `hover_slot.png` | Élément d'état de survol/sélection d'une case. | Candidat ; adapter au tactile et au focus clavier. |
| `money.png` | Élément graphique lié à l'affichage de la monnaie. | Candidat ; vérifier lisibilité avec le compteur. |
| `pocket_arrows.png` | Flèches de navigation entre poches/catégories. | Candidat ; prévoir aussi des commandes tactiles. |
| `scroll_thumb.png` | Curseur/poignée de barre de défilement. | Candidat ; agrandir la zone tactile sans flouter le pixel art. |
| `select_button.png` | Petit bouton « SEL ». | Référence secondaire ; adapter libellés et commandes. |
| `hm.png` | Marqueur « HM ». | Ne pas intégrer automatiquement ; vérifier la pertinence mécanique. |
| `contest_hearts.png` | Cœurs liés aux concours. | Écarté du sac de base à ce stade. |

Bilan : composants isolés et planche de tuiles, pas un sac autonome. La disposition, les listes, catégories, états, descriptions et interactions seront reconstruits. Contrôle visuel : 8 PNG.

## Contrôle visuel ciblé — menu de l'équipe

Deuxième lot : `assets/ui/galar/montmoguri/graphics/party_menu/swsh/`. Les 6 PNG de ce sous-dossier ont été visualisés.

| Fichier | Observation | Décision provisoire |
|---|---|---|
| `held_item_info.png` | Bandeau d'information sur l'objet tenu. | Candidat ; texte et données rendus par le jeu. |
| `hold_icons.png` | Planche d'icônes associées aux objets tenus/états. | Candidat ; vérifier symboles et lisibilité téléphone. |
| `message_window.png` | Élément de cadre/fenêtre de message. | Candidat comme référence de cadre. |
| `move_types.png` | Planche d'icônes de types de capacités. | Candidat ; vérifier correspondance et lisibilité. |
| `select_frame.png` | Cadre/état de sélection des cases. | Candidat ; adapter sélection, focus et tactile. |
| `tiles.png` | Planche de tuiles et fragments de cadres. | Matière première ; découpage et assemblage à reconstruire. |

Bilan : composants pour cases, sélection, objets tenus, types et fenêtres ; pas un écran d'équipe complet. Les sprites, noms, niveaux, PV, statuts et interactions viendront des données du jeu. Les BIN ne sont pas validés visuellement. Contrôle visuel : 6 PNG.

## Contrôle du PC Pokémon — inventaire du dépôt

Troisième lot : `assets/ui/galar/montmoguri/graphics/pokemon_storage/swsh/` et son sous-dossier `wallpapers/`.

Le dépôt contient dans le dossier principal les PNG suivants :
- `box_title_arrow.png`, `box_title_frame.png` : éléments du titre/navigation des boîtes ;
- `choose_box_grid_hover.png` : état de survol/sélection dans le choix des boîtes ;
- `cursor.png` : curseur ;
- `gender_icons.png` : icônes de genre ;
- `markings_menu.png` : menu de marquages ;
- `message_window.png` : fenêtre de message ;
- `mon_info.png` : élément d'information Pokémon ;
- `shiny_icon.png` : indicateur shiny ;
- `stat_labels.png` : libellés de statistiques ;
- `tiles.png` : planche de tuiles graphiques.

Le sous-dossier `wallpapers/` contient 20 PNG : un fond `base` et des fonds associés aux types Bug, Dark, Dragon, Electric, Fairy, Fighting, Fire, Flying, Ghost, Grass, Ground, Ice, Normal, Poison, Psychic, Rock, Steel, Stellar et Water. Chaque PNG est accompagné d'un fichier BIN de données source.

**Inspection visuelle terminée pour les 31 PNG du PC (11 PNG principaux et 20 wallpapers)** :
- À garder comme candidats : cadres/titre de boîte, curseur, états de sélection, fenêtre de message, informations Pokémon, icônes de genre et shiny, marquages, libellés de stats et planches de fonds.
- Les wallpapers typés peuvent servir de variantes décoratives de boîtes, sous réserve d'une vérification visuelle, de cohérence avec les types du jeu et d'une adaptation indépendante des données BIN.
- Les fonds Stellar et les autres références de type ne valent pas activation de mécaniques particulières ; ils sont uniquement décoratifs tant qu'ils sont retenus.
- Les fichiers BIN/PAL restent des données du moteur GBA source : ne pas les charger directement dans la version web/Android.

**Contrôle visuel actualisé :** les 11 PNG du dossier principal et les 20 wallpapers ont été récupérés et ouverts, soit 31 PNG inspectés. Les dimensions et observations détaillées sont consignées dans `gen8/pc/README.md`. Les ressources sont des tuiles, bandes, icônes et fragments ; aucun fichier isolé ne constitue l'écran PC complet. L'assemblage et la compatibilité web/Android restent à valider.

Le PC final devra gérer les boîtes, le déplacement et l'échange Pokémon, la sélection multiple si retenue, les marquages, le tri/recherche et les actions tactiles. Les comportements ne sont pas fournis par ces images et devront être conçus dans notre propre interface.


## Contrôle du résumé Pokémon — inventaire du dépôt

Quatrième lot : `assets/ui/galar/montmoguri/graphics/summary_screen/swsh/`.

Le dossier contient 23 fichiers :
- **11 PNG** : `contest_hearts.png`, `dynamax_levels.png`, `gender_icons.png`, `gigantamax.png`, `heart.png`, `move_slot.png`, `page_arrows.png`, `pokerus_cured_icon.png`, `shiny_icon.png`, `tera_types.png`, `tiles.png`.
- **11 BIN** : `bg2.bin`, `bg3.bin`, `box_ability.bin`, `box_dynamax.bin`, `box_held_item.bin`, `page_battle_moves.bin`, `page_conditions.bin`, `page_contest_moves.bin`, `page_info.bin`, `page_memo.bin`, `page_skills.bin`.
- **1 PAL** : `markings.pal`.

Total vérifié : 11 PNG + 11 BIN + 1 PAL = 23 fichiers.

**Contrôle visuel terminé :** les 11 PNG du résumé ont été ouverts individuellement. Les dimensions et observations sont consignées dans `gen8/resume/README.md`. Les fichiers sont des planches, bandes, icônes ou fragments, pas une page complète.
- `contest_hearts.png` et les éléments associés aux concours ne sont pas prioritaires tant que le système de concours n'est pas retenu.
- `tera_types.png` est exclu : la Téracristallisation n'existe pas dans Sunset Arise.
- `dynamax_levels.png`, `gigantamax.png` et `box_dynamax.bin` sont mis de côté ; leur présence dans le pack Galar ne valide pas les mécaniques Dynamax/Gigamax dans notre jeu.
- Les pages de résumé (informations, statistiques/compétences, capacités, conditions et mémo) sont des indices de structure, pas des écrans web prêts à l'emploi. Le contenu doit être alimenté par nos données et les pages réassemblées.
- Les BIN et PAL ne doivent pas être chargés directement dans la version navigateur/Android ; ils nécessitent conversion ou reconstruction documentée.

**Limite du contrôle :** les 11 PNG sont inspectés visuellement, mais la correspondance précise de chaque fragment avec les pages de la démonstration, l'assemblage des écrans et le rendu mobile restent à valider.


## Contrôle des fenêtres de dialogue — inventaire du dépôt

Cinquième lot : `assets/ui/galar/montmoguri/graphics/text_window/`.

Le dépôt contient 4 fichiers dans cette famille :
- `message_box.png` : candidat de cadre de dialogue principal ;
- `name_box.png` : candidat de cartouche de nom/intervenant ;
- `swsh/1.png` : ressource graphique complémentaire de la variante Sword/Shield ;
- `message_box.bin` : données graphiques du moteur GBA source, à ne pas charger directement dans la version web/Android.

**Décision provisoire :**
- Garder `message_box.png`, `name_box.png` et `swsh/1.png` comme candidats à examiner et adapter.
- Prévoir une fenêtre de dialogue redimensionnable, le nom du personnage si nécessaire, le texte français, les choix de réponse, l'indicateur de suite, et les états de progression/attente.
- Vérifier la lisibilité sur téléphone, le contraste, les marges, la vitesse d'affichage du texte et la zone tactile.
- Ne pas considérer ces images comme un système de dialogue complet : elles ne fournissent ni texte, ni logique de conversation, ni navigation entre choix.

**Contrôle visuel effectué :** les trois PNG ont été ouverts. `message_box.png` mesure 40 × 40 px, `name_box.png` 40 × 24 px et `swsh/1.png` 24 × 24 px. Le cartouche de nom présente une bordure verte et un intérieur sombre. Ces fichiers restent des fragments à assembler, pas un système de dialogue complet. Le BIN n'est pas directement exploitable sur navigateur/Android.


## Contrôle du menu commun — inventaire du dépôt

Sixième lot : `assets/ui/galar/montmoguri/graphics/interface/` et son sous-dossier `swsh/`.

Le dossier principal contient :
- `std_menu.pal` : palette de couleurs au format source.

Le sous-dossier `swsh/` contient 5 PNG :
- `category_icons.png` : candidat pour les icônes de catégories ;
- `cursor.png` : candidat pour le curseur de navigation ;
- `quantity_frame.png` : candidat pour le cadre d'affichage des quantités ;
- `spinner_arrow.png` : candidat pour les flèches d'un réglage à incrémentation ;
- `status_icons.png` : candidat pour les icônes d'état.

**Décision provisoire fondée sur les noms et chemins uniquement :** conserver ces cinq images comme candidates à l'examen. Elles pourraient servir à plusieurs menus communs (catégories, sélection, quantité, réglages et états), mais leur apparence, leur contenu exact, leurs dimensions et leur découpage n'ont pas encore été vérifiés. Ne pas présumer que les icônes couvrent tous les états ou toutes les catégories nécessaires au jeu.

La palette `std_menu.pal` est une donnée de couleur issue du format source. Ne pas la charger directement comme ressource web/Android ; extraire ou reconstruire les couleurs dans notre propre pipeline graphique.

**Contrôle visuel effectué :** les cinq PNG ont été récupérés, décodés et ouverts. Leurs dimensions et observations sont consignées dans `gen8/menus/README.md`. Ce sont de petites ressources communes, pas un écran de menu complet.

Pour Sunset Arise, le menu commun devra être reconstruit avec navigation clavier/manette et tactile, états de focus/sélection cohérents, textes français et zones tactiles adaptées au téléphone. Ces images ne constituent pas à elles seules un système de menus complet.


## Contrôle du HUD — présence des ressources dans le dépôt

Septième lot : recherche d'une famille dédiée au HUD dans `assets/ui/galar/montmoguri/graphics/`.

**Résultat du contrôle : aucun dossier HUD dédié n'est présent** parmi les familles graphiques importées (`bag`, `fonts`, `interface`, `map_popup`, `party_menu`, `pokemon_storage`, `summary_screen`, `text_window`, `types`). Le dossier `assets/ui/` ne contient actuellement que la branche `galar/` pour cette interface.

Une ressource voisine existe dans `assets/ui/galar/montmoguri/graphics/map_popup/swsh.png` :
- `swsh.png` : image de popup de carte, identifiée par son chemin et son nom. Elle peut être examinée pour un éventuel affichage contextuel de carte, mais ne doit pas être considérée comme un HUD d'exploration complet.

**Décision :** ne pas déclarer le HUD Galar disponible ni validé. Il manque, dans l'inventaire actuel, des éléments identifiés pour l'affichage permanent en exploration : panneaux/indicateurs de zone, objectifs ou notifications, raccourcis d'actions, états contextuels et autres informations de jeu. Cette liste décrit les besoins à concevoir, pas des fichiers constatés dans le pack.

Le HUD de Sunset Arise devra être conçu séparément pour l'écran de jeu, en tenant compte de la lisibilité mobile, du tactile, de la possibilité de masquer/réduire certains éléments et de la cohérence avec le pixel art retenu. La popup de carte reste un composant distinct.

**Limite du contrôle :** recherche effectuée par inventaire des dossiers et fichiers du dépôt. Aucun élément de HUD n'a été visualisé, car aucune famille dédiée n'a été trouvée.


## Contrôle visuel — ressource de popup de carte

Huitième lot : `assets/ui/galar/montmoguri/graphics/map_popup/swsh.png`.

Le dossier `map_popup/` contient un seul fichier : `swsh.png`. Le PNG a été ouvert et observé. Ses dimensions sont de **112 × 32 pixels**. Il présente un élément horizontal rouge/rose avec des bandes diagonales plus claires sur la gauche et une zone unie sur la droite.

**Décision de projet :** cette ressource appartient à la famille d'interface Galar que le propriétaire du projet souhaite reprendre dans Pokémon Sunset Arise. Elle est conservée comme ressource de cette interface, sans réduire ni imposer son rôle à un simple bandeau décoratif ou contextuel.

Le nom du dossier indique une association avec les popups de carte, mais le seul PNG ne permet pas de reconstituer à lui seul l'écran, le comportement, les éléments voisins ou le contexte d'affichage de l'interface d'origine. Il faut retrouver et examiner la composition d'origine avant de conclure sur son usage précis. L'objectif est de reprendre l'interface correspondante, puis de l'adapter techniquement au jeu et aux écrans web/mobile sans en changer arbitrairement le rôle visuel.

**Contrôle visuel effectué :** 1 PNG, 112 × 32 pixels. Apparence vérifiée ; fonction et composition complète de l'écran non encore établies.

## Compatibilité technique

| Format / famille | Résultat | Suite nécessaire |
|---|---|---|
| PNG | Ressources présentes ; 8 PNG du sac et 6 PNG de l'équipe inspectés visuellement. PC (31 PNG), résumé (11 PNG), dialogues (3 PNG) et menu commun (5 PNG) inspectés visuellement ; HUD dédié absent ; aucun dossier HUD dédié trouvé. | Examiner visuellement les PNG du PC, des wallpapers, du résumé, des dialogues et du menu commun : dimensions, transparence, découpage, qualité et cohérence. Concevoir séparément le HUD absent du pack. |
| BIN | Données graphiques du moteur GBA source. | Ne pas charger directement dans navigateur/Android ; reconstruire ou convertir avec procédure documentée. |
| PAL | Palettes de couleurs du moteur GBA source. | Extraire/reconstruire les couleurs dans le format de rendu du jeu. |
| Sac / équipe / PC / résumé / dialogues / menu commun | Familles présentes ; sac et équipe inspectés visuellement, PC, résumé, dialogues et menu commun inventoriés par noms/chemins seulement. | Refaire logique et interactions dans notre interface ; terminer l'inspection visuelle. |
| Polices | Chiffres et flèches présents. | Ce n'est pas une police complète ; contrôler les caractères français et choisir une police complète. |

Conclusion technique : ressources graphiques utilisables comme références et sources à adapter ; pack non compatible « prêt à lancer » avec une application web/Android. Aucun script, plugin ou moteur de Montblanc n'est importé dans ce dossier de ressources.

## Points de vigilance propres à Pokémon Sunset Arise

- Interface lisible sur téléphone et utilisable au tactile.
- Pixel art net, sans flou de redimensionnement.
- La Téracristallisation est exclue : `tera_types.png` est exclu de la sélection active.
- Les éléments Dynamax/Gigamax du pack ne sont pas automatiquement approuvés.
- Les icônes d'objets PokéSprite restent dans `assets/items/pokesprite/`, sans duplication.
- Les sprites PC Pokémon restent dans `assets/pokemon/box/`, sans duplication.

## Contrôle restant avant validation finale

1. Terminer la comparaison fonctionnelle du sac avec les trois images de démonstration Montmoguri répertoriées ; les captures elles-mêmes ne sont pas encore inspectées directement.
2. Comparer les compositions PC, résumé, équipe et dialogues avec leurs démonstrations, sans prétendre à une validation pixel par pixel lorsque les images ne sont pas accessibles.
3. Spécifier les interactions tactiles et les adaptations responsive écran par écran ; définir le HUD séparément, car aucun dossier dédié n'a été trouvé.
3. Déterminer précisément quelles planches sont conservées, adaptées ou écartées.
4. Reconstituer les composants nécessaires sans dépendre du moteur GBA.
5. Vérifier les écrans sur téléphone : lisibilité, zones tactiles et pixel-perfect scaling.
6. Enregistrer les crédits et la provenance avec chaque lot conservé.

## Statut

**RÉFÉRENCE GALAR RETENUE — SAC, ÉQUIPE, PC (31 PNG), RÉSUMÉ (11 PNG), DIALOGUES (3 PNG), MENU COMMUN (5 PNG) ET POPUP DE CARTE INSPECTÉS VISUELLEMENT — ÉCRANS COMPLETS ET PORTAGE WEB/ANDROID NON VALIDÉS — AUCUN HUD DÉDIÉ TROUVÉ DANS LE PACK — HUD À CONCEVOIR SÉPARÉMENT.**

Ce rapport ne certifie pas que chaque élément graphique est validé pour le jeu final.

## Validation de la direction visuelle par le propriétaire

Après consultation de la page de démonstration de la reproduction Montmoguri, le propriétaire de Pokémon Sunset Arise a confirmé que cette interface lui convient. **La reproduction Galar Sword/Shield est donc validée comme direction d'interface à reprendre dans le jeu.** Il ne s'agit pas de limiter la sélection à quelques composants isolés : l'objectif est de retrouver les écrans et leur présentation d'ensemble, dans la mesure permise par les ressources disponibles.

Référence consultée : [démonstrations des branches d'interface Montmoguri](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches).

Cette décision valide la direction visuelle générale, pas encore chaque fichier individuellement ni la compatibilité technique finale. Les mentions précédentes « inventorié » ou « non inspecté visuellement » restent exactes pour les ressources concernées. Elles indiquent le travail technique restant, et ne remettent pas en cause le choix du propriétaire. Le HUD absent du pack devra être traité séparément, en cohérence avec cette interface, sans prétendre qu'il est fourni par Montmoguri.


## Nouvelle décision — conserver Montmoguri et l'améliorer avec des captures de référence

**Décision du propriétaire — 22 décembre 2026 :** le pack d'interface Montmoguri / Montblanc déjà importé reste la base de l'interface de Pokémon Sunset Arise. Il ne sera pas remplacé par une interface reconstruite intégralement depuis des captures officielles. Les captures de Pokémon Épée / Bouclier servent à examiner les écrans d'origine, comparer les compositions et guider des améliorations ciblées du pack existant.

Cette décision remplace toute interprétation selon laquelle il faudrait abandonner Montmoguri au profit d'une reproduction indépendante basée uniquement sur des captures. Les éléments existants restent conservés ; les améliorations devront être justifiées par une comparaison écran par écran.

### Références visuelles collectées

| Écran / famille | Page de référence | Points à comparer |
|---|---|---|
| Menu principal | [Bulbagarden Archives — SwSh Menu](https://archives.bulbagarden.net/wiki/File:SwSh_Menu.png) | Disposition, grille, icônes, hiérarchie et barre d'aide. |
| Équipe | [Bulbagarden Archives — SwSh Party](https://archives.bulbagarden.net/wiki/File:SwSh_Party.png) | Liste de l'équipe, sélection, informations du Pokémon et zone de détails. |
| PC / stockage | [Bulbagarden Archives — Boxes SwSh](https://archives.bulbagarden.net/wiki/File:Boxes_SwSh.png) | Grille des boîtes, curseur, cadres, nom de boîte et organisation du stockage. |
| Résumé Pokémon | [Bulbagarden Archives — SS summary 1](https://archives.bulbagarden.net/wiki/File:SS_summary_1.jpg) ; [Battle-ready summary](https://archives.bulbagarden.net/wiki/File:Battle-ready_symbol_summary_screen_SwSh.png) | Pages, informations, statistiques, navigation et repères visuels. |
| Sac | [PokéKalos — Sac et interface](https://www.pokekalos.fr/jeux/switch/pokemonepeepokemonbouclier/articles-sac-et-interface-1520.html) | Catégories, onglets, inventaire et présentation des objets. |
| Combat | [NintendoSoup — Battle UI](https://nintendosoup.com/have-a-closer-look-at-pokemon-sword-and-shields-battle-user-interface/) | Position des informations alliées/adverses et commandes Fight / Pokémon / Bag / Run. |
| Dialogues | [Guide illustré Sword/Shield — page 58](https://pdfteca.com/wp-content/uploads/2024/12/Detonado-Sword-Shield.pdf#page=58) | Fenêtres de dialogue, cartouches de nom et fenêtres de choix. |
| Galerie officielle | [The Pokémon Company International — Sword / Shield screenshots](https://pokemon.gamespress.com/Pokemon-Sword-and-Pokemon-Shield/Focus/VG-Screenshots) | Captures de presse officielles pour compléter les références visuelles. |

### Ordre de comparaison recommandé

1. Sac et équipe : les ressources Montmoguri de ces deux familles ont déjà été inspectées visuellement ; les comparer aux captures de référence et noter les améliorations possibles.
2. PC et résumé : confronter les captures aux inventaires déjà établis, puis terminer l'inspection visuelle des PNG correspondants.
3. Menu principal, fenêtres de dialogue et combat : repérer les composants existants réutilisables et les écarts à combler.
4. HUD : le pack importé ne comporte pas de dossier HUD dédié identifié ; concevoir ce qui manque en cohérence avec Montmoguri et les références Galar, sans prétendre que ces éléments sont fournis par le pack.

### Règles de conservation

- Ne pas supprimer, remplacer ou déclasser une ressource Montmoguri uniquement parce qu'une capture officielle présente une variante différente.
- Ne pas réduire arbitrairement la fonction d'un écran ou d'un composant.
- Les captures servent de références de composition et de comportement ; elles ne fournissent pas le code interactif.
- Conserver les crédits et la provenance déjà documentés pour Montmoguri.
- Les captures du jeu officiel sont réservées à la documentation comparative tant que les droits de réutilisation/redistribution ne sont pas établis. Une mention « fair use » sur une page tierce n'est pas une autorisation de réutilisation pour le projet.

**Statut de cette étape :** références de menu, équipe, PC, résumé, sac, combat et dialogues identifiées en ligne et consignées. Cela ne signifie pas que chaque capture a déjà été comparée pixel par pixel aux fichiers du dépôt ; cette comparaison reste le travail de contrôle suivant.


## Comparaison initiale des écrans — sac et équipe


Cette étape commence la comparaison des ressources Montmoguri existantes avec les références visuelles de Sword/Shield. Elle ne remplace pas les ressources et ne constitue pas encore une validation finale de l'interface reconstruite.

### Sac

Références : [démo Montmoguri du sac](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches), [article illustré PokéKalos](https://www.pokekalos.fr/jeux/switch/pokemonepeepokemonbouclier/articles-sac-et-interface-1520.html), [documentation des neuf poches Sword/Shield](https://bulbapedia.bulbagarden.net/wiki/List_of_items_by_pocket_in_Pok%C3%A9mon_Sword_and_Shield).

- Les huit PNG du sac déjà visualisés fournissent des composants utiles : tuiles, état de sélection, argent, flèches de poches, poignée de défilement et bouton de sélection.
- L'écran complet doit encore être reconstitué : disposition des poches, liste d'objets, panneau de description, compteur et indications de commandes.
- Les neuf poches du jeu officiel sont un repère de comparaison uniquement ; la structure finale dépendra des objets et systèmes réellement présents dans Sunset Arise.
- Amélioration transversale : zones tactiles suffisamment grandes, sélection visible sans survol souris, navigation cohérente et rendu pixel art sans flou.

### Équipe Pokémon

Références : [démo Montmoguri du menu d'équipe](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches), [capture officielle de l'écran d'équipe](https://archives.bulbagarden.net/wiki/File:SwSh_Party.png), [description de l'écran de génération VIII](https://bulbapedia.bulbagarden.net/wiki/Party).

- Les six PNG déjà visualisés fournissent les tuiles, cadres de sélection, icônes de types, informations d'objet tenu et fenêtre de message.
- Sword/Shield présente l'équipe en une seule colonne et réserve le reste de l'écran au Pokémon sélectionné ou à ses capacités selon le contexte. Cette organisation est une référence à confronter à la démo Montmoguri, pas une raison de remplacer son apparence.
- Les données des six Pokémon doivent rester dynamiques ; leurs sprites viennent de la bibliothèque Pokémon centrale.
- Amélioration transversale : différencier clairement sélection et focus, rendre les commandes utilisables au tactile et maintenir la lisibilité des PV/statuts sur petit écran.

### Résultat de cette première comparaison

| Famille | Ressources existantes | Amélioration prioritaire | Statut |
|---|---|---|---|
| Sac | 8 PNG inspectés visuellement | Reconstituer et contrôler l'écran complet, puis ajuster navigation et lisibilité mobile. | Comparaison structurelle initiale |
| Équipe | 6 PNG inspectés visuellement | Vérifier la composition complète, les informations dynamiques et les états de sélection. | Comparaison structurelle initiale |

**Important :** aucune ressource n'a été remplacée, supprimée ou modifiée. Cette comparaison s'appuie sur les inventaires et contrôles visuels déjà consignés ainsi que sur les descriptions et captures accessibles depuis les références liées. Aucune comparaison pixel par pixel automatisée n'a été effectuée. Les captures officielles restent des références documentaires ; leur présence dans une archive ou sur un site tiers n'autorise pas automatiquement leur redistribution.


## Comparaison initiale des écrans — PC et résumé Pokémon

### PC / stockage

Références : [capture officielle Boxes SwSh](https://archives.bulbagarden.net/wiki/File:Boxes_SwSh.png), [galerie de captures Sword/Shield](https://archives.bulbagarden.net/wiki/Category:Pok%C3%A9mon_Sword_and_Shield_screenshots), [analyse illustrée des boîtes Galar](https://www.noseclub.bluwiikoon.art/swshboxes.shtml).

- Les ressources recensées couvrent les tuiles, le titre et les flèches de boîte, le curseur, les informations Pokémon, les marquages, les indicateurs et les fonds.
- La comparaison met en évidence les contrôles à terminer : composition de la grille, lisibilité des cases, contraste des fonds, panneau d'information, sélection et commandes tactiles.
- Les fonds thématiques du pack sont des options visuelles seulement. Ils ne doivent pas être associés automatiquement à une règle de combat.
- Le PC doit utiliser les sprites de la bibliothèque Pokémon centrale et les données réelles, sans dupliquer les images des espèces dans l'interface.

**Limite :** les PNG du PC et ses wallpapers n'ont pas été inspectés visuellement dans cette étape. Les observations sont fondées sur l'inventaire antérieur et les références externes.

### Résumé Pokémon

Références : [Résumé SwSh page 1](https://archives.bulbagarden.net/wiki/File:SS_summary_1.jpg), [Résumé SwSh page 2](https://bulbapedia.bulbagarden.net/wiki/File:SS_summary_2.jpg), [Résumé page de description](https://archives.bulbagarden.net/wiki/File:SS_summary_2_desc.png), [documentation de l'écran de résumé](https://bulbapedia.bulbagarden.net/wiki/Summary_screen).

- Les ressources Montmoguri recensées incluent tuiles, emplacements de capacités, flèches de pages et indicateurs de genre/shiny.
- Le résumé doit être organisé en pages distinctes pour les informations générales, statistiques, capacités et autres données retenues, avec navigation simple.
- Les informations doivent être dynamiques : nom, niveau, types, talent, objet tenu, statistiques et capacités.
- Les informations stratégiques (IV/EV) devront être intégrées selon les règles du jeu, sans surcharger la présentation.
- Les ressources Tera sont exclues. Les éléments Dynamax/Gigamax et concours restent hors sélection active tant que ces systèmes ne sont pas retenus.

**Limite :** les PNG du résumé n'ont pas été inspectés visuellement dans cette étape. La comparaison porte sur la structure et les fonctions visibles dans les références, pas sur une validation pixel par pixel.

### Résultat de cette deuxième comparaison

| Famille | Ressources Montmoguri | Amélioration prioritaire | Statut |
|---|---|---|---|
| PC | 31 PNG, 24 BIN, 1 PAL recensés dans la famille | Inspection visuelle des PNG, contrôle des fonds, puis comparaison de la composition complète. | Comparaison structurelle initiale |
| Résumé | 11 PNG, 11 BIN, 1 PAL recensés | Inspection visuelle des PNG, organisation des pages et contrôle de la lisibilité stratégique. | Comparaison structurelle initiale |

Aucune ressource n'a été remplacée, supprimée ou modifiée pendant cette comparaison. Les références de captures sont conservées à des fins documentaires ; leur disponibilité sur des archives tierces ne donne pas automatiquement le droit de les redistribuer.



## Comparaison initiale — menu principal, dialogues et combat

### Menu principal

Référence de composition : [capture du menu SwSh — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SwSh_Menu.png), à confronter à la [démo Montmoguri](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches).

- Les ressources communes déjà inventoriées comprennent curseur, icônes de catégories, cadre de quantité, flèches et icônes de statut.
- L'inventaire ne démontre pas qu'un écran complet de menu principal est fourni par le pack.
- Les entrées et leur ordre devront suivre les fonctionnalités réellement retenues dans Sunset Arise ; la capture officielle sert de référence de hiérarchie et de composition, pas de spécification fonctionnelle à recopier aveuglément.
- Les PNG du menu commun restent à inspecter visuellement. Aucune comparaison pixel par pixel n'est déclarée.

### Fenêtres de dialogue

Références : [démo Montmoguri](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches) et [guide illustré Sword/Shield](https://pdfteca.com/wp-content/uploads/2024/12/Detonado-Sword-Shield.pdf#page=58).

- Les fichiers repérés sont `message_box.png`, `name_box.png`, `swsh/1.png` et le fichier source `message_box.bin`.
- Les trois PNG n'ont pas encore été visualisés dans le cadre de cet audit ; leurs dimensions, transparences, marges et assemblage restent à confirmer.
- Le contrôle de l'écran complet doit couvrir dialogues longs, nom du locuteur, choix, indicateur de suite et lisibilité des textes français.
- Le fichier BIN est une donnée du moteur source, pas une ressource web/Android directement exploitable.

### Interface de combat

Références : [analyse illustrée de l'interface de combat Sword/Shield — NintendoSoup](https://nintendosoup.com/have-a-closer-look-at-pokemon-sword-and-shields-battle-user-interface/) et [démo Montmoguri](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches).

- Dans l'inventaire des familles importées, aucun dossier de ressources explicitement dédié à un écran de combat Galar complet n'a été identifié.
- Les éléments communs (cadres, icônes de statut/types, curseur et fenêtres) peuvent être évalués comme composants partagés, mais leur présence ne prouve pas que l'interface de combat est fournie.
- Le futur écran devra présenter clairement les informations des Pokémon, les commandes de combat, les capacités et leurs types, ainsi que les états de sélection/ciblage. Ces fonctions doivent respecter les règles de combat déjà documentées pour Sunset Arise.
- Ne pas ajouter Téracristallisation ; ne pas supposer que Dynamax/Gigamax fait partie du système. La référence visuelle Sword/Shield ne vaut pas validation de ces mécaniques.
- La composition de l'écran de combat Montmoguri doit encore être consultée dans la démo et comparée à la capture de référence avant de décider quels composants manquent.

### HUD d'exploration

Le contrôle antérieur n'a trouvé aucun dossier HUD dédié dans le pack. Le HUD d'exploration reste donc un travail distinct, à concevoir dans le langage visuel Montmoguri/Galar. La popup de carte existante est conservée sans lui imposer une fonction plus étroite que ce que sa source permet d'établir.

### Bilan du troisième lot

| Famille | Couverture identifiée | Limite actuelle | Statut |
|---|---|---|---|
| Menu principal | Éléments communs de menu | Écran complet non confirmé ; PNG communs non inspectés visuellement | À comparer |
| Dialogues | 3 PNG et 1 BIN recensés | PNG non inspectés visuellement ; logique absente des images | À comparer |
| Combat | Composants partagés potentiellement réutilisables | Aucun dossier de combat complet identifié | Couverture non confirmée |
| HUD exploration | Popup de carte distincte ; pas de dossier HUD dédié | HUD complet absent de l'inventaire actuel | À concevoir séparément |

Aucune ressource n'a été remplacée, supprimée ou modifiée. Ce lot est un contrôle de couverture et une comparaison documentaire, pas une validation graphique pixel par pixel. Les captures officielles restent des références documentaires soumises à leurs propres conditions de droits.


## Inspection visuelle supplémentaire — éléments PC, résumé et menus communs

Cette passe a ouvert les fichiers PNG suivants directement depuis les octets récupérés du dépôt :

| Famille | Fichier | Dimensions | Observation / limite |
|---|---|---:|---|
| PC | `pokemon_storage/swsh/box_title_frame.png` | 32 × 80 px | Fragment étroit de cadre avec liseré vert ; pas un écran complet ni un bandeau complet à lui seul. |
| Résumé | `summary_screen/swsh/move_slot.png` | 32 × 80 px | Élément vertical de case/cadre de capacité ; ne constitue pas la page des capacités complète. |
| Menu commun | `interface/swsh/category_icons.png` | 16 × 48 px | Bande d'icônes compacte. |
| Menu commun | `interface/swsh/cursor.png` | 16 × 16 px | Curseur directionnel compact. |
| Menu commun | `interface/swsh/quantity_frame.png` | 64 × 64 px | Tuile carrée orange ; rendu final à confirmer en assemblage. |
| Menu commun | `interface/swsh/spinner_arrow.png` | 16 × 8 px | Petite flèche de réglage. |
| Menu commun | `interface/swsh/status_icons.png` | 32 × 72 px | Bande verticale d'indicateurs de statut. |
| Dialogue | `text_window/message_box.png` | 40 × 40 px | Petite ressource en tuiles/couleurs, pas une fenêtre complète. |
| Dialogue | `text_window/swsh/1.png` | 24 × 24 px | Petite ressource carrée ; rôle précis à confirmer dans son assemblage. |

Le fichier `text_window/name_box.png` a été récupéré, mais n'a pas pu être décodé correctement lors de cette inspection ; il reste à vérifier.

### Conclusion de cette passe

- L'inspection visuelle a avancé sur des composants du PC, du résumé, des menus communs et des dialogues.
- Les fichiers inspectés sont principalement des fragments/tuiles de très petite taille, pas des captures ni des écrans complets.
- Les planches principales du PC et du résumé, les autres PNG de ces familles et les wallpapers doivent encore être examinés.
- La démo Montmoguri reste nécessaire pour comprendre comment les fragments sont assemblés et pour comparer l'écran entier.
- Aucun élément n'a été supprimé, remplacé ou retouché. Les ressources restent dans leur emplacement d'origine.

**Statut actualisé :** quelques composants supplémentaires ont été inspectés visuellement ; le contrôle global de l'interface reste en cours et aucune famille complète n'est encore déclarée prête pour le moteur web/Android.


## Inspection visuelle — planches principales, cartouche de nom et wallpapers PC

Nouvelle passe effectuée directement sur les fichiers du dépôt :

| Famille | Fichier | Dimensions | Résultat du contrôle |
|---|---|---:|---|
| PC | `pokemon_storage/swsh/tiles.png` | 128 × 48 px | Planche horizontale de fragments/tuiles, pas un écran PC complet. |
| Résumé | `summary_screen/swsh/tiles.png` | 128 × 192 px | Planche verticale de fragments graphiques et indicateurs, pas une page complète. |
| Dialogue | `text_window/name_box.png` | 40 × 24 px | Petit cartouche arrondi à bordure verte et intérieur sombre ; fragment seulement. |
| PC | 20 fichiers `pokemon_storage/swsh/wallpapers/*.png` | Base : 128 × 24 px ; variantes typées : hauteur 8 px, largeurs variables de 24 à 112 px | Tous les motifs ont été ouverts ; bandes pixelisées décoratives, à répéter/assembler selon le rendu original. |

Les 20 wallpapers sont : base, Bug, Dark, Dragon, Electric, Fairy, Fighting, Fire, Flying, Ghost, Grass, Ground, Ice, Normal, Poison, Psychic, Rock, Steel, Stellar et Water. Leur inspection confirme une variété de motifs et de couleurs, mais pas encore leur répétition ni leur rendu final sur une boîte complète. Ils restent décoratifs ; les noms de types ne valident aucune mécanique associée.

### Bilan de progression de cette passe

- Les planches principales du PC et du résumé sont désormais ouvertes ; leur assemblage doit encore être compris avec la démonstration Montmoguri.
- Les trois PNG de dialogue recensés ont été ouverts, dont `name_box.png` qui était auparavant illisible.
- Les 20 wallpapers PC ont tous été ouverts et leurs dimensions contrôlées.
- Les ressources originales n'ont pas été modifiées, remplacées ou supprimées.
- Les écrans PC, résumé et dialogue ne sont toujours pas validés comme écrans complets ; aucune compatibilité navigateur/Android n'est certifiée.

**Prochaine étape de contrôle :** inspecter les PNG restants du dossier PC individuellement, puis poursuivre sur les autres familles en s'appuyant sur les captures de démonstration Montmoguri et les captures officielles Sword/Shield. La base Montmoguri reste conservée ; les captures officielles servent uniquement à guider les améliorations.


## Contrôle visuel terminé — PNG du PC Galar

Les 11 PNG du dossier `pokemon_storage/swsh/` et les 20 PNG de `pokemon_storage/swsh/wallpapers/` ont maintenant tous été récupérés et ouverts : **31 PNG sur 31 inspectés visuellement**.

Le dossier principal contient de petits éléments réutilisables : flèche de navigation 8 × 8, curseur 16 × 48, icônes de genre 8 × 32, indicateur shiny 8 × 8, tuile de sélection 32 × 32, planche de marquages 32 × 104, fragment de fenêtre 32 × 64, bande d'informations 128 × 24, libellés de statistiques 16 × 80 et planche de tuiles 128 × 48. Le cadre de titre 32 × 80 a également été inspecté dans la passe précédente.

Les 20 wallpapers sont des bandes pixelisées : le fond de base 128 × 24 et les variantes par type de hauteur 8 px (largeurs variables). Ils sont des décors candidats à répéter/assembler, pas des images de fond complètes. Leur rendu réel sur une boîte doit être confirmé avec la démo Montmoguri.

**Conclusion PC :** inventaire PNG et inspection individuelle terminés pour cette famille. Cela ne valide pas l'écran PC complet : la composition, le découpage des tuiles, la navigation et les interactions restent à comprendre dans la démo puis à adapter au tactile et au navigateur/Android. Les BIN/PAL ne sont pas considérés comme directement exploitables dans le moteur web.


## Contrôle visuel terminé — PNG du résumé Pokémon

Les 11 PNG du dossier `summary_screen/swsh/` ont maintenant tous été récupérés et ouverts : `tiles.png` (128 × 192), `move_slot.png` (32 × 80), `contest_hearts.png` (32 × 64), `dynamax_levels.png` (16 × 176), `gender_icons.png` (16 × 32), `gigantamax.png` (16 × 16), `heart.png` (8 × 56), `page_arrows.png` (32 × 8), `pokerus_cured_icon.png` (8 × 8), `shiny_icon.png` (8 × 8) et `tera_types.png` (16 × 336).

Les éléments de navigation, genre et shiny sont des candidats visuels ; l'indicateur Pokerus et les cœurs demandent une confirmation de fonction dans la démo. Les éléments concours, Dynamax et Gigamax restent hors sélection active ; les icônes Téra sont exclues, conformément aux décisions du projet.

**Conclusion résumé :** inventaire et inspection individuelle des 11 PNG terminés. Le découpage, l'assemblage des pages et la hiérarchie des informations doivent encore être confrontés à la démonstration Montmoguri. Les fichiers BIN/PAL ne sont pas validés pour chargement direct web/Android. Aucune page complète n'est déclarée prête.


## Comparaison des démonstrations Montmoguri et des captures officielles Sword/Shield

### Sources visuelles consultées

- Démonstrations Montblanc/Montmoguri regroupées sur la page de démonstration Team Aqua's Asset Repo : https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches — la section Montblanc présente des démonstrations distinctes du résumé, du menu équipe, du stockage PC, du sac et de la fenêtre de dialogue. La page décrit explicitement ces éléments comme des « demakes » des interfaces Sword/Shield.
- Capture officielle de menu : https://archives.bulbagarden.net/wiki/File:SwSh_Menu.png (1 919 × 1 079 px).
- Capture officielle du PC : https://archives.bulbagarden.net/wiki/File:Boxes_SwSh.png (1 280 × 720 px).
- Capture officielle du menu équipe : https://archives.bulbagarden.net/wiki/File:SwSh_Party.png (1 280 × 720 px).
- Capture officielle du résumé : https://archives.bulbagarden.net/wiki/File:SS_summary_1.jpg (1 280 × 720 px).

Ces captures sont des références visuelles de jeux Pokémon protégés ; elles ne sont pas importées dans le dépôt comme ressources réutilisables. Elles servent uniquement à guider l'analyse de composition et d'ergonomie.

### Observations comparatives confirmées

**Menu principal Sword/Shield**
- Organisation en grille de grandes icônes rondes, avec libellés sous chaque icône.
- Fond rouge à grands pans diagonaux ; élément sélectionné mis en avant par un contraste fort.
- Message contextuel en bas, commandes de validation/retour sur une barre noire inférieure.
- Pour Sunset Arise : conserver l'identité graphique Galar de Montmoguri, mais vérifier que la navigation et les libellés restent lisibles sur petit écran. Ne pas recopier les logos/marques du jeu officiel.

**Menu équipe**
- Liste verticale de six Pokémon à gauche, avec nom, sexe, PV et niveau visibles.
- Grande représentation du Pokémon sélectionné sur la partie droite.
- Les actions principales sont rappelées sur la bande inférieure ; l'accès aux boîtes est indiqué séparément.
- Pour Sunset Arise : vérifier la hiérarchie des informations et la taille des zones tactiles. Les données utiles (PV, niveau, état, objet tenu) doivent rester immédiatement lisibles ; la présentation doit fonctionner au tactile sans dépendre de boutons physiques Switch.

**Stockage PC**
- Trois zones fonctionnelles : équipe à gauche, grille de boîte au centre, fiche détaillée du Pokémon sélectionné à droite.
- Barre supérieure pour les modes/commandes de boîte et barre inférieure pour les actions contextuelles.
- La sélection est visible dans la grille ; le panneau latéral détaille espèce, niveau, types, PV, statistiques, talent, objet et capacités.
- Pour Sunset Arise : cette organisation est une référence de hiérarchie, pas une obligation de conserver trois colonnes fixes. Prévoir une disposition responsive sur téléphone, avec accès au détail du Pokémon sélectionné sans rendre la grille inutilisable.

**Résumé Pokémon**
- Navigation par onglets/icônes en haut de la zone gauche.
- Tableau d'informations en lignes sur la gauche (identité, type, Dresseur d'origine, ID, expérience, objet tenu et description).
- Grand visuel du Pokémon sur la droite, avec bandeau supérieur d'identité/niveau et commandes de page en bas.
- Pour Sunset Arise : garder les onglets et la séparation informations/illustration comme référence ; adapter les pages et les champs à nos mécaniques (pas de Téra, pas d'informations Dynamax/Gigamax actives).

### Décisions et limites

1. La reproduction Montmoguri reste la base visuelle retenue ; les captures officielles ne la remplacent pas.
2. Les captures servent à vérifier la composition, la hiérarchie, les informations affichées et les commandes, pas à justifier une copie pixel par pixel.
3. Les adaptations prioritaires à examiner sont la lisibilité mobile, les zones tactiles, les transitions entre vues, l'affichage responsive et la suppression des commandes propres à la manette Switch.
4. Les petits PNG inspectés précédemment sont des éléments à assembler ; cette comparaison n'établit pas à elle seule leur découpage technique ni leur compatibilité web/Android.
5. Les démonstrations Montmoguri de la page Team Aqua sont des références de rendu par famille. Il reste à rapprocher chaque capture de démo du PNG exact correspondant, sans attribuer de fonction non démontrée à un fragment.

**Statut de cette passe :** références officielles identifiées et comparaison fonctionnelle des menus principal, équipe, PC et résumé documentée. La revue visuelle détaillée des captures Montmoguri elles-mêmes doit encore être faite capture par capture ; aucun nouvel asset n'a été importé et aucune ressource originale n'a été modifiée.


## Rectification du niveau de preuve — captures de démonstration Montblanc

La page GitHub originale Feature Branches a été ouverte directement après la version miroir. Elle confirme les sections Montblanc suivantes : SwSh Summary Screen, SwSh Party Menu, SwSh Message Box et Party Menu PC Access, avec des images de démonstration nommées dans le contenu de la page. La version miroir et l'extraction textuelle de GitHub affichent toutefois uniquement les noms/alt-text des images (par exemple `swsh_summary_screen_demo_1`, `swsh_party_screen_demo_1`) sans rendre les captures elles-mêmes consultables dans ce flux. Le stockage PC et le sac sont bien répertoriés dans la version miroir de la page, mais leurs images ne sont pas non plus rendues par l'extraction consultée.

**Rectification importante :** la comparaison décrite plus haut des compositions PC/équipe/résumé doit être considérée comme une analyse de structure fonctionnelle des captures officielles et des descriptions de démonstration, et non comme une comparaison visuelle pixel par pixel des captures Montblanc. Les captures Montblanc n'ont pas encore été examinées visuellement une par une dans cette passe. Ne pas en déduire des détails de couleurs, de proportions ou de placement qui ne sont pas visibles dans les fichiers inspectés.

### Référence de démonstration à ouvrir manuellement si l'extraction d'images reste indisponible

Page originale GitHub (avec les images intégrées dans l'interface GitHub) : https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches

La page décrit explicitement les réalisations Montblanc comme des « demakes » des interfaces Pokémon Sword/Shield. Les images sont nommées pour le résumé (3), le menu équipe (3), le dialogue (1), l'accès PC depuis l'équipe (1) ; la version miroir répertorie également le stockage PC (3) et le sac (3). Les noms d'images identifient les captures à retrouver, mais ne constituent pas eux-mêmes une preuve visuelle de leur contenu.

**Statut :** comparaison visuelle directe Montblanc ↔ captures officielles en attente d'accès effectif aux images. Aucune nouvelle décision esthétique ni modification d'assets n'est prise sur la base de captures non vues.


## Avancement du workflow — documentation fonctionnelle Montmoguri

Les pages propres aux branches Montmoguri ont été consultées en complément de la page d'index. Elles apportent des informations fonctionnelles vérifiables, même lorsque les pièces jointes d'images ne sont pas rendues par le lecteur.

### Résumé Pokémon
Fonctions annoncées : couleurs de nature, affichage configurable IV/EV, icônes PSS, amitié, Gigamax et Téra, icônes de types SwSh, compteur d'éclosion, caractéristique sur la page mémo et fond animé défilant. Pour Sunset Arise, conserver comme pistes les informations de nature, IV/EV, types, œufs, mémo et fond animé ; exclure les affichages Téra/Gigamax. La source annonce une compatibilité avec la branche master de pokeemerald-expansion, version 1.15.0 (mise à jour du 8 mars 2026).

### Menu équipe et PC
La documentation confirme la possibilité de combiner le menu équipe avec le résumé, puis d'ouvrir le PC directement en mode déplacement depuis le menu équipe et de revenir à l'équipe en quittant le PC. Le raccourci de démonstration est associé à la touche R ; Sunset Arise devra proposer une commande tactile explicite. La documentation PC annonce une mise à jour vers Expansion 1.15.2 ; le menu équipe vers 1.15.0. Ces numéros décrivent les dépendances de la reproduction GBA, pas notre cible web/mobile.

### Captures de démonstration — état d'accès
Les pages dédiées exposent des pièces jointes GitHub nommées pour les trois captures du résumé, les trois du menu équipe et les trois du stockage PC. Un lien direct vers une pièce jointe a été identifié, mais le lecteur web et le téléchargement via la connexion GitHub ont renvoyé une erreur d'accès. Les captures elles-mêmes ne sont donc pas encore inspectées visuellement. Les observations précédentes ne doivent pas être présentées comme une comparaison pixel par pixel des démos Montmoguri.

### Décisions de conception conservées
- Montmoguri reste l'interface de base retenue.
- Les fonctions et parcours confirmés par la documentation peuvent guider les spécifications.
- Les captures officielles Sword/Shield sont des références de conception, pas des assets à importer.
- Aucun code moteur, plugin GBA, exécutable ou fichier non autorisé n'est importé.
- Prochaine étape : poursuivre l'inventaire des comportements documentés du sac et des dialogues, puis reprendre l'accès aux captures réelles lorsque les pièces jointes seront accessibles.


## Mise à jour — inspection directe des démonstrations du sac

La page [Feature Branches — Team Aqua's Asset Repo](https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches) répertorie trois GIF de démonstration du sac Sword/Shield de Montblanc. Les trois GIF ont été récupérés et ouverts directement pendant le contrôle du 22 décembre 2026.

Les deux démonstrations confirment visuellement la composition suivante : colonne verticale d'icônes de poches à gauche, nom de la poche active en haut, liste d'objets et quantités à droite, objet sélectionné et description dans un panneau inférieur. Les démonstrations montrent les poches « Items » et « Poké Balls », plusieurs sélections d'objets, les quantités et les descriptions correspondantes.

**Conséquence :** la fiche gen8/sac/README.md a été complétée avec les observations directes et les adaptations tactiles à prévoir. Le nombre et le classement définitifs des poches restent à décider selon les objets/mécaniques de Sunset Arise ; l'exemple Sword/Shield n'est pas une décision automatique.

**Limite :** les trois GIF observés ne valident pas tous les états, l'assemblage pixel-perfect, ni la compatibilité web/Android. La comparaison de composition est maintenant engagée, mais le contrôle complet de la démonstration reste en cours.


## Mise à jour — menu équipe et cohérence équipe / résumé / PC

La fiche `gen8/equipe/README.md` a été complétée avec une spécification tactile pour navigateur et Android. Elle précise les interactions attendues : sélection d'un membre, affichage des détails, menu d'actions contextuel, accès au résumé, accès PC en mode déplacement, retour à l'équipe et confirmations explicites.

La documentation Montmoguri du [SwSh Party Menu](https://github-wiki-see.page/m/montmoguri/pokeemerald-expansion/wiki/Sword-%26-Shield-Party-Menu) confirme qu'il s'agit d'un demake de l'écran d'équipe Sword/Shield, répertorie trois images de démonstration et documente les relations avec les branches résumé et PC. Les branches équipe et résumé sont annoncées comme combinables depuis le 29 mai 2026 ; le parcours PC peut revenir à l'équipe lorsqu'il a été ouvert depuis celle-ci.

La capture officielle [SwSh Party — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SwSh_Party.png) et la documentation de l'écran d'équipe de génération VIII servent de références structurelles : liste en colonne, Pokémon sélectionné et zone de présentation/détails. Elles ne doivent pas être confondues avec les images de démonstration Montmoguri.

**Limite d'accès aux images :** les trois images de démonstration du menu équipe sont répertoriées par les pages Montmoguri et Team Aqua, mais leur récupération directe a échoué pendant cette passe. Elles ne sont donc pas déclarées inspectées visuellement. Les six PNG locaux du menu équipe, eux, avaient déjà été ouverts.

### État documentaire corrigé

- Sac : les trois GIF Montmoguri ont été ouverts ; composition générale, poches, liste, quantités et panneau de description observés.
- Équipe : les six PNG locaux ont été ouverts ; parcours fonctionnel et adaptations tactiles documentés ; trois GIF de démonstration répertoriés mais non ouverts.
- PC : les 31 PNG (11 principaux et 20 wallpapers) ont été ouverts ; écran complet et assemblage non validés.
- Résumé : les 11 PNG ont été ouverts ; pages complètes et assemblage non validés.
- Dialogues : trois PNG ouverts ; assemblage complet non validé.
- Menu commun : cinq PNG ouverts ; écran complet non validé.
- HUD : aucun dossier HUD dédié n'a été trouvé dans le pack ; il reste à concevoir séparément, en cohérence avec la base Galar.

Les fiches PC et résumé ont été corrigées pour retirer leurs anciens paragraphes intermédiaires qui indiquaient à tort que les PNG n'avaient pas encore été inspectés ou donnaient un comptage incomplet.


## Mise à jour — spécifications tactiles PC et résumé

Les fiches PC et résumé ont été complétées par des spécifications tactiles pour navigateur et Android.

### PC
- Navigation tactile entre boîtes et sélection de cases sans dépendre du curseur GBA ou du survol souris.
- Déplacement par glisser-déposer facultatif, doublé d'un mode fiable « sélectionner puis déposer ».
- Confirmation avant échange/remplacement ambigu, annulation visible et aucune suppression silencieuse.
- Panneau d'informations consultable, marquages séparés, retour au contexte précédent.
- Adaptation portrait/paysage et zones tactiles agrandies.

### Résumé
- Pages accessibles par onglets tactiles, flèches et balayage horizontal facultatif.
- Organisation générale, mémo, statistiques, capacités et informations d'œuf.
- Retour au même écran et au même Pokémon après fermeture.
- Descriptions longues, IV/EV et valeurs doivent rester lisibles sur téléphone.
- Animation de fond à réduire/désactiver si elle gêne la lisibilité ou le confort.
- Téra exclu ; Dynamax/Gigamax et concours non retenus ; amitié et PSS encore à décider.

### Comparaison directe des images de démonstration

Les pages Montmoguri du résumé répertorient trois images de démonstration. Les liens ont été extraits et testés, mais les pièces jointes GitHub n'ont pas pu être téléchargées par l'intégration pendant cette passe. Elles ne sont donc pas déclarées vues. La page PC répertorie également trois démonstrations ; même limite d'accès direct. Les captures officielles Sword/Shield restent disponibles comme références distinctes :
- [Capture officielle équipe](https://archives.bulbagarden.net/wiki/File:SwSh_Party.png)
- [Capture officielle résumé](https://archives.bulbagarden.net/wiki/File:SS_summary_1.jpg)
- [Capture officielle PC](https://archives.bulbagarden.net/wiki/File:Boxes_SwSh.png)

Ces captures officielles ne remplacent pas l'inspection des démonstrations Montmoguri et ne prouvent pas que leur rendu pixel art ou leur assemblage sont identiques.

**État :** les spécifications tactiles PC et résumé sont documentées ; la comparaison des GIF Montmoguri PC/résumé reste en attente de récupération effective des images. Aucun moteur ni prototype web/Android n'a été commencé.

## Mise à jour — contrôle ciblé de la popup de carte

La fiche `gen8/menus/README.md` consigne maintenant le contrôle de `assets/ui/galar/montmoguri/graphics/map_popup/swsh.png` : PNG de 112 × 32 px, élément horizontal pixelisé à motif rouge/rose et diagonales sur la gauche.

**Précaution de conception :** son rôle exact n'est pas encore confirmé par une démonstration visuelle consultée. La ressource est conservée dans la famille Galar sans la qualifier arbitrairement de bandeau, de notification ou d'écran. Le contexte d'affichage, les états, la répétition éventuelle et l'interactivité restent à établir à partir d'une preuve de démonstration.

### État de cette passe

- Fiche des menus communs : contrôle tactile déjà documenté ; la popup de carte est désormais décrite séparément avec sa fonction laissée ouverte.
- Fiche dialogues : fragments PNG et adaptation tactile documentés ; la démonstration Message Box reste identifiée mais non inspectée visuellement.
- Les captures de démonstration Montmoguri non accessibles ne sont toujours pas considérées comme vues.
- Aucun asset source n'a été modifié ; aucun moteur ni prototype navigateur/Android n'a été commencé.

## Mise à jour — inspection visuelle des ressources typographiques

Les cinq PNG de `assets/ui/galar/montmoguri/graphics/fonts/` ont été récupérés depuis le dépôt et ouverts individuellement : deux petites planches de flèches descendantes et trois atlas de glyphes latins/chiffres de largeurs différentes.

Les atlas montrent des lettres, chiffres, ponctuation, symboles et plusieurs caractères accentués. Les variantes `narrow` et `narrower` sont visiblement plus condensées. Cette inspection confirme l'existence de ressources typographiques pixelisées, mais pas une police complète prête à l'emploi : la table de glyphes, les métriques, l'espacement et la couverture exhaustive du français restent à relever. Les deux planches de flèches ne sont pas déclarées animées ; leur fonction exacte reste à confirmer.

La fiche `gen8/polices/README.md` a été complétée avec les observations, les exigences françaises et les contrôles de compatibilité navigateur/Android.

**État de cette passe :** popup de carte documentée sans lui imposer de fonction non prouvée ; 5 PNG typographiques inspectés et documentés ; les ressources sources restent inchangées. Aucun moteur ni prototype web/Android commencé.

## Mise à jour — atlas des types de capacités

Le fichier `assets/ui/galar/montmoguri/graphics/types/swsh/move_types.png` a été récupéré depuis le dépôt et ouvert. Il s'agit d'une bande horizontale compacte de pastilles/libellés colorés représentant les types de capacités Pokémon. La fiche `gen8/icones/README.md` documente maintenant cette observation et les contrôles requis : ordre/indexation des types, découpage des cellules, correspondance avec les identifiants internes, lisibilité mobile et libellés accessibles.

Cette inspection confirme la présence d'un atlas graphique dédié, mais ne valide pas encore son découpage technique ni son intégration. Il ne faut pas le confondre avec les icônes de types Pokémon du résumé ou les éléments Téra exclus.

**État :** 1 atlas de types supplémentaire ouvert et documenté ; fichiers sources inchangés ; aucune intégration moteur/prototype effectuée.

## Mise à jour — inspection complémentaire des planches d'icônes

Cinq PNG supplémentaires ont été récupérés et ouverts individuellement :
- `interface/swsh/category_icons.png` : trois pictogrammes colorés en planche verticale ;
- `interface/swsh/status_icons.png` : bande verticale de petits indicateurs colorés et abréviations ;
- `party_menu/swsh/hold_icons.png` : deux pictogrammes superposés, dont le sens précis reste à confirmer ;
- `pokemon_storage/swsh/gender_icons.png` : deux symboles de genre rouge et bleu ;
- `pokemon_storage/swsh/shiny_icon.png` : petit indicateur étoilé turquoise/vert.

La fiche `gen8/icones/README.md` contient maintenant ces observations et leurs limites. Aucune fonction précise n'est déduite d'une icône seule lorsque son contexte d'affichage n'a pas été vérifié. Les zones tactiles et explications accessibles devront être plus grandes que les pixels natifs.

**État de cette passe :** 5 PNG d'icônes supplémentaires inspectés et documentés. Les correspondances/indexations exactes restent à confirmer ; aucun asset source modifié et aucun moteur/prototype commencé.

## Mise à jour — contrôle des fragments de dialogue et composants communs

Deux contrôles visuels complémentaires ont été réalisés depuis les PNG du dépôt :

- `text_window/swsh/1.png` a été ouvert : petit fragment carré clair à coins arrondis, 24 × 24 px selon l'inventaire. Son rôle exact n'est pas déduit de son apparence ; la fiche dialogues le conserve comme fragment à identifier par comparaison avec la démonstration.
- `interface/swsh/cursor.png` : chevron/pointeur vert vers la droite, 16 × 16 px.
- `interface/swsh/quantity_frame.png` : tuile carrée orange, 64 × 64 px ; son assemblage en cadre doit encore être testé.
- `interface/swsh/spinner_arrow.png` : chevron jaune vers le haut, 16 × 8 px.

Les deux autres PNG communs (category_icons.png et status_icons.png) avaient déjà été ouverts lors du contrôle précédent. Les cinq PNG de `interface/swsh/` sont donc maintenant inspectés individuellement. Les trois PNG de `text_window/` (dont `swsh/1.png`) sont également inspectés.

Les fiches `gen8/dialogues/README.md` et `gen8/menus/README.md` ont été mises à jour et relues après enregistrement. Les observations ne valident ni l'assemblage complet, ni les comportements, ni le portage navigateur/Android. La démonstration Message Box reste non accessible et n'est pas déclarée vue.

**État de cette passe :** 4 composants PNG supplémentaires ouverts (1 fragment de dialogue et 3 composants communs) ; aucune ressource source modifiée ; aucun moteur ni prototype commencé.

## Audit technique complémentaire — fichiers BIN et palettes PAL

L'arborescence réelle de `assets/ui/galar/montmoguri/graphics/` a été relue via l'API GitHub, sous-dossier par sous-dossier. L'inventaire historique de 122 fichiers se répartit en **71 PNG, 48 BIN et 3 PAL** (112 362 octets au total).

### Répartition des données non-PNG

Les 48 BIN se répartissent ainsi :
- sac : 5 BIN (`bg2`, `bg3`, `frame_money`, `frame_price`, `party_slots`) ;
- équipe : 7 BIN (`ability_box`, `bg_main`, `bg_scroll`, `move`, `move_empty`, `slot`, `slot_empty`) ;
- PC : 4 BIN (`bg1`, `bg2`, `choose_box_menu`, `mon_info`) ;
- wallpapers PC : 20 BIN associés aux 20 PNG de fonds ;
- résumé : 11 BIN (`bg2`, `bg3`, `box_ability`, `box_dynamax`, `box_held_item` et six données de pages) ;
- fenêtre de texte : 1 BIN (`message_box.bin`).

Total : 28 BIN de données d'interface + 20 BIN de wallpapers = 48 BIN. Ces fichiers sont conservés comme sources et ne sont pas considérés comme des images autonomes. Leur interprétation dépend des formats, indexations, tiles, tilemaps et conventions du moteur source. Leur contenu ne doit pas être injecté directement dans le navigateur ou Android.

### Palettes PAL ouvertes et contrôlées

Les trois fichiers PAL ont été lus :
- `interface/std_menu.pal` ;
- `pokemon_storage/swsh/markings.pal` ;
- `summary_screen/swsh/markings.pal`.

Chacun utilise le format texte **JASC-PAL**, version `0100`, avec 16 entrées RGB. Les deux palettes de marquages PC/résumé sont proches mais pas identiques : leurs premières entrées et certaines valeurs diffèrent. Il faut donc conserver leur association au module source au lieu de les fusionner arbitrairement. Les palettes peuvent être converties en données RGB/JSON/CSS de façon contrôlée, mais seulement après confirmation de leur indexation et de la manière dont les pixels PNG/BIN les référencent.

### Conséquences pour le portage web / Android

1. Les PNG autonomes restent les sources graphiques les plus directement réutilisables, sous réserve de découpage et d'assemblage.
2. Les 48 BIN nécessitent une analyse de format et une conversion explicite ; aucune compatibilité directe n'est validée.
3. Les 3 PAL sont lisibles comme palettes JASC à 16 couleurs, mais leur liaison aux ressources et leurs index doivent être conservés.
4. Ne pas convertir ou supprimer les originaux ; générer plus tard des sorties dérivées versionnées, avec script reproductible et rapport de validation.
5. Les tests devront comparer le rendu converti au rendu de référence, vérifier transparence, index couleur, dimensions, répétition des tuiles et netteté pixel art sur mobile.

**Statut :** inventaire des 122 fichiers recoupé par familles ; les 3 PAL ont été lus et identifiés ; les 48 BIN sont classés par module. Aucun convertisseur, aucune intégration et aucun prototype n'ont été lancés pendant cet audit.

## Mesure des tailles des BIN/PAL — contrôle de structure

Les tailles octet par octet ont été recoupées depuis les métadonnées GitHub pour les **48 BIN et 3 PAL**. Cette passe affine le classement sans prétendre décoder les formats binaires.

### BIN de 2 048 octets

Les fichiers de 2 048 octets sont :
- Sac : `bg2.bin`, `bg3.bin` ;
- Équipe : `bg_main.bin`, `bg_scroll.bin` ;
- PC : `bg1.bin`, `bg2.bin` ;
- Wallpapers PC : les 20 fichiers BIN, de `base.bin` à `water.bin` ;
- Résumé : `bg2.bin`, `bg3.bin`, `page_battle_moves.bin`, `page_conditions.bin`, `page_contest_moves.bin`, `page_info.bin`, `page_memo.bin`, `page_skills.bin`.

Ces tailles régulières suggèrent des blocs de données graphiques structurés, mais la taille seule ne permet pas d'affirmer s'il s'agit de tilemaps, de données compressées ou d'une autre structure. Il faudra examiner le format source et les fonctions de chargement avant de définir un convertisseur.

### BIN de tailles particulières

| Famille | Fichier | Taille |
|---|---|---:|
| Sac | `frame_money.bin` | 36 octets |
| Sac | `frame_price.bin` | 50 octets |
| Sac | `party_slots.bin` | 144 octets |
| Équipe | `ability_box.bin` | 52 octets |
| Équipe | `move.bin`, `move_empty.bin` | 28 octets chacun |
| Équipe | `slot.bin`, `slot_empty.bin` | 42 octets chacun |
| PC | `choose_box_menu.bin` | 72 octets |
| PC | `mon_info.bin` | 4 096 octets |
| Résumé | `box_ability.bin` | 200 octets |
| Résumé | `box_dynamax.bin` | 80 octets |
| Résumé | `box_held_item.bin` | 280 octets |
| Dialogue | `message_box.bin` | 84 octets |

Les petits fichiers peuvent représenter des métadonnées ou des arrangements de tuiles, mais cela reste une hypothèse jusqu'à lecture du code de chargement d'origine. `mon_info.bin` fait 4 096 octets ; il ne doit pas être assimilé à une image autonome sur la seule base de sa taille.

### Palettes

| Fichier | Taille |
|---|---:|
| `interface/std_menu.pal` | 180 octets |
| `pokemon_storage/swsh/markings.pal` | 161 octets |
| `summary_screen/swsh/markings.pal` | 154 octets |

Les tailles des fichiers PAL diffèrent, même si les palettes de marquages ont le même nombre d'entrées déclaré dans leur format texte. Conserver leurs octets originaux et leur association aux modules ; ne pas normaliser ni fusionner avant vérification des valeurs et de leur utilisation.

**Conclusion technique :** inventaire et tailles des 51 fichiers non-PNG (48 BIN + 3 PAL) mesurés. Les familles de 2 048 octets sont identifiées comme candidats à analyse de structures graphiques, mais aucun format interne n'est déclaré décodé. Le prochain vrai prérequis est de consulter le chargeur et les définitions de données de la source Montmoguri/pokeemerald-expansion pour établir les formats, puis d'écrire des tests de conversion sur des échantillons. Aucune conversion n'est lancée à ce stade.
