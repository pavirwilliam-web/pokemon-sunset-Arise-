# PokéAPI — audit fonctionnel préliminaire

Date de l'audit : 20 décembre 2026

## Périmètre et méthode

Audit effectué sur le snapshot CSV déjà importé dans `data/pokemon/pokeapi/v2/csv/`, à partir du manifeste, des en-têtes et d'échantillons de lignes des tables principales.

- Dépôt source : https://github.com/PokeAPI/pokeapi
- Répertoire source : `data/v2/csv/`
- Commit source épinglé : `b5b860c21d16c158c53cf5a26bc576fac17ea1e9`
- Tables CSV importées : 187
- Licence conservée : BSD-3-Clause (voir `LICENSE.md`)

**Limite de cet audit :** il s'agit d'une vérification fonctionnelle et structurelle préliminaire. Les 187 fichiers n'ont pas tous été chargés dans un moteur de base de données et les relations de clés étrangères n'ont pas encore fait l'objet d'une validation exhaustive. Aucun moteur de jeu n'a été testé.

## Couverture vérifiée

Les nombres ci-dessous sont les nombres de lignes de données inscrits dans le manifeste d'import.

| Domaine | Table(s) | Lignes |
|---|---|---:|
| Pokémon individuels et variantes | `pokemon.csv` | 1 351 |
| Espèces | `pokemon_species.csv` | 1 025 |
| Formes | `pokemon_forms.csv` | 1 579 |
| Noms français et autres langues des espèces | `pokemon_species_names.csv` | 12 300 |
| Noms des formes | `pokemon_form_names.csv` | 4 935 |
| Types attribués aux Pokémon | `pokemon_types.csv` | 2 116 |
| Statistiques de base et EV | `pokemon_stats.csv` | 8 106 |
| Capacités attribuées aux Pokémon | `pokemon_abilities.csv` | 2 947 |
| Apprentissage des attaques selon version/méthode | `pokemon_moves.csv` | 665 810 |
| Données de déclenchement des évolutions | `pokemon_evolution.csv` | 702 |
| Chaînes d'évolution | `evolution_chains.csv` | 540 |
| Attaques | `moves.csv` | 938 |
| Capacités | `abilities.csv` | 375 |
| Objets | `items.csv` | 2 223 |
| Noms d'objets | `item_names.csv` | 23 569 |
| Rencontres sauvages | `encounters.csv` | 117 585 |
| Détails des Pokémon rencontrés | `encounter_pokemon_details.csv` | 155 |
| Lieux | `locations.csv` | 1 104 |
| Noms de lieux | `location_names.csv` | 5 252 |

## Utilisation fonctionnelle envisagée

### Pokédex et fiches Pokémon
Tables principales : `pokemon_species.csv`, `pokemon.csv`, `pokemon_forms.csv`, `pokemon_species_names.csv`, `pokemon_form_names.csv`.

Elles permettent de séparer l'espèce, les entrées Pokémon concrètes et les formes. Pour l'interface française, les tables de noms multilingues contiennent les noms français (identifiant de langue PokéAPI 5, vérifié sur l'échantillon).

### Types et statistiques
Tables principales : `pokemon_types.csv`, `types.csv`, `type_names.csv`, `pokemon_stats.csv`, `stats.csv`, `stat_names.csv`.

Les tables de liaison utilisent des identifiants numériques. L'application devra joindre les tables de référence pour afficher les libellés plutôt que supposer que les identifiants sont des noms.

### Attaques et capacités
Tables principales : `pokemon_moves.csv`, `moves.csv`, `move_names.csv`, `pokemon_move_methods.csv`, `pokemon_move_method_prose.csv`, `version_groups.csv`, `pokemon_abilities.csv`, `abilities.csv`, `ability_names.csv`.

**Point de vigilance majeur :** `pokemon_moves.csv` regroupe les apprentissages sur de nombreux groupes de versions. Il ne faut pas fusionner toutes les lignes comme si elles appartenaient à un seul jeu. Le jeu devra choisir un groupe de versions ou définir ses propres règles d'apprentissage avant de construire les listes de capacités.

### Évolutions
Tables principales : `pokemon_evolution.csv`, `evolution_chains.csv`, `evolution_triggers.csv` et tables de noms/descriptions associées.

Les conditions ne se limitent pas au niveau : l'en-tête de `pokemon_evolution.csv` comprend notamment objet, sexe, lieu, moment de la journée, bonheur, attaque connue, météo et autres conditions. Le futur système d'évolution devra interpréter ces champs et les conditions associées ; une simple règle « niveau minimum » serait insuffisante.

### Objets
Tables principales : `items.csv`, `item_names.csv`, `item_prose.csv`, `item_flavor_text.csv`, `item_categories.csv`, `item_pockets.csv` et tables de liaison.

Elles peuvent alimenter le catalogue, les catégories, les prix et les textes descriptifs. Les effets réels des objets en jeu devront être implémentés et testés séparément.

### Rencontres et lieux
Tables principales : `encounters.csv`, `encounter_pokemon_details.csv`, `encounter_slots.csv`, `location_areas.csv`, `locations.csv`, `location_names.csv`.

Ces données peuvent servir de référence pour construire les rencontres sauvages et relier les zones aux lieux. Elles décrivent les données des jeux représentés par PokéAPI ; elles ne définissent pas automatiquement les routes et zones propres au scénario de Pokémon Sunset Arise.

## Conclusions et limites

1. **Base de données riche et exploitable comme source de référence :** la couverture structurée est suffisante pour préparer le Pokédex, les fiches, les types, statistiques, attaques, capacités, évolutions, objets et données de rencontres.
2. **Ne pas traiter les 1 351 entrées de `pokemon.csv` comme 1 351 espèces distinctes :** la table des espèces compte 1 025 lignes ; les Pokémon concrets et leurs variantes sont représentés séparément.
3. **Filtrage des attaques indispensable :** les apprentissages sont dépendants des groupes de versions.
4. **Traduction disponible, mais à vérifier domaine par domaine :** la présence du français est confirmée dans les noms d'espèces et doit être vérifiée dans les tables de noms/descriptions utilisées par chaque écran.
5. **Les données ne sont pas les ressources graphiques :** cet import n'apporte pas les sprites, illustrations, icônes ou animations Pokémon.
6. **Pas encore d'intégration au moteur :** aucun format runtime, index de recherche, cache, schéma applicatif ou test d'écran n'est créé par cet audit.
7. **Droits :** la licence BSD-3-Clause du dépôt PokéAPI doit rester jointe à la copie. Elle ne confère pas à elle seule les droits sur les marques, personnages, illustrations ou autres médias Pokémon/Nintendo.

## Décision recommandée pour la suite

Conserver ce snapshot comme **référentiel de données source**. Avant toute intégration runtime, choisir explicitement le cadre de règles du jeu (notamment groupes de versions pour les attaques), puis concevoir une couche de données propre à Sunset Arise qui référence ces tables sans altérer les CSV originaux.
