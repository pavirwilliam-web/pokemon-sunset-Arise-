# Audit complémentaire — projets open source réutilisables

**Projet :** Pokémon Sunset Arise  
**Date de recherche :** 21 décembre 2026  
**Statut :** audit documentaire complémentaire ; aucune dépendance sélectionnée, copiée, intégrée ou testée.  
**Objet :** identifier les projets existants pouvant réduire le travail de conception ou de réalisation, sans confondre moteur, kit Pokémon, simulateur de combat, backend et exemple de multijoueur.

## 1. Conclusion exécutive

Aucun projet examiné ne constitue à lui seul une base prête à livrer qui satisfasse toutes les contraintes de Sunset Arise (Web mobile/desktop d'abord, création pilotable depuis iPhone, APK Android, règles B1–B8, comptes/profils/sauvegardes, échanges, combats en ligne et Présence parallèle).

Les pistes les plus utiles à conserver sont :
- **GDevelop** : candidat de workflow/moteur à approfondir ; le mobile permet bien la création et l'export, mais certaines limites d'usage et offres cloud doivent être budgétées.
- **Nakama** : candidat backend de jeu relativement complet, notamment pour identité, stockage, social, matchmaking et temps réel ; les règles métier de Sunset Arise restent à développer.
- **Colyseus** : candidat plus ciblé pour salles, matchmaking et synchronisation temps réel ; ne remplace pas à lui seul l'authentification, la persistance métier et les transactions.
- **Pokémon Showdown** : référence technique très riche pour la simulation de combat et le protocole client/serveur ; son modèle doit être adapté aux règles personnalisées B1–B8.
- **Pokémon Studio / PSDK** : référence fonctionnelle Pokémon et outil de données, mais le runtime actuel n'est pas une solution démontrée pour Web et APK ; licence spécifique à examiner avant toute réutilisation.
- **Project Pokeworld** : exemple concret d'aventure navigateur avec Phaser et Socket.io, mais trop limité et insuffisamment établi comme base durable.

**Aucun de ces constats ne modifie la matrice de comparaison existante et ne vaut sélection.** DreamMist reste dans la comparaison antérieure ; cet audit ne remplace pas son examen ni les portes éliminatoires déjà définies.

## 2. Comparaison synthétique

| Projet | Nature réelle | Apport potentiel | Compatibilité avec Sunset Arise | Position |
|---|---|---|---|---|
| GDevelop | Moteur/éditeur événementiel no-code | Monde 2D, événements, UI, export Web/Android, prototypes de systèmes | Workflow iPhone documenté ; systèmes Pokémon complexes à construire ; multijoueur intégré ne suffit pas aux garanties métier | Candidat moteur/workflow prioritaire à instruire |
| Pokémon Studio / PSDK | Éditeur de fangames et starter kit Pokémon 2D | Référence de données, événements, systèmes Pokémon et organisation de contenu | Runtime LiteRGSS2/Ruby/SFML et dépendances natives ; cible Web/APK non démontrée ; RMXP encore requis pour les événements jusqu'à PSDK v3 | Référence fonctionnelle, pas candidat de livraison présélectionné |
| Pokémon Showdown | Simulateur et serveur de combats | Moteur de simulation, validation d'équipes, protocoles, architecture de combat en ligne | Combat uniquement ; règles et données à adapter ; aucune exploration/campagne/sauvegarde de jeu d'aventure | Référence technique majeure ; réutilisation conditionnelle |
| Nakama | Backend de jeu | Authentification, stockage, amis/groupes, chat, matchmaking, temps réel, logique serveur | Client JavaScript navigateur ; serveur extensible ; nécessite Postgres/CockroachDB compatible ; logique de profils, échanges, sauvegardes et isolation à construire | Candidat backend prioritaire |
| Colyseus | Framework de serveurs multijoueurs Node.js | Salles, matchmaking, synchronisation d'état, reconnexion, modèle autoritaire | SDK Web et intégrations moteurs ; persistance/identité et transactions de jeu à fournir séparément | Candidat ciblé pour sessions/présence |
| Project Pokeworld | Démo/projet d'aventure Pokémon multijoueur Web | Exemple d'association Phaser + Socket.io et synchronisation d'avatars | Dépôt très petit (31 commits affichés), contenu et architecture limités ; serveur de démonstration historique non garanti ; aucun socle robuste de comptes/sauvegardes/transactions | Étude de référence seulement |

## 3. Fiches d'évaluation

### 3.1 GDevelop

**Ce qui est confirmé**
- Moteur open source MIT ; éditeur événementiel sans code.
- Publication HTML5/Web et export Android annoncés officiellement.
- Application iOS permettant d'ouvrir des projets cloud, modifier les scènes/objets/événements et exporter.
- Fonctionnalités multijoueurs intégrées : lobbies, authentification, synchronisation d'objets/variables et prédiction côté client.

**Limites importantes**
- Le blog officiel de lancement de l'application mobile indique que les comptes gratuits sont soumis à des limites de création mobile (notamment scènes, objets et événements), tandis que les abonnements débloquent davantage de capacité. Les projets existants plus grands restent ouvrables, mais les conditions actuelles exactes doivent être revérifiées au moment d'un choix.
- Le multijoueur intégré est utile pour des interactions simples, mais ne prouve pas la prise en charge des règles de sécurité requises pour les échanges atomiques, les sauvegardes versionnées, les combats validés par autorité serveur ou la liste blanche de Présence parallèle.
- Les systèmes Pokémon (données, combat, capture, IA, quêtes, économie, sauvegardes et outils de contenu) resteraient à construire et maintenir.

**Utilisation possible** : moteur de l'aventure si les essais ultérieurs confirment la faisabilité du volume de systèmes et du workflow réel sur iPhone ; son service multijoueur ne doit pas être présumé backend métier complet.

**Sources**
- https://github.com/4ian/GDevelop
- https://gdevelop.io/features
- https://wiki.gdevelop.io/gdevelop5/all-features/multiplayer/
- https://gdevelop.io/blog/gdevelop-ios-no-code-open-source-game-engine-mobile
- https://gdevelop.io/pricing

### 3.2 Pokémon Studio / Pokémon SDK (PSDK)

**Ce qui est confirmé**
- Pokémon Studio édite les données de jeu (créatures, objets, textes, paramètres), gère les cartes Tiled et convertit les liens de cartes vers le format PSDK.
- Le starter kit PSDK fournit de nombreux systèmes orientés jeux Pokémon, ainsi qu'un système de plugins.
- La documentation technique décrit un runtime LiteRGSS2 en Ruby, reposant notamment sur SFML et plusieurs dépendances natives.
- La documentation actuelle indique que RPG Maker XP est encore utilisé pour créer les événements jusqu'à la sortie de Pokémon Studio v3 ; les cartes sont désormais créées avec Tiled.

**Limites et licence**
- Le runtime actuel n'est pas démontré comme exportable vers un navigateur Web moderne ni comme générant un APK Android propre. Les dépendances natives rendent ces objectifs non acquis.
- Le workflow d'édition et de maintenance depuis iPhone n'est pas établi.
- Pokémon Studio utilise une licence publique propre, de type Attribution / Pas d'utilisation commerciale / Partage dans les mêmes conditions pour le matériel sous licence. La licence précise qu'un jeu produit avec l'outil peut être exploité commercialement s'il ne contient aucun élément constitutif du matériel licencié ; cette distinction exige une lecture juridique complète avant toute réutilisation ou distribution du logiciel modifié.
- Les droits des éléments Pokémon et des ressources tierces ne sont pas accordés par cette licence.

**Utilisation possible** : étudier ses modèles de données, son organisation des événements et ses systèmes de jeu ; ne pas importer le runtime ou des ressources sans analyse distincte de plateforme et de licence.

**Sources**
- https://github.com/PokemonWorkshop/PokemonStudio
- https://pokemonworkshop.com/fr/sdk/
- https://psdk.pokemonworkshop.fr/yard/
- https://docs.pokemonworkshop.com/fr/rpg-maker-xp/bases-de-rpg-maker-xp/
- https://github.com/PokemonWorkshop/PokemonStudio/blob/develop/LICENSE-FR.md

### 3.3 Pokémon Showdown

**Ce qui est confirmé**
- Simulateur de combats singles, doubles et triples, couvrant les générations 1 à 9.
- Code serveur distribué sous MIT.
- Architecture séparant client Web, serveur de jeu et serveur de connexion ; le serveur gère les salles, le matchmaking et la simulation.
- Documentation de protocole client/serveur et de protocole de combat disponible.

**Limites**
- Il ne fournit ni exploration, ni monde, ni campagne, ni progression ou sauvegardes de Sunset Arise.
- Les règles B1–B8 ne sont pas automatiquement couvertes : elles comprennent des règles personnalisées et des choix propres au projet. Il faudrait mesurer l'écart avant d'envisager une adaptation.
- La licence MIT du code n'accorde pas les droits sur la marque Pokémon, les espèces, illustrations, sons ou autres contenus de tiers.

**Utilisation possible** : référence de simulation, de validation d'actions, de protocole et d'architecture de combats en ligne. Évaluer une réutilisation de code seulement après analyse des écarts fonctionnels et des licences de chaque élément.

**Sources**
- https://github.com/smogon/pokemon-showdown
- https://github.com/smogon/pokemon-showdown/blob/master/ARCHITECTURE.md
- https://github.com/smogon/pokemon-showdown/blob/master/PROTOCOL.md

### 3.4 Nakama

**Ce qui est confirmé**
- Backend open source pour comptes, stockage, relations sociales, chat, groupes, parties, matchmaking, classements et multijoueur temps réel ou au tour par tour.
- Possibilité d'exécuter une logique serveur personnalisée en Go, TypeScript/JavaScript ou Lua.
- Le serveur est sous Apache-2.0 ; les SDK clients sont également annoncés sous Apache-2.0.
- Le SDK JavaScript vise les navigateurs et React Native.
- Le serveur nécessite PostgreSQL ou une base compatible avec le protocole PostgreSQL, notamment CockroachDB.

**Limites**
- Nakama ne définit pas automatiquement le modèle compte/profil/session propre au projet ni la limite de trois profils.
- Les sauvegardes versionnées, les conflits multi-appareils, les transactions d'échange atomiques, les règles de combat et l'isolation Présence parallèle nécessitent du code métier et des tests spécifiques.
- Il faut chiffrer l'hébergement, la base de données, les sauvegardes, la supervision et la maintenance.

**Utilisation possible** : candidat sérieux comme socle de services en ligne, sous réserve d'une comparaison avec les options BaaS déjà recensées et d'une conception précise des règles métier.

**Sources**
- https://github.com/heroiclabs/nakama
- https://heroiclabs.com/nakama/
- https://github.com/heroiclabs/nakama-js

### 3.5 Colyseus

**Ce qui est confirmé**
- Framework open source Node.js, sous MIT.
- Salles, matchmaking, synchronisation différentielle de l'état, reconnexion et architecture de serveur autoritaire.
- SDK pour le Web et plusieurs moteurs ; la documentation présente aussi une intégration Construct 3.

**Limites**
- Colyseus est avant tout un framework de sessions multijoueurs : il ne remplace pas automatiquement l'identité persistante, le stockage des comptes/profils, les sauvegardes cloud ou les transactions d'échange.
- La logique de campagne individuelle doit être strictement isolée : le partage d'un état de salle ne doit pas fusionner les données d'aventure.
- Il faut concevoir séparément l'authentification, les permissions, les données persistantes, la sécurité et l'exploitation.

**Utilisation possible** : candidat pour les salles de présence, la synchronisation des avatars et les sessions de combat ; comparer à Nakama pour éviter d'empiler deux serveurs temps réel sans besoin démontré.

**Sources**
- https://github.com/colyseus/colyseus
- https://docs.colyseus.io/
- https://colyseus.io/

### 3.6 Project Pokeworld

**Ce qui est confirmé**
- Dépôt public présenté comme une aventure Pokémon multijoueur exécutée dans le navigateur.
- Association Phaser + Socket.io.
- Le dépôt affiche une licence MIT et un historique de 31 commits.
- Le README renvoie à un ancien serveur de démonstration Replit et décrit une infrastructure de serveurs communautaires.

**Limites**
- Le dépôt et le README ne prouvent pas une maintenance actuelle, une disponibilité continue de la démo ou une architecture prête pour une production.
- Les fonctions essentielles à Sunset Arise (comptes multiplateformes, trois profils, sauvegardes robustes, échanges atomiques, combats fiables, isolation des campagnes et APK) ne sont pas démontrées.
- La licence MIT du code ne couvre pas automatiquement les illustrations, sprites, noms ou autres contenus Pokémon présents dans le projet.

**Utilisation possible** : lire l'organisation du code et le principe de synchronisation d'avatars, sans le considérer comme base de production ni reprendre ses assets.

**Source**
- https://github.com/rohan-shettyy/project-pokeworld

## 4. Ce que ces projets pourraient nous éviter de refaire

| Domaine | Réutilisation / inspiration envisageable | Travail qui resterait propre à Sunset Arise |
|---|---|---|
| Édition du monde et événements | Outils et système événementiel de GDevelop ; références PSDK/Tiled | Cartes régionales, collisions, interactions, quêtes et événements du jeu |
| Données Pokémon | Modèles de données et outils d'édition PSDK comme références | Schéma canonique du projet, données autorisées, formes, règles et migrations |
| Combats | Architecture et simulateur Showdown comme référence ou base conditionnelle | Compatibilité B1–B8, IA, capture, transformations, objets et règles propres au projet |
| Identité et services en ligne | Nakama ou services déjà comparés dans l'audit IA2 | Comptes/profils, limite de trois profils, autorisations et récupération |
| Présence et salles | Nakama ou Colyseus | Liste blanche sociale, avatars, invitations, isolation stricte des campagnes |
| Échanges et sauvegardes | Primitives de stockage/transactions du backend choisi | Machines d'état, idempotence, validation, versionnement, conflits et reprise |
| Android local | Aucun des projets ci-dessus ne résout directement le besoin | Hôte local, découverte Wi-Fi, sécurité et évaluation Bluetooth |

## 5. Recommandation de travail — sans sélection technique

1. **Conserver GDevelop comme candidat moteur/workflow** à comparer à DreamMist et aux options déjà dans la matrice.
2. **Comparer Nakama et Colyseus comme solutions de temps réel**, mais ne pas les additionner par défaut. Nakama couvre davantage de services de jeu ; Colyseus est plus ciblé sur les sessions et la synchronisation.
3. **Garder Pokémon Showdown comme référence de combat** et vérifier l'écart avec B1–B8 avant de décider s'il faut réutiliser son code ou seulement ses concepts.
4. **Garder Pokémon Studio/PSDK comme référence fonctionnelle et de données**, pas comme runtime retenu pour Web/Android à ce stade.
5. **Classer Project Pokeworld comme étude de code**, non comme fondation du projet.
6. Avant toute preuve de concept, vérifier les licences exactes des versions et dépendances, les droits des ressources tierces, les coûts d'hébergement et les contraintes de distribution.

## 6. Portes de validation inchangées

- Aucun moteur, backend, framework réseau ou fournisseur n'est choisi.
- Aucun dépôt tiers n'est cloné, copié, forké ou intégré à Sunset Arise.
- Aucun asset tiers n'est importé.
- Aucun prototype, test pratique, déploiement, achat ou abonnement n'est lancé.
- Le scénario et le Pokédex régional restent en attente des fichiers du propriétaire.
- Les POC ne seront préparés/exécutés qu'après présélection argumentée et autorisation spécifique.
- Le développement reste bloqué jusqu'à validation de l'architecture par le propriétaire et GO explicite.

---
