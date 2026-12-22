# Récupération des données source Pokémon Z v2.19.0

## Source retrouvée dans le dépôt

Le workflow `.github/workflows/import-pokemon-z-assets.yml` contient déjà l'URL MEGA complète de Pokémon Z v2.19.0 comme valeur par défaut du paramètre `mega_file_url`. Il télécharge l'archive dans `work/pokemon-z/source.zip`, puis l'extrait dans `work/pokemon-z/extracted/`. Le propriétaire n'a donc pas besoin de téléverser l'archive depuis son téléphone.

Workflow : [Importer les ressources Pokémon Z](../../.github/workflows/import-pokemon-z-assets.yml).

## Changements préparés dans le dépôt

Le workflow appelle maintenant `scripts/pokemon_z/extract_source_data.py` après l'extraction graphique.

Le nouveau script :
- récupère les fichiers de données des dossiers source `PBS/` et `Data/` ;
- conserve les fichiers de données bruts (.rxdata, .dat, .txt, .json, .csv, .ini, .yaml, .xml, .list, .ebdx) sans les modifier ;
- exclut `Scripts.rxdata`, les plugins, les exécutables et les fichiers audio ;
- applique des limites de taille et de nombre de fichiers ;
- produit un manifeste avec chemin d'origine, destination, taille et SHA-256 ;
- copie les fichiers dans `assets/pokemon-z/source-data/` et dans la bibliothèque `09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/`.

## Ce qui reste à vérifier après exécution

Les données brutes ne sont pas encore analysées. Après le lancement réussi du workflow, il faudra examiner les fichiers récupérés pour établir :
1. le catalogue d'objets et la correspondance entre IDs et icônes ;
2. les recettes, matériaux, quantités, stations et conditions du crafting ;
3. les descriptions, paramètres et liens entre capacités, talents et animations de combat ;
4. l'existence ou non d'un système de montures, ses déclencheurs et restrictions ;
5. les données de cartes, événements et associations utiles.

Le lot de données PBS/Data ne suffit pas nécessairement à lui seul : les scripts de jeu peuvent contenir des règles de craft ou de monture. `Scripts.rxdata` est volontairement exclu de l'import public actuel et n'est pas exécuté ni désérialisé. Le système de monture ne doit donc pas être déclaré absent tant que ses références n'ont pas été contrôlées dans une source de scripts consultable.

## État d'exécution

Les modifications du script et du workflow sont enregistrées dans `main`, mais le workflow n'a pas encore été exécuté après cette modification. Il faut le lancer depuis l'onglet Actions de GitHub, sélectionner `POKEMON_Z_ASSET_IMPORT`, conserver l'URL MEGA par défaut et démarrer le workflow. Le résultat attendu est un commit contenant les fichiers de données et leurs manifestes, en plus des ressources graphiques déjà prévues.

Aucun fichier source existant n'est supprimé ou remplacé intentionnellement par ce script. Les ressources binaires sont copiées en conservant leurs chemins relatifs.
