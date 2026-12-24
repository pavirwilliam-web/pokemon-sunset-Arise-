# Audit de couverture du Pokédex national 001–1025 et des formes

## Mise à jour du 23 décembre 2026 — état après les imports récents

Cette mise à jour remplace les conclusions de chemin du contrôle du 22 décembre ci-dessous. Les imports GameDataPacks Gen 9 et les GIF récupérés depuis le dernier audit changent sensiblement le résultat.

### Espèces de base — inventaire actuel des chemins candidats

Le registre individuel contient **1 025 fiches**, une pour chaque entrée du Pokédex national.

Croisement de l'index individuel actuel :
- **1 025/1 025** : au moins quatre chemins GIF de combat candidats.
- **1 025/1 025** : au moins deux PNG overworld candidats.
- **1 025/1 025** : un cri OGG candidat.
- **1 025/1 025** : au moins un sprite PC/équipe candidat relié après correction des alias de formes.
- **0/1 025** : aucune association PC non résolue dans le registre actuel.
- Les 31 cas provenaient de slugs de formes (ex. `deoxys-normal`) alors que PokéSprite utilise le nom de base (`deoxys.png`). Les fichiers normaux et shiny ont été vérifiés dans leurs dossiers source et reliés aux fiches individuelles.

### Gen 9 — vérifications de ressources dédiées

- Les sprites PC/équipe GameDataPacks Gen 9 normaux existent pour les **120 espèces 906–1025**.
- Les sprites PC/équipe shiny correspondants existent également pour les **120 espèces 906–1025**.
- Le contrôle actualisé des 14 espèces autrefois signalées sans GIF montre maintenant les quatre chemins attendus présents pour chacune.
- Les overworlds normal/shiny et les cris 906–1025 sont repérés par chemin. La conformité des directions, de l'association et de l'apparence doit encore être validée visuellement.

### Méga-Évolutions

- **93/93 entrées officielles** ont une icône PC normale et shiny selon le registre Méga.
- **96/96 formes visuelles** ont les quatre sprites statiques de combat (face, dos, face shiny, dos shiny).
- **480/480 fichiers EBDX** sont déclarés vérifiés par SHA-256 dans le rapport de couverture.
- Les **16 GIF** fournis par le propriétaire sont la totalité de sa collection actuelle. Ils sont tous présents dans `assets/pokemon/battle/mega/animated/` et copiés à l'identique dans `bibliotheque/01_POKEMON/mega_evolution/animations-proprietaire/`.
- Ces GIF couvrent quatre formes avec les quatre vues : Méga-Ohmassacre, Méga-Brutalibré, Méga-Draïeul et Méga-Floette. Il ne faut pas compter les 92 autres formes comme des GIF promis ou oubliés.
- **Aucune forme Méga n'est signalée manquante dans la couverture des icônes et sprites statiques** de ce registre.
- Primo-Résurgence est suivie séparément ; le rapport indique 2/2 icônes normales et 2/2 shiny, mais ne certifie pas à lui seul les sprites de combat ni l'animation.

### Conclusion et limites

Le dépôt contient maintenant un vaste ensemble de ressources candidates pour les 1 025 espèces de base. **Il n'est toutefois pas possible de déclarer les 1 025 Pokémon entièrement complets et prêts à intégrer au jeu.**

Les raisons restantes sont :
1. auditer chaque forme officielle séparément (formes régionales, formes alternatives, différences de sexe, Méga, Primo-Résurgence, Gigamax, Paradoxe et autres formes pertinentes) ;
3. vérifier visuellement les GIF et leur style pixel art 5G, ainsi que les overworlds, directions, shiny et correspondances ;
4. vérifier les animations et l'intégration effective dans le moteur.

Les fiches individuelles sont des inventaires de chemins candidats, pas des certificats de conformité. Les anciens résultats du 22 décembre ci-dessous sont conservés à titre d'historique et sont supersédés pour les chemins de base par cette mise à jour.

---

## Résultats historiques du 22 décembre 2026 (supersédés pour les chemins des espèces de base)

Date : 22 décembre 2026  
Branche auditée : `main`  
Commit audité : `b165f7ecbf5b3b195ea792fa175d444f1df7c8de`

## Règle stricte de disponibilité

Une espèce ou forme n'est considérée comme disponible que si le dépôt contient :
1. GIF de combat face avant normal ;
2. GIF de combat face arrière normal ;
3. GIF de combat shiny face avant ;
4. GIF de combat shiny face arrière ;
5. overworld normal multi-directions ;
6. overworld shiny multi-directions ;
7. sprite équipe/PC normal ;
8. cri OGG.

Le sprite PC shiny est un bonus et n'est pas une condition de cette règle. La présence des fichiers ne prouve pas leur validation visuelle individuelle, leur animation en jeu, ni leur disponibilité dans le scénario.

## Résultat espèces de base 001–1025

Le contrôle des chemins dans l'arbre Git de `main` confirme :
- 001–905 : les 905 espèces précédemment auditées ont leurs huit éléments attendus selon le croisement de référence PokéSprite Gen 8.
- 906–1025 : les 120 espèces ont les deux planches overworld (normal et shiny) et le cri OGG.
- Les 120 espèces 906–1025 n'ont pas de sprite PC/équipe normal dans le dossier PokéSprite Gen 8. Elles échouent donc toutes à la règle stricte, même si plusieurs autres ressources sont présentes.
- 106 des 120 espèces 906–1025 ont les quatre GIF de combat attendus.
- 14 espèces 906–1025 n'ont aucun des quatre GIF de combat attendus sous leur identifiant numérique.

### Liste des 120 espèces 906–1025 sans sprite PC/équipe normal

906 Sprigatito ; 907 Floragato ; 908 Meowscarada ; 909 Fuecoco ; 910 Crocalor ; 911 Skeledirge ; 912 Quaxly ; 913 Quaxwell ; 914 Quaquaval ; 915 Lechonk ; 916 Oinkologne ; 917 Tarountula ; 918 Spidops ; 919 Nymble ; 920 Lokix ; 921 Pawmi ; 922 Pawmo ; 923 Pawmot ; 924 Tandemaus ; 925 Maushold ; 926 Fidough ; 927 Dachsbun ; 928 Smoliv ; 929 Dolliv ; 930 Arboliva ; 931 Squawkabilly ; 932 Nacli ; 933 Naclstack ; 934 Garganacl ; 935 Charcadet ; 936 Armarouge ; 937 Ceruledge ; 938 Tadbulb ; 939 Bellibolt ; 940 Wattrel ; 941 Kilowattrel ; 942 Maschiff ; 943 Mabosstiff ; 944 Shroodle ; 945 Grafaiai ; 946 Bramblin ; 947 Brambleghast ; 948 Toedscool ; 949 Toedscruel ; 950 Klawf ; 951 Capsakid ; 952 Scovillain ; 953 Rellor ; 954 Rabsca ; 955 Flittle ; 956 Espathra ; 957 Tinkatink ; 958 Tinkatuff ; 959 Tinkaton ; 960 Wiglett ; 961 Wugtrio ; 962 Bombirdier ; 963 Finizen ; 964 Palafin ; 965 Varoom ; 966 Revavroom ; 967 Cyclizar ; 968 Orthworm ; 969 Glimmet ; 970 Glimmora ; 971 Greavard ; 972 Houndstone ; 973 Flamigo ; 974 Cetoddle ; 975 Cetitan ; 976 Veluza ; 977 Dondozo ; 978 Tatsugiri ; 979 Annihilape ; 980 Clodsire ; 981 Farigiraf ; 982 Dudunsparce ; 983 Kingambit ; 984 Great Tusk ; 985 Scream Tail ; 986 Brute Bonnet ; 987 Flutter Mane ; 988 Slither Wing ; 989 Sandy Shocks ; 990 Iron Treads ; 991 Iron Bundle ; 992 Iron Hands ; 993 Iron Jugulis ; 994 Iron Moth ; 995 Iron Thorns ; 996 Frigibax ; 997 Arctibax ; 998 Baxcalibur ; 999 Gimmighoul ; 1000 Gholdengo ; 1001 Wo-Chien ; 1002 Chien-Pao ; 1003 Ting-Lu ; 1004 Chi-Yu ; 1005 Roaring Moon ; 1006 Iron Valiant ; 1007 Koraidon ; 1008 Miraidon ; 1009 Walking Wake ; 1010 Iron Leaves ; 1011 Dipplin ; 1012 Poltchageist ; 1013 Sinistcha ; 1014 Okidogi ; 1015 Munkidori ; 1016 Fezandipiti ; 1017 Ogerpon ; 1018 Archaludon ; 1019 Hydrapple ; 1020 Gouging Fire ; 1021 Raging Bolt ; 1022 Iron Boulder ; 1023 Iron Crown ; 1024 Terapagos ; 1025 Pecharunt.

### 14 espèces 906–1025 sans les quatre GIF de combat

- 990 Iron Treads
- 991 Iron Bundle
- 992 Iron Hands
- 993 Iron Jugulis
- 994 Iron Moth
- 995 Iron Thorns
- 1006 Iron Valiant
- 1008 Miraidon
- 1010 Iron Leaves
- 1017 Ogerpon
- 1022 Iron Boulder
- 1023 Iron Crown
- 1024 Terapagos
- 1025 Pecharunt

## Formes alternatives : constat dans le dépôt

### Sprites équipe/PC PokéSprite Gen 8

Le dépôt contient des sprites PC normaux et shiny pour de nombreuses formes alternatives, dont :
- Méga-Évolutions : icônes PC de nombreuses Méga formes, notamment Méga-Florizarre, Méga-Dracaufeu X/Y, Méga-Tortank, Méga-Ectoplasma, Méga-Lucario, Méga-Rayquaza, Méga-Mewtwo X/Y, etc.
- Formes régionales : plusieurs formes d'Alola, de Galar et de Hisui ont des icônes PC, par exemple Raichu d'Alola, Ninetales d'Alola, Persian d'Alola, Ponyta/Rapidash de Galar, Corsola de Galar, Zoroark de Hisui, Arcanine de Hisui et Samurott de Hisui.
- Autres variantes : formes Gigamax, Primo-Résurgence, motifs, couleurs, sexe et formes spéciales sont présentes de façon partielle.

Ces icônes ne suffisent pas à rendre une forme disponible : les quatre GIF de combat, les deux overworlds et le cri correspondant doivent aussi être associés à la forme.

### GIF de combat Showdown

- 193 fichiers de formes alternatives repérés avec un nom de forme dans le dossier Showdown ont leur quadruplet face avant/arrière normal/shiny.
- Aucune animation de combat Méga ou Primo n'est présente sous un nom de forme Méga/Primo dans ce dossier.
- Certaines formes régionales sont représentées, mais la collection ne constitue pas une couverture exhaustive des formes régionales.

### Overworld GameDataPacks

Le dossier contient 2 726 PNG, dont de nombreuses variantes suffixées (`_01`, `_02`, etc.) et leurs versions shiny. Certaines formes/états ont donc des ressources dédiées, mais le nommage du pack doit encore être rapproché d'un registre espèce-forme fiable. Le seul décompte de PNG ne valide pas toutes les directions et animations de chaque forme.

### Méga-Évolution et Primo-Résurgence

Le registre `assets/pokemon/battle/mega/animated/README.md` décrit dix GIF reçus, mais les dix fichiers binaires ne sont pas présents dans Git à la date de l'audit. Il n'est donc pas possible de valider les Méga formes au combat avec ces fichiers. Les icônes PC de Méga sont présentes, mais elles ne remplacent pas les animations de combat. Aucun kit complet de Primo-Résurgence n'est validé.

## Conclusion et corrections nécessaires

1. Les 120 espèces 906–1025 ne sont pas encore disponibles au sens de la règle stricte : il leur manque toutes le sprite équipe/PC normal.
2. Parmi ces 120, 14 manquent aussi les quatre GIF de combat.
3. Les formes alternatives ne sont pas toutes validées. Plusieurs icônes PC et variantes de combat existent, mais l'association complète par forme reste à établir.
4. Les Méga formes ont des icônes PC ; les animations de combat dédiées ne sont pas présentes dans le dépôt. Les dix GIF annoncés dans le README doivent être récupérés avant validation.
5. La Primo-Résurgence reste à auditer et à compléter.
6. Ne pas annoncer une espèce ou une forme comme « disponible » tant que chacun des huit éléments requis n'est pas vérifié pour cette forme précise.

Cet audit vérifie la présence et l'absence de chemins de fichiers dans Git. Il ne constitue pas une validation visuelle individuelle, un test runtime, une vérification juridique de provenance, ni une décision de disponibilité dans le Pokédex régional/scénario.


## 7. Correction après adoption du filtre visuel 5G

Le propriétaire a précisé que les sprites et animations de combat doivent impérativement être du pixel art de style Génération 5 (Noir/Blanc et Noir 2/Blanc 2). Les modèles 3D et rendus 3D sont exclus. Les sprites PC/équipe peuvent provenir des générations 8 ou 9 ; les overworlds doivent rester en pixel art.

En conséquence, le résultat historique « 905 espèces complètes » est un résultat de présence de fichiers, pas une validation finale du style des GIF. Chaque animation de combat doit maintenant être contrôlée par sa source, sa forme et son apparence. Les quatre fichiers présents sous la famille Showdown ne suffisent pas, à eux seuls, à prouver qu'ils respectent le standard 5G.

### Manques de base certains au contrôle de chemins précédent

- **120/120 espèces 906–1025 :** sprite PC/équipe normal absent du référentiel PokéSprite Gen 8 actuel.
- **14/120 espèces 906–1025 :** aucun des quatre GIF de combat attendu sous l'identifiant numérique n'a été trouvé : 990 Iron Treads, 991 Iron Bundle, 992 Iron Hands, 993 Iron Jugulis, 994 Iron Moth, 995 Iron Thorns, 1006 Iron Valiant, 1008 Miraidon, 1010 Iron Leaves, 1017 Ogerpon, 1022 Iron Boulder, 1023 Iron Crown, 1024 Terapagos, 1025 Pecharunt.
- **106/120 autres espèces 906–1025 :** les quatre GIF existent selon les chemins de l'audit historique, mais leur conformité au style 5G doit encore être contrôlée.
- **120/120 espèces 906–1025 :** overworld normal, overworld shiny et cri présents selon le contrôle de chemins historique ; les planches n'ont pas toutes été inspectées individuellement.

La liste complète des 120 espèces et leurs noms figure dans la section « Liste des 120 espèces 906–1025 sans sprite PC/équipe normal ».

### Formes alternatives : statut honnête

Le précédent audit confirme la présence de certaines icônes PC et de 193 variantes Showdown disposant d'un quadruplet GIF. Il ne fournit pas encore une matrice exhaustive, espèce + identifiant de forme, des huit critères. Il est donc impossible, à ce stade, d'affirmer une liste exhaustive des formes absentes. La prochaine étape d'audit doit comparer un catalogue de formes officiel à chaque chemin PC, combat 5G, overworld pixel art et cri ; toute forme non appariée sera inscrite comme manquante, sans la déduire d'un simple nom de fichier.

### Priorité de récupération

1. Obtenir les 120 sprites PC/équipe normaux manquants, avec priorité aux ressources pixel art 8G/9G.
2. Obtenir les quatre animations de combat 5G pour les 14 espèces listées ci-dessus.
3. Auditer les 106 quadruplets existants et les 905 espèces antérieures contre le filtre visuel 5G ; remplacer seulement les GIF non conformes.
4. Produire la matrice exhaustive des formes alternatives et lister chaque élément manquant par forme.
5. Auditer les overworlds normal/shiny et les cris par forme ; ne pas supposer qu'une forme hérite automatiquement des ressources de sa forme de base.

Ce complément remplace toute interprétation selon laquelle la présence historique de quatre GIF Showdown suffit à valider le style 5G.


## Contrôle physique des sprites statiques face/dos — 24 décembre 2026

Contrôle effectué directement sur les noms des fichiers PNG (blobs Git) dans les quatre dossiers GameDataPacks Gen 9 :

| Dossier | Fichiers PNG | Identifiants de base 001–1025 représentés |
|---|---:|---:|
| `pokefront/` | 1 559 | 1 025/1 025 |
| `pokeback/` | 1 551 | 1 025/1 025 |
| `pokefrontshiny/` | 1 558 | 1 025/1 025 |
| `pokebackshiny/` | 1 551 | 1 025/1 025 |

### Écarts de noms exacts entre face avant et face arrière

- Face avant normale sans nom strictement identique côté arrière (11) : `0025f_3`, `0042f`, `0202f`, `0332f`, `0398f`, `0400f`, `0415f`, `0417f`, `0460f`, `0718_03`, `0876f`.
- Face arrière normale sans nom strictement identique côté avant (3) : `0255f`, `0418f`, `0419f`.
- Face avant shiny sans nom strictement identique côté arrière (10) : `0025sf_3`, `0042sf`, `0202sf`, `0332sf`, `0398sf`, `0400sf`, `0415sf`, `0417sf`, `0460sf`, `0876sf`.
- Face arrière shiny sans nom strictement identique côté avant (3) : `0255sf`, `0418sf`, `0419sf`.

### Correspondance normal / shiny dans les quatre dossiers

Après exclusion des fichiers utilitaires non numérotés (œufs, substitut et entrée 000), les noms numériques normaux possèdent tous un nom shiny correspondant dans les dossiers avant et arrière, sauf l'asymétrie suivante :

- `0718s_03` existe dans `pokebackshiny/`, alors que `0718_03` n'existe pas dans `pokeback/`.
- Le fichier `0718_03` existe bien dans `pokefront/` et son pendant `0718s_03` existe dans `pokefrontshiny/`.
- Il faut donc vérifier l'association de la vue arrière de cette forme : la variante shiny arrière est présente sans sa variante normale arrière homonyme.

### Interprétation prudente

- Les quatre dossiers contiennent au moins un fichier pour chacun des identifiants de base 001–1025. Cela établit la présence des identifiants de base, pas la couverture de toutes les formes.
- Les quatre sous-arborescences du dépôt ont exactement les mêmes SHA de tree Git que les quatre sous-arborescences de la révision source GameDataPacks épinglée. Le contrôle des noms dans la source confirme les mêmes volumes et les mêmes écarts : **l'import est fidèle à la source sur ces quatre dossiers** ; les différences ne sont pas dues à une perte pendant le transfert.
- Les écarts portent surtout sur des noms suffixés `f` (variantes de sexe). La source elle-même ne fournit pas de paire de noms identiques pour ces cas. Une ressource arrière peut éventuellement être commune à plusieurs variantes, mais cette équivalence n'a pas encore été validée visuellement ni par la nomenclature source.
- Le cas `0718_03` est présent dans le dossier avant mais absent du dossier arrière, également dans la source épinglée ; il doit rester signalé comme **association arrière de forme à vérifier**, et non comme erreur d'import.
- Les écarts shiny reproduisent les écarts de noms des familles normales, à l'exception de `0718_03` qui n'a pas d'entrée shiny avant dédiée dans le dossier inspecté. Les noms seuls ne prouvent ni l'absence d'une image équivalente, ni que l'image de base convient à la variante.
- Ce contrôle est un rapprochement de noms et de présence Git. Il ne valide pas les dimensions, le contenu visuel, l'orientation, les pixels, la correspondance exacte des formes, ni le rendu en jeu.

### Suite de l'audit

1. Comparer les métadonnées et conventions de nommage de la révision source GameDataPacks épinglée (`1fe96a463dad95e78eabad24601d4fdac7f8de08`) pour les 14 écarts normaux et leurs équivalents shiny.
2. Vérifier si les trois formes suffixées `f` présentes uniquement côté arrière peuvent légitimement partager un sprite avant commun.
3. Vérifier spécifiquement le sprite arrière de la forme `0718_03`.
4. Construire ensuite la matrice espèce-forme pour les formes alternatives, régionales, Paradoxe, Méga et Primo-Résurgence, sans extrapoler depuis le seul nombre de fichiers. Les formes Gigamax sont exclues de Sunset Arise et ne doivent pas être auditées comme candidates.

Aucun PNG n'a été modifié, déplacé ou supprimé pendant ce contrôle.


## Contrôle de nommage des overworlds Gen 9 — 24 décembre 2026

Contrôle physique du dossier `assets/pokemon/overworld/gamedatapacks/gen9/scarlet-violet/characters/` :

| Mesure | Résultat |
|---|---:|
| PNG totaux | 2 726 |
| Fichiers à identifiant numérique | 2 724 |
| Variantes normales | 1 355 |
| Variantes shiny | 1 369 |
| Identifiants de base 001–1025 représentés | 1 025/1 025 |
| Fichiers normaux sans nom shiny correspondant | 0 |
| Fichiers shiny sans nom normal correspondant | 14 |

Deux PNG non numériques nommés `0 ombre` et `0 ombre translucide` sont également présents ; ils ne sont pas comptés comme sprites Pokémon.

### 14 noms shiny sans correspondant normal strictement homonyme

`0025s_02`, `0025s_03`, `0025s_04`, `0025s_05`, `0025s_06`, `0025s_07`, `0025s_08`, `0025s_15`, `0025sf_03`, `0025sf_04`, `0025sf_05`, `0025sf_06`, `0025sf_07`, `0025sf_08`.

Ces noms concernent des variantes Pikachu/costumes et doivent être rapprochés du mapping de formes du pack avant de conclure à des fichiers manquants. Les identifiants de base 001–1025 sont tous représentés, mais cela ne prouve pas que chaque forme, sexe, costume ou variante shiny est correctement apparié. Le contrôle ne vérifie pas encore les directions, frames, animations, dimensions ni le rendu individuel.

Aucun overworld n'a été modifié, déplacé ou supprimé pendant ce contrôle.


## Créations originales de Pokémon Z et Re:Union DX — 24 décembre 2026

### Évolutions des créations Pokémon Z

Le rapprochement complet du PBS `pokemon.txt` confirme que **16 des 17 espèces exclusives Pokémon Z** ont une évolution entrante explicitement déclarée depuis un Pokémon existant. Auretosk est la seule sans parent référencé dans les champs `Evolutions=` consultés. Les parents, méthodes et formes de Cherrilier, Gourmaus et Constellar sont détaillés dans `POKEMON_Z_EXCLUSIVES_INDEX.md` et `REVUE_RESSOURCES_POKEMON_Z.md`.

### Ressources complémentaires Pokémon Z

Les 70 battlers des 17 créations sont présents dans les deux emplacements source Pokémon Z (`pokemon/battlers/` et `interface/Battlers/`) avec 70/70 SHA identiques, et dans le miroir central Pokémon Z avec 70/70 copies vérifiées. Aucun fichier correspondant aux espèces pour les icônes PC, empreintes ou followers/overworld n'a été retrouvé dans les autres familles importées de Pokémon Z ; ces ressources restent à rechercher dans l'archive originale ou une autre source autorisée. Sudrasil n'a pas ses deux battlers shiny dans le lot importé.

### Copie des créations Paradoxe Re:Union DX

Les **70 fichiers** associés aux 11 candidates Paradoxe ont été rangés dans `bibliotheque/01_POKEMON/fichiers/reunion-dx/Graphics/`. Les 70 SHA de blobs correspondent exactement aux sources ; le manifeste est `bibliotheque/01_POKEMON/fichiers/reunion-dx/REUNION_DX_PARADOX_IMPORT_MANIFEST.json`. Cette copie ne signifie pas intégration au jeu.


- Pokémon Z : conserver le catalogue séparé des **17 espèces originales/exclusives** déjà identifiées dans `POKEMON_Z_EXCLUSIVES_INDEX.md`. Leurs battlers de combat sont documentés, mais les icônes, empreintes, followers/overworld et formes multiples restent à compléter.
- Re:Union DX : le premier décodage croisé de `species.dat` et `pokemon.ebdx` identifie **11 candidates Paradoxe originales**. Leur matrice de sprites de combat, icônes PC et followers est consignée dans `REUNION_DX_ESPECES_PARADOX_ET_RESSOURCES.md` et l'index structuré `REUNION_DX_PARADOX_INDEX.json`.
- Le rapport Re:Union distingue 9 créations avec les quatre vues de combat normal/shiny et 2 créations sans sprites shiny ; aucune des 11 n'a d'icône PC shiny.
- Les autres créations personnalisées de Re:Union repérées dans les données restent dans un lot distinct à classifier ; elles ne sont pas confondues avec les 11 candidates Paradoxe.
- **Gigamax exclu** : aucune forme Gigamax ne rejoint le catalogue de Sunset Arise.

Le contrôle des fichiers est un contrôle de présence physique et de données source. Il ne vaut pas validation visuelle, runtime ou juridique.
