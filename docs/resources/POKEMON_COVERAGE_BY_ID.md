# Contrôle de couverture par identifiant — ressources Pokémon

Date : 21 décembre 2026  
Branche : `main`  
Commit contrôlé : `fb09dfa3a981c9d916d2a2505cf0d2441acc1137`  
Arborescence Git : complète, non tronquée.

## Résultats corrigés

Le contrôle porte sur les fichiers de chaque sous-dossier et extrait les identifiants nationaux 1 à 1 025 lorsqu'ils sont présents dans le nom.

| Famille | Fichiers | IDs de base détectés |
|---|---:|---:|
| Showdown avant (racine) | 6 296 | 1 011 / 1 025 |
| Showdown arrière | 3 140 au total dans `back/` | 1 011 / 1 025 |
| Showdown avant shiny | 1 578 | 1 011 / 1 025 |
| Showdown arrière shiny | 1 570 | 1 011 / 1 025 |
| Overworld Gen 9 | 2 726 | 1 025 / 1 025 |

Les quatre ensembles Showdown présentent les mêmes **14 identifiants de base absents** :  
`990, 991, 992, 993, 994, 995, 1006, 1008, 1010, 1017, 1022, 1023, 1024, 1025`.

L'intersection des ensembles Showdown avant/arrière et normal/shiny est de **1 011 IDs**. Cela confirme une couverture uniforme sur les identifiants détectés, mais pas une validation visuelle de chaque animation ni des variantes de formes.

## PokéSprite : correction de méthode

Les sprites PC sont nommés par espèce (ex. `abomasnow.png`, `arcanine-hisui.png`) et non par numéro national. Une extraction numérique des noms ne permet donc pas de mesurer leur couverture par ID : le résultat « 0 » serait faux et ne doit pas être interprété comme une absence de sprites.

Répartition des fichiers :
- `regular/` : 1 352 PNG
- `shiny/` : 1 353 PNG
- `regular/female/` : 20 PNG
- `shiny/female/` : 20 PNG

Les répertoires contiennent notamment des Méga-Évolutions et des formes Alola, Galar et Hisui. Un mapping par noms canoniques/Pokédex est requis pour quantifier précisément leur couverture. Cette validation reste ouverte.

## Overworld : résultat

Le pack Scarlet/Violet contient au moins un fichier normal et un fichier shiny repérables pour les IDs 0001, 1000 et 1025. Le scan de nommage détecte les **1 025 IDs de base** dans le répertoire. Cela ne certifie pas encore les directions, animations, dimensions ou variantes spéciales de chaque espèce.

## Conclusion opérationnelle

1. Overworld : couverture de base des 1 025 IDs détectée ; compatibilité technique à contrôler.
2. Showdown : couverture de base détectée pour 1 011 IDs ; 14 IDs absents dans les quatre ensembles vérifiés.
3. PokéSprite : fichiers réguliers et shiny présents, mais couverture à calculer avec un mapping de noms, pas par extraction numérique.
4. Aucun asset déplacé ni modifié.

## Étape suivante

Créer un mapping fiable des noms PokéSprite vers les espèces nationales, vérifier les 14 absences Showdown et relever les dimensions/frames d'un échantillon représentatif avant toute intégration dans `bibliotheque/`.
