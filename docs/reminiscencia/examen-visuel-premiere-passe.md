# Examen visuel initial — Réminiscence V2.3

## Passe de référence

- Workflow : [run 51831875848](https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/51831875848)
- Commit du filtre : `9212463fa16aa08f2e7ce7590c4f80606c801325`
- Artefact temporaire : `reminiscencia-audit-report` (planches de contrôle visuel incluses ; rétention GitHub Actions limitée).
- Source examinée : archive Réminiscence V2.3 déjà inventoriée.

## Résultat après exclusions visuelles

Le rapprochement script → fichiers physiques donne maintenant :

- **330 références résolues** ;
- **61 scripts** ;
- **209 fichiers distincts** ;
- 301 références PNG et 29 références GIF ;
- parmi les fichiers distincts : 186 PNG et 23 GIF.

Répartition des 209 fichiers distincts :

| Dossier | Fichiers distincts |
|---|---:|
| Graphics/Pictures | 156 |
| Graphics/Windowskins | 31 |
| Graphics/Transitions | 12 |
| Graphics/Titles | 6 |
| Graphics/Characters | 3 |
| Graphics/Icons | 1 |
| **Total** | **209** |

Les planches contiennent 20 vignettes au maximum par page. Pour les GIF, seule la première frame est affichée ; les séquences complètes n'ont pas encore été contrôlées.

## Exclusions visuelles appliquées

Les fichiers suivants ont été identifiés comme Pokémon ou comme planches d'icônes Pokémon et retirés de la liste des candidats :

- `Graphics/Pictures/Gacha/Hoopa1.png` et `Hoopa2.png` : illustrations de Hoopa ;
- `Graphics/Pictures/testback.PNG` et `testfront.PNG` : images de Pokémon de test (Pikachu et Dracaufeu) ;
- `Graphics/Pictures/testscreen.PNG` : écran de test de combat contenant des Pokémon ;
- `Graphics/Pictures/badges.png` : planche d'icônes liée à l'interface Pokémon ;
- `Graphics/Pictures/category.png` : symboles de catégories/types Pokémon.

Ces exclusions ne signifient pas que toutes les autres images sont génériques : plusieurs restent des interfaces propres aux mécaniques de Réminiscence et sont classées séparément ci-dessous.

## Classification visuelle des candidats

### 1. Personnages humains et portraits

Les planches montrent notamment :
- Athan : `AthanIntro/AthanIdle.gif`, `Athan_gameover.png`, `AthanShiny/Athan_gameover.png` ;
- Anthony : `Blessings/AnthonyNods1.png` à `AnthonyNods3.png` ;
- personnages de mini-portraits : `DatingSimStuff/Mugs_Mini/Kyle.png` et `CeltayaGif.gif` ;
- Kyle et duo Athan/Kyle : `Kyle_gameover.png`, `Main Menu/AthanKyleShiny.png`, `megaCutIn/KyleMega.gif` ;
- Lucius : portraits dans `Mugshots/`, animation de menu, et séquences `Titulo/LuciusStanding.png` / `LuciusWalking.png` ;
- Suine : `SuineFires/Suine0.png`, `Suine1.png` et variantes portant le suffixe `Shiny` ;
- Antonio : `Titulo/Antonio.png`.

**Important :** les suffixes `Shiny` de ces chemins désignent des variantes de personnages humains dans cette bibliothèque ; ils ne doivent pas être assimilés à des sprites shiny Pokémon. Les images de portraits/cutscenes ne sont pas automatiquement des sprites overworld. Les feuilles Lucius et Antonio sont des candidates à examiner pour leur découpage, leurs directions et leur animation.

### 2. Interface générique ou potentiellement adaptable

Candidats visuels repérés :
- les 31 fichiers `Graphics/Windowskins/` : cadres et tuiles de fenêtres de 48×48, ainsi que deux skins de 192×128 et un élément de 96×48 ;
- éléments de navigation et de saisie : flèches, curseurs, touches de contrôle, champs de texte, onglets et barres ;
- éléments de menu et d'affichage : panneaux de pause, panneaux de chargement, cadres de notification `Object`, `ObjectLogro`, `ObjectWarning` ;
- interface de boutique : `martScreen.png` et `martSel.png` ;
- éléments de carte : `minimap_tiles.png`, `mapCursor.png`, fonds/ombres de carte ;
- fond d'interface d'objet : `Graphics/Icons/itemBack.png`.

Ces éléments sont seulement des candidats. Leur style, leur grille, leur découpage et leur comportement doivent être comparés aux besoins de Sunset Arise. Les dimensions ne prouvent pas la compatibilité avec le moteur cible.

### 3. Environnements et effets visuels

Éléments visibles pouvant servir de références ou de candidats :
- fonds de ciel, mer et météo : `Countdown/background.gif`, `backgroundNight.gif`, `FinalEscena/Clouds.png`, `FinalEscena/background.gif`, `NightClouds.png`, `NightSea.gif`, `NightThunder.png` ;
- effets : `FireParticle1.png`, `FireParticle2.png`, `RayitoTOTAL.gif`, `waterpondbubble.png` ;
- effets d'eau et masques de transition : `Transitions/water_1.png`, `water_2.png`, `black_curve.png`, `black_half.png`, `black_square.png`, `black_wedge_1..4.png` ;
- effets lumineux/titre : `Titles/custom_effect.png`, `gen_6_effect2.png`, `gen_6_particle.png`, `gen_6_particle2.png`, `gen_6_shine.png` ;
- ombres utilitaires : `Characters/shadow.png`, `shadowBig.png`, `shadowMid.png`.

Certains fonds appartiennent à des scènes précises ou à des mini-jeux ; ils ne sont pas automatiquement des environnements de carte. Les 3 fichiers du dossier `Graphics/Characters/` sont uniquement des ombres : cette passe ne révèle donc pas de pack de sprites humains overworld dans ce dossier.

### 4. Interfaces propres à des mécaniques de Réminiscence

Ces ressources sont conservées dans l'index comme références UI, mais ne doivent pas être confondues avec une interface générique prête à réutiliser :
- `evolutionbg.gif` : écran d'évolution Pokémon ;
- `hiddenMovebg.png` et `hiddenMoveStrobes.png` : interface de capacités secrètes ;
- `mapFly.png` : commande de vol/déplacement sur la carte ;
- `megaCutIn/cutin1.png`, `cutin2.png`, `KyleMega.gif` : séquence de Méga-Évolution ;
- `jukeboxbg.png` : interface iPoké ;
- `reminderbg.png`, `reminderSel.png`, `reminderButtons.png` : interface de rappel de capacités ;
- `heartscale.png` : icône d'objet Cœur d'Écaille, classée comme ressource d'objet plutôt que comme sprite Pokémon ;
- `badges.png` et `category.png` ont été exclus de la liste des candidats, car ce sont des planches d'icônes Pokémon.

Ces éléments peuvent rester utiles pour comprendre une mise en page ou une mécanique, mais leur usage direct dépend des décisions de conception de Sunset Arise.

### 5. Éléments de titre et contenu propre au jeu source

Les logos `Titulo/Logo.png`, `Titulo/LOGOINTRO.png` et `Titulo/big_bubble_0.gif` portent l'identité visuelle de Pokémon Réminiscence et ne sont pas des ressources à transférer telles quelles. Les boutons Continuer/Options/Salir et certains effets peuvent être étudiés séparément, sans reprendre le branding.

Les dossiers `Blessings`, `DatingSimStuff`, `Gacha`, `SkillTree`, `SuineFires`, `Tile Puzzle` et certaines scènes de titre regroupent des ressources liées à des fonctionnalités ou à des scènes spécifiques. Leur présence dans l'index ne les rend pas automatiquement pertinentes pour Sunset Arise.

## Limites et suites

- Le contrôle visuel a été effectué sur les vignettes des 209 fichiers retenus ; ce n'est pas une inspection pixel par pixel.
- Les GIF sont représentés par leur première frame dans les planches. Il reste à contrôler toutes les frames, leur durée, leur boucle et leur transparence.
- Les sprites humains doivent être examinés à leur résolution native pour confirmer les cellules, directions, pivots et usages réels.
- Les ressources d'environnement de cette passe sont des images référencées par scripts. Les autotiles, tilesets, panoramas et autres ressources d'environnement inventoriés séparément ne sont pas couverts par ces 209 fichiers.
- Aucun fonds de combat n'a été relié par cette passe aux scripts `PokeBattle_`. Les 26 Battlebacks de l'inventaire restent un audit séparé.
- Aucun test dans le moteur de Sunset Arise n'a été effectué.
- Aucun droit de réutilisation n'est confirmé par la présence d'un fichier dans l'archive ou par cet examen.

**Conclusion :** le contrôle visuel a éliminé les Pokémon identifiables et séparé les personnages humains, l'UI, les effets d'environnement et les interfaces propres aux mécaniques Pokémon. Les 209 fichiers constituent un index de candidats et de références, pas une liste blanche d'intégration.
