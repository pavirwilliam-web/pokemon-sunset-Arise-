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
