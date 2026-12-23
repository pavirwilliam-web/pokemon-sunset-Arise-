# État du rangement Pokémon — ressources candidates et disponibilité stricte

Date de mise à jour : 23 décembre 2026  
Branche : `main`

## État actuel

Le registre individuel contient **1 025 fiches**, couvrant toutes les entrées du Pokédex national.

| Famille de ressources | Chemins candidats présents | Ce que cela prouve |
|---|---:|---|
| GIF de combat | 1 025/1 025 ont au moins 4 chemins candidats | Présence des fichiers, pas validation visuelle/style |
| Overworld | 1 025/1 025 ont au moins 2 PNG candidats | Présence de fichiers, pas validation de toutes les directions |
| Cri | 1 025/1 025 ont au moins 1 OGG candidat | Présence du fichier, pas contrôle audio individuel |
| Sprite PC/équipe | 1 025/1 025 reliés après correction des alias | Les 31 correspondances de formes sont résolues ; fichiers normaux et shiny vérifiés |

### Ressources Gen 9 (906–1025)

- 120/120 sprites PC normaux GameDataPacks présents.
- 120/120 sprites PC shiny GameDataPacks présents.
- Les quatre chemins GIF de combat sont maintenant présents pour les 14 espèces qui étaient auparavant signalées manquantes.
- Overworlds normal/shiny et cris présents par chemin pour les 120 espèces ; directions et qualité restent à contrôler.

### Correction des 31 associations PC

Les 31 cas ont été résolus par alias explicites entre les slugs de formes du Pokédex et les noms de base PokéSprite. Pour chacune des 31 espèces, les fichiers PC normaux et shiny ont été vérifiés dans `assets/pokemon/box/pokesprite/gen8/regular/` et `assets/pokemon/box/pokesprite/gen8/shiny/`, puis reliés à la fiche individuelle. Le générateur `scripts/pokemon/build_individual_resource_library.py` contient désormais la table d'alias afin d'éviter que le problème réapparaisse.

## Méga-Évolutions

- 93/93 icônes normales et 93/93 icônes shiny.
- 96/96 formes visuelles avec sprites statiques face/dos normal et shiny.
- 480/480 fichiers EBDX vérifiés par SHA-256 selon le rapport Méga.
- Les 16 GIF appartenant au propriétaire ont été intégrés à la bibliothèque ; ils couvrent quatre Méga-Pokémon avec les vues normales et shiny face/dos.
- Aucune forme Méga n'est actuellement signalée manquante dans la couverture des icônes et sprites statiques.
- Primo-Résurgence : icônes normales/shiny présentes (2/2 chacune) ; couverture de combat et animation à vérifier séparément.

## Conclusion

**Le dépôt possède des ressources candidates pour les 1 025 espèces, mais l'exhaustivité totale des Pokémon n'est pas encore certifiée.** Les principales tâches restantes sont l'inventaire exhaustif des formes, la validation visuelle des animations 5G et des overworlds multi-directions, puis la vérification de l'intégration réelle au moteur.

La présence d'un fichier dans `assets/` ou dans la bibliothèque ne signifie pas automatiquement qu'il est conforme, animé correctement ou utilisable dans le jeu.

Rapports détaillés :
- `AUDIT_COUVERTURE_1025_ET_FORMES.md`
- `INDIVIDUELS/INDEX.json`
- `MEGA_COUVERTURE/COUVERTURE_MEGA_93_FORMES.md`
