# Cahier des écrans manquants — interface Sunset Arise

Ce document transforme l'audit Galar/Pokémon Z en besoins concrets de composition. Il ne constitue pas encore l'implémentation moteur.

## Principes non négociables
- Galar/Montmoguri reste la base visuelle principale lorsqu'un composant existe et convient.
- Pokémon Z complète des manques ciblés, sans remplacer toute l'interface.
- Lisibilité pixel art et adaptation au navigateur comme au tactile mobile.
- Aucun élément de Téracristallisation ; ne pas activer Dynamax/Gigamax ou des systèmes annexes par simple présence d'images.
- Un composant graphique ne fournit pas la logique, les données, les interactions ou la navigation.

## A. Écrans à créer ou compléter en priorité

### A1. HUD d'exploration — à créer
- Zone de jeu dégagée, sans masquer le personnage ni les Pokémon visibles.
- Accès au menu et au sac ; interactions contextuelles discrètes.
- Notifications temporaires, objectifs et événements environnementaux utiles.
- Commandes tactiles adaptées sans recouvrir les zones importantes.
- Aucun HUD Z complet compatible n'a été identifié : construction spécifique requise.

### A2. Menu Pause — composition à reprendre
Les ressources Z copiées fournissent les fonds haut/milieu/bas, le sélecteur et des entrées Pokémon, Pokédex, sauvegarde, options, carte dresseur, sortie et contrôles.
À compléter : grille responsive, sélection tactile/clavier/manette, états verrouillés, données du joueur, harmonisation des éléments DP avec la palette Galar et écrans de destination réels.

### A3. Pokédex — à créer presque entièrement
Le fond Z ne constitue pas un Pokédex. Prévoir index, progression vu/capturé, recherche, filtres, tri, fiche espèce, formes régionales et alternatives, états inconnus/connus et navigation. Ne pas figer les données avant le fichier régional/scénario.

### A4. Sauvegarde et chargement — à créer
L'entrée Z « save » n'est qu'une icône. Prévoir sauvegarder, confirmer/annuler, charger/reprendre, états réussite/erreur et synchronisation de compte navigateur/APK à cadrer en architecture.

### A5. Options — à créer
L'entrée Z « options » ne fournit pas l'écran. Prévoir audio, langue si retenue, vitesse du texte, commandes/accessibilité, affichage/performances et paramètres de compte séparés des options locales.

### A6. Carte dresseur / profil — à créer
Prévoir identité visuelle, nom affiché, progression, Prima Arenas, statistiques et éléments de profil retenus. Les données exactes dépendent des règles finales.

## B. Écrans à assembler avec les ressources existantes

### B1. Combat
Assembler panneaux joueur/adversaire, noms/niveaux/PV/statuts, commandes, messages, choix et marqueurs d'équipe. Vérifier combats simples, doubles et formats spéciaux définis, ainsi que Mega Evolution et Primo-Résurgences.
Les fonds d'arène G5 ont été examinés : le fond est un rendu HD/3D et n'est pas copié automatiquement dans la couche pixel art. Les plateformes G5 sont plus pixelisées, mais leur compatibilité reste à valider avant adoption. Aucun de ces trois fichiers n'est ajouté à la sélection actuelle.

### B2. Sac, équipe, PC et résumé
Galar reste la base. Vérifier pages et états, sélection, retour, déplacement, tri, confirmation/annulation, informations affichées, tactile et redimensionnement. Ne remplacer qu'un manque démontré.

### B3. Dialogue, choix et notifications
Galar reste prioritaire ; le skin BW2 Z est un candidat alternatif. Définir dialogue standard, choix multiples, messages système, notifications, locuteur/portrait si nécessaire et validation tactile.

## C. Fonctions sans ressources d'écran suffisantes
À concevoir lorsque gameplay et architecture les cadreront : boutique, échanges locaux/en ligne, lobby et invitations, combats en ligne, état réseau, présence partagée, journal de quêtes, carte complète, écran titre et démarrage. Une icône isolée ne couvre pas ces fonctions.

## D. Critères d'acceptation
Un écran n'est « couvert » que si :
1. son rôle et ses données sont documentés ;
2. toutes les ressources nécessaires sont présentes ;
3. les états utiles (normal, sélectionné, désactivé, erreur, confirmation) sont couverts ;
4. actions, retours et navigation sont décrits ;
5. le rendu est cohérent avec Galar et l'art pixel ;
6. le rendu est contrôlé sur petit et grand écran ;
7. aucune mécanique exclue n'apparaît ;
8. l'écran est assemblé et vérifié dans le client web.

## E. État de départ
- 45 ressources Z sont copiées dans la couche complémentaire.
- L'audit est dans `AUDIT_FONCTIONNEL_GALAR_VS_POKEMON_Z.md`.
- Le script vérifie désormais que les 45 fichiers attendus sont copiés et présents ; toute copie incomplète fait échouer le workflow.
- Les 595 ressources classées « interface » sont des pièces, fenêtres, fonds et transitions, pas 595 écrans.
- La bibliothèque graphique et les écrans fonctionnels restent deux niveaux distincts.
