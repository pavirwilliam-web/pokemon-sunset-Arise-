# PokéAPI — référence fonctionnelle des attaques, types et statistiques

Date : 20 décembre 2026

## Objectif

Ce document décrit les données importées depuis PokéAPI qui peuvent servir de référence pour le système de combat de Pokémon Sunset Arise. Il distingue les données de catalogue, les données historiques par génération/version, et les règles qui devront être implémentées dans le jeu.

**Décision de conception : la neuvième génération (Pokémon Écarlate et Violet) est la référence fonctionnelle pour les règles de combat, les attaques, les types et les mécaniques modernes de Sunset Arise.** La cinquième génération (Pokémon Noir et Blanc) reste une référence de départ et de comparaison, mais ses anciennes règles ne doivent pas limiter le fonctionnement du jeu lorsque celles-ci ont évolué depuis. En cas de différence, le profil de règles de la génération 9 prévaut, sauf décision explicite ultérieure propre à Sunset Arise.

Cela signifie notamment que Sunset Arise ne reprend pas le système de statistiques de la première génération : il utilise les six statistiques modernes (PV, Attaque, Défense, Attaque Spéciale, Défense Spéciale et Vitesse). Les anciennes valeurs et règles sont conservées comme données historiques, pas comme règles actives par défaut.

**Important :** les CSV PokéAPI ne constituent pas à eux seuls un moteur de combat. Ils décrivent principalement les données connues des jeux Pokémon couverts par la base. Sunset Arise devra implémenter un profil de règles cohérent avec cette référence de neuvième génération et documenter ses éventuelles adaptations.

Source : [PokeAPI/pokeapi](https://github.com/PokeAPI/pokeapi), snapshot épinglé `b5b860c21d16c158c53cf5a26bc576fac17ea1e9`. Données importées dans `data/pokemon/pokeapi/v2/csv/`. Licence des données/code du dépôt source : BSD-3-Clause (voir le dossier de provenance PokéAPI).

## 1. Catalogue des attaques

### Table centrale : `moves.csv`

Le snapshot contient 938 attaques. Chaque ligne est identifiée par `id` et `identifier`. Les champs principaux sont :

| Champ | Signification | Utilisation envisagée |
|---|---|---|
| `generation_id` | Génération d'introduction | Disponibilité historique et filtres |
| `type_id` | Type de l'attaque | Affichage, STAB et efficacité |
| `power` | Puissance de base | Calcul des dégâts ; vide si non applicable |
| `pp` | Points de pouvoir de base | Gestion des utilisations |
| `accuracy` | Précision de base | Test de réussite ; vide si non applicable |
| `priority` | Priorité | Ordre d'action |
| `target_id` | Cible ou zone affectée | Sélection de cible et attaques de zone |
| `damage_class_id` | Statut, physique ou spécial | Choix des statistiques offensives/défensives |
| `effect_id` | Effet associé | Liaison vers les descriptions/effets |
| `effect_chance` | Chance d'effet additionnel | Application des effets secondaires |

Les champs numériques vides ne doivent pas être automatiquement convertis en zéro : une attaque de statut, une attaque à dégâts fixes ou une attaque dont la puissance dépend d'une condition ne se comporte pas comme une attaque physique ordinaire.

### Noms, descriptions et historique

- `move_names.csv` : noms localisés. Le français utilise l'identifiant de langue 5 ; les noms français sont présents dans le snapshot.
- `move_flavor_text.csv` : descriptions de Pokédex/jeux, liées à un groupe de versions et à une langue. Une description peut varier selon la version.
- `move_effects.csv` et `move_effect_prose.csv` : identifiants d'effets et explications textuelles. Le texte décrit le comportement, mais n'est pas du code exécutable.
- `move_changelog.csv` : modifications historiques de paramètres d'attaques (type, puissance, PP, précision, priorité, cible, effet et chance d'effet) selon le groupe de versions.
- `move_effect_changelog.csv` et `move_effect_changelog_prose.csv` : changements historiques de comportement d'effets.
- `move_damage_classes.csv` et `move_damage_class_prose.csv` : classes de dégâts et libellés.
- `move_targets.csv` et `move_target_prose.csv` : catégories de cibles et explications.
- `move_flags.csv`, `move_flag_map.csv` et `move_flag_prose.csv` : propriétés comme le contact, la charge, le rechargement, l'interaction avec Protection, la réflexion ou le vol d'attaque.
- `move_meta.csv`, `move_meta_categories.csv`, `move_meta_category_prose.csv`, `move_meta_ailments.csv` et `move_meta_ailment_names.csv` : métadonnées de catégorie et d'altération de statut.
- `move_meta_stat_changes.csv` : variations de statistiques associées à certaines attaques.
- `move_battle_styles.csv` et `move_battle_style_prose.csv` : métadonnées de styles de combat présentes dans la base.

### Effets : ne pas se limiter à puissance et précision

Les métadonnées couvrent notamment :
- nombre de coups et nombre de tours ;
- dégâts drainés et soins ;
- taux de coups critiques ;
- chance d'altération de statut, d'apeurement ou de changement de statistiques ;
- changements de statistiques et altérations comme paralysie, sommeil, gel, brûlure et poison ;
- cibles particulières, attaques de zone et propriétés spéciales.

Le moteur devra interpréter les effets de façon structurée. Les descriptions textuelles françaises sont utiles à l'interface et à la documentation, mais elles ne suffisent pas à exécuter une attaque. Les effets complexes (dégâts fixes, dégâts dépendant du niveau/poids/état, attaques en plusieurs tours, pièges, recul, soins, météo, protections, etc.) demandent des règles dédiées et des tests.

## 2. Apprentissage des attaques par Pokémon

### Table centrale : `pokemon_moves.csv`

Cette table contient 665 810 associations Pokémon–attaque–méthode–groupe de versions. Colonnes :

| Champ | Signification |
|---|---|
| `pokemon_id` | Entrée Pokémon concernée, pas nécessairement l'espèce abstraite |
| `version_group_id` | Groupe de versions auquel la règle appartient |
| `move_id` | Attaque apprise |
| `pokemon_move_method_id` | Méthode d'apprentissage |
| `level` | Niveau requis, notamment pour la montée de niveau |
| `order` | Ordre d'apprentissage lorsqu'il est fourni |
| `enhancement_level` | Champ complémentaire propre à certaines données |

### Méthodes et groupes de versions

- `pokemon_move_methods.csv` : identifiants des méthodes (montée de niveau, œuf, tuteur, machine et autres méthodes historiques).
- `pokemon_move_method_prose.csv` : noms et descriptions localisés ; les descriptions françaises sont disponibles pour les méthodes usuelles.
- `version_groups.csv` : 33 groupes de versions dans le snapshot, avec leur génération.
- `version_group_pokemon_move_methods.csv` : méthodes autorisées/associées à chaque groupe de versions.

**Règle de conception impérative :** ne jamais fusionner toutes les lignes de `pokemon_moves.csv` dans une liste unique. Une même espèce peut apprendre des attaques différentes selon la génération, le jeu et la méthode. Pour Sunset Arise, le profil de progression doit prendre les groupes de versions de la neuvième génération comme référence, puis être adapté explicitement si nécessaire. Les méthodes et attaques doivent être filtrées selon ce profil ; les données de Noir et Blanc servent à la comparaison historique et ne remplacent pas automatiquement les données Gen 9.

Les données PokéAPI peuvent fournir une base très complète, mais elles ne décident pas du niveau de difficulté, du rythme d'apprentissage, des attaques de départ, des attaques apprises par évolution, ni des ajustements propres au scénario de Sunset Arise.

## 3. Types et efficacité

### Référentiel

- `types.csv` : identifiants, noms internes et génération d'introduction.
- `type_names.csv` : noms localisés ; les noms français sont présents.
- `pokemon_types.csv` : types de chaque entrée Pokémon, avec un emplacement (`slot`) pour distinguer type principal et secondaire.
- `type_efficacy.csv` : efficacité d'un type d'attaque contre un type défenseur. Les facteurs sont exprimés en pourcentage : 0, 50, 100, 200, etc.
- `type_efficacy_past.csv` : exceptions historiques à prendre en compte pour les anciennes générations.
- `pokemon_types_past.csv` : types historiques de certaines entrées Pokémon selon la génération.

Le profil actif de Sunset Arise suit les relations de types de la neuvième génération. Les tables historiques servent à comparer les générations et à restituer les anciennes règles, mais ne doivent pas remplacer les relations Gen 9 dans les combats ordinaires. Cela inclut les changements historiques d'efficacité et les types introduits après Noir et Blanc.

Le type Fée fait donc partie du profil de référence. Le type Stellaire, associé à la neuvième génération, doit être pris en compte dans l'étude des mécaniques Gen 9 ; sa disponibilité exacte et son rôle dans le jeu restent à confirmer dans la conception détaillée. Les types spéciaux `unknown` et `shadow` présents dans le référentiel ne doivent pas être traités automatiquement comme des types ordinaires jouables.

Pour un Pokémon à deux types, le multiplicateur défensif se calcule en combinant les facteurs contre chacun de ses types, selon le profil de règles retenu. Il faut également prévoir les immunités et les éventuelles capacités/effets qui modifient le résultat.

## 4. Statistiques des Pokémon

### Tables principales

- `stats.csv` et `stat_names.csv` : référentiel des statistiques et noms localisés.
- `pokemon_stats.csv` : valeur de base (`base_stat`) et rendement EV (`effort`) pour chaque entrée Pokémon et statistique.
- `pokemon_stats_past.csv` : valeurs historiques par génération lorsque les statistiques ont changé.
- `pokemon.csv` : identifiant de l'entrée Pokémon, espèce associée, taille, poids et expérience de base.
- `pokemon_species.csv` : espèce, génération, croissance, capture, bonheur et autres propriétés d'espèce.

Sunset Arise utilise les six statistiques principales modernes : PV, Attaque, Défense, Attaque Spéciale, Défense Spéciale et Vitesse. Il ne reprend pas l'ancienne statistique unique `special` de la première génération. Les statistiques de précision et d'esquive existent également comme statistiques de combat, mais ne sont pas des statistiques de base permanentes de la même façon.

Les valeurs de statistiques de référence doivent correspondre aux données de la génération 9, y compris lorsqu'une valeur de base a changé entre générations. `pokemon_stats_past.csv` permet de consulter les anciennes valeurs, notamment celles de Gen 5, mais celles-ci ne doivent pas être utilisées par défaut pour les combats modernes.

Les valeurs de `pokemon_stats.csv` concernent les entrées Pokémon (`pokemon_id`). Pour une fiche d'espèce, il faut relier `pokemon.csv.species_id` à `pokemon_species.csv`, puis choisir la forme/entrée voulue. Il ne faut pas supposer qu'une espèce et toutes ses formes partagent nécessairement les mêmes statistiques.

Les EV sont stockés dans le champ `effort`. La base ne remplace pas les règles du jeu pour les IV, la nature, le niveau, les formules de calcul des statistiques finales ou les limites d'entraînement : ces règles doivent être définies séparément en cohérence avec le profil Gen 9.

## 5. Relations de données à préserver

Relations essentielles :

- `moves.id` ← `move_names.move_id`
- `moves.id` ← `pokemon_moves.move_id`
- `pokemon.id` ← `pokemon_moves.pokemon_id`
- `version_groups.id` ← `pokemon_moves.version_group_id`
- `pokemon_move_methods.id` ← `pokemon_moves.pokemon_move_method_id`
- `moves.type_id` → `types.id`
- `moves.damage_class_id` → `move_damage_classes.id`
- `moves.target_id` → `move_targets.id`
- `moves.effect_id` → `move_effects.id`
- `moves.id` ← `move_meta.move_id`, `move_flag_map.move_id`, `move_meta_stat_changes.move_id`
- `pokemon.id` ← `pokemon_types.pokemon_id`, `pokemon_stats.pokemon_id`
- `pokemon_types.type_id` → `types.id`
- `pokemon_stats.stat_id` → `stats.id`

Les identifiants numériques doivent rester les clés de liaison. Les libellés affichés doivent venir des tables de noms, et les textes localisés doivent être sélectionnés selon la langue et, lorsqu'elle existe, la version.

## 6. Couche applicative à prévoir pour Sunset Arise

La conception devrait séparer les données de référence et les règles du jeu :

1. **Catalogue des attaques** : identité, nom français, type, puissance, PP, précision, priorité, classe, cible, description et drapeaux.
2. **Profil de règles Gen 9** : paramètres et comportements de référence pour les dégâts, la précision, l'ordre des tours, le STAB, les critiques, les immunités, les altérations, les changements de statistiques et les cas spéciaux.
3. **Apprentissage** : règles filtrées sur les groupes de versions Gen 9, avec méthodes (niveau, évolution, œuf, tuteur, objet/machine, etc.) et exceptions Sunset Arise.
4. **Fiches Pokémon** : statistiques de base et types de l'entrée/forme retenue, avec règles de calcul des statistiques finales cohérentes avec Gen 9.
5. **Historique et provenance** : conserver le groupe de versions et la source de chaque valeur importée afin de pouvoir expliquer les écarts avec Gen 5 ou d'autres générations.

Il est recommandé de créer des tables propres au jeu plutôt que de modifier les CSV importés : par exemple un profil de règles, une table d'apprentissage Sunset Arise, et des surcharges d'attaques/statistiques/types. Cela permet de conserver l'import PokéAPI comme référence intacte et de documenter clairement chaque différence.

## 7. Décisions encore ouvertes

La référence fonctionnelle de génération 9 est décidée. Restent à préciser avant le développement détaillé :

- la sélection exacte des groupes de versions Gen 9 et les adaptations de progression propres à Sunset Arise ;
- la liste des attaques disponibles dans Sunset Arise et les éventuelles exclusions d'équilibrage ;
- la prise en charge exacte des mécaniques particulières de Gen 9, notamment le type Stellaire et la Téracristallisation ;
- les formules finales de dégâts et de statistiques, à implémenter conformément au profil Gen 9 retenu ;
- la portée des effets complexes et les exceptions propres au jeu.

Ces choix détaillés devront être documentés avant le développement du moteur. Ce document est une analyse des données importées et une décision de référence, pas une validation d'un moteur fonctionnel.

## 8. Limites de vérification

Cette documentation repose sur les en-têtes, échantillons et comptes des tables du snapshot importé. Elle n'affirme pas qu'un moteur de combat a été construit, que chaque effet d'attaque a été implémenté, ni que toutes les relations ont fait l'objet d'une validation exhaustive. Un audit automatisé complet des clés étrangères et des cas d'apprentissage devra être réalisé avant l'intégration runtime.
