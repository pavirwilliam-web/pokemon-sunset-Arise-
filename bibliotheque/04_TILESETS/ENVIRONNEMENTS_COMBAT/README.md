# Environnements de combat — bibliothèque

Cette catégorie appartient à **04_TILESETS**, et non à la bibliothèque Interface. Elle rassemble les fonds, plateformes, sols et éléments de scène issus de Pokémon Z et Pokémon Re:Union DX.

## Import physique vérifié — 24 décembre 2026

**401 fichiers présents et vérifiés.**

| Source | Fichiers | Destination |
|---|---:|---|
| Pokémon Z — Battlebacks | 149 | `fichiers/environnements-combat/pokemon-z/` |
| Re:Union DX — Battlebacks Essentials | 154 | `fichiers/environnements-combat/reunion-dx/Battlebacks/` |
| Re:Union DX — EBDX | 98 | `fichiers/environnements-combat/reunion-dx/EBDX/Battlebacks/` |
| **Total** | **401** | |

Le contrôle physique a comparé le manifeste à l'ensemble des cinq sous-dossiers de destination : **401 entrées dans le manifeste, 401 fichiers présents, zéro fichier manquant, zéro fichier supplémentaire, zéro divergence de taille et zéro divergence de SHA Git**.

## Réconciliation de l'ancien total de 402

Le nombre historique de 402 comptait également `assets/reunion-dx/library/Graphics/EBDX/Battlebacks/Test.gif`. C'est une animation de test, pas un fond ou sol retenu. Elle reste dans la source originale et n'est pas copiée dans la bibliothèque.

Le dossier EBDX `battlebg/` contient 25 PNG retenus, dont `Teracristal.png`, plus le GIF de test exclu. La collection EBDX compte donc bien 4 textures `base/` + 25 fonds `battlebg/` + 69 éléments = 98 fichiers.

## Ressource spéciale conservée

`Teracristal.png` est conservé dans la collection comme référence visuelle pour les futurs antres de Méga Férox. Son original n'est pas modifié ; toute adaptation éventuelle se fera ultérieurement sur une copie.

## Documents de classement

- [Manifeste physique détaillé](../ENVIRONNEMENTS_COMBAT_IMPORT.json) — chemins source et destination, taille et SHA Git de chaque fichier.
- [Correction de l'ancien inventaire global](../../INVENTAIRE_COPIES_PHYSIQUES_CORRECTIONS.md) — explique pourquoi les anciens chemins `03_INTERFACE` ne font plus foi pour ces 401 ressources.
- [Inventaire des 401 ressources](INVENTAIRE_ENVIRONNEMENTS_COMBAT.csv).
- [Audit visuel préliminaire](AUDIT_VISUEL_PRELIMINAIRE_2026-12-23.md).
- [Audit des fonds, textures et éléments EBDX](AUDIT_EBDX_FONDS_TEXTURES_ELEMENTS.md).
- [Matrice des noms et groupes de fichiers](MATRICE_COMPOSITIONS_REUNION_Z.md).
- [Index des sources et règles de classement](INDEX_SOURCES_ET_REGLES.md).
- [Audits techniques des fichiers](AUDIT_TECHNIQUE_Z_REUNION_IMAGES.md) et [EBDX](AUDIT_TECHNIQUE_EBDX_IMAGES.md).
- [Études techniques/Phaser différées](archives/ETUDES_TECHNIQUES_DIFFEREES/).

## Éléments non terminés dans la bibliothèque

- Pokémon Z : la clé `Molino` ne possède pas de fichier `enemybaseMolino.png` dans la source recensée. La recherche dans le dépôt n'a trouvé aucune autre copie de ce fichier. C'est une absence dans la source, pas une erreur de copie ; aucun faux fichier n'a été créé.
- Re:Union DX : les 154 fichiers Essentials sont présents ; les groupes partiels et variantes restent documentés comme tels, sans créer artificiellement de combinaisons.
- EBDX : les 98 fichiers sont présents. Les rôles visuels précis de certains éléments restent à identifier.

## Limite de cette phase

Cette mise à jour confirme la présence, le classement et l'intégrité des fichiers. Elle ne sélectionne pas les futurs fonds du jeu, ne conçoit aucune composition et ne réalise aucune intégration Phaser. Les anciens documents d'étude technique sont conservés comme références différées, pas comme tâches en cours.
