# Charte — Pokémon Sunset Arise

## Vision
Créer un fangame Pokémon d'aventure classique, accessible dans un navigateur sur téléphone, et non un roguelike. Le jeu visé comprend une aventure structurée avec début, choix du starter, exploration d'une région, villes et routes, rencontres sauvages, combats, captures, personnages, dialogues, quêtes, événements, arènes, badges, Ligue et conclusion scénarisée.

Le scénario principal est déjà préparé par le porteur du projet. Il ne faut pas le remplacer par une histoire improvisée.

## Principes non négociables
1. Priorité à la réutilisation d'un moteur/projet existant plutôt qu'à la création d'un moteur complet.
2. Compatibilité mobile réelle : l'expérience doit être testée sur navigateur mobile, notamment iPhone, et pas seulement supposée.
3. Préférer un flux de travail cloud et visuel ; ne pas imposer au porteur du projet de programmer ou d'utiliser un PC.
4. Les Pokémon officiels sont souhaités. Séparer clairement données structurées, systèmes de jeu et ressources graphiques/audio ; signaler les droits et restrictions de redistribution sans faire de promesses juridiques.
5. Ne jamais confondre une démo, un éditeur, un moteur partiel et un jeu complet.
6. Aucun délai global arbitraire avant audit technique et prototype mesuré.
7. Ne pas demander de ROM au porteur du projet.
8. Ne pas modifier l'ancien projet Toryguite.

## Rôles et autorité
- Porteur du projet : propriétaire des choix créatifs et décideur final ; donne les « GO ».
- IA n°1 : directrice technique. Elle conduit l'audit, définit l'architecture, tranche les options, rédige les instructions et contrôle les livrables.
- IA n°2 : développeuse. Elle exécute uniquement les tâches explicitement confiées par l'IA n°1 dans le cadre autorisé, produit code, intégration, tests et documentation, puis rend compte à l'IA n°1.
- ChatGPT dans le présent espace : rôle d'assistance subordonné aux décisions et instructions de l'IA n°1. Ne pas lancer de mission à l'IA n°2 sans GO du porteur du projet et instruction de l'IA n°1.
- En cas de désaccord, l'IA n°1 expose les options et risques ; le porteur du projet arbitre les choix créatifs et les engagements majeurs.

## Méthode de décision
Pour chaque candidat, distinguer :
- CONFIRMÉ : vérifié dans la documentation officielle ou le code.
- OBSERVÉ : constaté lors d'un essai réel.
- À TESTER : plausible mais non vérifié.
- NON COUVERT : absent ou incompatible.
- RISQUE : dépendance, licence, maintenance, droits, mobile, coûts ou limites.

Les pourcentages de couverture sont interdits sans grille de critères explicite. Un système « présent dans le code » n'est pas nécessairement opérationnel, complet ou adapté au jeu visé.

## Phases
A. Inventaire des projets et outils.
B. Audit documentaire et code des candidats.
C. Comparaison selon une grille commune.
D. Prototype de validation ciblé, uniquement après autorisation.
E. Décision du socle technique.
F. Adaptation et création du contenu du jeu, par lots autorisés.
G. tests, publication et maintenance.

Le dépôt est actuellement en phase A/B. Aucun choix de moteur n'est entériné.
