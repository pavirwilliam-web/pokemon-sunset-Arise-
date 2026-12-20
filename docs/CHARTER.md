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
- ChatGPT : responsable principal de la recherche, de la documentation, des audits, de la coordination et de la préparation de l'architecture. ChatGPT ne remplace pas le propriétaire pour les choix créatifs et les engagements majeurs.
- IA numéro 2 : responsable de l'inventaire général des ressources et systèmes hors combat, selon la mission autorisée par le propriétaire. Elle ne modifie pas les documents de combat et ne commence aucun développement sans nouvelle autorisation explicite.
- Il n'existe actuellement aucune IA numéro 1 dans le projet ; aucune mission ni responsabilité ne doit lui être attribuée.
- En cas de désaccord ou de choix créatif/technique majeur, ChatGPT expose les options et risques ; le porteur du projet arbitre.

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
