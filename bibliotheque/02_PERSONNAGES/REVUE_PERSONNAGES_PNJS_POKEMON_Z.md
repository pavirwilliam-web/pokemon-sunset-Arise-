# Revue des personnages, PNJ et sprites de monde Pokémon Z

Contrôle du 22 décembre 2026 à partir de `assets/pokemon-z/IMPORT_MANIFEST.json` et de `bibliotheque/INVENTAIRE_COPIES_PHYSIQUES.json`.

## 1. Fichiers du dossier Characters

Les **16 fichiers** de `assets/pokemon-z/characters/` sont tous copiés dans :

`bibliotheque/02_PERSONNAGES/fichiers/pokemon-z-characters/`

| Fichier | Dimensions | Lecture prudente |
|---|---:|---|
| `alquimistaOW.png` | 240×256 | personnage / spritesheet overworld probable |
| `alquimista2OW.png` | 240×256 | copie binaire exacte du fichier précédent |
| `arlequina.png` | 256×256 | personnage, rôle à identifier |
| `druidaFicus.png` | 272×288 | personnage / variante à identifier |
| `druidaFicus2.png` | 272×288 | variante à identifier |
| `druidaFicus3.png` | 320×248 | variante ou ressource associée à identifier |
| `druidaow.png` | 272×288 | personnage overworld probable |
| `druidaow2.png` | 272×288 | variante |
| `druidaow3.png` | 272×288 | variante |
| `druidaow4.png` | 272×288 | copie binaire exacte de `druidaow.png` |
| `guijarros.png` | 256×256 | personnage / rôle à identifier |
| `guiri.png` | 240×256 | personnage / rôle à identifier |
| `luigiow.png` | 256×256 | personnage overworld probable |
| `roquitafuerza.png` | 128×128 | petite ressource de personnage ou d'événement à identifier |
| `tropasCaballeria.png` | 512×768 | planche de sprites de troupe probable |
| `tropasCaballeriaEn.png` | 512×768 | variante linguistique / ressource associée probable |

Les dimensions et noms de fichiers ne suffisent pas à confirmer le nombre d'images d'animation, leur découpage ni le rôle scénaristique. Le champ `frames` du manifeste est à 1 pour ces PNG ; cela signifie seulement qu'il s'agit d'images PNG simples du point de vue du conteneur, pas qu'elles ne contiennent pas plusieurs poses sur une planche.

## 2. Doublons exacts détectés dans Characters

Deux paires ont exactement la même empreinte SHA-256 :

- `alquimistaOW.png` = `alquimista2OW.png`
- `druidaow.png` = `druidaow4.png`

Résultat : 16 chemins, 14 contenus binaires uniques. Les quatre chemins sont conservés dans la bibliothèque et dans le manifeste, car les noms peuvent être référencés séparément par le jeu source.

Comparaison avec les **3 793 autres fichiers** déjà inventoriés dans la catégorie `02_PERSONNAGES` : aucune correspondance SHA-256 exacte n'a été trouvée. Cela écarte les copies binaires identiques, mais pas les ressemblances visuelles ou les personnages équivalents dessinés différemment.

## 3. Ressources dans world/Characters

Les **66 fichiers** de `assets/pokemon-z/world/Characters/` sont tous copiés dans :

`bibliotheque/04_TILESETS/fichiers/pokemon-z-world/Characters/`

Répartition fonctionnelle déduite des noms :

- **63 variantes de baies et d'arbres à baies** : les fichiers `berrytree*BERRY.png` ;
- **3 états de plantation** : `berrytreedamp.png`, `berrytreedry.png`, `berrytreeplanted.png` ;
- **1 personnage / événement de carte nommé** : `crisantoTSMapa.png`.

Correction de comptage : les 66 fichiers se répartissent précisément en **62 variantes de baies**, **3 états de plantation** et **1 ressource nommée Crisanto**. Les arbres à baies sont des objets animés ou événements de carte potentiels, pas des PNJ humains. `crisantoTSMapa.png` est à examiner comme personnage de carte, mais son identité de protagoniste n'est pas établie.

Aucun de ces 66 fichiers n'est déplacé dans la catégorie PNJ : leur emplacement actuel dans les ressources de monde est cohérent avec leur rôle présumé.

## 4. Protagonistes : résultat actuel

**Aucun sprite de protagoniste masculin ou féminin n'est identifié avec certitude dans les fichiers extraits de ce lot.**

La recherche de noms explicites (`player`, `protagonist`, `hero`, `trainer`, `rival`, `npc`, etc.) dans l'arborescence extraite ne révèle pas de dossier séparé contenant les sprites des protagonistes. Les deux images `trainercardA.png` et `trainercardB.png` sont des images d'interface de cartes dresseur ; elles ne sont pas certifiées comme sprites overworld. `trainer024-2.png` est un battler auxiliaire dans le lot Pokémon et n'est pas confirmé comme protagoniste. Aucun de ces fichiers n'est reclassé comme sprite de héros sans preuve.

Le dossier extrait `characters/` paraît contenir des personnages spécifiques et des troupes, mais le rôle exact de chaque sprite doit être confirmé par examen visuel et par les données de cartes/événements du jeu source. Le protagoniste peut être référencé sous un nom de fichier inattendu ou se trouver dans une autre archive/source non comprise dans l'extraction actuelle.

## 5. Décision de sélection

- Garder les 16 fichiers de `characters/` comme **candidats personnages/PNJ** ; ne pas les rejeter sur le seul nom.
- Garder les 66 fichiers de `world/Characters/` comme ressources de carte/événements ; ne pas les confondre avec les sprites PNJ humains.
- Conserver les deux paires de doublons exacts sous leurs chemins originaux ; ne pas faire de suppression.
- Ne pas marquer les protagonistes comme récupérés : leur présence n'est pas prouvée.
- Le propriétaire accepte de clôturer cette étape avec les personnages déjà récupérés ; l'absence de protagonistes identifiés n'est pas bloquante. Une recherche complémentaire pourra être rouverte seulement si de nouvelles ressources source deviennent disponibles.

## 6. État de la revue

| Contrôle | Résultat |
|---|---|
| 16 fichiers Characters copiés | Oui |
| 66 fichiers world/Characters copiés | Oui |
| Doublons exacts Characters | 2 paires |
| Doublons exacts avec la bibliothèque personnages existante | 0 |
| Protagonistes confirmés | 0 à ce stade |
| Toutes les animations et poses décodées | Non |
| Exhaustivité de tous les PNJ du jeu source | Non démontrée, mais non bloquante pour clôturer cette étape |

Aucun fichier source ni aucune copie physique n'a été supprimé ou remplacé.

## 7. Clôture de l'étape Personnages

Décision du propriétaire : les personnages déjà trouvés et copiés suffisent pour passer à la suite. La récupération des protagonistes n'est pas une condition de sortie. Les **16 fichiers** de `characters/` sont donc acceptés dans la bibliothèque en l'état ; les **66 ressources** de `world/Characters/` restent dans les ressources de monde. Cette clôture ne prétend pas que tous les personnages du jeu source ont été retrouvés.

## 7. Extraction ciblée supplémentaire — Graphics/Characters

Une extraction ciblée de `Pokemon Z v2.19/Graphics/Characters` ajoute un lot distinct des 16/17 personnages nommés du dossier source racine :

- 67 PNG présents dans le dossier ciblé.
- 31 fichiers associés aux 17 Pokémon originaux (normaux, shiny, variantes Constellar et alias Auretosk) ; leur inventaire et leur validation sont référencés dans la catégorie `01_POKEMON`.
- 36 fichiers de personnages humains : 30 feuilles de déplacement pour les deux protagonistes (course, vélo, surf, pêche et pêche en surf, avec trois variantes chacune) et six sprites de dresseurs `trchar000` à `trchar005`.
- Les 36 fichiers humains ont été retrouvés dans les deux chemins de copie de la bibliothèque Personnages ; les empreintes SHA-1 GitHub correspondent à la source pour les 36 fichiers et les deux copies sont identiques.
- Six variantes de plongée attendues ne sont pas présentes : `boy_dive_offset`, `girl_dive_offset`, `boy_dive_offset1`, `girl_dive_offset1`, `boy_dive_offset2`, `girl_dive_offset2`.

Le statut est **récupéré et intégrité vérifiée**, mais pas encore **visuellement validé ou intégré**. Les suffixes de fichiers et les dimensions ne suffisent pas à établir le découpage des frames, les timings ou la correspondance exacte avec les contrôles du jeu cible. Voir [le rapport d'extraction ciblée](EXTRACTION_CIBLEE_PROTAGONISTES_POKEMON_Z.md) et [les métadonnées des sprites Pokémon personnalisés](../01_POKEMON/CUSTOM_POKEMON_SPRITE_IMAGE_METADATA.md).
