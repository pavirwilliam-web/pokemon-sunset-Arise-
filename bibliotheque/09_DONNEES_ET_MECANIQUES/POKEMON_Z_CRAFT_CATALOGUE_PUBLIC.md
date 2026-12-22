# Pokémon Z — catalogue public du craft (pré-audit)

## Niveau de preuve
Cette fiche reprend les informations visibles dans la documentation publique consultée. Elle ne remplace pas l'extraction de la version officielle v2.19.0 : les ingrédients et quantités doivent être confirmés dans les données du jeu avant d'être considérés comme exacts.

## Structure connue
- Le craft se trouve dans le menu du jeu (touche X sur clavier).
- Les matériaux sont collectés pendant l'exploration, notamment via les Pokémon vaincus et des ressources trouvées dans les zones.
- Posséder les matériaux ne suffit pas : il faut aussi avoir débloqué la recette correspondante.
- Les recettes se débloquent par exploration, PNJ et quêtes secondaires.
- La documentation publique recense 48 emplacements de recettes (0 à 47) pour 50 objets craftables. Le premier emplacement contient trois objets ; trois emplacements sont signalés comme supplémentaires/vides dans le relevé public.
- La liste publique ne donne pas les quantités d'ingrédients nécessaires à chaque fabrication.

## Produits par emplacement de recette

| Emplacement | Produit(s) |
|---:|---|
| 0 | Custom Poké Ball ; Normal Amulet ; Flying Amulet |
| 1 | Explosive Powder |
| 2 | Custom Great Ball |
| 3 | Bug Amulet |
| 4 | Poison Amulet |
| 5 | Water Amulet |
| 6 | Fire Amulet |
| 7 | Grass Amulet |
| 8 | Fragile Axe |
| 9 | Mercury Key |
| 10 | Dark Amulet |
| 11 | Ice Amulet |
| 12 | Revival Herb |
| 13 | Ground Amulet |
| 14 | Psychic Amulet |
| 15 | Custom Ultra Ball |
| 16 | Electric Amulet |
| 17 | Fighting Amulet |
| 18 | Infused Leaf Stone |
| 19 | Infused Fire Stone |
| 20 | Infused Water Stone |
| 21 | Infused Thunder Stone |
| 22 | Infused Moon Stone |
| 23 | Infused Dawn Stone |
| 24 | Infused Day Stone |
| 25 | Infused Dusk Stone |
| 26 | Infused Sun Stone |
| 27 | Rock Amulet |
| 28 | Fairy Amulet |
| 29 | PP Max Plus |
| 30 | Super Protein |
| 31 | Super Iron |
| 32 | Super Calcium |
| 33 | Super Zinc |
| 34 | Super Carbos |
| 35 | Ghost Amulet |
| 36 | Steel Amulet |
| 37 | Speed Capsule |
| 38 | Attack Capsule |
| 39 | Defense Capsule |
| 40 | Dragon Amulet |
| 41 | PP Max |
| 42 | Special Attack Capsule |
| 43 | Special Defense Capsule |
| 44 | HP Capsule |
| 45 | Master Ball |
| 46 | Shiny Potion |
| 47 | M Embryo |

## Déblocage des recettes
La documentation publique indique que les pages d'alchimie et parchemins sont cachés dans les villes, routes, donjons et zones spéciales. Plusieurs emplacements nécessitent Surf, Force/Strength, un monture ou Explosive Powder. Le jeu annonce notamment une page d'alchimie à Grisalla City, puis d'autres pages dans les zones suivantes : Route 3, Hillside Forest, Collage Town, Route 5, Sanctuary of the Kings, Chateau Rosillon, Ancient Library, Profane Swamp, Route 7, Novarte City, Burned Workshop, Routes 8 à 23 et différentes zones de Luminalia.

## Matériaux : exemples publics confirmés
Le guide public anglais de progression donne des exemples de matériaux obtenus sur des Pokémon sauvages :
- Mareep : Shiny Dust.
- Regional Bidoof : Meloc Berry.
- Cherubi : Aromatic Moss, rarement Miracle Seed.
- Fletchling : Soft Feather.
- Zubat : Poké Toxin.
- Onix : Foreign Ore, rarement Dry Gravel.
- Whismur : Fine Fur, rarement Aspear Berry.
- Roggenrola : Eternal Stone, rarement Hard Stone.
- Meditite : Elastic Fiber, rarement Wood.
- Drilbur : Dry Gravel, rarement Iron Shavings.

Ces exemples ne constituent pas l'inventaire complet des matériaux. Les noms et taux doivent être vérifiés sur la version v2.19.0.

## Mécaniques à examiner dans l'archive
1. Écran et navigation du menu Craft.
2. Données de recette : identifiant, objets produits, matériaux, quantités, conditions, déblocage.
3. Effets des produits craftés, y compris les amulettes, outils, pierres infusées, capsules et Poké Balls personnalisées.
4. Sources de matériaux : drops Pokémon, objets de terrain, coffres, PNJ, quêtes et zones.
5. Raccourcis de Poké Balls en combat : affectation, sélection rapide, utilisation, consommation, limites et retour visuel.
6. Toute liaison entre matériaux, capture et effets de combat.

## À ne pas supposer
- Ne pas déduire une recette à partir du nom de l'objet.
- Ne pas supposer que toutes les Poké Balls craftées utilisent les mêmes matériaux ou chances de capture.
- Ne pas supposer que les raccourcis de Poké Balls sont une fonction de craft : ce sont deux systèmes à auditer séparément.
- Ne pas importer les scripts, exécutables ou musiques du jeu dans Sunset Arise.
