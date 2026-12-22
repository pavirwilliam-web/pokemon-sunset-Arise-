# Données source Pokémon Z v2.19.0 — état et exploitation

## Import et copie dans la bibliothèque

L'import des ressources Pokémon Z a bien été exécuté. Les données sources sont présentes sous :
- Originaux : `assets/pokemon-z/source-data/`
- Copies bibliothèque : `bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/`

Le manifeste source recense **581 fichiers** pour **39 082 521 octets** : 554 fichiers sous Data et 27 sous PBS. Les fichiers PBS lisibles comprennent notamment :
- `PBS/abilities.txt` : talents et descriptions ;
- `PBS/moves.txt` : capacités, paramètres et descriptions ;
- `PBS/pokemon.txt` : fiches Pokémon, talents et apprentissages par niveau ;
- `PBS/items.txt` : objets et champs descriptifs/techniques ;
- `PBS/tm.txt` : compatibilité des CT/capacités avec les Pokémon ;
- `Data/moves_en.txt` et `Data/items_en.txt` : tables de noms anglaises.

Les données originales sont conservées sans modification. Les fichiers binaires RXDATA/DAT restent des données brutes : ils ne sont pas exécutés ni désérialisés par les outils de catalogue.

## Outils ajoutés

### Génération des catalogues PBS
Workflow manuel : [Générer les catalogues de données Pokémon Z](../../.github/workflows/catalogues-donnees-pokemon-z.yml).

Script : [build_data_catalogs.py](../../../scripts/pokemon_z/build_data_catalogs.py).

Il génère sous `catalogues-pokemon-z/` :
- catalogue des talents ;
- catalogue des capacités avec paramètres techniques et descriptions sources ;
- fiches d’apprentissage par niveau et champs d’apprentissage complémentaires présents ;
- catalogue des objets ;
- matrice CT/capacités et Pokémon compatibles ;
- rapport de cohérence des identifiants et références croisées.

Le workflow n'a pas été lancé depuis sa création. Le lancer manuellement depuis GitHub Actions pour produire et committer les catalogues.

### Audit d’intégrité de la bibliothèque
Workflow manuel : [Auditer l’intégrité de la bibliothèque](../../.github/workflows/audit-integrite-bibliotheque.yml).

Script : [audit_library_integrity.py](../../../scripts/library/audit_library_integrity.py).

Il compare les fichiers sources et leurs copies physiques à partir de l'inventaire, recalcule les SHA-256 et signale les fichiers absents ou divergents. Il ne valide pas la qualité artistique ni la compatibilité avec le moteur.

## Travaux restant après génération

1. Examiner les rapports et résoudre les identifiants non reconnus ou les incohérences.
2. Vérifier les talents déclarés dans chaque fiche Pokémon et les talents non attribués.
3. Compléter les apprentissages par niveau, œuf, CT et autres méthodes réellement présentes dans les sources.
4. Documenter les effets réels des capacités et objets en reliant les codes de fonction PBS aux implémentations du moteur source. Les descriptions seules ne suffisent pas à prouver le comportement exact.
5. Examiner les données supplémentaires et les scripts source autorisés/consultables pour les mécaniques non décrites dans PBS, notamment craft et montures. Ne pas conclure à leur absence sur la seule base des fichiers PBS.
6. Comparer les objets aux icônes et aux ressources visuelles déjà copiées, sans fusionner des variantes distinctes.

## Limites connues

- Le nombre de talents/capacités/objets extrait décrit le contenu de l'archive Pokémon Z v2.19.0, pas l'ensemble universel des contenus Pokémon.
- Les références croisées PBS vérifient la cohérence interne des fichiers fournis ; elles ne prouvent pas que le jeu n'utilise aucune donnée additionnelle dans des scripts ou fichiers binaires.
- Les colonnes techniques des objets sont conservées brutes tant que leur schéma exact n'est pas confirmé.
- Les effets exacts nécessitent l'analyse des codes de fonction et de leur implémentation ; ne pas inventer une explication à partir du seul nom ou de la description.
