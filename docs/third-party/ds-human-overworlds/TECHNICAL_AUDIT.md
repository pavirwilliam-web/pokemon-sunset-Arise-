# Audit technique préliminaire — sprites overworld Nintendo DS

Date : 20 décembre 2026  
Dépôt : [Pokémon Sunset Arise](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-)  
Import : [commit 995e07bd55ebe4b1a38c33cefdbf631be839f117](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/commit/995e07bd55ebe4b1a38c33cefdbf631be839f117)  
Workflow réussi : [run 50625889539](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50625889539)

## 1. Résultat vérifié dans GitHub

L'arbre Git récursif complet a été vérifié et n'était pas tronqué. Le dossier `assets/characters/overworld/ds/source-packs/` contient :

| Collection | Fichiers totaux | PNG | TXT |
|---|---:|---:|---:|
| VanillaSunshine — Gen 4 | 235 | 234 | 1 |
| PurpleZaffre — Gen 4 | 496 | 495 | 1 |
| PurpleZaffre — Gen 5 | 336 | 335 | 1 |
| **Total** | **1 067** | **1 064** | **3** |

Ces nombres comptent les fichiers Git (blobs), pas les dossiers. Les dossiers et sous-dossiers ne sont pas inclus dans les 1 067.

## 2. Structure des collections

### VanillaSunshine — Gen 4 (HGSS/DPPt)

234 PNG et `CREDITS.txt`. Les noms présents comprennent :
- `NPC 01.png` à `NPC 90.png` avec quelques variantes numérotées ;
- plusieurs fichiers `trchar...` pour les classes de dresseurs ;
- `boy_run.png`, `girl_run.png`, `boy_bike.png`, `girl_bike.png`, `boy_surf.png`, `girl_surf.png`, `boy_fish_offset.png`, `girl_fish_offset.png` ;
- objets (`Object ball`, `Object boulder`, `Object rock`, `Object tree 1`) et éléments de téléphone.

Les noms suggèrent une couverture des protagonistes et de certaines animations spéciales, mais ils ne suffisent pas à certifier que toutes les animations, personnages et variantes attendus sont présents.

### PurpleZaffre — Gen 4 (HGSS/DPPt)

495 PNG et un fichier de crédits, conservés dans les sous-dossiers d'origine :

| Sous-dossier | PNG |
|---|---:|
| All Official Overworlds | 334 |
| Animations & Others | 47 |
| Autotiles | 11 |
| DP Beta Overworlds | 28 |
| Zaffre's Overworlds | 75 |
| **Total PNG** | **495** |

Le dossier contient donc plus que des sprites humains : effets, autotiles et autres éléments sont également inclus. Les sous-dossiers sont laissés intacts afin de préserver la provenance et les regroupements d'origine.

### PurpleZaffre — Gen 5 (BW/B2W2)

335 PNG et un fichier de crédits. Préfixes observés :
- 259 fichiers `BW_...` ;
- 70 fichiers `Pokemon_...` ;
- 6 fichiers `Object_...`.

Les fichiers `Pokemon_...` sont des sprites de Pokémon et non des personnages humains. Les fichiers `Object_...` sont des objets. Le nombre de fichiers `BW_...` ne doit pas être interprété directement comme un nombre de personnages distincts : des variantes et ressources associées peuvent exister.

## 3. Contrôle visuel effectué

Les images suivantes ont été ouvertes depuis le dépôt GitHub :
- VanillaSunshine : `NPC 01.png`, `boy_run.png`, `girl_bike.png` ;
- PurpleZaffre Gen 4 : `NPC_001_Ace_Trainer_M.png`, `DP_Beta000.png`, `NPC_Z01_Bird_Keeper_M.png`, `AfterJumpDust.png`, `Flowers1.png` ;
- PurpleZaffre Gen 5 : `BW_001.png`, `BW_004_Youngster.png`, `Pokemon_Zorua.png`.

Les exemples de spritesheets de personnages contrôlés mesurent **256 × 256 pixels**. Ils montrent une grille apparente de **4 colonnes × 4 rangées**, soit des cellules de **64 × 64 pixels**. Les rangées correspondent visuellement à des orientations/vues différentes et les colonnes à des poses successives. Les effets et autotiles ont une organisation différente.

### Ce qui n'est pas encore établi

- le mapping exact entre chaque rangée et les directions haut/bas/gauche/droite ;
- l'ordre exact des frames et leur cadence d'animation ;
- les frames à utiliser pour l'idle, la marche, la course, le vélo, le surf, la pêche et les interactions ;
- les exceptions selon les personnages, les objets ou les catégories ;
- la compatibilité exacte des cellules 64 × 64 avec le format de tuile du futur moteur ;
- l'exhaustivité des listes de personnages HGSS, DPPt, BW et B2W2.

Il ne faut donc pas encore coder un lecteur d'animation sur la seule base de l'apparence des grilles.

## 4. Intégrité, doublons et préservation

- Les trois archives ont été validées comme ZIP par le workflow avant extraction.
- Le script a vérifié les chemins d'extraction et le nombre de fichiers extraits par rapport au nombre de membres des archives.
- Les arborescences et noms d'origine ont été conservés.
- Aucun redimensionnement, renommage, recoloration, découpage ou conversion n'a été appliqué.
- La comparaison des SHA Git des 1 067 fichiers ne trouve qu'un seul groupe de contenu identique : les deux fichiers texte de crédit PurpleZaffre Gen 4 et Gen 5. Aucun doublon binaire de sprite PNG n'a été relevé dans cet inventaire.

## 5. Conclusion et prochaines étapes

**Import : terminé. Audit : préliminaire. Intégration moteur : non commencée.**

Prochaines tâches recommandées :
1. établir un inventaire visuel systématique par catégorie et par pack ;
2. établir la matrice de couverture des personnages HGSS/DPPt et BW/B2W2 ;
3. relever les dimensions de toutes les images et les exceptions de format ;
4. déterminer le mapping des directions et frames à partir des conventions d'origine ou de métadonnées fiables ;
5. tester un personnage de chaque pack dans un prototype de lecture d'images, après choix explicite du moteur ;
6. ne jamais fusionner les styles Gen 4 et Gen 5 ni modifier les archives sources.

## 6. Crédits et périmètre des autorisations

Les crédits et la provenance des trois archives sont détaillés dans [IMPORT_AND_CREDITS.md](IMPORT_AND_CREDITS.md). Les autorisations de republication sont celles rapportées oralement par le propriétaire du projet ; elles n'ont pas été vérifiées indépendamment par cet audit. Le périmètre rapporté est limité à un jeu de fan gratuit et non lucratif, avec attribution obligatoire. Aucune utilisation commerciale n'est couverte.
