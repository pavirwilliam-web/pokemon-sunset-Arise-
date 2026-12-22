# Périmètre de récupération — Pokémon Z

Ce document fixe la sélection demandée pour exploiter les ressources extraites de Pokémon Z dans Pokémon Sunset Arise. Il sert de référence de tri avant intégration. Les fichiers sources dans `assets/pokemon-z/` restent intacts.

## 1. Pokémon originaux exclusifs à Pokémon Z

Récupérer exclusivement les créations Pokémon originales propres à Pokémon Z, et tout ce qui leur est associé :
- sprites de combat avant/arrière ;
- variantes shiny, femelles et autres variantes réellement présentes ;
- formes alternatives propres à ces créations ;
- sprites overworld, icônes, animations, cris et effets spécifiques lorsqu'ils existent ;
- données descriptives et techniques associées (nom, types, statistiques, talents, capacités, évolutions, apprentissage, compatibilités, etc.).

**Exclusion explicite :** ne pas sélectionner les sprites des espèces Pokémon officielles déjà existantes simplement parce qu'elles figurent dans Pokémon Z. Les ressources partagées ou génériques ne deviennent pas des créations exclusives.

Les 5 659 fichiers du lot `pokemon` sont donc un lot à filtrer, pas une sélection automatique.

## 2. Personnages : protagonistes, PNJ et dresseurs

Récupérer l'ensemble des ressources de personnages présentes dans Pokémon Z :
- protagonistes jouables ;
- PNJ de toutes catégories ;
- dresseurs, rivaux, personnages secondaires et personnages de scénario ;
- sprites overworld, sprites de combat, portraits, facesets et variantes ;
- animations, poses, déplacements, réactions et ressources graphiques associées.

Les 16 fichiers actuellement classés dans `characters` sont à examiner, mais ne représentent pas nécessairement tous les personnages : rechercher aussi les ressources réparties dans les autres dossiers et sous-dossiers extraits.

## 3. Objets : totalité du catalogue

Récupérer l'ensemble des objets, sans limiter la sélection à une catégorie :
- objets de soin et de restauration ;
- objets de combat et objets tenus ;
- Poké Balls et objets de capture ;
- objets d'évolution, pierres, objets rares et objets clés ;
- matériaux, ingrédients, composants, ressources de collecte ;
- équipements, récompenses, objets de quête et objets propres à Pokémon Z ;
- icônes, sprites, illustrations, descriptions, paramètres et données associées.

Les 3 628 fichiers classés dans `items` sont à inventorier et à ranger dans `06_OBJETS`, après contrôle des doublons, de la provenance et des formats.

## 4. Fabrication / craft

Récupérer le système de craft dans son intégralité, dans la mesure où les fichiers extraits le contiennent :
- données et règles du système ;
- catalogue complet des recettes ;
- objets fabriqués et résultats ;
- ingrédients, matériaux et quantités nécessaires ;
- lieux, stations, menus, interfaces et conditions de fabrication ;
- descriptions, icônes et liens entre recettes et objets.

Classer les données et spécifications dans `09_DONNEES_ET_MECANIQUES`, les icônes/illustrations d'objets dans `06_OBJETS`, et les éléments d'interface dans `03_INTERFACE`. Ne pas déplacer un script ou une donnée moteur dans un dossier de graphismes.

## 5. Monde, cartes et environnements

Récupérer tout ce qui sert à construire et décorer le monde :
- tilesets et autotiles ;
- sols, murs, falaises, eaux, végétation et éléments naturels ;
- bâtiments, intérieurs, routes, grottes et environnements ;
- décorations, mobilier, accessoires et objets de décor ;
- éléments animés, transitions, panoramas et ressources de carte ;
- cartes, données de placement, événements et métadonnées spatiales lorsqu'ils sont présents.

Classer les tilesets dans `04_TILESETS`, les cartes et données spatiales dans `05_CARTES`, et les ressources de décoration dans leur catégorie de référence sans dupliquer les fichiers.

## 6. Montures et déplacements

Vérifier si Pokémon Z possède un système de monture ou de déplacement spécial. S'il existe, récupérer tout ce qui le compose :
- données et règles de fonctionnement ;
- sprites, animations et effets des montures ;
- Pokémon/personnages concernés ;
- conditions de déblocage, restrictions et interactions ;
- éventuels menus, icônes et sons.

Ranger les données dans `09_DONNEES_ET_MECANIQUES`, les sprites avec leurs personnages/Pokémon, les effets dans `08_EFFETS_VISUELS` et les sons dans `07_AUDIO`.

## 7. Capacités, talents et données de combat

Récupérer les descriptions et données disponibles pour les capacités et talents, ainsi que les autres données de combat associées :
- noms et descriptions ;
- types, catégories, puissance, précision, PP et effets ;
- effets secondaires, priorités, cibles et conditions ;
- données et descriptions des talents ;
- animations et effets visuels associés ;
- éventuelles capacités/talents exclusifs créés pour Pokémon Z.

Ne pas confondre les données de Pokémon Z avec une validation automatique de leur compatibilité avec les règles de Sunset Arise. Les règles seront documentées et arbitrées séparément.

## 8. Autres ressources à relever pendant l'audit

Examiner également les autres familles extraites qui soutiennent directement les éléments sélectionnés : animations de combat, effets visuels, sons, textes, descriptions, interfaces, icônes, paramètres et données de configuration. Les ressources génériques ne seront retenues que si elles servent effectivement un élément sélectionné ou une fonction utile au projet.

## 9. État de l'extraction connu

Le manifeste `assets/pokemon-z/IMPORT_MANIFEST.json` contient actuellement 10 120 entrées réparties ainsi :

| Famille du manifeste | Fichiers | Traitement demandé |
|---|---:|---|
| `pokemon` | 5 659 | Filtrer pour ne garder que les créations Pokémon exclusives et leurs ressources |
| `characters` | 16 | Identifier protagonistes, PNJ et personnages ; compléter la recherche dans les autres familles |
| `items` | 3 628 | Inventorier l'intégralité du catalogue d'objets |
| `world` | 210 | Examiner les cartes, tilesets, environnements et décors |
| `battle` | 12 | Identifier les animations/effets de combat associés |
| `interface` | 595 | Sélectionner les éléments nécessaires aux systèmes retenus |

Ces nombres décrivent le manifeste actuel, pas le nombre final de ressources validées. Les données de craft, montures, capacités, talents, recettes et scripts de PNJ peuvent se trouver hors de ce manifeste graphique : ils doivent être recherchés dans tous les fichiers extraits, notamment les données, scripts et fichiers de configuration.

## 10. Méthode de classement et validation

Pour chaque ressource, consigner :
1. chemin source exact ;
2. destination unique dans `bibliotheque/` ;
3. rôle et élément de jeu associé ;
4. nom/identifiant du personnage, Pokémon, objet, recette ou fonction ;
5. variantes et dépendances ;
6. format, dimensions et animation éventuelle ;
7. provenance, crédits et conditions d'utilisation ;
8. statut : candidat, sélectionné, validé ou rejeté avec motif.

**Important :** le présent périmètre autorise la préparation de la sélection et le classement des candidats dans les catégories de bibliothèque. Il ne transforme pas automatiquement tous les fichiers extraits en ressources validées. Ne pas déclarer une espèce, un personnage, un objet ou une fonctionnalité disponible tant que ses ressources et données obligatoires n'ont pas été vérifiées.
