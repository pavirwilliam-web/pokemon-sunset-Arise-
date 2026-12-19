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
