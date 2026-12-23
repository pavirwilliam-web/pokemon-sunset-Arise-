# Bibliothèque — Interface

## Registre complet des fichiers de la bibliothèque

- [Inventaire complet de la bibliothèque Interface — 717 fichiers Galar + Pokémon Z](INVENTAIRE_COMPLET_BIBLIOTHEQUE_INTERFACE.md) — liste fichier par fichier, classement par famille et correspondance avec les sous-rubriques. Les binaires restent dans leurs dossiers sources canoniques.

## Référentiel général consolidé

- [Référentiel général de l’interface Sunset Arise](REFERENTIEL_GENERAL_INTERFACE_SUNSET_ARISE.md) — audit Galar/Montmoguri, complément Pokémon Z, couverture et manques identifiés.

## Référence graphique retenue — décision mise à jour

**Pokémon Royal est désormais la source principale de toutes les interfaces du jeu**, à l'exception de l'écran titre/démarrage et des battlegrounds/sols de combat. Pour ces derniers, conserver Pokémon Réunion (Re:Union DX) et Pokémon Z. Les ressources Galar/Montmoguri et Pokémon Z ne seront maintenues comme solutions de remplacement que pour les éléments UI absents de Royal. Voir [la décision de migration Royal](DECISION_MIGRATION_INTERFACE_POKEMON_ROYAL.md).

- [Contrôle de la sélection Galar](CONTROLE_INTERFACE_GALAR_MONTBLANC.md)
- [Inventaire et classement des ressources retenues](INVENTAIRE_INTERFACE_GALAR.md)
- [Crédits et provenance Montblanc](../../docs/third-party/montmoguri/IMPORT_SOURCE.md)
- [Crédits et provenance PokéSprite](../../docs/third-party/pokesprite/IMPORT_SOURCE.md)

## Où sont les fichiers ?

Conformément à l'organisation du projet, les binaires ne sont pas dupliqués dans la bibliothèque documentaire. Les fichiers sources restent dans `assets/` et les fiches de cette bibliothèque indiquent leur emplacement :

- Interface Pokémon Royal : `assets/ui/pokemon-royal/extracted-staging/` (staging incomplet à ce jour)
- Interface Galar historique : `assets/ui/galar/montmoguri/`
- Icônes d'objets pour le sac : `assets/items/pokesprite/`
- Sprites PC PokéSprite Gen 8 : `assets/pokemon/box/pokesprite/gen8/`

## Classement

- `gen8/sac/` : sac et poches.
- `gen8/equipe/` : menu de l'équipe et actions Pokémon.
- `gen8/pc/` : stockage et boîtes PC.
- `gen8/menus/` : éléments communs, menu et fenêtre de texte.
- `gen8/cadres/` : cadres, fenêtres et panneaux.
- `gen8/icones/` : icônes de statut, catégories et types.
- `gen8/polices/` : ressources graphiques de chiffres et flèches.
- `gen8/combats/` : interface de combat et commandes.


## Statut général

**Référence visuelle active décidée : Pokémon Royal, sous réserve de compléter l'extraction. Le staging actuel de 1 173 fichiers n'est pas encore une récupération exhaustive de tous les écrans.**

Le fait qu'un fichier soit importé ne signifie pas qu'il est déjà intégré au moteur navigateur ou Android. Les éléments GBA `.bin` et palettes `.pal` sont des données spécifiques à leur moteur d'origine et ne doivent pas être chargés directement comme des images web. Les PNG sont des sources graphiques à examiner et adapter avant intégration.

## Validation visuelle du propriétaire du projet

Le propriétaire de Pokémon Sunset Arise a consulté la page de démonstration des branches d'interface Sword/Shield de la reproduction Montmoguri et a confirmé que cette interface lui convient pour son jeu. Cette validation porte sur **la direction visuelle générale de la reproduction Galar** : elle est retenue comme interface de référence à reprendre dans Sunset Arise, et non comme une simple collection de petits éléments décoratifs.

- [Voir les démonstrations d'interface de la reproduction Montmoguri](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches)
- [Dépôt source Montmoguri](https://github.com/montmoguri/pokeemerald-expansion)

Cette validation ne signifie pas que tous les écrans et toutes les ressources ont déjà été inspectés individuellement, ni que le portage web/Android est terminé. Les ressources originales restent dans `assets/ui/galar/montmoguri/`; la bibliothèque conserve leur classement, leur provenance et cette décision. Les adaptations techniques devront préserver autant que possible l'apparence et la composition de l'interface de démonstration. Toute limitation ou absence de ressource sera signalée, sans redéfinir arbitrairement le rôle d'un écran.


## Références visuelles externes — Pokémon Épée / Bouclier

**Décision du propriétaire (22 décembre 2026) :** conserver le pack Montmoguri déjà importé comme base de l'interface. Les captures d'écran officielles et documentaires de Pokémon Épée / Bouclier servent uniquement à comparer les écrans et à identifier des améliorations à apporter à cette base. Elles ne remplacent pas le pack et ne justifient pas de reconstruire toute l'interface à partir de zéro.

### Galerie de références consultables

| Famille | Référence visuelle | Utilité pour le contrôle |
|---|---|---|
| Menu principal | [Capture du menu SwSh — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SwSh_Menu.png) | Composition générale, grille d'entrées et hiérarchie visuelle. Image annoncée en 1 919 × 1 079. |
| Équipe | [Écran Party — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SwSh_Party.png) | Colonne de l'équipe, sélection et panneau d'information. Image 1 280 × 720. |
| PC / boîtes | [Écran Boxes — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:Boxes_SwSh.png) | Grille de stockage, sélection et organisation des boîtes. Image 1 280 × 720. |
| Résumé Pokémon | [Résumé 1 — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:SS_summary_1.jpg) et [symbole de combat — Bulbagarden Archives](https://archives.bulbagarden.net/wiki/File:Battle-ready_symbol_summary_screen_SwSh.png) | Présentation des pages de résumé et des informations Pokémon. Première image 1 280 × 720. |
| Sac | [Sac et interface — PokéKalos](https://www.pokekalos.fr/jeux/switch/pokemonepeepokemonbouclier/articles-sac-et-interface-1520.html) | Catégories et organisation du sac. Page explicative illustrée. |
| Combat | [Aperçu de l'interface de combat — NintendoSoup](https://nintendosoup.com/have-a-closer-look-at-pokemon-sword-and-shields-battle-user-interface/) | Placement des informations Pokémon et des commandes de combat. |
| Dialogues | [Exemples de scènes et fenêtres de dialogue — guide illustré](https://pdfteca.com/wp-content/uploads/2024/12/Detonado-Sword-Shield.pdf#page=58) | Fenêtres de texte, noms des personnages et choix de dialogue. Le guide contient d'autres exemples à différentes pages. |
| Galerie officielle de presse | [The Pokémon Company International — captures Sword / Shield](https://pokemon.gamespress.com/Pokemon-Sword-and-Pokemon-Shield/Focus/VG-Screenshots) | Source officielle de captures et d'images promotionnelles ; les images disponibles ne montrent pas toutes des interfaces. |

### Méthode de comparaison

Pour chaque famille, comparer la capture de référence avec les ressources Montmoguri correspondantes dans `assets/ui/galar/montmoguri/`. Consigner les écarts, les éléments déjà satisfaisants, les améliorations possibles et les ressources manquantes. Ne modifier ni remplacer un élément du pack sans contrôle préalable.

**Droits et usage :** les captures d'écran du jeu officiel sont des références visuelles. Les pages Bulbagarden indiquent une revendication de fair use pour leurs captures ; cela ne constitue pas une autorisation générale de republier ces images ou d'en extraire des ressources dans le dépôt. La galerie de presse officielle est une source de consultation, pas une licence automatique pour tout usage. Conserver les liens comme références documentaires et vérifier les conditions avant toute redistribution d'images.

## Spécification de conversion

- [Spécification de conversion des ressources Galar Montmoguri](SPECIFICATION_CONVERSION_ASSETS_GALAR.md) — classification des 48 BIN en 38 tilemaps SmolTM et 10 blocs bruts U8, traitement des palettes et pipeline de validation prévu.


## Environnements de combat — ressources séparées de l'interface

Les fonds, sols, plateformes et couches de décor de combat sont documentés séparément des menus et fenêtres :
- [Inventaire et règles d'adaptation Phaser](ENVIRONNEMENTS_COMBAT/INVENTAIRE_ET_REGLES_PHASER.md)
- [Audit visuel préliminaire du 23 décembre 2026](ENVIRONNEMENTS_COMBAT/AUDIT_VISUEL_PRELIMINAIRE_2026-12-23.md)
- [Inventaire fichier par fichier (CSV)](ENVIRONNEMENTS_COMBAT/INVENTAIRE_ENVIRONNEMENTS_COMBAT.csv)
- [Matrice des compositions Re:Union DX et Pokémon Z](ENVIRONNEMENTS_COMBAT/MATRICE_COMPOSITIONS_REUNION_Z.md)
- [Audit EBDX : fonds, textures et éléments](ENVIRONNEMENTS_COMBAT/AUDIT_EBDX_FONDS_TEXTURES_ELEMENTS.md)
- [Propositions de compositions EBDX pour Phaser](ENVIRONNEMENTS_COMBAT/PROPOSITIONS_COMPOSITIONS_EBDX_PHASER.md)
- [Audit technique des images EBDX](ENVIRONNEMENTS_COMBAT/AUDIT_TECHNIQUE_EBDX_IMAGES.md)

Le premier audit a relevé un élément à traiter dans Pokémon Z (enemybaseMolino.png absent) et a classé le GIF EBDX Test.gif en révision, sans le promouvoir comme ressource active.
