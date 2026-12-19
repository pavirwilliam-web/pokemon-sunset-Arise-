# Audit comparatif — outils et moteurs desktop Pokémon

Date : 19 décembre 2026  
Statut : inspection documentaire et dépôts publics ; aucun logiciel desktop n'a été installé ni exécuté.

## 1. Pokémon Studio / PSDK

Liens : https://pokemonworkshop.com/ ; https://docs.pokemonworkshop.com/ ; https://download.psdk.pokemonworkshop.com/

PSDK est un starter kit spécialisé pour les RPG de capture de monstres en 2D. La documentation actuelle présente un moteur LiteRGSS2 sous Ruby, des systèmes Pokémon, quêtes, combats doubles/triples, FollowMe, événements de combat, baies et autres systèmes. La chaîne d'outils documentée utilise Tiled pour les cartes, Pokémon Studio pour les données et encore RPG Maker XP pour les événements. La documentation officielle confirme que RPG Maker XP reste nécessaire tant que la version 3.0 n'est pas publiée.

La version 3.0 annoncée doit remplacer l'éditeur d'événements RMXP par un système intégré moderne, no-code/low-code, avec conditions imbriquées. La documentation de migration recommande déjà de passer les cartes à Tiled pour préparer cette transition. Mais une annonce « coming soon » ou un plan 2026 n'est pas une version disponible : la date effective et les fonctions livrées doivent être vérifiées au moment d'un éventuel choix.

**Atouts :** systèmes Pokémon déjà fournis, outil spécialisé, Tiled pour les cartes, éditeur de base de données, support de nombreuses mécaniques de fangame.

**Limites pour Sunset Arise :** workflow desktop, RMXP toujours nécessaire dans la version documentée actuelle, Tiled est également desktop, runtime LiteRGSS/Ruby pas un export navigateur prêt à l'emploi. Il faudrait un PC et un portage web séparé ou une architecture de déploiement non documentée.

**Décision :** référence fonctionnelle très utile, mais pas solution immédiate au besoin téléphone + jeu navigateur.

## 2. PokeBuilder — Mu-L

Dépôt : https://github.com/Mu-L/PokeBuilder

PokeBuilder est un framework Godot 4.6 inspiré de Pokémon Essentials v21.1. Il remplace le stack RMXP/Ruby par GDScript et SQLite, possède une base de données Pokémon, des classes runtime, BattleManager, SaveSystem, SceneManager, éditeur de base de données et outil d'animations. Il annonce un renderer Godot Mobile, des feature flags pour des mécaniques de différentes générations et une conversion PBS vers SQLite.

Le dépôt décrit un projet Godot à ouvrir et éditer dans l'éditeur Godot. « Mobile renderer » désigne le profil de rendu destiné aux appareils mobiles ; cela ne prouve pas que le créateur peut travailler depuis Safari/iPhone, ni qu'un export HTML5/web mobile est prêt et testé. La présence d'un outil de base de données ne prouve pas qu'un éditeur complet de cartes, événements, quêtes et campagne est fourni.

Le dépôt public consulté est encore petit (22 commits au moment de la consultation du résultat GitHub), avec documentation très détaillée mais maturité réelle et couverture fonctionnelle à tester.

**Décision :** référence de systèmes et candidat desktop secondaire, non adapté au workflow téléphone/navigateur en l'état.

## 3. Reliqui Studio

Dépôt : https://github.com/andyu19/Reliqui-Studio

Éditeur tout-en-un pour Pokémon Essentials, annoncé Windows 10/11 64-bit. Le README présente un éditeur de cartes, événements, recettes d'événements, données Pokémon, dresseurs, rencontres, animations de combat, quêtes, traduction des dialogues et follower Pokémon. Il édite les fichiers du projet Essentials et évite d'ouvrir RPG Maker XP pour de nombreuses tâches.

C'est l'un des outils desktop les plus intéressants pour réduire le travail manuel dans un fangame Essentials. Mais il reste Windows uniquement, s'appuie sur une base d'engine Essentials et ne produit pas directement un jeu navigateur mobile.

**Décision :** excellent comparateur d'ergonomie et de fonctionnalités d'éditeur ; écarté pour le flux de travail actuel faute de PC et d'export web démontré.

## 4. RPG Studio MK

Dépôt : https://github.com/Marijnher/RPG-Studio-MK

Éditeur desktop cross-platform (Windows, Linux, macOS) en C#/.NET, avec runtime Ruby embarqué et architecture de jeu 2D. Le dépôt et ses dépendances indiquent un environnement desktop à installer/compiler. Les fonctionnalités spécifiques à un fangame Pokémon classique, l'import de projets Essentials, l'export navigateur/mobile et la maturité de l'éditeur ne sont pas établis par les informations examinées.

**Décision :** référence secondaire de moteur RPG desktop, pas une fondation Pokémon navigateur validée.

## 5. OpMon Lazuli

Dépôt : https://github.com/OpMonTeam/OpMon

Le README officiel précise que le projet a connu plusieurs redémarrages et que l'équipe ne le considère pas actuellement jouable ni prête à distribuer des exécutables. L'auteur décrit un plan personnel de recréer Pokémon Émeraude dans Godot pour apprendre/tester des mécaniques, puis éventuellement publier un cœur de jeu sans assets Pokémon ; il indique qu'il n'y a aucune garantie de finalisation rapide.

La licence du code est GPLv3, tandis que les créations graphiques originales sont sous une licence artistique séparée. Le projet est Pokémon-inspired/OpMon, pas un jeu avec Pokémon officiels prêt à réutiliser.

**Décision :** écarté comme base pratique pour Sunset Arise. Historique et statut public ne permettent pas de compter sur un jeu réutilisable ou jouable aujourd'hui.

## Conclusion comparative

| Projet | Systèmes Pokémon préexistants | Éditeur visuel | Téléphone seul | Jeu navigateur |
|---|---|---|---|---|
| PSDK / Pokémon Studio actuel | Élevés | Oui, plusieurs outils desktop | Non | Non établi |
| Pokémon Studio 3.0 annoncé | Ambition élevée | Système d'événements intégré annoncé | Non établi | Non établi |
| PokeBuilder | En développement | Base de données/animations ; carte/événements à clarifier | Non | Non établi |
| Reliqui Studio | Via Essentials | Très complet sur desktop | Non | Non |
| RPG Studio MK | Non établi | Éditeur RPG desktop | Non | Non établi |
| OpMon | Non jouable selon README | Non pertinent pour notre usage | Non | Non |

Ces outils peuvent être utiles comme références ou pour une équipe disposant d'un ordinateur, mais aucun ne remplace DreamMist dans la contrainte actuelle de création depuis un téléphone et de jeu directement dans le navigateur.
