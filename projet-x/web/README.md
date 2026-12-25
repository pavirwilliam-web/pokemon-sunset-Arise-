# Projet X — Prototype géométrique navigateur

**Projet X est indépendant de Pokémon Sunset Arise.** Il est hébergé dans le même dépôt uniquement pour des raisons pratiques.

## Prototype actuel
- Personnage et décor dessinés avec des formes géométriques simples, sans anciens sprites ni ressources externes.
- Monde de test avec arbres, rochers et plans d'eau.
- Joystick tactile repositionnable à chaque appui dans toute la moitié gauche de l'écran.
- Commandes clavier : flèches ou WASD ; interaction clavier avec E ou Espace.
- Caméra qui suit le personnage dans une carte plus grande que l'écran.
- Collisions avec les troncs des arbres, les rochers, les plans d'eau et les limites de la carte. Le feuillage reste traversable.
- Bouton A pour identifier l'élément le plus proche.
- Bouton DASH : un appui déclenche une très courte accélération, puis une course moins rapide. La course continue uniquement tant que le joueur se déplace ; relâcher le joystick arrête la course et ramène à la marche.
- Énergie maximale de 60, consommée à 42 unités/s pendant le déplacement en course et rechargée à 30 unités/s hors course.
- Jauge circulaire verte cachée au repos et visible uniquement pendant la course.

## Architecture des futurs graphismes
Le rendu est séparé des données du monde et des contrôles. Les formes géométriques sont dessinées dans `game.js` ; les fonctions de rendu pourront être remplacées par des sprites ultérieurement sans réécrire les déplacements, collisions, caméra ou énergie.

## Lancer
Ouvrir `index.html` dans un navigateur moderne, ou utiliser le site GitHub Pages du dépôt.

## Limites
Prototype de déplacement : pas encore de combat, d'inventaire, de sauvegarde ni de scénario. Les commandes et collisions doivent encore être vérifiées sur appareils réels et différentes tailles d'écran.
