# Suivi de récupération des ressources Pokémon Z

Mise à jour du 22 décembre 2026 après décision du propriétaire de clôturer l'étape Personnages avec les ressources déjà trouvées.

## 1. Personnages — étape clôturée

- **16 fichiers** de `assets/pokemon-z/characters/` copiés dans `bibliotheque/02_PERSONNAGES/fichiers/pokemon-z-characters/`.
- 14 contenus binaires uniques ; 2 paires de chemins strictement identiques conservées.
- **66 fichiers** de `assets/pokemon-z/world/Characters/` copiés dans `bibliotheque/04_TILESETS/fichiers/pokemon-z-world/Characters/` (62 variantes de baies, 3 états de plantation, 1 ressource nommée Crisanto).
- Décision du propriétaire : ces ressources suffisent pour passer à la suite. Les protagonistes ne sont pas une condition bloquante. Cela ne signifie pas que l'ensemble des PNJ du jeu source est exhaustivement recensé.

Rapport : [REVUE_PERSONNAGES_PNJS_POKEMON_Z.md](02_PERSONNAGES/REVUE_PERSONNAGES_PNJS_POKEMON_Z.md).

## 2. Autres ressources graphiques déjà copiées

Le manifeste `assets/pokemon-z/IMPORT_MANIFEST.json` recense 10 120 fichiers. Les copies physiques correspondantes sont rangées dans la bibliothèque :

| Famille | Quantité | Destination | État |
|---|---:|---|---|
| Battlers Pokémon | 5 659 | `01_POKEMON/fichiers/pokemon-z/` | Copiés ; filtrage final limité aux créations exclusives de Pokémon Z et à leurs ressources |
| Interface | 595 | `03_INTERFACE/fichiers/pokemon-z/` | Copiés |
| Personnages | 16 | `02_PERSONNAGES/fichiers/pokemon-z-characters/` | Acceptés pour clôturer l'étape |
| Objets / icônes / images | 3 628 | `06_OBJETS/fichiers/pokemon-z-items/` | Copiés ; identification fonctionnelle encore nécessaire |
| Monde / construction | 210 | `04_TILESETS/fichiers/pokemon-z-world/` | Copiés |
| Animations de combat | 12 | `08_EFFETS_VISUELS/fichiers/pokemon-z-battle/` | Copiées ; 12 SHA-256 uniques, aucun doublon exact interne ni avec les 13 autres fichiers d'animations/combats comparés |
| **Total** | **10 120** | | |

Le lot monde comprend notamment 24 autotiles, 49 tilesets, 39 fogs, 32 panoramas et les 66 fichiers de `world/Characters/`. Les originaux sous `assets/pokemon-z/` restent inchangés.

Rapport dédié : [REVUE_ANIMATIONS_COMBAT_POKEMON_Z.md](08_EFFETS_VISUELS/REVUE_ANIMATIONS_COMBAT_POKEMON_Z.md). Les deux fichiers Shadow Ball aux noms proches sont conservés car leurs contenus diffèrent. Le contrôle graphique ne valide pas encore les séquences, timings, sons ni références aux mouvements.

## 3. Objets et catalogue

Les 3 628 fichiers graphiques du groupe `items` sont déjà copiés. Le contrôle actuel identifie :
- 2 975 fichiers dans `Icons/`, dont 649 dans `Icons/Footprints/` ;
- 4 images dans `Pictures/` ;
- 81 groupes de doublons binaires exacts (402 copies supplémentaires), conservés sous leurs chemins d'origine ;
- aucune identité SHA-256 exacte avec les 2 159 fichiers PokéSprite comparés.

Cela ne constitue pas encore un catalogue complet d'objets : les icônes numérotées doivent être reliées aux IDs, noms, catégories, descriptions, effets et prix. Les versions graphiques distinctes, notamment les Poké Balls remasterisées de style Légendes : Arceus, doivent rester séparées des icônes classiques lorsqu'elles diffèrent visuellement.

Rapport : [REVUE_DOUBLONS_POKEMON_Z.md](06_OBJETS/REVUE_DOUBLONS_POKEMON_Z.md).

## 4. Données source : workflow d'extraction préparé, analyse encore en attente

Les images d'interface de crafting sont présentes dans le lot graphique, mais les éléments suivants ne figurent pas dans le manifeste graphique actuellement contrôlé :
- système de craft, recettes, ingrédients, quantités, stations, conditions et résultats ;
- base de données complète des objets (noms, descriptions, effets, prix et catégories) ;
- données et descriptions des capacités et talents ;
- système de montures, ses règles, déclencheurs, restrictions et ressources, si cette fonctionnalité existe dans le jeu source ;
- données de cartes/événements reliant les personnages aux graphismes ;
- associations complètes entre les créations Pokémon Z et leurs données de jeu.

Ne pas déclarer ces éléments récupérés à partir de simples icônes, images d'interface ou noms de fichiers.

Le workflow `.github/workflows/import-pokemon-z-assets.yml` contient déjà l'URL MEGA complète de Pokémon Z v2.19.0. Il télécharge l'archive depuis GitHub Actions ; le propriétaire n'a donc pas à téléverser le ZIP depuis son téléphone. Le workflow a été étendu avec `scripts/pokemon_z/extract_source_data.py` pour copier les fichiers de données des dossiers `PBS/` et `Data/`, sans les exécuter ni les modifier.

Les destinations prévues sont `assets/pokemon-z/source-data/` et `bibliotheque/09_DONNEES_ET_MECANIQUES/fichiers/pokemon-z-source-data/`. Un manifeste avec provenance, tailles et SHA-256 sera généré. Les limites de taille et de nombre de fichiers sont appliquées.

**Le workflow modifié n'a pas encore été exécuté.** Les fichiers de données ne sont donc pas encore présents et analysés. `Scripts.rxdata`, plugins, exécutables et audio sont exclus de l'import public actuel. Les règles éventuellement codées dans les scripts, notamment pour les montures ou le crafting, restent à vérifier dans une source consultable.

Rapport : [PLAN_RECUPERATION_DONNEES_SOURCE_POKEMON_Z.md](09_DONNEES_ET_MECANIQUES/PLAN_RECUPERATION_DONNEES_SOURCE_POKEMON_Z.md).

Après exécution, il faudra analyser les fichiers récupérés pour établir :
1. le catalogue d'objets et la correspondance entre IDs et icônes ;
2. les recettes, matériaux, quantités, stations et conditions du crafting ;
3. les descriptions et paramètres des capacités et talents ;
4. les liens entre attaques et animations de combat, séquences et timings ;
5. l'existence ou non d'un système de montures et ses règles ;
6. les données de cartes/événements si elles sont disponibles et utiles.

## 6. Limites et intégrité

- Ne pas supprimer les doublons par nom ou fonction supposée.
- Ne pas fusionner les ressources graphiques qui ont un rendu différent.
- Conserver provenance, chemin source, SHA-256 et destination.
- Ne pas modifier les originaux.
- Les copies physiques ne valent pas validation de compatibilité finale pour Sunset Arise.
