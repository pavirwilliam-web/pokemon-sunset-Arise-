# Inventaire des ressources de combat réutilisables

Date : 2026-12-20

## Objectif

Éviter de documenter manuellement des mécaniques déjà décrites ou implémentées dans des projets open source. Cet inventaire repère les sources existantes, leur contenu, leur recouvrement avec les données déjà présentes dans Sunset Arise et les limites à respecter.

Cet inventaire n'importe pas encore de nouveau code et ne programme pas le moteur du jeu.

## Décision de référence

- **Pokémon Showdown** est la source technique principale pour les données et les comportements du combat.
- **Smogon Damage Calculator** est une source complémentaire spécialisée pour les formules et cas particuliers de calcul de dégâts.
- Les deux dépôts sont publiés sous licence MIT à leurs révisions inspectées.
- Révisions examinées :
  - Pokémon Showdown : `fffbaec21d70695badea6bdf6b6c2d2747c56954`
  - Damage Calculator : `0aba2bafa921411820a15047e78891d51ee91bd6`

Pokémon Showdown décrit son Dex comme donnant accès aux données des jeux les plus récents par défaut, et ses mods permettent d'interroger les générations antérieures. La révision épinglée utilisée par Sunset Arise sert donc de base de référence Gen9. Le Damage Calculator identifie explicitement son fichier `gen789.ts` comme la logique commune aux générations 7, 8 et 9, avec les branches et exceptions Gen9 présentes dans le code.

## 1. Pokémon Showdown — inventaire du dépôt épinglé

Dépôt : https://github.com/smogon/pokemon-showdown

Révision : `fffbaec21d70695badea6bdf6b6c2d2747c56954`

Arbre GitHub inspecté : 1 226 entrées, arbre complet non tronqué.

### Données de référence

| Fichier | Contenu réutilisable | État dans Sunset Arise |
|---|---|---|
| `data/pokedex.ts` | Espèces, formes, types, stats de base, poids, tailles, capacités, évolutions et métadonnées | Déjà partiellement représenté dans JSON Gen9 et PokéAPI |
| `data/moves.ts` | Attaques, puissance, précision, PP, catégorie, type, cibles, flags, propriétés et callbacks d'effets | Catalogue statique déjà extrait dans JSON Gen9 ; callbacks non exécutables dans le JSON |
| `data/abilities.ts` | Capacités, descriptions, propriétés, déclencheurs et callbacks | Catalogue déjà extrait ; logique des callbacks absente du JSON |
| `data/items.ts` | Objets de combat, effets, propriétés et callbacks | Catalogue déjà extrait ; logique des callbacks absente du JSON |
| `data/conditions.ts` | Statuts, états volatils, météo, terrains/conditions et effets temporaires | 35 conditions extraites et classées ; quatre terrains désormais dans une collection dédiée |
| `data/learnsets.ts` | Apprentissage des attaques et méthodes | Learnsets Gen9 extraits ; formes sans learnset direct couvertes par héritage explicite |
| `data/formats-data.ts` | Données de formats et métadonnées d'utilisation | À filtrer : une partie sert à la simulation compétitive et non aux règles d'une aventure |
| `data/typechart.ts` | Efficacité des types et interactions spéciales | Encodage déjà extrait dans la base ; tableau PokéAPI documenté séparément |
| `data/natures.ts` | Natures et modifications de statistiques | 25 natures déjà extraites |
| `data/rulesets.ts` | Règles de validation et règles de formats | Source à examiner avec prudence : mélange règles de jeu, formats et clauses compétitives |

Les fichiers de données contiennent souvent des callbacks TypeScript et des références vers des scripts du simulateur. Ils ne sont donc pas tous des fichiers de documentation textuelle autonomes.

### Moteur et comportements

Les dossiers et fichiers suivants forment le moteur de simulation :

| Chemin | Domaine |
|---|---|
| `sim/battle.ts` | Orchestration du combat et séquencement général |
| `sim/battle-actions.ts` | Choix et résolution des actions |
| `sim/battle-queue.ts` | Ordre et file d'exécution des actions |
| `sim/field.ts` | Terrain, météo, environnement et côtés du terrain |
| `sim/pokemon.ts` | État, statistiques, statut et transformations des Pokémon |
| `sim/side.ts` | État des équipes et effets propres à chaque côté |
| `sim/state.ts` | État et données partagées de simulation |
| `sim/dex-*.ts`, `sim/dex.ts` | Accès et normalisation des données du Dex |
| `sim/prng.ts` | Génération aléatoire utilisée par la simulation |
| `sim/team-validator.ts` | Validation d'équipes selon les règles d'un format |

Le moteur est la source la plus riche pour retrouver les interactions réelles entre effets. Il ne s'agit toutefois pas d'un manuel de jeu narratif prêt à l'emploi : il est conçu pour simuler des combats Pokémon selon les formats et règles pris en charge par Showdown.

### Documentation technique déjà disponible

| Document | Utilité |
|---|---|
| `ARCHITECTURE.md` | Architecture générale du serveur, client et simulateur |
| `sim/DEX.md` | Utilisation du Dex, données et générations |
| `sim/NONSTANDARD.md` | Filtres nécessaires pour exclure les données non standard |
| `sim/SIMULATOR.md` | API du simulateur, initialisation, entrées et sorties |
| `sim/SIM-PROTOCOL.md` | Protocole détaillé des messages et événements d'un combat |
| `sim/TEAMS.md` | Structure et validation des équipes |
| `data/FORMES.md` | Informations sur les formes Pokémon |

Ces documents couvrent l'architecture et l'interface du simulateur, mais pas toutes les mécaniques sous la forme d'un guide narratif complet. La documentation de référence doit donc être assemblée à partir des documents, des données et des comportements codés.

## 2. Smogon Damage Calculator — inventaire

Dépôt : https://github.com/smogon/damage-calc

Révision examinée : `0aba2bafa921411820a15047e78891d51ee91bd6`

Arbre GitHub inspecté : 138 entrées, arbre complet non tronqué.

Fichier central pour Gen9 :
- `calc/src/mechanics/gen789.ts` — 63 689 octets dans la révision examinée.

Ce module contient notamment :
- préparation des statistiques et application des modifications ;
- sélection des statistiques offensives/défensives ;
- prise en compte des capacités, objets et effets de terrain ;
- types dynamiques d'attaques et changements de type ;
- efficacité des types et immunités ;
- STAB et STAB Stellaire ;
- Téracristallisation, attaques et cas particuliers associés ;
- protections, écrans et interactions de combat ;
- dégâts fixes, attaques à puissance variable et exceptions ;
- calcul des dégâts et description des résultats.

Autres éléments pertinents :
- `calc/src/mechanics/` contient les implémentations séparées par générations ;
- `calc/src` contient le modèle de données et les structures de Pokémon, attaques, terrain, côtés et résultats ;
- `src/js/data/sets/gen9.js` contient des sets compétitifs Gen9 : ne pas les confondre avec des règles de jeu ou des équipes de scénario ;
- le README explique que le paquet `@smogon/calc` est utilisable par programme et peut fonctionner dans un navigateur avec une couche de données adaptée.

Le Damage Calculator est spécialisé dans les dégâts. Il ne remplace pas le simulateur complet de Showdown pour l'ordre des tours, le choix des actions, les changements de Pokémon, les statuts et la résolution générale des effets.

## 3. Recouvrement avec les fichiers déjà présents dans Sunset Arise

Le dépôt Sunset Arise possède déjà :
- `data/battle/gen9_battle_database.json` : catalogues Gen9 de Pokémon/formes, attaques, capacités, objets, types, conditions, terrains, natures et learnsets ;
- `docs/battle/GEN9_BATTLE_MECHANICS_REFERENCE.md` : première spécification des mécaniques et de la formule de dégâts ;
- `docs/battle/GEN9_TYPE_EFFECTIVENESS.md` : tableau d'efficacité des types ;
- `docs/battle/GEN9_BATTLE_DATABASE_AUDIT.md` : audit structurel de la base statique.

Le principal manque n'est donc pas un nouveau catalogue : ce sont les comportements détaillés et leurs interactions, les exceptions, l'ordre de résolution, les règles exactes de chaque effet et les cas de test.

Les hooks listés dans le JSON ne contiennent pas le code des callbacks. Il faut relier ces hooks aux définitions source et aux méthodes de simulation, puis en extraire une référence fonctionnelle structurée.

## 4. Filtres indispensables

Le dépôt Showdown contient des données qui ne doivent pas être importées telles quelles dans un jeu Gen9 :

- données d'autres générations, formats et jeux ;
- éléments CAP et personnalisés ;
- éléments passés, futurs, inexistants, non publiés ou non standards ;
- attaques Z et Dynamax/Gigamax, qui ne correspondent pas au périmètre Gen9 Écarlate/Violet retenu ;
- règles de formats compétitifs, clauses, bans et tiers Smogon ;
- métadonnées statistiques ou de ladder sans utilité pour l'aventure.

Le document `sim/NONSTANDARD.md` détaille ces catégories et avertit que les filtres simplistes ne suffisent pas toujours. Il faut conserver le filtre Gen9 propre à Sunset Arise et examiner les cas spéciaux.

Le simulateur Showdown applique des règles de formats. Il ne faut pas considérer automatiquement ses clauses compétitives comme des règles des jeux officiels ou de notre aventure.

## 5. Licences et provenance

- Pokémon Showdown : MIT, copyright et avis de licence à conserver.
- Smogon Damage Calculator : MIT, copyright et avis de licence à conserver.
- Les deux licences permettent l'utilisation, la modification et la redistribution du code sous réserve de conserver les avis et conditions de licence.
- Les licences open source des dépôts ne confèrent pas de droits sur les marques Pokémon, les illustrations officielles, les sprites ou les autres assets tiers.
- Pour toute copie de code, conserver le fichier LICENSE correspondant et enregistrer le dépôt, la révision, les chemins copiés et les modifications apportées.

## 6. Conclusion et stratégie de récupération

**Source centrale retenue : Pokémon Showdown, révision épinglée ci-dessus.** Elle fournit déjà les données et le simulateur détaillé dont nous avons besoin pour construire une documentation fonctionnelle sans réécrire chaque mécanique depuis zéro.

**Complément retenu : Smogon Damage Calculator, révision épinglée ci-dessus.** Il sert de référence spécialisée pour les formules et cas particuliers de dégâts Gen9.

La récupération devra se faire par lots cohérents, en conservant les sources et les licences, puis en comparant chaque lot à la base existante pour éviter les doublons. Les informations extraites devront être adaptées à la référence Gen9 et au jeu d'aventure de Sunset Arise, sans importer les bans ou règles de compétition par défaut.

Cet inventaire est un audit de sources et de chemins, pas encore une importation de l'ensemble du moteur. Aucun moteur de combat n'a été programmé ou intégré à Sunset Arise.
