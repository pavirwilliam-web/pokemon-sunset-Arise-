# Projet X — Prototype géométrique HTML5

**Projet X est indépendant de Pokémon Sunset Arise.** Le dépôt est partagé uniquement pour des raisons pratiques. Le prototype est autonome dans ce dossier.

## Reconstruction du prototype
L'ancienne version du prototype a été remplacée par une base neuve. Aucun ancien sprite ni fichier graphique externe n'est utilisé : le personnage, les arbres, les rochers et l'eau sont dessinés en formes géométriques.

## Commandes
- **Joystick tactile** : apparaît à l'endroit où le joueur pose le doigt dans la moitié gauche de l'écran ; il peut être repositionné à chaque nouveau toucher.
- **DASH** : déclenche une accélération courte, puis une course tant que le personnage continue de bouger. Le dash reste disponible en marche, passage étroit, escalade, nage et vol.
- **Relâcher le joystick** : arrête la course et ramène le personnage à la marche.
- **VOL** ou **F** : décolle depuis la marche et permet de demander un atterrissage sur une zone libre. Le vol reste représenté dans le plan 2D avec une élévation logique.\n- **A** : affiche une interaction descriptive avec l'élément proche.
- **Clavier** : flèches ou ZQSD/WASD pour bouger, E ou Espace pour interagir, Maj pour dash.

## Systèmes inclus
- Monde plus grand que l'écran.
- Caméra fluide centrée sur le joueur et limitée aux bords de la carte.
- Collisions séparées horizontalement et verticalement contre les arbres, rochers, plans d'eau et limites du monde.
- Réserve d'énergie consommée pendant la course et régénérée hors course.\n- Traversées : passages étroits, escalade avec élévation logique et nage dans les zones d'eau.\n- Vol : montée/descente progressive, déplacement aérien, collisions avec les obstacles selon leur hauteur et atterrissage refusé dans l'eau ou sur un obstacle.\n- Cycle jour/nuit de 12 minutes, avec éclairage progressif et horloge affichée.\n- Cycle météo global alternant temps dégagé, pluie, brouillard, neige et orage ; les effets sont rendus en surcouche sans modifier les collisions.
- Jauge circulaire verte visible uniquement pendant le dash/la course.
- Interface adaptée aux écrans tactiles et aux zones de sécurité du téléphone.

## Fichiers
- `index.html` : interface et commandes.
- `style.css` : affichage responsive et contrôles tactiles.
- `game.js` : monde, rendu géométrique, collisions, caméra, déplacement, énergie, vol et effets visuels.\n- `exploration-core.js` : fondations de déplacement, élévation, traversées et atterrissage.\n- `environment.js` : calculs du cycle jour/nuit et de la météo.

## Publication
Le workflow `.github/workflows/projet-x-pages.yml` publie uniquement le contenu de `projet-x/web` sur GitHub Pages. Le lien jouable est la page Pages du dépôt, pas les liens GitHub vers les fichiers source.

## Limites
C'est une base de prototypage du déplacement, pas encore un jeu complet. Le fonctionnement doit encore être vérifié sur un vrai téléphone.

Publication Pages : chaque mise à jour du prototype déclenche le workflow de déploiement.
