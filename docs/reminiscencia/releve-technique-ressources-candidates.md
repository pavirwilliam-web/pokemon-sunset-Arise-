# Réminiscence — relevé technique précis des ressources candidates

Source : inventaire local de l’archive V2.3 (+DLC 1), extrait du rapport de workflow précédent. Ce document est un relevé de métadonnées et de noms ; il ne remplace pas une inspection visuelle ni la lecture du code source.

## Icônes d’objets

- 2 161 fichiers dans Graphics/Icons.
- 1 444 fichiers dans Graphics/Icons/IconPoke : exclus.
- 717 fichiers hors IconPoke : candidats non-Pokémon.
- Parmi ces 717 : 709 fichiers de la famille item (708 fichiers numérotés et itemBack.png), plus bagPocket1.png à bagPocket8.png.
- 701 fichiers de la famille item ont une dimension de 48 × 48.
- 16 fichiers hors dimension 48 × 48 doivent être vérifiés séparément (certains peuvent être des éléments d’interface ou des variantes de format).

Important : l’inventaire n’établit pas encore la signification de chaque itemNNN. La correspondance doit être tirée des définitions d’objets et des références des scripts, pas devinée à partir du numéro.

## Sprites de personnages et PNJ — Graphics/Characters

516 fichiers au total. Familles de noms identifiées comme candidates :
- NPC génériques : 49 fichiers.
- trainer / trchar / trback / trfront : famille de 72 fichiers selon le filtre de préfixes de la passe précédente ; vérifier les doublons de comptage et la fonction réelle de chaque variante.
- PORT1 à PORT12 : 12 fichiers à identifier.
- Personnages nommés : Anthony, Artica, Athan, Bernadette, Enju, Eva, Flint, Fuuo, Gin, Hilda, Kyle, Lucius, Lumeria, Lusamino, Lyssa, Mahina, Mina, Moira, Oliver, Petra, Rivas, Rojo, Sek et Zaza.

Objets/décors repérés dans ce même dossier : Balloon, BalloonPop, Balloons, Barrera, Bayas1, Bayas2, CofreAzul, CofreCongelado, CofreMonedo, CofreMonedoRaro, Detonador, Fountain, Items1, Lamparas Taberna, Puertas 1, Puertas 2, WaterBeam et molino bw2.

Noms à isoler et inspecter avant tout classement : AnilloHoopaGrande, AnilloHoopaMini, CorviknightOliver, LugiaBrilloAnthony, LugiaFlyingAnthony et LugiaGiroAnthony. Les noms montrent un risque de mélange entre personnages, éléments de décor et contenus Pokémon.

Les sous-dossiers AthanShiny, LuciusShiny, FuuoShiny, EnjuShiny, RaiuShiny et SuineShiny ne doivent pas être repris en bloc : ils contiennent des variantes de personnages et potentiellement des ressources Pokémon.

## Windowskins

117 fichiers. Les familles de noms comprennent :
- cadres : 001-Blue01, Window, Windowskin, Windowskin2, darkBox, empty, goldskin, signskin ;
- choix : choice 1 à choice 28, choice dp, choice ug ;
- bulles : speech dp, speech hgss, speech pl, speech ug, speech em, speech frlg, speech rs ;
- panneaux : BW, BW2, DPP, HGSS, LetsGO, ORAS, SM, XY, Jess_Letreros et variantes de panneaux.

Les noms de fichiers suggèrent des thèmes de générations différentes ; ils ne prouvent pas que les scripts chargent toutes les variantes.

## Pictures — 2 093 fichiers

Répartition des sous-dossiers les plus volumineux :
| Dossier | Fichiers |
|---|---:|
| Mugshots | 592 |
| AthanBubbles | 196 |
| DatingSimStuff | 116 |
| LuciusFireAnim | 113 |
| MahiBubblesAnim | 100 |
| PokemonAmie | 88 |
| PrimichanBubblesAnim | 70 |
| Titulo | 62 |
| FuuoBubblesAnim | 50 |
| Logros | 38 |
| AthanExtraBubbles | 34 |
| FondosVN | 32 |
| Blessings | 29 |
| Tile Puzzle | 26 |
| HelpUI | 24 |
| Main Menu | 24 |
| FinalEscena | 22 |
| AthanShiny | 16 |
| Mapa | 14 |
| Poffin | 14 |
| LuciusShiny | 12 |
| Bolsa | 10 |
| EffectivenessCheck | 10 |
| PrimichanIntro | 10 |
| Teclas | 10 |
| SkillTree | 9 |
| intro_dating_sim | 9 |
| Gacha | 4 |
| Opciones | 2 |

PokemonAmie et EffectivenessCheck sont à exclure si les visuels sont exclusivement dédiés aux systèmes Pokémon. Les portraits, bulles et illustrations de personnages doivent être classés dans la bibliothèque personnages/dialogues, pas rangés automatiquement dans l’UI générale.

## Environnements — dimensions observées

| Famille | Fichiers | Dimensions fréquentes |
|---|---:|---|
| Autotiles | 82 | 384×128 (40 fichiers), 96×128 (11), 1920×128 (6) |
| Tilesets | 29 | 256×2368 (15), puis formats verticaux longs |
| Fogs | 27 | dimensions variées, notamment 640×480 (6) |
| Panoramas | 27 | 640×512 (11), 640×480 (3) |
| Transitions | 32 | 512×384 (17) |

Les dimensions verticales des tilesets et dimensions multiples des autotiles suggèrent des conventions de découpage à documenter. Ne pas supposer une taille de tuile ni un format de spritesheet sans lire le chargeur correspondant.

## Fonds de combat

26 fichiers dans Graphics/Battlebacks :
- 9 PNG statiques ;
- 17 GIF animés ;
- tous en 640×480 ;
- 88 frames pour battlebgBellTowerTop.gif, 19 pour battlebgEstelar.gif, 18 pour battlebgMarPetalos.gif, 17 pour battlebgTrigo.gif et 16 pour battlebgVolcan.gif ;
- battlebgBurnedTowerAlt.gif et battlebgFalls.gif sont les deux GIF pour lesquels l’inventaire ne détecte pas d’alpha.

Le fait que 24 fichiers soient détectés avec alpha ne garantit pas que la transparence soit utile ou correcte dans le moteur. Il faut contrôler le compositing sur le fond de scène.

## Contrôle de périmètre

- Les dossiers Battlers et BattlersAlt restent exclus.
- IconPoke reste exclu.
- Les animations d’attaques Pokémon restent exclues.
- Battlebacks est la seule famille de ressources de combat conservée dans ce périmètre.
- Aucun contenu brut de l’archive n’est publié dans ce dépôt par cet audit.

## Prochaine validation nécessaire

1. Extraire localement les ressources candidates dans un environnement de travail non-public.
2. Générer des planches de contact internes pour inspecter Characters, Icons hors IconPoke, Mugshots, Windowskins, Pictures UI et animations non-combat.
3. Lire les scripts source correspondants pour confirmer chemins, découpage, identifiants et fonctions.
4. Créer une fiche par famille avec compatibilité, dépendances, limites mobiles et statut de droits.
