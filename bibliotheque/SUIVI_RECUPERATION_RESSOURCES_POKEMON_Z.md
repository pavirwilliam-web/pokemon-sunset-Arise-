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

## 4. Craft, données de combat et montures : données structurées non récupérées à ce stade

Les images d'interface de crafting sont présentes dans le lot graphique, mais les éléments suivants ne figurent pas dans le manifeste graphique actuellement contrôlé :
- système de craft, recettes, ingrédients, quantités, stations, conditions et résultats ;
- base de données complète des objets (noms, descriptions, effets, prix et catégories) ;
- données et descriptions des capacités et talents ;
- système de montures, ses règles, déclencheurs, restrictions et ressources, si cette fonctionnalité existe dans le jeu source ;
- données de cartes/événements reliant les personnages aux graphismes ;
- associations complètes entre les créations Pokémon Z et leurs données de jeu.

Ne pas déclarer ces éléments récupérés à partir de simples icônes, images d'interface ou noms de fichiers.

## 5. Prochaine récupération nécessaire

Pour terminer les données structurées, il faut le paquet source complet de Pokémon Z v2.19 ou un export des dossiers de données/scripts/configuration correspondants. Le manifeste actuel est un manifeste de ressources graphiques ; il ne remplace pas les bases de données ni les scripts du jeu source.

À réception de ces données, les extractions à effectuer sont :
1. retrouver dans le dépôt les données/scripts source des animations de combat, leurs références de mouvements, séquences et timings ;
2. base d'objets et correspondance des icônes ;
3. recettes et système de craft ;
4. descriptions et paramètres des capacités et talents ;
5. vérification de l'existence d'un système de montures et extraction de ses données ;
6. données de cartes/événements si elles sont disponibles et utiles.

## 6. Limites et intégrité

- Ne pas supprimer les doublons par nom ou fonction supposée.
- Ne pas fusionner les ressources graphiques qui ont un rendu différent.
- Conserver provenance, chemin source, SHA-256 et destination.
- Ne pas modifier les originaux.
- Les copies physiques ne valent pas validation de compatibilité finale pour Sunset Arise.
