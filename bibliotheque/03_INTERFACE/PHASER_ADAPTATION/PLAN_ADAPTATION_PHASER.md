# Plan d'adaptation des ressources vers Phaser

État : préparation documentaire, sans code moteur ni conversion destructive. Date : 23 décembre 2026.

## Principe

La bibliothèque du dépôt est l'archive source du jeu. Une ressource n'a pas besoin d'être déjà au format Phaser pour être utilisable. Le travail consiste à créer des copies adaptées et une couche de chargement/configuration Phaser, en préservant les originaux.

## Périmètres séparés

### Interface utilisateur proprement dite
Menus, sac, équipe, PC, résumé Pokémon, fenêtres de dialogue, icônes, transitions d'interface et panneaux.
- Source prioritaire : Pokémon Royal.
- Compléments : Galar/Montmoguri et Pokémon Z, selon les audits déjà réalisés.
- Ne pas y classer les fonds de combat ni les sols/plateformes de Pokémon.

### Environnements de combat
Fonds, plateformes joueur/adversaire, couches de sol, textures, éléments de décor et panneaux de message de combat.
- Sources à exploiter ensemble : Pokémon Re:Union DX et Pokémon Z.
- Inventaire détaillé : `../ENVIRONNEMENTS_COMBAT/INVENTAIRE_ENVIRONNEMENTS_COMBAT.csv`.

## Contrat technique cible

Chaque ressource adaptée doit pouvoir être décrite par une entrée de manifeste :
- identifiant stable ;
- chemin source immuable ;
- chemin de sortie adapté ;
- catégorie et rôle dans la composition ;
- dimensions natives et dimensions d'affichage ;
- origine/ancre et échelle ;
- mode de rendu (image simple, atlas, spritesheet, neuf-slice ou couches composées) ;
- licence/provenance et statut de validation ;
- dépendances éventuelles (fond + plateforme + décor).

## Chaîne d'adaptation prévue

1. Inventorier les fichiers et relever les dimensions, formats, transparence et empreintes.
2. Produire des planches de contact pour valider visuellement les groupes.
3. Définir les correspondances entre ressources et composants Phaser.
4. Générer des copies optimisées si nécessaire (PNG/WebP, atlas, spritesheet, découpe, redimensionnement).
5. Écrire les manifests et fonctions de chargement Phaser correspondants.
6. Tester sur navigateur mobile et desktop : netteté, mise à l'échelle, mémoire, temps de chargement et cohérence des couches.
7. Valider chaque famille avant de la déclarer prête à l'emploi.

## Garde-fous

- Ne jamais modifier ou remplacer les fichiers d'archive.
- Ne jamais conclure qu'une ressource est inutilisable parce qu'elle vient de RPG Maker ou d'Essentials.
- Ne pas générer des conversions en masse avant validation des règles de découpe et d'échelle.
- Conserver les variantes distinctes tant qu'une comparaison visuelle ne justifie pas leur fusion.
- Ne pas mélanger UI de combat et environnement de combat : ils seront composés séparément dans Phaser.
- Conserver `Teracristal.png` comme référence visuelle spéciale pour les futurs antres de Méga Férox. Ne pas l'utiliser comme fond de combat actif et ne pas ajouter de mécanique de Téracristallisation. L'original reste intact ; une copie dédiée sera adaptée séparément au moment de concevoir les antres.

## Ordre de travail

A. Terminer les inventaires et audits visuels des sources.
B. Définir les composants UI Phaser et leurs contrats d'assets.
C. Définir les scènes/couches d'environnement de combat Phaser.
D. Générer les premières copies adaptées et tester le rendu.
E. Brancher les ressources validées au jeu quand l'architecture Phaser sera prête.


## Documents détaillés des environnements de combat

- `../ENVIRONNEMENTS_COMBAT/INVENTAIRE_ET_REGLES_PHASER.md` : inventaire et règles de sélection.
- `../ENVIRONNEMENTS_COMBAT/AUDIT_VISUEL_PRELIMINAIRE_2026-12-23.md` : premiers contrôles visuels et anomalies.
- `../ENVIRONNEMENTS_COMBAT/MATRICE_COMPOSITIONS_REUNION_Z.md` : correspondances de fichiers Re:Union DX et Pokémon Z.
