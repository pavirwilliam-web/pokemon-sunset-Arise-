# Classement des environnements de combat — Pokémon Sunset Arise

> **Mise à jour du 24 décembre 2026 :** les fonds, plateformes, sols et éléments de décor de combat sont classés dans `bibliotheque/04_TILESETS/`, pas dans la bibliothèque Interface. Le lot physique retenu contient **401 fichiers** : 149 Pokémon Z, 154 Re:Union DX Essentials et 98 PNG EBDX. L'ancien total de 402 comptait aussi `Test.gif`, une animation de test exclue. Le manifeste faisant foi est [`ENVIRONNEMENTS_COMBAT_IMPORT.json`](../ENVIRONNEMENTS_COMBAT_IMPORT.json).

## Règle de classement

Les fonds de combat, plateformes/sols Pokémon, arrière-plans de scène et éléments de décor de combat constituent une catégorie distincte des interfaces de menus. Ils restent dans `04_TILESETS/fichiers/environnements-combat/`.

Ne pas les mélanger avec les sacs, équipes, PC/stockage, fenêtres de dialogue, Windowskins, icônes de navigation, icônes d'objets, transitions de menus ou éléments de pause.

## Sources et décomptes physiques

### Pokémon Z

Source originale : `assets/pokemon-z/interface/Battlebacks/`  
Bibliothèque : `fichiers/environnements-combat/pokemon-z/`  
**149 fichiers** : arrière-plans `battlebg*.png`, plateformes joueur `playerbase*.png` et plateformes adversaire `enemybase*.png`.

La matrice de noms relève 50 clés de terrain : 50 fonds, 50 plateformes joueur et 49 plateformes adversaire. La seule clé sans paire complète dans la source est `Molino`, pour laquelle `enemybaseMolino.png` est absent. Aucun faux fichier n'a été créé.

### Pokémon Re:Union DX — Battlebacks Essentials

Source originale : `assets/reunion-dx/library/Graphics/Battlebacks/`  
Bibliothèque : `fichiers/environnements-combat/reunion-dx/Battlebacks/`  
**154 fichiers** retenus hors du sous-dossier `unused/`.

Familles reconnues par nom :
- `*_bg.png` : fonds ;
- `*_base0.png` et `*_base1.png` : couches de plateforme/sol ;
- `*_message.png` : panneaux associés aux messages de combat.

Les variantes environnementales comprennent notamment terrain, forêt, grotte, ville, intérieur, neige, eau, sable et roche, avec certaines variantes jour/soir/nuit. Les groupes partiels sont conservés tels quels : ils ne constituent pas automatiquement des erreurs ou des fichiers manquants.

### Pokémon Re:Union DX — EBDX

Source originale : `assets/reunion-dx/library/Graphics/EBDX/Battlebacks/`  
Bibliothèque : `fichiers/environnements-combat/reunion-dx/EBDX/Battlebacks/`  
**98 PNG retenus** :
- `base/` : 4 textures ;
- `battlebg/` : 25 fonds PNG ;
- `elements/` : 69 éléments de décor et d'effets.

Le fichier `Test.gif` reste dans la source originale et est exclu de la bibliothèque, car il s'agit d'une animation de test.

## Ressource spéciale — Teracristal.png

`battlebg/Teracristal.png` est **conservé dans la bibliothèque** comme référence visuelle pour les futurs antres de Méga Férox, avec une inspiration de grottes/antres de Zelda. L'original doit rester intact ; toute adaptation se fera sur une copie dédiée. Sa présence dans la bibliothèque ne signifie pas que la mécanique de Téracristallisation est retenue dans Sunset Arise.

## Provenance et intégrité

Le manifeste physique donne, pour chacun des 401 fichiers, son chemin source, son chemin de bibliothèque, sa taille, son SHA Git et sa classification. Le contrôle des cinq dossiers de destination a confirmé :
- 401 entrées dans le manifeste ;
- 401 fichiers physiques ;
- aucun fichier manquant ou supplémentaire ;
- aucune divergence de taille ;
- aucune divergence de SHA Git.

Les sources originales sous `assets/` n'ont pas été modifiées.

## Statut des travaux

La phase actuelle consiste à remplir la bibliothèque et à conserver les références de provenance et de classement. La sélection artistique finale, les compositions, les règles de chargement, les adaptations et l'intégration moteur sont différées jusqu'à ce que la bibliothèque soit suffisamment complète et que les dossiers soient repris un par un.

Les anciennes études techniques/Phaser sont conservées sous [`archives/ETUDES_TECHNIQUES_DIFFEREES/`](archives/ETUDES_TECHNIQUES_DIFFEREES/) ; elles ne constituent pas des tâches actives.
