# Audit technique IA2 — sprites humains DS (passe instrumentée)

Date : 20 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Mission : deuxième mission IA2 définie dans `docs/coordination/AI_WORK_SPLIT.md`.  
Périmètre source : `assets/characters/overworld/ds/source-packs/`  
Livrables : `TECHNICAL_AUDIT_IA2.md` et `TECHNICAL_INDEX_IA2.csv`.

## 1. Résultat et niveau d'achèvement

L'arbre Git complet a été lu (`truncated=false`). Il contient 1 067 fichiers dans le périmètre : **1 064 PNG et 3 TXT**. Les 1 064 PNG ont chacun une ligne dans l'index, avec chemin, pack, sous-dossier, taille Git, SHA de blob et classification prudente.

**Important : l'index est complet pour l'identification des fichiers, mais la mesure binaire de toutes les dimensions n'est pas terminée.** Dix-sept PNG ont été téléchargés en base64 depuis GitHub, leur en-tête PNG a été décodé et leurs dimensions réelles relevées. Les autres lignes portent explicitement `non_mesure`; aucune dimension n'est extrapolée. L'audit est donc une passe instrumentée partielle, et non une certification technique complète des 1 064 images.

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

Le cas `boy_fish_offset.png` confirme qu'une dimension différente de 256 × 256 existe dans les variantes d'action de ce pack.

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

## 3. Dimensions et format réellement contrôlés

Dix-sept fichiers ont été téléchargés individuellement depuis le dépôt et leur en-tête PNG contrôlé. Résumé des dimensions observées dans cet échantillon :

| Dimensions | Nombre d'échantillons |
|---|---:|
| 256 × 256 | 12 |
| 384 × 320 | 1 |
| 128 × 128 | 2 |
| 128 × 32 | 2 |

Les 17 échantillons sont des PNG 8 bits, color type 6 (RGBA), donc avec canal alpha. L'affichage des échantillons confirme visuellement des fonds transparents. Ce résultat ne prouve pas que les 1 064 PNG ont tous la même profondeur, le même color type ou une transparence effectivement utilisée.

Le CSV donne la dimension et le type PNG uniquement pour les 17 échantillons ouverts. Les autres dimensions, profils colorimétriques, présence de canal alpha, corruption de données IDAT et transparence effective restent à mesurer.

## 4. Contrôle des doublons et de l'intégrité

- Les SHA de blobs Git ont été comparés pour les 1 067 fichiers du périmètre.
- Un seul groupe de contenu identique a été trouvé : les deux fichiers texte de crédit PurpleZaffre Gen 4 et Gen 5.
- **Aucun doublon binaire exact parmi les 1 064 PNG** selon les SHA Git.
- Le workflow d'import historique a validé les archives ZIP avant extraction et contrôlé le nombre de fichiers extraits.
- Cela ne remplace pas un décodage PNG complet des 1 064 fichiers. Seuls les 17 échantillons ont été téléchargés et examinés au niveau de leur en-tête PNG dans cette passe.

## 5. Catégorisation et prudence d'interprétation

Les catégories de l'index sont basées sur les noms et les sous-dossiers, non sur une attribution narrative :
- `personnage_ou_sprite_humain_probable` : noms NPC, trchar, BW, DP Beta ou boy/girl ;
- `sprite_pokemon_non_humain` : noms Pokemon ;
- `objet` : noms Object/phone ;
- `autotile_decor` et `effet_animation_decor` : sous-dossiers d'origine ;
- `incertain` : aucun classement prudent ne peut être établi à partir du nom.

Un nom de classe ou de personnage issu d'un jeu Pokémon existant ne prouve pas qu'il correspond à un personnage du scénario Sunset Arise. Aucun personnage du scénario n'a été choisi ni assigné.

## 6. Animations : observations et limites

Les échantillons de spritesheets humaines 256 × 256 montrent visuellement une organisation apparente en 4 colonnes × 4 rangées, soit des cellules candidates de 64 × 64. Cette structure reste une hypothèse de lecture, pas un mapping validé pour tous les fichiers.

Les noms de VanillaSunshine identifient des variantes telles que `boy_run`, `girl_bike`, `boy_surf` et `boy_fish_offset`. Cela prouve la présence de fichiers portant ces noms, pas leur ordre de lecture, la cadence, le déclenchement, ni la correspondance exacte des directions. Les effets et autotiles ont des dimensions et organisations différentes.

Ne pas coder de lecteur d'animation à partir de ces seules observations.

## 7. Provenance et crédits

La notice `IMPORT_AND_CREDITS.md` distingue les trois packs et les crédits :
- VanillaSunshine Gen 4 : Neo-Spriteman, VanillaSunshine, PurpleZaffre, Maicerochico et AtomicReactor ;
- PurpleZaffre Gen 4 : PurpleZaffre ;
- PurpleZaffre Gen 5 : PurpleZaffre.

Les autorisations sont rapportées par le propriétaire du projet comme des permissions orales directes. Elles ne sont pas vérifiées juridiquement ou indépendamment par cet audit. Les crédits doivent être conservés. Aucune permission commerciale n'est documentée.

## 8. Échantillons visuels consultés

- VanillaSunshine : `NPC 01.png`, `trchar000.png`, `boy_run.png`, `girl_bike.png`, `boy_surf.png`, `boy_fish_offset.png`, `Object ball.png`.
- PurpleZaffre Gen 4 : `NPC_001_Ace_Trainer_M.png`, `DP_Beta000.png`, `NPC_Z01_Bird_Keeper_M.png`, `AfterJumpDust.png`, `Flowers1.png`, `Object_Bag.png`.
- PurpleZaffre Gen 5 : `BW_001.png`, `BW_004_Youngster.png`, `Pokemon_Zorua.png`, `Object_Boulder_Unused.png`.

## 9. Fichiers non modifiés et périmètre

Aucun PNG, TXT source, asset de combat, document de combat ou script de jeu n'a été modifié, converti, déplacé ou importé. Les deux livrables sont de nouveaux documents d'audit uniquement.

## 10. Contrôles restant nécessaires avant clôture complète

1. Mesurer les dimensions, la profondeur, le color type et les chunks PNG des 1 047 fichiers restants.
2. Décoder complètement chaque PNG pour repérer les fichiers corrompus ou anormalement encodés.
3. Vérifier la transparence effective et les bordures/cadrages pour chaque famille.
4. Inspecter des échantillons supplémentaires si les dimensions ou conventions observées révèlent de nouvelles familles.
5. Établir, à partir des sources d'origine, le mapping fiable des directions et des frames, sans extrapoler les conventions.
6. Confirmer le périmètre des droits avec les auteurs si une distribution différente ou commerciale est envisagée.

**Statut de la mission : livrables d'inventaire publiés en version partielle instrumentée ; la mesure exhaustive des dimensions et la validation complète des images restent ouvertes.**
