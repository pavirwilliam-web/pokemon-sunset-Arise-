# Environnements de combat — bibliothèque

Cette collection regroupe les fonds et sols de combat retenus depuis Pokémon Z et Re:Union DX. Elle est séparée des animations/effets de combat et des tilesets du monde.

## Import physique vérifié — 24 décembre 2026

**401 fichiers** copiés dans la bibliothèque en réutilisant leurs blobs Git source, sans modifier les originaux :

| Source | Fichiers retenus | Destination |
|---|---:|---|
| Pokémon Z — `interface/Battlebacks/` | 149 | `pokemon-z/` |
| Re:Union DX — `Graphics/Battlebacks/`, hors `unused/` | 154 | `reunion-dx/Battlebacks/` |
| Re:Union DX EBDX — `Graphics/EBDX/Battlebacks/`, PNG | 98 | `reunion-dx/EBDX/Battlebacks/` |
| **Total** | **401** | |

Le contrôle des arborescences source a identifié un 99e fichier dans le dossier EBDX : `battlebg/Test.gif`. Il s'agit d'un fichier de test et non d'un fond/sol retenu. Il reste dans la source originale, mais n'est pas copié dans la bibliothèque. C'est l'explication de l'écart entre l'ancien total de 402 entrées et les 401 fichiers retenus : aucune ressource de fond/sol manquante n'a été identifiée.

Le lot EBDX retenu contient `Teracristal.png`. Le fichier original est conservé ; il reste une ressource de référence réutilisable pour les antres de Méga Férox, avec adaptation ultérieure sur une copie.

## Provenance et intégrité

Le manifeste [ENVIRONNEMENTS_COMBAT_IMPORT.json](../../ENVIRONNEMENTS_COMBAT_IMPORT.json) fournit pour chaque fichier :
- le chemin source exact ;
- le chemin de bibliothèque ;
- la taille en octets ;
- le SHA Git du blob source, identique au blob réutilisé dans l'import ;
- la famille de classement.

Les blobs Git identiques garantissent que les copies importées ont exactement le même contenu binaire que les fichiers source. Aucun fichier dans `assets/` n'a été déplacé, renommé, modifié ou supprimé.

## Limites de cette étape

Ce travail porte uniquement sur la présence et le classement physique des fichiers. Il ne valide pas encore le rendu visuel, les dimensions utiles, les associations entre fonds et sols, ni la compatibilité avec le jeu. Aucun atlas, écran ou système de combat n'a été conçu.
