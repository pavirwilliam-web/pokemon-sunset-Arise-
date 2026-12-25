# Références de ressources confirmées par les scripts — Réminiscence V2.3

## Résultat de la passe 7

Workflow : [exécution 51830850199](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51830850199)  
Commit du workflow : `361e12e558c1333f45c9c19ef608fd26c57f0b3d`  
Artefact : `reminiscencia-audit-report` (rapport temporaire du workflow).

Le rapprochement automatisé a trouvé **338 références textuelles résolues**, provenant de **62 scripts**, vers **216 fichiers distincts** présents dans l'inventaire physique de l'archive.

- 309 références vers des PNG ;
- 29 références vers des GIF ;
- 0 chemin résolu absent de l'inventaire ;
- 0 référence conservée depuis un script dont le nom contient `PokeBattle_` : ces scripts sont limités aux fonds de combat, et aucune référence de fond de combat n'a été détectée dans cette passe.

## Répartition des fichiers distincts par dossier Graphics

| Dossier | Fichiers distincts référencés |
|---|---:|
| Pictures | 163 |
| Windowskins | 31 |
| Transitions | 12 |
| Titles | 6 |
| Characters | 3 |
| Icons | 1 |
| **Total** | **216** |

Ces nombres décrivent les chemins distincts reliés à des appels trouvés dans les scripts, pas le nombre total de ressources disponibles dans chaque dossier.

## Filtres appliqués

Le rapprochement :
- ne retient que des références commençant par `Graphics/` ;
- écarte les dossiers seuls, les chemins dynamiques et les références sans fichier physique correspondant ;
- exclut les répertoires manifestement dédiés aux ressources Pokémon (`Battlers`, `BattlersAlt`, `IconPoke`, `PokemonAmie`, `Moves`, `Attacks`) ;
- exclut les interfaces dédiées à l'équipe, au résumé, au stockage et au Pokédex Pokémon ;
- écarte les références identifiées comme éléments d'interface Pokémon ou de combat, notamment les images de types, marqueurs shiny, éléments de combat et transitions à Poké Ball ;
- limite les références issues des scripts `PokeBattle_` au dossier `Graphics/Battlebacks/`.

## Éléments à contrôler avant toute sélection

Une référence résolue prouve uniquement qu'un script cite un chemin et que le fichier correspondant existe dans l'archive. Elle ne prouve ni que le fichier est non-Pokémon, ni qu'il est adapté à Sunset Arise, ni qu'il est librement réutilisable.

Les familles suivantes demandent une vérification visuelle et fonctionnelle avant d'être classées comme candidates réutilisables :
- ressources de Pictures liées aux menus, cartes, aides, sauvegarde, boutiques et mini-jeux ;
- transitions et effets visuels, dont certaines animations peuvent avoir une fonction spécifique au jeu source ;
- titres et effets de titre ;
- éléments de progression ou d'interface qui peuvent être liés à des mécaniques Pokémon (par exemple évolution, capacités secrètes, badges ou Méga-Évolution) ;
- portraits et images de personnages : le mot « Shiny » dans un nom de fichier ne suffit pas à en faire un sprite Pokémon ; plusieurs références de ce lot désignent des personnages humains nommés ;
- les trois ressources de Characters référencées sont des ombres, pas un inventaire de sprites humains.

Les fonds de combat restent dans le périmètre autorisé, mais leurs dimensions, ancrages, boucles GIF, transparence et compatibilité moteur doivent être vérifiés séparément.

## Limites

- L'audit ne réalise pas d'inspection visuelle exhaustive des 216 fichiers.
- Il ne teste pas leur affichage dans un moteur différent.
- Il ne vérifie pas les droits d'auteur, les licences ou la portée des autorisations rapportées.
- Il ne copie ni ne publie les fichiers de l'archive dans le dépôt.
- Le rapport CSV détaillé et l'inventaire complet restent dans l'artefact GitHub Actions, avec une rétention limitée ; ce document conserve la synthèse méthodologique.

**Conclusion :** cette passe fournit une liste de références techniquement reliées à des fichiers présents. Elle constitue un index de candidats à examiner, pas une liste blanche d'intégration.


## Mise à jour

Ce document décrit la passe 7, conservée comme historique. La passe visuelle suivante, avec exclusions d'images Pokémon et planches de contrôle, est documentée dans [l'examen visuel initial](examen-visuel-premiere-passe.md). Pour les nombres et classifications les plus récents, utiliser ce dernier document.
