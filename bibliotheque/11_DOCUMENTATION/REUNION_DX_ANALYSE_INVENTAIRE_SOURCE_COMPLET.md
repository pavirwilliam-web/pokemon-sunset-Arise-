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


## 9. Audit Pokémon — correction de classement du staging (22 décembre 2026)

La lecture directe du manifeste `assets/reunion-dx/staging/IMPORT_MANIFEST.json` corrige un point majeur : les catégories automatiques ne suivent pas les familles réelles des ressources.

### Répartition réelle des 4 122 fichiers rangés dans `01_POKEMON`

| Chemin source | Fichiers | Interprétation |
|---|---:|---|
| `Graphics/Pokemon/Icons/` | 1 547 | Icônes Pokémon standard |
| `Graphics/Pokemon/Icons shiny/` | 1 459 | Icônes shiny |
| `Graphics/Pokemon/Footprints/` | 1 030 | Empreintes |
| `Graphics/EBDX/Transitions/` | 61 | Transitions d'apparition/espèce, pas sprites de combat |
| Autres chemins (Pokédex, œufs, ombres, overlays, etc.) | 25 | Éléments annexes à reclasser par usage |
| **Total** | **4 122** | |

### Les sprites de combat sont rangés ailleurs

Le manifeste contient **7 224 fichiers** sous `Graphics/EBDX/Battlers/`, tous classés `07_COMBATS_EFFETS`. Ils comprennent notamment des sous-dossiers `Back/` et des variantes de noms (formes, variantes et fichiers suffixés). Ils doivent être extraits de la catégorie « combats/effets » et audités comme ressources Pokémon de combat avant toute conclusion de couverture.

Le compte de 7 224 fichiers n'est pas un compte d'espèces ni de formes : il peut inclure avant/arrière, variantes, doublons et ressources incomplètes. Il ne prouve donc pas une couverture complète.

### Doublons internes détectés par SHA-256

- Dans les 4 122 candidats de la catégorie Pokémon : **104 groupes** de hash identiques, totalisant **629 fichiers**.
- Dans l'ensemble du staging raster : **896 groupes**, totalisant **2 536 fichiers** appartenant à un groupe de doublons exacts.
- Exemple notable : plusieurs empreintes de Pokémon différents partagent exactement la même image. Il ne faut donc pas assimiler la présence d'un fichier par nom à une empreinte visuellement spécifique à l'espèce.
- Les doublons entre chemins de familles différentes sont également possibles (ex. un même décor rangé dans Autotiles et Characters) : la catégorie source doit être corrigée sans supprimer l'original de provenance.

### Décision provisoire par sous-famille

| Sous-famille | Bibliothèque | Usage dans le jeu | Exclusion / réserve |
|---|---|---|---|
| Icônes standard | Conserver comme candidats | À comparer au fonds Gen 9 déjà présent et aux conventions PC/équipe | Ne pas remplacer automatiquement les icônes existantes |
| Icônes shiny | Conserver comme candidats | À utiliser uniquement si la correspondance espèce/forme et la cohérence graphique sont vérifiées | Doublons et formes manquantes à auditer |
| Empreintes | Conserver comme références | Usage secondaire éventuel ; pas une ressource de combat ni de Pokédex obligatoire | Les fichiers identiques entre espèces ne sont pas une preuve d'empreinte correcte |
| Battlers EBDX avant/arrière | Reclasser dans la famille Pokémon de combat | Candidats prioritaires après contrôle des dimensions, animation, formes et compatibilité navigateur | Ne pas intégrer le moteur EBDX ni ses scripts/dépendances |
| Transitions / images de Pokédex | Conserver séparément | Réutilisation possible comme effets ou références UI après comparaison de style | Ne pas les compter comme sprites d'espèces |

### Contrôles encore nécessaires avant toute promotion

1. Comparer les SHA-256 et noms normalisés avec **tout `assets/` et `bibliotheque/`**, en excluant le staging Re:Union lui-même de la cible, pour éviter l'auto-correspondance.
2. Construire un index des Battlers par espèce, forme, avant/arrière, shiny, sexe et variantes ; distinguer le nombre de fichiers du nombre de paires réellement complètes.
3. Contrôler les dimensions, transparences, grilles d'animation et nombre de frames par famille.
4. Vérifier les formes officielles obligatoires ; selon la règle du projet, une espèce reste incomplète si une forme requise ou un élément obligatoire manque.
5. Produire des planches de contact et une validation visuelle avant décision « usage jeu ».

**Conclusion provisoire :** Re:Union apporte un volume conséquent d'icônes, d'empreintes et de Battlers EBDX, mais la classification actuelle masque la vraie répartition. Aucun des 7 224 Battlers n'est encore validé individuellement et aucun fichier n'est promu dans les assets de production à ce stade.


## 10. État des ressources Pokémon déjà présentes dans Sunset Arise

Lecture des arbres Git suivis sur `main` (inventaire des chemins, sans télécharger ni décoder les images) :

| Dossier existant | Entrées suivies | Fichiers image | Usage révélé par les chemins |
|---|---:|---:|---|
| `assets/pokemon/box/` | 2 961 | 2 950 PNG | Pack GameDataPacks Gen 9, sous-dossiers `regular` et variantes à confirmer |
| `assets/pokemon/overworld/` | 2 730 | 2 726 PNG | GameDataPacks Gen 9 Scarlet/Violet, personnages Pokémon de terrain |
| `assets/pokemon/showdown/` | 6 359 | 6 352 GIF | Sprites animés Showdown |
| `assets/pokemon/battle/` | 3 | 0 | Dossier actuellement limité à une arborescence Mega/animated et un README ; pas de corpus de Battlers général visible |

Ces nombres sont des comptes de chemins Git, pas une mesure de couverture par espèce ou forme. Les 7 224 Battlers EBDX de Re:Union constituent donc une famille candidate à comparer avec les ressources déjà présentes, mais ils ne sont pas encore déclarés nouveaux : la comparaison SHA-256, nom normalisé et visuelle doit être exécutée contre tous les assets hors staging et la bibliothèque.

Conséquence pour l'audit : ne pas fusionner les Battlers EBDX avec les GIF Showdown ni les sprites d'overworld. Ils répondent à des usages distincts (combat avant/arrière, animation de combat, présence sur carte) et devront avoir des validations et conventions de nommage propres.


## 11. Comparaison des Battlers EBDX avec les assets déjà suivis dans le dépôt

Audit réalisé sur l'arbre Git complet de `main` (50 801 entrées, arbre non tronqué), en comparant les noms de fichiers normalisés des 7 224 candidats `Graphics/EBDX/Battlers/` aux fichiers suivis sous `assets/`, en excluant le staging Re:Union de la cible.

### Composition exacte des Battlers

| Dossier source | Fichiers |
|---|---:|
| `Front/` | 2 057 |
| `Back/` | 1 736 |
| `FrontShiny/` | 1 721 |
| `BackShiny/` | 1 701 |
| `Eggs/` | 3 |
| Fichiers racine / substitute | 6 |
| **Total** | **7 224** |

Après dédoublonnage des noms à l'intérieur de chaque dossier (sans supprimer les suffixes de variantes) : 1 924 noms Front, 1 642 Back, 1 622 FrontShiny et 1 604 BackShiny. Les intersections de noms exacts sont de 1 639 entre Front et Back et de 1 603 entre FrontShiny et BackShiny. Cela ne certifie pas que les images correspondent à la même forme ni que les animations sont compatibles : ce sont uniquement des paires nominales candidates.

### Comparaison des noms avec les assets du projet

- 4 148 des 7 224 fichiers ont au moins une correspondance de nom de base dans les assets déjà suivis.
- **Ce chiffre n'est pas un taux de doublons.** La quasi-totalité de ces correspondances provient de `assets/pokemon/box/` : ce dossier contient des icônes PokéSprite, pas des Battlers avant/arrière. Le même nom d'espèce est attendu entre une icône et un sprite de combat.
- 8 420 correspondances fichier-à-chemin sont comptées dans `assets/pokemon/box/` à cause des variantes regular/shiny et des formes ; elles ne prouvent aucune identité visuelle.
- 12 correspondances nominales apparaissent sous `assets/pokemon-z/interface/` (dont les placeholders numérotés et substitute). Les noms seuls ne permettent pas de conclure à l'identité des images.
- Quelques collisions parasites de nom touchent des cris audio et des icônes d'objets. Le rapprochement doit tenir compte du type, de la dimension, du contexte et du hash du contenu.

**Limite de cette passe :** aucune comparaison SHA-256 des octets de ces 7 224 images avec l'ensemble des images de production n'a encore été faite. L'arbre Git donne les SHA-1 Git des blobs, tandis que le manifeste Re:Union fournit des SHA-256 de fichiers ; les deux empreintes ne sont pas directement comparables. Les tailles ne sont pas une preuve d'identité. Il faut récupérer les octets des candidats et calculer le même SHA-256 côté projet, ou comparer les SHA-1 Git après calcul de l'enveloppe Git correspondante.

### Anomalies de contenu à examiner

Les dossiers Battlers contiennent des noms qui ne sont pas manifestement des espèces Pokémon (par exemple `AGATHION`, `MEGAMAN`, `ARSENE`, `BLUEYES`, `BASS`, ainsi que des noms français de créatures ou personnages). Ces éléments doivent être isolés dans une file de revue : ils peuvent provenir de contenus spéciaux, de crossovers ou de personnages, et ne doivent pas être versés automatiquement dans le catalogue Pokémon.

### Décision mise à jour

Les Battlers EBDX sont un apport potentiellement important : la source présente des volumes conséquents de sprites avant/arrière et de variantes shiny, tandis que le dossier de production `assets/pokemon/battle/` ne contient actuellement qu'un README et une structure Mega/animated. Toutefois, les paires nominales, les formes et les contenus hors-Pokémon restent à valider visuellement et techniquement. Aucun import de production n'est autorisé par ce seul audit.


## 10. Audit personnages, PNJ et suiveurs — première séparation par chemin (22 décembre 2026)

Cette passe relit l'inventaire source complet `REUNION_DX_FULL_INVENTORY.csv` et l'arbre Git de Sunset Arise. Elle corrige les chiffres du tri lexical précédent : on compte ici les fichiers par chemin exact et extension, sans confondre les catégories automatiques.

### 10.1 Inventaire source vérifié

| Chemin source | PNG | Interprétation prudente |
|---|---:|---|
| `Graphics/Characters/Followers/` | 1 384 | Pokémon suiveurs, variantes non shiny |
| `Graphics/Characters/Followers shiny/` | 1 377 | Pokémon suiveurs shiny |
| `Graphics/Characters/` hors ces deux dossiers | 1 473 | Mélange de sprites humains, Pokémon overworld, décorations et ressources ambiguës |
| `Graphics/Trainers/` | 316 | Planches/portraits de dresseurs pour les combats, à distinguer des sprites overworld |
| `Graphics/Characters/MSteps/` | 8 | Ressources de pas/mouvements, usage exact à vérifier |
| `Graphics/Characters/Shadows/` | 2 | Ombres, pas des personnages autonomes |

Le dossier `Graphics/Characters/` contient 4 234 PNG au total, dont 2 761 suiveurs répartis dans les deux dossiers identifiés. Le dossier `Graphics/Trainers/` contient 316 PNG (318 entrées au total si l'on inclut les deux entrées non-PNG présentes dans les chemins associés).

### 10.2 Mélanges et faux positifs dans Characters

Les 1 473 PNG restants ne peuvent pas être appelés « humains » en bloc. L'échantillon de noms montre :
- personnages humains identifiés par nom propre ou rôle (ex. Gladion, Kahili, Faba, Lusamine, Lillie, Cynthia, Ace Trainer, employés Aether) ;
- Pokémon en overworld et animations dédiées, y compris des noms d'espèces et des suffixes comme `_OW`, `_Walking_OW`, `_Sleeping_OW` ;
- éléments de carte/décor (arbres à baies, escaliers, bateaux, flammes, etc.) ;
- fichiers numériques ou noms ambigus qui nécessitent un aperçu réel.

Un tri lexical exploratoire des 1 473 noms repère 530 candidats avec mots-clés humains/PNJ, 104 candidats avec marqueurs Pokémon/overworld et 185 candidats avec marqueurs de décor. Ces ensembles se chevauchent et ne constituent PAS une répartition validée : ils servent uniquement à préparer une revue visuelle. Le reliquat ne doit pas être automatiquement classé comme humain.

### 10.3 Comparaison au fonds personnages déjà suivi dans Sunset Arise

L'arbre Git de la branche `main` contient 1 067 fichiers sous `assets/characters/` :
- `gen4-purplezaffre` : 496 fichiers ;
- `gen5-purplezaffre` : 336 fichiers ;
- `gen4-vanillasunshine` : 235 fichiers.

Ces sources existantes sont des packs d'overworld humains DS. Elles correspondent à la priorité artistique déclarée pour les personnages humains (HGSS / Noir-Blanc). Le corpus Re:Union n'est pas encore comparé octet par octet ni visuellement à ces 1 067 fichiers. Les noms, numéros de dresseurs ou noms propres ne suffisent pas à conclure à des doublons.

Les 316 images de `Graphics/Trainers/` relèvent d'une autre fonction probable — portraits/planches de dresseurs de combat — et ne remplacent pas les sprites top-down d'overworld déjà présents. Les 2 761 suiveurs Pokémon constituent une famille séparée : aucun transfert automatique dans le fonds de sprites humains.

### 10.4 Décision provisoire par famille

| Famille | Bibliothèque | Utilisation possible dans le jeu | État |
|---|---|---|---|
| Humains/PNJ dans `Characters` | Conserver les candidats identifiables avec chemin source et provenance | Seulement si style, dimensions, directions et animations conviennent au top-down DS visé | À trier visuellement |
| Dresseurs `Graphics/Trainers` | Conserver comme famille portraits/combat distincte | Candidat pour portraits de combat si format compatible | À inspecter |
| Suiveurs Pokémon standard et shiny | Conserver dans une famille Pokémon overworld dédiée, pas personnages humains | Candidat de suiveurs après vérification des espèces/formes, animation, échelle et transparence | À auditer espèce par espèce |
| Décorations trouvées dans `Characters` | Reclasser vers environnement/tilesets ou effets selon le contenu | Candidat uniquement après contrôle de grille et raccord | À reclasser |
| Fichiers ambigus | Référencer dans une liste « à vérifier » | Aucune intégration avant identification | En attente |

### 10.5 Limites et prochaines vérifications obligatoires

- Les comptes ci-dessus proviennent de l'inventaire source complet, pas du seul staging raster de 19 171 fichiers.
- Le manifeste staging classe automatiquement 4 416 fichiers dans la famille personnages/PNJ ; ce total n'est pas une validation sémantique et ne doit pas être additionné aux comptes source.
- Les dimensions, modes couleur, transparences, grilles de frames et directions n'ont pas encore été mesurés sur chaque image.
- Aucun hash SHA-256 des 2 761 suiveurs ni des 1 473 autres PNG n'a été comparé aux fichiers de production.
- Aucun fichier n'est promu de `assets/reunion-dx/staging/` vers les dossiers de production à cette étape.

Prochaine passe : établir une liste technique des candidats par sous-famille, inspecter dimensions/grilles et planches contact, calculer les empreintes SHA-256 contre `assets/characters/` et les familles Pokémon overworld existantes, puis sélectionner seulement les apports non redondants.

## 11. Nouvelle consigne d'importation du propriétaire et comparaison Pokémon avec le fonds réel (22 décembre 2026)

### 11.1 Décisions d'importation désormais validées

Le propriétaire du projet confirme que les ressources visuelles Re:Union DX suivantes doivent être intégrées au fonds d'assets du jeu sans nouvelle validation visuelle préalable :
- tous les tilesets, autotiles, maisons, intérieurs/extérieurs, éléments de décor, environnement et ressources de monde ;
- tous les personnages humains et PNJ ;
- les sprites Pokémon, formes, icônes, empreintes, œufs, suiveurs, sprites de combat et variantes shiny ;
- les objets et ressources graphiques d'objets ;
- les animations de combat, animations d'attaques, effets, transitions et ressources de Méga-Évolution.

L'interface générale Re:Union n'est pas la source retenue : l'interface de Pokémon Z reste la référence d'importation pour Sunset Arise. Les éléments graphiques strictement liés à l'interface Re:Union sont donc exclus de la promotion vers le fonds du jeu.

Cette consigne remplace l'ancienne règle « staging uniquement jusqu'à validation individuelle ». Le staging reste la source traçable ; la promotion conserve les chemins d'origine sous `assets/reunion-dx/library/Graphics/`.

### 11.2 État du fonds Pokémon déjà présent dans Sunset Arise

Arbre Git `main`, avant promotion Re:Union :
| Famille existante | Fichiers |
|---|---:|
| `assets/pokemon/showdown/` | 6 352 GIF |
| `assets/pokemon/box/` | 2 950 PNG |
| `assets/pokemon/overworld/` | 2 726 PNG |
| `assets/pokemon/battle/` | Aucun corpus général (structure/README seulement) |
| **Total fonds Pokémon** | **12 028 fichiers de ressources** |

Ce total ne signifie pas 12 028 espèces ou formes : il compte des fichiers de rôles différents (GIF Showdown, icônes, overworld). Il ne faut pas comparer un GIF animé Showdown à un sprite EBDX de combat comme s'il s'agissait du même asset.

### 11.3 Ce que Re:Union apporte au corpus Pokémon

| Famille source | Fichiers source |
|---|---:|
| Battlers EBDX, tous sous-dossiers | 7 224 PNG |
| Icônes Pokémon standard | 1 547 PNG |
| Icônes Pokémon shiny | 1 459 PNG |
| Empreintes | 1 030 PNG |
| Pokémon suiveurs standards | 1 384 PNG |
| Pokémon suiveurs shiny | 1 377 PNG |
| Œufs et éléments Pokémon annexes | Inclus dans les 4 075 PNG `Graphics/Pokemon` |
| Transitions de Pokémon | 61 images sous `Graphics/EBDX/Transitions` |

Les 7 224 battlers sont distribués en :
- Front : 2 057 ;
- Back : 1 736 ;
- FrontShiny : 1 721 ;
- BackShiny : 1 701 ;
- racine, œufs et éléments auxiliaires : 9.

Les noms de base uniques par dossier sont approximativement 1 922 Front, 1 641 Back, 1 621 FrontShiny et 1 603 BackShiny. Les suffixes numériques, genre, formes et Gigamax peuvent représenter des formes distinctes : ils ne doivent pas être supprimés du catalogue de couverture.

### 11.4 Doublons et lacunes : interprétation correcte

La comparaison par noms normalisés a trouvé 935 noms de base de battlers avec au moins une correspondance dans l'ensemble du fonds Pokémon existant et 342 sans correspondance. C'est un repérage lexical, pas une détection de doublons octet à octet ni une preuve de couverture de forme.

Surtout, le fonds existant ne possède pas encore de corpus général dans `assets/pokemon/battle/`. Ainsi, même lorsqu'une espèce est déjà représentée par une icône, un sprite overworld ou un GIF Showdown, cela ne remplace pas son sprite de combat EBDX. Les battlers Re:Union apportent donc une famille de ressources manquante à intégrer.

La comparaison nominale des suiveurs est également limitée : les fichiers existants de `assets/pokemon/overworld/` utilisent une convention de noms différente. L'absence de correspondance de nom ne signifie pas qu'une espèce manque. Il faut comparer les planches par numéro/espèce/formes et par contenu, et ne pas déclarer les 2 761 suiveurs comme 2 761 espèces nouvelles.

Les 935 correspondances nominales ne doivent pas être supprimées automatiquement : les doublons réels doivent être dédupliqués par SHA-256 dans la même fonction (front avec front, back avec back, shiny avec shiny, icône avec icône, suiveur avec suiveur). Les versions de forme, genre, shiny, Mega et Gigamax restent des entrées distinctes si elles correspondent à des contenus différents.

### 11.5 Données de combat découvertes dans la source complète

L'inventaire source liste les fichiers de données suivants, absents du staging raster :
| Fichier | Taille source | Contenu présumé d'après le nom |
|---|---:|---|
| `Data/items.dat` | 261 332 octets | définitions d'objets |
| `Data/moves.dat` | 245 236 octets | définitions des capacités |
| `Data/abilities.dat` | 31 967 octets | définitions des talents |
| `Data/species.dat` | 1 139 504 octets | données des espèces et formes |
| `Data/species_metrics.dat` | 129 361 octets | métriques et positionnement des sprites |
| `Data/move2anim.dat` | 2 907 octets | association capacité-animation |
| `Data/pokemon.ebdx` | 120 228 octets | données Pokémon EBDX |
| `Data/animationmap.ebdx` | 1 544 octets | associations d'animations |
| `Data/types.dat` | 1 504 octets | données de types |
| `Data/messages_french.dat_game.dat` | 4 443 754 octets | textes français du jeu |
| `Data/messages_english.dat_game.dat` | 4 407 923 octets | textes anglais du jeu |

Ces chemins et tailles proviennent de l'inventaire complet. Le contenu des fichiers n'a pas encore été extrait ici ; les descriptions et effets ne doivent donc pas être inventés à partir des seuls noms. La prochaine importation de données doit conserver les originaux utiles (formats `.dat`, `.ebdx`, `.list` et textes), puis générer des exports lisibles pour les objets, capacités, talents, espèces/formes, descriptions, effets et liens animation-capacité. Les fichiers `.rxdata` et scripts RGSS ne sont pas à exécuter ni à importer comme moteur.

### 11.6 Systèmes et contenus particuliers à Re:Union à présenter au propriétaire

Les noms de modules et de données dans l'archive font ressortir les systèmes suivants, qui ne sont pas présents sous cette forme dans tous les jeux Pokémon. Ce sont des fonctions repérées dans la source, à présenter séparément comme catalogue de possibilités, pas des fonctionnalités déjà décidées pour Sunset Arise :
- Pokémon Obscurs et purification / chambre de purification ;
- donjons aléatoires ;
- modes de combat alternatifs : Battle Palace, Battle Arena, Battle Frontier et règles/clauses de défis ;
- Safari et concours Insecte ;
- mini-jeux Duel, Triple Triad, Voltorb Flip, machine à sous, loterie, minage et puzzles de tuiles ;
- téléphone/Pokégear et appels ;
- Pokémon errants/roaming ;
- plantes à baies et gestion de baies ;
- élevage / pension et systèmes associés ;
- concours/tournois avec listes de participants légaux et illégaux ;
- système de Méga-Évolution et données associées ;
- animations et effets EBDX, avec association capacité-animation ;
- rencontres, donjons, métadonnées et règles de zones spécifiques.

La liste est une extraction de thèmes à partir des chemins et noms de modules statiques ; le détail exact des règles sera tiré des fichiers de données lisibles et de la lecture statique des scripts, sans copier ni exécuter le code.

### 11.7 Opération de promotion des ressources visuelles

Un script et un workflow GitHub dédiés ont été ajoutés :
- `scripts/reunion_dx/promote_approved_assets.py`
- `.github/workflows/promote-reunion-dx-approved-assets.yml`

Le workflow déplace les ressources visuelles approuvées du staging vers `assets/reunion-dx/library/Graphics/`, en conservant les chemins source et SHA-256 dans un manifeste d'import. Il exclut les fichiers de l'interface Re:Union, puisque Pokémon Z est la source retenue pour l'interface. Le workflow GitHub Actions doit terminer avant que la promotion soit annoncée comme réussie.


## 12. Résultat réel de la promotion visuelle dans le jeu (22 décembre 2026)

Workflow GitHub Actions : `PROMOTE_REUNION_DX_APPROVED_ASSETS`, run `51158659924`. Conclusion GitHub : **success**.

Le manifeste permanent `assets/reunion-dx/library/IMPORT_MANIFEST.json` confirme :
- **18 490 ressources visuelles importées** dans `assets/reunion-dx/library/Graphics/` ;
- **681 ressources d'interface Re:Union laissées hors de la bibliothèque de jeu**, conformément au choix de Pokémon Z pour l'interface ;
- **0 fichier ignoré** parmi les ressources destinées à l'import.

Répartition issue des chemins source du manifeste :
| Famille importée | Fichiers |
|---|---:|
| Sprites de combat Pokémon EBDX | 7 224 |
| Pokémon suiveurs (standard + shiny) | 2 759 |
| Icônes, empreintes et autres visuels Pokémon | 4 072 |
| Personnages et autres sprites d'overworld | 1 471 |
| Objets | 813 |
| Animations et effets | 721 |
| Tilesets et autotiles | 380 |
| Fonds de combat | 200 |
| Autres ressources graphiques | 849 |
| Autres | 1 |
| **Total** | **18 490** |

Les originaux sont désormais dans la bibliothèque d'assets du jeu sous `assets/reunion-dx/library/`, avec leurs chemins `Graphics/...` préservés. Le manifeste conserve les SHA-256 et les chemins source. Le staging conserve les 681 éléments d'interface exclus et ses fichiers de suivi.

### Import des données Pokémon et combat

Le workflow `IMPORT_REUNION_DX_COMBAT_DATA`, run `51158867308`, a été créé et lancé. Au moment de cette mise à jour, il est encore en cours de préparation/téléchargement ; les données `.dat` et `.ebdx` ne sont donc pas encore déclarées importées. Les fichiers ciblés comprennent notamment objets, capacités, talents, espèces/formes, métriques de sprites, types, textes français et associations capacité-animation. Ne pas annoncer leur import avant la conclusion GitHub réussie.
