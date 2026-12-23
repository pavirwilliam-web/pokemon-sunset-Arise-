# Triage sémantique initial — interface Pokémon Royal

Date : 23 décembre 2026  
Dépôt : `pavirwilliam-web/pokemon-sunset-Arise-`  
Statut : inventaire structurel effectué ; classement visuel détaillé encore requis avant toute promotion Phaser.

## Périmètre et règle de prudence

Ce triage porte sur les **1 141 entrées** actuellement classées `interface_candidate` dans le manifeste des copies physiques. Il s'agit d'un triage par arborescence et noms de fichiers, pas d'une validation visuelle de chaque image.

Aucun fichier source n'a été supprimé, déplacé ou modifié dans `assets/ui/pokemon-royal/extracted-staging/`. Aucune ressource n'est promue dans l'interface active du jeu par ce document. Les copies physiques restent dans leur classement actuel. Les 32 ressources de combat et les 2 visuels titre/démarrage déjà exclus restent archivés séparément.

## Répartition exacte des 1 141 candidats

| Famille | Fichiers | Première lecture |
|---|---:|---|
| `Graphics/Animations` | 704 | Mélange d'effets de capacités/combat, d'effets d'environnement et d'animations de terrain ; ne pas assimiler à de l'UI. |
| `Graphics/Transitions` | 165 | Masques de transition, compositions VS, présentations de Ligue et effets de badges. |
| `Graphics/Pictures` | 126 | Mélange d'éléments d'interface, icônes illustrées, fonds de type, effets et illustrations de jeu. |
| `Graphics/Windowskins` | 111 | Cadres de fenêtres, dialogues, choix et variantes de style ; famille UI prioritaire. |
| `Graphics/Icons` | 16 | Icônes de poches du sac et directions ; famille UI prioritaire. |
| `Fonts` | 17 | Polices candidates ; vérifier rendu, couverture des caractères et conditions d'utilisation avant intégration. |
| Manifeste et README | 2 | Métadonnées de staging, pas des ressources graphiques. |
| **Total** | **1 141** | |

## Images — 126 fichiers dans Graphics/Pictures

Le nom et le chemin permettent les regroupements suivants :

- **28 icônes de Poké Balls** : `Graphics/Pictures/Balls/`.
- **18 fonds de types** : `Graphics/Pictures/FondosTipos/`, un par type.
- **9 visuels de médailles** : `Medallas0.png` à `Medallas8.png`.
- **22 images de trames de vent** : `FrameViento1.png` à `FrameViento22.png`.
- **16 autres ressources à dominante effet/transition** : écrans blanc/noir/gris, flash, soleil, turbo, vent et impacts.
- **33 ressources diverses à inspecter** : comprennent notamment des flèches, `expicon.png`, `keyitembg.png`, `objeto_nuevo*.png`, des fonds d'aide, des visuels d'introduction d'arène, des illustrations de légende Galar, des feux d'artifice et des éléments de pas/vélo.

Ces groupes sont un premier tri par chemin/nom ; l'aspect et l'usage réel doivent être confirmés par aperçu. Les illustrations Galar et les images de décor/effet ne doivent pas être prises automatiquement pour des panneaux UI.

## Animations — 704 fichiers dans Graphics/Animations

Le nom permet d'isoler **13 candidats d'animation de terrain/overworld** à examiner en premier :

- `Follower_ComeInOut.png`
- `Follower_Emote1.png`, `Follower_Emote2.png`, `Follower_Emote3.png`
- `Pokemon-Follow.png`
- `Overworld dust and grass.png`, `Overworld dust and grass azul.png`, `Overworld dust and grass yellow.png`
- `Overworld exclaim.png`
- `OBJ_arbol_corte_anim.png`
- `OBJ_golpe_roca_anim.png`
- `megaevo_OW.png`, `megaevo_OW_blanco.png`

Les **691 autres animations** ne sont pas automatiquement des éléments d'interface. Les noms comprennent de très nombreuses capacités, attaques, effets de statut et animations de combat. Elles restent candidates dans le manifeste pour ne rien perdre, mais doivent être triées visuellement et fonctionnellement entre effets de combat, effets d'environnement, retours visuels UI et ressources indéterminées. Une animation de capacité n'est pas un panneau UI simplement parce qu'elle s'affiche pendant un combat.

## Transitions — 165 fichiers dans Graphics/Transitions

Les noms indiquent plusieurs sous-familles, avec chevauchements entre les regroupements :

- **46 noms de famille Ligue** (`League_*`) : fonds et logos de présentation de Ligue. À considérer comme présentation d'écran/transition, pas comme fonds ou sols de combat.
- **75 noms liés aux compositions VS/champion** : éléments de composition d'affrontement, portraits/fonds/barres/éclats ; ce total inclut une partie des ressources `League_*`.
- **13 noms liés aux badges** : effets et séquences d'obtention de badge.
- **22 noms correspondant à des masques ou transitions génériques** : formes noires, variantes normales, Battle/Image et volets ; certains noms recoupent d'autres sous-familles.
- **15 autres noms** : éléments de transition ou de présentation à examiner.

Ces ressources restent dans le périmètre d'interface Royal décidé par le propriétaire, à l'exception des véritables fonds/sols/plateformes de combat déjà écartés. Les compositions VS et les présentations de Ligue sont des écrans de présentation ; ne pas les exclure comme battlegrounds.

## Familles UI prioritaires

1. **Windowskins (111)** : examiner les cadres, dialogues, choix et variantes ; regrouper les doublons visuels sans supprimer les originaux.
2. **Icons (16)** : vérifier les huit icônes de poche et les huit directions ; noter leur usage réel.
3. **Fonts (17)** : identifier les polices réellement utilisées par l'interface et tester les caractères français avant conversion/intégration.
4. **Pictures (126)** : distinguer les éléments de menu/service (flèches, exp, nouvel objet, fond d'aide, fonds de type, balles) des illustrations, effets et visuels de présentation.
5. **Transitions (165)** : séparer masques génériques, transitions de présentation VS/Ligue et éléments d'effets de badges.
6. **Animations (704)** : traiter séparément les 13 candidats overworld et les effets de combat/environnement/UI restants.

## Prochaine opération technique

Créer des planches-contact par famille (Windowskins, Icons, Pictures, Transitions, puis Animations par lots) et établir un registre visuel avec les champs :

- chemin source et SHA-256 ;
- aperçu/description observée ;
- rôle fonctionnel confirmé ;
- catégorie : UI / présentation VS-Ligue / effet combat / overworld / environnement / illustration / inconnu ;
- candidat Phaser : oui / adaptation nécessaire / non ;
- éventuel doublon et ressource de remplacement ;
- statut de vérification des droits et crédits.

**Ne pas modifier le script de synchronisation pour déplacer les 691 animations restantes à ce stade.** Leur présence dans le staging ne vaut pas validation UI, et leur déplacement prématuré risquerait de masquer des ressources utiles. Les décisions de classement physique viendront après inspection visuelle, avec copies et SHA-256 contrôlés.


## Validation visuelle — planches-contact générées le 23 décembre 2026

Le workflow `pokemon-royal-ui-visual-audit` (run `51453829765`) a terminé avec `completed / success`. L'artefact `pokemon-royal-ui-visual-audit` (9 436 834 octets) a été téléchargé et ses planches-contact ont été ouvertes pour les familles ci-dessous. Le script a contrôlé les 1 173 entrées du manifeste : **1 173 statuts OK, 0 divergence de taille/SHA-256**.

### Windowskins — 111 fichiers, inspection des quatre planches

La famille est visuellement confirmée comme une réserve d'éléments d'interface :
- grands windowskins et cadres génériques (dont `001-Blue01.png`, `Window.png`, `Windowskin.png`) ;
- nombreuses variantes de cadres de choix `choice*.png` ;
- flèches/indicateurs de pause ;
- familles de bulles et fenêtres de dialogue `speech dp*`, `speech hgss*`, `speech pl*`, ainsi que `SpeechShow.png`, `SignShow2To.png` et `shout.png` ;
- panneaux de signalétique HGSS et variantes de présentation.

**Décision provisoire :** conserver les 111 comme ressources UI candidates. Les regrouper par rôle/style et tester le découpage attendu par le moteur d'origine avant adaptation Phaser. Les images de 48×48, 80×80, 96×48 ou 192×128 ne sont pas des panneaux prêts à afficher tels quels : certaines sont des fenêtres découpables en zones/coins ou des éléments de skin. Aucun doublon ni remplacement n'est validé à ce stade.

### Icons — 16 fichiers, inspection de la planche

La planche confirme huit icônes de poche du sac (`bagPocket1.png` à `bagPocket8.png`) et huit marqueurs directionnels (`east.png`, `north.png`, `northeast.png`, `northwest.png`, `south.png`, `southeast.png`, `southwest.png`, `west.png`).

**Décision provisoire :** candidats UI confirmés. Vérifier l'échelle et les états d'affichage dans Phaser ; ne pas confondre les marqueurs directionnels avec des icônes de navigation de menu sans validation du code source.

### Pictures — 128 fichiers, inspection des cinq planches

La lecture visuelle confirme plusieurs sous-ensembles :
- Poké Balls en petites bandes/spritesheets (les images `ball_*.png`) : ressources UI/inventaire, à découper en frames ;
- fonds colorés par type `fondo_poke_*.png` : fonds de fiches/cartes ou panneaux de type, et non fonds de terrain de combat ;
- `Medallas0.png` à `Medallas8.png` : progression/collection de médailles ;
- `FrameViento*.png` : séquence d'effet de vent, pas une fenêtre UI ;
- `expicon.png`, `objeto_nuevo*.png`, `keyitembg.png`, `helpadventurebg.png`, `footset*.png`, flèches `leftarrow.png`/`rightarrow.png` : éléments d'interface ou de retour visuel à confirmer par usage ;
- illustrations et compositions de présentation (intro gym, légendes Galar, cadre/tableau, dirigeable) : illustration/présentation, pas UI générique ;
- `impact*.png`, `LE.png`, `Fuegos artificiales*.PNG`, `Turbo*.png`, `Viento*.gif`, fonds blanc/noir/gris et flash : effets/masques/transitions à séparer des composants UI.

Les visuels de titre/démarrage présents dans cette planche sont inclus uniquement pour audit de l'extraction ; ils restent exclus de la sélection active et archivés conformément à la décision précédente.

**Décision provisoire :** ne pas promouvoir les 128 en bloc. Garder les Poké Balls, fonds de type, médailles et aides comme candidats UI ; classer les autres par rôle (effet, transition, illustration, overworld) après vérification de leur appel dans le projet source.

### Transitions — 189 fichiers, inspection des sept planches

Les planches montrent clairement :
- masques et transitions génériques (dégradés, volets, shutters, wedges, flashs, effets lumineux) ;
- présentations de Ligue avec fonds/logos par type ;
- compositions VS/champion, barres, portraits de dresseurs et éléments de présentation ;
- séquences/effets de badges ;
- éléments de présentation Rocket et autres compositions de confrontation.

**Décision provisoire :** les présentations VS/Ligue, portraits, logos et effets de badges restent dans le périmètre UI/présentation défini par l'utilisateur. Les masques génériques sont des ressources de transition. Aucun de ces aperçus ne justifie de les classer comme fonds/sols/plateformes de combat exclus. Les éléments réellement destinés à une transition de combat devront être distingués des effets de capacité, qui restent une autre famille.

### Fonts — 17 fichiers, inspection du spécimen

Les 17 fichiers de police ont été chargés avec succès par Pillow et ont une empreinte conforme. La planche révèle cependant des rôles très différents :
- `liberation.ttf`, les quatre variantes Lato et les deux SourceCodePro rendent le texte français du spécimen de manière lisible ;
- les polices `power*` ont un rendu pixel/étroit cohérent avec une interface Pokémon, mais certaines semblent ne pas contenir tous les glyphes du spécimen (notamment le tiret cadratin, affiché comme un carré) ;
- `Sword.ttf` est une police décorative de titre ;
- `Annon.ttf` est une police symbolique, pas une police de dialogue ordinaire ;
- les fichiers Lato et SourceCodePro sont situés dans l'arborescence de documentation Ruby (`Data/Ruby Library 3.3.0/rdoc/...`) : leur présence ne prouve pas qu'ils sont des polices de jeu prévues par Royal.

**Décision provisoire :** ne pas déclarer les 17 polices prêtes à intégrer simplement parce qu'elles se chargent. Tester couverture Unicode française (accents, apostrophes, tiret, ponctuation), lisibilité aux tailles réelles et droits/provenance. Les polices décoratives/symboliques restent affectées à des usages spécialisés.

### Animations — 712 fichiers : génération confirmée, validation visuelle restante

Les 26 planches d'animations ont été générées et intégrées à l'artefact. Elles n'ont pas encore fait l'objet d'un examen visuel exhaustif ni d'une classification image par image. Les 13 noms de candidats overworld précédemment isolés restent prioritaires. Ne pas classer automatiquement les 712 comme UI ou comme combat sans inspection et vérification d'usage.

### Portée et limites de cette validation

Cette inspection confirme la nature visuelle générale des familles Windowskins, Icons, Pictures, Transitions et Fonts. Elle ne confirme pas encore :
- le rôle exact de chaque fichier dans le code de Pokémon Royal ;
- la découpe/animation attendue de chaque spritesheet ;
- la compatibilité directe Phaser, les dimensions d'affichage, les ancres ou le redimensionnement ;
- les droits de redistribution de chaque ressource.

Les originaux et copies physiques restent intacts. **Aucun fichier n'est supprimé, déplacé vers l'interface active ou converti sur la seule base des planches-contact.**


## Premier examen des planches Animations — sélection ciblée

Les planches `animations_01.jpg` à `animations_04.jpg`, `animations_06.jpg`, `animations_23.jpg`, `animations_25.jpg` et `animations_26.jpg` ont été ouvertes. Cet échantillon confirme que la famille mélange principalement des spritesheets d'effets de capacités, projectiles, impacts, explosions, météo et statuts, avec quelques éléments de terrain/overworld. Il ne constitue pas l'inspection complète des 712 fichiers.

Les éléments overworld précédemment isolés ont été retrouvés visuellement :
- `Follower_ComeInOut.png` et `Follower_Emote1.png` à `Follower_Emote3.png` : petites séquences/états liés au système de follower ; candidats overworld, à vérifier dans le code pour déterminer les déclencheurs et le découpage.
- `OBJ_arbol_corte_anim.png` et `OBJ_golpe_roca_anim.png` : séquences d'interaction avec arbre/rocher ; candidats overworld/environnement.
- `Overworld dust and grass*.png` : petits effets de poussière/herbe au sol ; candidats overworld.
- `Overworld exclaim.png` : indicateur de réaction au-dessus d'un personnage/événement ; candidat overworld/UI contextuelle.
- `Pokemon-Follow.png` : spritesheet associée par son nom au suivi Pokémon ; le rôle exact et le format des frames doivent encore être confirmés dans le code.
- `megaevo_OW.png` et `megaevo_OW_blanco.png` : séquences circulaires lumineuses ; candidats effet de Méga-Évolution en overworld, à distinguer des animations de Méga-Évolution en combat.

Les planches montrent également des ressources nommées `*Terrainenemybase.png` et `*Terrainplayerbase.png` dans la famille Animations. Leur présence dans l'archive de staging n'en fait pas des candidats UI : elles relèvent des bases/sols de combat et restent exclues de l'interface active conformément à la règle de classement physique.

**Décision provisoire :** maintenir ces candidats overworld dans le staging sans conversion. La classification par nom et aperçu ne suffit pas à déduire la cadence, le nombre de frames, les offsets ou les événements de déclenchement Phaser. Le reste des planches d'animations doit encore être parcouru avant tout classement définitif.


## Revue des 26 planches Animations — synthèse de couverture

Les 26 planches `animations_01.jpg` à `animations_26.jpg` ont maintenant été parcourues en vue d'ensemble. Le CSV `file-audit.csv` confirme **712 fichiers d'animation, tous avec statut OK**, empreintes SHA-256 conformes et 79 couples de dimensions distincts. La génération et l'intégrité sont donc confirmées ; la revue des planches permet de dégager les grandes familles, mais pas encore de valider chaque animation individuellement.

### Familles dominantes observées

1. **Animations de capacités et attaques** : très grand ensemble de spritesheets nommées par capacité, avec parfois des couches séparées (BG/FG, Opp, Ally) ou des variantes. Les préfixes `PRAS-`, `GEN8-`, `GEN9-` et `Gen 9 -` identifient des lots de capacités. Ce sont des ressources de combat, pas des panneaux d'interface.
2. **Effets génériques de combat** : impacts, coups, projectiles, explosions, flammes, eau, glace, éclairs, énergie, fumée, lumière, poussière et effets psychiques/élémentaires.
3. **Statuts et changements d'état** : animations de poison, confusion, sommeil/états, effets de statut mixtes et marqueurs. Elles peuvent soutenir les retours visuels de combat, mais leur affichage dépend du moteur de combat.
4. **Météo et terrains** : séquences de pluie/neige/soleil/vent et terrains électriques, herbeux, brumeux ou psychiques. Ce sont des effets d'environnement/combat ; les fichiers `*Terrainenemybase.png` et `*Terrainplayerbase.png` sont explicitement des bases de combat et restent exclus de l'UI active.
5. **Méga-Évolution et transformations** : animations dédiées, notamment `megaevo_OW.png` et `megaevo_OW_blanco.png` pour l'overworld, plus des animations de combat/transformations dans les lots de capacités.
6. **Overworld et interactions** : les candidats précédemment relevés (`Follower_*`, `Pokemon-Follow.png`, `Overworld dust and grass*.png`, `Overworld exclaim.png`, `OBJ_arbol_corte_anim.png`, `OBJ_golpe_roca_anim.png`) restent le petit sous-ensemble le plus évident pour l'exploration.
7. **Éléments à usage encore indéterminé** : certains noms tels que `BABACOMETRO.png`, `Stats.png`, `Status.png`, `Shiny.png`, `Shiny2.png`, `block.png`, `efftest4.png`, `Anima (1).png` et quelques fichiers sans nom fonctionnel clair nécessitent une vérification dans les scripts de Pokémon Royal avant de décider s'ils servent d'indicateurs UI, d'effets de combat ou de tests.

### Décision de classement provisoire

- **UI / exploration à examiner en priorité** : les animations de follower, de Pokémon accompagnateur, les réactions au-dessus des personnages et les interactions de terrain listées ci-dessus.
- **Effets de combat** : la majorité des spritesheets de capacités, projectiles, coups, impacts, statuts et transformations.
- **Environnement / météo** : séquences météo, terrains et effets de surface ; elles ne deviennent pas automatiquement des composants UI.
- **Exclus de l'UI active** : bases joueur/adversaire et autres éléments explicitement destinés aux plateformes/sols de combat.
- **Inconnus** : les noms non explicites et les éléments ressemblant à des indicateurs ; attendre la lecture du code source.

### Compatibilité Phaser — points à prévoir

Les planches montrent des formats hétérogènes : les 712 fichiers couvrent 79 tailles distinctes, et plusieurs spritesheets comportent des couches ou séquences séparées. L'import Phaser ne devra donc pas utiliser un découpage uniforme. Pour chaque animation retenue, il faudra établir :
- largeur/hauteur d'une frame et grille réelle (ou rectangles de frames) ;
- ordre de lecture, nombre d'images et durée par frame ;
- ancrage/offset et position relative à l'entité ou au champ de bataille ;
- couches BG/FG et distinction joueur/adversaire si présente ;
- conditions d'apparition et de fin ;
- éventuelles différences entre animation de combat et animation overworld.

Aucun atlas Phaser n'est créé dans cette étape. Les 712 fichiers restent intacts dans leur staging. Cette revue de couverture ne clôt pas le triage fonctionnel : le prochain contrôle utile est l'analyse des scripts de Pokémon Royal pour relier les noms de fichiers aux appels réels, puis la validation individuelle des seuls candidats UI/overworld et des éventuels indicateurs de combat.


## Complément après extraction complète de Game.rgssad — 23 décembre 2026

Le staging initial et le staging obtenu après reconstruction RGSSAD contiennent chacun les mêmes 1 173 ressources. La répartition confirmée par le manifeste RGSSAD est : 712 Animations, 189 Transitions, 128 Pictures, 111 Windowskins, 16 Icons et 17 Fonts.

### Correction du repérage automatique « Mega »

Le filtre de noms du manifeste RGSSAD remonte 10 fichiers contenant `mega`, mais ce résultat brut mélange les Méga-Évolutions et des noms d'attaques. Il ne faut donc pas traiter les dix comme des animations de Méga-Évolution.

**Candidats réellement liés à la Méga-Évolution (5 fichiers, d'après leur nom) :**
- `Graphics/Animations/GEN8- MegaEvolution.png`
- `Graphics/Animations/PRAS- MegaEvo BG.png`
- `Graphics/Animations/PRAS- MegaEvo.png`
- `Graphics/Animations/megaevo_OW.png`
- `Graphics/Animations/megaevo_OW_blanco.png`

**Faux positifs du filtre (5 fichiers d'attaques) :**
- `PRAS- Mega Kick BG.png`
- `PRAS- Mega Kick Opp BG.png`
- `PRAS- Megahorn BG.png`
- `PRAS- Megahorn.png`
- `PRAS- MegahornOpp BG.png`

Cette correction est une classification lexicale, pas une validation visuelle ou une preuve de comportement en jeu. Les cinq candidats Méga doivent être inspectés individuellement et leurs déclencheurs restent inconnus tant que les scripts consommateurs ne sont pas analysés.

### Séparation des 17 polices

Le manifeste confirme deux origines différentes :

**11 polices dans `Fonts/` du jeu :**
- `Annon.ttf`
- `Sword.ttf`
- `liberation.ttf`
- `power clear bold.ttf`
- `power clear.ttf`
- `power green narrow.ttf`
- `power green small.ttf`
- `power green.ttf`
- `power red and blue intl.ttf`
- `power red and blue.ttf`
- `power red and green.ttf`

**6 polices embarquées dans la bibliothèque Ruby/RDoc :**
- Lato Light, Light Italic, Regular, Regular Italic
- Source Code Pro Bold, Regular

Les six polices sous `Data/Ruby Library 3.3.0/rdoc/` ne doivent pas être considérées comme des polices choisies par Pokémon Royal pour son interface. Elles proviennent du générateur de documentation Ruby embarqué. Les onze polices sous `Fonts/` sont les seules candidates directes à un examen d'usage dans le jeu, sans préjuger de leurs licences ni de leur compatibilité navigateur.
