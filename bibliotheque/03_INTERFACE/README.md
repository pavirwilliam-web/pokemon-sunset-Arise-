# Bibliothèque — Interface

## Référence graphique retenue

La direction graphique de l'interface est **inspirée de Pokémon Épée / Bouclier (Galar), en pixel art**. Le pack Montblanc / montmoguri déjà importé sert de base de référence pour les écrans et éléments visuels ci-dessous.

- [Contrôle de la sélection Galar](CONTROLE_INTERFACE_GALAR_MONTBLANC.md)
- [Inventaire et classement des ressources retenues](INVENTAIRE_INTERFACE_GALAR.md)
- [Crédits et provenance Montblanc](../../docs/third-party/montmoguri/IMPORT_SOURCE.md)
- [Crédits et provenance PokéSprite](../../docs/third-party/pokesprite/IMPORT_SOURCE.md)

## Où sont les fichiers ?

Conformément à l'organisation du projet, les binaires ne sont pas dupliqués dans la bibliothèque documentaire. Les fichiers sources restent dans `assets/` et les fiches de cette bibliothèque indiquent leur emplacement :

- Interface Galar : `assets/ui/galar/montmoguri/`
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

## Statut général

**Sélection de référence enregistrée — adaptation technique et contrôle visuel écran par écran encore nécessaires.**

Le fait qu'un fichier soit importé ne signifie pas qu'il est déjà intégré au moteur navigateur ou Android. Les éléments GBA `.bin` et palettes `.pal` sont des données spécifiques à leur moteur d'origine et ne doivent pas être chargés directement comme des images web. Les PNG sont des sources graphiques à examiner et adapter avant intégration.

## Validation visuelle du propriétaire du projet

Le propriétaire de Pokémon Sunset Arise a consulté la page de démonstration des branches d'interface Sword/Shield de la reproduction Montmoguri et a confirmé que cette interface lui convient pour son jeu. Cette validation porte sur **la direction visuelle générale de la reproduction Galar** : elle est retenue comme interface de référence à reprendre dans Sunset Arise, et non comme une simple collection de petits éléments décoratifs.

- [Voir les démonstrations d'interface de la reproduction Montmoguri](https://github-wiki-see.page/m/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches)
- [Dépôt source Montmoguri](https://github.com/montmoguri/pokeemerald-expansion)

Cette validation ne signifie pas que tous les écrans et toutes les ressources ont déjà été inspectés individuellement, ni que le portage web/Android est terminé. Les ressources originales restent dans `assets/ui/galar/montmoguri/`; la bibliothèque conserve leur classement, leur provenance et cette décision. Les adaptations techniques devront préserver autant que possible l'apparence et la composition de l'interface de démonstration. Toute limitation ou absence de ressource sera signalée, sans redéfinir arbitrairement le rôle d'un écran.
