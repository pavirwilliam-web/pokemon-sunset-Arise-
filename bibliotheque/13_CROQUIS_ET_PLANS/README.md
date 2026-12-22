# Croquis et plans de conception — bibliothèque

Ce dossier est réservé aux documents graphiques de conception de Pokémon Sunset Arise : croquis des zones, plans locaux, labyrinthes, temples, grottes, chenaux, plans de bâtiments et leurs versions successives.

## Règles
- Conserver chaque document source original sans retouche.
- Ne pas remplacer un dessin par une transcription : les notes Markdown sont des index de lecture, pas des substituts aux croquis.
- Garder les versions distinctes et noter leur date/version.
- Ne pas considérer un élément dessiné comme validé si la source le décrit comme proposition.
- Les croquis de conception ne sont pas des tilesets, des cartes finales ni des données moteur.
- Les documents sources sont référencés depuis `docs/world-design/`.

## Sources graphiques et Pokédex à intégrer

Les destinations prévues sont :

| Source originale | Destination dans le dépôt |
|---|---|
| Sunset Arise — Croquis des zones.pdf | `bibliotheque/13_CROQUIS_ET_PLANS/01_CROQUIS_REGIONAUX/` et sous-dossiers par type de plan, si le découpage du PDF est un jour demandé |
| Pokédex régional — Sunset Arise.pdf | `bibliotheque/01_POKEMON/POKEDEX_REGIONAL/` |
| Sunset Arise — Zones et Pokédex.pdf | `bibliotheque/01_POKEMON/REPARTITION_PAR_ZONES/` |
| Sunset Arise carte des zones | `bibliotheque/13_CROQUIS_ET_PLANS/01_CROQUIS_REGIONAUX/` |
| Sunset Arise carte des embranchements | `bibliotheque/13_CROQUIS_ET_PLANS/01_CROQUIS_REGIONAUX/` |

### État du transfert binaire

- **Croquis des zones** : original disponible dans le contexte Library et matérialisé dans l'espace de travail pour contrôle (5 855 883 octets ; SHA-256 `d65657813f622a8c639f3ac9c6687b410eac91400a194b70e1718da8e0638411`). Pas encore commité dans le dépôt GitHub.
- **Pokédex régional** et **Zones et Pokédex** : fichiers visibles comme sources Project/Library indexées, mais le service Files refuse l'export des octets bruts ("no authorized raw-byte materialization path").
- **Les deux cartes** : fichiers de projet visibles et consultables comme images, mais leur source ne dispose pas d'un chemin autorisé de matérialisation binaire.
- Le connecteur GitHub utilisé dans cette session sait créer des fichiers texte et des objets Git, mais aucun transfert direct du chemin local binaire n'est exposé. Ne pas créer de faux PDF/image, de placeholder portant l'extension d'origine, ni prétendre que les originaux ont été importés.

### Règle de clôture

Le travail documentaire est enregistré dans `docs/world-design/`. Le transfert ne sera considéré comme terminé qu'après présence et vérification de chacun des cinq fichiers originaux dans le dépôt, avec leur extension et leur contenu intacts.

## Sous-classement futur
- `01_CROQUIS_REGIONAUX/` — plans globaux et cartes de secteurs.
- `02_VILLES_ET_VILLAGES/` — plans urbains.
- `03_ROUTES_ET_ZONES_SAUVAGES/` — routes, jungle, désert, montagnes, forêts.
- `04_GROTTES_ET_DONJONS/` — grottes et labyrinthes.
- `05_TEMPLES_ET_REPAIRES/` — temples, antres, bases et avant-postes.
- `06_ZONES_MARITIMES/` — chenaux, îlots et grottes marines.

Les sous-dossiers seront matérialisés lorsqu'il y aura des sources originales à y ranger.
