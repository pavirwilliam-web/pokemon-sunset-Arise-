# Arbres et végétation ligneuse — index vérifié visuellement

Les fichiers sources restent dans `assets/reunion-dx/library/Graphics/Characters/`. Ce document référence les originaux sans dupliquer les binaires.

## Arbres et végétation inspectés

| Fichier | Observation visuelle | Classement |
|---|---|---|
| `Object tree 1.png` | Petite planche de sprites verts feuillus, plusieurs états/variantes de végétation basse | Végétation feuillue générique ; pas une jungle confirmée |
| `Object tree 2.png` | Petits conifères verts répétés en plusieurs états/directions | Conifère générique ; candidat montagne/tempéré, pas enneigé sans variante blanche |
| `Water-Tree.png` | Arbre/îlot entouré d'eau, décliné en plusieurs images | Décoration aquatique / littorale |
| `Water-Tree_transparent.png` | Même motif avec transparence, mais fichier distinct | Variante technique transparente ; garder séparée jusqu'à vérification des dimensions et de l'usage |
| `Water-Tree (1).png` | Même motif général, planche de taille supérieure avec plus d'espace/frames | Variante de spritesheet ; fichier distinct, ne pas supprimer ni déclarer doublon exact |

### Affectation aux cinq biomes retenus
- **Neige :** aucun arbre enneigé confirmé dans ce lot.
- **Montagne :** `Object tree 2.png` est un conifère utilisable en altitude après validation de l'échelle et du contexte.
- **Automnal :** aucun arbre à feuillage orange/rouge/brun confirmé dans ce lot.
- **Jungle :** aucun arbre tropical distinct confirmé ; `Object tree 1.png` reste générique.
- **Désert :** aucun cactus ni arbre xérophyte confirmé.

## Arbres à baies : 135 fichiers

Le dossier source contient 135 fichiers commençant par `berrytree` :
- 131 sprites de baies/arbustes fruitiers, déclinés par type de baie et par conventions de nommage avec ou sans underscore ;
- 4 états génériques : `berrytreedamp.png`, `berrytreedry.png`, `berrytreeplanted.png`, `berrytreewet.png`.

L'inspection visuelle des échantillons (Aguav, Cheri, Figy, Pinap, Persim, Watmel, Kee, Maranga et Roseli) confirme de petites plantes à baies et des états de croissance/sol. Les quatre états génériques ont également été inspectés : sol/plante plantée, humide et sèche ; ce ne sont pas des arbres de grande taille.

**Classement recommandé :** conserver toute cette famille dans la catégorie végétation cultivable / cultures à baies, polyvalente et non affectée exclusivement à un biome. Les 135 fichiers restent à contrôler pour repérer les variantes et doublons exacts.

## Décision de classement
Aucune ressource de ce lot ne permet de confirmer une décoration spécifique de jungle, de désert, de neige ou d'automne. Les conifères sont un candidat montagneux, mais restent génériques. Les arbres flottants/entourés d'eau relèvent des thèmes aquatique et côtier, qui restent des réserves de bibliothèque.

Aucune ressource n'a été déplacée ou modifiée. Les chemins sources restent les références officielles de la bibliothèque.


## Lot complémentaire — végétation Gen 4 DS

Sources : `assets/characters/overworld/ds/source-packs/gen4-purplezaffre/Ultimate Gen 4 Overworlds Pack/Animations & Others/`.

Les planches `GrassDP1.png` à `GrassDP6.png` ont été ouvertes et inspectées :
- GrassDP1 à GrassDP4 : petites touffes d'herbes vertes, dont certaines avec fleurs ;
- GrassDP5 : plusieurs petites formes de végétation/herbes ;
- GrassDP6 : touffes plus sombres/vert-gris.

**Classement :** végétation basse générique / décoration de carte. Ces images ne montrent ni fougères tropicales identifiables, ni lianes, ni cactus, ni herbes enneigées. Elles peuvent être réutilisées dans plusieurs environnements selon le tileset et la palette de la carte, sans les déclarer spécifiques à la jungle ou à la montagne.

Les familles `Grass1.png` à `Grass6.png` précédemment examinées restent également polyvalentes. Aucun nouvel arbre spécialisé n'est confirmé par ce lot.


## Ressources Gen 5 — arbre obstacle et formes saisonnières de Pokémon

- `Object_Cut.png` (pack overworld Gen 5) montre un petit arbre répété en plusieurs états : classé comme obstacle végétal de gameplay à couper/retirer, pas comme arbre décoratif automnal ou tropical.
- `Pokemon_Deerling_Autumn.png` et `Pokemon_Deerling_Winter.png` ont été inspectés : ce sont les sprites overworld du Pokémon Cerfrousse (Deerling) dans ses formes saisonnières automne et hiver, avec directions/états de déplacement. **Ce ne sont pas des décorations d'arbre ou de végétation.** Ils relèvent de la bibliothèque de sprites Pokémon vivants et ne doivent pas être copiés dans les index de décorations de biomes.

Cette distinction évite de comptabiliser des Pokémon saisonniers comme ressources de décor automnal/hivernal.


## Arbres spéciaux et obstacles — pack overworld Gen 4

- `All Official Overworlds/Object_Cut_Beta.png` : arbre vert compact décliné en états/directions. Il s'agit d'un obstacle de coupe, version beta, et non d'un arbre décoratif spécialisé.
- `Animations & Others/DistortionWorld_Tree.png` : forme végétale sombre et déformée, associée à un effet/élément du Monde Distorsion. Classement : décor spécial surnaturel, à réserver aux lieux anormaux ou dimensionnels ; pas une végétation automnale, enneigée ou tropicale ordinaire.

Aucun de ces deux fichiers ne renforce l'inventaire des arbres naturels spécifiques aux cinq biomes.
