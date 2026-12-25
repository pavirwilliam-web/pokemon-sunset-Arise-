# Projet X — Prototype navigateur

**Projet X est un jeu indépendant, distinct de Pokémon Sunset Arise.** Ce prototype est hébergé dans le même dépôt uniquement pour des raisons pratiques.

## Lancer le prototype
Ouvre directement `index.html` depuis le dossier `projet-x/web/` dans un navigateur moderne, ou active GitHub Pages sur ce dossier via une publication de site si tu veux un lien jouable en ligne. Aucun moteur, compte Xogot, installation ou compilation n'est nécessaire.

## Ce qui est inclus
- Petite clairière en pixel art avec arbres, rochers et herbes.
- Personnage avec sprites directionnels issus d'une spritesheet.
- Déplacement au joystick tactile (mobile) et au clavier (flèches ou WASD).
- Bouton A / touche E pour interagir avec les éléments proches.
- Collisions simples et caméra qui suit le personnage.

## Ressources graphiques
- Personnage : Ninja Blue, spritesheet issue de [Pixel-Boy / Ninja Adventure](https://github.com/pixel-boy/NinjaAdventure), dossier `content/character/ninja_blue/sprite.png`.
- Décor : atlas issu de [Pixel-Boy / Ninja Adventure](https://github.com/pixel-boy/NinjaAdventure), fichier `content/map/tileset_village_abandoned.png`.
- Sol : atlas issu de [Pixel-Boy / Ninja Adventure](https://github.com/pixel-boy/NinjaAdventure), fichier `content/map/tileset_floor.png`.

Le pack Ninja Adventure est répertorié sous licence CC0 1.0 dans le catalogue communautaire [Free-Game-Dev-Assets](https://github.com/TMHSDigital/Free-Game-Dev-Assets/blob/main/catalog/2d/ninja-adventure.md). Les ressources originales sont conservées dans leurs fichiers PNG ; les découpes sont réalisées à l'affichage par le prototype.

## Limites connues de cette première version
Prototype de déplacement et d'interaction : pas encore de combat, d'inventaire, de sauvegarde ni de scénario. Les animations et les rectangles de découpe des éléments du décor restent à vérifier visuellement en exécution réelle.
