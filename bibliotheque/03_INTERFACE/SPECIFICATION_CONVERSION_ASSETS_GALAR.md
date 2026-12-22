# Spécification de conversion — ressources graphiques Galar Montmoguri

## 1. Objectif et périmètre

Ce document établit la classification technique des fichiers BIN/PAL importés dans `assets/ui/galar/montmoguri/`, à partir de leur utilisation déclarée dans les sources publiques Montmoguri/pokeemerald-expansion.

Il s'agit d'une spécification documentaire pour préparer un futur portage navigateur/Android. **Aucun convertisseur n'est écrit ou exécuté ici, aucun fichier original n'est modifié et aucun code moteur n'est importé.**

Sources techniques consultées :
- Dépôt source : https://github.com/montmoguri/pokeemerald-expansion
- Branche `swsh_bag_menu` : https://github.com/montmoguri/pokeemerald-expansion/tree/swsh_bag_menu
- Branche `swsh_party_menu` : https://github.com/montmoguri/pokeemerald-expansion/tree/swsh_party_menu
- Branche `swsh_storage_system` : https://github.com/montmoguri/pokeemerald-expansion/tree/swsh_storage_system
- Branche `swsh_summary_screen` : https://github.com/montmoguri/pokeemerald-expansion/tree/swsh_summary_screen
- Branche `swsh_message_box` : https://github.com/montmoguri/pokeemerald-expansion/tree/swsh_message_box

## 2. Résultat central : deux catégories de BIN

Le suffixe `.bin` ne désigne pas un format unique. Les sources distinguent explicitement :

1. **Tilemaps compressées SmolTM** : les déclarations utilisent `INCGFX_U32("…", ".smolTM")`. Le Makefile associe `.smolTM` à l'outil `compresSmolTilemap` (variable `SMOLTM`). Ce sont donc des données de tilemap encodées avec ce compresseur spécifique, pas des images PNG et pas des tableaux bruts à afficher directement.
2. **Blocs binaires inclus tels quels** : les déclarations utilisent `INCBIN_U8` ou `INCBIN_U16`. Le code consomme alors les octets/valeurs directement, avec une interprétation déterminée par le code appelant. Il ne faut pas leur appliquer automatiquement le décompresseur SmolTM.

Le Makefile de la source montre la règle de génération `%.smolTM: % ; $(SMOLTM) $< $@`. Cela confirme le rôle du suffixe et l'outil dédié. Cela ne donne pas, à lui seul, le détail de chaque champ du format interne.

## 3. Matrice des 48 BIN importés

### A. Tilemaps SmolTM — 38 fichiers

| Famille | Fichiers | Interprétation source |
|---|---|---|
| Sac | `bag/swsh/bg2.bin`, `bg3.bin` | `INCGFX_U32`, suffixe `.smolTM` |
| Équipe | `party_menu/swsh/bg_main.bin`, `bg_scroll.bin` | `INCGFX_U32`, suffixe `.smolTM` |
| PC | `pokemon_storage/swsh/bg1.bin`, `bg2.bin`, `mon_info.bin` | `INCGFX_U32`, suffixe `.smolTM` |
| Wallpapers PC | les 20 `.bin` du dossier `pokemon_storage/swsh/wallpapers/` | `INCGFX_U32`, suffixe `.smolTM` |
| Résumé Pokémon | `summary_screen/swsh/bg2.bin`, `bg3.bin`, `page_info.bin`, `page_skills.bin`, `page_battle_moves.bin`, `page_contest_moves.bin`, `page_conditions.bin`, `page_memo.bin`, `box_held_item.bin`, `box_ability.bin`, `box_dynamax.bin` | `INCGFX_U32`, suffixe `.smolTM` |

**Total : 38 fichiers SmolTM.** Les fichiers de 2 048 octets sont des exemples de cette famille, mais la taille n'est pas le critère d'identification : c'est la déclaration source `.smolTM` qui tranche.

### B. Blocs inclus bruts — 10 fichiers

| Famille | Fichier | Déclaration source | Interprétation à conserver |
|---|---|---|---|
| Sac | `frame_money.bin` | `INCBIN_U8` | octets de tilemap/fragment consommés par le code du sac |
| Sac | `frame_price.bin` | `INCBIN_U8` | octets de tilemap/fragment consommés par le code du sac |
| Sac | `party_slots.bin` | `INCBIN_U8` | octets de tilemap/fragment consommés par le code du sac |
| Équipe | `slot.bin`, `slot_empty.bin` | `INCBIN_U8` | données de disposition de tuiles pour les cases |
| Équipe | `move.bin`, `move_empty.bin` | `INCBIN_U8` | données de disposition de tuiles pour les capacités |
| Équipe | `ability_box.bin` | `INCBIN_U8` | données de disposition de tuiles pour le cadre talent |
| PC | `choose_box_menu.bin` | `INCBIN_U8` | tilemap du menu de sélection de boîte |
| Dialogue | `message_box.bin` | `INCBIN_U8` | données brutes utilisées par la fenêtre de dialogue |

**Total : 10 fichiers inclus bruts.** La documentation ne transforme pas ces blocs en PNG : leurs dimensions, ordre des valeurs et règles de palette doivent être établis à partir des constantes et fonctions qui les consomment.

## 4. Traitement des PAL

Les palettes de marquages du PC et du résumé sont déclarées dans les sources avec `INCGFX_U16(..., ".gbapal")`. Le fichier `std_menu.pal` doit rester associé à son usage d'origine ; ne pas le confondre avec les deux palettes de marquages.

Les trois fichiers PAL du dépôt restent conservés tels quels. La conversion vers une représentation web (tableau RGB/RGBA ou CSS) exigera de préserver :
- l'ordre exact des entrées ;
- les valeurs de couleur ;
- l'association palette/ressource ;
- les éventuelles différences entre modules.

Les deux palettes de marquages PC et résumé ne doivent pas être fusionnées.

## 5. Pipeline futur recommandé

1. **Lecture seule des sources** : conserver les originaux et leurs empreintes SHA.
2. **Conversion SmolTM dédiée** : utiliser une implémentation documentée du format SmolTM ou un convertisseur indépendant validé. Ne pas supposer qu'un décompresseur LZ77 standard sait lire SmolTM.
3. **Blocs bruts** : parser séparément les tableaux `U8` et, si d'autres ressources en révèlent, les tableaux `U16`; documenter leur largeur, hauteur, ordre et sémantique avant conversion.
4. **Palettes** : convertir les couleurs en gardant indices et associations, sans fusion.
5. **Assemblage de référence** : reconstituer chaque écran en reliant tilemap, planche de tuiles PNG et palette correspondante.
6. **Comparaison visuelle** : comparer le rendu reconstruit à la capture de démonstration de référence, en vérifiant alignement, transparence, couleurs et absence de décalage d'index.
7. **Export web/Android** : seulement après validation, produire des formats adaptés (par exemple PNG optimisés et données structurées JSON), sans écraser les fichiers sources.

## 6. Tests d'acceptation obligatoires avant toute conversion intégrée

- Décompression SmolTM déterministe : même entrée, même sortie à chaque exécution.
- Vérification des dimensions et du nombre de cellules de tilemap.
- Tous les indices de tuiles et de palettes doivent être valides.
- Aucun débordement de tuile, inversion d'ordre ou perte de transparence.
- Comparaison pixel à pixel lorsque la reconstruction vise une correspondance exacte.
- Test sur au moins un échantillon de chaque famille : sac, équipe, PC, wallpaper, résumé.
- Les blocs bruts U8 sont testés indépendamment des blocs SmolTM.
- Les originaux sont inchangés après le pipeline.

## 7. État et limites actuels

- **38/48 BIN** : type SmolTM identifié par les déclarations source.
- **10/48 BIN** : blocs inclus bruts U8 identifiés ; leur sémantique fine reste liée au code appelant.
- **3/3 PAL** : fichiers conservés et classés ; association et conversion colorimétrique à contrôler séparément.
- Aucun format interne SmolTM n'a été réimplémenté ou décodé ici.
- Aucun écran complet n'a été reconstruit.
- Aucun moteur, plugin, script ou exécutable du projet source n'a été importé.

La prochaine étape documentaire est d'examiner le code de l'outil `compresSmolTilemap` et les fonctions qui consomment les blocs U8, afin de spécifier les champs/dimensions sans importer le code moteur du projet source.
