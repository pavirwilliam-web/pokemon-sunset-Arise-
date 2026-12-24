# Audit général des biomes et décorations — 24/12/2026

## Objet

Ce document lance le classement des éléments de décoration et des tilesets selon les biomes retenus pour Pokémon Sunset Arise, puis recense les thèmes environnementaux présents dans la bibliothèque mais pas encore retenus dans le jeu.

## Biomes retenus pour le jeu

1. Neige / enneigé
2. Montagneux
3. Automnal
4. Jungle
5. Désertique

Les dossiers correspondants sont :
- `environnements/enneige/`
- `environnements/montagne/`
- `environnements/automnal/`
- `environnements/jungle/`
- `environnements/desertique/`

Chaque dossier contient désormais un premier index de ressources candidates et leurs chemins source. Ce classement est préliminaire : les noms de fichiers permettent de repérer les candidats, mais ne remplacent pas l'inspection visuelle des sprites, des palettes, des dimensions et des grilles.

## Premier relevé des ressources

L'index principal Re:Union DX recense 569 chemins ; les deux fichiers complémentaires ajoutent 18 autotiles et 12 tilesets déjà présents dans `assets/reunion-dx/library/`. Le relevé complet couvre donc 599 chemins. Répartition actualisée des familles principales :

| Famille source | Nombre | Utilité pour l'audit des biomes |
|---|---:|---|
| Autotiles | 213 | Sols, eau, sable, neige, roches, végétation et transitions |
| Tilesets | 167 | Principaux ensembles de décors et environnements |
| EBDX | 163 | Transitions et visuels de combat ; à exclure du classement des biomes de carte |
| MODTS | 18 | Fonds et panoramas, à examiner séparément |
| Fogs | 8 | Brouillards/ambiances, pas des tilesets |
| Pokemon | 18 | Icônes et empreintes, hors décoration de carte |
| Pictures | 5 | Images diverses, hors tilesets de monde |
| Transitions | 7 | Transitions d'écran, hors décoration de carte |

L'audit doit donc se concentrer en priorité sur les 167 tilesets, les 213 autotiles et les éléments de décor de `Graphics/Characters`. Les 18 autotiles et 12 tilesets ajoutés aux compléments restent dans les chemins source existants : aucun binaire n'a été dupliqué. Les 163 ressources EBDX ne doivent pas être confondues avec des décors de carte.

## État des cinq biomes retenus

### Neige
Candidats explicites repérés :
- Re:Union DX : `Crystal - ice path.png`, `Route 216.png`, `SNOOOW.png`, `SNOOOW-assets/SNOOOW.png`, `SNow.png`, `Snow Event.png`, `snowtileset.png`.
- Pokémon Z : `ExteriorInvierno.png`, `ExteriorInvierno2.png`, `ExteriorInvierno3.png`, `ExteriorInvierno4.png`.
- Autotiles : `Snow cave floor.png`, `Snow cave highlight.png`, `Snow cave ice border.png`, `snow grass.png`.
Voir `environnements/enneige/README.md`.

### Montagneux
Candidats rocheux/relief repérés :
- Re:Union DX : `Arene_roche.png`, `Caves.png`, `grottes_1.png` à `grottes_7.png`, `pilier_celeste.png`, `pillier_celeste.png`, `tileset_tour_celeste.png`, `hoenncavetiles1.png`, `hoenncavetiles2.png`, `Pokemon-Tilesets-Meteor Cave a.png`.
- Autotiles rocheux à examiner : `Gravel.png`, `Water rock.png`, `White path.png`.
Attention : grottes, cavernes et volcans sont des thèmes distincts ; ne pas les classer automatiquement comme montagne.
Voir `environnements/montagne/README.md`.

### Automnal
Candidats explicites :
- Pokémon Z : `ExteriorOtono.png`, `ExteriorOtono2.png`, `ExteriorOtono3.png`.
- Re:Union DX : `haunted_woods_by_ekat99_deof84x-fullview2.png` (forêt sombre, à confirmer comme automnale).
- Fogs de forêt : `FViridian_Forest.png`, `Viridian Forest.png` (ambiances, pas tilesets).
Voir `environnements/automnal/README.md`.

### Jungle
Aucun tileset du premier relevé ne porte un nom explicite de jungle. Candidats génériques à inspecter visuellement : `hoenn_tiles.png`, `hoenn_2.png`, `hoenn inner.png`, `GEN III TILESET.png`, `Outside.png`, `Custom Outside tileset.png`, `Custom_Outside_tileset.png`, `Unys.png`.
Les arbres tropicaux, palmiers, grandes feuilles, lianes, fougères, racines et fleurs exotiques doivent être recherchés dans les sprites de décoration.
Voir `environnements/jungle/README.md`.

### Désertique
Candidats proches :
- Tilesets égyptiens : `Pokemon-Tilesets-Egypt001.png`, `Pokemon-Tilesets-Egypt001 (1).png` (à confirmer comme désert naturel plutôt que décor antique).
- Autotiles : `Sand.png`, `Sand shore.png`, `Brown cave sand.png`.
Un sol sableux seul ne constitue pas un biome désertique complet. Rechercher dunes, cactus, oasis, rochers secs, ruines ensablées et végétation adaptée.
Voir `environnements/desertique/README.md`.

## Biomes déjà prévus dans la bibliothèque mais non retenus dans la liste actuelle du jeu

Ces dossiers existaient déjà dans la taxonomie de la bibliothèque. Ils sont conservés comme **biomes candidats / réserves de ressources** :

| Biome candidat | Dossier existant | Indice actuel |
|---|---|---|
| Aquatique | `environnements/aquatique/` | Eau, rivières, cascades, milieux submergés |
| Côtier | `environnements/cotier/` | Plages, rivages, ports et zones littorales |
| Marais | `environnements/marais/` | Catégorie créée, présence de ressources spécifiques à confirmer |
| Tempéré | `environnements/tempere/` | Environnements génériques/verdoyants non rattachés aux quatre biomes précédents |

## Autres thèmes environnementaux présents dans les ressources

Ces thèmes apparaissent dans les noms de fichiers ou dans les familles d'autotiles/tilesets. Ils ne sont pas encore définis comme biomes du jeu et doivent rester dans l'audit jusqu'à décision ultérieure.

| Thème supplémentaire | Exemples de ressources repérées | Traitement |
|---|---|---|
| Grottes / cavernes | `Caves.png`, `grottes_1.png` à `grottes_7.png`, `aqua_cave.png`, `flare_cave.png`, `getho_cave.png`, `helio_cave.png`, `magma_cave.png`, `plasme_cave.png`, `rocket_cave.png`, autotiles de sols de grotte | Environnement souterrain distinct ; à subdiviser par roche, glace, eau ou lave |
| Volcanique / lave | `magma_cave.png`, `flare_cave.png`, `GSC_lava_*.png`, `lava_autotile_by_dormdude.png`, `flamee.png`, `flames.png` | Thème candidat distinct du désert et de la montagne |
| Sous-marin | `Underwater.png`, `Sea deep.png`, `Seaweed dark.png`, `underwater_seaweed_1.png`, `underwater_seaweed_2.png`, `Water_Tiles_*.png` | Environnement aquatique spécialisé |
| Littoral / plage | `Beach_tile*.png`, `Plage.png`, `Sand shore.png`, `Boat.png`, `Boat2.png`, `embarcadere.png`, `Harbour interior.png` | À rattacher au biome côtier candidat |
| Ruines / souterrain artificiel | `Ruins interior.png`, `Underground path.png`, `Pokemon-Tilesets-PokemonTowerB.png`, `Graveyard tower interior.png`, `prison.png` | Environnement construit, pas un biome naturel |
| Céleste / nuages / altitude | `pilier_celeste.png`, `pillier_celeste.png`, `tileset_tour_celeste.png`, autotiles `autotil nuage_*`, `autotils_nuage_*`, `Pokemon Autotile Clouds*.png` | Thème spécial à étudier ; certains éléments peuvent aussi servir en montagne |
| Forêt sombre | `haunted_woods_by_ekat99_deof84x-fullview2.png`, `FViridian_Forest.png`, `Viridian Forest.png` | Peut enrichir forêt automnale/jungle selon l'apparence réelle |
| Urbain / villages / bâtiments | `tileset_ville_*.png`, `tileset_village_firmament.png`, `tileset_maisons_centres_boutiques.png`, intérieurs de boutiques, centres, arènes et bâtiments | Catégorie d'environnement construit, à garder séparée des biomes |
| Égypte / antique aride | `Pokemon-Tilesets-Egypt001*.png` | Candidat désertique et/ou ruines ; inspection nécessaire |

## Décorations de carte à auditer séparément

Les décorations ne se limitent pas aux fichiers rangés dans `Graphics/Tilesets`. La bibliothèque source comprend aussi `assets/reunion-dx/library/Graphics/Characters/`, qui contient notamment des objets de carte et des éléments naturels. Le premier relevé repère entre autres :
- `Object tree 1.png`, `Object tree 2.png`
- `Object rock.png`, `Object boulder.png`
- `Water-Tree.png`, `Water-Tree_transparent.png`
- de nombreux fichiers `berrytree*.png`

Ces éléments ne doivent pas être affectés à un biome sur la seule base de leur nom. Il faut inspecter leur apparence (essence d'arbre, feuillage, couleur, saison, présence d'eau, roche, etc.) puis les classer. Les sprites de Pokémon et de personnages ne sont pas des décorations de biome.

## Méthode de classement et règles de conservation

1. Repérer les candidats par les noms, chemins et familles de ressources.
2. Inspecter les images avant toute affectation définitive : apparence, palette, dimensions, taille des cases, transparence et éventuelles animations.
3. Classer les éléments décoratifs dans le biome le plus adapté ; signaler les ressources polyvalentes dans plusieurs index sans dupliquer le binaire.
4. Conserver les originaux dans leur bibliothèque source (`assets/`). Les dossiers de `bibliotheque/04_TILESETS/environnements/` servent d'index de classement tant qu'une décision de déplacement physique n'a pas été prise.
5. Ne pas promouvoir une ressource dont la provenance ou la licence est incertaine.
6. Garder les biomes non retenus dans un inventaire séparé pour une décision future.

## Limites de ce premier audit

- Le relevé des 569 ressources Re:Union DX est un inventaire de chemins, pas une inspection visuelle complète.
- Les 155 tilesets ont été filtrés par nom pour établir les premières pistes ; les candidats jungle et désertique sont particulièrement à confirmer.
- Les 195 autotiles doivent être parcourus par famille pour isoler les sols et décorations de chaque biome.
- Le dossier `Graphics/Characters` dépasse la première page de l'API GitHub et contient de nombreux sprites ; son inventaire exhaustif et son classement visuel restent à faire.
- Les ressources Pokémon Z World (210 fichiers déjà audités physiquement) doivent être croisées avec ce classement sans recopier les binaires.
- Aucun fichier graphique n'a été déplacé, renommé, modifié ou converti pendant ce premier classement documentaire.

## Prochaine étape

Poursuivre par l'inspection visuelle et l'inventaire des décorations dans `Graphics/Characters`, puis compléter les cinq index de biomes retenus avec des références vérifiées. Ensuite, finaliser la liste des biomes candidats non retenus et leurs ressources, sans les intégrer au jeu avant décision.


## Extension de l'audit des décorations — Graphics/Characters

L'arborescence complète de `assets/reunion-dx/library/Graphics/Characters/` contient **4 234 fichiers**. Un filtrage des noms a permis de repérer des familles de décorations explicites, à confirmer visuellement :
- **135 fichiers** `berrytree*` : variantes d'arbres à baies et états génériques.
- Objets naturels : `Object tree 1.png`, `Object tree 2.png`, `Object rock.png`, `Object boulder.png`.
- Arbres aquatiques : `Water-Tree.png`, `Water-Tree (1).png`, `Water-Tree_transparent.png`.
- Cristaux : `crystalsbig.png`, `crystalslittle.png`.
- Objets de carte complémentaires : `Object raid den.png`, `Object chest.png`, `Object ball.png`, `Object_NinjaHide.png`, `Object_Strength.png`, `Object_heart.png`, `Object_prism.png`.

Les sprites de Pokémon et de personnages contenant des mots comme « tree », « rock » ou « ice » ont été exclus du relevé des décorations lorsqu'ils sont manifestement des créatures ou des PNJ. Le filtrage par nom n'est pas une classification visuelle.

Index détaillés :
- `vegetation/arbres/README.md`
- `objets_decoratifs/README.md`

Les 135 arbres à baies ne sont pas encore affectés aux cinq biomes : leurs palettes, silhouettes et variantes doivent être inspectées. Les objets polyvalents peuvent être référencés depuis plusieurs biomes sans copier les fichiers.


## Contrôle visuel des premières décorations — 24/12/2026

Les PNG suivants ont été ouverts et inspectés, pas seulement repérés par leur nom :

| Fichier | Résultat visuel | Affectation |
|---|---|---|
| `Object tree 1.png` | Arbre feuillu vert, planche de sprites avec états/éléments de végétation | Arbre générique, biome à déterminer |
| `Object tree 2.png` | Petits conifères verts en plusieurs poses/états | Candidat montagneux/tempéré ; pas une variante enneigée confirmée |
| `Water-Tree.png` | Arbre/îlot entouré d'eau | Aquatique/côtier, donc biome candidat hors de la liste actuelle |
| `Water-Tree_transparent.png` | Même motif avec transparence | Aquatique/côtier |
| `Object rock.png` | Petits rochers en plusieurs variantes | Décoration polyvalente, surtout montagne/grotte |
| `Object boulder.png` | Gros blocs rocheux en plusieurs variantes | Décoration polyvalente, montagne/grotte |
| `crystalsbig.png` | Grandes formations cristallines iridescentes | Thème cristallin/souterrain candidat |
| `crystalslittle.png` | Petits cristaux iridescents de tailles variées | Thème cristallin/souterrain candidat |

### Vérification des 135 fichiers `berrytree*`

Des échantillons de plusieurs familles (Aguav, Cheri, Figy, Pinap, Persim, Watmel, Kee, Maranga, Roseli) ont été inspectés. Il s'agit de petites plantes/arbustes à baies et de leurs états de croissance, pas de 135 arbres de grande taille.

Décision provisoire : garder cette famille comme **végétation cultivable polyvalente**, sans la forcer dans un biome particulier. Les variantes doivent être comparées pour identifier d'éventuels doublons exacts.

### Conséquences pour le classement des biomes

- Le conifère vert est un candidat montagneux, mais il ne suffit pas à créer un décor enneigé.
- Aucun arbre automnal, tropical ou désertique n'est confirmé dans ce premier lot.
- Les arbres entourés d'eau doivent alimenter l'inventaire aquatique/côtier, pas être rangés artificiellement dans les cinq biomes actuels.
- Les cristaux révèlent un thème environnemental supplémentaire : **cristallin / grotte de cristal**, à ajouter à l'audit des thèmes non retenus.
- Les rochers peuvent être référencés depuis plusieurs biomes, sans copier le binaire.

Les fichiers restent dans leur dossier source. Seuls les index documentaires ont été enrichis.


## Inspection visuelle complémentaire des objets de carte

- `Object raid den.png` : structure circulaire de pierres avec une colonne d'énergie animée ; classée comme objet spécial/antre, pas comme décoration naturelle.
- `Object ball.png` : Poké Balls au sol en plusieurs frames ; objet ramassable.
- `Object_chest.png` : coffre rouge avec états fermé/ouvert ; objet interactif. Attention au nom exact avec underscore et « chest » en minuscules.
- `Object_NinjaHide.png` : petits éléments de cachette/effet ; fonction précise à documenter.
- `Object_Strength.png` : rocher gris en plusieurs frames ; obstacle interactif de type Force.
- `Object_heart.png` : cœurs rouges ; icône/effet, pas décor de biome.
- `Object_prism.png` : prismes verts/bleus ; objet ou effet spécial, pas décoration naturelle.

Ces éléments ont été inspectés et ne doivent pas être comptés comme végétation ou décorations de biome. Leur classement est conservé dans `objets_decoratifs/README.md`, avec distinction entre décor, objet interactif et icône/effet.


## Inspection visuelle d'un premier lot d'autotiles — 24/12/2026

Les fichiers ci-dessous ont été ouverts et inspectés :

| Autotile | Apparence constatée | Classement |
|---|---|---|
| `snow grass.png` | Herbe couverte de neige | Biome enneigé |
| `Snow cave floor.png` / `Snow cave highlight.png` | Sol et transition de grotte glacée | Sous-environnement grotte glacée |
| `Sand.png` | Sol de sable clair | Biome désertique (sol confirmé) |
| `Sand shore.png` | Transition sable/eau | Biome côtier candidat |
| `Sea deep.png` | Eau profonde avec motifs de vagues | Biome aquatique candidat |
| `Seaweed dark.png` / `Seaweed light.png` | Algues sous-marines | Biome aquatique / sous-marin candidat |
| `Underwater dark.png` | Fond sous-marin sombre | Biome aquatique / sous-marin candidat |
| `underwater_seaweed_1.png` | Algues sous-marines | Biome aquatique / sous-marin candidat |
| `GSC_lava_1a.png` | Autotile de lave | Thème volcanique candidat |
| `lava_autotile_by_dormdude.png` | Grande surface de lave animable | Thème volcanique candidat |
| `Flower1.png` / `Flowers1.png` | Petites fleurs roses | Décoration florale polyvalente |
| `Pokemon Autotile Clouds.png` | Nuages stylisés | Thème céleste/nuageux candidat |
| `Beach_tile.png` | Eau peu profonde/transition littorale | Biome côtier candidat |
| `Water rock.png` | Rochers dans l'eau | Berge, rivière ou cascade |
| `Gravel.png` | Sol gravillonné | Terrain rocailleux, montagne/grotte |
| `grass.png` / `herbes.png` | Herbe dense et touffes de végétation | Végétation générique, non spécifique à la jungle |

### Biomes et thèmes supplémentaires confirmés par les images

Le lot d'autotiles confirme des ressources pour plusieurs environnements non retenus dans la liste actuelle :
- aquatique / sous-marin : mer profonde, algues, fonds sous-marins ;
- côtier / plage : transitions sable-eau et rivage ;
- volcanique / lave ;
- céleste / nuageux ;
- souterrain / grotte glacée.

Le thème cristallin a déjà été confirmé dans le lot précédent par `crystalsbig.png` et `crystalslittle.png`.

### Limites
Ce lot est un échantillon ciblé de l'arborescence Autotiles (213 entrées visibles dans le sous-arbre GitHub à cette date). Il ne constitue pas encore une validation complète des 195 entrées de l'index Re:Union DX : les différences de comptage doivent être réconciliées avant de déclarer l'audit exhaustif. Les autotiles floraux et herbeux sont génériques et ne prouvent pas un biome jungle.


## Inspection visuelle des grands tilesets — lot complémentaire

### Biome enneigé
- `snowtileset.png` : planche de décor enneigé avec arbres couverts de neige, éléments de glace, bâtiments et clôtures. Candidat confirmé.
- `Crystal - ice path.png` : sol gelé et formations de glace/cristal. Confirmé pour une zone glacée/cristalline.
- `ExteriorInvierno.png` à `ExteriorInvierno4.png` (Pokémon Z) : quatre grands tilesets extérieurs de famille hivernale. Leur nom et leur planche globale confirment le thème saisonnier ; le relevé détaillé des éléments individuels reste à poursuivre à une échelle lisible.

### Biome automnal
- `ExteriorOtono.png`, `ExteriorOtono2.png`, `ExteriorOtono3.png` (Pokémon Z) : trois grands tilesets extérieurs de famille automnale. Ils sont conservés comme références principales du biome ; l'inventaire précis de chaque arbre, sol et objet décoratif reste à faire.

### Biome désertique / thème antique
- `Pokemon-Tilesets-Egypt001.png` : inspection visuelle confirmant des éléments de pierre et d'architecture antique, des statues et des palmiers. Candidat pour une zone désertique/antique, mais pas un désert naturel complet.
- `Pokemon-Tilesets-Egypt001 (1).png` : variante à comparer pour déterminer les différences et éventuels doublons.
- `Sand.png` : sable clair confirmé par l'inspection précédente.

### Forêt sombre / hantée
- `haunted_woods_by_ekat99_deof84x-fullview2.png` : forêt dense, champignons, arbres verts et bleutés, eau, éléments de ruines et constructions. Classée comme forêt hantée/sombre ; **pas comme biome automnal** sans éléments saisonniers orange/rouges/bruns confirmés.

### Corrections de classement
- `Arene_roche.png` montre une arène de combat rocheuse aménagée (sols, gradins/structures et rochers), pas un tileset de montagne extérieure. Elle est retirée des candidats de montagne naturelle et doit être classée avec les arènes/décors de combat.
- `magma_cave.png` montre dans l'image inspectée des éléments d'intérieur technologique/futuriste et des motifs de sol sombres/rouges ; ce n'est pas un environnement de lave naturel confirmé malgré son nom. Ne pas le classer comme biome volcanique sur son nom seul.
- Le biome montagneux reste incomplet : rochers et gravier sont disponibles, mais aucun ensemble complet de falaises, pentes, sommets et sentiers de montagne extérieure n'a encore été confirmé.

### Limites de l'inspection des grands spritesheets
Les planches Pokémon Z hivernales et automnales dépassent le million d'octets et regroupent de nombreux éléments sur une grande surface. Le thème global est identifiable, mais chaque élément décoratif doit être isolé et examiné avant d'être catalogué individuellement. Ne pas prétendre que toutes les ressources de ces planches ont été classées une à une.


## Inspection visuelle de candidats grottes, jungle et extérieurs — lot suivant

### Ressources de grotte : corrections après inspection
- `Pokemon-Tilesets-Meteor Cave a.png` : roche/météorite, petit élément rocheux et structures en bois/métal ; candidat de zone rocheuse ou site d'impact, mais pas un tileset complet de grotte.
- `aqua_cave.png`, `flare_cave.png`, `helio_cave.png` : malgré leurs noms, les planches inspectées présentent une même base d'intérieur technologique (panneaux, portes, machines/éléments industriels), avec des palettes bleu/violet, orange et jaune. Elles ne représentent pas des grottes naturelles aquatiques, de feu ou solaires.
- `magma_cave.png` : même famille de décor intérieur technologique, palette rouge sombre ; pas de lave naturelle confirmée.
Ces quatre variantes doivent être classées comme intérieurs technologiques/thématiques, et non comme biomes ou grottes naturelles.

### Candidats de végétation / jungle
- `Unys.png` : planche très composite comprenant fleurs, végétation, rochers, mobilier urbain et plusieurs bâtiments. Elle contient des éléments naturels génériques, mais aucune jungle tropicale spécifique n'est confirmée.
- `Outside.png` : grande planche composite de décors extérieurs, avec végétation et éléments de ville/constructions. Elle est polyvalente et ne constitue pas une preuve de biome jungle.
Les deux restent des sources à dépouiller élément par élément, sans les attribuer intégralement à un seul biome.

### Thèmes supplémentaires
- Le thème technologique / installations intérieures devient une catégorie distincte de l'inventaire des environnements.
- Les ressources de météorite/impact peuvent constituer un thème spécial rocheux/astral, à distinguer de la montagne et des grottes naturelles.

### Conséquence
Les noms de fichiers tels que `aqua_cave`, `flare_cave`, `helio_cave` et `magma_cave` ne sont pas fiables pour déduire leur contenu. Les classements précédents fondés uniquement sur ces noms sont remplacés par les résultats de l'inspection visuelle ci-dessus.


## Contrôle complémentaire des autotiles Re:Union DX

Comparaison exacte des noms de fichiers du dossier GitHub `assets/reunion-dx/library/Graphics/Autotiles/` avec les entrées `Graphics/Autotiles/` du fichier `REUNION_DX_IMPORT_INDEX.csv` :

- Dossier source actuel : **213 fichiers**.
- Index CSV initial : **195 entrées**.
- Entrées CSV absentes du dossier source : **0**.
- Fichiers présents dans le dossier source mais absents de l'index CSV : **18**.
- Total réconcilié : **195 + 18 = 213 fichiers**.

Les 18 fichiers complémentaires sont tracés dans `bibliotheque/04_TILESETS/REUNION_DX_AUTOTILES_COMPLEMENT_18_FICHIERS.csv`, avec leur taille, leur chemin et leur Git blob SHA. Le Git blob SHA est un identifiant Git, pas un SHA-256 de contenu. Ces 18 fichiers n'ont donc pas été déclarés comme ayant un SHA-256 vérifié.

Les 18 fichiers se répartissent visiblement par nom en :
- 14 ressources mer/océan GSC (variantes jour/nuit, rochers, supports de pont et cascade nocturne) ;
- 1 eau de Sootopolis ;
- 3 sols animés d'équipes (Flare, Plasma et Anime).

**Conclusion :** l'écart 195/213 est expliqué intégralement. L'index initial ne contenait pas 18 fichiers pourtant présents dans la bibliothèque source. Aucun fichier obsolète n'a été détecté dans les 195 entrées existantes. La collection Autotiles source compte bien 213 fichiers au moment de ce contrôle.

## Contrôle visuel des familles de grottes

La famille `grottes_1.png` à `grottes_7.png` a été inspectée visuellement :
- `grottes_1` : grotte rocheuse générique, avec eau souterraine, entrée, rochers, échelles/passerelles, panneaux, toiles et cristaux.
- `grottes_2` : variante glacée bleue.
- `grottes_3` : variante violette/rosée.
- `grottes_4` : variante terre/brun.
- `grottes_5` : variante sombre/organique.
- `grottes_6` : variante ocre/jaune et verdâtre.
- `grottes_7` : planche composite reprenant des éléments des autres planches, avec grandes zones de fond/dégradés ; ne pas la compter comme une collection totalement indépendante.

La catégorie documentaire `environnements/grottes/` a été créée comme réserve transversale. Elle n'ajoute pas un nouveau biome au jeu. Les cavernes peuvent être rattachées ultérieurement à la montagne, au désert, à la neige ou à d'autres régions selon les besoins du scénario.

## Catégories de réserve consolidées

En plus des cinq biomes retenus, l'audit recense désormais explicitement :
- aquatique / sous-marin ;
- côtier / plage ;
- marais ;
- tempéré / forêt générique ;
- grottes / cavernes (transversal) ;
- volcanique / lave (ressources autotiles à distinguer des faux positifs de noms de tilesets) ;
- forêt sombre / hantée ;
- cristallin / météoritique ;
- céleste / nuages et structures aériennes ;
- technologique / intérieurs et installations.

Ces thèmes sont des catégories de bibliothèque et des possibilités futures, pas des décisions d'ajout au jeu. Leur intégration attendra la décision de conception et le scénario.


## Inspection complémentaire des décorations végétales

Le dossier source `assets/reunion-dx/library/Graphics/Characters/` contient **4 230 fichiers** dans l'arborescence actuelle. Un filtrage lexical repère des candidats, mais inclut aussi des personnages et sprites Pokémon : les mots-clés ne suffisent donc pas à classer une ressource comme décoration.

Inspection visuelle complémentaire :
- `Object tree 1.png` : petites formes feuillues vertes / végétation basse générique. Pas de preuve suffisante pour le classer jungle.
- `Object tree 2.png` : petits conifères verts. Candidat montagne/tempéré ; aucune neige visible.
- `Water-Tree.png`, `Water-Tree_transparent.png`, `Water-Tree (1).png` : arbre/îlot entouré d'eau, à classer aquatique/littoral. Les trois fichiers ont des tailles et Git blob SHA distincts ; ils ne sont pas des doublons binaires identiques.
- Les 135 fichiers `berrytree*` sont des plantes à baies/cultures et états de croissance, pas 135 grands arbres. Ils restent dans la végétation cultivable polyvalente.
- Les états `berrytreedamp.png`, `berrytreedry.png`, `berrytreeplanted.png` et `berrytreewet.png` ont été vus : états de sol/plante, pas des décorations de biome.

### Bilan actualisé des cinq biomes pour les arbres
- **Neige :** pas d'arbre enneigé confirmé dans ce lot.
- **Montagne :** conifères verts disponibles, mais génériques.
- **Automnal :** aucun feuillage automnal confirmé parmi ces objets individuels ; les grandes planches `ExteriorOtono` restent les sources principales.
- **Jungle :** pas d'arbre tropical distinct confirmé dans ce lot.
- **Désert :** pas de cactus ou végétation xérophyte confirmé dans ce lot.

Les trois variantes Water-Tree sont référencées dans la réserve aquatique/côtière, sans les déplacer physiquement.

## Limite méthodologique
Le dépouillement des 4 230 fichiers Characters ne peut pas se faire par mots-clés seuls : la grande majorité des correspondances sont des Pokémon, personnages ou sprites d'animation. La sélection doit rester visuelle et limitée aux objets de décor identifiés. Aucun sprite Pokémon ou personnage n'est classé comme végétation sur la seule base de son nom.


## Inspection visuelle complémentaire des autotiles spéciaux

### Égypte / architecture antique
- `PokemonEgyptAutoTile-1.png` : bordure/sol architectural avec centre turquoise.
- `PokemonEgyptAutoTile-2.png` : surface de pierre pavée.
- `PokemonEgyptAutoTile-3.png` : surface claire encadrée, de type sol/dallage.
Ces autotiles confirment un thème de dallage/architecture antique, pas un désert naturel à eux seuls. Ils peuvent accompagner le tileset Egypt, mais ne valident pas dunes ou végétation désertique.

### Volcanique / lave
- `GSC_lava_1a.png` : petit autotile animé lié à la lave, à classer volcanique.
- `lava_autotile_by_dormdude.png` : grande surface de lave rouge animée, volcanique confirmé.
Le thème volcanique est donc réellement présent dans les autotiles, même si les planches nommées `magma_cave.png` et `flare_cave.png` inspectées précédemment sont des intérieurs technologiques et non des grottes de lave.

### Cristallin / parc spécial
- `Crystal_park_water.png` : eau violette/bleutée stylisée, thème de parc cristallin ou zone spéciale.
- `Crystal_tree_flowing_day_A.png` : texture de végétation verte animée, associée à la famille Crystal Park ; ne pas assimiler automatiquement à une jungle.
- `PokemonAutoTileMeteorWater.png` : eau bleue étoilée/irisée avec bordures rocheuses, thème météoritique ou surnaturel, distinct d'un plan d'eau naturel standard.

### Céleste / nuages
- `Pokemon Autotile Clouds.png` : couches de nuages stylisées.
- `PokemonTowerAutoTileClouds.png` : nuage blanc/bleu compact, adapté à un décor aérien ou de tour céleste.
Ces ressources renforcent la catégorie céleste/aérienne déjà recensée.

## Mise à jour des conclusions
- Le désert reste surtout soutenu par le sable et les éléments antiques ; aucun cactus/dune complet confirmé dans ce lot.
- Le volcanique est confirmé par des autotiles de lave dédiés.
- Les thèmes cristallin/météoritique et céleste ont plusieurs ressources concrètes, mais restent des environnements spéciaux en réserve, pas des biomes actuels.


## Lot complémentaire : objets overworld DS et décoration florale

Des ressources issues des packs overworld DS ont été ouvertes et examinées :
- `gen4-purplezaffre/.../DistortionWorld_Tree.png` : arbre sombre/surnaturel lié au Monde Distorsion, catégorie décor spécial.
- `gen4-purplezaffre/.../SeaRock.png` : rochers dans l'eau, thème aquatique/côtier.
- `gen4-purplezaffre/.../Flowers1.png` : petites fleurs bleues.
- `gen4-purplezaffre/.../Flowers6.png` : petites fleurs roses.
- `gen4-vanillasunshine/Object tree 1.png` : petit arbre vert générique.
- `gen4-vanillasunshine/Object rock.png` : rochers brun-gris génériques.

Ces ressources sont des décorations de carte utilisables comme éléments isolés. Les fleurs bleues/roses ne suffisent pas à confirmer un biome automnal ou jungle ; les arbres génériques ne sont pas affectés à un biome sans contexte de tileset. Les rochers dans l'eau restent dans la réserve aquatique/côtière.

### Conclusion du lot
Aucun cactus, palmier, fougère, liane, arbre enneigé ou feuillage automnal spécifique n'a été confirmé dans ces objets individuels. Les besoins de recherche restent ouverts. La documentation ne transforme pas ces objets génériques en ressources de biome spécifiques.

### Complément floral : sept palettes + bouquet HGSS
Les planches florales du pack overworld Gen 4 ont été inspectées une par une :
- `Flowers1.png` : bleu ;
- `Flowers2.png` : mauve pâle ;
- `Flowers3.png` : rose/saumon ;
- `Flowers4.png` : jaune ;
- `Flowers5.png` : violet ;
- `Flowers6.png` : rose vif ;
- `Flowers7.png` : petites touffes orange/jaune ;
- `FlowersHGSS.png` : bouquet multicolore plus grand.

Elles enrichissent le stock de décoration florale générique. Les palettes ne permettent pas de conclure à un biome automnal ou jungle ; elles restent polyvalentes jusqu'à une affectation par carte.

## Nouveau lot : glace, neige et végétation overworld DS

Inspection visuelle de ressources du pack HGSS/Gen 4 :
- `All Official Overworlds/Object_Ice1.png` et `Object_Ice2.png` : blocs de glace bleus, plusieurs frames/états ; classés décor interactif/obstacle glacé.
- `All Official Overworlds/Object_Snowball.png` : boule de neige avec états successifs ; objet de décor ou interaction.
- `Animations & Others/Snow1.png`, `Snow2.png`, `Snow3.png` : trois effets de particules de neige, à classer comme ambiance/météo.
- `Animations & Others/Grass1.png`, `Grass2.png`, `Grass3.png` : touffes d'herbe haute, avec fleurs intégrées dans Grass3.
- `Grass4.png` : petites pousses/herbes basses.
- `Grass5.png` : grande touffe d'herbe.
- `Grass6.png` : petit élément végétal isolé/animé.

Les herbes sont génériques et polyvalentes, pas une preuve de jungle. Les blocs de glace et boules de neige peuvent servir au biome enneigé ou à des grottes gelées ; les particules de neige sont des effets d'ambiance, pas des décorations fixes.

### Limites inchangées
Ce lot n'apporte toujours pas de cactus, de palmiers confirmés comme décor désertique naturel, de fougères/lianes tropicales ni d'arbres à feuillage automnal. Les ressources `Pokemon_Deerling_Autumn.png` et les autres sprites de Pokémon contenant des mots saisonniers restent des sprites Pokémon, pas des objets décoratifs.


## Extension de l'audit : familles saisonnières et environnements spéciaux de Pokémon Z

Le dossier `assets/pokemon-z/world/Tilesets/` contient **49 planches**. La liste complète des familles de noms fait apparaître plusieurs environnements non retenus dans les cinq biomes actuels.

### Familles saisonnières supplémentaires
- **Printemps** : `ExteriorPrimavera.png`, `ExteriorPrimavera2.png`, `ExteriorPrimavera3.png`, `ExteriorPrimavera4.png`, `ExteriorPrimavera5.png`. La première planche a été ouverte : grande planche extérieure composite, avec bâtiments, végétation et éléments de décor. Le nom indique une famille de saison printanière ; les cinq variantes ne sont pas encore dépouillées individuellement.
- **Été** : `ExteriorVerano.png`, `ExteriorVerano2.png`, `ExteriorVerano3.png`. `ExteriorVerano.png` a été ouverte : planche extérieure composite avec constructions, végétation et objets de ville. Famille estivale identifiée, inventaire élément par élément à poursuivre.
- **Hiver** : `ExteriorInvierno.png` à `ExteriorInvierno4.png`, déjà répertoriés comme famille hivernale.
- **Automne** : `ExteriorOtono.png` à `ExteriorOtono3.png`, déjà répertoriés comme famille automnale.

Printemps et été deviennent des **thèmes saisonniers de réserve**. Ce ne sont pas de nouveaux biomes confirmés pour le jeu.

### Environnements sous-marins
- `Submarino.png` a été ouvert : la planche contient des fonds/eaux turquoise, des parois rocheuses sous-marines, des algues/plantes aquatiques, des coraux et des éléments de structures anciennes. Catégorie sous-marine confirmée, distincte d'une simple plage ou côte.
- Les autotiles de mer, algues et fonds sous-marins identifiés précédemment complètent cette réserve.

### Familles spéciales et non classées
- `ExteriorRaro1.png`, `ExteriorRaro2.png`, `ExteriorRaro3.png` : famille « extérieur rare » selon les noms. La première planche a été ouverte ; elle est composite et rassemble de nombreux éléments, mais son rôle exact et ses sous-thèmes ne sont pas encore assez établis. À conserver comme réserve spéciale/non classée plutôt que lui inventer un biome.
- `ExteriorExtranjero.png`, `ExteriorFinal1/2/3` et leurs variantes, `ExteriorEpilogo.png`, `ArmaDefinitiva.png` et ses variantes : familles d'extérieurs ou de zones spéciales identifiées dans le nommage. Elles demandent un audit visuel propre avant d'être assimilées à un biome naturel.
- `Cueva1.png` à `Cueva4.png` : famille de grottes supplémentaire dans Pokémon Z ; non encore inspectée dans ce lot.
- `Intro.png`, `Prueba.png`, `InteriorZ*` : ressources de séquences, tests ou intérieurs ; ne pas compter comme biomes extérieurs sans examen.

### État du relevé Pokémon Z
Les 49 fichiers sont recensés par nom dans le dépôt, mais seules certaines planches ont été inspectées visuellement jusqu'ici. Les familles printemps, été, sous-marin et extérieur rare sont maintenant identifiées pour l'audit général ; les variantes restantes doivent encore être inspectées avant d'affecter des objets individuels aux réserves.


## Inspection visuelle : Cueva, ExteriorRaro, ExteriorFinal et Epilogo

### Grottes Pokémon Z
Les quatre planches `Cueva1.png` à `Cueva4.png` ont été inspectées et détaillées dans `environnements/grottes/README.md`.
- Cueva1, Cueva2 et Cueva4 : collections composites de composants de grottes rocheuses, avec sols, parois, structures, entrées et objets de décor.
- Cueva3 : variante davantage bleu-cyan, avec éléments lumineux/cristallins ; candidate de caverne spéciale, à confirmer élément par élément.
Elles complètent les réserves de grottes sans constituer un biome extérieur.

### Extérieurs rares
Les planches `ExteriorRaro2.png` et `ExteriorRaro3.png` ont été ouvertes, en complément de `ExteriorRaro1.png`.
- Les trois sont des planches extérieures composites et très variées, contenant bâtiments, mobilier, végétation, sols et objets.
- Les deuxième et troisième présentent également des éléments isolés et des palettes particulières, mais aucun thème naturel homogène n'est identifiable à partir de la planche entière.
- La famille est conservée comme **réserve d'extérieurs spéciaux / ressources composites à dépouiller**, pas comme un biome.

### Extérieurs finaux
Les planches `ExteriorFinal1.png`, `ExteriorFinal2.png` et `ExteriorFinal3.png` ont été ouvertes.
- Elles rassemblent des ressources d'extérieur : bâtiments, façades, structures, mobilier, sols, végétation et éléments de décor.
- Final2 et Final3 comportent des ensembles de composants supplémentaires et des variantes ; elles semblent liées à une zone ou un ensemble de zones de fin de jeu, mais ne sont pas un biome naturel.
- Ne pas les classer comme montagne, jungle ou désert sans isoler un composant particulier.

### Épilogue
`ExteriorEpilogo.png` a été ouverte. C'est une planche extérieure composite comprenant des bâtiments/structures, objets, végétation et éléments décoratifs, avec quelques composants visuellement dorés/jaunes qui peuvent relever d'une zone scénarisée ou cérémonielle. Le nom et la planche ne suffisent pas à déterminer leur fonction exacte. Réserve d'environnement scénarisé, pas un biome.

### Conclusion de ce lot
- La réserve grottes est enrichie de quatre planches Pokémon Z.
- Les familles ExteriorRaro, ExteriorFinal et ExteriorEpilogo sont documentées comme collections extérieures spéciales/composites.
- Aucun nouveau biome naturel n'est ajouté aux cinq biomes retenus.
- L'affectation finale des objets individuels attendra leur extraction visuelle depuis les planches et les décisions de scénario.


## Inspection des variantes Aux et de la famille ArmaDefinitiva

### Variantes Aux des extérieurs finaux
- `ExteriorFinal1Aux.png` : planche très proche de `ExteriorFinal1.png`, avec composants extérieurs et objets similaires ; à conserver comme variante complémentaire, sans compter comme un nouveau biome.
- `ExteriorFinal3Aux.png` : planche proche de `ExteriorFinal3.png`, avec de nombreuses ressources communes et quelques variations de composants/palettes. À considérer comme variante technique/complémentaire.

Les suffixes Aux signalent des planches auxiliaires ou complémentaires, mais le rôle précis de chaque différence devra être confirmé si les composants sont extraits. Les sources ne doivent pas être fusionnées ni supprimées.

### Famille ArmaDefinitiva
Les planches `ArmaDefinitiva.png` et `ArmaDefinitiva2.png` ont été inspectées.
- Elles contiennent des ensembles de structures et éléments architecturaux/techniques, avec des formes géométriques, panneaux, machines/équipements, barrières et objets de décor.
- Plusieurs éléments évoquent une installation scénarisée ou un complexe spécial ; ce n'est pas un biome naturel.
- Classement provisoire : **installations spéciales / environnement technologique scénarisé**, dans la réserve des thèmes spéciaux.

### Réserve des environnements spéciaux
La catégorie technologique/scénarisée comprend désormais les planches ArmaDefinitiva, les familles ExteriorFinal et les intérieurs techniques déjà repérés. Elles ne sont pas à verser automatiquement dans les cinq biomes naturels retenus.


## Vérification visuelle complémentaire — sous-marin et extérieurs spéciaux

### Sous-marin Pokémon Z
La planche `assets/pokemon-z/world/Tilesets/Submarino.png` a été ouverte. Elle contient des eaux turquoise, des parois rocheuses submergées, des algues/plantes aquatiques, des coraux et des éléments de structures anciennes. Le thème **sous-marin est confirmé visuellement** et reste une réserve distincte du littoral. Son index est `environnements/aquatique/README.md`.

### Familles ExteriorRaro, ExteriorFinal et Epilogo
Les aperçus des planches `ExteriorRaro1.png`, `ExteriorFinal1.png` et `ExteriorEpilogo.png` confirment qu'il s'agit de grandes planches composites de ressources extérieures (bâtiments/structures, mobilier, sols, végétation et objets). Leur contenu ne forme pas un biome naturel homogène. Elles restent classées comme réserves d'extérieurs spéciaux à dépouiller par composants. Les planches Raro2/Raro3 et Final2/Final3/Aux déjà documentées ne doivent pas être comptées comme des biomes supplémentaires.

### Contrôle de cohérence du nombre de fichiers Characters
Les relevés documentaires antérieurs mentionnent deux totaux différents pour `assets/reunion-dx/library/Graphics/Characters/` : 4 234 et 4 230 fichiers. Cet écart de quatre fichiers n'est pas encore expliqué par une comparaison exhaustive des chemins à une même révision Git. En conséquence, **aucun des deux nombres ne doit être présenté comme un total définitif** avant réconciliation. Les comptages ciblés (par exemple les 135 entrées `berrytree*`) restent des résultats de filtre, pas un inventaire visuel exhaustif.

### État de progression et limites
- La planche sous-marine est confirmée visuellement ; la catégorie aquatique reste une réserve non retenue parmi les cinq biomes du jeu.
- Les planches Raro/Final/Epilogo sont confirmées comme composites/scénarisées, pas comme biomes naturels.
- Les cinq biomes retenus restent inchangés : neige, montagne, automnal, jungle, désertique.
- Aucun cactus, palmier désertique, liane/fougère tropicale ou arbre enneigé spécifique n'est ajouté sur la base de ce lot.
- Les fichiers graphiques originaux n'ont pas été déplacés, renommés ou modifiés. Seule la documentation de classement est enrichie.


## Lot complémentaire — végétation Gen 4 et panorama montagneux

### Végétation basse
Les planches `GrassDP1.png` à `GrassDP6.png` du pack overworld Gen 4 ont été ouvertes : elles montrent des touffes d'herbe verte, quelques fleurs et de petites formes végétales. Elles sont classées comme **végétation basse générique**, sans preuve de spécificité tropicale, désertique, automnale ou enneigée. Elles peuvent être référencées dans plusieurs environnements selon la carte et la palette, sans copie du binaire. Index : `vegetation/arbres/README.md`.

### Montagne
`introMountain.png` a été inspecté : panorama pixel-art avec sommet rocheux central, reliefs/forêts lointains, plan d'eau au premier plan et ciel violet. C'est un **panorama montagneux confirmé**, pas un tileset de terrain jouable. Le besoin d'un ensemble extérieur de montagne (falaises, pentes, sentiers, raccords et collisions) reste non couvert.

### Littoral
`Beach1.png` et `Beach2.png` ont été inspectés : deux bandes animées de vagues/plage, l'une bleue et sable clair, l'autre gris-bleutée. Elles sont ajoutées à la réserve côtière, distincte des cinq biomes retenus.

### Recherche ciblée des végétaux manquants
Un nouveau filtre de noms dans l'arborescence actuelle n'a pas révélé de ressource décorative explicite nommée cactus, palmier, fougère, liane/vigne ou arbre enneigé. Les correspondances lexicales trouvées renvoient notamment à des noms de Pokémon, personnages ou animations de cascade : elles ne sont pas des décorations de biome et sont écartées.

Les besoins suivants restent donc ouverts : cactus/végétation xérophyte pour le désert ; palmiers, fougères et lianes pour la jungle ; arbres à feuillage automnal ; arbres enneigés. Cette absence concerne le dépouillement ciblé par noms et les lots inspectés, pas une preuve absolue d'absence dans toute la bibliothèque.

### Contrôle des totaux Characters
L'API GitHub indique que l'arbre récursif global est tronqué. Un comptage filtré de la réponse actuelle renvoie 4 234 chemins sous `Graphics/Characters`, mais cette réponse tronquée ne suffit pas à certifier l'exhaustivité du total. L'ancien total de 4 230 reste en conflit. Les deux chiffres sont donc conservés comme relevés non réconciliés ; aucun total définitif n'est annoncé.


## Autotiles complémentaires — inspection visuelle

### Bordure de glace
`Snow cave ice border.png` a été ouverte : bordure pâle de glace/neige irrégulière. Élément confirmé pour les raccords de grotte glacée/rebord, sans le confondre avec un sol complet.

### Architecture égyptienne
Les trois autotiles `PokemonEgyptAutoTile-1.png` à `PokemonEgyptAutoTile-3.png` ont été inspectés. Ils représentent des éléments architecturaux encadrés, dallages et murs de pierre dans des tons turquoise/brun/beige. Ils relèvent de l'**architecture antique égyptienne**, pas du sable naturel. Ils peuvent être utilisés comme ruines/structures dans une zone désertique, mais ne prouvent pas l'existence d'un tileset désertique complet.

### Forêt cristalline
Les quatre autotiles `Crystal_tree_flowing_day_A/B.png` et `Crystal_tree_flowing_nite_A/B.png` montrent des feuillages lumineux, verts le jour et bleu-gris la nuit. Classement : **forêt magique/cristalline**, thème spécial distinct de la jungle tropicale. Les variantes jour/nuit doivent rester liées dans l'index.

### Recherche des éléments tropicaux
Cette vérification ajoute une famille de feuillages spéciaux mais ne confirme toujours aucun palmier de jungle, fougère tropicale, liane ou grande feuille de canopée. La jungle reste incomplète. Les fichiers originaux sont inchangés ; seuls les index documentaires sont enrichis.


## Grandes planches saisonnières — inspection visuelle partielle

### Automnal — `ExteriorOtono.png`
La planche a été ouverte : atlas vertical dense de sprites extérieurs, avec familles d'objets de décor, constructions/mobilier et végétation. Elle reste une source composite automnale, mais l'aperçu ne permet pas d'identifier avec certitude chaque arbre à feuillage d'automne ni de compter les objets. `ExteriorOtono2.png` et `ExteriorOtono3.png` restent à inspecter individuellement.

### Hivernal — `ExteriorInvierno.png` et `ExteriorInvierno2.png`
Les deux planches ont été ouvertes : atlas verticaux denses de sprites d'extérieur, avec objets, constructions/mobilier, décorations, végétation et quelques éléments visuellement glacés/colorés. La taille d'aperçu ne permet pas de confirmer les espèces d'arbres, buissons ou rochers, ni l'identité/différence exacte des sprites entre planches. `ExteriorInvierno3.png` et `ExteriorInvierno4.png` restent à inspecter individuellement.

**Limite importante :** ces inspections confirment la nature composite des planches et leur famille saisonnière, pas un inventaire détaillé de chaque décoration. Aucun décompte d'arbres automnaux ou enneigés n'est donc ajouté à ce stade. Les originaux restent dans leurs chemins source.


## Fin du premier passage visuel — familles Otono et Invierno

### Automnal
Les planches `ExteriorOtono2.png` et `ExteriorOtono3.png` ont été ouvertes. Avec `ExteriorOtono.png`, les trois sources de la famille Otono ont donc été inspectées. Elles sont des atlas composites d'extérieur : constructions/mobilier, objets, décorations et végétation, avec des variantes de palette et de décor. Certaines formes végétales ont des tons plus chauds, mais l'aperçu ne permet pas d'identifier sûrement chaque arbre automnal ni de compter les sprites. L'extraction par zones reste nécessaire.

### Hivernal
Les planches `ExteriorInvierno3.png` et `ExteriorInvierno4.png` ont été ouvertes. Avec `ExteriorInvierno.png` et `ExteriorInvierno2.png`, les quatre sources de la famille Invierno ont maintenant toutes été inspectées au premier passage. Elles sont des atlas composites de constructions/mobilier, objets, décorations et végétation. Plusieurs familles d'éléments semblent proches d'une planche à l'autre, mais aucun doublon binaire/visuel exact n'est affirmé. L'identification de chaque arbre, buisson ou objet enneigé nécessite des vues agrandies.

### Bilan de cette étape
- 3/3 planches Otono ouvertes.
- 4/4 planches Invierno ouvertes.
- Premier passage visuel terminé pour ces deux familles, mais pas encore inventaire sprite par sprite.
- Aucun décompte d'arbres automnaux ou enneigés, aucune déduplication et aucune extraction individuelle ne sont revendiqués.
- Les originaux restent inchangés dans `assets/pokemon-z/world/Tilesets/` ; seuls les index documentaires ont été enrichis.

**Étape suivante :** procéder à une extraction/lecture agrandie par zones des planches saisonnières, puis comparer les variantes avant de créer des références d'objets individuels. Ensuite reprendre les planches des biomes montagne, jungle et désert pour chercher les éléments spécifiques manquants.


## Vérification visuelle — grottes Pokémon Z Cueva1 à Cueva4

Les quatre fichiers `assets/pokemon-z/world/Tilesets/Cueva1.png` à `Cueva4.png` ont été ouverts individuellement dans ce passage. Ils confirment des planches composites de composants souterrains : sols et bordures, parois rocheuses, éléments de structure, petits objets et variantes de palettes. Cueva1/Cueva2/Cueva4 sont des ressources de grotte rocheuse générique ; Cueva3 se distingue par ses tons bleu-cyan et ses composants lumineux, ce qui en fait une candidate de caverne spéciale/cristalline. L'aperçu ne permet pas de confirmer une grotte sous-marine complète ni d'identifier chaque sprite isolé.

**Classement :** conserver les quatre planches dans `environnements/grottes/`, avec Cueva3 en sous-catégorie spéciale à examiner. Elles ne sont pas ajoutées aux cinq biomes extérieurs et ne constituent pas quatre biomes distincts. Le dépouillement par composants reste à faire ; aucune extraction ni modification des originaux n'a été effectuée.


## Réinspection de grandes planches — désert, montagne et forêt sombre

### Désert/antique — Egypt001
`Pokemon-Tilesets-Egypt001.png` a été ouvert en grand. On y voit plusieurs palmiers (sprites individuels et groupe), des rochers/reliefs bruns, des murs et structures de pierre sableuse, une façade avec auvent rouge et du mobilier/statue antique. Cela confirme des **palmiers et composants désertiques/antiques** dans la bibliothèque. Ils peuvent servir à un secteur désertique ou une oasis construite, mais ne prouvent pas une jungle tropicale ni un désert complet avec dunes. `Sand.png` demeure la ressource de sol sableux confirmée. La variante `Egypt001 (1)` n'a pas été comparée pixel par pixel.

### Montagne enneigée — Route 216
`assets/reunion-dx/library/Graphics/Tilesets/Route 216.png` a été inspecté. La planche contient plusieurs panoramas gris/blancs de sommets enneigés et de conifères en silhouette, plus des composants de route/hiver. Classement : **arrière-plans de montagne enneigée** et silhouettes de conifères, non des arbres individuels plaçables ni un tileset de relief jouable. Le manque de falaises/pentes/sentiers jouables demeure.

### Forêt sombre — Haunted Woods
`haunted_woods_by_ekat99_deof84x-fullview2.png` montre une forêt dense vert sombre/bleu-vert, des conifères, champignons rouges, troncs/rochers et structures de pierre/maisons. Classement : **forêt sombre/hantée**, thème de réserve distinct de la jungle tropicale. Aucun palmier de jungle, liane ou grande feuille tropicale n'est confirmé par cette planche.

### Hoenn tiles — limite d'identification
`hoenn_tiles.png` a été ouvert, mais son aperçu global est une planche composite très dense. Sans agrandissement par zones, les petits composants ne peuvent pas être classés sûrement comme jungle, montagne ou décor urbain. Il reste candidat à un dépouillement ciblé ; aucune attribution biome spécifique n'est ajoutée.

### Bilan
- Palmiers confirmés dans la planche Egypt001, à classer côté désert/antique ou oasis construite.
- Panoramas de montagne enneigée et silhouettes de conifères confirmés dans Route 216.
- Forêt hantée confirmée comme thème de réserve distinct.
- La jungle tropicale reste incomplète ; la montagne extérieure jouable reste incomplète.
- Les fichiers sources sont conservés à leur emplacement d'origine, sans déplacement ni modification.


## Planches composites Hoenn / Génération III — premier passage

Quatre atlas ont été ouverts : `hoenn_tiles.png`, `hoenn_2.png`, `hoenn inner.png` et `GEN III TILESET.png` (dans `assets/reunion-dx/library/Graphics/Tilesets/`). Ce sont des planches verticales très denses. À l'échelle globale, on distingue des groupes de sols/bordures, éléments d'eau, végétation, bâtiments et décors intérieurs/extérieurs. L'échelle d'aperçu ne permet pas d'identifier sûrement des palmiers, fougères, lianes, grandes feuilles ou arbres de canopée ; aucune de ces formes n'est donc confirmée par ce passage.

**Classement provisoire :** quatre atlas composites Hoenn polyvalents, à dépouiller par zones agrandies. Ils ne sont pas automatiquement classés comme jungle et ne constituent pas quatre biomes. Le statut de jungle tropicale complète reste « non confirmé » tant que des composants tropicaux spécifiques ne sont pas identifiés.

Aucun fichier source n'a été déplacé ou modifié. Les index restent des références documentaires.


## Planches Unys et extérieurs génériques — premier passage

Les planches `Unys.png`, `Outside.png`, `Custom Outside tileset.png` et `Custom_Outside_tileset.png` ont été ouvertes.

- **Unys.png :** sols, bordures, fleurs/buissons, rochers, clôtures, mobilier, bâtiments et arbres à feuillage arrondi. Végétation générique/tempérée ; aucune canopée tropicale, grande feuille ou liane clairement identifiable à l'échelle globale.
- **Outside.png :** planche surtout composée de façades, bâtiments, mobilier urbain et éléments extérieurs, avec quelques composants végétaux. Classement polyvalent/urbain.
- **Custom Outside tileset / Custom_Outside_tileset :** deux planches de contenu extérieur, bâtiments, sols, mobilier et décor. Leur forte proximité visuelle ne suffit pas à les déclarer identiques ; comparaison binaire et visuelle précise non réalisée.

Ces quatre planches ne confirment pas une jungle tropicale. Les composants végétaux d'Unys restent candidats à la catégorie végétation générique/tempérée. Les planches restent des références vers les originaux, sans déplacement ni modification.


## Planches d'objets Gen 5 inspectées — Overworld BW/B2W2

Dans `assets/characters/overworld/ds/source-packs/gen5-purplezaffre/Ultimate Gen 5 Overworlds Pack/`, les planches suivantes ont été ouvertes :

- `Object_Various.png` : planche composite de petits objets de sol/ressources, panneaux, plante en pot/jardinière, cônes et statues/objets. La plante en pot est une décoration générique ; les autres sont des objets de carte ou éléments interactifs.
- `Object_Spiderweb.png` : toiles d'araignée et amas de poussière/rochers en plusieurs états. Classement : grotte, ruine ou lieu abandonné.
- `Object_Cut.png` : arbre en plusieurs états, obstacle végétal à couper/retirer, pas un arbre de décor spécialisé.
- `Object_Boulder_Unused.png` : rocher rond en plusieurs états, obstacle générique marqué `Unused` dans son nom source ; réserve, pas décor actif confirmé.
- `Pokemon_Deerling_Autumn.png` et `Pokemon_Deerling_Winter.png` : sprites overworld du Pokémon Cerfrousse/Deerling dans ses formes saisonnières. Ce sont des Pokémon vivants, pas des décorations de biome. Ils sont exclus des inventaires d'objets décoratifs.

### Résultat pour les cinq biomes
Ce lot ajoute une plante en pot polyvalente, un obstacle arbre, un rocher générique et des éléments de grotte/lieu abandonné. Il ne confirme toujours pas de cactus, liane, fougère tropicale, grande feuille de canopée ou arbre automnal/enneigé individuel. La végétation tropicale et les arbres saisonniers décoratifs restent à rechercher.

Les images sources sont référencées uniquement ; aucun fichier n'a été déplacé ou modifié.


## Planches d'objets HGSS/DP complémentaires — inspection visuelle

Dans `assets/characters/overworld/ds/source-packs/gen4-purplezaffre/Ultimate Gen 4 Overworlds Pack/All Official Overworlds/`, les fichiers suivants ont été ouverts :

- `Object_Various2.png` : statues en plusieurs variantes, barrières, portail/objet lumineux et petits éléments divers. Principalement décor construit et objets interactifs.
- `Object_Various3.png` : drapeau et coffre/boîte ; décor construit ou interaction.
- `Object_Statue.png` : statue monumentale répétée en plusieurs états/directions ; ruine ou site construit.
- `Object_RockSmash.png` et `Object_RockSmash_Beta.png` : petits rochers destructibles, obstacles de gameplay et non rochers décoratifs fixes.
- `Object_Cut_Beta.png` : arbre vert compact en plusieurs états, obstacle de coupe (version beta).
- `Object_Ice1.png` et `Object_Ice2.png` : blocs de glace bleutés, éléments de décor/obstacle adaptés aux environnements enneigés ou grottes glacées.
- `Object_Snowball.png` : boules de neige en plusieurs états, objet hivernal/interactif.

Dans `Animations & Others/DistortionWorld_Tree.png`, une forme végétale sombre et déformée est visible avec des éléments graphiques associés. Elle est classée comme décor surnaturel du Monde Distorsion, pas comme arbre naturel de biome.

### Impact sur les cinq biomes
Le lot confirme des éléments hivernaux (blocs de glace et boules de neige) mais toujours aucun arbre enneigé individuel. Les arbres observés dans les planches `Object_Cut*` sont des obstacles de coupe, pas des arbres de décor. Aucune nouvelle fougère/liane tropicale, cactus ou arbre automnal n'est confirmé. Les statues, drapeaux, coffres et barrières restent dans la catégorie décor construit/interactif ; les rochers destructibles restent dans la catégorie obstacles.

Aucun fichier source n'a été déplacé ni modifié.


## Vérification complémentaire des objets individuels — Re:Union DX Characters

Inspection visuelle directe de six fichiers du dossier `assets/reunion-dx/library/Graphics/Characters/` :
- `Object tree 1.png` : arbre feuillu vert générique et petites variantes végétales ; pas de marqueur tropical/automnal.
- `Object tree 2.png` : conifères verts sans neige visible ; candidat montagne/tempéré, pas arbre enneigé confirmé.
- `Object rock.png` et `Object boulder.png` : rochers et blocs génériques, utilisables montagne/grotte mais ne démontrent pas de falaises.
- `Water-Tree (1).png` : arbre/îlot entouré d'eau, réserve aquatique/côtière.
- `Object raid den.png` : cercle de pierres et colonnes d'énergie ; objet spécial d'antre, non décor naturel.

Le filtrage des 996 fichiers directement listés dans ce dossier par noms indicatifs n'a pas révélé d'autres noms évidents de cactus, palmier, fougère, liane, feuillage d'automne ou arbre enneigé. Cette recherche par nom n'est pas une preuve d'absence : les ressources peuvent être nommées autrement ou rangées dans des sous-dossiers.

**Comptage à ne pas confondre :** 996 fichiers sont directement listés à la racine de `Graphics/Characters/`. Les anciens totaux récursifs 4 230/4 234 ne sont pas réconciliés avec cette portée et restent non validés. Aucun total récursif global n'est revendiqué ici.

Les détails visuels sont consignés dans `objets_decoratifs/README.md`. Aucun fichier source n'a été déplacé ni modifié.


## Confirmation visuelle d'arbres enneigés — tileset dédié

La planche `assets/reunion-dx/library/Graphics/Tilesets/snowtileset.png` a été ouverte en grand. Elle montre plusieurs arbres dont les cimes sont visiblement couvertes de neige, ainsi que des rochers/reliefs enneigés, des sols glacés et des éléments de construction hivernale. C'est une preuve visuelle directe de **décorations d'arbres enneigés individuelles** dans la bibliothèque. Le fichier rejoint donc les références candidates du biome Neige, sans être déplacé ni modifié.

### Réinspection des candidats désertiques
La planche `Pokemon-Tilesets-Egypt001.png` a été rouverte : plusieurs palmiers sont confirmés (arbres isolés et groupe), accompagnés de rochers et d'architecture antique. Ils sont classés désertique/antique ou oasis construite. Aucun cactus n'est visible dans cette planche. La jungle tropicale n'est donc pas validée par la seule présence de palmiers égyptiens.


## Inspection complémentaire — jardin végétal aux tons automnaux

La ressource `assets/reunion-dx/library/Graphics/Tilesets/arene_plante.png` a été ouverte en grand. Elle montre un décor de jardin/arène avec haies taillées, arbres arrondis vert olive, sol clair et amas de feuilles jaune-orangé. Elle peut compléter un secteur végétal aux couleurs automnales, mais **ne confirme pas une collection d'arbres automnaux individuels** : la majorité des cimes visibles restent vertes/olive et les tons orangés sont surtout au sol/amas de feuilles.

Les trois planches `ExteriorOtono.png`, `ExteriorOtono2.png` et `ExteriorOtono3.png` ont également été rouvertes individuellement. Elles restent des atlas verticaux composites ; à l'échelle actuellement lisible, elles ne permettent toujours pas une identification fiable de chaque arbre ou un décompte. Aucune extraction sprite par sprite n'est revendiquée.


## Portée générale de l'inventaire — biomes principaux, réserves narratives, côte et océans

Cet audit ne doit pas se limiter aux cinq biomes terrestres principaux prévus sur l'île. Il doit inventorier **tous les thèmes et environnements représentés dans la bibliothèque**, en séparant clairement leur statut :

1. **Biomes principaux de l'île** : Neige, Montagne, Automnal, Jungle et Désertique. Ce sont les cinq environnements terrestres actuellement prévus comme biomes principaux.
2. **Thèmes secondaires / réserves narratives** : tous les autres environnements repérés dans les ressources (par exemple marais, grottes, forêt hantée/sombre, ruines antiques, volcans/lave, environnements cristallins ou magiques, etc.). Ils ne sont pas des biomes principaux de l'île, mais doivent être documentés et conservés comme possibilités de scénario.
3. **Fissures dimensionnelles et zones cachées** : piste narrative envisagée pour accéder à des lieux secrets dont les thèmes et ambiances diffèrent de ceux de l'île principale. Les thèmes secondaires inventoriés pourront alimenter ces zones ; aucune affectation scénaristique définitive n'est décidée à ce stade.
4. **Ville côtière d'Ovare** : prévoir un inventaire spécifique des décors urbains côtiers et de leurs transitions avec le rivage : bâtiments, quais/ports, pontons, plages, sable, palmiers, végétation littorale, rochers côtiers, eaux peu profondes et accès à la mer.
5. **Océans navigables** : la navigation océanique fait partie du jeu. Documenter séparément les eaux profondes et peu profondes, transitions mer/terre, vagues, récifs, rochers marins, îles, algues, fonds sous-marins et éléments de navigation/plages. Les thèmes marins et côtiers ne doivent pas être artificiellement rangés dans l'un des cinq biomes terrestres.

**Règle de classement :** ne jamais supprimer ou ignorer un thème parce qu'il n'est pas prévu sur l'île principale. Le consigner comme réserve potentielle, en indiquant ce qui est réellement présent dans les fichiers et ce qui reste à trouver. Garder des catégories distinctes pour les cinq biomes principaux, les réserves narratives, Ovare/la côte et les océans.


## Ovare, littoral et navigation — premier inventaire vérifié

Le contrôle visuel direct des PNG Re:Union DX confirme plusieurs familles utiles en dehors des cinq biomes terrestres :

- **Plages/rivages :** `Sand shore.png` fournit des variantes de sable clair avec transitions eau/sable ; `Beach_tile.png` et ses variantes fournissent des motifs de petites surfaces d'eau/bordure ; `Beach1.png` et `Beach2.png` du pack Gen 4 sont des bandes animées de vagues.
- **Palmiers :** `Pokemon-Tilesets-Egypt001.png` contient des palmiers isolés et en groupe. Ils sont actuellement documentés comme désertique/antique ou oasis ; ils peuvent être testés pour Ovare, sous réserve de compatibilité artistique avec la ville côtière.
- **Îlots :** `Water-Tree.png` et `Water-Tree_transparent.png` montrent des îlots arborés entourés d'eau ; ils ne représentent pas des palmiers.
- **Océan :** `Sea deep.png`, `Sea.png`, `Sea without shore.png` et les familles `GSC_overworld_sea_*` fournissent des motifs de mer, dont certaines variantes nocturnes. Des autotiles de rochers marins et supports de pont en mer sont aussi présents.
- **Sous-marin :** la planche `Underwater.png`, les fonds sombres, algues et rochers sous-marins sont recensés dans le README aquatique.
- **Courants :** quatre autotiles directionnels (est, nord, sud, ouest) sont présents.
- **Navigation/navire :** `Boat.png` et `Boat2.png` sont des planches composites d'un grand navire avec ponts, passerelles, garde-corps et éléments de cabine. Elles ne constituent pas un port complet ni une preuve de bateau pilotable.

### Points encore absents ou non confirmés pour Ovare et l'océan
Kit cohérent de port/quais de pêche, pontons, petites embarcations pilotables, parasols/chaises/cabanes de plage, récifs coralliens identifiables et ensemble d'îles tropicales à végétation adaptée. Ne pas conclure à leur absence définitive : poursuivre le dépouillement des autres planches et dossiers.

**Règle maintenue :** les ressources côtières et marines constituent des catégories à part entière du jeu. Elles ne sont ni un sixième biome terrestre ni des réserves dimensionnelles par défaut.


## Contrôle complémentaire — port intérieur, pêche et rochers marins

- `Harbour interior.png` (Re:Union DX Tilesets) : planche d'intérieur portuaire/navire avec murs, sol carrelé, rangements, caisses, mobilier et éléments d'embarcation. Candidat pour l'intérieur d'un bâtiment d'Ovare ou d'un navire ; ce n'est pas un quai extérieur complet.
- `Red_Fishing.png` et `bNPCFisher.png` (Re:Union DX Characters) : animation de personnage pêchant et sprite de PNJ pêcheur. Ce sont des ressources de personnages/animation, pas des décorations de carte.
- `GSC_overworld_sea_1.png` : autotile de mer bleue/violette ondulée.
- `GSC_overworld_sea_rocks_1.png` : motif d'autotile de mer avec rochers/affleurements marins.
- `Crystal_park_water_A.png` : eau violette à reflets/cristaux ; classée réserve magique/cristalline, pas mer naturelle.

Le contrôle de nommage des 166 Tilesets Re:Union DX à la racine a aussi repéré `Harbour interior.png`, mais aucun nom évident de dock/quai extérieur, phare, petit bateau pilotable ou récif corallien dans ce dossier. Cette recherche par nom n'est pas une preuve d'absence dans les planches aux noms génériques ou dans les sous-dossiers.


## Découvertes complémentaires — port extérieur d'Ovare et fonds sous-marins

### embarcadere.png — Re:Union DX
Inspection visuelle directe de assets/reunion-dx/library/Graphics/Tilesets/embarcadere.png : segments de quai/ponton, bordures bleues, éléments d'amarrage, pontons en bois, barrières, caisses et équipements de port. La planche contient aussi un petit voilier et un très grand navire à plusieurs ponts en grandes sections. **C'est un candidat direct pour le port extérieur d'Ovare.** Les sprites de navires sont confirmés, mais leur pilotabilité n'est pas établie par la seule image.

### Boat.png et Boat2.png
Planches composites de grand navire/passager : ponts, coursives, rambardes, escaliers, cabines, mobilier et éléments techniques. Elles peuvent compléter l'aménagement des navires. Les aplats rouges/transparents visibles sur Boat2.png sont des zones de planche/découpe, pas des objets de décor.

### Submarino.png — Pokémon Z
Inspection visuelle directe : planche sous-marine riche avec parois et cavités rocheuses, fonds marins, petites formations minérales, végétation sous-marine, coraux colorés et éléments de ruines immergées. **Les coraux et plantes sous-marines sont confirmés visuellement.** Cette ressource rejoint le dossier aquatique, distinct du décor de plage et de l'océan de surface.

### Water_Tiles_1.png, Water_Tiles_2.png, Water_Tiles_3.png
Autotiles d'eau bleue bordée, avec trois variations de teinte de bordure. Candidats pour bassins, criques ou eaux enclavées ; ne pas les considérer automatiquement comme des autotiles d'océan ouvert.

**État actualisé :** le port extérieur d'Ovare dispose maintenant d'une planche candidate explicite (embarcadere.png) et le fonds sous-marin possède une planche riche confirmée (Submarino.png). La navigation pilotable, le raccord exact des quais et les transitions de surface restent des vérifications techniques ultérieures.


## Compléments — quartier côtier urbain et phénomènes marins

### Quartiers urbains pouvant alimenter Ovare
- tileset_ville__route_carmin_sur_mer.png : planche composite de ville avec bâtiments, arbres, clôtures, panneaux, mobilier et éléments côtiers/portuaires ; un voilier et des structures turquoise de type plateforme/ponton sont visibles. Candidat pour le quartier maritime d'Ovare, sans preuve que les éléments forment déjà un port complet.
- tileset_ville_hoenn.png et tileset_ville_hoenn_2.png : planches de ville avec bâtiments, végétation, mobilier, clôtures et infrastructures modernes/techniques. Réserve urbaine polyvalente ; pas des planches exclusivement côtières.

### Autotiles marins supplémentaires
- Plage.png : eau bleu clair avec bordure sable/écume, candidate pour plage et eaux peu profondes.
- GSC_whirlpool.png : tourbillon animé, élément spécial de navigation.
- GSC_cave_sea_1.png : mer de grotte, sous-thème de cavité aquatique et non océan ouvert.

Ces découvertes complètent Ovare (ville côtière) et les phénomènes de navigation. Elles restent distinctes des cinq biomes terrestres principaux.



## Réserve d'environnements secondaires — grottes, volcan, ruines et bases artificielles

Cette section sépare les ressources de scénario et de zones cachées des cinq biomes terrestres principaux de l'île.

### Cavernes naturelles et géologiques
- `Caves.png` : grand atlas composite de parois, sols et formations rocheuses de plusieurs palettes (brun, gris, blanc, bleu, vert), avec éléments glacés. Ressource de réserve pour plusieurs types de cavernes, à dépouiller par zones.
- `hoenncavetiles1.png` et `hoenncavetiles2.png` : grandes planches de cavernes de Hoenn, réserve polyvalente.
- `Pokemon-Tilesets-Meteor Cave a.png` : rochers, amas minéraux et éléments de structure ; candidat de grotte météoritique.

### Volcan et lave
- `lava_autotile_by_dormdude.png` : autotile de lave rouge/orange en fusion, visuellement confirmé.
- `GSC_lava_1a.png` à `GSC_lava_4b.png` : série d'autotiles de lave.
- **Limite actuelle :** la bibliothèque fournit des surfaces de lave, mais le kit complet de volcan (parois volcaniques, roches, cratère, végétation et transitions) n'est pas encore confirmé.

### Ruines et thèmes antiques
- `Ruins interior.png` : intérieur de ruines avec murs de pierre et structures anciennes.
- `PokemonEgyptAutoTile-1.png` à `-3.png` : autotiles d'architecture/dallage antique égyptien déjà identifiés ; à conserver comme réserve de ruines antiques/dimensionnelles, distincte du désert naturel.

### Installations artificielles souterraines
- `magma_cave.png`, `flare_cave.png`, `aqua_cave.png`, `helio_cave.png` : malgré leurs noms, les images inspectées montrent des salles techniques artificielles (panneaux, portes, consoles et murs colorés), pas des grottes naturelles de lave/eau.
- `rocket_cave.png` : base artificielle de la Team Rocket avec portes, consoles, mobilier et équipements.
- `Arene_poison.png` : intérieur d'arène/salle thématique avec statues et mobilier ; ce n'est pas un marais ni un biome toxique naturel.

### Fissures et mondes dimensionnels — premières ressources graphiques
- `assets/pokemon-z/world/Fogs/portal.png` et `wideportal.png` : deux petits effets de portail circulaire rose/magenta sur fond transparent, visuellement confirmés. Ce sont des effets de brume/overlay, pas des portes ou fissures complètes ; ils constituent une piste visuelle pour matérialiser les fissures dimensionnelles.
- `Crystal_tree_flowing_day_A/B.png`, `Crystal_tree_flowing_nite_A/B.png` et la famille `Crystal_park_water*` : réserve de forêt/eau magique cristalline, à documenter comme monde secondaire possible, pas comme jungle ou océan naturel.

Ces ressources secondaires sont conservées dans l'inventaire afin de pouvoir être réutilisées dans le scénario, notamment pour des lieux secrets accessibles par des fissures dimensionnelles.



## Inspection complémentaire — forêts hantées, cristaux et ambiances célestes

### Forêt hantée / forêt sombre
- `assets/reunion-dx/library/Graphics/Tilesets/haunted_woods_by_ekat99_deof84x-fullview2.png` a été réouverte en grand.
- La planche montre une forêt dense aux palettes vert sombre et bleu-gris, des champignons rouges, troncs/souches, rochers, éléments de pierre et bâtiments en bois/pierre.
- Classement confirmé : **forêt hantée/sombre**, thème secondaire autonome. Ne pas la confondre avec la forêt automnale ni avec la jungle tropicale.
- Les carrés rouges quadrillés sont des emplacements transparents/repères de planche, pas des objets de décor.

### Forêt cristalline et eau magique
- `Crystal_tree_flowing_day_A.png` et `Crystal_tree_flowing_nite_A.png` ont été inspectés : feuillage/cimes cristallins verts en version jour et bleu-gris en version nuit.
- Les variantes B de jour/nuit appartiennent à la même famille et restent à inventorier précisément.
- `Crystal_park_water_A.png` et `Crystal_park_water_A_nite.png` : eau violette/bleutée avec reflets lumineux, en versions jour/nuit. Les familles B, C et D sont des variantes supplémentaires.
- Classement : **zone magique/cristalline**, distincte de la jungle, du biome enneigé et de l'océan naturel.

### Ambiances célestes, nuages et effets d'atmosphère
- `Pokemon Autotile Clouds.png` : nuages stylisés clairs, motif répétitif.
- `PokemonTowerAutoTileCloudsWater.png` : grande bande d'autotile combinant nuages clairs et surfaces d'eau bleues ; candidat d'environnement céleste/surnaturel, mais son usage exact en carte reste à vérifier.
- `assets/pokemon-z/world/Fogs/002-Clouds01.png` : groupes de nuages sombres sur fond transparent, effet d'ambiance/overlay et non tileset de sol.
- `assets/pokemon-z/world/Fogs/star.png` : éclat lumineux en forme d'étoile, effet graphique transparent.
- Ces ressources peuvent servir à une zone céleste, un lieu suspendu ou une ambiance surnaturelle, sans confirmer à elles seules un monde complet dans le ciel.

### Désert antique — deuxième variante
- `Pokemon-Tilesets-Egypt001 (1).png` a été inspectée : palmiers isolés et en groupe, formations rocheuses, éléments de pierre et architecture/décor antique. Elle complète la variante `Pokemon-Tilesets-Egypt001.png`; ne pas déclarer les deux fichiers identiques sans comparaison binaire.
- Classement : réserve désertique/antique et oasis construite. La présence de palmiers ne valide pas une jungle tropicale.

### Marais — résultat négatif provisoire
Le filtrage des noms dans les dossiers racine Tilesets, Autotiles et World n'a pas révélé de kit explicitement marécageux. Aucun ensemble cohérent de boue, roseaux, nénuphars et arbres noyés n'a été confirmé dans ce passage. Le dossier `environnements/marais/` reste ouvert comme réserve ; ce résultat ne prouve pas l'absence de ressources cachées dans des planches composites ou sous des noms génériques.


## Nouvelle inspection — bibliothèques environnementales CC0 Analog Studios

Les ressources ci-dessous sont déjà présentes dans `assets/tilesets/environment/candidates/cc0/`. Les fichiers sources et leurs chemins sont conservés ; aucune ressource n'a été déplacée ni modifiée.

### Pack fantasy_ v2.0 — marais, forêt et biomes de transition
- Provenance consultée : `assets/tilesets/environment/candidates/cc0/analog-studios-fantasy-v2/PROVENANCE.md`. Auteur indiqué : Kevin's Mom's House / Analog Studios. Licence annoncée : **CC0 1.0 Universal** ; le crédit est apprécié mais non obligatoire. Grille 16×16 pixels.
- Familles présentes : grotte, désert, forêt, marais, taïga et toundra, plus plusieurs planches de transitions/combinations.
- Marais : `swamp_.png`, `puddle_.png`, `swamp_ [resources].png`, `swamp_ [fencesAndWalls].png`, `swamp_ [fountain].png`, ponts horizontaux/verticaux et animation de pont.
- Inspection visuelle confirmée : terrain/berges, flaques ou eau encaissée, éléments de ressources, murs/clôtures et ponts au-dessus de l'eau. Le détail botanique (roseaux, nénuphars, arbres noyés) reste à contrôler sur des agrandissements ; ne pas prétendre que ces éléments sont déjà confirmés.
- Forêt : `forest_.png`, `forestPath_.png`, ressources, clôtures/murs, fontaine, ponts statiques et animation de pont. Les planches de transition incluent notamment forêt-marais, forêt-désert, taïga-forêt et toundra-forêt.
- Les planches `tundra_`, `taiga_`, `desert_` et `cave_` forment aussi des réserves distinctes. Elles ne constituent pas une décision d'ajout aux cinq biomes principaux.
- Le fichier `readMe_.txt` de l'auteur précise que les tuiles font 16×16, que certaines structures occupent plusieurs tuiles et que les animations de pont sont séparées des ponts statiques.
- Classement : bibliothèque candidate CC0, compatible avec une exploration ultérieure ; intégration visuelle et technique dans le jeu non validée.

### Pack dungeon_ v1.0 — donjons artificiels et pièges
- Provenance consultée : `assets/tilesets/environment/candidates/cc0/analog-studios-dungeon-v1/PROVENANCE.md`. Auteur indiqué : Kevin's Mom's House / Analog Studios. Licence annoncée : **CC0 1.0 Universal**. Grille top-down 16×16 pixels.
- Fichiers présents : `dungeon_.png`, `dungeonDecoration_0.png`, `dungeonDecoration_1.png`, variantes de tapis bleu/vert/rouge, `fire_.png`, `traps_.png`, `waterLavaAcid_.png`, `acid_.png`.
- Inspection visuelle confirmée : murs et sols de donjon en pierre, ouvertures/portes et structures, mobilier et décorations, tapis de plusieurs couleurs, pièges, éléments de feu et variantes de sols/eaux colorées.
- `waterLavaAcid_.png` présente trois variantes de palette (bleu, rouge/orange et vert) ; leur interprétation exacte en eau/lave/acide est cohérente avec le nom du pack, mais les usages de chaque case doivent être vérifiés avant toute intégration. `acid_.png` contient des éléments animés/techniques de petite taille dont la fonction détaillée reste à identifier.
- Classement : réserve de donjons artificiels, temples souterrains, salles de mécanismes ou lieux dimensionnels. Ce pack n'est pas un biome naturel et ne prouve pas l'existence d'un volcan complet.

### Distinction importante
Ces packs sont déjà importés dans la bibliothèque candidate. Leur présence et leur licence sont documentées, mais cela ne signifie pas qu'ils sont retenus pour les cartes finales. Conserver les originaux intacts ; toute conversion ou adaptation future devra être enregistrée dans un fichier distinct.

### Inspection visuelle complémentaire — cave, désert, taïga et toundra CC0

- `cave_/cave_.png` : plusieurs variantes de sols/parois en palettes brune, bleue/grise et orange/rouge, avec bordures et raccords. Les palettes orange/rouge ne suffisent pas à identifier une lave : les classer comme variantes de caverne tant que leur usage n'est pas confirmé.
- `desert_/desert_.png` : sols sableux jaunes et raccords/reliefs ; famille complétée par chemin, ressources, murs/clôtures, fontaine, ponts et `quickSand_.png`.
- `taiga_/taiga_.png` : terrain forestier vert sombre ; famille comprenant chemin, ressources, murs/clôtures, fontaine et ponts.
- `tundra_/tundra_.png`, `ice_.png`, `igloo_.png` : terrain pâle de toundra, bordures glacées et igloos inspectés visuellement ; famille complétée par chemin, ressources, murs/clôtures, fontaine et ponts.
- Transitions présentes : forêt-désert, marais-désert, marais-forêt, marais-taïga, taïga-forêt, toundra-forêt, toundra-taïga, ainsi que deux planches multi-palettes. Elles documentent des raccords possibles, pas la fusion obligatoire des catégories.
- Ces familles appartiennent au pack fantasy_ CC0 1.0 Universal documenté par `PROVENANCE.md`. Elles sont des réserves candidates ; leur intégration visuelle et technique reste à tester.

### Bilan de cette passe CC0
La bibliothèque dispose désormais de familles documentées pour marais, forêt, grotte, désert, taïga et toundra, ainsi que d'un pack de donjon artificiel séparé. Cette découverte complète les réserves documentaires sans modifier les cinq biomes principaux du projet et sans valider automatiquement ces graphismes pour les cartes finales.

### Inspection des ressources, structures et animations — Analog Studios CC0

- Marais : `swamp_ [resources].png` montre de petits objets/ressources et éléments stylisés ; pas de roseaux, nénuphars ou arbres noyés clairement identifiés à cette échelle. `swamp_ [fountain].png` est un bassin/fontaine carré en pierre et eau bleue. `swamp_ [fencesAndWalls].png` contient clôtures, murs et ouvertures.
- Forêt/taïga : `forest_ [resources].png` et `taiga_ [resources].png` présentent des petits objets et variantes de ressources ; espèces végétales précises non identifiées. `forest_ [fountain].png` est une fontaine/bassin construit.
- Toundra : `tundra_ [resources].png` présente de petits éléments de décor/ressources, certains d'apparence rocheuse ou glacée ; `tundra_ [fountain].png` est un bassin construit générique.
- Construction : `forest_ [fencesAndWalls].png` et `tundra_ [fencesAndWalls].png` montrent clôtures, murs, portes et segments architecturaux. Ils peuvent compléter des lieux construits, mais ne sont pas des décors naturels.
- Ponts : planches horizontales/verticales statiques et planches séparées `[bridgeAnimatedTiles]` pour l'eau animée. Exemple contrôlé : `forest_ [bridgeVertical].png` et `forest_ [bridgeAnimatedTiles].png`. Ne pas confondre les frames d'animation avec des éléments de pont indépendants.
- Désert : `desert_ [resources].png` contient de petits objets et éléments végétaux stylisés non identifiés précisément ; `quickSand_.png` est une série de motifs de sable encadrés, candidate au sable mouvant, comportement non testé.
- Donjon : `dungeonDecoration_1.png` montre des arches, ouvertures, portes et grilles de pierre/bois ; `fire_.png` contient de petits éléments de feu en plusieurs frames. Ces éléments renforcent la piste de donjons artificiels et de salles à mécanismes.
- Limite : les planches de ressources sont petites et certaines formes restent ambiguës. Aucun nom d'espèce végétale ni fonction d'objet n'est attribué sans inspection suffisante.

## Réserve de villages et lieux habités — Analog Studios forestVillage_ v2.0

- Source : `assets/tilesets/environment/candidates/cc0/analog-studios-forest-village-v2/`.
- Provenance vérifiée dans `PROVENANCE.md` : Kevin's Mom's House / Analog Studios ; licence CC0 1.0 Universal ; 46 planches PNG importées ; grille 16×16 pixels. Le fichier original `- READ ME -.txt` précise que plusieurs structures sont multi-cases, que les portes de clôture ont plusieurs états et que les animations sont de 8 frames.
- Inspection visuelle : `forestVillageObjects_.png` (objets/mobilier et tables), `forestVillageStructures_ [stallsWatchtower].png` (étals de marché et tour de garde), `blueHouse_0_0.png` (maison bleue), `blueShop_0.png` (boutique à plusieurs niveaux), `interior_.png` et `interiorObjects_.png` (pièces, comptoirs, rayonnages, armoires et mobilier), `books_.png` (livres/étagères), `tableObjects_.png`, `stallObjects_.png`, `furnace_.png` et `picnicBlanket_.png`.
- Les variantes répétées des bâtiments peuvent représenter des frames/états et non des modèles différents. Ne pas compter chaque répétition comme un bâtiment unique sans vérifier l'animation.
- Classement : réserve autonome de villages et lieux habités. Potentiel pour hameaux, marchés, boutiques et avant-postes. **Ne pas fusionner avec Ovare** : la ville côtière conserve son propre inventaire de bâtiments, plage, port et front de mer.
- Statut : source CC0 et contenu général documentés ; compatibilité visuelle avec la direction artistique du jeu et choix d'utilisation en carte non validés.
- Index dédié : `bibliotheque/04_TILESETS/environnements/villages/README.md`.

### Contrôle exhaustif des façades — forestVillage_ v2.0

Le répertoire a été parcouru via l'API GitHub : 46 PNG au total. Les 36 feuilles de bâtiments ont été inventoriées comme suit :
- 30 feuilles de maisons : cinq gabarits (indices 0 à 4), chacun décliné en deux fichiers suffixés `_0` et `_1`, dans trois palettes (bleu, vert, rouge).
- 6 feuilles de boutiques : deux fichiers par palette (bleu, vert, rouge).
- Les variantes de façade et les rangées répétées dans les feuilles ne sont pas comptées comme autant de modèles architecturaux uniques. Les suffixes et répétitions peuvent correspondre à des frames/états ; le créateur indique que les animations sont de 8 frames.
- Les 10 autres PNG couvrent intérieurs, objets/structures de village, fourneau et couverture de pique-nique.
- Résultat : la réserve comporte une gamme de façades et de palettes, mais le nombre exact de modèles architecturaux distincts doit être interprété avec prudence en raison des variantes et états répétés.

## Nouvelle réserve — architecture urbaine et bâtiments publics

Inspection visuelle directe de plusieurs planches dans `assets/reunion-dx/library/Graphics/Tilesets/` :
- `tileset_ville_algatia.png`, `tileset_ville_celadopole.png`, `tileset_ville_parmanie.png`, `tileset_ville_route.png`, `tileset_ville_route_azuria.png`, `tileset_ville_route_5.png`, `tileset_ville_route_10.png`, `tileset_ville_route_12.png` : bases urbaines avec sols, végétation, arbres, rochers, clôtures, panneaux, mobilier et façades/bâtiments variables. Les feuilles Route 10/5/12 et Azuria apportent des variantes de façades et structures, mais ne sont pas automatiquement maritimes.
- `tileset_ville_hoenn.png` et `tileset_ville_hoenn_2.png` : bâtiments urbains, végétation, mobilier et infrastructures modernes/techniques. Réserve urbaine, non côtière par défaut.
- `tileset_maisons_centres_boutiques.png` : planche composite dense de façades, bâtiments commerciaux, éléments de Centre Pokémon et mobilier de service. L'identification de chaque sous-élément reste à faire.
- `tileset_ville__route_carmin_sur_mer.png` : bâtiments et végétation urbaine, mobilier, clôtures, panneaux, voilier et structures bleues/turquoise pouvant évoquer des aménagements de bord de mer. Candidat côtier direct pour Ovare, mais pas un port complet à lui seul.
- Ces planches doivent être comparées sur la grille, la résolution, la palette, les contours, les ombres et la perspective avant intégration.

### Catégories à garder distinctes
- `environnements/villages/README.md` : villages secondaires et pack Forest Village CC0.
- `environnements/urbain/README.md` : villes, maisons, centres, commerces et infrastructures.
- `environnements/cotier/README.md` : besoins spécifiques d'Ovare, plage, front de mer, port et navigation.

La réserve urbaine n'ajoute pas un nouveau biome principal et ne remplace pas l'inventaire côtier d'Ovare.

## Réserve d'intérieurs architecturaux — Pokémon Z

- Inventaire du répertoire `assets/pokemon-z/world/Tilesets/` : 15 atlas composites d'intérieur (`InteriorZ1` à `InteriorZ12`, avec `InteriorZ2Aux`, `InteriorZ2BW` et `InteriorZMalvo`).
- Inspection visuelle effectuée sur 11 planches : Z1 à Z6, Z8, Z10, Z12, Malvo et Z2BW.
- Éléments visibles : sols/murs intérieurs, portes, cadres, fenêtres, comptoirs, tables, chaises, étagères, armoires, rangements, équipements techniques, machines, écrans et objets décoratifs. Z2BW fournit une variante monochrome. Z10/Z12 comportent aussi des motifs et effets lumineux/décors plus inhabituels.
- Limite : atlas très denses. Aucun rôle précis (gare, hôtel, centre de soins, mairie, musée ou laboratoire) ne doit être attribué à une planche entière sans isoler les sous-ensembles et vérifier leur contexte.
- Classement : réserve d'intérieurs et d'équipements architecturaux, à rattacher plus tard aux bâtiments appropriés. Les besoins fonctionnels restent à auditer individuellement ; la compatibilité artistique n'est pas validée.
- Index : `bibliotheque/04_TILESETS/environnements/urbain/README.md`.


## Contrôle complémentaire des bâtiments fonctionnels — 24/12/2026

Le contrôle de l'arborescence de la branche `main` confirme la présence de `assets/pokemon-z/world/Tilesets/` et de ses atlas intérieurs et extérieurs. En revanche, les références Re:Union DX consignées précédemment (`tileset_maisons_centres_boutiques.png`, `tileset_ville_*.png`, `tileset_ville__route_carmin_sur_mer.png`) ne sont pas retrouvées sous le chemin documentaire `assets/reunion-dx/library/Graphics/Tilesets/` dans l'arborescence actuelle. Les relevés visuels antérieurs sont conservés, mais leur disponibilité physique dans la branche active doit être réconciliée avec les manifests ou archives sources.

Le dossier Pokémon Z contient 15 atlas d'intérieur et plusieurs familles d'extérieurs (`ExteriorPrimavera*`, `ExteriorVerano*`, `ExteriorOtono*`, `ExteriorInvierno*`, `ExteriorFinal*`, `ExteriorEpilogo.png`, `ExteriorExtranjero.png`, `ExteriorRaro*`, `Intro.png`, `Prueba.png`) ainsi que quatre atlas de grottes. Les extérieurs sont des candidats à l'inspection, mais leurs noms ne suffisent pas à identifier des bâtiments fonctionnels précis.

À ce stade, aucun atlas ne permet de confirmer individuellement une gare, un hôtel, une mairie, un musée, un laboratoire complet ou un phare. Des éléments de Centre Pokémon avaient été relevés dans l'ancien atlas composite Re:Union DX, mais ils ne sont pas encore isolés et le fichier correspondant n'est pas retrouvé dans l'arborescence actuelle. Les machines et équipements visibles dans les intérieurs Pokémon Z restent génériques tant que leur contexte n'est pas établi.

Voir l'index détaillé : `environnements/urbain/README.md`. Cette absence de confirmation n'est pas une preuve d'absence dans les archives d'origine.


## Inventaire physique des atlas extérieurs Pokémon Z — 24/12/2026

L'arborescence de la branche `main` confirme 27 atlas extérieurs dans `assets/pokemon-z/world/Tilesets/` : 5 printemps (`ExteriorPrimavera*`), 3 été (`ExteriorVerano*`), 3 automne (`ExteriorOtono*`), 4 hiver (`ExteriorInvierno*`), 5 Final (`ExteriorFinal1`, `ExteriorFinal1Aux`, `ExteriorFinal2`, `ExteriorFinal3`, `ExteriorFinal3Aux`) et 7 autres (`ExteriorEpilogo`, `ExteriorExtranjero`, `ExteriorRaro1-3`, `Intro`, `Prueba`). Les quatre atlas `Cueva*` et `Submarino.png` sont séparés de ce compte.

Cet inventaire confirme les fichiers et leurs familles de noms, mais pas leur contenu précis. L'inspection visuelle détaillée des 27 planches n'a pas été possible dans cette passe faute d'accès aux images sous une forme exploitable pour agrandissement/cadrage. Aucune fonction de bâtiment (gare, hôtel, mairie, musée, laboratoire, phare) n'est nouvellement confirmée. Voir `environnements/urbain/README.md` pour la liste complète et l'ordre de contrôle proposé.


## Première inspection visuelle des atlas extérieurs spéciaux Pokémon Z — 24/12/2026

Inspection effective des images : `ExteriorFinal1.png`, `ExteriorFinal1Aux.png`, `ExteriorFinal2.png`, `ExteriorFinal3.png`, `ExteriorEpilogo.png`, `ExteriorExtranjero.png`, `ExteriorRaro1.png`, `ExteriorRaro2.png`, `ExteriorRaro3.png`, `Intro.png`, `Prueba.png` et `ExteriorPrimavera.png` (échantillon saisonnier).

- `Prueba.png` montre plusieurs façades/maisons et petites structures en bois, des éléments de type boutique/étal, des objets de rue et des éléments ressemblant à des chariots, ainsi que végétation, sols et éléments aquatiques. Il s'agit d'une réserve de bâtiments génériques confirmée visuellement, mais aucun bâtiment public spécialisé n'est identifié avec certitude.
- Les atlas Final et Extranjero sont des planches composites très hautes qui se recoupent fortement : objets extérieurs, végétation, sols et structures/variantes. Éviter de compter les répétitions comme modèles distincts sans comparaison pixel à pixel.
- Epilogo et Raro ajoutent des éléments atypiques et effets spéciaux ; Raro2 contient notamment un motif lumineux violet de type zone/effet. Aucun ne prouve à lui seul un bâtiment fonctionnel.
- Intro et l'échantillon Primavera reprennent une base de décor extérieur composite. Les autres saisons doivent encore être comparées.

Bilan : façades et bâtiments génériques confirmés ; gare, hôtel, mairie, musée, laboratoire complet, centre de soins et phare non confirmés. Détails et limites dans `environnements/urbain/README.md`.


### Comparaison saisonnière complémentaire — Pokémon Z

Inspection visuelle de `ExteriorVerano.png`, `ExteriorOtono.png` et `ExteriorInvierno.png` :
- Été : planche distincte plus courte, avec plusieurs façades/maisons, petites constructions, éléments de marché/étal, chariots, clôtures et végétation ; candidate utile pour un relevé architectural.
- Automne : composition largement apparentée aux atlas extérieurs composites communs ; aucun nouveau modèle architectural n'est établi à cette échelle.
- Hiver : décor commun avec ajouts saisonniers/spéciaux, notamment des éléments végétaux/cristallins rose-violet ; aucun bâtiment hivernal ou équipement de station de ski confirmé.

Avec `Prueba.png`, `ExteriorVerano.png` est la seconde piste prioritaire pour un inventaire des silhouettes de bâtiments. Les fonctions publiques précises restent non identifiées.


## Réconciliation du manifeste des atlas Pokémon Z — 24/12/2026

Filtrage de `assets/pokemon-z/IMPORT_MANIFEST.json` sur `assets/pokemon-z/world/Tilesets/` : **49 PNG confirmés**. Répartition : 27 extérieurs saisonniers/spéciaux, 15 intérieurs `InteriorZ*`, 4 grottes `Cueva1-4`, 1 atlas sous-marin `Submarino.png` et 2 atlas spéciaux `ArmaDefinitiva.png` / `ArmaDefinitiva2.png`. Les deux derniers étaient absents du précédent résumé des familles et sont maintenant enregistrés comme réserve spéciale à inspecter, sans attribution fonctionnelle.

Le manifeste indique une largeur de 256 px pour la quasi-totalité des atlas et des hauteurs pouvant dépasser 30 000 px ; `Prueba.png` mesure 256 × 10 000 px et `Submarino.png` 288 × 2 868 px. Ce sont des métadonnées du manifeste, pas une validation visuelle du contenu. Le relevé de façades de `Prueba.png` reste général : aucun nombre de bâtiments distincts ni aucune fonction de gare, hôtel, mairie, musée, laboratoire, centre de soins ou phare n'est confirmé par cette réconciliation.


## Chaîne d'import et données de configuration des tilesets Pokémon Z — 24/12/2026

Le workflow d'import utilise `extract_selected_assets.py` pour valider les images et enregistrer dimensions, format, mode et chemin source dans le manifeste visuel. Les répertoires source `Graphics/Tilesets`, `Autotiles`, `Panoramas` et `Fogs` sont classés dans le bucket `world`, ce qui explique leur destination `assets/pokemon-z/world/Tilesets/`.

Le manifeste visuel confirme les dimensions des candidats prioritaires : `Prueba.png` 256 × 10 000 px (554 003 octets) ; `ExteriorVerano.png` 256 × 15 433 px (781 771 octets), `ExteriorVerano2.png` 256 × 19 070 px (847 308 octets), `ExteriorVerano3.png` 256 × 15 722 px (798 376 octets) ; `ArmaDefinitiva.png` et `ArmaDefinitiva2.png` 256 × 20 162 px (512 357 et 743 605 octets). Ces métadonnées ne constituent pas une identification visuelle.

Le manifeste des données source conserve aussi `Data/Tilesets.rxdata` (1 813 808 octets, SHA-256 `09ddfb707bc1381ba857957020d06ce757ad422a60e4391600b0fa82dcff34e0`) et `Data/TilesetsTemp.rxdata` (1 476 304 octets, SHA-256 `b085e3b1419bd83009233ae7c5a61560afbf9c339dc4c5ea2925e2d20040fc2d`). Le processus actuel les conserve bruts et ne les désérialise pas. Ils sont donc des sources potentielles de configuration/association des atlas, mais aucune donnée interne n'est interprétée ni utilisée pour assigner des fonctions de bâtiments.

La chaîne d'import et la conservation des sources sont confirmées ; l'inspection visuelle fine de `Prueba.png`, `ExteriorVerano*` et des atlas `ArmaDefinitiva*` reste à poursuivre à partir de découpes réellement lisibles.


## Lecture contrôlée des associations cartes / tilesets Pokémon Z — 24/12/2026

Une lecture structurelle statique, sans lancer le jeu ni exécuter ses scripts, a maintenant été effectuée sur les données Marshal conservées dans `assets/pokemon-z/source-data/Data/`.

- `Tilesets.rxdata` contient 51 positions : 48 tilesets nommés (IDs 1–48) et deux entrées vides (49–50). Les noms configurés et les noms exacts des atlas sont relevés dans `pokemon-z/ASSOCIATIONS_CARTES_TILESETS.md`.
- `MapInfos.rxdata` contient 507 entrées de cartes ; le manifeste confirme les 507 fichiers `Map001.rxdata` à `Map507.rxdata`.
- Les cartes 001 à 020 ont été lues individuellement et leur `@tileset_id` relevé. Les premières associations sont : extérieur Primavera (ID 1), intérieur Z1 (ID 2) et grotte Cueva1 (ID 3).
- `ExteriorVerano.png` est officiellement associé au tileset ID 5, mais aucune des cartes 001 à 020 ne l'utilise. Les cartes qui référencent les IDs 5, 6 et 8 restent à identifier dans les cartes 021–507.
- `Prueba.png` n'a pas d'entrée nommée parmi les 48 tilesets configurés. Son statut reste à éclaircir ; ne pas le considérer comme utilisé ou inutilisé sans autre preuve.

Le processus d'import continue à préserver les RXDATA bruts sans exécution ni modification. La lecture structurelle ponctuelle est documentée séparément et n'altère pas ces fichiers. La table détaillée des 48 entrées et des 20 premières cartes est dans `bibliotheque/04_TILESETS/pokemon-z/ASSOCIATIONS_CARTES_TILESETS.md`.


### Extension de la lecture des cartes — 021 à 060

Le relevé des champs `@tileset_id` a été étendu aux cartes 021–060 : 60 cartes sur 507 sont maintenant reliées à leur tileset configuré. Parmi ces 60 cartes, les IDs 5, 6 et 8 (famille `ExteriorVerano*`) ne sont toujours pas référencés. L'ID 4 (`ExteriorOtono.png`) et l'ID 32 (`ExteriorPrimavera5.png`) sont en revanche utilisés. La table complète de ce premier lot de 60 cartes est dans `pokemon-z/ASSOCIATIONS_CARTES_TILESETS.md`.


### Résultat des cartes 061–100 — atlas d'été retrouvés

Le relevé a été étendu aux cartes 061–100 (une carte, Map075, reste non lue par le décodeur limité en raison d'un marqueur Marshal non pris en charge). Les associations confirment que `ExteriorVerano.png` (tileset ID 5) est utilisé par les cartes 080, 091, 099 et 100, et que `ExteriorVerano2.png` (ID 6) est utilisé par les cartes 096 et 097. L'ID 8 (`ExteriorVerano3.png`) n'a pas encore été observé dans les cartes 001–100. Le détail figure dans `pokemon-z/ASSOCIATIONS_CARTES_TILESETS.md`.


### Cartes 101–120 — les trois atlas d'été sont confirmés

La lecture statique a été étendue aux cartes 101–120 (carte 106 non interprétée par le décodeur limité). L'ID 8 (`ExteriorVerano3.png`) est désormais confirmé sur les cartes 107 et 110, toutes deux nommées « Ruta 11 ». L'ID 6 (`ExteriorVerano2.png`) est notamment associé aux cartes 101, 102, 103, 113 et 118 ; l'ID 5 (`ExteriorVerano.png`) à la carte 108. Les trois atlas de la famille `ExteriorVerano*` sont donc utilisés dans le jeu. Le tableau détaillé des cartes 001–120 lues est dans `pokemon-z/ASSOCIATIONS_CARTES_TILESETS.md` (avec les cartes 075 et 106 signalées comme non lues).


### Extension des correspondances — cartes 121 à 130

Les cartes 121–130 ont été reliées à leurs tilesets. L'ID 8 (`ExteriorVerano3.png`) apparaît aussi sur la carte 123 (« Isla Certijo »). Le détail est consigné dans `pokemon-z/ASSOCIATIONS_CARTES_TILESETS.md`.


### Extension des correspondances — cartes 131 à 150

Les cartes 131–150 ont été lues individuellement et associées à leur tileset. Ce lot confirme notamment l'utilisation de l'ID 13 (`ExteriorPrimavera2.png`) sur les cartes 137–141 et 146–148, ainsi que l'ID 12 (`InteriorZ4.png`) sur les cartes 143–145 et 149–150. L'ID 8 (`ExteriorVerano3.png`) est également utilisé par la carte 133. Les IDs 12 et 13 ont été contrôlés dans `Tilesets.rxdata`. Le tableau détaillé et les noms source sont consignés dans `pokemon-z/ASSOCIATIONS_CARTES_TILESETS.md`.


### Extension des correspondances — cartes 151 à 170

Les cartes 151–170 ont toutes livré un champ `@tileset_id` interprétable. Le lot confirme l'emploi de `ExteriorPrimavera3.png` (ID 14) sur les cartes 152 et 160–163, et de l'atlas `Intro.png` (ID 15) sur les cartes 168 et 170. `ExteriorPrimavera2.png` (ID 13) apparaît notamment sur 155–157, 159, 166, 167 et 169 ; `ExteriorVerano.png` (ID 5) est utilisé sur la carte 165. Les noms et associations détaillés sont ajoutés au référentiel Pokémon Z.


### Extension des correspondances — cartes 171 à 190

Les cartes 171–190 ont toutes livré un champ `@tileset_id` lisible. Le lot confirme l'ID 16 (`InteriorZ5.png`) sur les cartes 172, 182–188 et 190, ainsi que l'ID 17 (`ExteriorPrimavera4.png`) sur la carte 189. L'ID 15 (`Intro.png`) est utilisé sur la carte 171. Les associations et noms de cartes sont détaillés dans le référentiel Pokémon Z.


### Extension des correspondances — cartes 191 à 210

Le lot 191–210 est intégralement lisible au niveau du champ `@tileset_id`. Il ajoute l'ID 18 (`InteriorZMalvo.png`), utilisé par les cartes 207–209. Le lot présente aussi des associations inattendues à conserver telles quelles : les cartes 198–201 (`Molino Fresco`, `Gran Hotel Luminalia`, `Academia Novarte`, `Carruaje 2`) pointent vers l'ID 3 (`Cueva1.png`), tandis que la carte 210 (`Bosque Errante`) pointe vers l'ID 2 (`InteriorZ1.png`). Ces correspondances décrivent les références des données, pas une validation visuelle de leur adéquation.


### Extension des correspondances — cartes 211 à 230

Le lot 211–230 est intégralement lisible au niveau du champ `@tileset_id`. Il ajoute l'ID 19 (`InteriorZ6.png`), utilisé par les cartes 226–228 (`Bosque Errante`, `El Arma Definitiva`, `Bosque Ladera`). Plusieurs associations méritent une vérification visuelle ultérieure : ID 17 (`ExteriorPrimavera4.png`) sur `Sima Ardiente`, `Cueva de los Reflejos` et `Prisión del Olvido`; ID 3 (`Cueva1.png`) sur `Ruta 13`; ID 19 (`InteriorZ6.png`) sur des lieux extérieurs nommés forêt. Les références sont retranscrites depuis les données, sans correction ni jugement d'adéquation.


### Extension des correspondances — cartes 231 à 250

Les cartes 231–250 ont toutes livré un champ `@tileset_id` lisible. Ce lot fait apparaître cinq nouveaux IDs (20 à 24). Leurs numéros sont consignés dans le référentiel, mais leurs noms d'atlas restent explicitement en attente de confirmation dans la structure de `Tilesets.rxdata`; aucune correspondance n'est déduite de l'ordre brut des chaînes. Les noms de lieux qui semblent extérieurs ou intérieurs ne sont pas utilisés pour corriger les IDs.


### Extension des correspondances — cartes 251 à 270

Les cartes 251–270 ont toutes livré un champ `@tileset_id` lisible par lecture statique. Les IDs déjà connus se confirment sur plusieurs lieux; les IDs 20, 21 et 23 réapparaissent, sans que leur nom d'atlas soit encore confirmé. Les cartes 255–256 utilisent l'ID 21, 258 et 268 l'ID 23, et 269–270 l'ID 20. La carte 268 conserve un nom non isolé de façon fiable depuis `MapInfos.rxdata`. Aucune correspondance d'atlas n'est déduite par supposition.


### Extension des correspondances — cartes 271 à 290

Les cartes 271–290 ont toutes livré un champ `@tileset_id` interprétable. Deux nouveaux IDs apparaissent : 25 sur `Antigua Forja Inundada` (carte 286) et 26 sur `Ciudad Romantis` (carte 290). L'ID 24 est fréquent dans ce lot, notamment sur les cartes 271–272, 276–277 et 280–282. L'ID 15 (`Intro.png`) est confirmé sur `Ciudad Fluxus` (279), et l'ID 3 (`Cueva1.png`) sur `Escena Melia 1` (289). Les noms des atlas 20–26 restent à confirmer; les noms de cartes 275 et 280 ne sont pas isolés de façon fiable.


### Extension des correspondances — cartes 291 à 310

Les cartes 291–310 ont toutes livré un champ `@tileset_id` interprétable. Deux nouveaux IDs apparaissent : 30 sur `Transición` (291) et 27 sur `Bosque Errante` (298). Le lot confirme plusieurs réutilisations d'atlas déjà identifiés : `InteriorZ1.png` (ID 2), `Cueva1.png` (ID 3), `InteriorZ3.png` (ID 9), `InteriorZ6.png` (ID 19) et `InteriorZ2.png` (ID 7). Les IDs 20 à 30 dont le nom d'atlas n'a pas été confirmé restent non attribués; les noms de lieux ne servent pas à inférer leur contenu.


### Extension des correspondances — cartes 311 à 330

Les 20 cartes 311–330 ont livré un champ `@tileset_id` interprétable. Le lot emploie les IDs 2, 3 et 25 à 29. Les IDs 2 et 3 sont associés aux atlas déjà identifiés (`InteriorZ1.png` et `Cueva1.png`). Les IDs 25 à 29 restent à résoudre dans la structure source; aucun nom d'atlas n'est déduit du nom des cartes.


### Extension des correspondances — cartes 331 à 350

Les 20 cartes 331–350 ont livré un champ `@tileset_id` interprétable. Les IDs observés sont 1, 2, 3 et 25 à 31. Les IDs 1, 2 et 3 renvoient aux atlas connus (`ExteriorPrimavera.png`, `InteriorZ1.png`, `Cueva1.png`). L'ID 31 apparaît pour la première fois sur la carte 345. Les IDs 25 à 31 restent à résoudre dans la structure source; aucun atlas n'est inféré depuis les noms de lieux.


### Extension des correspondances — cartes 351 à 370

Les 20 cartes 351–370 ont livré un champ `@tileset_id` interprétable. Les IDs observés sont 2, 3, 16, 32, 33, 35 et 36. Les IDs 2, 3 et 16 renvoient aux atlas déjà identifiés (`InteriorZ1.png`, `Cueva1.png`, `InteriorZ5.png`). Les IDs 32, 33, 35 et 36 apparaissent dans ce lot et restent à résoudre dans la structure source. Aucun atlas n'est inféré depuis le nom des lieux.


### Extension des correspondances — cartes 371 à 390

Les 20 cartes 371–390 ont livré un champ `@tileset_id` interprétable. Les IDs observés sont 32, 36, 37, 38 et 39. Les IDs 37, 38 et 39 apparaissent pour la première fois dans ce lot. Ces IDs restent à résoudre dans la structure source; aucun atlas n'est inféré depuis les noms de lieux.


### Extension des correspondances — cartes 391 à 410

Les 20 cartes 391–410 ont livré un champ `@tileset_id` interprétable. Les IDs observés sont 2, 12, 35, 38 et 39. Les IDs 2 et 12 sont associés aux atlas connus (`InteriorZ1.png` et `InteriorZ4.png`). Les IDs 35, 38 et 39 restent à résoudre dans la structure source; aucun atlas n'est inféré depuis les noms de lieux.


### Extension des correspondances — cartes 411 à 430

Les 20 cartes 411–430 ont livré un champ `@tileset_id` interprétable. Les IDs observés sont 14, 16, 37, 39, 40, 42, 44 et 47. Les IDs 14 et 16 sont associés aux atlas connus (`ExteriorPrimavera3.png` et `InteriorZ5.png`). Les IDs 37, 39, 40, 42, 44 et 47 restent à résoudre dans la structure source; aucune association n'est inférée depuis les noms de lieux.


### Extension des correspondances — cartes 431 à 450

Les 20 cartes 431–450 ont livré un champ `@tileset_id` interprétable. Les IDs observés sont 2, 3, 14, 15, 32, 33, 36, 37, 38 et 41. Les IDs 2, 3, 14 et 15 renvoient aux atlas connus (`InteriorZ1.png`, `Cueva1.png`, `ExteriorPrimavera3.png`, `Intro.png`). Les IDs 32, 33, 36, 37, 38 et 41 restent à résoudre dans la structure source; aucun atlas n'est inféré depuis les noms de lieux.


### Extension des correspondances — cartes 451 à 470

Les cartes 451–470 ont livré un champ `@tileset_id` interprétable. Les IDs observés sont 1, 2, 14, 15, 19, 30, 31, 37, 40, 42, 43 et 45. Les IDs 1, 2, 14, 15 et 19 renvoient aux atlas déjà confirmés (`ExteriorPrimavera.png`, `InteriorZ1.png`, `ExteriorPrimavera3.png`, `Intro.png` et `InteriorZ6.png`). Les IDs 30, 31, 37, 40, 42, 43 et 45 restent à confirmer dans la table source ; aucun atlas n'est inféré depuis le nom des lieux. Le relevé couvre maintenant les cartes 001 à 470 sur 507.


### Extension des correspondances — cartes 471 à 490

Les cartes 471–490 ont livré un champ `@tileset_id` interprétable. Les IDs observés sont 2, 16, 37, 42, 45, 46 et 47. La table source `Tilesets.rxdata` a maintenant été décodée et fournit les correspondances exactes : ID 2 = `InteriorZ1.png`, 16 = `InteriorZ5.png`, 37 = `ExteriorFinal2.png`, 42 = `ExteriorFinal3.png`, 45 = `ArmaDefinitiva.png`, 46 = `ExteriorFinal3Aux.png` et 47 = `ArmaDefinitiva2.png`. Le relevé couvre maintenant les cartes 001 à 490 sur 507.


### Extension des correspondances — cartes 491 à 507

Les 17 fichiers Map491–Map507 ont livré un champ `@tileset_id` interprétable. Les IDs observés sont 1, 42, 47 et 48 ; ils sont désormais résolus par la table source : ID 1 = `ExteriorPrimavera.png`, ID 42 = `ExteriorFinal3.png`, ID 47 = `ArmaDefinitiva2.png` et ID 48 = `ExteriorEpilogo.png`. Les noms des cartes 502–507 n'ont pas pu être isolés de façon fiable avec le lecteur limité de `MapInfos.rxdata` et restent explicitement non résolus ; le nom `???` de la carte 498 est conservé tel quel. Le relevé des 507 cartes est terminé.


### Résolution de la table source des tilesets

`assets/pokemon-z/source-data/Data/Tilesets.rxdata` a été décodé avec un lecteur compatible avec le format Ruby Marshal 4.8. Le flux complet (1 813 808 octets) a été consommé sans reste. La table contient 50 entrées indexées par ID ; les IDs 1 à 48 ont des noms source et des noms d'atlas, tandis que les IDs 49 et 50 ont des champs de nom vides. Les 196 lignes d'associations qui portaient encore la mention « À confirmer dans la table source » ont été résolues dans `ASSOCIATIONS_CARTES_TILESETS.md` par jointure exacte sur l'ID. Cela confirme aussi les correspondances des cartes 491–507, sans utiliser les noms de lieux pour deviner les atlas.


## Reprise du classement — contrôle de faux positifs et atlas composites — 24/12/2026

### Planches contrôlées pendant cette reprise

| Source | Constat visuel | Classement documentaire |
|---|---|---|
| getho_cave.png | Salle sportive/arène intérieure avec terrain central et tribunes | Intérieur sportif / arène ; pas une grotte |
| plasme_cave.png | Installation technique intérieure, cloisons, portes et consoles | Base / intérieur technique ; pas une grotte aquatique |
| flare_base.png | Éléments industriels, machines, robot et équipements | Installation technique ; pas un volcan |
| ilelointaine.png | Atlas insulaire composite avec sols herbeux/sableux, végétation, mobilier et bâtiments | Réserve d'île / extérieur habité ; littoral complet non confirmé |
| gn 6.png | Atlas composite de personnages, mobilier, bâtiments et équipements modernes/techniques | Réserve urbaine/technique ; éléments naturels non isolés |
| hoenn_tiles.png, hoenn_2.png, hoenn inner.png, GEN III TILESET.png | Atlas très longs et denses, mêlant terrains, végétation, bâtiments, objets et intérieurs | Candidats polyvalents ; aperçu global insuffisant pour confirmer une jungle tropicale ou isoler des plantes spécialisées |

Les résultats détaillés sont reportés dans les index environnements/grottes/README.md, environnements/jungle/README.md, environnements/urbain/README.md et environnements/cotier/README.md.

### Conséquences pour les cinq biomes retenus

- **Neige :** les ressources enneigées déjà confirmées restent valides ; ce lot n'ajoute pas de nouvelle décoration enneigée.
- **Montagne :** les composants rocheux et conifères déjà répertoriés restent polyvalents ; ce lot ne confirme toujours pas un tileset extérieur complet de montagne praticable.
- **Automnal :** aucun nouvel arbre à feuillage automnal n'est confirmé dans ce lot.
- **Jungle :** les quatre atlas Hoenn restent des candidats composites ; aucune canopée tropicale, liane, fougère ou grande feuille n'a été confirmée à l'échelle des aperçus.
- **Désert :** aucun nouvel élément spécialisé n'est confirmé dans ce lot ; les palmiers et éléments arides précédemment relevés restent des candidats à contextualiser.

### Thèmes de réserve à préserver séparément

Les grottes naturelles, grottes glacées, grottes cristallines, installations souterraines artificielles, environnements aquatiques/sous-marins, littoraux/îles, volcans/lave, ruines et environnements urbains restent des catégories distinctes. Les planches composites ne sont pas comptées comme autant de biomes autonomes et leurs composants peuvent être référencés dans plusieurs index sans duplication des fichiers.

### Limite et suite immédiate

Les aperçus globaux des atlas Hoenn ne permettent pas un inventaire fiable des petits sprites. La suite est de reprendre les planches composites par zones agrandies, puis d'examiner les ressources végétales individuelles encore non classées (notamment lianes, fougères, grandes feuilles, arbres automnaux et végétation aride). Aucun binaire n'a été déplacé, renommé, modifié ou converti pendant cette reprise.

Le libellé utilisateur « taille 7 » est conservé comme repère de la tâche ; aucune définition technique de cette expression n'a été trouvée dans les index consultés, donc aucune hypothèse de dimensions ou d'échelle n'est appliquée à partir de ce seul libellé.
