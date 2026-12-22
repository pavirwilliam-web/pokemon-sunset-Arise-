# Plan — comparaison des données Pokémon Z avec les références Pokémon officielles

## Objectif

Comparer les données extraites de Pokémon Z v2.19.0 avec les informations publiquement vérifiables de la franchise Pokémon, afin de dresser, **pour chaque espèce et chaque forme**, la liste des talents, capacités, méthodes d'apprentissage et formes absents, différents ou non vérifiables.

Cette comparaison est un audit documentaire. Elle ne modifie pas les données sources, les règles de jeu ni le scénario de Pokémon Sunset Arise.

## État de départ dans le dépôt

Les catalogues PBS déjà générés se trouvent dans `bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z/` :
- `TALENTS.json`
- `CAPACITES.json`
- `APPRENTISSAGES_POKEMON.json`
- `CT_COMPATIBILITE.json`
- `APPRENTISSAGES_COMPLETS_POKEMON_Z.json` (produit par l'audit des apprentissages)
- `AUDIT_APPRENTISSAGES_POKEMON_Z.json/.md`

L'audit interne précédent a réussi le 22 décembre 2026. Il vérifie les références entre les fichiers PBS, mais **ne démontre pas que les données correspondent à tous les jeux Pokémon officiels**.

## Hiérarchie des références

### Niveau A — source officielle

1. **Pokédex officiel Pokémon.com** : référence principale pour l'existence des espèces/formes présentées sur le site, les types et les talents affichés. Les pages peuvent présenter plusieurs versions/formes ; chaque bloc de version doit être associé à la bonne forme.
   - https://www.pokemon.com/us/pokedex/
   - Exemple de fiche avec plusieurs formes et talents : https://www.pokemon.com/us/pokedex/0445
2. **Pages officielles des jeux et guides officiels** : référence pour déterminer le jeu/version concerné et les mécaniques annoncées.
3. **Données observables dans les jeux officiels et ressources officielles publiées** : référence à privilégier pour les listes exactes de capacités apprises dans un jeu donné, lorsque les informations sont accessibles et vérifiables.

Limite documentaire : le Pokédex officiel en ligne n'expose pas, dans ses fiches publiques, un catalogue exhaustif des apprentissages par niveau, œuf, CT, tuteur et autres méthodes pour chaque espèce et chaque version. Une absence sur la page Pokédex ne doit donc jamais être interprétée comme une preuve qu'une capacité n'est pas apprenable.

### Niveau B — références techniques secondaires, clairement étiquetées

Des bases structurées communautaires telles que PokéAPI ou les données Pokémon Showdown peuvent servir à automatiser les rapprochements de noms, identifiants, formes et learnsets par jeu. Elles ne sont **pas des sources officielles**. Toute donnée provenant de ces bases doit conserver son URL, sa version/date de consultation et son statut « secondaire — à confirmer ».

- PokéAPI : https://pokeapi.co/ — base communautaire, utile pour les espèces, formes, talents, capacités et groupes de versions.
- Pokémon Showdown : https://github.com/smogon/pokemon-showdown — données techniques communautaires, utiles pour corroborer les learnsets et les règles de formats.

Une concordance entre deux sources secondaires augmente la confiance, mais ne transforme pas l'information en donnée officielle.

## Périmètre de comparaison

### 1. Identité et formes

- Faire correspondre les identifiants internes PBS, noms anglais/français et numéros de Pokédex national.
- Distinguer espèce, forme régionale, forme alternative, Méga-Évolution, Primo-Résurgence, Gigamax et autres formes pertinentes.
- Ne pas confondre une forme de combat, une forme cosmétique et une espèce distincte.
- Signaler les formes présentes dans la référence mais absentes de Pokémon Z, et inversement.
- Ne pas conclure qu'une espèce est complète si une forme requise est incomplète.

### 2. Talents

Pour chaque forme :
- talents ordinaires attendus ;
- talent caché, lorsqu'il existe ;
- talents présents dans Pokémon Z ;
- talents absents, supplémentaires ou associés à la mauvaise forme ;
- statut de vérification et source précise.

Les différences propres à un jeu ou à une forme doivent être conservées. Un talent affiché pour une Méga-Évolution ne doit pas être attribué à la forme normale.

### 3. Capacités et apprentissages

Pour chaque espèce/forme et **pour chaque jeu de référence identifié** :
- capacités apprises par niveau ;
- CT/CS ou machines de la version ;
- tuteur ;
- reproduction/œuf ;
- maître des capacités, rappel ou autres méthodes documentées ;
- capacités propres à une forme ou à un événement, si applicables.

Ne pas comparer une liste « tous jeux confondus » à une liste d'un jeu unique. Les méthodes et CT changent selon les générations et les titres. Le rapport doit préciser le jeu/version de référence et la génération de données.

### 4. Capacités et talents eux-mêmes

- Vérifier les identifiants, noms localisés, types, catégories et paramètres.
- Documenter séparément l'effet réel de chaque capacité/talent à partir des descriptions officielles et, lorsque nécessaire, de sources techniques.
- Ne pas déduire l'effet complet d'un simple FunctionCode PBS.
- Signaler les capacités/talents supprimés, renommés, modifiés ou indisponibles dans le jeu de référence.

## Statuts à utiliser

Chaque comparaison doit produire l'un de ces statuts, sans masquer l'incertitude :
- `MATCH_OFFICIAL` : correspondance confirmée par une référence officielle explicite.
- `MISSING_IN_POKEMON_Z` : élément présent dans la référence ciblée mais absent des données Pokémon Z.
- `EXTRA_IN_POKEMON_Z` : élément présent dans Pokémon Z mais non trouvé dans la référence ciblée.
- `MISMATCH` : élément présent des deux côtés, mais forme, méthode, identifiant ou valeur diffère.
- `SECONDARY_ONLY` : trouvé uniquement dans une source secondaire structurée.
- `NOT_PUBLICLY_VERIFIABLE` : information non publiée ou non vérifiable dans les sources officielles consultées.
- `NOT_APPLICABLE` : méthode ou donnée non applicable à l'espèce/forme/version.
- `REVIEW_REQUIRED` : ambiguïté de nom, forme, version ou source à examiner.

Une donnée manquante dans une page officielle ne doit pas être automatiquement classée `MISSING_IN_POKEMON_Z`.

## Livrables prévus

1. Référentiel des sources, jeux de référence, versions, dates de consultation et limites.
2. Table de correspondance espèces/formes entre PBS Pokémon Z et le Pokédex national officiel.
3. Audit des talents par espèce et forme.
4. Audit des capacités et méthodes d'apprentissage, version par version.
5. Synthèse par Pokémon : éléments confirmés, absents, supplémentaires, divergents et non vérifiables.
6. Rapport global des lacunes, avec liens/sources et niveau de confiance.
7. Fichiers JSON structurés et rapports Markdown lisibles.

## Règles de sécurité documentaire

- Ne jamais modifier `assets/pokemon-z/source-data/` ni écraser les catalogues PBS d'origine.
- Ne pas importer automatiquement des données externes dans les données du jeu.
- Conserver les données brutes, les sources, les versions et les dates.
- Ne jamais inventer une capacité, un talent, une méthode d'apprentissage ou une forme.
- Toute différence doit être signalée avant toute décision de correction.
- Le périmètre final de Pokémon Sunset Arise reste distinct du simple catalogue national : le rapport peut couvrir le Pokédex national pour mesurer les écarts, sans décider à lui seul quelles espèces seront jouables.

## Prochaine étape technique

Construire un collecteur de références qui :
1. récupère les espèces/formes et talents visibles dans le Pokédex officiel ;
2. conserve les pages officielles consultées et leurs éléments de preuve ;
3. utilise, si nécessaire, PokéAPI et/ou Pokémon Showdown comme jeux de données secondaires pour préparer les comparaisons techniques des learnsets ;
4. isole clairement les informations secondaires ou non vérifiables officiellement ;
5. génère les écarts sans écrire dans les fichiers sources.

Avant d'affirmer que les learnsets sont « officiels », il faudra disposer d'une source officielle consultable pour le jeu/version exacts.