# Re:Union DX — lecture de l'inventaire source complet

Date : 22 décembre 2026  
Source du rapport : artifact GitHub Actions `reunion-dx-resource-reports`, run `50891967812`.  
Fichier source : `REUNION_DX_FULL_INVENTORY.csv` (28 879 lignes de données incluant l'archive MEGA).

## 1. Inventaire global

- 28 879 entrées inventoriées : 28 878 fichiers extraits et l'archive ZIP.
- Taille extraite : 3 816 780 037 octets.
- Archive : 3 656 694 992 octets.
- Signatures : RPG Maker XP/RGSS détecté ; indices Pokémon Essentials non détectés ; ressources web détectées ; indices Unity non détectés.
- Analyse statique seulement : aucun exécutable, script ou plugin n'a été lancé.

## 2. Extensions réellement relevées

| Extension | Nombre |
|---|---:|
| PNG | 20 908 |
| OGG | 2 201 |
| WAV | 1 911 |
| PYC | 1 028 |
| RXDATA | 955 |
| Sans extension | 722 |
| RB | 312 |
| MSG | 145 |
| TCL | 128 |
| PYI | 105 |
| ENC | 80 |
| MP3 | 79 |
| PYD | 60 |
| DAT | 32 |
| TXT | 31 |
| TYPED | 25 |
| EXE | 19 |
| GIF | 17 |
| TTF | 11 |
| VIRs | 11 |
| DLL | 9 |
| JSON | 9 |
| EBDX | 7 |
| Autres extensions | 76 |

Le ZIP contient aussi des formats de développement et d'exécution liés à l'outil de mise à jour, des bibliothèques et des données propriétaires du moteur. Ils ne sont pas des ressources de jeu à importer.

## 3. Classification automatique initiale

| Catégorie automatique | Nombre |
|---|---:|
| pokemon_sprites | 12 165 |
| audio_music | 4 877 |
| characters_npc | 4 580 |
| image_other | 1 676 |
| interface_ui | 1 575 |
| other | 1 562 |
| tilesets_maps | 1 335 |
| battle_effects | 919 |
| scripts_plugins | 90 |
| game_data | 59 |
| data_other | 41 |

**Important : ces catégories sont des résultats de tri lexical et de chemin, pas des familles de contenu validées.** Les extensions démontrent des erreurs de classification :
- `audio_music` contient notamment 346 PYC, 101 PYI, 35 RB et 95 PNG.
- `pokemon_sprites` contient 35 RB et des fichiers audio ou données.
- `characters_npc` contient 29 RB et des fichiers audio.
- `interface_ui` contient des scripts, des exécutables, des polices et des fichiers audio.
- `tilesets_maps` contient 937 RXDATA, mais aussi de l'audio, des scripts et d'autres fichiers.
- `game_data` contient une partie du runtime de `poke_updater`, qui n'est pas du contenu de jeu.

Pour la suite, la classification doit d'abord utiliser l'extension et le type réel du fichier, puis le chemin, le nom et enfin une vérification humaine. Une extension audio ne doit jamais être classée comme sprite à cause d'un mot dans son chemin.

## 4. Familles source révélées par les chemins

### Pokémon
- `Graphics/EBDX/Battlers` : 7 220 éléments inventoriés dans la catégorie lexicale Pokémon.
- `Graphics/Pokemon/Icons` : 1 556.
- `Graphics/Pokemon/Icons shiny` : 1 468.
- `Graphics/Pokemon/Footprints` : 1 039.
- Il faut séparer les icônes, empreintes, sprites de combat, transitions et autres éléments ; ne pas compter chaque image comme une espèce/formes complète.

### Personnages / Pokémon suiveurs
- `Graphics/Characters/Followers` : 1 381.
- `Graphics/Characters/Followers shiny` : 1 374.
- `Graphics/Characters` contient aussi les personnages et ressources d'overworld. Séparer les humains, suiveurs Pokémon, ombres, effets et décorations.

### Interface
- `Graphics/UI/Bag` : 55.
- `Graphics/UI/Storage` : 54.
- `Graphics/UI/Summary` : 42.
- `Graphics/EBDX/Pictures` : 42.
- `Graphics/UI/Party` : 37.
- `Graphics/UI/Pokedex` : 23.
- `Graphics/UI/Battle` : 19.
- `Graphics/Pictures/VPM` : 15.
- Le menu racine et l'interface de combat sont à inspecter en priorité, en distinguant les éléments graphiques de la logique RGSS.

### Combat / effets
- `Graphics/EBDX/Animations` : 608.
- `Graphics/MODTS/Particles` : 36.
- Les données d'animation et scripts associés sont référencés séparément ; les planches doivent être décodées avant toute conversion.

### Environnement / cartes
- Le tri initial contient 1 335 entrées sous `tilesets_maps`, mais la catégorie est contaminée par des fichiers RXDATA, audio, scripts et ressources UI.
- Les véritables images de tilesets, autotiles, panoramas, brouillards et décorations doivent être recensées par chemin et extension.
- Les cartes RPG Maker XP et leurs données d'événements ne sont pas des cartes directement compatibles avec le moteur web.

### Audio
- 4 877 entrées classées `audio_music`, dont 2 110 OGG, 1 895 WAV et 77 MP3, mais aussi des bibliothèques et scripts qui doivent être reclassés.
- La source contient 2 735 fichiers de cris sous `Audio/SE/Cries` selon le tri des chemins.
- Aucun audio n'est automatiquement promu dans la bibliothèque de production.

## 5. Données et mécaniques : pistes à documenter, sans importer le code

Les chemins statiques révèlent des modules concernant notamment :
- sauvegarde et conversion de sauvegardes ;
- interpréteur d'événements et commandes ;
- gestion des données, croissance, genre, évolution, statistiques, natures, statuts, météo, environnement et cibles ;
- données PBS, types, capacités, baies, rubans, rencontres, métadonnées et donjons ;
- système de combat, modes alternatifs, IA et Méga-Évolution ;
- overworld, suiveurs et interactions ;
- mini-jeux : Duel, Triple Triad, machine à sous, Voltorb Flip, loterie et minage ;
- interface : sac, équipe, PC/stockage, résumé, Pokédex, Pokégear, carte, carte dresseur et écran de combat.

Ces noms identifient des sujets d'analyse, pas une preuve de comportement ou de compatibilité. Les scripts Ruby sont à lire uniquement comme documentation conceptuelle, sans exécution ni transfert vers le projet.

## 6. Éléments à exclure de l'import du jeu

- `Game.exe`, `RGSS104E.dll`, autres DLL et exécutables.
- `poke_updater/` et ses runtimes, bibliothèques, scripts compilés et exécutables.
- `.pyc`, `.pyd`, `.tcl`, `.enc` et bibliothèques d'exécution.
- Scripts Ruby/RXDATA et binaires propriétaires comme code à importer ; les informations utiles seront documentées séparément.
- Les fichiers audio restent hors de l'import tant que la sélection et les conditions spécifiques ne sont pas traitées.
- Les données de cartes RPG Maker XP ne sont pas transférées telles quelles.

## 7. Prochaine correction méthodologique

L'ancien rapport de comparaison SHA ne comparait que `bibliotheque/`. L'audit final doit comparer chaque candidat aux fichiers de production de tout le dépôt, en particulier `assets/`, et non conclure qu'un fichier est nouveau simplement parce qu'il manque dans la bibliothèque documentaire.

Le manifeste de staging contient 19 171 fichiers raster sélectionnés. Il doit être traité comme un corpus de candidats visuels et rapproché de cet inventaire source de 28 878 fichiers, pas comme un remplacement de l'inventaire complet.

## 8. Référence de l'artifact source

Artifact : `reunion-dx-resource-reports`, run `50891967812`.  
Fichiers : `REUNION_DX_FULL_INVENTORY.csv`, `REUNION_DX_RESOURCE_REPORT.md`, `REUNION_DX_COMPATIBILITY.json`, `MEGA_DOWNLOAD_MANIFEST.json`.

Les artifacts Actions expirent. Ce document conserve les constats et chiffres principaux dans la bibliothèque permanente.
