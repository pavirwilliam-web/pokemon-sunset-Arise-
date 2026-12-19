# Rapport détaillé — travaux préparatoires déjà effectués

Date de consolidation : 19 décembre 2026. Ce rapport reprend les recherches et inspections effectuées avant l'ouverture de ce dépôt. Il ne constitue pas un audit complet ni une validation par exécution.

## 1. Besoin fonctionnel consolidé
Le jeu visé est une aventure Pokémon traditionnelle jouable dans un navigateur mobile. PokéRogue a été cité uniquement comme exemple d'accès via navigateur ; le gameplay attendu n'est pas roguelike. Le porteur du projet a déjà son scénario. Il veut pouvoir définir région, cartes, personnages, dialogues, événements, quêtes et contenu secondaire, tout en réutilisant autant que possible un moteur existant. Le flux doit éviter de demander au porteur de programmer ou de disposer d'un PC.

## 2. Résultat principal : DreamMist est le candidat à examiner en premier
Liens : https://dreammist.games/ — https://github.com/MihirJaiswal/dream-mist — https://dreammist.games/agents.md

La documentation destinée aux agents IA décrit un flux particulièrement intéressant : l'IA prépare un fichier de ville/jeu `.city.json`, l'utilisateur l'importe dans l'éditeur, puis vérifie les problèmes signalés et lance le jeu. Le modèle permet de créer des cartes extérieures/intérieures, PNJ, dresseurs, objets, zones de rencontres, story chain, quêtes secondaires, gates et scripts.

Les systèmes annoncés incluent nouvelle partie, starter, données de nombreuses espèces, combats inspirés de Gen III, capture, XP, évolutions, soins, inventaire et journal. Le dépôt décrit une application Next.js/PixiJS avec moteur TypeScript et contenu de cartes.

### Points forts potentiels
- Outil web spécialisé, plutôt qu'un framework général à programmer.
- Flux de création assisté par fichiers structurés, adapté à une collaboration IA.
- Possibilité annoncée d'éditer, jouer et partager une création depuis le navigateur.
- Systèmes Pokémon de base déjà présents selon la documentation.

### Limites et inconnues
- La limite de 40 cartes mentionnée dans la documentation doit être vérifiée précisément et confrontée à la taille de l'aventure envisagée.
- La couverture de l'arc complet arènes, badges, Elite Four, champion, Ligue et fin n'est pas encore démontrée.
- La documentation consultée présentait une contradiction concernant le surf ; ne pas le considérer comme fonctionnel sans test.
- Les sauvegardes, flags de progression, persistance des quêtes, états des PNJ, publication, comptes, quotas et disponibilité de l'hébergement doivent être vérifiés.
- L'ergonomie tactile sur iPhone n'a pas été testée physiquement.
- Le code est annoncé sous AGPL v3, mais les assets Pokémon/Emerald et autres ressources tierces ne sont pas couverts par cette licence et restent soumis aux droits de leurs titulaires.
- Le système est associé aux mécaniques de génération III ; la présence de données d'espèces plus récentes ne prouve pas que les mécaniques modernes sont implémentées.

**Conclusion provisoire :** DreamMist est le candidat prioritaire pour l'audit approfondi et un futur prototype, mais il n'est pas encore validé comme socle définitif.

## 3. OpenMon (MickaelVanhoutte) — second candidat
Liens : https://github.com/MickaelVanhoutte/openmon — https://mickaelvanhoutte.github.io/openmon/

Le dépôt présente un jeu web 2.5D fondé sur Svelte 5, TypeScript, Vite, Three.js/Threlte, avec combats au tour par tour, Pokédex, capture, inventaire, stockage, quêtes, scripts de cartes, évolution, sauvegardes et PWA. Des tests unitaires et E2E sont annoncés.

Une inspection du code a identifié des modules pour cartes, transitions, quêtes, donjons, sauvegardes, combats et Pokémon. Les cartes semblent gérer dimensions, collisions, rencontres, PNJ, scripts, objets et passages.

Limite déterminante : le mode donjon/roguelike est très présent. Il reste à démontrer qu'une campagne classique à cartes fixes, scénarisation libre et progression d'arènes peut être construite sans réécriture majeure. Des TODO/ROADMAP signalent aussi des éléments inachevés, notamment autour de la persistance d'états et de certains comportements mobiles/combats.

**Conclusion provisoire :** base techniquement riche, mais adéquation au gameplay souhaité incertaine.

## 4. Kanto Open World — utile surtout pour l'exploration
Lien : https://github.com/blixxurd/kanto

Projet web utilisant PixiJS 8, TypeScript, Vite et des scripts Python pour reconstruire l'exploration de Kanto depuis les sources/données de FireRed. Les éléments repérés comprennent grande carte extérieure, intérieurs par transitions, PNJ, collisions, déplacement et interactions de terrain.

Le dépôt demande de disposer d'une décompilation FireRed dans un répertoire `decomp/` pour l'extraction. Le README ne démontre pas un jeu complet avec combats, captures, progression, histoire, arènes et quêtes.

**Conclusion provisoire :** ne pas le présenter comme jeu complet ; probablement trop spécialisé et trop dépendant d'une base FireRed.

## 5. Autres moteurs et outils étudiés
- **Pokémon Essentials + RPG Maker XP** : base de systèmes Pokémon riche, mais RPG Maker XP est desktop Windows et ne donne pas directement un jeu navigateur mobile.
- **Pokémon Studio / PSDK** : spécialisé fangames mais workflow desktop ; la documentation consultée dépend encore de RPG Maker XP pour certains événements, avec une évolution annoncée en version 3.0 à vérifier.
- **OpenMon.IO** : framework Unity distinct du dépôt OpenMon navigateur ; workflow desktop et orientation IP originale. Ne pas confondre les deux.
- **OpMon** : projet Godot à historique de développement instable ; adéquation Pokémon officiels/navigateur non établie.
- **RPG Weaver** : outil RPG browser potentiel pour cartes et événements, mais ne fournit pas le système Pokémon complet.
- **PokéWebKit** : toolkit ROM GBA browser-based mais le README exige une installation Angular locale et `ng serve`; pas une solution cloud clé-en-main.
- **Pokémon DS Map Studio** : outil Java desktop pour cartes DS, pas moteur de jeu navigateur.
- **Tiled** : éditeur de cartes 2D desktop, utile seulement si le moteur choisi accepte son format.

## 6. Outils de création examinés
- **PixLab Online Tilemap Editor** (https://tilemap.pixlab.io/) : éditeur de tilemaps en ligne, export PNG/TMX/TMJ. Projets stockés dans le navigateur ; risque de perte des données de site sur Safari ; import TMX non confirmé et raccourcis clavier à tester sur téléphone. Outil de cartes, pas moteur Pokémon.
- **GenPKM / PKHeX Online** (https://genpkm.com/pokecreator) : outil de création/édition de Pokémon pour jeux compatibles, pas outil de développement de fangame.
- **Bylo.ai** : génération d'images/concepts, pas moteur ni éditeur de jeu.
- **VEED.IO** : création/édition de médias, utile éventuellement pour communication, pas construction du jeu.
- **PokéAPI** (https://pokeapi.co/) : données structurées à étudier ; ne fournit pas à elle seule les ressources graphiques/audio.
- **Pokémon Showdown** (https://github.com/smogon/pokemon-showdown) : code/données de simulation de combats à étudier comme référence, pas moteur d'aventure.

## 7. Éléments non réalisés
À la date de ce rapport :
- aucun candidat n'a été testé de bout en bout sur iPhone ;
- aucun prototype jouable Sunset Arise n'a été créé ;
- aucune vérification complète des sauvegardes et de la publication n'a été effectuée ;
- aucun test complet d'une campagne avec arènes, Ligue et fin n'a été réalisé ;
- aucun choix de moteur n'a été arrêté ;
- aucun délai fiable de réalisation ne peut encore être annoncé ;
- aucune mission n'a été envoyée à l'IA n°2.

## 8. Suite recommandée
1. Auditer en profondeur DreamMist (documentation, scripts, story, battles, maps, sauvegardes, publication et code).
2. Auditer les mêmes critères pour OpenMon.
3. Compléter Kanto Open World et les références desktop seulement sur les points où elles apportent une comparaison utile.
4. Construire une matrice de preuves, distinguer fonctions documentées et testées.
5. Après autorisation du porteur, réaliser un prototype court : départ/labo, choix starter, route, rencontre sauvage, capture, dresseur, mini quête, transition et sauvegarde.
6. Mesurer le travail d'adaptation réel avant toute estimation de calendrier.


## 9. Audit approfondi de DreamMist — 19 décembre 2026

Un examen statique du dépôt DreamMist et de ses documents a confirmé plusieurs points et corrigé certaines incertitudes :

- Le site public `https://dreammist.games/` est accessible et présente bien un éditeur de jeu Pokémon dans le navigateur.
- Le format IA `.city.json` est réel et documenté dans `public/agents.md`. Le guide fournit un processus de construction par script Node, import et vérification des problèmes.
- La limite est bien de **40 cartes intérieures et extérieures additionnelles au total** (la carte extérieure principale est distincte).
- L'éditeur et le jeu documentent les interactions tactiles : navigation par pincement/deux doigts dans l'éditeur, pavé directionnel, A et START en jeu sur téléphone/tablette. Aucun test physique iPhone n'a toutefois été réalisé.
- Le code expose les actions d'événement : dialogues, mouvements, attente, combat, objets, Pokémon, starter, argent, soins, étapes d'histoire, warp, questions oui/non et conditions.
- Le système story contient une histoire principale, des quêtes secondaires, des gates, des PNJ conditionnels et des récompenses.
- Les combats suivent les règles de génération III ; 1 025 espèces sont annoncées, mais cela ne garantit pas les mécaniques modernes de toutes les espèces.
- Les chefs d'arène peuvent donner un badge. Un système natif Elite Four/Ligue/Champion final n'a pas été démontré. Une simulation par étapes et combats scriptés est envisageable, mais doit être testée.
- La sauvegarde du jeu et de la progression du dresseur utilise Supabase si configuré ; sinon elle reste dans le navigateur et peut être perdue si les données du navigateur sont effacées.
- La licence AGPL couvre le code, pas les sprites, tilesets, musiques, sons et autres ressources Pokémon/Emerald.

Un rapport dédié est disponible dans `docs/DREAMMIST_AUDIT.md`. Il distingue les faits documentés, les éléments présents dans le code, les hypothèses et les tests encore nécessaires.

## 10. Nouveau candidat de veille : Tallgrass

Le site `https://tallgrass.games/` décrit un moteur/éditeur de jeu Pokémon DS-like très ambitieux : overworld 3D de HeartGold/SoulSilver, combats Black 2/White 2, données de 1 025 espèces, arènes, tournois, mini-jeux et exports web/Android.

Mais les limites sont décisives pour notre projet actuel :
- alpha ; téléchargement et code source annoncés comme à venir ;
- éditeur desktop uniquement (macOS, Windows, Linux) ;
- import nécessitant les ROMs de jeux que le créateur possède ;
- sauvegarde web et tests téléphoniques encore en cours ;
- iOS pas encore proposé comme export direct.

Tallgrass devient un comparateur technique intéressant, mais ne répond pas aujourd'hui à la contrainte de création uniquement sur téléphone. Aucun ROM ne sera demandé au porteur du projet.

## 11. Nouveaux projets secondaires repérés

- PokeBuilder : framework Godot 4.6 inspiré d'Essentials, https://github.com/Mu-L/PokeBuilder.
- Reliqui Studio : éditeur Windows pour Essentials, https://github.com/andyu19/Reliqui-Studio.
- RPG Studio MK : éditeur desktop C# de RPG 2D, https://github.com/Marijnher/RPG-Studio-MK.

Ils sont consignés comme références secondaires, pas comme solutions mobile validées.

## 12. Conclusion provisoire de cette session

DreamMist reste le candidat le plus concret et le plus accessible pour notre contrainte de création dans le navigateur. Il couvre déjà une part importante des systèmes d'une aventure classique, mais sa limite de cartes et l'absence de preuve de Ligue complète empêchent encore de l'adopter.

Tallgrass semble techniquement plus ambitieux pour une expérience DS, mais n'est pas publiquement disponible pour construire un projet aujourd'hui et son éditeur desktop/import ROM ne correspond pas à notre flux.

La suite logique est de terminer l'audit comparatif d'OpenMon sur les mêmes critères, puis de préparer le protocole de prototype DreamMist. Aucun prototype ni développement n'est lancé par ce rapport.


## 13. Audit OpenMon — 19 décembre 2026

L'inspection du dépôt OpenMon (MickaelVanhoutte) a confirmé une base web avec Svelte 5, TypeScript, Vite, Three.js/Threlte, combats, capture, équipe, stockage, quêtes, scripts, PWA et sauvegardes locales IndexedDB/localStorage.

Les cartes disposent d'une structure avec jonctions, PNJ, scripts, zones de combat et transitions. Toutefois, le README ne démontre pas un éditeur visuel no-code ni un workflow de création de région classique. Le mode dominant est le donjon procédural.

La gestion des quêtes est codée, mais le tableau de quêtes `QUESTS` est vide dans le fichier consulté. La sauvegarde comprend un commentaire TODO pour l'état des scripts ; la roadmap prévoit encore le durcissement des sauvegardes, l'export/import, des capacités inachevées et une synchronisation cloud future.

**Conclusion :** OpenMon est une référence technique secondaire pour ses systèmes, pas une fondation directe validée pour Sunset Arise. Rapport complet : `docs/OPENMON_AUDIT.md`.


## 14. Audit Kanto Open World

Rapport : `docs/KANTO_OPEN_WORLD_AUDIT.md`.

Kanto Open World fournit un moteur navigateur d'exploration de Kanto : overworld continu, intérieurs par transitions, PNJ, collisions, déplacements et effets de terrain. Il exige Node, Python et une copie locale du dépôt de décompilation pret/pokefirered pour extraire cartes et ressources. Le README ne démontre pas de combats, captures, équipe, histoire, quêtes, badges ou sauvegardes de campagne. Le projet n'est donc pas un jeu complet ni un outil de région originale. Décision : référence d'exploration uniquement, écartée comme fondation.

## 15. Audit des moteurs desktop

Rapport : `docs/DESKTOP_ENGINES_AUDIT.md`.

- Pokémon Studio/PSDK : moteur 2D Pokémon riche ; la documentation actuelle confirme encore RMXP requis pour les événements jusqu'à la sortie effective de Studio 3.0. La v3 annonce un éditeur d'événements intégré. Tiled est déjà recommandé pour les cartes.
- PokeBuilder : framework Godot 4.6 avec SQLite, systèmes de combat et éditeurs de données/animations ; le renderer mobile ne prouve pas un workflow de création sur iPhone ou un export navigateur.
- Reliqui Studio : éditeur Essentials très riche (cartes, événements, quêtes, animations, traduction), mais Windows 10/11.
- RPG Studio MK : environnement desktop cross-platform, fonctions Pokémon spécifiques et export web non établis.
- OpMon Lazuli : son README indique que le jeu n'est pas jouable et qu'aucun exécutable n'est distribué ; développement incertain, projet Pokémon-inspired avec ressources séparées.

## 16. Audit des services de données et outils de cartes

Rapport : `docs/DATA_AND_MAP_TOOLS_AUDIT.md`.

- PokéAPI : API REST GET sans clé, données structurées riches, fair use demandant la mise en cache locale. Source de données, pas moteur.
- Pokémon Showdown : simulateur de combats générations 1 à 9, code MIT, mais package Node non directement compatible navigateur selon son guide API. Référence combat potentielle, intégration à étudier.
- PixLab : éditeur de cartes web jusqu'à 500 × 500, calques et export Tiled TMX/TMJ. Correction : il ne réimporte pas TMX ; il réimporte son propre JSON backup. Les projets restent en IndexedDB navigateur et Safari peut effacer les données après 7 jours d'inactivité.
- GenPKM : éditeur de créatures pour jeux compatibles, pas outil de développement.
- Bylo.ai/VEED : outils de médias, hors chemin critique du moteur.

