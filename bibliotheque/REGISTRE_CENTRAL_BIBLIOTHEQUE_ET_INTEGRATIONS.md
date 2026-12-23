# Registre central — bibliothèque et intégration des ressources

- Date du relevé : **23 décembre 2026**
- Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`
- Branche : `main`
- Objet : distinguer les fichiers présents dans la bibliothèque, les ressources présentes seulement dans `assets/`, les ressources absentes et les imports en attente.
- Méthode : comptage des fichiers Git dans les sous-arbres de la branche `main`. Les nombres représentent des chemins/fichiers, pas des espèces, des ressources uniques ou une validation de qualité.

## 1. Synthèse

La bibliothèque contient actuellement **38 026 fichiers** sous les dossiers `fichiers/` des rubriques principales ci-dessous. Ce total est un comptage de chemins Git présents au relevé ; il ne certifie ni la compatibilité moteur, ni l'exhaustivité des packs, ni les droits de chaque œuvre tierce.

| Rubrique | Fichiers dans `bibliotheque/*/fichiers/` | État général |
|---|---:|---|
| 01 — Pokémon | **15 690** | Lots Pokémon existants + 649 empreintes GameDataPacks Gen9 supplémentaires |
| 02 — Personnages | **4 948** | Packs DS humains et overworld Gen 9 présents |
| 03 — Interface | **7 624** | Montmoguri/Galar et Pokémon Z présents ; composants, pas écrans web finalisés |
| 04 — Tilesets | **339** | Ressources Pokémon Z, Re:Union DX, 66 fichiers Analog Studios Fantasy V2, 48 fichiers Forest Village V2 et 11 fichiers Dungeon V1 CC0 |
| 06 — Objets | **5 788** | PokéSprite et icônes Pokémon Z présents |
| 07 — Audio | **2 573** | Cris, bruitages, sept ambiances, 51 effets Kenney RPG, 130 effets Kenney Impact, 151 effets Kenney UI, 62 effets Kenney Digital, 73 effets Kenney Sci-Fi et 44 fichiers Tyrbo mouvement CC0 présents |
| 08 — Effets visuels | **442** | Effets Pokémon Z, Re:Union et ressources Méga |
| 09 — Données et mécaniques | **622** | Données source et fichiers Re:Union présents |
| **Total** | **38 026** | Comptage de chemins, pas de ressources uniques |

Les rubriques 05, 10, 11, 12 et 13 disposent de structures de classement/documentation ; leur présence ne prouve pas que les cartes, textes, polices, configurations et plans nécessaires au jeu sont complets.

### Avertissement sur les anciens rapports

Les fichiers `INVENTAIRE_COPIES_PHYSIQUES.md` et `AUDIT_INTEGRITE_BIBLIOTHEQUE.md` sont des rapports historiques construits sur des manifestes plus anciens. Ils affichent respectivement 24 476 et 18 368 entrées contrôlées. Ils ne décrivent pas le comptage Git actuel de 38 026 chemins et ne doivent pas être utilisés comme total actuel. Leur audit vérifie uniquement les entrées de leur ancien manifeste.

## 2. Pokémon — rubrique 01 et ressources techniques

### 2.1 Copies physiques dans la bibliothèque

| Ensemble | Nombre constaté | Emplacement |
|---|---:|---|
| GameDataPacks Gen 9, cinq groupes importés | **9 139** | `01_POKEMON/fichiers/gamedatapacks/gen9/` |
| Pokémon Z battlers | **5 659** | `01_POKEMON/fichiers/pokemon-z/battlers/` |
| Re:Union DX — entrée graphique référencée/copieuse | **1** | `01_POKEMON/fichiers/reunion-dx/Graphics/` |
| **Total rubrique 01** | **15 690** | |

Les 9 139 fichiers GameDataPacks correspondent à 1 559 pokefront, 1 551 pokeback, 1 558 pokefrontshiny, 1 551 pokebackshiny et 2 920 pokeicon. Le workflow a écrit les copies runtime et bibliothèque ; le journal annonce 18 278 copies au total, soit deux emplacements pour 9 139 fichiers sources.

Les 240 icônes Gen 9 précédemment importées (120 normales + 120 shiny, IDs 906–1025) restent dans leurs chemins de bibliothèque dédiés et ne doivent pas être confondues avec les 2 920 icônes GameDataPacks.

### 2.2 Ressources présentes dans `assets/`, non comptées comme copies physiques de la rubrique 01

| Famille | Nombre présent | Emplacement |
|---|---:|---|
| GIF de combat Showdown | **6 352** | `assets/pokemon/showdown/` |
| Pokémon visibles en exploration Gen 9 | **2 726 PNG** | `assets/pokemon/overworld/gamedatapacks/gen9/` |
| Icônes PC/équipe PokéSprite Gen 8 | **2 710 PNG** | `assets/pokemon/box/pokesprite/gen8/` |
| Cris Pokémon | **2 024 OGG** | `assets/audio/pokemon-cries/pokeapi/pokemon/` |

Les cris sont classés comme ressources Pokémon et ne sont pas à additionner aux 2 039 fichiers de la rubrique 07 Audio.

**Prudence de provenance Showdown :** les GIF sont physiquement présents. Le rapport Pokémon précédent signalait toutefois que le workflow copie un miroir PokeAPI et que la licence du logiciel Pokémon Showdown ne couvre pas automatiquement les illustrations Pokémon tierces. La permission rapportée pour les GIF Smogon ne doit pas être extrapolée sans preuve au dépôt source exact. Statut : présents physiquement, provenance/droits du lot exact à documenter avant validation finale.

### 2.3 Lacunes Pokémon encore identifiées

- Pikachu Libre : GIF arrière normal et GIF arrière shiny absents.
- Quatorze formes Gen 9 n'ont pas encore leur quadruplet GIF de combat confirmé (face, dos, face shiny, dos shiny) : Iron Treads, Iron Bundle, Iron Hands, Iron Jugulis, Iron Moth, Iron Thorns, Iron Valiant, Miraidon, Iron Leaves, Ogerpon, Iron Boulder, Iron Crown, Terapagos et Pecharunt.
- Les formes alternatives doivent être recensées individuellement ; la présence du sprite de base ne prouve pas la présence de chaque forme.
- Les formes Dynamax et Gigamax sont exclues du périmètre du jeu et ne sont pas des ressources manquantes à rechercher.
- Les 649 empreintes GameDataPacks Gen9 sont maintenant copiées dans runtime et bibliothèque ; le manifeste SHA-256 est présent dans les deux emplacements.

## 3. Personnages — rubrique 02

La rubrique contient **4 948 chemins/fichiers**.

Lots identifiés :
- **1 067** sprites humains DS importés depuis les trois packs autorisés (Gen 4 VanillaSunshine, Gen 4 PurpleZaffre, Gen 5 PurpleZaffre).
- **2 726** sprites overworld Pokémon Gen 9 dans la copie de bibliothèque.
- Des ressources Pokémon Z et des extractions ciblées sont également présentes.
- Le classement comporte aussi des copies rangées dans des sous-dossiers de référence ; ne pas additionner les copies de classement comme autant de designs distincts.

**Audit ciblé des sprites de plongée (23 décembre 2026) :**
- Les six noms historiques `boy_dive_offset`, `girl_dive_offset`, et leurs variantes `1` et `2`, sont absents de l'arborescence Git actuelle.
- En revanche, Pokémon Z v2.19 contient déjà les six sprites de surf correspondants, dans `assets/pokemon-z/characters/targeted-extraction/Pokemon Z v2.19/Graphics/Characters/` **et dans la bibliothèque** `bibliotheque/02_PERSONNAGES/fichiers/pokemon-z-characters/targeted-extraction/Pokemon Z v2.19/Graphics/Characters/` : `boy_surf_offset.png`, `boy_surf_offset1.png`, `boy_surf_offset2.png`, `girl_surf_offset.png`, `girl_surf_offset1.png` et `girl_surf_offset2.png`.
- Le pack Gen 4 VanillaSunshine contient également `boy_surf.png` et `girl_surf.png`, ainsi que les sprites de course, vélo et pêche ; il ne contient pas de fichiers séparés nommés `*_dive_offset`.
- La documentation de Pokémon Essentials indique que, dans les versions récentes, le personnage peut utiliser le même charset pour Surf et Dive (`DiveCharset = boy_surf` / `girl_surf`). Cela suggère qu'un lot de six sprites Dive distincts n'est pas forcément nécessaire : les sprites Surf peuvent être réutilisés si le comportement de plongée retenu le permet.
- **Décision provisoire :** ne pas fabriquer ni importer six doublons sous de nouveaux noms. Garder les six sprites Surf Pokémon Z comme candidats disponibles ; confirmer leur compatibilité visuelle et le comportement de plongée au moment de l'architecture. Si la plongée exige une pose différente, rechercher alors un lot autorisé dédié.
- Les mentions « ne pas redistribuer » présentes dans les fichiers de crédits des packs PurpleZaffre/VanillaSunshine restent à respecter ; les autorisations particulières rapportées par le propriétaire doivent rester archivées avec leur portée exacte.

## 4. Interface — rubrique 03

**7 624 fichiers** sont présents dans la bibliothèque.

- Pack Galar/Montmoguri : **122 fichiers** (71 PNG, 48 BIN, 3 PAL).
- Pokémon Z : fonds de combat, images, transitions, fenêtres, animations et autres éléments.
- **Pokémon Royal v0.1.14 : 1 173 fichiers** extraits et copiés dans `assets/ui/pokemon-royal/extracted-staging/` et `03_INTERFACE/fichiers/pokemon-royal/extracted-staging/` : 712 animations, 189 transitions, 128 images, 111 fenêtres, 16 icônes et 17 polices. Manifestes SHA-256 générés ; le manifeste et le README sont également présents dans les deux emplacements. Import en staging uniquement : aucune interface existante remplacée. Les éléments de Téracristallisation repérés dans le lot restent exclus de la conception du jeu.
- Des composants sont disponibles, mais ils ne constituent pas automatiquement des écrans complets ni une interface web/mobile prête à l'emploi.
- Les éléments Téracristallisation sont exclus du jeu. La présence d'éléments Dynamax/Gigamax dans une source ne signifie pas leur adoption.

Les lacunes connues comprennent notamment des écrans complets de combat, Pokédex, HUD d'exploration, sauvegarde/chargement, paramètres, échanges et multijoueur ; les composants existants devront être complétés plus tard, après la constitution de la bibliothèque.

## 5. Tilesets, objets, audio et effets

### 04 — Tilesets
- **339 fichiers** physiques dans la bibliothèque, dont 66 fichiers Analog Studios Fantasy V2, 48 fichiers Forest Village V2 et 11 fichiers Dungeon V1 CC0.
- **569 ressources environnement/tilesets Re:Union DX** sont référencées dans `assets/reunion-dx/library/`, sans duplication systématique dans la rubrique 04.
- Les cartes/régions définitives restent liées au scénario et aux documents régionaux, qui sont en attente.

### 06 — Objets
- **5 788 fichiers** physiques.
- PokéSprite : 1 074 icônes d'objets + 1 074 variantes avec contour, et 11 fichiers de données.
- Pokémon Z : icônes et images d'objets supplémentaires.
- La présence d'une image ne signifie pas que l'objet est identifié, configuré ou utilisable dans le jeu.

### 07 — Audio
- **2 573 fichiers** dans la rubrique.
- Six bruitages CC0 d'interface/combat, trois effets originaux, sept boucles d’ambiance CC0, 51 effets Kenney RPG Audio, 130 effets Kenney Impact Sounds, 51 effets Kenney UI Audio, 100 effets Kenney Interface Sounds, 62 effets Kenney Digital Audio, 73 effets Kenney Sci-Fi Sounds et 22 effets Tyrbo Retro Jump and Movement en WAV + 22 en OGG CC0.
- Les 2 024 cris Pokémon sont rangés dans la rubrique Pokémon, pas ici.
- Musiques toujours en attente des sources prévues ; sept boucles d’ambiance CC0, 51 effets Kenney RPG Audio, 130 effets Kenney Impact Sounds, 151 effets Kenney UI, 62 effets Kenney Digital Audio, 73 effets Kenney Sci-Fi Sounds et 22 effets Tyrbo en WAV + 22 en OGG CC0 sont désormais intégrés.

### 08 — Effets visuels
- **442 fichiers** physiques.
- Les ressources Méga EBDX ont été importées : **480 fichiers** vérifiés par SHA-256 pour 96 formes visuelles, avec icônes et ressources associées selon le manifeste d'import.
- Les effets Pokémon Z et les ressources Re:Union sont également présents.
- Les dix GIF Méga fournis par le propriétaire sont un lot séparé en attente ; leur présence n'est pas prouvée par les exécutions du workflow.

### 09 — Données et mécaniques
- **622 fichiers** physiques, dont 554 fichiers Data et 27 fichiers PBS Pokémon Z, plus documents/manifeste et données Re:Union.
- Ce sont des données sources et références, pas la preuve que les mécaniques sont programmées.

## 6. Re:Union DX — collection séparée

État de référence précédent :
- 19 171 ressources staging.
- 18 490 ressources dans la bibliothèque Re:Union DX.
- 681 exclusions non promues : 635 UI, 44 battle UI/FX, 1 Pokémon, 1 objet.
- Les 4 416 ressources de personnages/PNJ et 569 tilesets/environnement ont été recensées comme présentes dans la bibliothèque Re:Union DX.
- Ne pas importer automatiquement les 681 exclusions : leur pertinence et leur autorisation doivent être établies pour chaque lot.

## 7. Imports terminés et preuves

| Import | Preuve / résultat | Statut |
|---|---|---|
| GameDataPacks Gen 9 statiques | Run `51293770602`, succès ; commit `9add42c63164c95fa0347eaad89ce37018a62558` ; 18 278 copies runtime + bibliothèque | Terminé |
| Sprites humains DS | Run `51287601892`, succès ; commit `b7d87205` ; 1 067 fichiers | Terminé |
| Icônes PC Gen 9 906–1025 | Run `51283792061`, succès ; commit `77c9ee559a5084a91f764d7d6d1867f3afbf415d` ; 240 PNG | Terminé |
| Pokémon Z exclusifs | Run `51274612670`, succès ; 17 espèces originales, 70 sprites associés, 70/70 copies SHA identiques | Terminé |
| EBDX Méga | Run `51272392047`, succès ; 480 fichiers vérifiés, 96 formes visuelles | Terminé |
| Cris Pokémon | Workflow d'import existant ; 1 351 latest + 673 legacy | Présents |

Liens :
- [Import GameDataPacks Gen 9](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51293770602)
- [Rapport GameDataPacks Gen 9](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/blob/main/bibliotheque/01_POKEMON/GAMEDATAPACKS_GEN9_STATIC_IMPORT.md)

## 8. Imports et ressources en attente

### Dix GIF Méga du propriétaire

Le workflow existe, mais ses journaux indiquent que les dix fichiers sources ne sont pas dans `incoming/mega-gifs/`. Les noms attendus sont :
- `IMG_1964(1).gif`
- `IMG_1963(1).gif`
- `IMG_1965.gif`
- `IMG_1962(1).gif`
- `IMG_1961(1).gif`
- `IMG_1960(1).gif`
- `IMG_1957(1).gif`
- `IMG_1958(1).gif`
- `IMG_1959(1).gif`
- `IMG_1956(1).gif`

Les runs `51274070230` et `51274044624` se sont terminés sans importer ces GIF ; les logs indiquent explicitement que le lot complet est toujours attendu. Le dossier contient actuellement seulement son README.

### Autres ressources manquantes ou non confirmées

| Besoin | Situation |
|---|---|
| Deux GIF arrière Pikachu Libre | Non trouvés ; aucune substitution statique |
| Six dive offsets | Absents du dépôt ; recherche de packs complets en cours |
| Quatorze quadruplets GIF Gen 9 | Couverture non confirmée ; compléter les fichiers exacts manquants |
| Musiques | En attente de sources utilisateur |
| Ambiances et bruitages additionnels | Sept boucles d’ambiance, 51 effets Kenney RPG Audio, 130 effets Kenney Impact Sounds, 151 effets Kenney UI, 62 effets Kenney Digital Audio et 73 effets Kenney Sci-Fi Sounds CC0 intégrés ; autres besoins à compléter |
| Cartes régionales définitives | En attente du scénario / Pokédex régional |
| 681 exclusions Re:Union DX | Non promues ; pas d'import automatique |
| 649 footprints GameDataPacks | Importées, 649 PNG en runtime + bibliothèque, provenance et SHA-256 vérifiés |

## 9. Règles de suivi pour les prochaines intégrations

1. Ne jamais annoncer une intégration sur la seule base d'un workflow déclenché : vérifier son résultat, le commit et les chemins réellement présents.
2. Distinguer les fichiers runtime `assets/`, les copies physiques `bibliotheque/*/fichiers/` et les références/index qui ne contiennent pas les binaires.
3. Ne pas compter deux copies du même fichier comme deux ressources uniques.
4. Ne pas remplacer un GIF animé par un PNG statique pour fermer artificiellement une lacune.
5. Ne pas importer de ressources tierces sans vérifier la permission applicable au fichier, au dépôt public et aux usages navigateur/mobile envisagés.
6. Ne pas lancer d'audit visuel, d'adaptation, de refonte d'interface ou de développement moteur tant que la constitution de la bibliothèque reste la priorité.
7. Actualiser ce registre après chaque lot importé ; les anciens manifestes historiques doivent être clairement datés et ne pas être présentés comme des totaux actuels.

**État opérationnel au relevé du 23 décembre 2026 :** extraction Pokémon Royal terminée et documentée (1 173 fichiers). Les imports audio HGSS et DPPT ont téléchargé/préparé leurs fichiers, mais leurs commits ont rencontré ou rencontrent encore des conflits de publication Git ; ces fichiers ne sont pas comptés comme intégrés tant que les chemins ne sont pas vérifiés sur `main`. Les lacunes listées ci-dessus restent à récupérer ou à clarifier.


## 10. Mise à jour du 24 décembre 2026 — environnements de combat

Après le relevé du 23 décembre, la bibliothèque a reçu **401 fichiers physiques** de fonds et sols de combat dans `04_TILESETS/fichiers/environnements-combat/` :

- 149 fonds Pokémon Z ;
- 154 fichiers Re:Union DX `Graphics/Battlebacks/`, hors sous-dossier `unused/` ;
- 98 PNG Re:Union DX EBDX `Graphics/EBDX/Battlebacks/`.

### Réconciliation de l'ancien total de 402

L'arborescence EBDX contient 99 fichiers, mais l'un d'eux est `EBDX/Battlebacks/battlebg/Test.gif`, un fichier de test. Il n'est pas retenu dans la bibliothèque. Le lot retenu est donc bien de 401 fichiers : 149 + 154 + 98. L'écart historique de 402 à 401 est expliqué ; aucune ressource de fond/sol retenue n'est manquante.

Le fichier `Teracristal.png` fait partie des 98 PNG EBDX conservés. Son original est intact et sa copie pourra servir de base visuelle aux antres de Méga Férox, conformément à la décision du propriétaire.

### Vérification des copies

Les 401 entrées de la bibliothèque ont été créées en réutilisant les blobs Git exacts des fichiers source. Le contrôle de l'arborescence après commit donne 401/401 fichiers, zéro manquant et zéro différence de blob. Les originaux sous `assets/` n'ont pas été modifiés.

Le manifeste détaillé est [ENVIRONNEMENTS_COMBAT_IMPORT.json](04_TILESETS/ENVIRONNEMENTS_COMBAT_IMPORT.json). Le total physique connu passe de 32 902 à **33 303 fichiers**. L'ancien manifeste SHA-256 global de 32 902 entrées reste un instantané antérieur ; les 401 nouveaux fichiers sont documentés dans leur manifeste complémentaire avec les SHA Git des blobs source.

Cette étape concerne uniquement le remplissage et le classement physique de la bibliothèque. L'audit visuel détaillé et toute conception ou intégration restent distincts.
