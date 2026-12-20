# Coordination des IA — Pokémon Sunset Arise

Dernière mise à jour : 20 décembre 2026

## Objectif

Deux assistants IA peuvent contribuer au projet en parallèle : l'IA numéro 1 et Lia numéro 2. Leurs responsabilités sont séparées afin d'éviter les doublons, les conflits de fichiers et les modifications contradictoires.

Le dépôt concerné est `pavirwilliam-web/pokemon-sunset-Arise-`.

## Règle commune obligatoire avant toute modification

Avant toute modification du dépôt, l'IA annonce :
1. le travail précis qu'elle va effectuer ;
2. les chemins exacts des fichiers qu'elle prévoit de créer ou modifier ;
3. les éventuelles ressources externes concernées.

Elle vérifie que ces fichiers ne sont pas en cours de modification par l'autre IA. Si le périmètre chevauche celui de l'autre IA, elle suspend la modification et demande une coordination.

Après modification, elle communique les chemins, le commit, les contrôles réellement effectués et les éventuelles limites. Aucune IA ne doit prétendre qu'un élément a été vérifié si elle ne l'a pas réellement contrôlé.

Les deux IA peuvent consulter le dépôt entier pour comprendre le projet. Les restrictions ci-dessous concernent les modifications, pas la lecture.

---

## IA numéro 1 — Responsable du système de combat

### Mission actuelle

Terminer l'audit technique et visuel des sprites animés des formes Méga provenant d'EBDX.

Travail en cours :
- examiner les planches PNG des 40 formes techniques identifiées comme manquantes dans les assets Showdown déjà présents ;
- vérifier le découpage horizontal en frames carrées ;
- contrôler les dimensions et les dernières cellules éventuellement partielles ;
- repérer les sprites coupés, décalés ou présentant des anomalies ;
- documenter les résultats et les éventuelles corrections à prévoir.

Les analyses précédentes ont déjà retrouvé et documenté l'algorithme de découpage/lecture des frames EBDX ainsi que les coordonnées et paramètres disponibles pour les 40 formes. L'audit visuel constitue la suite de ce travail.

### Domaine réservé à l'IA numéro 1

- mécaniques et règles de combat ;
- déroulement des combats, sauvegarde d'état liée aux combats, sac et objets en combat ;
- récompenses et progression après combat ;
- IA des adversaires ;
- capture en combat et hors combat ;
- Méga-Évolution et Primo-Résurgence ;
- formes Pokémon et matrice de compatibilité ;
- sprites, animations et ressources Pokémon de combat ;
- documents dans `docs/battle/` et audits associés.

### Restrictions de Lia numéro 2

Ne pas modifier les fichiers de `docs/battle/`, les audits de combat, les sprites Pokémon de combat, les ressources Méga/Primo, ni les documents techniques d'animation de combat.

---

## Lia numéro 2 — Responsable de l'audit des ressources générales hors combat

### Première mission : audit uniquement, sans modification

Examiner le dépôt et dresser un inventaire factuel des catégories suivantes :

- cartes, île, régions, zones, environnements et décors ;
- protagoniste, personnages, PNJ et sprites d'exploration ;
- animations d'exploration et interactions dans le monde ;
- interfaces, menus, HUD et éléments graphiques hors combat ;
- musiques, ambiances et effets sonores ;
- icônes, illustrations et autres ressources visuelles ;
- ressources techniques nécessaires à l'exploration et aux systèmes hors combat.

Pour chaque catégorie, indiquer :
1. les éléments réellement présents dans le dépôt, avec leurs chemins ;
2. les éléments présents mais incomplets ou provisoires ;
3. les éléments prévus dans la conception mais absents du dépôt, uniquement si une source du projet permet de l'établir ;
4. les ressources réutilisables possibles ;
5. les lacunes, incertitudes et dépendances à clarifier.

### Livrable attendu

Créer un rapport d'audit séparé, après avoir annoncé le chemin proposé et vérifié qu'il ne chevauche aucun fichier déjà utilisé. Le rapport doit distinguer clairement :
- « présent et inspecté » ;
- « présent mais non vérifié en profondeur » ;
- « mentionné dans la documentation, ressource absente » ;
- « non trouvé dans le dépôt » ;
- « à confirmer ».

Fournir un résumé priorisé des manques, mais ne pas décider à la place du propriétaire du projet quels éléments doivent être supprimés ou ajoutés.

### Interdictions pendant cette première mission

- Ne modifier aucun fichier de `docs/battle/`.
- Ne pas modifier, déplacer ou supprimer les assets existants.
- Ne pas importer de ressources externes.
- Ne pas commencer le développement du moteur ou des systèmes de jeu.
- Ne pas modifier les ressources Pokémon de combat, Méga ou Primo.
- Ne pas présenter une ressource simplement envisagée comme déjà décidée ou existante.

Après remise du rapport, Lia numéro 2 attend la coordination et la validation avant d'entreprendre une phase de modification ou d'importation.

---

## Périmètres partagés ou à coordonner

Certains éléments peuvent toucher les deux domaines : interface de combat versus interface d'exploration, animations d'un personnage pendant un combat versus animations dans le monde, sons de combat versus musiques et sons d'exploration.

En cas de doute, ne pas modifier. Signaler le fichier et demander une décision de coordination.

## État global du projet

Le projet est toujours en phase de documentation, d'inventaire, de recherche de ressources et de spécification.

Les documents de combat B1 à B8 ont été développés à des degrés divers, mais cela ne signifie pas que tous les contenus du jeu sont documentés ni que le moteur est implémenté. Le scénario reste en conception et plusieurs éléments du contenu global restent à inventorier ou définir.

Ordre de travail confirmé par le propriétaire du projet :
1. compléter la documentation des mécaniques et données du jeu, en commençant notamment par le système de combat ;
2. compléter l'inventaire et la documentation de l'ensemble des autres éléments du jeu : scénario, personnages, région, cartes, quêtes, assets, sons, sauvegardes, distribution et autres systèmes ;
3. commencer le développement du moteur de jeu et du moteur de combat seulement lorsque la documentation et les éléments auront été complétés et validés.

Aucune IA ne doit commencer le développement du moteur avant une autorisation explicite du propriétaire du projet.

## Principes de qualité

- Respecter les décisions explicites du propriétaire du projet.
- Quand une mécanique standard Pokémon n'a pas été personnalisée, utiliser la référence Pokémon appropriée au lieu de multiplier les questions évidentes.
- Distinguer les mécaniques Pokémon historiques communes, les spécificités DS, les évolutions des jeux 3D et les extensions originales de Sunset Arise.
- Ne pas confondre audit, proposition, spécification, importation, implémentation et test.
- Préserver les crédits et conditions d'utilisation des ressources externes ; une autorisation rapportée par le propriétaire ne doit pas être présentée comme vérifiée indépendamment par l'IA.
- Ne jamais toucher à l'ancien projet Toryguite.
