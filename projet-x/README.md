# Projet X — prototype indépendant

> **Projet X est un jeu indépendant, distinct de Pokémon Sunset Arise.** Il est hébergé dans le même dépôt GitHub uniquement pour des raisons pratiques d'organisation. Il ne fait pas partie de Pokémon Sunset Arise, ne reprend pas sa direction artistique, son scénario, ses données, ses mécaniques ni ses ressources.

## Prototype navigateur — version prioritaire

Le prototype jouable est maintenant dans **`projet-x/web/`**. Il fonctionne en HTML5/JavaScript, sans moteur à installer, sans Xogot et sans connexion à une application externe.

- Petite clairière pixel art avec arbres, rochers et végétation.
- Personnage issu d'une spritesheet GitHub, avec animation de marche sur quatre directions.
- Joystick tactile, bouton d'interaction et commandes clavier.
- Caméra de suivi et collisions simples.
- Ressources graphiques intégrées dans `projet-x/web/assets/`.

Pour consulter les fichiers : [ouvrir le prototype navigateur](web/).

## Ancien essai Godot

Les fichiers `project.godot`, `scenes/` et `scripts/` à la racine de `projet-x/` sont conservés comme essai technique secondaire. **Ils ne sont pas nécessaires pour utiliser la version navigateur.** Tu n'as pas besoin de Xogot.

## Ressources et crédits

Les ressources du prototype navigateur proviennent du dépôt [Pixel-Boy / Ninja Adventure](https://github.com/pixel-boy/NinjaAdventure). La fiche du pack dans le catalogue [Free-Game-Dev-Assets](https://github.com/TMHSDigital/Free-Game-Dev-Assets/blob/main/catalog/2d/ninja-adventure.md) indique la licence CC0 1.0. Les sources et fichiers utilisés sont détaillés dans `web/README.md`.

## État

Le code et les images sont enregistrés dans GitHub. La validation du rendu et du tactile sur un vrai navigateur mobile n'a pas encore été effectuée dans un appareil distant ; le prototype est conçu pour fonctionner dans un navigateur moderne.
