# Biome jungle — index des ressources candidates

**Biome retenu pour Pokémon Sunset Arise.** Les binaires restent dans leurs bibliothèques sources ; ce dossier les référence sans duplication.

## Résultat des inspections visuelles
- `assets/reunion-dx/library/Graphics/Tilesets/Unys.png` : planche composite avec fleurs, végétation générique, rochers, mobilier et bâtiments. Aucun ensemble de jungle tropicale distinct n'est confirmé.
- `assets/reunion-dx/library/Graphics/Tilesets/Outside.png` : grande planche composite d'extérieurs avec végétation, constructions et éléments urbains. Polyvalente, pas spécifique à la jungle.
- `haunted_woods_by_ekat99_deof84x-fullview2.png` : forêt dense sombre avec champignons et arbres verts/bleutés ; classée forêt hantée, pas jungle tropicale confirmée.

## Éléments génériques utilisables après extraction
- `Graphics/Autotiles/grass.png` et `herbes.png` — herbe et touffes génériques.
- `Flower1.png`, `Flowers1.png` et autres autotiles floraux — fleurs génériques.
- `Graphics/Characters/Object tree 1.png` — arbre feuillu générique.

## Éléments tropicaux encore manquants
Palmiers en grand nombre, lianes, fougères, grandes feuilles tropicales, racines apparentes, arbres de canopée et végétation dense. Le palmier du tileset Egypt est plutôt associé à l'environnement aride/antique et ne suffit pas à valider une jungle.

## Statut
Aucun tileset de jungle tropicale complète n'est confirmé à ce stade. Poursuivre la recherche dans les planches composites et les sprites individuels de décoration.


## Végétation cristalline — réserve spéciale

Les autotiles `Crystal_tree_flowing_day_A.png`, `Crystal_tree_flowing_day_B.png`, `Crystal_tree_flowing_nite_A.png` et `Crystal_tree_flowing_nite_B.png` ont été ouverts. Ils montrent des couronnes/feuillages verts lumineux le jour et des variantes bleu-gris la nuit, avec un aspect stylisé/cristallin.

**Classement :** végétation de forêt magique/cristalline avec variantes jour/nuit. Ce n'est pas une preuve de jungle tropicale (pas de palmiers, lianes ou grandes feuilles reconnaissables). Conserver dans la réserve de thèmes spéciaux et ne pas l'utiliser pour combler artificiellement le manque de jungle.


## Réinspection visuelle — forêt hantée

Source : `assets/reunion-dx/library/Graphics/Tilesets/haunted_woods_by_ekat99_deof84x-fullview2.png`.

La planche montre une forêt dense aux tons vert sombre et bleu-vert, des rangées de conifères, des champignons rouges, des troncs/rochers et des structures de pierre/maisons. **Classement :** forêt sombre/hantée, avec composants de conifères et de décor surnaturel. Elle peut alimenter la réserve forestière/étrange, mais ne constitue pas une jungle tropicale : pas de canopée de palmiers, lianes ou grandes feuilles tropicales identifiables.


## Premier passage visuel — planches Hoenn / Génération III

Sources ouvertes :
- `assets/reunion-dx/library/Graphics/Tilesets/hoenn_tiles.png`
- `assets/reunion-dx/library/Graphics/Tilesets/hoenn_2.png`
- `assets/reunion-dx/library/Graphics/Tilesets/hoenn inner.png`
- `assets/reunion-dx/library/Graphics/Tilesets/GEN III TILESET.png`

Les quatre planches sont des atlas composites très denses. À l'échelle globale, on distingue des familles de sols et bordures, des éléments d'eau, de végétation, de bâtiments et de décors intérieurs/extérieurs. Leur contenu n'est pas suffisamment lisible pour isoler avec certitude des palmiers, fougères, lianes, grandes feuilles ou arbres de canopée. Les planches sont donc enregistrées comme **candidates Hoenn polyvalentes**, sans les reclasser automatiquement en jungle.

**Décision :** pas de confirmation d'une jungle tropicale complète à partir de ce premier passage. Un examen par zones agrandies est nécessaire avant de référencer des sprites individuels. Ne pas compter les quatre planches comme quatre environnements ou quatre biomes distincts.


## Planches extérieures complémentaires — Unys et Outside

Planches ouvertes :
- `assets/reunion-dx/library/Graphics/Tilesets/Unys.png`
- `assets/reunion-dx/library/Graphics/Tilesets/Outside.png`
- `assets/reunion-dx/library/Graphics/Tilesets/Custom Outside tileset.png`
- `assets/reunion-dx/library/Graphics/Tilesets/Custom_Outside_tileset.png`

Constats au premier passage :
- `Unys.png` contient des sols, bordures, fleurs/buissons, rochers, clôtures, mobilier, bâtiments et arbres à feuillage arrondi. Végétation plutôt générique/tempérée ; aucune canopée tropicale, grande feuille ou liane n'est clairement identifiable à l'échelle globale.
- `Outside.png` est dominé par des constructions, façades, mobilier urbain et éléments d'extérieur, avec quelques composants végétaux. Il est surtout polyvalent/urbain.
- Les deux planches `Custom Outside...` ont une organisation très proche et regroupent des éléments de bâtiments, sols, mobilier et décor extérieur. Elles ne sont pas déclarées doublons exacts sans comparaison des fichiers.

**Classement :** ces planches restent des ressources d'extérieur polyvalentes ou urbaines, pas des preuves de jungle tropicale. Les arbres/fleurs visibles peuvent être référencés comme végétation générique après examen agrandi, mais ne doivent pas combler artificiellement le manque de plantes tropicales.


## Contrôle complémentaire des planches Hoenn et d'une île — 24/12/2026

Les aperçus globaux de `hoenn_tiles.png`, `hoenn_2.png`, `hoenn inner.png` et `GEN III TILESET.png` ont été réexaminés. Ce sont des atlas très longs et denses, regroupant des éléments de terrain, végétation, bâtiments, objets et intérieurs. À cette échelle, aucun ensemble clairement identifiable de palmiers, grandes feuilles tropicales, fougères ou lianes ne peut être isolé avec certitude. **Ils restent des candidats composites polyvalents** ; l'inspection par zones agrandies demeure nécessaire avant d'ajouter des éléments à l'index jungle.

La planche `assets/reunion-dx/library/Graphics/Tilesets/ilelointaine.png` a également été ouverte. Elle présente un assemblage de sols herbeux et sableux, végétation, arbres, mobilier et bâtiments de styles variés, dont des structures modernes. Elle constitue une **réserve d'île / extérieur habité à dominante littorale ou insulaire**, mais ne confirme pas une jungle tropicale complète : la présence d'arbres et de végétation ne suffit pas à identifier une canopée tropicale.

**Bilan inchangé :** aucun tileset de jungle tropicale complète n'est confirmé. Ne pas réaffecter artificiellement ces planches à la jungle pour combler le manque ; conserver leurs références dans les réserves polyvalentes et insulaires.
