# Catalogue central des ressources de Pokémon Sunset Arise

Dernière mise à jour : 21 décembre 2026  
Branche de référence : `main`

Ce document est le registre central de **tout ce que le jeu devra posséder** : ressources visuelles et audio, données Pokémon, cartes, animations, interface, données de combat, scripts et documents de mécaniques. Il complète les audits détaillés ; il ne les remplace pas.

**Règle de statut :** « présent » signifie que des fichiers sont suivis dans Git ; cela ne signifie pas qu'ils ont été validés dans le moteur. « À acquérir » signifie qu'aucun fichier utilisable n'a encore été vérifié dans le dépôt. Les droits, crédits, dimensions, mapping et compatibilité doivent être vérifiés séparément.

## 1. Arborescence de référence

| Famille | Dossier cible | Contenu attendu |
|---|---|---|
| Pokémon d'exploration | `assets/pokemon/overworld/` | Sprites libres, directions, états et variantes de formes/shiny |
| Pokémon de combat | `assets/pokemon/battle/` | Sprites avant/arrière, poses, animations de combat, formes alternatives |
| Méga-Évolution | `assets/pokemon/battle/mega/` | Sprites animés des Méga-Pokémon, effets et séquences dédiées |
| Pokémon boîte/équipe | `assets/pokemon/box/` | Icônes chibi/box et variantes |
| Personnages humains | `assets/characters/overworld/` | Protagonistes, PNJ, dresseurs, animations et poses DS |
| Cartes et tilesets | `assets/tilesets/` | Terrains, bâtiments, végétation, objets, intérieurs et autotiles |
| Interface | `assets/ui/` | Menus, HUD, sac, équipe, PC, Pokédex, dialogues, écrans tactiles |
| Objets | `assets/items/` | Icônes d'objets, Balls, objets tenus, Méga-Gemmes et Méga-Anneau |
| Audio | `assets/audio/` | Cris, effets sonores, musiques originales et ambiances |
| Données Pokémon | `data/pokemon/` | Espèces, formes, stats, capacités, talents, évolutions, learnsets |
| Données de combat | `data/battle/` | Règles, dégâts, statuts, IA, formats et paramètres de combat |
| Cartes du jeu | `data/maps/` (à créer) | Cartes, connexions, collisions, événements et métadonnées de zones |
| Mécaniques et architecture | `docs/` | Spécifications, décisions validées, règles et architecture technique |
| Scripts d'import/audit | `scripts/` et `.github/workflows/` | Import reproductible, contrôles, inventaires et vérifications |

Les fichiers sources volumineux ou soumis à des droits particuliers restent dans leur dossier de provenance ; les versions converties destinées au jeu seront séparées et documentées.

## 2. État des ressources déjà présentes

### Pokémon
- **Exploration : PRÉSENT, couverture à contrôler.** Pack GameDataPacks Gen 9 sous `assets/pokemon/overworld/gamedatapacks/gen9/` ; l'audit a compté 2 726 fichiers. Cela ne garantit pas que chaque espèce, forme, shiny, direction ou animation est complète.
- **Boîte/équipe : PRÉSENT.** Ressources PokéSprite/PokeAPI sous `assets/pokemon/box/` ; contrôler les correspondances d'espèces et les variantes avant intégration.
- **Combat : À AUDITER.** Les GIF Pokémon Showdown présents sous `assets/pokemon/showdown/` sont une bibliothèque source ; leur mapping, leur couverture et leur adéquation au rendu final doivent être contrôlés avant de les considérer comme le système de combat final.
- **Méga-Évolution : PARTIEL.** Les dix GIF fournis dans cette conversation sont répertoriés dans `assets/pokemon/battle/mega/animated/README.md`. Leurs octets ne sont pas encore ajoutés au dépôt : le registre conserve les noms d'origine, dimensions et nombre de frames pour préparer leur dépôt sans les confondre avec des ressources déjà commitées.

### Personnages
- **Humains DS : PRÉSENT.** Packs source Gen 4 et Gen 5 sous `assets/characters/overworld/ds/source-packs/` ; 1 067 fichiers recensés dans l'audit. Le mapping des animations et la sélection des personnages propres au scénario restent à faire.

### Environnements et tilesets
- **Tilesets CC0 de départ : PRÉSENTS, couverture limitée.** Quatre PNG ont été recensés dans le registre d'acquisition.
- **Printemps/verdure : PARTIEL.** Les ressources CC0 disponibles peuvent servir de base, sans constituer un décor régional complet.
- **Automnal : À ACQUÉRIR / VÉRIFIER.** Il faut un ensemble cohérent de sols, arbres, feuillages, herbes, falaises, bâtiments et transitions aux couleurs d'automne.
- **Neige/hiver : À VÉRIFIER.** Ne pas marquer comme acquis sur la seule base du scan Re:Union DX : l'audit du dépôt actuel ne confirme pas encore un pack de tilesets neige complet et utilisable.
- **Jungle luxuriante : À ACQUÉRIR / VÉRIFIER.** Vérifier végétation dense, sols, eau, rochers, lianes, arbres et transitions.
- **Désert : À ACQUÉRIR / VÉRIFIER.** Les tilesets de Pokémon Noir/Blanc sont une piste de recherche, pas une ressource déjà présente ni une autorisation d'extraction/redistribution. Chercher une source autorisée ou un pack original compatible.
- **Intérieurs : PARTIEL.** Dossier dédié présent, mais la couverture des maisons, boutiques, centres Pokémon, bâtiments importants et donjons doit être inventoriée.

Chaque environnement doit être contrôlé comme un kit complet : sols, bords/transitions, reliefs, arbres, végétation, eau, rochers, bâtiments, objets, ombres et variantes saisonnières. Une image isolée ne valide pas un biome.

### Interface et objets
- **Interface Galar : PRÉSENTE comme source graphique** sous `assets/ui/galar/montmoguri/`; adaptation au moteur et aux écrans mobiles non validée.
- **Icônes d'objets PokéSprite : PRÉSENTES** sous `assets/items/pokesprite/`; conserver les crédits et vérifier les variantes nécessaires.
- **Audio : PARTIELLEMENT PRÉSENT.** Les cris Pokémon et certains effets sonores sont importés. Les musiques et ambiances restent à acquérir ; ne pas utiliser de musiques Nintendo sans droits documentés.

## 3. Fichiers de données et mécaniques à posséder

Les mécaniques ne sont pas des sprites : elles doivent être représentées par des spécifications, des données et, plus tard, du code testable.

| Domaine | Fichiers/données attendus | Référence actuelle |
|---|---|---|
| Pokédex | espèces, formes, types, stats, talents, évolutions | `data/pokemon/` et dossier scénario/Pokédex à compléter |
| Combat | calcul des dégâts, précision, critiques, statuts, priorités, météo, terrains | `data/battle/` + spécifications de combat |
| IA dresseurs | choix des attaques, changements, objets, difficulté, formats | spécifications et futurs modules de combat |
| Méga-Évolution | compatibilités, Méga-Gemmes, Méga-Anneau, activation, transformations, effets | audit Re:Union DX à terminer ; décisions du jeu à documenter |
| Capture | calculs de capture, Balls, capture directe, Parfum | spécification de capture |
| Pokémon visibles | déplacement, comportements, réactions, apparition et despawn | spécification exploration/overworld |
| Événements | épidémies, météo, cycle jour/nuit, événements de zone | données de zones et spécification exploration |
| Progression | expérience, EV/IV, objets, équipe, PC, sauvegarde | spécifications de progression et données Pokémon |
| Monde | cartes, collisions, interactions, transitions, connexions | `data/maps/` à créer |
| Économie/quêtes | monnaie, boutiques, Mew Caf, récompenses, inventaires | spécifications économie et quêtes |
| Réseau | comptes, sauvegardes croisées, échanges, combats en ligne, présence partagée | architecture réseau à définir |
| Plateformes | navigateur, Android APK, contrôles tactiles, sauvegardes | architecture technique à définir |

Les règles de jeu validées doivent être reprises depuis les documents de décision existants, et non recopiées avec des valeurs différentes dans ce catalogue.

## 4. Contrôle de complétude par environnement

| Environnement | Sols | Végétation | Reliefs/rochers | Eau | Bâtiments/props | Transitions | Statut global |
|---|---|---|---|---|---|---|---|
| Tempéré/verdoyant | À contrôler | À contrôler | À contrôler | À contrôler | À contrôler | À contrôler | Partiel |
| Automnal | À acquérir | À acquérir | À acquérir | À acquérir | À acquérir | À acquérir | Manquant |
| Neige/hiver | À vérifier | À vérifier | À vérifier | À vérifier | À vérifier | À vérifier | Non confirmé |
| Jungle luxuriante | À acquérir | À acquérir | À acquérir | À acquérir | À acquérir | À acquérir | Manquant |
| Désert | À acquérir | À acquérir | À acquérir | À acquérir | À acquérir | À acquérir | Manquant |

## 5. Prochaines vérifications à effectuer

1. Terminer l'audit spécialisé Re:Union DX pour identifier les ressources Méga-Évolution et les mécaniques présentes ; distinguer les fichiers trouvés des fichiers effectivement exportés.
2. Ajouter les GIF reçus au dépôt après dépôt binaire, avec leur nom d'origine conservé dans le manifeste et leur identité Pokémon confirmée.
3. Faire un inventaire technique des dimensions, grilles, frames, directions et variantes des sprites de combat et d'exploration.
4. Compléter la recherche des kits automnal, neige, jungle et désert ; ne pas confondre une piste de source avec un fichier acquis.
5. Créer le dossier `data/maps/` quand les premières données de cartes seront prêtes ; ne pas inventer de cartes tant que le scénario/région n'est pas stabilisé.
6. Maintenir les notices de provenance, crédits, permissions rapportées et licences pour chaque famille de fichiers.

## 6. Documents de référence

- `docs/GENERAL_ASSETS_AUDIT.md`
- `docs/resources/DS_ASSET_ACQUISITION_STATUS.md`
- `docs/resources/EXTERNAL_RESOURCE_ACQUISITION_REGISTER.md`
- `docs/resources/OVERWORLD_ENVIRONMENT_AND_SHINY_POKEMON_ASSET_AUDIT.md`
- `docs/EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md`
- `docs/GLOBAL_INVENTORY_AND_ROADMAP.md`

**Important :** ce catalogue est un tableau de bord des fichiers requis et de leur état. Il ne déclare aucune ressource « prête pour le jeu » sans contrôle de provenance, intégrité, compatibilité, mapping et test dans le moteur.
