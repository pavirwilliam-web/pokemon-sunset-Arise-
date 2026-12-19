# Audit technique — Kanto Open World

Date : 19 décembre 2026  
Dépôt : https://github.com/blixxurd/kanto  
Référence source de données : https://github.com/pret/pokefirered  
Méthode : inspection du README et de l'architecture documentée ; aucun lancement ni test sur iPhone.

## Verdict

Kanto Open World est un **moteur d'exploration navigateur pour la région Kanto**, pas un fangame Pokémon complet ni un éditeur de campagne originale.

## Capacités confirmées dans le README

- Carte extérieure Kanto assemblée en un overworld continu d'environ 424 × 416 tuiles.
- Intérieurs et grottes chargés par transitions/warps.
- PNJ, mouvements, collisions, icônes et interactions visuelles.
- Déplacements sur grille, course, sauts de rebords, herbes hautes, animations d'eau et surf.
- Rendu pixel-art via PixiJS 8, TypeScript et Vite.
- Cartes exportées au format Tiled JSON.

## Dépendances et workflow

Le projet exige Node.js 18+, Python 3.10+, npm, Pillow et NumPy. Le créateur doit cloner le dépôt de décompilation `pret/pokefirered` dans `decomp/`, sur le commit exact testé, puis lancer les scripts Python d'extraction. Il n'est pas nécessaire de compiler la décompilation, mais il faut avoir les sources brutes localement.

Le README fournit des commandes `npm install`, `pip install`, `npm run extract`, `npm test`, `npm run dev`. Les contrôles documentés sont clavier (flèches/WASD, Shift, backtick, F3, F11). Le responsive mobile n'est pas établi par le README.

## Ce qui manque pour Sunset Arise

Aucun système de combat Pokémon, capture, équipe, inventaire, Pokédex, expérience, évolution, dresseurs, badges, quêtes, sauvegarde de campagne ou éditeur de scénario n'est documenté comme implémenté.

Le projet reconstitue la géographie Kanto à partir des données FireRed ; il ne fournit pas directement un outil pour dessiner une région originale et écrire une campagne indépendante.

## Données et propriété intellectuelle

Le code est annoncé sous MIT, mais les cartes, graphismes et sprites extraits depuis les données FireRed ne deviennent pas libres du seul fait que le code du moteur soit MIT. Les sources Pokémon et ressources extraites restent soumises à leurs droits respectifs. La décompilation source ne doit pas être assimilée à une autorisation de redistribution.

## Décision

**Écarté comme fondation du jeu complet.** À conserver comme référence technique pour l'exploration pixel-art, le streaming de cartes et les transitions. Il n'économiserait pas suffisamment de travail sur les systèmes de jeu, le scénario et la région personnalisée. Il ne correspond pas non plus au flux sans environnement de développement sur téléphone.
