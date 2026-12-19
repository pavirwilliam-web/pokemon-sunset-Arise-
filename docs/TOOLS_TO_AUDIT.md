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


### PokéWebKit
https://github.com/jugales/pokewebkit
https://pokewebkit.com/

**Catégorie :** toolkit de ROM-hacking GBA dans le navigateur, et non moteur de fangame autonome.

**Fonctions documentées dans le projet et son fil de développement :**
- Éditeur du monde : cartes, blocs/tiles, permissions de déplacement, connexions et données de carte.
- Gestion des entités de carte : PNJ, panneaux, warps, scripts de tuiles et rencontres sauvages.
- Éditeurs de Pokémon/monstres, dresseurs/équipes, objets et éléments de décor de combat.
- Édition de scripts XSE annoncée dans le fil de développement.
- Écriture des modifications en mémoire dans le navigateur, puis export d'une nouvelle ROM téléchargée ; le fichier source n'est pas écrasé.
- Versions de ROM explicitement annoncées dans le fil : Pokémon FireRed USA 1.0 et Pokémon Emerald USA 1.0. Ne pas présumer la compatibilité avec d'autres révisions ou hacks étendus.
- Le module NDS mentionné dans le fil est un explorateur de fichiers NDS très rudimentaire, pas un éditeur de cartes/jeu DS complet.

**État et limites vérifiables :**
- Le README du dépôt décrit toujours l'outil comme un éditeur de données ROM Pokémon GBA et demande d'installer Angular sur un PC, puis de lancer `ng serve`. Le `package.json` utilise Angular 13.3 et TypeScript 4.6 : il s'agit d'un projet source à construire/lancer, pas d'un studio cloud prêt à l'emploi.
- Le dépôt consulté présente 23 commits et aucun onglet Releases visible. Le README est très bref et ne fournit pas de guide utilisateur complet, de matrice de compatibilité mobile ni de procédure de support.
- Le fil communautaire présente le projet comme alpha/expérimental et mentionne des limites de sauvegarde, des fonctions inachevées et une interface mobile peu pratique à l'époque. Des messages communautaires ultérieurs signalent que le site public ne s'ouvre plus correctement ; l'accès actuel à pokewebkit.com n'a pas pu être confirmé pendant cet audit.
- L'auteur indique que le traitement ROM se fait côté navigateur et non sur un serveur. C'est une description du fonctionnement annoncé, pas une vérification indépendante de sécurité.
- Le README dit que la logique et les données du dépôt peuvent être réutilisées avec crédit, mais aucun fichier de licence standard n'a été confirmé dans l'arborescence consultée. Ne pas considérer les assets Pokémon ou les ROMs comme libres de droits.
- Compatibilité iPhone/Safari actuelle, ergonomie tactile, import/export sur iOS et stabilité sur des ROMs réelles : non testés.
- Ce flux exige une ROM compatible. Cela ne correspond pas à notre objectif de créer un nouveau jeu web autonome et ne doit pas devenir une dépendance du projet.

**Décision pour Pokémon Sunset Arise : écarté comme base de développement.** À conserver uniquement comme référence historique/technique pour comprendre l'édition de cartes et de données GBA en navigateur. Aucun test sur ROM et aucun développement ne sont autorisés ou nécessaires à ce stade.

**Sources consultées :**
- Dépôt et README : https://github.com/jugales/pokewebkit
- Configuration technique : https://github.com/jugales/pokewebkit/blob/master/package.json
- Présentation et liste des outils/limites (fil communautaire, 2021) : https://www.pokecommunity.com/threads/alpha-pok%C3%A9webkit-a-browser-based-toolkit-for-editing-gba-nds-rom-data.456210/
- Évolutions annoncées (scripts XSE et explorateur NDS) : https://www.pokecommunity.com/threads/alpha-pok%C3%A9webkit-a-browser-based-toolkit-for-editing-gba-nds-rom-data/page-2
- Signalements communautaires ultérieurs sur l'accès au site : https://www.pokecommunity.com/threads/alpha-pok%C3%A9webkit-a-browser-based-toolkit-for-editing-gba-nds-rom-data/page-4
