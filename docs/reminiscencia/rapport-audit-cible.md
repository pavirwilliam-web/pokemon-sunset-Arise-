# Pokémon Réminiscence — audit ciblé des ressources non-Pokémon

## Périmètre appliqué

Conserver et étudier : fonds de combat, objets, objets d’interface, personnages humains/PNJ, interface, décors et environnements. Exclure les sprites Pokémon (combat, overworld, icônes, shinies) et les animations d’attaques Pokémon. Les 26 fichiers de `Graphics/Battlebacks` sont conservés dans le périmètre.

## Résultat de la première classification automatique

- 12 583 entrées de `Graphics` retenues dans le manifeste de tri, avec candidats et exclusions explicites.
- Ce manifeste est une classification de tri, pas une extraction validée : les dossiers mixtes ne doivent pas être copiés en bloc.

### Répartition par dossier principal

| Dossier | Fichiers |
|---|---:|
| `Animations` | 829 |
| `Autotiles` | 82 |
| `Battlebacks` | 26 |
| `Battlers` | 3 330 |
| `BattlersAlt` | 3 299 |
| `Characters` | 516 |
| `Fogs` | 27 |
| `Icons` | 2 161 |
| `Panoramas` | 27 |
| `Pictures` | 2 093 |
| `Tilesets` | 29 |
| `Titles` | 15 |
| `Transitions` | 32 |
| `Windowskins` | 117 |

### Classes provisoires

| Classe | Entrées |
|---|---:|
| Exclu — sprites Pokémon de combat | 6 629 |
| Exclu — icônes Pokémon | 1 444 |
| Portraits / dialogues / illustrations de personnages | 1 318 |
| Animations de nature indéterminée ou combat | 767 |
| Icônes d’objets / interface hors `IconPoke` | 717 |
| Images diverses — UI / personnages / décor | 505 |
| Dossier `Characters` mixte : personnages / objets à trier | 496 |
| Interface / UI candidate | 270 |
| Windowskins / fenêtres | 117 |
| Autotiles d’environnement | 82 |
| Animations non-combat candidates | 62 |
| Transitions | 32 |
| Tilesets | 29 |
| Fogs / effets | 27 |
| Panoramas / décors | 27 |

## Décisions de tri

- `Battlers/` et `BattlersAlt/` : exclus, car ce sont les sprites de combat Pokémon.
- `Icons/IconPoke/` : exclu. Les autres icônes restent candidates pour les objets et l’interface.
- `Battlebacks/` : les 26 fonds sont conservés, y compris les GIF animés.
- `Windowskins/` : ressources d’interface à conserver pour étude.
- `Autotiles/`, `Tilesets/`, `Fogs/`, `Panoramas/` : ressources d’environnement à conserver.
- `Characters/` : dossier mélangé ; il faut séparer humains, objets et Pokémon fichier par fichier. Pas de copie globale.
- `Animations/` : les animations d’attaques Pokémon restent exclues. Les effets d’objets, d’overworld et d’environnement sont seulement candidats tant que leur contenu n’a pas été contrôlé.
- `Pictures/` : mélange d’UI, portraits, dialogues, illustrations et autres images. Il faut distinguer les composants génériques des éléments Pokémon spécifiques.

## Limites de validation

Les noms et chemins ne suffisent pas à identifier sûrement le contenu d’une image. Aucune grille de spritesheet, direction, taille de cellule, pivot, vitesse d’animation ou fonction en jeu n’est déclarée validée à ce stade. Les scripts et données de jeu n’ont pas encore été reliés aux images pour déterminer leurs usages réels.

Aucun fichier de jeu extrait n’est recopié dans le dépôt : ce document ne contient que des métadonnées de synthèse. Les droits de réutilisation des ressources de l’archive doivent être vérifiés séparément.

## Étape suivante

Valider visuellement les sous-ensembles `Characters/`, `Pictures/`, `Icons/` hors `IconPoke/` et `Animations/`, puis relier les images aux références présentes dans `Data/` et `Data/export/`. Après validation seulement, créer les fiches d’intégration : dimensions de cellule, directions, animation, usage, dépendances et statut des droits.
