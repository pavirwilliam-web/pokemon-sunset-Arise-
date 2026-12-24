# Réserve de villages et de lieux habités

## Analog Studios — forestVillage_ v2.0 (CC0)

- Source inchangée : `assets/tilesets/environment/candidates/cc0/analog-studios-forest-village-v2/`.
- Provenance : `PROVENANCE.md` indique Kevin's Mom's House / Analog Studios, pack original ForestVillage_ et licence CC0 1.0 Universal. Crédit apprécié mais non obligatoire.
- Import source : 46 planches PNG et fichier original `- READ ME -.txt`.
- Grille annoncée : 16×16 pixels ; bâtiments et objets peuvent occuper plusieurs cases (16×32, 32×16, 32×32, etc.).
- Contenu décrit par la provenance : maisons en plusieurs palettes, boutiques, étals, tour de garde, objets de village, sols et objets intérieurs, livres, mobilier et structures associées.

### Planches inspectées visuellement

- `forestVillageObjects_.png` : mobilier/objets de village, tables et étals ou surfaces de présentation.
- `forestVillageStructures_ [stallsWatchtower].png` : étals de marché en plusieurs palettes et tour de garde surélevée.
- `buildings_/blueHouse_0_0.png` : maison à façade bleue, plusieurs états/variantes de façade.
- `buildings_/blueShop_0.png` : boutique bleue à plusieurs niveaux, avec enseigne/éléments latéraux.
- `interior_/interior_.png` : éléments de pièce intérieure, sol/murs, comptoirs, rayonnages et mobilier.
- `interior_/interiorObjects_.png` : meubles, tables, armoires, objets posés et variantes colorées.
- `interior_/books_.png` : étagères/livres en plusieurs palettes.
- `tableObjects_.png` : objets de table et marchandises.
- `stallObjects_.png` : petits objets destinés aux étals.
- `furnace_.png` : fourneau/foyer avec plusieurs états ou frames.
- `picnicBlanket_.png` : couverture de pique-nique et variante sombre/transparente.

### Informations d'animation et d'assemblage

Le fichier original du créateur précise :
- animations de 8 frames ;
- portes de clôture avec états fermé et ouvert dans les deux sens ;
- objets comme bouteilles et livres conçus pour être posés au-dessus d'autres tuiles ;
- certaines structures dépassent une tuile et peuvent entrer dans la bordure d'une planche.

Les frames doivent être conservées et documentées avec leur ressource d'origine. Ne pas interpréter chaque image répétée comme un bâtiment différent : certaines sont des états d'animation.

### Classement et limites

**Réserve de village/lieux habités**, distincte des cinq biomes principaux et distincte de la ville côtière Ovare. Potentiel pour hameaux forestiers, marchés, boutiques, avant-postes ou lieux habités secondaires. Ne pas décider que ces bâtiments seront utilisés à Ovare sans comparaison stylistique et fonctionnelle.

La présence du pack dans la bibliothèque et sa licence CC0 ne valent pas validation graphique ou technique pour le jeu. Garder les sources intactes ; toute adaptation future devra être créée dans un fichier séparé.

## Vérification exhaustive des 46 planches PNG

Le contenu du répertoire a été listé depuis GitHub : **46 PNG confirmés** (plus les deux fichiers de provenance/lecture). Les planches restantes de la famille `buildings_/` ont été ouvertes visuellement, et non simplement déduites de leur nom.

### Maisons — trois palettes et cinq gabarits

- Palette bleue : `blueHouse_0_0.png` à `blueHouse_4_1.png`.
- Palette verte : `greenHouse_0_0.png` à `greenHouse_4_1.png`.
- Palette rouge : `redHouse_0_0.png` à `redHouse_4_1.png`.
- Les suffixes `0` à `4` correspondent à cinq gabarits de façade/toiture visuellement distincts : façades compactes, maisons plus larges, et maisons à étage/volume supérieur. Chaque gabarit possède des fichiers suffixés `_0` et `_1`, qui affichent des séries répétées de la même façade ; les considérer comme états/frames ou variantes de feuille à vérifier, pas comme huit maisons différentes.
- Les trois palettes permettent de varier l'apparence d'un même ensemble architectural. Elles ne prouvent pas trois styles architecturaux indépendants.

### Boutiques

- `blueShop_0.png`, `blueShop_1.png`, `greenShop_0.png`, `greenShop_1.png`, `redShop_0.png`, `redShop_1.png`.
- Trois palettes (bleu, vert, rouge) et deux fichiers par palette. Les façades sont des bâtiments de boutique à plusieurs niveaux, avec panneau/enseigne latérale et plusieurs états répétés. Le détail exact de l'enseigne et sa fonction interactive ne sont pas documentés par le visuel seul.

### Résultat du contrôle

Les 46 fichiers du pack sont bien pris en compte dans l'index : bâtiments (36 planches : 30 feuilles de maisons et 6 feuilles de boutiques), intérieurs (4), objets/structures de village (4 autres planches racine), fourneau et couverture de pique-nique. Les planches de maisons et boutiques inspectées couvrent les palettes bleue, verte et rouge. Les fichiers sources sont conservés intacts.
