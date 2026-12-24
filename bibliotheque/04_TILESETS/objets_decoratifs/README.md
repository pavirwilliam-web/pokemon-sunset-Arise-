# Objets décoratifs — index inspecté visuellement

Les fichiers sources restent dans `assets/reunion-dx/library/Graphics/`. Ce dossier sert au classement documentaire sans duplication.

## Objets naturels inspectés
| Fichier | Apparence | Classement |
|---|---|---|
| `Characters/Object rock.png` | Petits rochers en plusieurs variantes | Décoration polyvalente, montagne/grotte |
| `Characters/Object boulder.png` | Gros blocs rocheux | Décoration polyvalente, montagne/grotte |
| `Characters/crystalsbig.png` | Grandes formations cristallines iridescentes | Thème cristallin / grotte spéciale |
| `Characters/crystalslittle.png` | Petits cristaux iridescents | Thème cristallin / grotte spéciale |
| `Autotiles/Gravel.png` | Sol gravillonné | Terrain rocailleux générique |
| `Autotiles/Water rock.png` | Rochers dans l'eau | Rivière, cascade, berge |

## Objets de carte inspectés
| Fichier | Apparence | Catégorie |
|---|---|---|
| `Characters/Object raid den.png` | Cercle de pierres et colonne d'énergie animée | Antre / objet spécial |
| `Characters/Object ball.png` | Poké Balls au sol | Objet ramassable |
| `Characters/Object_chest.png` | Coffre rouge fermé/ouvert | Objet interactif |
| `Characters/Object_NinjaHide.png` | Petits éléments de cachette/effet | Fonction précise à confirmer |
| `Characters/Object_Strength.png` | Rochers gris en plusieurs frames | Obstacle interactif de type Force |
| `Characters/Object_heart.png` | Cœurs rouges | Icône/effet |
| `Characters/Object_prism.png` | Prismes verts/bleus | Objet/effet spécial |

## Règle
Les objets interactifs et icônes ne sont pas des décorations naturelles. Les rochers et cristaux peuvent être référencés depuis plusieurs environnements sans duplication. Les cristaux restent un thème supplémentaire non retenu comme biome actuel.

## Végétation inspectée dans Characters
- `Object tree 1.png` : petites formes feuillues vertes, génériques ; ne pas les déclarer tropicales sans contexte.
- `Object tree 2.png` : conifères verts ; candidats montagne/tempéré, sans preuve de neige.
- `Water-Tree.png`, `Water-Tree_transparent.png`, `Water-Tree (1).png` : arbre/îlot entouré d'eau, thème aquatique/littoral. Les trois fichiers sont distincts (tailles et Git blob SHA différents), même si leur motif général est proche.
- Les 135 fichiers `berrytree*` constituent une famille de petites plantes à baies/cultures avec variantes de baies et états de croissance ; les traiter comme végétation cultivable polyvalente, pas comme 135 arbres décoratifs distincts.

Le dossier `Graphics/Characters/` contient 4 230 fichiers au total dans l'arborescence actuelle, dont beaucoup de personnages et Pokémon. Le filtrage par mots-clés n'est qu'un repérage : les noms d'espèces Pokémon ou de personnages contenant des termes comme "tree", "rock", "grass" ne sont pas des objets décoratifs et ne doivent pas être ajoutés à cet inventaire.

## Autotiles spéciaux inspectés
| Fichier | Observation | Catégorie |
|---|---|---|
| `Autotiles/PokemonEgyptAutoTile-1.png` | Bordure architecturale avec centre turquoise | Dallage / architecture antique |
| `PokemonEgyptAutoTile-2.png` | Sol de pierre pavée | Ruines / architecture antique |
| `PokemonEgyptAutoTile-3.png` | Surface claire encadrée | Dallage / architecture antique |
| `GSC_lava_1a.png` | Petit autotile animé de lave | Volcanique |
| `lava_autotile_by_dormdude.png` | Grande surface de lave rouge animée | Volcanique |
| `Crystal_park_water.png` | Eau violette stylisée | Parc cristallin / zone spéciale |
| `Crystal_tree_flowing_day_A.png` | Végétation verte animée de la famille Crystal Park | Décor spécial, pas jungle confirmée |
| `PokemonAutoTileMeteorWater.png` | Eau étoilée/irisée avec bordure rocheuse | Météoritique / surnaturel |
| `Pokemon Autotile Clouds.png` | Couches de nuages stylisées | Céleste / aérien |
| `PokemonTowerAutoTileClouds.png` | Nuage blanc/bleu compact | Céleste / tour aérienne |

Ces éléments sont classés par leur apparence réelle. Les autotiles Egypt relèvent du dallage antique, pas d'un désert naturel complet.

## Objets décoratifs des packs overworld DS inspectés

| Fichier source | Observation visuelle | Classement |
|---|---|---|
| `gen4-purplezaffre/.../Animations & Others/DistortionWorld_Tree.png` | Arbre sombre stylisé avec éléments/états associés à un portail ou une distorsion | Décor spécial surnaturel / monde distordu |
| `gen4-purplezaffre/.../Animations & Others/SeaRock.png` | Rochers gris entourés d'eau, plusieurs frames | Aquatique / côtier |
| `gen4-purplezaffre/.../Autotiles/Flowers1.png` | Petites fleurs bleues répétées | Décoration florale générique |
| `gen4-purplezaffre/.../Autotiles/Flowers6.png` | Petites fleurs roses répétées | Décoration florale générique |
| `gen4-vanillasunshine/Object tree 1.png` | Petit arbre vert, sprite-sheet de plusieurs orientations/états | Arbre générique, non spécifique à un biome |
| `gen4-vanillasunshine/Object rock.png` | Petits rochers brun-gris en plusieurs orientations | Décoration rocheuse générique |

Les fleurs bleues et roses peuvent être utilisées comme touches de couleur dans plusieurs régions, mais ne suffisent pas à caractériser un biome automnal ou une jungle. L'arbre du Monde Distorsion est un décor spécial, pas un arbre naturel de biome. SeaRock relève des réserves aquatique/côtière.

### Variantes florales du pack HGSS/Gen 4
Les sept planches `Autotiles/Flowers1.png` à `Flowers7.png` et `Animations & Others/FlowersHGSS.png` ont été inspectées :
- Flowers1 : fleurs bleues.
- Flowers2 : fleurs mauves pâles.
- Flowers3 : fleurs rose/saumon.
- Flowers4 : fleurs jaunes.
- Flowers5 : fleurs violettes.
- Flowers6 : fleurs rose vif.
- Flowers7 : petites fleurs orange/jaunes en touffes.
- FlowersHGSS : bouquet/fleurs plus grandes en plusieurs couleurs.

**Classement :** décoration florale polyvalente. Les couleurs peuvent servir à différencier visuellement les cartes, mais aucune planche ne permet à elle seule d'identifier une espèce végétale ou un biome précis. Ne pas affecter automatiquement les fleurs jaunes/orange à l'automne ni les fleurs violettes à la jungle.

## Effets végétaux et neige du pack overworld DS
- `Animations & Others/Grass1.png`, `Grass2.png`, `Grass3.png` : touffes/hautes herbes vertes, avec variantes et fleurs intégrées pour Grass3.
- `Grass4.png` : petites pousses/herbes basses.
- `Grass5.png` : grande touffe d'herbe haute.
- `Grass6.png` : petit élément végétal isolé avec animation/état.
Ces ressources sont des herbes génériques et des éléments de végétation de carte. Elles peuvent servir à densifier des extérieurs, mais ne prouvent pas une jungle tropicale.
- `All Official Overworlds/Object_Ice1.png` et `Object_Ice2.png` : blocs de glace en plusieurs états ; éléments de décor/obstacles glacés.
- `All Official Overworlds/Object_Snowball.png` : boule de neige en plusieurs états ; objet de décor ou interaction.
- `Animations & Others/Snow1.png` à `Snow3.png` : effets de particules de neige, à classer dans les effets météo/ambiances plutôt que dans les objets décoratifs fixes.


## Inspection des planches d'objets — overworld Gen 5 (BW/B2W2)

Sources dans `assets/characters/overworld/ds/source-packs/gen5-purplezaffre/Ultimate Gen 5 Overworlds Pack/` :

- `Object_Various.png` : petite planche composite avec objets de sol/ressources, panneaux, jardinière ou plante en pot, cônes et petites statues/objets. La plante en pot est une décoration générique ; les autres éléments sont objets de carte ou éléments interactifs. Aucun biome spécifique n'est prouvé.
- `Object_Spiderweb.png` : toile d'araignée et amas de poussière/rochers en plusieurs états. Classement : décoration de grotte, ruine ou lieu abandonné ; thème transversal/sombre, pas jungle.
- `Object_Cut.png` : petit arbre en plusieurs états identiques, correspondant à un obstacle végétal coupable/retirable. C'est un objet de gameplay, pas une famille d'arbres décoratifs de biome.
- `Object_Boulder_Unused.png` : rocher rond répété en plusieurs états. Obstacle/rocher générique ; le nom indique en outre qu'il est marqué unused dans le pack source. À garder en réserve, pas en décor actif confirmé.

**Distinction importante :** ces planches contiennent quelques décors réutilisables, mais beaucoup d'objets sont des éléments de gameplay (obstacles, objets ramassables, signalétique). Ne pas les verser automatiquement dans les cinq dossiers de biomes.


## Planches d'objets complémentaires — overworld Gen 4 (HGSS/DP)

Sources : `assets/characters/overworld/ds/source-packs/gen4-purplezaffre/Ultimate Gen 4 Overworlds Pack/All Official Overworlds/`.

Inspection visuelle des planches :
- `Object_Various2.png` : statues en plusieurs variantes, barrières, portail/objet lumineux, petits objets et personnages/éléments divers. Classement principalement monuments, objets interactifs et décor construit ; pas de végétation de biome.
- `Object_Various3.png` : drapeau et coffre/boîte. Objets de décor construit ou interaction, sans affectation à un biome naturel.
- `Object_Statue.png` : grande statue répétée en plusieurs directions/états. Décor monumental/ruine ou site construit.
- `Object_RockSmash.png` et `Object_RockSmash_Beta.png` : petits rochers destructibles en plusieurs états/variantes. Obstacle de gameplay, à distinguer des rochers décoratifs fixes.
- `Object_Cut_Beta.png` : arbre compact en plusieurs états, obstacle végétal à couper. Variante beta, non retenue comme arbre décoratif de biome.
- `Object_Ice1.png` et `Object_Ice2.png` : blocs de glace bleutés répétés en états/variantes. Décor ou obstacle de glace, utilisable en environnement enneigé ou grotte glacée, mais pas un arbre enneigé.
- `Object_Snowball.png` : boule de neige en plusieurs états. Objet de décor/interactions hivernales.

Ces planches apportent des objets construits et des obstacles de gameplay, ainsi que des éléments de glace/neige. Elles ne fournissent pas de nouvelles familles confirmées de végétation tropicale, cactus ou arbres automnaux.


## Vérification complémentaire — variantes Characters (24/12/2026)

Inspection directe des PNG dans `assets/reunion-dx/library/Graphics/Characters/` :
- `Object tree 1.png` : planche de petits arbres feuillus verts, avec plusieurs variantes/états et éléments végétaux bas. Décoration générique ; aucune caractéristique tropicale ou automnale suffisamment distinctive.
- `Object tree 2.png` : planche de conifères verts répétés. Candidat polyvalent pour montagne/tempéré ; les arbres ne portent pas de neige visible, donc ne pas les classer comme arbres enneigés.
- `Object rock.png` : rochers et petits amas de pierres en plusieurs variantes. Décoration rocheuse générique, montagne/grotte.
- `Object boulder.png` : gros blocs rocheux ronds répétés. Décoration ou obstacle rocheux générique ; ne prouve pas un décor de falaise.
- `Water-Tree (1).png` : quatre variantes d'un arbre/îlot entouré d'eau, visuellement dans la même famille que `Water-Tree.png`. Thème aquatique/littoral. Ne pas conclure à un doublon exact sans comparaison binaire/pixel.
- `Object raid den.png` : anneaux de pierres avec colonnes d'énergie de plusieurs couleurs ; objet spécial/antre, pas une décoration naturelle.

### Limite de comptage
L'API de contenu GitHub renvoie 996 fichiers directement dans le dossier `Graphics/Characters/`. Le total récursif de 4 230/4 234 mentionné lors de précédentes extractions concerne une portée différente ou une méthode de comptage non réconciliée. Ces valeurs ne doivent pas être présentées comme un total vérifié unique. Le décompte récursif reste à refaire par sous-dossier.
