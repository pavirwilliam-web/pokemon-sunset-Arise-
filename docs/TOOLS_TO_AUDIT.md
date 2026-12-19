# Registre des outils disponibles à évaluer

Cette liste distingue les outils de création de contenu des moteurs de jeu et des outils de développement. Aucun outil n'est considéré comme adopté avant test.

## Outils navigateur

### DreamMist Editor
https://dreammist.games/
Éditeur/moteur spécialisé monster-catching. À examiner comme environnement intégré : création de cartes, placement d'entités, scripts, tests immédiats, import/export de `.city.json`, publication et partage.

### PixLab Online Tilemap Editor
https://tilemap.pixlab.io/
Éditeur de tilemaps en ligne, calques, outils de peinture et exports PNG/TMX/TMJ annoncés.
Limites déjà repérées : projets stockés côté navigateur ; risque de perte de données de site sur Safari ; import TMX non annoncé (l'outil semble importer son propre JSON de sauvegarde) ; ergonomie clavier à tester sur iPhone. Utile pour cartes seulement, ne fournit pas les systèmes Pokémon.

### GenPKM / PKHeX Online
https://genpkm.com/pokecreator
Outil d'édition/création de Pokémon pour jeux compatibles, pas un éditeur de jeu ni un moteur de fangame. Ne pas le confondre avec une base de données de contenu intégrable.

### Bylo.ai Pokémon Generator
https://bylo.ai/
Génération d'images/concepts. Outil artistique éventuel, pas moteur, éditeur de cartes ou système de jeu. Vérifier les conditions d'utilisation et les risques de propriété intellectuelle.

### VEED.IO
https://www.veed.io/
Outil général de génération/édition vidéo et médias. Utilité possible pour promotion/vidéos, pas pour construire le jeu lui-même. Vérifier les plans, export et droits si utilisé.

### Tallgrass
https://tallgrass.games/
Éditeur/moteur DS-like en 3D, annoncé MIT, alpha et source/téléchargement à venir. Le jeu peut exporter vers le web et Android, mais l'éditeur tourne sur macOS/Windows/Linux. L'import de contenu s'appuie sur des ROMs détenues par le créateur. À surveiller, pas utilisable dans le flux téléphone uniquement aujourd'hui.

## Résultats des audits d'outils
- PokéAPI et Pokémon Showdown : rapport `docs/DATA_AND_MAP_TOOLS_AUDIT.md`. Le premier est une API de données GET à mettre en cache ; le second un simulateur de combat côté Node, non directement navigateur.
- PixLab : même rapport. Export Tiled TMX/TMJ confirmé ; réimport TMX non disponible, seul son JSON backup est réimportable. Données locales navigateur avec risque de purge Safari après inactivité.
- GenPKM : outil de création de Pokémon pour jeux existants, pas pipeline de fangame.
- Bylo.ai et VEED : outils médias optionnels, hors moteur.

## Outils desktop / développement

### PokeBuilder
https://github.com/Mu-L/PokeBuilder
Framework Godot 4.6 inspiré de Pokémon Essentials, avec SQLite et outils visuels. À auditer pour ses systèmes et sa licence, mais pas une solution navigateur hébergée.

### Reliqui Studio
https://github.com/andyu19/Reliqui-Studio
Éditeur Windows pour Pokémon Essentials ; cartes, données, événements et animations. Non compatible avec le flux téléphone seul.

### RPG Studio MK
https://github.com/Marijnher/RPG-Studio-MK
Éditeur desktop C# pour RPG 2D de style Pokémon, en développement. À comparer comme outil desktop seulement.

### Tiled
https://www.mapeditor.org/
Éditeur de cartes 2D reconnu, formats TMX/JSON. Desktop ; utile si un moteur accepte ses exports, mais peu adapté au flux téléphone uniquement.

### Pokémon DS Map Studio
Outil spécialisé cartes DS Gen IV/V, desktop Java. Non pertinent pour un jeu navigateur sans pipeline d'import spécifique.

### Pokémon Studio / PSDK
Outils desktop de création de fangames ; dépendances et capacités à vérifier selon versions. Pas d'équivalence automatique avec un moteur web.

### RPG Maker XP
Éditeur desktop Windows, associé à Pokémon Essentials. Ne répond pas à la contrainte téléphone/navigateur sans solution de portage distincte.

### GitHub
https://github.com/
Dépôt central du projet, versionnement, issues, documentation et coordination des livrables. Le dépôt actuel est `pavirwilliam-web/pokemon-sunset-Arise-`.

### Environnements cloud possibles
- GitHub Codespaces : https://github.com/features/codespaces
- Replit : https://replit.com/
À évaluer seulement si le moteur choisi exige un environnement de développement. Ne pas présumer qu'un de ces services est déjà configuré, gratuit ou suffisant sur mobile.

## Services de données et systèmes

### PokéAPI
https://pokeapi.co/
Source de données structurées Pokémon à étudier : espèces, types, attaques, capacités, évolutions et autres métadonnées. Vérifier couverture, version, limites, attribution et possibilité d'export statique. Les données ne remplacent pas les sprites, sons, musiques ou autres ressources visuelles.

### Pokémon Showdown
https://github.com/smogon/pokemon-showdown
Code et données de simulation de combats Pokémon à examiner comme référence de règles/données. Vérifier licence, périmètre des générations et effort d'intégration ; ce n'est pas un jeu d'aventure ni un éditeur de région.

## Ressources et droits
Les données textuelles structurées, les règles de combat, les sprites, les tilesets, les musiques et les sons sont des catégories distinctes. L'existence d'un dépôt open source ne signifie pas que les ressources Pokémon qu'il contient sont libres de redistribution. Tout choix de ressources doit être accompagné d'une vérification de licence et de provenance. Le projet doit rester transparent sur son statut de fangame non officiel et les risques de propriété intellectuelle.

## Pour chaque outil, l'audit doit consigner
- rôle exact et catégorie ;
- appareils et navigateurs compatibles ;
- compte, prix, quotas et hébergement ;
- formats d'import/export ;
- fonctions effectivement testées ;
- limites documentées ;
- licence du code et droits sur les assets ;
- dépendances techniques ;
- intérêt concret pour Sunset Arise ;
- décision : retenu, complément, écarté ou à retester.
