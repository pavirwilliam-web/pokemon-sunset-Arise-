# Dossier de bibliothèque

Emplacement réservé aux ressources de cette catégorie. Déposer uniquement les fichiers validés, avec provenance, crédits, dimensions, format et compatibilité documentés. Les animations restent intégrées au dossier de la ressource à laquelle elles appartiennent. Ne pas dupliquer les fichiers entre catégories.

## État au 22 décembre 2026

Aucun fichier physique de carte n'est encore classé dans cette rubrique. Des sources cartographiques existent déjà ailleurs dans la bibliothèque et dans `assets/` ; elles sont recensées dans [REVUE_SOURCES_CARTOGRAPHIQUES.md](REVUE_SOURCES_CARTOGRAPHIQUES.md).

### Sources déjà présentes

- Pokémon Z : 507 cartes brutes `Map*.rxdata`, `MapInfos.rxdata`, `Tilesets.rxdata` et `PBS/townmap.txt`, actuellement conservés dans `bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/`.
- Re:Union DX : données cartographiques et de connexions dans `bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/reunion-dx/source/`.
- Les ressources graphiques de terrain restent classées dans 04_TILESETS, sans duplication dans 05_CARTES.

Les sources binaires ne sont pas encore converties, visualisées ni déclarées compatibles avec le moteur de Sunset Arise. Ne pas les déplacer ou dupliquer sans mise à jour coordonnée des manifestes et du workflow.


## État au 24 décembre 2026

La catégorie ne duplique pas les binaires bruts déjà conservés dans 09_DONNEES_ET_MECANIQUES. Elle possède désormais un index cartographique transversal : [INDEX_SOURCES_CARTOGRAPHIQUES.csv](INDEX_SOURCES_CARTOGRAPHIQUES.csv).

- **507 cartes Pokémon Z** (Data/Map001.rxdata à Data/Map507.rxdata).
- **2 fichiers de support Pokémon Z** : MapInfos.rxdata et Tilesets.rxdata.
- **1 fichier de carte régionale Pokémon Z** : PBS/townmap.txt.
- **6 fichiers cartographiques Re:Union DX** : maps.ebdx, map_connections.dat, map_metadata.dat, town_map.dat, dungeon_tilesets.dat, dungeon_parameters.dat.

Total : **516 références**. Le contrôle des chemins source et bibliothèque a confirmé les mêmes blobs Git pour ces 516 fichiers. Aucun binaire n'a été déplacé ou dupliqué. Les fichiers RXDATA et EBDX restent des données brutes : leur conversion, visualisation et compatibilité moteur ne sont pas validées.