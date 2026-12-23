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
| Sprite PC/équipe | 994/1 025 reliés automatiquement | 31 correspondances de noms à résoudre, pas 31 manques confirmés |

### Ressources Gen 9 (906–1025)

- 120/120 sprites PC normaux GameDataPacks présents.
- 120/120 sprites PC shiny GameDataPacks présents.
- Les quatre chemins GIF de combat sont maintenant présents pour les 14 espèces qui étaient auparavant signalées manquantes.
- Overworlds normal/shiny et cris présents par chemin pour les 120 espèces ; directions et qualité restent à contrôler.

### 31 associations PC à résoudre

Le générateur de fiches ne relie pas automatiquement les sprites pour : Deoxys, Wormadam, Giratina, Shaymin, Basculin, Darumacho, Viskuse, Moyade, Boréas, Fulguris, Démétéros, Keldeo, Meloetta, Némélios, Mistigrix, Exagide, Pitrouille, Banshitrouye, Zygarde, Plumeline, Lougaroc, Froussardine, Météno, Mimiqui, Salarsen, Bekaglaçon, Wimessir, Morpeko, Shifours, Paragruel et Enamorus.

Le problème peut provenir du nom de forme dans le Pokédex (par exemple `deoxys-normal`) alors que le fichier PokéSprite utilise le nom de base (`deoxys.png`). Il faut rapprocher ces noms avant de déclarer ces sprites manquants.

## Méga-Évolutions

- 93/93 icônes normales et 93/93 icônes shiny.
- 96/96 formes visuelles avec sprites statiques face/dos normal et shiny.
- 480/480 fichiers EBDX vérifiés par SHA-256 selon le rapport Méga.
- Les 16 GIF appartenant au propriétaire ont été intégrés à la bibliothèque ; ils couvrent quatre Méga-Pokémon avec les vues normales et shiny face/dos.
- Aucune forme Méga n'est actuellement signalée manquante dans la couverture des icônes et sprites statiques.
- Primo-Résurgence : icônes normales/shiny présentes (2/2 chacune) ; couverture de combat et animation à vérifier séparément.

## Conclusion

**Le dépôt possède des ressources candidates pour les 1 025 espèces, mais l'exhaustivité totale des Pokémon n'est pas encore certifiée.** Les principales tâches restantes sont les 31 associations PC, l'inventaire exhaustif des formes, la validation visuelle des animations 5G et des overworlds multi-directions, puis la vérification de l'intégration réelle au moteur.

La présence d'un fichier dans `assets/` ou dans la bibliothèque ne signifie pas automatiquement qu'il est conforme, animé correctement ou utilisable dans le jeu.

Rapports détaillés :
- `AUDIT_COUVERTURE_1025_ET_FORMES.md`
- `INDIVIDUELS/INDEX.json`
- `MEGA_COUVERTURE/COUVERTURE_MEGA_93_FORMES.md`
