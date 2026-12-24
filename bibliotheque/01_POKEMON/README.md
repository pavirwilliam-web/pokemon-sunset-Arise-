# Dossier de bibliothèque

Emplacement réservé aux ressources de cette catégorie. Déposer uniquement les fichiers validés, avec provenance, crédits, dimensions, format et compatibilité documentés. Les animations restent intégrées au dossier de la ressource à laquelle elles appartiennent. Ne pas dupliquer les fichiers entre catégories.

## Ressources extraites de Pokémon Z

- Revue du lot de battlers Pokémon Z : [REVUE_RESSOURCES_POKEMON_Z.md](REVUE_RESSOURCES_POKEMON_Z.md)
- Copies physiques : `fichiers/pokemon-z/battlers/`
- Sources originales : `assets/pokemon-z/pokemon/battlers/`
- Traçabilité par fichier (source, destination, taille, SHA-256) : [INVENTAIRE_COPIES_PHYSIQUES.json](../INVENTAIRE_COPIES_PHYSIQUES.json)

Les battlers Pokémon Z sont classés comme candidats à examiner, pas comme ressources validées ou Pokémon disponibles. Les variantes et formes doivent être associées après contrôle du contenu réel des spritesheets.


## Créations originales des fangames

- Catalogue unifié des 17 espèces originales Pokémon Z, des 11 candidates Paradoxe Re:Union DX et des 10 autres entrées personnalisées : [CATALOGUE_CREATIONS_ORIGINALES_FANGAMES.md](CATALOGUE_CREATIONS_ORIGINALES_FANGAMES.md)
- Ressources Re:Union DX rangées dans la bibliothèque : `fichiers/reunion-dx/Graphics/`
- Audit des Paradoxes et ressources Re:Union DX : [REUNION_DX_ESPECES_PARADOX_ET_RESSOURCES.md](REUNION_DX_ESPECES_PARADOX_ET_RESSOURCES.md)

Ces créations restent séparées des 1 025 espèces officielles. Gigamax est exclu du jeu.
## Traductions des talents des créations originales

- Pokémon Z — association des talents par espèce et traduction française des 39 talents utilisés : [POKEMON_Z_TALENTS_TRADUCTION_FR.md](POKEMON_Z_TALENTS_TRADUCTION_FR.md).
- Cette documentation conserve les identifiants PBS. Les descriptions traduites doivent encore être comparées aux scripts d'effets avant intégration technique.
## Créations originales classées par source

- [Catalogue central des créations originales](creations-originales/README.md)
- [Pokémon Z — 17 espèces originales](creations-originales/pokemon-z/README.md)
- [Re:Union DX — 11 candidates Paradoxe et 10 entrées Jubilee](creations-originales/reunion-dx/README.md)

## Dossiers de jouabilité et audits des créations originales

- [Dossiers détaillés des 17 Pokémon Z et des 11 Paradoxes Re:Union DX](CUSTOM_SPECIES_PLAYABILITY_DOSSIERS.md) — données source structurées et champs complets dans [le JSON associé](CUSTOM_SPECIES_PLAYABILITY_DOSSIERS.json). Les dix entrées Jubilee sont examinées dans une section séparée et ne sont pas ajoutées automatiquement au total des 28.
- [Compatibilités CT des 28 espèces personnalisées](CUSTOM_SPECIES_TM_COMPATIBILITY.md) — distinction entre capacités compatibles et objets CT retrouvés dans les données source.
- [Audit des capacités signature et des mécaniques personnalisées](CUSTOM_SPECIES_SIGNATURE_MOVES_AUDIT.md) — candidats à valider dans les scripts d'effets.
- [Métadonnées des images PNG personnalisées](CUSTOM_POKEMON_SPRITE_IMAGE_METADATA.md) — dimensions, lisibilité des PNG et concordance des copies source/bibliothèque.
- [Validation des battlers Pokémon Z](POKEMON_Z_EXCLUSIVE_BATTLER_VALIDATION.md) et [validation des icônes PC](POKEMON_Z_EXCLUSIVE_ICON_VALIDATION.md).
- [Validation des images Re:Union DX](REUNION_DX_CUSTOM_SPECIES_IMAGE_VALIDATION.md) — contrôle technique des 167 images inventoriées.

**Limite actuelle :** ces audits établissent l'extraction et l'intégrité des données et fichiers. Ils ne certifient pas encore les effets runtime des talents/capacités personnalisés, le rendu des animations en jeu, ni l'intégration au moteur.

## Formes officielles et transformations

- [Formes régionales](formes_regionales/README.md) — index des formes d'Alola, Galar, Hisui et Paldea ; Pikachu officiel reste distinct de Pikachu Z Poison.
- [Formes alternatives](formes_alternatives/README.md) — relevés initiaux des variantes officielles.
- [Méga-Évolution](mega_evolution/README.md) — index relié à la couverture de 93 entrées / 96 formes visuelles et aux ressources EBDX.
- [Primo-Résurgence](primo_resurgence/README.md) — icônes PC de Groudon Primo et Kyogre Primo confirmées ; sprites de combat et animations encore à rechercher.

## Compléments de sprites et icônes Pokémon — 24 décembre 2026

Les ressources suivantes ont été ajoutées à la bibliothèque en réutilisant leurs arbres Git source exacts :

- **6 352 GIF Pokémon Showdown** dans `fichiers/showdown/` (6 075 blobs uniques, les chemins de formes/variantes sont conservés).
- **2 710 icônes Pokémon PokéSprite Gen 8** dans `fichiers/box/pokesprite/gen8/`.
- **96 icônes Mega EBDX** dans `fichiers/box/mega/ebdx/`.
- Le fichier `CREDITS.md` manquant du pack GameDataPacks Gen 9 a été ajouté ; les **3 160 autres fichiers** du pack étaient déjà présents.
- Les deux candidats Bagon Re:Union DX du dossier `box/candidates` étaient déjà représentés et n'ont pas été dupliqués.

Total ajouté : **9 159 fichiers** (6 352 GIF + 2 710 PNG + 96 PNG + 1 fichier de crédits). Les arbres Git de destination sont identiques aux arbres source. Détail : [POKEMON_SHOWDOWN_BOX_GRAPHICS_IMPORT_MANIFEST.json](POKEMON_SHOWDOWN_BOX_GRAPHICS_IMPORT_MANIFEST.json).

Ces ressources sont récupérées et rangées ; leur sélection finale, association par espèce/forme, contrôle visuel et intégration au futur moteur restent distincts.

## Compléments Re:Union DX — icônes et ressources Pokémon

Le lot général `Graphics/Pokemon` a été classé dans cette bibliothèque : **3 536 contenus binaires uniques** importés depuis 4 072 chemins source, couvrant les icônes normales et shiny, empreintes, œufs et ombres. Les alias binaires et contenus déjà présents sont référencés dans le manifeste, sans nouvelle copie.

- [Manifeste des graphiques Pokémon](REUNION_DX_POKEMON_GRAPHICS_IMPORT_MANIFEST.json)

Ces ressources restent des candidates de bibliothèque. Leur présence et leur SHA ne signifient pas que chaque sprite a été visuellement validé ou branché au moteur.


## Suiveurs Pokémon Re:Union DX

Les sprites suiveurs normaux et shiny ont été classés ici : **2 662 contenus binaires uniques** importés depuis 2 759 chemins source. Ils restent séparés des personnages humains et des battlers de dresseurs.

- [Manifeste des suiveurs Pokémon](REUNION_DX_FOLLOWER_SPRITES_IMPORT_MANIFEST.json)

Ces ressources sont conservées comme candidates de bibliothèque ; la couverture par espèce/forme, la validation visuelle et la compatibilité moteur restent à vérifier.

## Graphismes Pokémon Re:Union DX déjà représentés — contrôle du 24 décembre 2026

Les **4 072 fichiers** de `assets/reunion-dx/library/Graphics/Pokemon/` sont déjà représentés dans la bibliothèque : 3 548 chemins source correspondent exactement à leur chemin de destination et 524 autres chemins sont des alias binaires identiques vers des fichiers déjà présents. **Aucun nouveau binaire n'a été ajouté** pour ce lot.

Le lot comprend les œufs, empreintes, icônes normales, icônes shiny et ombres. Les 524 correspondances alternatives sont documentées dans [REUNION_DX_POKEMON_GRAPHICS_COMPLETENESS_MANIFEST.json](REUNION_DX_POKEMON_GRAPHICS_COMPLETENESS_MANIFEST.json). L'overlay shiny du staging (1 fichier) est également déjà présent à son chemin canonique.

## Re:Union DX — collection EBDX Battlers complète

Le dossier source `assets/reunion-dx/library/Graphics/EBDX/Battlers/` contient **7 224 chemins** de sprites de combat (faces, dos, shiny, variantes et formes). Le classement de la catégorie 01_POKEMON conserve désormais les 7 224 chemins à leur emplacement relatif exact sous `fichiers/reunion-dx/Graphics/EBDX/Battlers/`.

- 6 000 chemins ont été ajoutés avec leurs blobs source ; ils représentent 5 691 contenus uniques.
- 1 000 chemins supplémentaires, dont les contenus étaient déjà représentés ailleurs dans 01_POKEMON, ont été ajoutés comme alias de chemin pour préserver l'arborescence EBDX sans dupliquer le contenu Git.
- 224 chemins étaient déjà présents à leur emplacement exact.
- Vérification finale : 7 224/7 224 chemins source retrouvés avec SHA Git identique ; aucune différence ni absence.
- [Manifeste de l'import complémentaire](REUNION_DX_EBDX_BATTLERS_COMPLETE_IMPORT_MANIFEST.json).

Cette collection est archivée dans la bibliothèque ; cela ne signifie pas que tous les sprites sont déjà branchés au moteur du jeu.


## Chemins de suiveurs Re:Union DX préservés

Le contrôle des sous-dossiers `Followers` et `Followers shiny` a retrouvé **77 chemins source** qui étaient déjà représentés par contenu ailleurs dans la catégorie, mais pas sous leur nom/chemin EBDX d'origine. Les 77 chemins ont été ajoutés sans nouveau contenu graphique, en réutilisant les blobs existants. La vérification confirme maintenant les 1 383 chemins `Followers` et les 1 376 chemins `Followers shiny` de la source, sans absence ni différence.

- Manifeste transversal des alias : [REUNION_DX_CHARACTERS_PATH_ALIASES_IMPORT_MANIFEST.json](../02_PERSONNAGES/REUNION_DX_CHARACTERS_PATH_ALIASES_IMPORT_MANIFEST.json).


## Chemins Pokémon Re:Union DX préservés

Le contrôle exact des chemins de `assets/reunion-dx/library/Graphics/Pokemon/` a retrouvé **524 chemins** absents de leur emplacement d'origine, alors que leurs contenus étaient déjà représentés ailleurs dans 01_POKEMON. Ils ont été ajoutés comme alias Git, sans recopier de contenu graphique :

- 336 empreintes (`Footprints`) ;
- 114 icônes normales (`Icons`) ;
- 72 icônes shiny (`Icons shiny`) ;
- 2 ressources d'ombre (`Shadow`).

[Manifeste des chemins préservés](REUNION_DX_POKEMON_PATH_ALIASES_IMPORT_MANIFEST.json). Vérification finale : 4 072/4 072 chemins source exacts et SHA identiques ; les trois fichiers supplémentaires déjà présents dans la destination sont conservés.


## Ressources Méga-Évolution — couverture et règle anti-doublon

- Le dossier source `assets/pokemon/battle/mega/ebdx/` contient **384 sprites EBDX** (96 formes × quatre vues). Ils restent dans leur emplacement source canonique et sont suivis par les documents de [MEGA_COUVERTURE](MEGA_COUVERTURE/) ; ils ne sont pas recopiés dans `fichiers/` pour éviter de créer une seconde collection binaire.
- Les **16 GIFs** de `assets/pokemon/battle/mega/animated/` sont déjà archivés dans `mega_evolution/animations-proprietaire/` ; leur manifeste source confirme l'identité des fichiers.
- Les dossiers source `effects/` et `transformation/` ne contiennent pas de pack graphique complet, seulement des notices. Celles-ci sont archivées dans [11_DOCUMENTATION/provenance/pokemon/mega](../11_DOCUMENTATION/provenance/pokemon/mega/) et leur import est décrit dans [MEGA_ASSETS_SOURCE_NOTES_IMPORT_MANIFEST.json](../11_DOCUMENTATION/MEGA_ASSETS_SOURCE_NOTES_IMPORT_MANIFEST.json).

Les 384 sprites EBDX, les 16 GIFs et les notices restent des ressources de bibliothèque/provenance ; cela ne signifie pas que les animations Méga sont déjà intégrées au moteur.
