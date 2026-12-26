# Projet X — spécification de référence pour le menu Équipement du personnage

## Décision de conception

Le personnage principal est un combattant à part entière. Il possède ses propres PV, statistiques et équipements. Son interface doit être distincte de l'équipe Pokémon, tout en reprenant le langage graphique de Réminiscence V2.3 + DLC 1.

Le bouton **Équipement** est un nouvel élément propre à Projet X. Il n'est pas présenté comme une ressource déjà existante dans Réminiscence.

## Ressources de Réminiscence à utiliser comme références

- Boutons, curseurs et panneaux du menu principal : `Graphics/Pictures/Main Menu/`, flèches et sélecteurs.
- Fenêtres et cadres : `Graphics/Windowskins/`.
- Présentation de l'équipe : `partybg`, `partyPanel*`, `partyHP*`.
- Fiche et statistiques Pokémon : `summary*`, `statinfo`, panneaux de résumé.
- Sac et objets : `bagbg*`, `bagReg`, `bagSel`, `bagSlider`, `Graphics/Icons/item*`.
- Portraits : `Graphics/Pictures/Mugshots/` et sprites du personnage principal.

Ces références servent à conserver la cohérence visuelle. Les dimensions, couleurs, bordures, états de sélection et animations exacts seront déterminés après examen visuel des fichiers correspondants.

## Composants de l'écran à prévoir

1. **Bouton Équipement** dans le menu principal, avec les mêmes proportions, contour, typographie, surbrillance et comportement de sélection que les autres boutons.
2. **Fiche du personnage** : portrait ou sprite, nom et niveau/progression si le système de Projet X le prévoit.
3. **PV** : valeur actuelle et maximale, barre de PV et états critiques.
4. **Statistiques** : les statistiques réellement utilisées par le système de combat du personnage. Ne pas reprendre automatiquement toutes les statistiques Pokémon si le système du protagoniste diffère.
5. **Emplacements d'équipement** : emplacements disponibles, objet équipé, emplacement vide et emplacement verrouillé/indisponible si nécessaire.
6. **Détails de l'objet** : icône, nom, description, bonus et comparaison avec l'équipement actuellement porté, selon les données que Projet X définira.
7. **États d'interface** : normal, sélectionné, équipé, indisponible, remplacement/confirmation et retour arrière.

## Séparation des systèmes

- **Équipe Pokémon** : six Pokémon, leurs icônes, PV, statuts, résumé et choix de combat.
- **Personnage** : PV, statistiques propres et équipement du protagoniste.
- **Sac** : objets possédés et catégories.
- Le fait de réutiliser les mêmes cadres et styles ne doit pas fusionner les données ou les règles de ces systèmes.

## Éléments à décider plus tard

Cette fiche ne fixe pas encore :
- le nombre et le type d'emplacements d'équipement ;
- les catégories d'objets équipables ;
- les statistiques exactes et leurs formules ;
- les effets, restrictions et conditions d'équipement ;
- les règles de comparaison, d'amélioration et de remplacement.

Ces éléments seront définis dans la documentation de gameplay de Projet X. Pour le moment, le livrable porte sur la cohérence graphique et les composants d'interface nécessaires.

## Règle de production

Créer le nouveau bouton et les composants propres au personnage dans un dossier d'adaptations Projet X. Ne jamais écraser les images source de Réminiscence. Conserver une référence vers chaque asset utilisé et documenter toute transformation (redimensionnement, découpe, recoloration, traduction ou animation).
