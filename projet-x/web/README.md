# Projet X — Prototype géométrique navigateur

**Projet X est indépendant de Pokémon Sunset Arise.** Il est hébergé dans le même dépôt uniquement pour des raisons pratiques.

## Prototype actuel
- Personnage représenté par des formes géométriques simples (aucun sprite).
- Monde de test avec arbres, rochers et plans d'eau.
- Joystick tactile et commandes clavier (flèches / WASD).
- Caméra qui suit le personnage dans une carte plus grande que l'écran.
- Collisions : tronc des arbres, rochers, plans d'eau et limites de la carte.
- Bouton A pour interagir et identifier les éléments proches.
- Bouton DASH : accélération initiale très rapide, puis sprint tant qu'il est maintenu.
- Jauge d'énergie circulaire verte près du personnage ; elle diminue pendant le dash/sprint. À zéro, le personnage revient à la marche. L'énergie se recharge après relâchement.

## Architecture prévue pour les futurs graphismes
Le rendu est séparé des données du monde et des contrôles. Les arbres, rochers, plans d'eau et personnage sont actuellement dessinés par formes géométriques dans `game.js`. Les futurs sprites pourront remplacer les fonctions de dessin sans devoir réécrire le déplacement, les collisions, la caméra ou la logique d'énergie.

## Lancer
Ouvrir `index.html` dans un navigateur moderne, ou utiliser le site GitHub Pages du dépôt.

## Limites
Prototype de déplacement : pas encore de combat, d'inventaire, de sauvegarde ni de scénario. Les contrôles et collisions sont implémentés dans le prototype, mais doivent encore être vérifiés sur appareils réels et sur différentes tailles d'écran.
