# Audit technique — OpenMon (MickaelVanhoutte)

Date : 19 décembre 2026  
Dépôt : https://github.com/MickaelVanhoutte/openmon  
Démo : https://mickaelvanhoutte.github.io/openmon/  
Branche examinée : master (fichiers consultés via GitHub ; aucun test local ni test physique iPhone).

## 1. Verdict provisoire

OpenMon est un vrai jeu Pokémon-like jouable dans un navigateur, avec des systèmes de combat, capture, équipe, stockage, quêtes, scripts et sauvegardes. Toutefois, il est actuellement beaucoup plus proche d'un projet de jeu existant centré sur un mode donjon procédural que d'un moteur de création complet pour une aventure classique personnalisée.

Il ne constitue pas, à ce stade, une base évidente pour Sunset Arise : aucun éditeur visuel de cartes complet n'est établi dans le README, la campagne classique à région fixe n'est pas démontrée, et la feuille de route montre que des éléments techniques essentiels restent en cours.

## 2. Architecture et livraison

Le README indique :
- Svelte 5, TypeScript strict et Vite 7 ;
- rendu overworld 3D via Three.js/Threlte ;
- combats et menus en sprites 2D ;
- projet client-side sans backend ;
- déploiement automatique sur GitHub Pages ;
- PWA pour jeu hors ligne ;
- tests Vitest et Playwright.

Le jeu est accessible via une démo web. Le code peut être lancé localement avec Node.js, mais le dépôt ne propose pas un éditeur cloud hébergé pour construire le contenu sans environnement de développement.

## 3. Systèmes déjà présents

Le README annonce :
- combats au tour par tour avec efficacité des types, capacités, objets tenus, statuts, météo, terrain et hazards ;
- Pokédex de plus de 600 espèces ;
- capture et objets ;
- stockage PC avec gestion par glisser-déposer ;
- expérience, évolution, natures, IV/EV ;
- Pokémon suiveur ;
- quêtes, objectifs, dialogues PNJ et événements déclenchés par carte ;
- plusieurs emplacements de sauvegarde ;
- PWA hors ligne.

Le code consulté confirme des modules distincts pour cartes, transitions, scripts, quêtes, combats et donjons.

## 4. Cartes et exploration

`OpenMap` contient dimensions, collisions, eau, zones de combat, Pokémon possibles, jonctions, PNJ, scripts, son et objets. `MapService` sait charger une carte, lancer un script `onEnter`, exécuter des mouvements de PNJ et changer de carte par jonction.

Cela démontre une structure technique permettant plusieurs cartes et transitions. Cependant, l'audit n'a pas trouvé dans le README un éditeur visuel de cartes destiné au créateur, ni un workflow no-code équivalent à DreamMist. Les cartes semblent être des données intégrées au code/assets et leur modification demanderait une compréhension du projet.

La carte de prologue est explicitement liée au système de donjon et à son entrée ; elle n'est pas une preuve d'une région classique déjà prête.

## 5. Histoire, quêtes et scripts

Le code contient :
- `ScriptRunner` pour indexer et jouer des scripts ;
- déclencheurs `onEnter`, `onStep`, `onInteract`, `onInteract2`, `onSight`, `onGameStart` ;
- scripts attachés aux cartes et aux PNJ ;
- gestionnaire de quêtes avec objectifs, états, notifications et progression.

Réserve importante : `src/js/scripting/quests.ts` initialise `QUESTS` comme un tableau vide (`export const QUESTS: Quest[] = []`). L'architecture de gestion des quêtes existe, mais le dépôt consulté ne fournit pas une longue campagne scénarisée prête à réutiliser dans ce tableau.

La structure des scripts semble flexible, mais l'édition de nouveaux événements pour notre jeu nécessite probablement du travail de programmation et une intégration dans les données du projet.

## 6. Mode donjon et adéquation au jeu classique

Le README met en avant le Dungeon Mode : étages générés procéduralement, biomes, boss, progression méta. `DungeonService` génère les étages, les salles de repos et les salles de boss. Le contexte de donjon possède des variables de run, seed, étage, récompenses, boss et légendaires.

Le projet contient aussi un prologue et une architecture de cartes. Cela ne suffit pas à confirmer un outil de création de région fixe avec villes, routes, intérieurs, scénario libre, huit arènes et Ligue.

**Conclusion :** le mode dominant et la structure actuelle ne correspondent pas directement à la campagne traditionnelle souhaitée. Il faudrait vérifier si les cartes statiques peuvent devenir la base du jeu et quantifier l'effort d'adaptation.

## 7. Sauvegardes et maturité

Le code utilise IndexedDB en priorité avec localStorage comme solution de repli. Les sauvegardes comportent équipe, boîtes, Pokédex, paramètres, quêtes, flags, carte et progression de donjon.

Mais plusieurs réserves apparaissent dans le code et la roadmap :
- `SaveContext` contient explicitement le commentaire `TODO store script played` ;
- `DungeonContext` signale un TODO pour sauvegarder automatiquement l'état du donjon après une défaite de dresseur ;
- la roadmap Phase 1 (marquée Current) prévoit encore de durcir le système de sauvegarde, d'ajouter IndexedDB/factory deserialization/export-import, et d'implémenter des capacités inachevées ;
- la synchronisation cloud est indiquée dans la roadmap comme future, pas comme fonction disponible.

Le stockage local est donc réel, mais la persistance de tous les états de jeu et les sauvegardes multi-appareils ne sont pas garanties.

## 8. Mobile

Le README annonce une PWA installable et une expérience navigateur. Il identifie un dossier de commandes et contrôles overworld. Cependant, aucune preuve issue de cet audit ne confirme le confort d'utilisation sur Safari iPhone, ni un parcours complet au tactile. Il faut un test réel avant de retenir ce projet pour une cible mobile.

## 9. Tests et état de développement

Le README annonce plus de 100 tests unitaires et des tests Playwright E2E. La roadmap identifie une phase de correction technique en cours, avec notamment performances, sauvegardes, IA de combat et capacités non terminées. Les tests annoncés ne signifient donc pas que le jeu est complet ou que notre cas d'usage est couvert.

## 10. Licence et ressources

Le README indique une licence MIT pour le code, mais précise que les images, sons et noms Pokémon appartiennent à Nintendo et The Pokémon Company. Les données Pokémon sont exportées depuis PokéAPI. La licence du code ne libère pas les assets Pokémon.

## 11. Évaluation par rapport à Sunset Arise

| Besoin | Résultat |
|---|---|
| Jeu web existant | Présent |
| Combats et capture | Présents |
| Équipe et stockage | Présents |
| Évolutions et expérience | Présents |
| PNJ et scripts | Présents dans l'architecture |
| Quêtes | Gestionnaire présent, contenu intégré limité/non établi |
| Cartes fixes et région personnalisée | Structure de cartes présente, pipeline d'édition non établi |
| Éditeur visuel no-code | Non démontré |
| Arènes, badges, Ligue complète | Non démontré |
| Sauvegarde locale | Présente, mais durcissement encore dans la roadmap |
| Sauvegarde cloud | Future selon roadmap |
| Utilisation sur iPhone | À tester |
| Workflow de création sans PC/code | Non adapté à ce stade |

## 12. Recommandation

Garder OpenMon comme **référence technique secondaire**, pas comme premier choix de fondation.

Il pourrait fournir des exemples ou modules à étudier (combat, capture, gestion des Pokémon, scripts, rendu 2.5D). Mais l'adopter comme base complète impliquerait probablement :
- création d'un éditeur ou d'un pipeline de cartes ;
- transformation de la structure du jeu pour une région fixe ;
- création de la campagne et du contenu ;
- audit et correction de la persistance ;
- ajout éventuel de sauvegarde cloud ;
- tests mobiles et correction de l'interface.

Cette liste est un périmètre d'incertitudes, pas une estimation de durée. Aucune modification de code ni prototype n'a été lancé.


## 13. Vérification du code OpenMon — progression, sauvegardes et dette technique (19 décembre 2026)

Cette passe complète l'audit initial par lecture directe de plusieurs fichiers du dépôt public OpenMon, notamment `src/js/scripting/quests.ts`, `src/js/context/managers/quest-manager.ts`, `src/js/context/savesHolder.ts`, `src/js/context/save-storage.ts`, `src/js/context/gameContext.ts`, `src/js/mapping/prologue-map.ts`, `ROADMAP.md` et `TODOS`.

### Quêtes : infrastructure présente, contenu de campagne absent dans la configuration actuelle

Le moteur définit les classes `Quest`, `Objective`, `QuestState` et un `QuestManager` qui sait suivre les objectifs, les compléter, envoyer des notifications et passer à la quête suivante. Cependant, le tableau global `QUESTS` dans `src/js/scripting/quests.ts` est explicitement vide : `export const QUESTS: Quest[] = []`. Il existe donc un système de gestion, mais pas de campagne de quêtes préremplie exploitable telle quelle dans cette configuration.

Le modèle de sauvegarde conserve les états de quêtes et quelques flags, mais la structure des flags observée est une énumération limitée (Running Shoes et Combo Moves), pas un éditeur de variables d'histoire générales.

### Cartes et événements : système programmé, contenu fortement lié au code

Le type `OpenMap` stocke dimensions, collisions, zones d'eau et de combat, rencontres, connexions, PNJ, scripts et objets. Le prologue montre des scripts TypeScript créés dans le code, avec des déclencheurs `onEnter`, `onStep` et `onInteract`, dialogues et fonctions personnalisées. C'est une preuve d'un moteur de scripts flexible pour les développeurs, pas d'un éditeur visuel accessible à un utilisateur sans programmation.

Le TODO du dépôt indique également que les états de scripts/PNJ ne sont pas restaurés lors d'un retour sur une carte et que la persistance de l'état « script joué » est encore à faire.

### Sauvegarde : correction de l'audit initial

Le code actuel est plus avancé que ne le laissait entendre la formulation de la roadmap :
- IndexedDB est le stockage principal, avec localStorage en repli ;
- plusieurs emplacements de sauvegarde sont gérés ;
- les données du joueur, équipe/boîtes, carte courante, réglages, progression de quêtes et flags sont sérialisés ;
- les méthodes d'export JSON et d'import JSON existent dans `SavesHolder`.

En revanche, `ROADMAP.md` conserve une tâche de durcissement du système de sauvegarde et `TODOS` identifie des états de scripts non persistés. La sauvegarde automatique de certains états de donjon (après victoire d'un dresseur ou collecte d'objet) est également encore marquée TODO. Le cloud sync apparaît en phase future de la roadmap. Il n'y a donc pas de sauvegarde cloud native démontrée dans ce dépôt à ce stade.

### État du projet et adéquation

Le README décrit un jeu web client-side en Svelte 5, TypeScript, Vite, Three.js/Threlte, avec PWA et contrôles de jeu tactiles dans l'interface. Mais le dépôt reste une base de développement nécessitant Node.js 22+, npm, commandes de build et tests. La roadmap marque toujours la Phase 1 comme « Current » et liste de la dette technique concernant architecture, performances, IA de combat, capacités, objets et tests.

### Verdict OpenMon confirmé

OpenMon est un **bon réservoir de références techniques**, notamment pour rendu 2.5D, combat, données Pokémon, scripts et sauvegardes locales. Il n'est pas une base prête à produire Pokémon Sunset Arise sans développeur : les quêtes sont vides par défaut, les cartes et événements sont définis en TypeScript, l'éditeur no-code n'est pas démontré, la campagne classique n'est pas fournie, et la sauvegarde cloud est future.

### Sources directes
- https://github.com/MickaelVanhoutte/openmon/blob/master/src/js/scripting/quests.ts
- https://github.com/MickaelVanhoutte/openmon/blob/master/src/js/context/managers/quest-manager.ts
- https://github.com/MickaelVanhoutte/openmon/blob/master/src/js/context/savesHolder.ts
- https://github.com/MickaelVanhoutte/openmon/blob/master/src/js/context/save-storage.ts
- https://github.com/MickaelVanhoutte/openmon/blob/master/src/js/context/gameContext.ts
- https://github.com/MickaelVanhoutte/openmon/blob/master/src/js/mapping/prologue-map.ts
- https://github.com/MickaelVanhoutte/openmon/blob/master/ROADMAP.md
- https://github.com/MickaelVanhoutte/openmon/blob/master/TODOS
