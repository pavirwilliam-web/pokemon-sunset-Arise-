# Re:Union DX — récupération ciblée par catégories

## Objectif
Récupérer les ressources utiles à Pokémon Sunset Arise depuis la source Re:Union DX, les inventorier par famille et préparer leur destination dans la bibliothèque du projet. La récupération brute et la classification ne valent ni validation technique, ni autorisation de redistribution.

## Catégories et destinations proposées

| Famille | Destination projet | Éléments à rechercher |
|---|---|---|
| Pokémon | bibliotheque/01_POKEMON/ | Sprites avant/arrière, sprites animés, icônes, formes, variantes, chromatiques, données d'espèces. Distinguer les vrais noms de formes/Méga-Évolutions des faux positifs. |
| Personnages / PNJ | bibliotheque/02_PERSONNAGES/ | Joueur, dresseurs, PNJ, portraits, sprites overworld, animations et variantes de tenues. |
| Objets | bibliotheque/06_OBJETS/ | Icônes et graphismes d'objets, Poké Balls, soins, objets tenus, objets clés et données associées. |
| Environnement / tilesets | bibliotheque/04_TILESETS/ | Sols, murs, bâtiments, intérieurs, végétation, eau, grottes, autotiles et éléments de décor. |
| Cartes | bibliotheque/05_CARTES/ | Cartes, connexions, métadonnées de cartes, rencontres et données de zones. |
| Interface | bibliotheque/03_INTERFACE/ | Menus, fenêtres, HUD, sac, équipe, PC, boîtes, écrans et boutons. |
| Combats / effets visuels | bibliotheque/08_EFFETS_VISUELS/ | Arrière-plans de combat, animations d'attaques, statuts, impacts, évolutions et effets Méga. |
| Audio | bibliotheque/07_AUDIO/ | Musiques, bruitages, sons d'interface, cris Pokémon et voix. L'extension audio prévaut sur les mots du nom afin d'éviter de classer un cri comme sprite. |
| Données / mécaniques | bibliotheque/09_DONNEES_ET_MECANIQUES/ | Scripts RGSS/Ruby, données RXDATA, attaques, capacités, types, évolutions, objets, rencontres et règles. Garder les scripts inertes : ne jamais les exécuter pendant l'audit. |
| Textes / polices | bibliotheque/10_TEXTES_ET_POLICES/ | Dialogues, textes, traductions, chaînes et polices. |
| À vérifier | bibliotheque/11_DOCUMENTATION/a_verifier/ | Fichiers ambigus ou sans correspondance fiable, notamment images sans nom exploitable. |

## Étapes de récupération
1. Télécharger les fichiers originaux depuis MEGA vers work/reunion-dx/download/, sans extraction ni modification.
2. Établir un manifeste des chemins, tailles et répertoires récupérés.
3. Classer chaque fichier par extension et indices dans son nom/chemin ; produire RESOURCE_CLASSIFICATION.json et RESOURCE_CLASSIFICATION.md.
4. Placer les cas ambigus dans « À vérifier » plutôt que de deviner.
5. Effectuer ensuite une revue visuelle et technique ciblée : dimensions, format, transparence, animation, doublons, intégrité et dépendances.
6. Tester la compatibilité RPG Maker XP/RGSS et la pertinence pour Sunset Arise séparément de la simple classification.
7. N'intégrer dans le dépôt public que les ressources dont les droits et conditions de redistribution sont établis. Conserver crédits, provenance et conditions.

## Garde-fous
- La classification automatique est une première orientation, pas une validation humaine.
- Aucun script, plugin, exécutable ou binaire du jeu ne doit être lancé.
- Ne pas extraire ni importer automatiquement les archives sans étape de sécurité distincte.
- Ne pas confondre une chaîne telle que « MEGANIUM » ou « YANMEGA » avec une Méga-Évolution.
- Ne pas publier de fichiers Re:Union DX sur la seule base des autorisations déclarées pour d'autres packs.
- L'étape actuelle produit des inventaires catégorisés et conserve les originaux dans l'artifact GitHub Actions ; elle ne copie pas encore les ressources dans la bibliothèque du dépôt.

## Résultats attendus
- Artifact reunion-dx-original-source-files : originaux récupérés et manifeste MEGA.
- RESOURCE_CLASSIFICATION.json : index détaillé de chaque fichier et de sa catégorie proposée.
- RESOURCE_CLASSIFICATION.md : résumé par famille et règles de tri.
