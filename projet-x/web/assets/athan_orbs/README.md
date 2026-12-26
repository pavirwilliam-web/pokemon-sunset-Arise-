# Athan — Orbes de transformation

Cette zone regroupe les ressources graphiques des transformations temporaires d'Athan dans Projet X.

## Transformations prévues

- [Climbing — Orbe d'Escalade](./climbing/README.md) — première transformation documentée.

## Règles communes

- Les animations d'Athan restent inchangées.
- Pendant une transformation, seule la représentation visuelle est remplacée ; la position, la direction, la caméra et les commandes restent pilotées par le personnage.
- Les ressources doivent être en PNG RGBA transparent, pixel art net, sans décor ni interface.
- Corps des orbes : cellule cible 32×32 px.
- Effets indépendants : cellule cible 64×64 px.
- Lecture des spritesheets : gauche à droite, puis haut en bas.
- Toute grille, cadence, origine et point d'ancrage doit être documenté.
- Ne pas considérer une ressource comme intégrée avant vérification réelle du fichier et de son chargement dans le prototype.

Les fichiers binaires PNG/GIF seront déposés dans les sous-dossiers correspondants. Les README servent de contrats de ressources et d'intégration.
