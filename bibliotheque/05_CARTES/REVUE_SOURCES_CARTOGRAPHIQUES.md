# Audit initial — catégorie 05_CARTES

Date : 22 décembre 2026
Branche vérifiée : `main`

## Conclusion

La catégorie `bibliotheque/05_CARTES/` ne contient actuellement aucun fichier physique de carte. En revanche, le dépôt contient déjà des sources cartographiques substantielles. Elles sont principalement conservées dans la bibliothèque de données Pokémon Z (`09_DONNEES_ET_MECANIQUES`) et dans les dossiers d'assets sources. Elles ne doivent pas être comptées comme des fichiers déjà rangés dans 05_CARTES.

## Sources cartographiques identifiées

### Pokémon Z — données de cartes

Le manifeste `assets/pokemon-z/source-data/SOURCE_DATA_MANIFEST.json` recense 581 fichiers source, 39 082 521 octets au total. Les données cartographiques identifiées sont :

- 507 fichiers `Data/Map001.rxdata` à `Data/Map507.rxdata`.
- `Data/MapInfos.rxdata` : index/métadonnées des cartes.
- `Data/Tilesets.rxdata` : données des tilesets.
- `PBS/townmap.txt` : données de la carte régionale.

Les 507 cartes et les fichiers d'accompagnement sont déjà copiés physiquement dans :
`bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/`

Le manifeste conserve pour chaque entrée le chemin d'origine, le chemin projet, le chemin bibliothèque, la taille et le SHA-256.

**Limite :** les fichiers RXDATA sont des données binaires RPG Maker conservées brutes. Ils n'ont pas été désérialisés, convertis, rendus en images ni validés pour le futur moteur de Sunset Arise.

### Pokémon Z — ressources graphiques de monde

144 fichiers sont présents sous `assets/pokemon-z/world/` dans les familles Autotiles, Tilesets, Fogs et Panoramas. Le script de synchronisation de bibliothèque possède déjà un mapping de `assets/pokemon-z/world` vers :
`bibliotheque/04_TILESETS/fichiers/pokemon-z-world/`

Ces ressources sont des éléments graphiques d'environnement ; elles ne constituent pas des cartes complètes assemblées.

### Re:Union DX — ressources graphiques d'environnement

591 fichiers sont présents dans les familles graphiques suivantes sous `assets/reunion-dx/library/Graphics/` :
- `Autotiles/`
- `Tilesets/`
- `Fogs/`
- `Panoramas/`
- `Battlebacks/`

Ils sont conservés dans leur emplacement source Re:Union DX. Le mapping actuel du script de synchronisation vise des sous-dossiers `assets/reunion-dx/staging/...` qui ne représentent pas ces véritables répertoires graphiques. Ces 591 fichiers ne sont donc pas comptabilisés comme copies de la bibliothèque 04_TILESETS. Ce point doit être corrigé séparément en classant les familles depuis `library/Graphics`, sans importer l'interface Re:Union DX.

### Re:Union DX — données cartographiques

Les fichiers source suivants existent déjà sous `assets/reunion-dx/data/source/` et sont copiés dans `bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/reunion-dx/source/` :

- `maps.ebdx`
- `map_connections.dat`
- `map_metadata.dat`
- `town_map.dat`
- `dungeon_tilesets.dat`
- `dungeon_parameters.dat`

Ce sont des sources de données et de configuration cartographique, pas des images de cartes prêtes à intégrer.

## État réel de 05_CARTES

- Fichiers physiques dans 05_CARTES : **0**.
- Sources cartographiques identifiées ailleurs dans le dépôt : **oui**.
- Cartes complètes rendues/visualisables : **non vérifiées**.
- Données cartographiques converties vers un format neutre exploitable par le futur moteur : **aucune conversion attestée**.
- Compatibilité moteur : **non évaluée**.

## Classement recommandé sans duplication

1. Conserver les originaux canoniques dans `assets/`.
2. Garder les fichiers RXDATA bruts dans leur emplacement actuel de bibliothèque tant qu'aucune migration de classement n'est décidée ; ce rapport les référence sans les recopier.
3. Lors de la structuration de la bibliothèque, décider explicitement si les 507 fichiers Map*.rxdata doivent être déplacés de 09 vers 05. Ne pas créer une seconde copie physique.
4. Conserver les tilesets/autotiles/fogs/panoramas dans 04_TILESETS, pas dans 05_CARTES.
5. Pour remplir réellement 05_CARTES, rechercher ou produire des cartes rendues/exportées, plans régionaux lisibles, cartes de zones et un format neutre de définition de carte, avec provenance et compatibilité documentées.

## Prochaine vérification ciblée

- Vérifier les formats et les relations entre les 507 fichiers Map*.rxdata, MapInfos.rxdata et Tilesets.rxdata sans exécuter le contenu.
- Identifier les exports cartographiques non binaires éventuellement présents ailleurs dans le dépôt.
- Corriger ensuite le mapping Re:Union DX des ressources graphiques vers 04_TILESETS, à partir des répertoires réellement présents sous `assets/reunion-dx/library/Graphics/`.


## Mise à jour — index cartographique du 24 décembre 2026

Un index transversal a été créé : [INDEX_SOURCES_CARTOGRAPHIQUES.csv](INDEX_SOURCES_CARTOGRAPHIQUES.csv). Il référence **516 fichiers cartographiques et de support** déjà conservés dans 09_DONNEES_ET_MECANIQUES :

- 507 cartes Pokémon Z (Map001.rxdata à Map507.rxdata) ;
- MapInfos.rxdata, Tilesets.rxdata et PBS/townmap.txt ;
- six fichiers cartographiques Re:Union DX (maps.ebdx, map_connections.dat, map_metadata.dat, town_map.dat, dungeon_tilesets.dat, dungeon_parameters.dat).

Les 516 références ont été vérifiées par comparaison des blobs Git source/bibliothèque. **Aucune copie physique supplémentaire n'a été créée.** La rubrique 05 dispose donc maintenant d'un index cartographique complet pour ces sources brutes, mais elle ne contient toujours pas de cartes rendues ou exportées prêtes à visualiser. La conversion vers un format neutre et la compatibilité moteur restent hors de cette étape.