# Audit technique IA2 — sprites humains DS (passe instrumentée)

Date : 20 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Mission : deuxième mission IA2 définie dans `docs/coordination/AI_WORK_SPLIT.md`.  
Périmètre source : `assets/characters/overworld/ds/source-packs/`  
Livrables : `TECHNICAL_AUDIT_IA2.md` et `TECHNICAL_INDEX_IA2.csv`.

## 1. Résultat et niveau d'achèvement

L'arbre Git complet a été lu (`truncated=false`). Il contient 1 077 fichiers dans le périmètre : **1 064 PNG et 3 TXT**. Les 1 064 PNG ont chacun une ligne dans l'index, avec chemin, pack, sous-dossier, taille Git, SHA de blob et classification prudente.

**Important : l'index et la mesure des dimensions sont terminés pour les 1 064 PNG.** Chaque PNG possède une mesure enregistrée dans le CSV à partir de sa signature et de son en-tête IHDR. Parmi eux, **1 012 PNG uniques ont été ouverts visuellement et inscrits comme échantillons**. La reprise a permis de récupérer et d'afficher les 1 011 premières entrées consécutives de l'index ; 146 nouveaux PNG uniques s'ajoutent aux 866 échantillons précédemment enregistrés, quatre fichiers de cette tranche ayant déjà été comptés. Cette couverture dimensionnelle complète ne constitue pas une certification technique complète : les flux IDAT ne sont pas tous décodés et la transparence effective par pixel n'est pas vérifiée.

## 2. Inventaire par pack

| Pack | Fichiers totaux | PNG | TXT | Taille PNG cumulée |
|---|---:|---:|---:|---:|
| VanillaSunshine — Gen 4 | 235 | 234 | 1 | 4367513 octets |
| PurpleZaffre — Gen 4 | 496 | 495 | 1 | 2222503 octets |
| PurpleZaffre — Gen 5 | 336 | 335 | 1 | 1744235 octets |
| **Total** | **1 067** | **1 064** | **3** | **8334251 octets** |

### 2.1 VanillaSunshine — Gen 4

Sous-dossier racine : `gen4-vanillasunshine/`.

Classification des noms :
- 94 fichiers commençant par `NPC` ;
- 125 fichiers `trchar...` (classes de dresseurs selon la convention du pack) ;
- 8 variantes `boy_...` / `girl_...` (course, vélo, surf, pêche/offset selon les noms) ;
- 7 ressources d'objet/téléphone ;
- 1 fichier texte de crédits, hors index PNG.

Échantillons inspectés :
- `NPC 01.png` : 256 × 256, PNG 8 bits, color type 6 (RGBA) ;
- `trchar000.png` : 256 × 256, RGBA ;
- `boy_run.png`, `girl_bike.png`, `boy_surf.png` : 256 × 256, RGBA ;
- `boy_fish_offset.png` : **384 × 320**, RGBA ;
- `Object ball.png` : **128 × 128**, RGBA.

Le cas `boy_fish_offset.png` confirme qu'une dimension différente de 256 × 256 existe dans les variantes d'action de ce pack. La mesure exhaustive du lot restant de VanillaSunshine ajoute `girl_fish_offset.png` (384 × 320), `Object boulder.png` et `Object rock.png` (128 × 128 chacun) ; les autres fichiers de ce lot mesurent 256 × 256.

### 2.2 PurpleZaffre — Gen 4

495 PNG et 1 TXT. Répartition par sous-dossier :
- `All Official Overworlds/` : 334 fichiers ;
- `Animations & Others/` : 47 ;
- `Autotiles/` : 11 ;
- `DP Beta Overworlds/` : 28 ;
- `Zaffre's Overworlds/` : 75.

Détail des préfixes dans les familles principales :
- All Official : 282 `NPC...`, 17 `Object...`, 35 `Pokemon...` ;
- Zaffre's Overworlds : 69 `NPC...`, 6 `Pokemon...`.

Échantillons inspectés :
- `NPC_001_Ace_Trainer_M.png` : 256 × 256, RGBA ;
- `DP_Beta000.png` : 256 × 256, RGBA ;
- `NPC_Z01_Bird_Keeper_M.png` : 256 × 256, RGBA ;
- `AfterJumpDust.png` : **128 × 32**, RGBA ;
- `Flowers1.png` : **128 × 32**, RGBA ;
- `Object_Bag.png` : 256 × 256, RGBA.

Le pack n'est donc pas constitué uniquement de personnages humains : il inclut des sprites Pokémon, objets, effets et autotiles. Ces familles ne doivent pas être confondues avec des PNJ.

### 2.3 PurpleZaffre — Gen 5

335 PNG et 1 TXT :
- 259 noms préfixés `BW_` ;
- 70 noms préfixés `Pokemon_` ;
- 6 noms préfixés `Object_`.

Échantillons inspectés :
- `BW_001.png` et `BW_004_Youngster.png` : 256 × 256, RGBA ;
- `Pokemon_Zorua.png` : 256 × 256, RGBA ;
- `Object_Boulder_Unused.png` : **128 × 128**, RGBA.

Les 70 sprites `Pokemon_` ne sont pas des sprites humains. Les 6 fichiers `Object_` sont des ressources d'objet, pas des personnages.

### 2.4 Catégories prudentes sur l'ensemble des 1 064 PNG

La classification automatisée à partir des noms et sous-dossiers donne :

| Catégorie d'index | Nombre |
|---|---:|
| Personnage ou sprite humain probable | 865 |
| Sprite Pokémon non humain | 111 |
| Objet | 30 |
| Effet / animation / décor | 47 |
| Autotile / décor | 11 |
| **Total** | **1 064** |

Cette classification est une aide au tri, pas une validation sémantique de chaque image. Les 865 fichiers humains probables ne sont pas une sélection de personnages du scénario Sunset Arise. Les 199 autres fichiers doivent rester distincts des sprites humains dans tout futur inventaire d'exploration.

## 3. Dimensions et format réellement contrôlés

Les 1 064 PNG ont été récupérés individuellement depuis GitHub. Leur signature et leur en-tête IHDR ont été lus pour relever la largeur, la hauteur, la profondeur et le type de couleur. Les 1 064 fichiers mesurés sont des PNG 8 bits, color type 6 (RGBA), donc avec canal alpha. Pour 104 fichiers, un contrôle structurel supplémentaire des chunks jusqu'à IEND a été effectué ; les 960 autres ont fait l'objet du contrôle de signature et de l'en-tête IHDR uniquement.

| Dimensions | Nombre de fichiers mesurés |
|---|---:|
| 256 × 256 | 969 |
| 512 × 512 | 20 |
| 128 × 128 | 14 |
| 128 × 32 | 12 |
| 128 × 192 | 7 |
| 256 × 64 | 6 |
| 32 × 32 | 6 |
| 64 × 32 | 4 |
| 96 × 32 | 4 |
| 256 × 32 | 3 |
| 256 × 512 | 3 |
| 64 × 64 | 3 |
| 32 × 64 | 2 |
| 384 × 320 | 2 |
| 512 × 64 | 2 |
| 1024 × 1024 | 1 |
| 160 × 32 | 1 |
| 192 × 192 | 1 |
| 192 × 64 | 1 |
| 320 × 320 | 1 |
| 384 × 256 | 1 |
| 512 × 384 | 1 |

Huit cent soixante-six images uniques de l'échantillon ont été ouvertes visuellement. Elles couvrent des planches de personnages, des sprites Pokémon, des objets, des effets et des éléments de décor. Le canal alpha est présent dans les 1 064 fichiers mesurés ; cela ne prouve pas que chaque pixel de fond soit effectivement transparent. Les dimensions sont relevées pour les 1 064 PNG.

Pour les 104 fichiers ayant fait l'objet du contrôle structurel approfondi, le parcours de chunks confirme la présence de IEND et l'absence de dépassement de longueur déclaré par les chunks. Les 960 autres fichiers mesurés n'ont pas bénéficié de ce contrôle approfondi. **Aucun de ces contrôles n'est un décodage complet des flux IDAT ; ils ne constituent donc pas un test exhaustif de corruption PNG.**

## 4. Contrôle des doublons et de l'intégrité

- Les SHA de blobs Git ont été comparés pour les 1 077 fichiers du périmètre.
- Un seul groupe de contenu identique a été trouvé : les deux fichiers texte de crédit PurpleZaffre Gen 4 et Gen 5.
- **Aucun doublon binaire exact parmi les 1 064 PNG** selon les SHA Git.
- Le workflow d'import historique a validé les archives ZIP avant extraction et contrôlé le nombre de fichiers extraits.
- Cela ne remplace pas un décodage PNG complet des 1 064 fichiers. Cent quatre fichiers ont été téléchargés et examinés au niveau de leur structure de chunks PNG dans cette passe ; les 960 autres fichiers mesurés ont été contrôlés au niveau de la signature et de l'en-tête IHDR.
- **Limite de traçabilité :** le CSV actuel ne comporte pas de champ identifiant individuellement les 104 PNG soumis au contrôle des chunks. Le rapport consigne le nombre global, mais ne permet pas de retrouver de façon fiable les 104 chemins à partir du seul index. Ne pas interpréter ce contrôle comme une validation fichier par fichier consultable.

## 5. Catégorisation et prudence d'interprétation

Les catégories de l'index sont basées sur les noms et les sous-dossiers, non sur une attribution narrative :
- `personnage_ou_sprite_humain_probable` : noms NPC, trchar, BW, DP Beta ou boy/girl ;
- `sprite_pokemon_non_humain` : noms Pokemon ;
- `objet` : noms Object/phone ;
- `autotile_decor` et `effet_animation_decor` : sous-dossiers d'origine ;
- `incertain` : aucun classement prudent ne peut être établi à partir du nom.

Un nom de classe ou de personnage issu d'un jeu Pokémon existant ne prouve pas qu'il correspond à un personnage du scénario Sunset Arise. Aucun personnage du scénario n'a été choisi ni assigné.

## 6. Animations : observations et limites

Les échantillons de spritesheets humaines 256 × 256 montrent visuellement une organisation apparente en 4 colonnes × 4 rangées, soit des cellules candidates de 64 × 64. Cette structure reste une hypothèse de lecture, pas un mapping validé pour tous les fichiers. Les 483 premières entrées examinées comprennent des sprites humains, des objets, des sprites Pokémon, des effets et des autotiles. Plusieurs planches d'actions (notamment les variantes de Lucas, Dawn, Ethan et Lyra) n'occupent qu'une partie de la grille de 256 × 256 ; une grille de 16 cellules ne signifie donc pas que 16 frames sont présentes. Les ressources Pokémon de grande taille comprennent notamment des planches 512 × 512 et 1 024 × 1 024, et ne doivent pas être interprétées avec la même hypothèse de cellule que les personnages. Les noms identifient des variantes, mais pas l'ordre de lecture ni la cadence.

Les noms de VanillaSunshine identifient des variantes telles que `boy_run`, `girl_bike`, `boy_surf` et `boy_fish_offset`. Cela prouve la présence de fichiers portant ces noms, pas leur ordre de lecture, la cadence, le déclenchement, ni la correspondance exacte des directions. Les effets et autotiles ont des dimensions et organisations différentes.

Ne pas coder de lecteur d'animation à partir de ces seules observations.

## 7. Provenance et crédits

La notice `IMPORT_AND_CREDITS.md` distingue les trois packs et les crédits :
- VanillaSunshine Gen 4 : Neo-Spriteman, VanillaSunshine, PurpleZaffre, Maicerochico et AtomicReactor ;
- PurpleZaffre Gen 4 : PurpleZaffre ;
- PurpleZaffre Gen 5 : PurpleZaffre.

Les autorisations sont rapportées par le propriétaire du projet comme des permissions orales directes. Elles ne sont pas vérifiées juridiquement ou indépendamment par cet audit. Les crédits doivent être conservés. Aucune permission commerciale n'est documentée.

## 8. Échantillons visuels consultés

**1 012 fichiers uniques** ont été ouverts et examinés visuellement ; les noms et chemins exacts sont enregistrés dans `TECHNICAL_INDEX_IA2.csv`. Répartition par pack : PurpleZaffre Gen 4 : 495 ; VanillaSunshine Gen 4 : 234 ; PurpleZaffre Gen 5 : 283. Répartition par catégorie : 865 personnages/sprites humains probables, 59 Pokémon non humains, 30 objets, 47 effets/animations/décors et 11 autotiles/décors. Dans cette reprise, les entrées 862 à 1 011 (150 PNG) ont été récupérées en Base64 puis affichées avec succès ; 146 constituent de nouveaux échantillons visuels par rapport aux 866 précédemment recensés, quatre fichiers étant déjà comptés.

L'index comporte **22 familles de dimensions**. Les 1 012 échantillons visuels couvrent désormais **les 22 familles**, y compris la famille **192 × 192** (présente notamment dans une planche de personnage de la série Gen 3). Cette couverture ne valide pas à elle seule la structure de chaque fichier ni la transparence effective par pixel. L'échantillon couvre les trois packs et plusieurs catégories, mais il ne permet pas de conclure à la validation visuelle de toutes les dimensions ou structures.

Exemples représentatifs : `NPC_201_Dawn_bike.png`, `NPC_202_Dawn_run.png`, `boy_fish_offset.png`, `Beach1.png`, `SeaRock.png`, `Object_Plasma_Flag.png` et `Pokemon_Sudowoodo_Roadblock.png`.

## 9. Fichiers non modifiés et périmètre

Aucun PNG, TXT source, asset de combat, document de combat ou script de jeu n'a été modifié, converti, déplacé ou importé. Les deux livrables sont de nouveaux documents d'audit uniquement.

## 10. Contrôles restant nécessaires avant clôture complète

1. La mesure des dimensions, de la profondeur et du color type est terminée pour les 1 064 PNG ; effectuer le décodage complet des flux IDAT pour compléter la validation structurelle.
2. Décoder complètement chaque PNG pour repérer les fichiers corrompus ou anormalement encodés.
3. Vérifier la transparence effective et les bordures/cadrages pour chaque famille.
4. Inspecter des échantillons supplémentaires si les dimensions ou conventions observées révèlent de nouvelles familles.
5. Établir, à partir des sources d'origine, le mapping fiable des directions et des frames, sans extrapoler les conventions.
6. Confirmer le périmètre des droits avec les auteurs si une distribution différente ou commerciale est envisagée.

**Statut de la mission : inventaire et mesures dimensionnelles terminés pour 1 064/1 064 PNG (signature/IHDR) ; 104 ont en plus fait l'objet d'un contrôle structurel des chunks jusqu'à IEND et 1 012 PNG uniques ont été consultés visuellement. La récupération binaire via `fetch_file` en Base64 est opérationnelle. Le décodage exhaustif des flux IDAT pour les 1 064 fichiers et la mesure programmatique de la transparence effective par pixel restent ouverts. 52 PNG ne figurent pas encore dans l'échantillon visuel unique ; les 1 011 premières entrées consécutives sont désormais marquées dans l'index.
