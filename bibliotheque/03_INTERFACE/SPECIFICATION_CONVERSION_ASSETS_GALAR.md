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


## 8. Structure interne SmolTM — analyse du code source

Le code de `tools/compresSmol/` permet maintenant de décrire le format au niveau des champs et de l'algorithme. Cette analyse est statique : aucun fichier BIN du jeu n'a encore été passé dans un décodeur indépendant.

### 8.1 En-tête

Le tilemap compressé commence par deux mots de 32 bits :

| Champ | Bits / emplacement | Signification |
|---|---|---|
| Mot 0, bits 0–3 | 4 bits | mode ; la valeur `8` correspond à `IS_TILEMAP` |
| Mot 0, bits 4–17 | 14 bits | taille du tilemap décompressé, en octets |
| Mot 0, bits 18–31 | 14 bits | nombre de symboles 16 bits stockés dans le flux |
| Mot 1 | 32 bits | nombre d'octets du flux d'instructions |

Le tilemap source est lu comme une suite de valeurs `u16`. La taille annoncée dans l'en-tête est donc en octets ; le nombre de cellules attendues est cette taille divisée par deux.

### 8.2 Corps compressé et reconstruction

Après les deux mots d'en-tête :
1. les symboles `u16` sont écrits en little-endian, deux par mot de 32 bits ;
2. si leur nombre est impair, l'espace restant du dernier mot est un remplissage d'alignement ;
3. le flux d'instructions suit, empaqueté par groupes de quatre octets dans des mots de 32 bits.

Le flux d'instructions décrit soit :
- une séquence littérale : longueur d'instruction égale à zéro, puis nombre de symboles littéraux ;
- une copie rétrospective : un symbole initial, une longueur de répétition et un décalage vers une séquence déjà reconstruite.

Les champs longueur et décalage sont encodés en octets à 7 bits utiles ; le bit haut indique qu'un octet de continuation suit. Après reconstruction des symboles, le décodeur applique une somme cumulative des deltas de numéros de tuiles (arithmétique sur 16 bits). La séquence obtenue doit retrouver exactement le nombre de cellules annoncé.

**Conséquence :** SmolTM n'est pas simplement du LZ77 standard. Il combine un flux de symboles 16 bits, des instructions de copie/littéraux et un codage delta propre aux numéros de tuiles. Il faut respecter l'ordre des sections, l'alignement et l'arithmétique 16 bits.

### 8.3 Limite de l'outil fourni

Le Makefile compile deux exécutables distincts : `compresSmol` et `compresSmolTilemap`. Le programme `mainTiles.cpp` de `compresSmolTilemap` expose la compression d'un tilemap et vérifie en interne que la reconstruction correspond aux données d'origine. Le mode `-d` visible dans `compresSmol.cpp` appartient à l'autre exécutable ; il ne constitue pas une commande de décompression du format SmolTM tilemap. Il ne faut donc pas le lancer sur nos 38 fichiers en supposant qu'il les décodera correctement.

Le code source contient toutefois la logique de reconstruction et le contrôle de fidélité du tilemap. Une implémentation indépendante reste nécessaire pour notre pipeline web/Android ; elle devra être testée sur des entrées de référence avant toute conversion des ressources du jeu.

## 9. Dimensions et rôle confirmés des blocs U8

Les déclarations `INCBIN_U8` et les fonctions appelantes donnent maintenant les dimensions suivantes pour plusieurs blocs :

| Fichier | Usage et dimensions côté source | État |
|---|---|---|
| Sac `frame_money.bin` | 54 octets ; la fonction copie une grille de 12 × 3 valeurs (36 premières entrées), position (0, 0) | zone affichée confirmée ; 18 octets supplémentaires non expliqués par cet appel |
| Sac `frame_price.bin` | 75 octets ; la fonction copie une grille de 10 × 5 valeurs (50 premières entrées), position (0, 4) | zone affichée confirmée ; 25 octets supplémentaires non expliqués par cet appel |
| Sac `party_slots.bin` | 216 octets ; grille de 8 × 3 valeurs par emplacement, soit une capacité brute de neuf grilles ; départ colonne 1, rangée 1 | dimensions d'une grille et capacité brute confirmées ; limite active à vérifier selon le mode |
| Équipe `slot.bin` | 42 octets ; fond de case Pokémon de 14 × 3 tuiles | dimensions confirmées |
| Équipe `slot_empty.bin` | 42 octets ; fond de case vide de 14 × 3 tuiles | dimensions confirmées |
| Équipe `move.bin` | 28 octets ; fond d'une capacité de 14 × 2 tuiles | dimensions confirmées |
| Équipe `move_empty.bin` | 28 octets ; fond d'une capacité vide de 14 × 2 tuiles | dimensions confirmées |
| Équipe `ability_box.bin` | 52 octets ; cadre du talent de 13 × 4 tuiles dans l'affichage standard ; largeur également utilisée par l'affichage en combat | dimensions confirmées pour l'affichage standard |
| PC `choose_box_menu.bin` | 72 octets ; 9 colonnes × 8 rangées, position colonne 14, rangée 7 | dimensions et position confirmées |
| Dialogue `message_box.bin` | 84 octets ; inclusion brute identifiée dans le paquet importé | usage/dimensions à confirmer dans la fonction consommatrice |

Les blocs de l'équipe sont copiés comme des grilles de numéros de tuiles vers les fenêtres ; ils ne sont pas des images pixel autonomes. Les deux cadres du sac sont transmis à une fonction qui dessine une grille rectangulaire, et le panneau d'équipe réutilise la même petite grille pour chaque membre.

Les tailles ont été mesurées sur les fichiers présents dans le dépôt du jeu. Attention : pour les deux cadres du sac, les tableaux font respectivement 54 et 75 octets alors que la fonction de dessin ne lit que 36 et 50 entrées. Les octets excédentaires ne sont pas expliqués par cet appel et doivent être conservés, sans leur attribuer un sens supposé. Le panneau `party_slots.bin` contient 216 octets, soit neuf grilles de 8 × 3 ; le nombre réellement affiché dépend du mode et reste à contrôler. Les données U8 ne doivent donc pas être converties en PNG sans leur planche de tuiles et sans reconstruire les attributs de palette utilisés par le moteur. Le PC conserve une largeur fixe de neuf cases pour ce menu ; avec le fichier actuel de 72 octets, la hauteur calculée est de huit rangées.

## 10. Décisions de conversion mises à jour

- SmolTM : écrire un décodeur indépendant fondé sur l'en-tête, les flux de symboles/instructions et le delta des numéros de tuiles ; conserver une sortie de tilemap `u16` avant assemblage visuel.
- Blocs U8 : parser comme données de tilemap/indices, jamais comme pixels. Appliquer les dimensions confirmées ci-dessus et conserver les dimensions non confirmées comme inconnues jusqu'à mesure/inspection.
- PC : mesurer la taille réelle de `choose_box_menu.bin` pour calculer sa hauteur ; ne pas la supposer.
- Dialogue : ne pas attribuer arbitrairement une fonction ou une dimension à `message_box.bin` tant que le lien avec son consommateur n'est pas établi.
- Validation : comparer le tilemap reconstruit à une décompression de référence et vérifier la composition avec la planche PNG et sa palette. Aucun export converti n'est autorisé avant cette validation.


## 11. État et limites actuels

- **38/48 BIN** : type SmolTM identifié par les déclarations source.
- **10/48 BIN** : blocs inclus bruts U8 identifiés ; leur sémantique fine reste liée au code appelant.
- **3/3 PAL** : fichiers conservés et classés ; association et conversion colorimétrique à contrôler séparément.
- La structure interne SmolTM est désormais décrite au niveau du code source (en-tête, flux, delta) ; aucun décodeur indépendant n'a encore été exécuté sur les 38 fichiers.
- Les dimensions de plusieurs blocs U8 sont confirmées ; la sémantique du bloc dialogue reste à établir ; les longueurs des blocs U8 sont désormais mesurées.
- Aucun écran complet n'a été reconstruit.
- Aucun moteur, plugin, script ou exécutable du projet source n'a été importé.

La prochaine étape est de mesurer les fichiers U8 concernés et de préparer un test indépendant de décompression SmolTM sur un échantillon, sans importer le code moteur du projet source ni modifier les originaux.

## 12. Enquête complémentaire — bloc dialogue `message_box.bin`

L'inspection de la branche source `swsh_message_box` du projet Montmoguri a permis de distinguer le bloc brut `graphics/text_window/message_box.bin` des véritables ressources graphiques de la fenêtre.

### 12.1 Éléments confirmés

- `message_box.bin` existe dans `graphics/text_window/` et mesure 84 octets.
- Dans `src/text_window.c`, le chargement de la fenêtre de dialogue utilise `gMessageBox_Gfx` et `gMessageBox_Pal` via `LoadMessageBoxGfx()`.
- Les ressources graphiques et palettes déclarées dans ce fichier sont associées à `graphics/text_window/message_box.png`, et non directement à `message_box.bin`.
- `src/field_message_box.c` orchestre l'affichage des messages (création du cadre, impression du texte, fermeture), mais ne référence pas directement le chemin `message_box.bin`.
- Les en-têtes `include/text_window.h` et `include/field_message_box.h` déclarent les interfaces d'affichage, sans donner de sémantique au bloc BIN.

### 12.2 Conclusion prudente

Le rôle exact des 84 octets de `message_box.bin` **n'est pas encore établi**. Les consommateurs principaux de la fenêtre de dialogue inspectés chargent le PNG et sa palette ; ils ne démontrent pas que le BIN est utilisé pour dessiner le cadre.

Il serait prématuré de traiter ce BIN comme une tilemap, une image, un masque ou une configuration. Il peut s'agir d'une donnée consommée par un autre module, d'un vestige de branche ou d'une ressource non utilisée dans le chemin d'affichage étudié. Aucune de ces hypothèses n'est confirmée.

### 12.3 Suite de l'enquête

- Rechercher toutes les références indirectes au symbole généré à partir de `message_box.bin` dans les fichiers source et les macros d'inclusion.
- Vérifier le manifeste/les règles de génération des ressources de la branche pour savoir si le fichier est effectivement compilé.
- Si aucun consommateur n'est identifié, classer le fichier comme « présent dans les ressources, usage non démontré » et le conserver intact, sans conversion.
- Ne pas confondre `message_box.bin` avec `message_box.png`, qui est bien déclaré comme ressource graphique de la fenêtre.

Aucun fichier source Montmoguri, script, outil ou exécutable n'a été importé dans le projet. Cette enquête reste documentaire.
