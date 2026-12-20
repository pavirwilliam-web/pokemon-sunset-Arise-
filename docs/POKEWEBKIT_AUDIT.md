# Audit PokéWebKit

**Projet :** Pokémon Sunset Arise  
**Date de vérification :** 19 décembre 2026  
**Dépôt analysé :** https://github.com/jugales/pokewebkit

## Conclusion

PokéWebKit est un toolkit de ROM-hacking Pokémon GBA qui fonctionne dans un navigateur, pas un moteur permettant de créer un nouveau fangame web indépendant. Il est donc **écarté comme base de Pokémon Sunset Arise**. Son intérêt résiduel est celui d'une référence technique sur l'édition de données et de cartes GBA.

## Ce que l'outil propose

Le dépôt et son fil de développement décrivent plusieurs éditeurs :
- Monde : cartes, tiles/blocs, permissions de déplacement, connexions et données de carte.
- Entités : PNJ, panneaux, warps, scripts de tuiles et rencontres.
- Pokémon/monstres : noms, statistiques, types et sprites, selon les fonctions annoncées.
- Dresseurs : noms, textes, sprites et équipes.
- Objets : noms, descriptions, prix, poches et sprites.
- Décors de combat : fonds, positions et interface.
- Édition de scripts XSE annoncée dans le fil communautaire.
- Export des modifications sous forme d'un nouveau fichier ROM téléchargé depuis le navigateur.

La compatibilité explicitement annoncée dans la présentation communautaire est Pokémon FireRed (USA) 1.0 et Pokémon Emerald (USA) 1.0. Le fil mentionne également un explorateur de fichiers NDS rudimentaire, sans démontrer un éditeur complet de jeux DS.

## État technique et maturité

Le README du dépôt indique qu'il faut installer Angular sur un ordinateur, installer les dépendances et lancer `ng serve`. Le `package.json` récupéré dans le dépôt utilise Angular 13.3 et TypeScript 4.6. Le dépôt consulté compte 23 commits et ne présente pas de Releases publiées.

Le projet est donc un code source à lancer/construire, même si l'application visée est une interface web. Ce n'est pas un service hébergé et garanti prêt à l'emploi. Le fil de développement le décrit comme alpha et signale des fonctions incomplètes, des précautions de sauvegarde et une interface mobile peu pratique. Des messages communautaires postérieurs signalent des difficultés d'accès au site public ; l'accès actuel n'a pas pu être confirmé lors de cet audit.

L'auteur décrit un traitement des données ROM directement dans le navigateur, sans téléversement sur un serveur. Cette affirmation provient de la présentation du projet et n'a pas fait l'objet d'un audit de sécurité indépendant.

## Limites et inconnues

- Pas de preuve d'une compatibilité iPhone/Safari actuelle ni d'une ergonomie tactile satisfaisante.
- Pas de test réel de chargement ou d'export sur iPhone.
- Pas de matrice complète de compatibilité avec les révisions de ROM ou les ROM hacks étendus.
- Pas de preuve d'un système de campagne original autonome, de publication web d'un jeu créé, ou d'un moteur de combats intégré pour un fangame indépendant.
- Le flux dépend d'une ROM compatible et produit une ROM modifiée ; il ne produit pas le type de jeu navigateur indépendant recherché.
- Le README autorise la réutilisation de la logique et des données avec crédit, mais aucun fichier de licence standard n'a été confirmé dans l'arborescence consultée. Les ROMs et ressources Pokémon ne sont pas pour autant libres de droits.

## Décision pour Sunset Arise

**Écarté comme moteur et comme base de création.** Il ne satisfait pas le besoin central : concevoir une région et une aventure Pokémon originale, puis les publier comme jeu web mobile sans passer par un workflow de ROM-hacking.

À conserver uniquement comme référence technique éventuelle pour les formats et structures de données GBA. Aucun besoin de le tester sur une ROM ni de l'installer ; ChatGPT poursuit l'audit documentaire et l'IA numéro 2 reste affectée à l'inventaire général hors combat.

## Sources

- Dépôt et README : https://github.com/jugales/pokewebkit
- Configuration : https://github.com/jugales/pokewebkit/blob/master/package.json
- Présentation et fonctions annoncées : https://www.pokecommunity.com/threads/alpha-pok%C3%A9webkit-a-browser-based-toolkit-for-editing-gba-nds-rom-data.456210/
- Évolutions annoncées, dont XSE et explorateur NDS : https://www.pokecommunity.com/threads/alpha-pok%C3%A9webkit-a-browser-based-toolkit-for-editing-gba-nds-rom-data/page-2
- Signalements communautaires ultérieurs sur l'accès au site : https://www.pokecommunity.com/threads/alpha-pok%C3%A9webkit-a-browser-based-toolkit-for-editing-gba-nds-rom-data/page-4
