# Pokémon Réminiscence V2.3 + DLC 1 — inventaire des ressources réutilisables de Projet X

## Objectif et règle de conservation

L'objectif est de constituer une bibliothèque de ressources visuelles et sonores réutilisables pour Projet X. On conserve toute ressource pouvant contribuer au jeu : interface, carte, dialogue, exploration, équipe Pokémon, combat, inventaire, effets, environnements et transitions.

**Ne pas supprimer une famille parce qu'elle n'est pas un menu classique.** Les ressources Pokémon sont une partie essentielle du jeu et doivent rester dans la bibliothèque, au même titre que les icônes d'objets et les composants d'interface.

Les ressources source sont conservées comme références intactes. Les adaptations destinées à Projet X seront des copies dérivées, avec nom, provenance et correspondance vers l'original documentés. Les variantes linguistiques, états sélectionnés/non sélectionnés, versions shiny, directions, animations et tailles différentes ne doivent pas être fusionnées ou écartées sans comparaison.

## Provenance et volume global

- Source : Pokémon Réminiscence V2.3 + DLC 1.
- Exécution d'audit : GitHub Actions Run 17, `51848846357`.
- Archive analysée : 16 346 fichiers.
- Types détectés : 12 580 images, 2 778 fichiers audio, 948 fichiers de données/binaires, 14 fichiers texte/données et 26 autres fichiers.
- Les décomptes ci-dessous sont des comptages de chemins par dossier dans l'inventaire, pas des décomptes de composants uniques après dédoublonnage.
- Aucun asset source n'est encore copié dans le dépôt ; le rapport d'audit et les inventaires servent de référence.

## Inventaire des grandes familles graphiques

| Famille source | Fichiers repérés | Décision Projet X |
|---|---:|---|
| `Graphics/Icons` | 2 161 | **Tout conserver** : icônes d'objets et icônes Pokémon séparées en sous-bibliothèques. |
| `Graphics/Icons` hors `IconPoke` | 717 | Conserver les icônes générales, notamment objets, catégories et poches du sac. |
| `Graphics/Icons/IconPoke` | 1 444 | **Conserver les icônes Pokémon** : elles serviront à l'équipe, aux menus, à la sélection et aux fiches Pokémon. |
| `Graphics/Pictures` | 2 093 | Conserver et classer les fonds, menus, bulles, fenêtres, cartes, panneaux et composants d'écran réutilisables. |
| `Graphics/Windowskins` | 117 | Conserver les cadres, fenêtres, bulles, panneaux, choix et variantes de style. |
| `Graphics/Characters` | 516 | Conserver les personnages secondaires, sprites de carte, animations et ressources de scène ; seuls Athan, Kyle et Lucius sont évalués comme personnages principaux. |
| `Graphics/Battlers` | 6 629 | Conserver les représentations de combat Pokémon, en distinguant face/dos, shiny et autres variantes. |
| `Graphics/Animations` | 829 | Conserver les animations et effets ; identifier les effets de combat, capacités, captures et interactions. |
| `Graphics/Tilesets` | 29 | Conserver les tilesets de terrain et d'intérieur pour l'étude des environnements et de la construction des cartes. |
| `Graphics/Autotiles` | 82 | Conserver les autotiles, notamment les transitions naturelles de sols, eaux et bordures. |
| `Graphics/Battlebacks` | 26 | Conserver les fonds de combat et leurs variantes. |
| `Graphics/Panoramas` | 27 | Conserver les panoramas et fonds d'environnement. |
| `Graphics/Fogs` | 27 | Conserver les brouillards et couches d'ambiance. |
| `Graphics/Transitions` | 32 | Conserver les transitions d'écran et effets de passage. |
| `Graphics/Titles` | 15 | Conserver les éléments d'écran titre, présentation et crédits. |

## Interface générale et navigation

### Menus, fenêtres et commandes

- `Graphics/Pictures/Main Menu/` — 24 fichiers : éléments du menu principal.
- `Graphics/Pictures/HelpUI/` — 24 fichiers : panneaux et aides d'interface.
- `Graphics/Pictures/Teclas/` — 10 fichiers : touches et indications de commandes.
- `Graphics/Pictures/Opciones/` — variantes d'options à conserver.
- `Graphics/Windowskins/` — 117 fichiers : fenêtres, cadres, bulles et panneaux.
- Flèches et curseurs : `uparrow`, `downarrow`, `leftarrow`, `rightarrow`, `selarrow`, `mapCursor` et variantes.
- `pause`, `pause_alt`, `helpbg`, `helpadventurebg`, `helpArrowKeys` et icônes de touches sont des candidats d'interface confirmés par les références de scripts.

Les variantes anciennes, alternatives et linguistiques sont gardées tant que leur différence visuelle et leur usage n'ont pas été vérifiés.

### Dialogue et bulles

Conserver les ressources de fenêtres de texte et de dialogue, les Windowskins, les portraits et les familles de bulles :
- `Graphics/Pictures/AthanBubbles/` — 196 fichiers.
- `Graphics/Pictures/AthanExtraBubbles/` — 34 fichiers.
- `Graphics/Pictures/FuuoBubblesAnim/` — 50 fichiers.
- `Graphics/Pictures/MahiBubblesAnim/` — 100 fichiers.
- `Graphics/Pictures/PrimichanBubblesAnim/` — 70 fichiers.
- `Graphics/Pictures/Mugshots/` — 592 portraits et expressions.

Ces ressources peuvent servir aux dialogues, réactions, communications et scènes. Les bulles liées à un personnage ne doivent pas être considérées comme le seul système de dialogue : conserver aussi les cadres génériques et les fenêtres de texte.

### Carte et navigation du monde

Conserver séparément :
- l'interface de carte : `Graphics/Pictures/Mapa/` (14 fichiers), `mapbg`, `mapCursor`, `mapFly`, `mapRegion*`, `mapPlayer*`, `mapHidden*` ;
- les ressources de mini-carte : `minimap_tiles` et éléments de curseur ;
- les ressources de monde : 29 tilesets, 82 autotiles, 27 panoramas et 27 fogs ;
- les transitions : 32 fichiers, notamment les transitions d'eau, de fondu, d'ouverture et d'entrée en combat.

La carte d'interface (carte consultable par le joueur) et les éléments qui composent les cartes du monde sont deux catégories distinctes. Les deux sont conservées.

## Équipe Pokémon, Pokédex et combat

**Les ressources Pokémon sont explicitement incluses dans la bibliothèque de Projet X.**

### Icônes et équipe

- Garder les 1 444 fichiers de `Graphics/Icons/IconPoke`.
- Garder les 717 icônes hors de ce sous-dossier, notamment les icônes d'objets et de poches.
- Conserver les panneaux et fonds d'équipe : `partybg`, `partyPanel*`, `partyHP*`, `partyBall*`, `partyCancel*`, `partyPanelRect*`, `partyPanelRound*`.
- Conserver les éléments de résumé Pokémon : `summary*`, `statinfo`, `statuses*`, `types*`, `pokedexTypes`, `ribbons`, `movinfo`, `summarymovesel` et variantes.
- Conserver les icônes d'état, types, objets tenus, Poké Balls, statuts et catégories.

### Représentations de combat

- `Graphics/Battlers/Front` et `Graphics/Battlers/Back` : conserver les deux angles.
- `Graphics/Battlers/FrontShiny` et `Graphics/Battlers/BackShiny` : conserver les variantes shiny.
- `Graphics/Battlers/Eggs` : conserver les œufs et ressources associées.
- Conserver les fonds `Graphics/Battlebacks` et les 829 ressources de `Graphics/Animations`, en distinguant les effets Pokémon des éléments d'interface.

### Sac, objets et services

- `Graphics/Pictures/Bolsa/` — 10 fichiers, plus les fonds `bagbg*`, `bagReg`, `bagSel`, `bagSlider`.
- `Graphics/Icons/item*`, `itemBack`, `bagPocket*` — icônes d'objets et catégories.
- Boutique : `martScreen`, `martSel`, et le skin de fenêtre associé.
- Conserver les ressources de stockage, échange, élevage, évolution, capture et cadeaux mystérieux lorsqu'elles sont présentes : elles pourront servir à des écrans correspondants dans Projet X.

## Menu propre au personnage principal : équipement

Projet X comporte une différence de conception importante : le personnage contrôlé par le joueur combat lui aussi et possède ses propres PV et statistiques.

Il faut donc créer un écran/onglet **Équipement du personnage**, en reprenant le style visuel des composants Réminiscence, sans le confondre avec l'équipe Pokémon.

Éléments à prévoir dans la future adaptation :
- un nouveau bouton ou onglet « Équipement » dans le menu principal, cohérent avec les boutons existants ;
- une fiche du personnage avec portrait/sprite, PV et statistiques ;
- un emplacement et une présentation de l'équipement porté ;
- des états visuels normal, sélectionné, indisponible et équipé, alignés sur les composants existants ;
- une navigation et des panneaux cohérents avec le sac et les menus de l'équipe.

Cet écran est une **création spécifique à Projet X** : Réminiscence fournit le langage visuel et les composants de référence, mais on ne prétend pas qu'un bouton d'équipement du protagoniste existe déjà dans les fichiers source.

## Autres familles à conserver comme ressources candidates

- `Logros/` — 38 fichiers : succès et récompenses.
- `Poffin/` — 14 fichiers : mini-système de préparation.
- `EffectivenessCheck/` — 10 fichiers : retours d'efficacité de combat.
- `Summary/` et `SummaryNuevo.png` — fiches et résumés.
- `Titulo/` — 62 fichiers : éléments de présentation/titres.
- `FondosVN/` — 32 fonds de scènes.
- `DatingSimStuff/`, `SkillTree/`, `Tile Puzzle/`, `PokemonAmie/`, `Gacha/` : conserver dans une catégorie « systèmes annexes / réserve », sans imposer leur intégration.
- `Graphics/Titles` — 15 ressources.
- Particules, météo, overlays, animations d'évolution, transitions et effets visuels : conserver et classer par usage.

## Limite repérée dans le premier croisement avec les scripts

Le premier rapport `SCRIPT_RESOURCE_REFERENCES.md` n'est pas exhaustif pour l'interface Pokémon : le filtre de ce premier passage excluait explicitement `IconPoke` et les références de certains scripts d'équipe, de résumé, de stockage et de Pokédex. Cela n'enlève aucun fichier de l'inventaire physique, mais signifie que leur usage réel dans les scripts n'a pas encore été entièrement relié.

**Conséquence :** les 1 444 icônes Pokémon et les composants d'équipe/résumé sont bien conservés dans le périmètre, mais leur validation script par script et leurs planches visuelles dédiées constituent une passe complémentaire obligatoire. Ne pas marquer ces familles comme vérifiées tant que cette passe n'est pas terminée.

## Méthode de réanalyse et livrables à produire

1. Générer des planches visuelles séparées par famille : Windowskins, menus, sac, carte, bulles, portraits, icônes générales, icônes Pokémon, équipe/résumé, combat, tilesets/autotiles, transitions et effets.
2. Relever pour chaque fichier : chemin source exact, dimensions, format, transparence, nombre de frames, variante/langue/état, famille fonctionnelle et décision de conservation.
3. Croiser les ressources avec les références de scripts pour identifier ce qui est réellement appelé dans le jeu, sans écarter les ressources non référencées qui restent visuellement utiles.
4. Marquer les doublons exacts par hash, mais garder les variantes visuelles et fonctionnelles distinctes.
5. Distinguer les ressources prêtes à réutiliser, celles à adapter, celles qui servent de référence stylistique et celles qui restent en réserve.
6. Préparer une fiche de conception de l'écran « Équipement du personnage » en s'appuyant sur les panneaux d'équipe, de résumé, de sac et les fenêtres existantes.
7. Ne pas commencer l'intégration technique avant la fin de l'inventaire des familles utiles. Les originaux restent intacts ; les adaptations sont des copies séparées.

## Références internes

- Workflow : `.github/workflows/projet-x-reminiscencia-audit.yml`.
- Run 17 : `51848846357`.
- Artefact : `reminiscencia-audit-report`.
- Fichiers d'audit : `inventory.json`, `inventory.csv`, `SCRIPT_RESOURCE_REFERENCES.md`, planches visuelles et métadonnées GIF.


---

# Passe d'analyse ciblée — interfaces (Pokémon reportés)

## Périmètre de cette passe

Cette passe porte sur les interfaces du joueur et les écrans de navigation/systèmes annexes. **L'analyse détaillée des interfaces Pokémon (icônes Pokémon, équipe, résumé, stockage, Pokédex et écrans de combat Pokémon) est reportée à une étape ultérieure**, conformément à l'ordre demandé. Les fichiers correspondants restent préservés dans l'inventaire global et ne sont ni supprimés ni déclarés inutiles.

Les nombres ci-dessous viennent du CSV de l'archive d'audit. Ils comptent les fichiers présents dans les dossiers ; ils ne signifient pas que chaque image a déjà été inspectée individuellement ou que son usage en jeu est entièrement prouvé.

## Catalogue fonctionnel des interfaces repérées

| Famille | Ressources / chemins connus | Ce que cela semble fournir | État de connaissance |
|---|---|---|---|
| Menu principal | `Graphics/Pictures/Main Menu/` (24 fichiers), `CajaMenu.png`, `CajaMenu_EN.png` | Boutons et éléments de navigation du menu principal, avec variantes linguistiques. | Famille identifiée ; composition exacte de chaque bouton à confirmer visuellement. |
| Pause / menu en jeu | `pause.png`, `pause_alt.png`, flèches et sélecteurs | Bandeau/commande de pause et navigation dans les options en cours de partie. Les deux variantes doivent rester disponibles. | Références de scripts trouvées pour pause et pause_alt. |
| Fenêtres / cadres | `Graphics/Windowskins/` (117 fichiers) | Cadres de texte, panneaux, choix, fenêtres et variantes de styles inspirées de différentes générations Pokémon. | Présence et dimensions inventoriées ; rendu et compatibilité de chaque skin à comparer. |
| Dialogue générique | `CajaTexto.png`, `CajaTextoNormal.png`, Windowskins de parole et de choix | Fond/cadre de dialogue et présentation de texte. | Ressources présentes ; association exacte entre scripts et skins à compléter. |
| Dialogue illustré / portraits | `Graphics/Pictures/Mugshots/` (592 fichiers, sous-dossiers compris) | Portraits de personnages et expressions pour les dialogues/scènes. | Famille repérée ; les portraits eux-mêmes ne sont pas tous à analyser dans cette passe d'interfaces. |
| Bulles de personnages | `AthanBubbles/`, `AthanExtraBubbles/`, `FuuoBubblesAnim/`, `MahiBubblesAnim/`, `PrimichanBubblesAnim/` | Bulles illustrées et séquences de réactions propres à certains personnages, avec variantes shiny présentes dans certains sous-dossiers. | Familles comptées et repérées ; séquences et conditions d'affichage à vérifier. |
| Aide / commandes | `HelpUI/` (24 fichiers), `helpbg.png`, `helpadventurebg.png`, `helpArrowKeys.png`, `helpCkey.png`, `helpXkey.png`, `helpZkey.png`, `helpF5key.png` | Écrans d'aide et pictogrammes de touches/commandes. | Références de scripts identifiées pour le fond d'aide et les icônes de touches. |
| Options | `Opciones/` (2 fichiers), `CajaMejoras.png` / `CajaMejoras_EN.png` | Éléments graphiques de réglages et d'options. | Famille repérée ; liste des paramètres et comportement à documenter depuis les scripts. |
| Carte consultable | `Mapa/` (14 fichiers), `mapbg.png`, `mapCursor.png`, `mapFly.png`, `mapRegion0.png`, `mapRegion1.png`, `mapPlayer000.png`, `mapPlayer001.png`, `mapHiddenBerth.png`, `mapHiddenFaraday.png` | Écran de carte, curseur, position du joueur, repères de régions, lieux cachés et déplacement rapide. | Références de scripts confirmées pour le curseur et le déplacement rapide ; sous-famille carte inventoriée. |
| Mini-carte | `minimap_tiles.png`, `mm cursors.png`, `Map_Mouse.png` | Tuiles, curseurs et pointeur pour une mini-carte ou une navigation cartographique. | Rôle plausible par nom et dimensions ; raccord exact à l'écran à confirmer. |
| Sac / inventaire | `Bolsa/` (10 fichiers), `bagbg1.png`, `bagbg2.png`, `bagbg3.png`, `bagbg5.png`, `bagReg.PNG`, `bagSel.png`, `bagSlider.png` | Fonds du sac, sélection de catégorie/objet et barre de défilement. | Références de scripts trouvées pour bagReg, bagSel et bagSlider. |
| Boutique | `martScreen.png`, `martSel.png` | Fond de boutique et élément de sélection d'une entrée/option. | Références de scripts trouvées pour les deux ressources. |
| Aide au voyage / améliorations | `CajaViaje.png`, `CajaViaje_EN.png`, `CajaAyuda.png`, `CajaAyuda_EN.png`, `CajaMejoras.png`, `CajaMejoras_EN.png` | Boutons ou panneaux d'accès à des fonctions de voyage, d'aide et d'amélioration. | Références de scripts repérées ; fonction précise de chaque panneau à confirmer dans son écran complet. |
| Sauvegarde / chargement | `loadPanels.png`, `loadbg.png` | Panneaux de sauvegarde/chargement et fond associé. | Références de scripts trouvées pour loadPanels. |
| Nommer / saisie | `namingbg.png`, `naming2bg.png`, `namingTab1.png` à `namingTab3.png`, `namingControls.png`, `namingMode.png`, `namingShadow.png`, `namingStorage.png`, `NamingCursor1.png` à `NamingCursor3.png` | Écran de saisie de nom, onglets, contrôles, curseur et panneaux de stockage. | Plusieurs références de scripts trouvées ; famille fonctionnelle clairement identifiable. |
| Notifications / objets obtenus | `Object.png`, `ObjectLogro.png`, `ObjectWarning.png`, `reminderbg.png`, `reminderButtons.png`, `reminderSel.png` | Fenêtres d'objet obtenu, récompense/succès, avertissement et rappel. | Ressources présentes ; déclencheurs et textes à vérifier. |
| Succès | `Logros/` (38 fichiers au total, dont sous-dossier `img/`) | Icônes et éléments visuels des succès/réalisations. | Famille identifiée ; écran complet à reconstituer. |
| Écran de fin / game over | `gameover.png`, `gameover_alt.png`, `Fin.png`, `hallfamebars.png`, `hallfamebg.png` | Défaite/fin de partie et présentation de résultats ou palmarès. | Ressources repérées ; variante et contexte d'utilisation à confirmer. |
| Lecteur musical | `jukeboxbg.png` | Fond d'une interface de jukebox/lecteur musical. | Référence de script trouvée ; commandes et contrôles graphiques à inventorier. |
| Cadeau mystère / échange | `mysteryGiftbg.png`, `tradebg.png` | Fonds pour écran de cadeau mystère et échange. | Présence confirmée ; détails d'écran à reporter à l'analyse de ces systèmes. |
| Éclosion / évolution | `hatchbg.png`, `evolutionbg.gif`, `evolutionbg_test.png` | Fonds/animation d'éclosion et d'évolution. | Référence de script trouvée pour evolutionbg ; GIF à inspecter en lecture complète avant réutilisation. |
| Capacités de terrain | `hiddenMovebg.png`, `hiddenMoveStrobes.png` | Panneau et effets d'activation d'une capacité de terrain. | Références de scripts trouvées ; conserver comme interface système. |
| Efficacité en combat | `EffectivenessCheck/` (10 fichiers), `upEffectiveArrow.gif`, `downEffectiveArrow.gif` | Indicateurs de résultat/efficacité. | Famille repérée ; le système de combat sera traité dans une passe séparée. |
| Jukebox, gacha et mini-jeux | `Gacha/` (4 fichiers), `Tile Puzzle/` (26 fichiers), `Poffin/` (14 fichiers), `SkillTree/` (9 fichiers) | Interfaces de systèmes secondaires/mini-jeux. | À garder en réserve ; pas de décision d'intégration à ce stade. |

## Windowskins : structure constatée

Les 117 fichiers de `Graphics/Windowskins/` se répartissent entre :
- 15 skins/fichiers de base ou de style nommés (par exemple `001-Blue01`, `BW`, `BW2`, `DPP`, `HGSS`, `LetsGO`, `ORAS`, `SM`, `XY`, `Window`, `Windowskin`, `Windowskin2`, `SpeechShow`, `SignShow2To`) ;
- 28 images `choice*` pour les choix et leurs variantes ;
- 20 images `speech dp*`, 20 images `speech hgss*`, 20 images `speech pl*`, plus des variantes `speech em`, `speech frlg`, `speech rs`, `speech ug*` ;
- 10 variantes dans `Jess_Letreros/` ;
- des éléments complémentaires tels que `darkBox`, `empty`, `goldskin` et `signskin`.

Ce décompte décrit les noms et groupes du dossier, pas une certification que tous les fichiers sont interchangeables. Les skins de parole et de choix doivent être comparés par rendu, notamment pour les bordures, coins et marges de découpe.

## Ressources d'écran racine à ne pas perdre

Le dossier `Graphics/Pictures/` contient 322 fichiers directement à sa racine, en plus des sous-dossiers. Il mélange de vraies pièces d'interface et des illustrations de scènes. Les éléments d'interface repérés comprennent notamment :
- navigation : `arrows.png`, `uparrow.PNG`, `downarrow.png`, `downarrow_alt.png`, `leftarrow.png`, `rightarrow.png`, `rightarrow2.png`, `selarrow.png`, `selarrowwhite.png`, `selarr.png` ;
- inventaire et objets : `bag*`, `category.png`, `categoryIcon.png`, `item.png`, `mail.png`, `keyitembg.png`, `heartscale.png` ;
- commandes et navigation : `FastForward*.png`, `help*`, `pause*`, `Map_Mouse.png`, `mm cursors.png` ;
- fenêtres et retours : `Caja*.png`, `Object*.png`, `Ventanitadescripcion.png`, `ventanitastats.png`, `windowskin.png` ;
- sauvegarde et saisie : `load*`, `naming*` ;
- écrans système : `gameover*`, `hallfame*`, `jukeboxbg.png`, `mysteryGiftbg.png`, `reminder*`, `mart*`, `tradebg.png`.

Les autres images racine en 640×480 ou formats proches comprennent de nombreuses illustrations de scénario, overlays, fonds et animations de scène : elles ne doivent pas être classées automatiquement comme éléments d'interface.

## Ressources à conserver sans les analyser maintenant

Pour respecter le périmètre de cette étape, les interfaces exclusivement liées à l'équipe Pokémon, aux fiches/résumés, à la boîte PC, au Pokédex, aux icônes Pokémon et à l'interface de combat Pokémon sont **réservées pour une passe ultérieure**. Elles restent dans la bibliothèque source et seront analysées après validation du catalogue des interfaces générales.

## Limites et niveau de validation

- **Inventaire physique :** les chemins, dimensions et nombres de frames des images sont présents dans le CSV.
- **Usage confirmé par script :** certaines ressources (pause, aide, sac, carte, boutique, nommage, chargement, évolution, capacités de terrain, game over) sont citées dans `SCRIPT_RESOURCE_REFERENCES.md`.
- **Usage déduit du nom/dossier :** plusieurs familles (mini-carte, succès, rappels, jukebox, échange, cadeau mystère, fenêtres de voyage) ont une fonction plausible mais demandent confirmation.
- **Inspection visuelle :** les planches globales de l'archive sont des planches de tri, pas des planches spécifiques à chaque interface ; elles ne suffisent pas à valider chaque écran ou chaque état.
- **Compatibilité Projet X :** aucune ressource n'est encore déclarée « intégrable telle quelle » avant vérification de la résolution cible, du système d'affichage, des découpes, des états et des textes.

## Ordre de travail retenu

1. Terminer le catalogue des interfaces générales ci-dessus.
2. Examiner visuellement chaque famille et relier ses images aux classes/scripts qui les affichent.
3. Documenter les dimensions, états, variantes de langue et dépendances.
4. Classer chaque ressource : réutilisation directe, adaptation, référence graphique ou réserve.
5. Définir les écrans manquants de Projet X, dont l'écran Équipement du personnage.
6. Reprendre ensuite, dans une passe distincte, les interfaces Pokémon.


## Passe visuelle 1 — premiers constats confirmés sur les planches

Les planches générales `visual-review/contact-sheet-01.jpg` à `contact-sheet-07.jpg` ont été examinées. Elles donnent un premier aperçu visuel des ressources, mais ne constituent pas une validation exhaustive : elles présentent une sélection d'images issue du tri général, et non chaque fichier de chaque famille d'interface.

### Éléments désormais confirmés visuellement

| Élément | Constat visuel | Utilité / conséquence pour Projet X |
|---|---|---|
| Boutons de menu | Les images `Titulo/Continuar.png`, `Titulo/Opciones.png` et `Titulo/Salir.png` sont des boutons horizontaux bruns arrondis, avec texte blanc pixelisé et bordure double. | Bonne référence de cohérence pour les boutons de navigation. Le bouton Équipement pourra reprendre ce langage, après vérification du menu réellement utilisé en jeu. |
| Menu principal | `Main Menu/Background.png` montre un fond bleu sombre à motif répétitif ; `Main Menu/Flecha.png` est un curseur/flèche vertical en plusieurs états ; une image de personnages Athan/Kyle est également présente dans ce dossier. | Le menu associe un fond décoratif, un curseur animé et des éléments illustrés. Il ne faut pas traiter le dossier comme une simple collection de boutons. |
| Boutons de fonctions | `CajaAyuda.png`, `CajaMejoras.png` et `CajaViaje.png` sont des bandeaux horizontaux d'environ 198×42 px, avec libellés espagnols et petite touche de commande à droite. | Ce sont des composants de navigation réutilisables comme référence de dimensions et de hiérarchie visuelle. Les libellés devront être traduits/adaptés pour Projet X, sans modifier les originaux. |
| Aide | `HelpUI/fondo.png` est un fond illustré ; `HelpUI/descFondo.png` est un panneau sombre ; `HelpUI/unknown.png` est un bandeau de titre ; `HelpUI/Flecha.png` est une colonne de flèches animées. Les touches C, X, Z et F5 sont aussi fournies en images séparées. | Le système d'aide est composé de plusieurs couches et pictogrammes de touches, pas d'une image unique. |
| Carte du monde | `Mapa/base_shade.png` est une carte illustrée de plusieurs îles/territoires sur fond océanique ; `Mapa/Pergamino.png` est un élément vertical décoratif ; `Mapa/arrow.gif` est une flèche animée ; `Mapa/darkthingy.png` est une forme d'ombre/masque. | La famille carte comprend une vraie représentation du monde et des pièces d'interface. Préserver séparément la carte, son masque, ses curseurs et ses décorations. |
| Curseur de carte / vol | `mapCursor.png` présente deux cadres rouges de sélection ; `mapFly.png` montre un pictogramme de déplacement rapide. | Ces deux fichiers sont des éléments fonctionnels distincts, à relier aux actions de sélection et de voyage rapide. |
| Sac | `bagReg.PNG` est une petite icône de commande F5 ; `bagSel.png` est une longue barre de sélection avec flèche ; `bagSlider.png` est un curseur vertical bleu. | La famille sac contient des composants de navigation/contrôle, pas seulement des fonds. Vérifier leur rôle dans le script avant de les renommer. |
| Boutique | `martScreen.png` montre deux panneaux beige encadrés sur fond gris ; `martSel.png` est une barre horizontale de sélection. | Le visuel de boutique repose sur des panneaux et une sélection séparée. À réutiliser comme référence d'écran de service. |
| Chargement | `loadPanels.png` montre plusieurs panneaux rectangulaires superposés/empilés, avec zones d'accent cyan dans la planche. | Probable assemblage de panneaux d'emplacements/slots ; inspecter le script avant d'affirmer le nombre ou la fonction exacte des slots. |
| Notifications | `Object.png`, `ObjectLogro.png` et `ObjectWarning.png` sont trois bandeaux horizontaux beige, beige décoré et sombre, de hauteurs différentes (57, 88 et 126 px). | Il existe plusieurs niveaux de notification : objet, succès et avertissement. Conserver les trois variantes comme composants distincts. |
| Options | `Opciones/Libro.png` et `Libro2.png` montrent une interface en forme de livre ouvert/carnet, avec lignes de réglages. | L'écran Options a une identité visuelle dédiée ; ne pas le remplacer automatiquement par une simple fenêtre générique. |
| Jukebox | `jukeboxbg.png` montre un appareil/écran stylisé avec une zone centrale d'affichage et un bandeau supérieur. | Il s'agit d'un écran dédié, pas d'un simple fond décoratif. Les boutons/commandes restent à repérer. |
| Capacités de terrain | `hiddenMovebg.png` est une bannière orange à motif Poké Ball ; `hiddenMoveStrobes.png` est un petit élément d'effet. | Conserver ensemble le panneau et son effet, sans fusionner leurs fichiers. |
| Évolution | `evolutionbg.gif` est une animation de fond turquoise/rose (9 frames dans l'inventaire). | Ressource animée ; la durée, la boucle et le déclenchement doivent être vérifiés avant adaptation. |
| Avance rapide | `FastForward.png`, `FastForward2.png`, `FastForward3.png` montrent trois états/dessins de flèches de vitesse. | Probables états d'un même contrôle ; conserver les trois et comparer leurs usages dans les scripts. |
| Écran de titre | Le dossier `Titulo/` contient des boutons Continuer/Options/Sortir, une flèche, le logo et des éléments animés. | L'écran titre est un ensemble de couches et de composants. Les boutons ont une base visuelle réutilisable pour d'autres menus. |

### Conclusions de cette première inspection

1. Le style de l'interface Réminiscence est composite : plusieurs familles utilisent des palettes et cadres différents (brun, bleu, beige, orange, gris/noir). Il ne faut donc pas imposer un seul Windowskin à tous les écrans.
2. Plusieurs composants sont découpés en images séparées (fond, curseur, bouton, pictogramme, panneau, masque). Pour l'implémentation, il faudra documenter les assemblages et leurs états, pas seulement l'image finale.
3. Les libellés espagnols visibles dans certains boutons sont intégrés dans les images. Pour une interface française, il faudra probablement créer des copies localisées ou reconstruire ces boutons, plutôt que simplement changer la langue du texte du moteur.
4. Les planches générales montrent aussi des illustrations de scénario, personnages, fonds et effets. Elles ne doivent pas être ajoutées au catalogue des interfaces simplement parce qu'elles sont dans `Graphics/Pictures`.
5. Aucun de ces constats ne certifie encore la compatibilité avec la résolution, le moteur ou le système d'interface de Projet X. On confirme ici le contenu visuel et la fonction probable, pas l'intégration technique.

### À faire dans la prochaine passe visuelle

- Générer des planches dédiées, avec toutes les images de `Main Menu`, `HelpUI`, `Mapa`, `Bolsa`, `Windowskins` et les composants UI racine concernés.
- Ouvrir les GIFs d'interface image par image et relever leur nombre de frames, boucle et cadence.
- Comparer les états normaux/sélectionnés et les variantes linguistiques.
- Extraire les références exactes de scripts pour les menus, la carte, le sac, la boutique, les options et le chargement afin de reconstruire chaque écran à partir de ses composants.


## Passe visuelle 2 — composants de saisie, cadres et états de fenêtre

Cette passe s'appuie sur les planches de contrôle visuel 08 à 11 de l'artefact Run 17 et sur le croisement des références de scripts. Elle reste limitée aux interfaces générales ; aucune interface Pokémon n'est analysée ici.

### Saisie et navigation dans les menus

| Ressource | Constat visuel / données | Fonction étayée | Décision Projet X |
|---|---|---|---|
| `namingControls.png` (480×206) | Bandeau large découpé en zones de commandes ; les libellés visibles indiquent des actions de saisie et de validation. | Le script `TextEntry.rb` le charge avec l'écran de saisie. | Conserver comme composant de contrôle ; refaire les libellés si les commandes Projet X diffèrent. |
| `namingMode.png` (180×44) | Trois petits boutons jaunes alignés, libellés espagnols. | Présentation/sélection du mode de saisie ; chargé par `TextEntry.rb`. | Conserver les états et produire une version localisée séparée si nécessaire. |
| `namingTab1.png`, `namingTab2.png`, `namingTab3.png` (472×220 chacun) | Trois grands panneaux quadrillés de couleurs distinctes : rose, jaune et bleu. | Onglets ou pages de saisie ; les trois sont explicitement chargés par `TextEntry.rb`. | Garder les trois thèmes comme variantes d'un même composant, sans les fusionner. |
| `namingStorage.png` (144×40) | Petite rangée de quatre écrans/appareils. | Élément d'interface secondaire chargé par `TextEntry.rb`, probablement lié à la sélection de caractères/stockage ; rôle précis à confirmer dans le script complet. | Conserver ; ne pas surinterpréter sa fonction avant lecture du flux complet. |
| `namingShadow.png` (44×14) | Petit élément d'ombre. | Utilisé à plusieurs endroits par `TextEntry.rb`. | Conserver comme couche décorative indépendante. |
| `NamingCursor1.png` à `NamingCursor3.png` | Trois curseurs séparés relevés dans les références du script. | États/variantes de curseur de saisie. | Conserver les trois ; comparer leur cadence et leur état d'affichage. |
| `pause.png`, `pause_alt.png` (160×28 chacun) | Deux bandes horizontales très fines, avec motifs de flèches/indications répétées. | Chargées dans les scripts de fenêtre/moteur ; les deux variantes sont utilisées par `SpriteWindow_MK.rb`. | Conserver les deux variantes. Ce sont des composants de commande/indication, pas des fonds d'écran de pause complets. |
| `reminderButtons.png` (152×32) | Deux boutons turquoise avec flèches opposées. | Chargé avec `reminderbg` et `reminderSel` par `MoveRelearner.rb`. | Conserver le trio comme interface de sélection/rappel. |
| `reminderSel.png` (258×144) | Panneau beige/brun avec une zone de sélection. | Élément de sélection du système de rappel de capacités, confirmé par le script. | Conserver comme panneau fonctionnel ; son usage peut inspirer d'autres listes. |
| `reminderbg.png` (640×480) | Fond beige encadré occupant le format écran. | Fond du système de rappel, confirmé par `MoveRelearner.rb`. | Conserver comme écran dédié ; ne pas le confondre avec une fenêtre générique. |

### Windowskins et cadres de choix

L'inspection des planches 09 à 11 précise un point important : le dossier `Graphics/Windowskins/` mélange plusieurs formats de composants et ne doit pas être traité comme un lot de 117 cadres interchangeables.

- `001-Blue01.png` (192×128) et `Windowskin.png` (192×128) sont des feuilles de composants de fenêtre. La planche montre notamment des zones de fond, des contrôles directionnels et des éléments d'état ; elles doivent être découpées/interprétées selon le système de fenêtres du moteur.
- `Windowskin2.png`, `Window.png`, `SpeechShow.png`, `SignShow2To.png` et les variantes de style restent des feuilles distinctes à comparer.
- Les 28 fichiers `choice 1.png` à `choice 28.png` font chacun 48×48. Visuellement, ce sont de petits cadres carrés décoratifs de styles et couleurs variés, et non des fenêtres de dialogue complètes. Les scripts `PScreen_Options.rb` et `PScreen_Options_NEW.rb` chargent les variantes `choice 2` à `choice 28` : leur présence est donc directement liée au système d'options.
- Les variantes `choice dp.png` et `choice ug.png` sont également à préserver même si leur usage exact n'est pas confirmé dans cette extraction.
- Les familles `speech dp 1..20`, `speech hgss 1..20` et `speech pl 1..20` sont des variantes de 96×48 ; les variantes `speech em`, `speech frlg`, `speech rs`, `speech ug*` et les skins de panneaux d'enseignes complètent le dossier.
- Les fichiers `Jess_Letreros/*` ont des dimensions très hétérogènes (par exemple 144×480, 256×96, 768×192) : ce sont des références de styles/enseignes à conserver séparément, pas des skins standards à appliquer sans adaptation.
- `goldskin.png` (48×48) est utilisé dans les scripts de boutique (`PScreen_Mart_OLD.rb` et `Tiendas.rb`) ; `empty.png` et `darkBox.png` sont des composants additionnels à conserver.

**Conséquence d'implémentation :** avant de réutiliser un Windowskin, il faudra identifier le format de découpe attendu par la classe de fenêtre cible (coins, bords, centre, curseur, flèches, opacité et couleurs). Les fichiers 48×48 de choix ne remplacent pas une feuille de fenêtre 192×128.

### Transitions et éléments visuels de changement d'écran

Les planches 09 montrent plusieurs ressources du dossier `Graphics/Transitions/` :
- `black_curve.png`, `black_half.png`, `black_square.png` et `black_wedge_1..4.png` sont des masques géométriques noirs de dimensions variées, adaptés à des transitions de fermeture/ouverture par forme.
- `smGlow1.png` est un anneau lumineux coloré.
- `vs.png` est un logo « VS » ; `vsFlash.png` est un élément de flash associé.
- `water_1.png` et `water_2.png` présentent des effets d'eau. Ils sont à classer comme effets/transitions, pas comme composants de menu.

Ces ressources sont préservées dans le catalogue général, mais leur compatibilité dépendra du mécanisme de transition de Projet X.

### Avance rapide et contrôles système

Les trois images `FastForward.png`, `FastForward2.png` et `FastForward3.png` (références script confirmées dans `PSystem_System.rb` et `Turbo Anim.rb`) forment une famille de contrôles d'avance rapide. Le script dédié les charge dans une séquence : elles doivent être conservées comme états/frames d'un même indicateur plutôt que comme trois icônes indépendantes.

### Conclusions de la passe 2

1. L'écran de saisie de nom est un assemblage complet de fond, onglets, contrôles, modes, curseurs, ombres et élément de stockage. Il est plus riche qu'une simple boîte de texte.
2. Les cadres de choix et les feuilles Windowskin sont de nature différente. Les fichiers `choice 2..28` sont effectivement référencés par les deux scripts d'options, tandis que `001-Blue01` est référencé par les scripts de fenêtres et `Windowskin`/`goldskin` par les scripts de messages et de boutique.
3. La boutique et le système de rappel disposent de panneaux/éléments de sélection propres ; il faut conserver les assemblages complets plutôt que récupérer seulement les fonds.
4. Les images `pause` sont de petites bandes de commande et ne suffisent pas à reconstruire à elles seules un écran pause.
5. Les transitions forment une famille à part entière : elles ne doivent pas être rangées dans les menus même si elles accompagnent les changements d'écran.

### Prochaine passe visuelle

La suite doit porter sur les familles de dialogues génériques et de notifications, puis sur les écrans système non-Pokémon : menu principal et titre (inventaire complet des composants), options et aides (assemblage et états), carte et sac (écrans complets), sauvegarde/chargement, boutique, jukebox, notifications et écrans de fin. Les bulles et portraits de personnages seront répertoriés comme interfaces de dialogue illustré, sans faire ici l'audit des personnages eux-mêmes.


## Passe visuelle 3 — titre, aide, boutique, sauvegarde et notifications

Cette passe complète l'observation des planches 02 à 07. Elle permet de mieux distinguer les véritables composants d'interface des illustrations de personnages et des systèmes annexes présents dans le même dossier `Graphics/Pictures`.

### Écran titre et menu principal

La famille `Graphics/Pictures/Titulo/` constitue un ensemble de composants distinct du dossier `Main Menu/` :

- `Continuar.png`, `Opciones.png` et `Salir.png` sont des boutons bruns arrondis avec texte blanc pixelisé (184×48). `Continuar.png` porte le libellé « Jugar » dans la version observée ; ce bouton est donc un bon modèle de bouton de navigation, mais son texte doit être adapté au contexte Projet X.
- `Flecha.png` (40×224) est une bande verticale contenant plusieurs flèches ; elle sert de ressource de curseur/animation.
- `Logo.png` (640×480) est le visuel du logo dans un fond transparent/clair selon la planche ; `LOGOINTRO.png` est une composition d'introduction distincte.
- `Sombra.png` (1408×30) est une bande d'ombre/décoration.
- `Bubbles.gif` (640×480, 8 frames) montre des bulles rondes portant des catégories de menu (histoire, extra, etc.) en espagnol ; `Bubbles_EN.gif` est la variante anglaise. Ce sont des boutons/entrées de menu animés, pas des bulles de dialogue de personnage.
- `big_bubble_0.gif` (640×480, 8 frames) est une composition animée de présentation/identité visuelle, à distinguer des boutons individuels.
- `Main Menu/Background.png` et `Main Menu/Flecha.png` sont des ressources de menu séparées : le fond bleu à motif répétitif et la flèche verticale animée forment une autre composition. Le dossier contient aussi une illustration de personnages ; cette illustration ne doit pas être classée comme composant de navigation.

**Décision :** conserver le menu titre et le menu principal comme deux compositions/familles liées, sans présumer qu'ils utilisent exactement le même système de navigation. Garder les boutons localisés ES/EN et leurs animations comme variantes distinctes.

### Aide et commandes

Les planches confirment la structure en couches du système d'aide :
- `HelpUI/fondo.png` (640×480) : fond illustré de l'écran d'aide.
- `HelpUI/descFondo.png` (640×480) : panneau/fond de zone de description.
- `HelpUI/unknown.png` (358×48) : bandeau horizontal de titre/entrée, visible avec un libellé de remplacement.
- `HelpUI/Flecha.png` (40×320, 1 image dans l'inventaire) : colonne de flèches répétées.
- `helpbg.png` (512×384) : panneau/fond complémentaire de l'aide.
- `helpArrowKeys.png` (72×44) et `helpCkey.png`, `helpF5key.png`, `helpXkey.png`, `helpZkey.png` (44×42 chacun) : touches illustrées et groupe de flèches directionnelles.

Les scripts `Ayudas UI.rb` et `Pantalla Final y Controles.rb` chargent plusieurs éléments de `HelpUI`. Les icônes de touches doivent être considérées comme des éléments d'une légende de commandes ; elles ne remplacent pas la logique d'entrée du moteur.

### Boutique et écran de chargement

- `martScreen.png` (640×480) présente deux zones beige encadrées sur un fond gris : un panneau carré à droite et un panneau horizontal en bas. `martSel.png` (312×34) est une barre de sélection horizontale. Les scripts `Tiendas.rb` et `PScreen_Mart_OLD.rb` référencent ces deux ressources ; le skin `goldskin.png` est aussi utilisé par les boutiques. La boutique est donc un assemblage de fond, sélection et fenêtre, et non une seule image.
- `loadPanels.png` (408×536) est une composition verticale de plusieurs panneaux sombres, avec des zones soulignées/cyan ; `PScreen_Load.rb` et `PScreen_Load_NEW.rb` la chargent. `loadbg.png` est un fond distinct. Le nombre et le rôle précis des zones ne sont pas déduits de la seule image : il faut suivre le script de chargement avant de parler de slots de sauvegarde.

### Notifications et rappels

Les trois bandeaux de notification sont visuellement distincts :
- `Object.png` (322×57) : bandeau beige simple.
- `ObjectLogro.png` (322×88) : bandeau beige plus haut, avec décor floral.
- `ObjectWarning.png` (322×126) : panneau sombre, plus haut, pour avertissement/notification particulière.

Leurs dimensions et leur rendu indiquent des gabarits différents ; ils ne doivent pas être ramenés à un seul panneau redimensionné. `Object.png` est chargé par `FastItemGet.rb` et `ObjectWarning.png` est référencé par `Map Scroll.rb`. Le rôle exact de chaque texte et le déclencheur de `ObjectLogro.png` restent à confirmer dans les scripts correspondants.

### Carte, sac et jukebox — précisions visuelles

- `mapCursor.png` (64×32) contient deux cadres de sélection rouges de tailles différentes ; `mapFly.png` (64×32) est un pictogramme distinct de déplacement rapide. Ces images ne constituent pas la carte elle-même.
- `bagSel.png` (282×44) est une longue barre de sélection avec flèche ; `bagReg.PNG` (44×24) est un petit indicateur F5 ; `bagSlider.png` (32×46) est le curseur vertical. Les trois sont référencés dans `PScreen_Bag.rb` et `PScreen_Bag_NEW.rb`.
- `jukeboxbg.png` (512×384) montre un lecteur/appareil avec un écran central et une commande « Salir » ; le script `PScreen_Jukebox.rb` le charge. L'image de fond ne suffit pas à identifier toutes les commandes de lecture : celles-ci restent à relever séparément.

### Séparation des familles et réserves

Les planches montrent aussi des ressources qui ressemblent à des interfaces mais appartiennent à des systèmes spécifiques :
- `DatingSimStuff/` contient ses propres barres, fiches de résultats, menus et mini-bulles de portrait ; les conserver dans la réserve « système annexe », sans les utiliser comme système de dialogue général par défaut.
- `SkillTree/` contient un fond, un sélecteur et une barre de défilement dédiés à l'arbre de compétences ; conserver l'ensemble en réserve.
- `Titulo/Bubbles.gif` et `Bubbles_EN.gif` sont des boutons/catégories du menu titre, alors que les dossiers `AthanBubbles`, `FuuoBubblesAnim`, `MahiBubblesAnim` et `PrimichanBubblesAnim` correspondent à des bulles de personnage. Ne pas mélanger ces deux notions.
- Les portraits, illustrations de game over, personnages et fonds de scène visibles sur les planches ne sont pas des composants d'interface simplement parce qu'ils se trouvent dans `Graphics/Pictures`.

### Bilan consolidé des trois premières passes visuelles

Le catalogue identifie désormais les principaux assemblages et composants généraux : titre/menu, aide, options, fenêtres, saisie, dialogue/notifications, carte, sac, boutique, chargement/sauvegarde, jukebox, transitions et interfaces annexes. Les références de scripts confirment plusieurs chargements concrets, mais l'artefact ne contient pas les assets source eux-mêmes : les planches donnent des aperçus de première frame et ne permettent pas encore de tester les écrans en fonctionnement.

**État de validation :** les fonctions visuelles probables sont mieux établies ; la reconstruction exacte des écrans, l'ordre d'empilement des couches, les conditions d'affichage et les états interactifs restent à confirmer dans les scripts complets. Aucune interface générale n'est déclarée intégrable sans adaptation avant ce contrôle.


## Passe visuelle 4 — architecture des dialogues, portraits et bulles

Cette passe classe les ressources de dialogue sans faire l'audit des personnages. Les images de portraits sont considérées comme des composants d'interface associés au texte ; l'analyse de leur contenu narratif ou de l'aptitude des personnages à être jouables reste hors périmètre.

### A. Dialogue générique : moteur de fenêtres et de texte

Les scripts présents dans l'export identifient une chaîne de rendu plus large qu'une seule image de boîte de dialogue :

| Script | Rôle déduit du nom et de sa place dans l'export | Ce qu'il faut vérifier avant intégration |
|---|---|---|
| `0460 Window.rb` | Classe de fenêtre de base. | Dimensions, marges, bordures, opacité, origine et découpage des skins. |
| `0470 SpriteWindow_OLD.rb` | Ancienne implémentation de fenêtres dessinées en sprites. | Dépendances historiques et fonctions encore utilisées. |
| `0480 SpriteWindow_MK.rb` | Implémentation alternative/plus récente de fenêtres en sprites. | Différences exactes avec OLD ; ne pas supposer qu'elles sont interchangeables. |
| `0490 DrawText.rb` | Rendu du texte dans les fenêtres. | Police, alignement, retours, vitesse, couleur, ombre et pagination. |
| `0500 Messages.rb` | Gestion des messages et des fenêtres de message. | Types de message, choix, sons, déclenchement et conditions d'affichage. |
| `1910 Textlog.rb` | Historique/registre des messages affichés. | Navigation dans l'historique, conservation et limites. |
| `2060 Mugshots(Dcha).rb` / `2070 Mugshots(Izda).rb` | Gestion de portraits placés à droite ou à gauche. | Ancrage, priorité, remplacement, expressions et synchronisation avec le texte. |

**Point de vigilance :** les références de ressources déjà extraites confirment notamment le chargement de `Windowskin`, `goldskin` et `empty` par `Messages.rb`. Cela prouve qu'au moins plusieurs styles de fenêtre sont gérés par le système de messages, mais ne suffit pas à reconstituer tous les types de fenêtres ni leurs paramètres. Les scripts complets ne sont pas inclus dans l'artefact de rapport actuellement disponible ; cette partie est donc une cartographie des modules et de leurs dépendances connues, pas une validation ligne par ligne du code.

### B. Portraits de dialogue (Mugshots)

Le dossier `Graphics/Pictures/Mugshots/` contient **592 fichiers**. Il s'agit d'une bibliothèque d'images de portrait utilisée pour accompagner les dialogues et certaines scènes d'interface.

Les noms de fichiers indiquent plusieurs variantes d'expression et d'état, par exemple :
- portraits de base ou nommés simplement ;
- variantes émotionnelles (ex. `Angery`, `Smile`, `Write`) ;
- variantes avec suffixes `Mouth`, `Arms` ou combinaisons de ces éléments ;
- variantes shiny pour certains portraits.

La présence de fichiers de bouche et de bras séparés suggère des compositions ou animations par couches pour certaines expressions. Ce point doit être confirmé dans les scripts `Mugshots(Dcha)` et `Mugshots(Izda)` avant de décider si les couches doivent être assemblées à la volée ou si chaque image est affichée indépendamment.

**Classement Projet X :**
1. conserver la bibliothèque complète et ses noms/chemins ;
2. identifier les portraits de base, expressions et couches animables ;
3. garder les versions droite et gauche comme deux modes d'affichage d'un même système ;
4. créer ultérieurement une interface de dialogue générique indépendante des portraits spécifiques, afin que le texte reste fonctionnel même sans illustration.

### C. Bulles et dialogues illustrés propres aux personnages

Le dossier comporte plusieurs familles distinctes dont les volumes sont établis par l'inventaire :

| Famille | Fichiers recensés | Interprétation prudente |
|---|---:|---|
| `AthanBubbles/` | 196 | Ensemble de bulles/écrans illustrés associés à Athan, avec variantes normales et sous-dossier shiny. |
| `AthanExtraBubbles/` | 34 | Série complémentaire de bulles/illustrations associées à Athan. |
| `FuuoBubblesAnim/` | 50 | Ressources d'animation de bulles associées à Fuuo ; les noms `Loop*` indiquent des éléments de séquence. |
| `MahiBubblesAnim/` | 100 | Ressources d'animation de bulles associées à Mahi ; éléments de séquence `Loop*`. |
| `PrimichanBubblesAnim/` | 70 | Ressources d'animation de bulles associées à Primichan ; éléments de séquence `Loop*`. |
| **Total** | **450** | Volume combiné de ces cinq familles, sans compter les portraits Mugshots. |

Les scripts `2556 Fuuo Bubbles.rb`, `2557 Mahi Bubbles.rb` et `2557 Primichan Bubbles.rb` confirment l'existence de modules dédiés à ces animations. Les ressources Athan sont séparées en deux dossiers, dont l'un comporte des variantes shiny. Il faut donc garder ces familles intactes et ne pas les réduire à une seule bulle standard.

**Distinction à respecter :**
- les bulles animées de personnage sont des compositions illustrées/scénarisées ;
- les bulles rondes animées de `Titulo/Bubbles.gif` et `Bubbles_EN.gif` sont des entrées du menu titre ;
- les fenêtres `Windowskin` sont les cadres génériques qui portent du texte ;
- les portraits `Mugshots` sont des illustrations affichées à côté ou dans le dialogue.

Ces quatre systèmes ne sont pas interchangeables.

### D. Notifications : trois gabarits identifiés, usages partiellement confirmés

| Ressource | Dimensions | Fonction visuelle | Référence de script connue |
|---|---:|---|---|
| `Object.png` | 322×57 | Bandeau court beige, cadre brun. | `FastItemGet.rb` le charge pour l'obtention d'objet. |
| `ObjectLogro.png` | 322×88 | Bandeau plus haut, ornementé, associé visuellement à une notification de succès. | Plusieurs références de scripts, dont des systèmes de récompenses/succès. |
| `ObjectWarning.png` | 322×126 | Panneau sombre et plus grand, adapté à un avertissement ou message important. | `Map Scroll.rb` le charge. |

Le catalogue doit garder ces trois gabarits séparés. Les dimensions, la composition et le contexte de chargement sont différents. Le déclencheur et le contenu exacts de chaque notification doivent être confirmés dans les scripts complets.

### E. Éléments d'interface liés aux messages

- `heartscale.png` est référencé dans `MoveRelearner.rb` avec le panneau de rappel : c'est un élément graphique de ce système, pas un cadre de dialogue générique.
- `itemBack.png` apparaît dans les scripts de boutique et d'utilitaires : il s'agit d'un fond/élément d'icône d'objet, à classer dans l'interface d'objets plutôt que dans les fenêtres de message.
- `empty.png` est chargé par `Messages.rb` et doit être conservé comme ressource fonctionnelle même si son apparence est volontairement vide/transparente.
- Les flèches de sélection et curseurs génériques doivent être documentés à part des skins ; leur présence conditionne la navigation dans les choix et listes.

### F. Recommandation de structure pour Projet X

Pour éviter un couplage entre texte et illustration, l'interface de dialogue de Projet X devra être conçue en couches indépendantes :

1. **Conteneur de message** : fond, cadre, marges et opacité.
2. **Texte** : police, couleur, vitesse, pagination et choix.
3. **Portrait optionnel** : côté gauche/droit, expression et éventuelles couches animées.
4. **Indicateur de continuation** : curseur, flèche ou symbole de validation.
5. **Historique** : accès facultatif aux messages précédents.
6. **Notifications distinctes** : objet obtenu, succès, avertissement ou information contextuelle.
7. **Bulles scénarisées** : système spécialisé séparé, activé seulement lorsque la scène le demande.

Cette séparation permet de reprendre le style de Réminiscence sans imposer à chaque dialogue un portrait ou une animation particulière. Le nouveau menu d'équipement du personnage pourra employer le même langage de cadres, de textes et de curseurs, sans dépendre du système de dialogue.

### État de la passe 4

- Inventaire des cinq familles de bulles : **compté** (450 fichiers).
- Inventaire Mugshots : **compté** (592 fichiers).
- Existence des modules de fenêtres, texte, messages, historique et portraits : **confirmée par l'inventaire des scripts**.
- Fonction exacte de chaque état de portrait et animation : **à confirmer dans les scripts complets**.
- Reconstruction de l'ordre d'empilement et test interactif : **non effectué**.

La prochaine passe doit terminer les interfaces générales en examinant plus précisément les assemblages carte/minicarte, sac, sauvegarde/chargement, options et écran titre à partir de leurs scripts. Les ressources Pokémon restent hors périmètre.


## Passe visuelle 5 — carte, sac, sauvegarde, options et titre

Cette passe poursuit l'audit des interfaces générales à partir des planches visuelles 04 à 07, de l'inventaire physique et des références de ressources extraites des scripts. Les interfaces Pokémon restent reportées. Les observations visuelles portent sur les aperçus de planches ; elles ne remplacent pas un test du jeu ni une lecture des scripts complets.

### A. Carte du monde et mini-carte : plusieurs systèmes à distinguer

**Carte globale illustrée — dossier `Graphics/Pictures/Mapa/` (14 fichiers recensés).**

Les aperçus montrent une composition cartographique en plusieurs couches :
- `base_shade.png` (640×480) : carte illustrée des îles/territoires, visible comme base colorée.
- `island1.png` à `island4.png` et leurs variantes `island*black.png` : quatre familles de cartes d'îles et leurs versions assombries sont présentes dans l'inventaire ; conserver chaque paire comme états distincts.
- `Pergamino.png` (108×480) : bande verticale de parchemin, élément de présentation latéral.
- `darkthingy.png` (292×72) : élément sombre horizontal, vraisemblablement un panneau ou masque de composition ; rôle exact à confirmer.
- `arrow.gif` (30×42, 8 frames) et `bigarrow.png` (160×56) : deux ressources de flèche de tailles/formats différents ; ne pas les fusionner.
- `baseUNUSED.png` : conserver même si le nom indique UNUSED ; le nom seul ne justifie pas l'exclusion.

Le script `1980 Mapa Global.rb` référence explicitement `Pergamino`, `base_shade`, `darkthingy` et `arrow.gif`. Cela confirme un assemblage en couches, mais pas l'ordre complet ni les interactions de la carte.

**Carte régionale / écran consultable.**

L'inventaire contient également :
- `mapbg.png` (512×384) ;
- `mapRegion0.PNG` et `mapRegion1.png` (480×320) ;
- `mapPlayer000.png` et `mapPlayer001.png` (32×32) ;
- `mapHiddenBerth.png` et `mapHiddenFaraday.png` (80×80) ;
- `mapCursor.png` (64×32) et `mapFly.png` (64×32).

Le script `1270 PScreen_RegionMap.rb` référence le curseur et l'icône de déplacement rapide. Le rôle des deux cartes régionales, des marqueurs joueur et des lieux cachés est cohérent avec leurs noms et dimensions, mais leurs conditions d'affichage restent à confirmer dans le code complet.

**Mini-carte intégrée à l'exploration.**

`minimap_tiles.png` (18×24) est référencé par `0270 Tilemap_Perspective.rb`. L'inventaire contient aussi `Map_Mouse.png` (20×27) et `mm cursors.png`. Ces éléments doivent rester dans une sous-famille mini-carte/pointeurs, distincte de la carte globale et de l'écran régional.

**Décision Projet X :** conserver les cartes illustrées, leurs états assombris, les marqueurs, les curseurs, les flèches, les couches de parchemin et les ressources de mini-carte. Les regrouper sous un système cartographique avec trois sous-ensembles séparés : carte globale, carte régionale consultable et mini-carte d'exploration.

### B. Sac et inventaire général

Le sac comporte plusieurs couches graphiques qui doivent être conservées ensemble :
- `bagbg1.png`, `bagbg2.png`, `bagbg3.png` et `bagbg5.png` (640×480 chacun) : fonds distincts du sac ;
- `Graphics/Pictures/Bolsa/` (10 fichiers) : cinq panneaux nommés `bolsa1`, `bolsa2`, `bolsa3`, `bolsa5` et `medicina`, chacun avec une variante `_empty` ;
- `bagSel.png` (282×44) : bande de sélection horizontale avec flèche ;
- `bagReg.PNG` (44×24) : petit indicateur F5 ;
- `bagSlider.png` (32×46) : élément de curseur/scroll vertical ;
- `leftarrow.png` et `rightarrow.png` : flèches latérales référencées dans le script du sac.

Les références extraites de `1250 PScreen_Bag.rb` confirment le chargement de `bagSel`, `bagReg`, `leftarrow`, `rightarrow` et `bagSlider`. Les quatre fonds `bagbg*` et les dix panneaux `Bolsa` sont bien présents physiquement dans l'inventaire ; leur association exacte aux catégories/poches n'est pas prouvée par le rapport de références disponible.

**Décision Projet X :** conserver les quatre fonds, les cinq panneaux et leurs variantes vides, les flèches, la sélection et le slider. Les variantes `_empty` ne sont pas des doublons à supprimer : elles représentent potentiellement un état d'interface différent. Cette famille concerne le sac et les objets généraux ; elle ne doit pas être confondue avec les écrans d'équipe ou de stockage Pokémon, reportés à la passe Pokémon.

### C. Sauvegarde et chargement

Les deux éléments visuels repérés sont :
- `loadPanels.png` (408×536) : composition verticale contenant plusieurs panneaux sombres encadrés, avec des zones de séparation et des accents cyan ;
- `loadbg.png` (512×384) : fond distinct.

`PScreen_Load.rb` et `PScreen_Load_NEW.rb` référencent `loadPanels.png`. Le script NEW référence également les composants de titre/menu (`Continuar`, `Opciones`, `Salir`, `LOGOINTRO`, `Sombra`, les bulles animées et les illustrations de personnages). Le visuel de `loadPanels` ne permet pas à lui seul de déduire le nombre de sauvegardes, le contenu de chaque zone ni la présence de métadonnées de progression.

**Décision Projet X :** conserver fond et panneaux comme une composition de chargement/sauvegarde ; ne pas fixer de nombre de slots ou de champs affichés avant vérification du code complet.

### D. Options et commandes

La famille `Graphics/Pictures/Opciones/` contient deux pages illustrées :
- `Libro.png` (640×480) : page de carnet intitulée « Opciones » ;
- `Libro2.png` (640×480) : carnet ouvert présentant deux pages intitulées « Controles ».

`1560 Cambiar Controles.rb` référence `Libro2.png`. Le script `1330 PScreen_Options.rb` référence les images `choice 2.png` à `choice 28.png` dans `Graphics/Windowskins/`. Ces images de choix (48×48 chacune, selon l'inventaire précédent) sont des éléments de sélection et non des écrans d'options complets. Le script `PScreen_Options_NEW.rb` est également présent dans le dossier source, mais le rapport de références extrait ici ne fournit pas une preuve complète de toutes ses dépendances.

Les touches de `Graphics/Pictures/Teclas/` (10 fichiers) sont de petits pictogrammes de commande. Les icônes `helpCkey`, `helpF5key`, `helpXkey`, `helpZkey` et `helpArrowKeys` forment une autre famille d'aide aux commandes ; conserver les deux familles sans supposer qu'elles ont le même usage.

**Décision Projet X :** conserver les deux pages de carnet, les pictogrammes de touches, les choix 2–28 et leurs variantes. Les paramètres proposés par l'écran d'options et leur fonctionnement exact restent à documenter à partir des scripts complets.

### E. Écran titre et navigation principale — précisions

Les planches confirment trois boutons graphiques distincts (`Continuar.png`, `Opciones.png`, `Salir.png`, 184×48) et une flèche de navigation `Flecha.png` (40×224) dans `Titulo/`. Le bouton `Continuar.png` affiche « Jugar » dans l'aperçu : le nom de fichier ne correspond donc pas nécessairement au libellé visible dans toutes les versions. Les deux compositions `Bubbles.gif` et `Bubbles_EN.gif` (640×480, 8 frames) présentent des catégories animées du menu, tandis que `big_bubble_0.gif` (640×480, 8 frames) est une composition animée plus large.

Le menu principal `Main Menu/` possède un fond bleu à motif (670×480) et une flèche verticale (40×224). Les planches montrent aussi des illustrations de personnages dans ces dossiers : elles doivent être préservées, mais classées comme illustrations/personnages de présentation et non comme boutons de navigation.

**Décision Projet X :** garder les boutons, les flèches, les animations de bulles, les fonds, les logos et les illustrations de présentation comme éléments distincts. Les textes espagnols/anglais doivent rester associés à leurs fichiers source ; une adaptation linguistique future sera une copie dérivée.

### F. Classement de réutilisation après cette passe

| Famille | Classement provisoire | Motif / réserve |
|---|---|---|
| Carte globale et carte régionale | À adapter / référence | Compositions multi-couches ; marqueurs et navigation à relier au code. |
| Mini-carte | À adapter / référence | Tuiles et pointeurs identifiés ; intégration exacte non testée. |
| Sac général | À adapter | Fonds, panneaux vides/non vides, sélection et défilement à assembler. |
| Sauvegarde/chargement | À adapter / référence | Fond et panneaux repérés ; slots et champs non déduits. |
| Options/commandes | À adapter / référence | Pages de carnet, touches et choix séparés ; paramètres exacts non établis. |
| Titre/menu principal | Référence visuelle et composants adaptables | Boutons, flèches, animations et fonds séparés ; textes à adapter. |

### État de la passe 5

- Carte globale : ressources de base, parchemin, ombrage et flèches repérées visuellement ; quatre familles d'îles et variantes assombries présentes dans l'inventaire.
- Carte régionale : fonds, régions, marqueurs et curseur identifiés ; références script confirmées pour curseur et déplacement rapide.
- Mini-carte : tuile référencée par `Tilemap_Perspective.rb` ; pointeurs et curseurs supplémentaires conservés.
- Sac : fonds et panneaux physiques recensés ; composants de sélection et de défilement référencés dans le script.
- Sauvegarde/chargement : fond et composition de panneaux recensés ; structure des emplacements non déduite.
- Options : carnet de réglages/commandes et composants de choix identifiés.
- Titre/menu : boutons, flèches, bulles animées et illustrations distingués.
- Test en jeu, reconstruction complète des écrans et lecture exhaustive des scripts : **non effectués**.

La prochaine passe générale pourra traiter les interfaces restantes et les systèmes annexes (jukebox, notifications, succès, fin de partie, cadeau mystère/échange, rappel de capacités et mini-jeux), puis consolider la liste générale avant d'ouvrir la passe dédiée aux interfaces Pokémon.

## Passe visuelle 6 — retours d'action, obtention d'objets et interfaces annexes

Cette passe ajoute explicitement les animations de récompense et les retours visuels déclenchés par les actions du joueur. Une interface ne se limite pas aux menus statiques : les animations, effets et sons qui informent le joueur d'une action réussie font partie du système d'interface au sens large (feedback/retour d'action).

### A. Obtention d'objet : deux implémentations à préserver

L'inventaire source contient deux scripts distincts :
- `1950 FancyItemGet.rb` ;
- `1960 FastItemGet.rb`.

Le rapport de références de ressources associe `1960 FastItemGet.rb` à `Graphics/Pictures/Object.png` (ligne 133 du script). `Object.png` est un bandeau beige de 322×57 pixels, à transparence, une seule image. Il est donc confirmé comme élément du retour visuel d'obtention d'objet, mais **il ne constitue pas à lui seul l'animation complète**.

La présence de deux scripts nommés `FancyItemGet` et `FastItemGet` montre qu'il existe au moins deux parcours/présentations d'obtention d'objet : une présentation dite « Fancy » et une présentation dite « Fast ». Il faut préserver les deux systèmes et ne pas supposer que « Fast » est un simple réglage de vitesse de « Fancy » : leurs différences exactes ne peuvent pas être établies sans le contenu intégral des scripts.

**Ressources audio directement liées à cette action :**
- `Audio/SE/ItemGet.ogg` ;
- `Audio/SE/MiningItemGet.ogg`.

Ces deux effets sonores sont présents dans l'inventaire physique. Le second indique un retour audio distinct pour l'obtention liée à l'activité minière. Leur déclenchement exact dans les scripts n'est pas confirmé par l'extrait de références disponible ; les conserver néanmoins dans la sous-famille « obtention/récompense » pour vérification lors de la passe audio.

**Règle de conservation Projet X :** préserver les deux scripts comme références de comportement, le bandeau `Object.png`, les éventuelles ressources complémentaires découvertes dans les scripts complets, ainsi que les deux effets sonores. Ne pas réduire cette fonctionnalité à une simple notification textuelle.

### B. Décomposer le retour d'obtention en éléments indépendants

Pour le futur système Projet X, documenter séparément, lorsque présents :
1. déclencheur d'obtention (objet trouvé, récompense de quête, objet ramassé dans le monde, minage, cadeau, etc.) ;
2. animation de présentation (apparition, déplacement, zoom, éclat, particules, temporisation ou disparition) ;
3. panneau de notification (fond, cadre, texte et quantité) ;
4. icône ou illustration de l'objet ;
5. effet sonore correspondant ;
6. fermeture, validation ou enchaînement vers l'action suivante.

Cette décomposition est une grille d'analyse, pas l'affirmation que chaque effet existe dans Réminiscence. Les ressources exactes et la séquence de chaque variante restent à extraire des scripts complets et à vérifier en exécution.

### C. Autres retours visuels et systèmes de récompense

- `ObjectLogro.png` (322×88) est référencé par `2170 Logros.rb` et par `2231 Interacciones Personajes.rb`. Il doit être conservé comme notification distincte du bandeau d'objet `Object.png`.
- Le dossier `Graphics/Pictures/Logros/` contient un fond principal, un fond secondaire, une zone de texte, un sélecteur, un slider et des icônes de succès (dont une icône masquée). Garder l'écran complet et les icônes individuellement.
- `ObjectWarning.png` (322×126) est chargé par `2450 Map Scroll.rb`. Le conserver comme retour d'avertissement séparé, sans l'assimiler à une récompense.
- Les panneaux `reminderbg.png`, `reminderSel.png` et `reminderButtons.png` composent l'interface de rappel de capacité ; les références du script `MoveRelearner.rb` confirment leur emploi.
- `hiddenMovebg.png` (512×160) et `hiddenMoveStrobes.png` (52×32) forment une famille de présentation/activation des capacités de terrain, associée au module `PField_HiddenMoves.rb`.
- `evolutionbg.gif` (640×480, 9 frames) est une animation de fond d'évolution ; `evolutionbg_test.png` est une image fixe de test. Garder le GIF animé et la version de test séparément.
- `hatchbg.png` (512×384) est le fond de l'écran d'éclosion. Le conserver avec les autres ressources de l'événement, sans conclure que le fond représente à lui seul toute l'animation.
- `mysteryGiftbg.png` (512×384) est associé au script `PScreen_MysteryGift.rb`.
- `tradebg.png` (16×320) est un élément graphique très étroit associé à l'échange ; sa fonction exacte doit être vérifiée dans le script/écran complet.
- `jukeboxbg.png` (512×384) est associé à `PScreen_Jukebox.rb`. Conserver ce fond et le script comme référence ; les contrôles de lecture restent à inventorier.
- `gameover.png`, `gameover_alt.png`, `Athan_gameover.png`, `Kyle_gameover.png`, ainsi que les variantes shiny présentes, doivent être gardés comme présentations de fin/défaite. Les illustrations propres aux personnages restent des variantes distinctes.
- `hallfamebars.png` et `hallfamebg.png` sont les composants graphiques du palmarès ; conserver les deux malgré la petite dimension de `hallfamebg.png`.

### D. Classement fonctionnel

| Famille | Ressources principales | Classement provisoire |
|---|---|---|
| Obtention d'objet « Fancy » | `1950 FancyItemGet.rb` et dépendances à relever | Système de feedback à préserver ; dépendances exactes inconnues. |
| Obtention d'objet « Fast » | `1960 FastItemGet.rb`, `Object.png` | Système de feedback à préserver ; chargement de `Object.png` confirmé. |
| Sons d'obtention | `ItemGet.ogg`, `MiningItemGet.ogg` | Ressources audio à préserver et relier aux déclencheurs. |
| Succès/récompenses | `Logros/`, `ObjectLogro.png` | Écran et notifications à préserver. |
| Avertissements | `ObjectWarning.png` | Retour d'information distinct. |
| Rappel de capacité | `reminderbg`, `reminderSel`, `reminderButtons` | Interface système confirmée par références. |
| Capacités de terrain | `hiddenMovebg`, `hiddenMoveStrobes` | Présentation d'action à préserver. |
| Évolution/éclosion | `evolutionbg.gif`, `evolutionbg_test.png`, `hatchbg.png` | Écrans/animations événementiels à préserver. |
| Cadeau mystère/échange | `mysteryGiftbg.png`, `tradebg.png` | Interfaces annexes à préserver ; détails à compléter. |
| Jukebox | `jukeboxbg.png` | Interface annexe à préserver ; contrôles à inventorier. |
| Fin/défaite/palmarès | `gameover*`, `hallfame*` | Présentations de fin à préserver, variantes séparées. |

### État de la passe 6 et limites

- Existence des deux modules d'obtention d'objet : **confirmée par l'inventaire des scripts**.
- Chargement de `Object.png` par `FastItemGet.rb` : **confirmé par le rapport de références (ligne 133)**.
- Présence des effets sonores `ItemGet.ogg` et `MiningItemGet.ogg` : **confirmée dans l'inventaire physique**.
- Séquence exacte des animations Fancy/Fast, images additionnelles, durée et conditions de déclenchement : **non vérifiées**, car les scripts complets et assets source ne sont pas présents dans l'artefact de revue.
- Interfaces de succès, avertissement, rappel, capacités de terrain, évolution, éclosion, cadeau mystère, échange, jukebox et fin : **familles et ressources principales recensées** ; reconstruction interactive complète non effectuée.

La prochaine étape est une consolidation de l'inventaire général : repérer les familles restantes non encore classées, relier chaque animation/effet aux scripts disponibles, et produire une liste claire des composants conservés avant d'ouvrir l'audit détaillé des interfaces Pokémon.

## Passe visuelle 7 — interfaces spécialisées, mini-jeux et effets de scène à conserver

Cette passe complète l'inventaire général avec des familles qui ne sont pas des menus universels, mais qui constituent des écrans, des interactions ou des retours visuels réutilisables. Leur caractère spécialisé ne justifie pas leur exclusion. Les ressources d'origine doivent rester intactes ; toute adaptation Projet X sera une copie séparée.

### A. Cartes de bénédiction

Le dossier `Graphics/Pictures/Blessings/` contient 29 fichiers :
- fonds `Background.png` et `BackgroundExtra.png` (670×480) ;
- titres `title.png` et `title_EN.png` ;
- dos, cartes et variantes `card0..3`, `cardAthan`, `cardMozu`, cadre de sélection `sel.png` (160×232) ;
- portraits/poses d'Anthony (`AnthonyNods1..3`) et série de sept images `LuciusFrames0/Lucius1..7` ;
- icônes de commande A/C/Z, favoris, compteur `coinBox.png`, flèche animée `downarrow.gif` (8 frames) et effet lumineux `light.png`.

Le script `2552 BlessingCards.rb` référence notamment les fonds, le titre, le dos, le sélecteur, la flèche, les poses d'Anthony, la lumière et les commandes. Cette famille doit être classée comme **interface spécialisée de cartes/choix et récompenses**, avec ses portraits et animations conservés. Le rôle précis de chaque carte et les règles de sélection ne sont pas reconstitués ici.

### B. Compte à rebours / présentation d'événement

Le dossier `Graphics/Pictures/Countdown/` comprend :
- `background.gif` : 640×480, 18 frames ;
- `backgroundNight.gif` : 640×480, 8 frames ;
- `sign.png` : 640×480.

Les trois ressources sont référencées dans `2221 KyleTeam& Lista Dungeons.rb`. Les deux GIF sont des fonds animés distincts (jour et nuit) ; le panneau est un élément séparé. À conserver comme **écran de compte à rebours ou d'annonce d'événement**, sans déduire le minutage, le déclencheur ou le comportement interactif à partir des seuls visuels.

### C. Mini-jeu de simulation de relations

Le dossier `Graphics/Pictures/DatingSimStuff/` rassemble 116 fichiers. Les planches montrent une interface spécialisée complète, pas une simple collection de portraits :
- fond animé `background.gif` (640×480, 18 frames) et flèche animée ;
- écrans et panneaux de construction (`build_bar`, `build_chart`, `build_select_bar)), tâches (`gender_bar`, `stat_bar`, `clean_bar`, `info_chart`), soutien (`support_bar`, `support_info`, `puntos_totales`) et résultats (`results_screen.png`) ;
- barres de sélection, choix localisés ES/EN et marqueur d'objectif ;
- séries de mini-portraits par personnage, portraits de choix, icônes de statut, icônes et marqueurs de lieux, bulle et flèche animée.

Les références de scripts confirment plusieurs écrans séparés : `2472 Dating Sim Main Screen.rb`, `2473 Dating Sim Task Screen.rb`, `2474 Dating Sim Build Screen.rb`, `2475 Dating Sim Results Screen.rb` et `2476 Dating Sim Support Screen.rb`. `2471 Dating Sim Hashes.rb` référence également `ObjectLogro.png`, ce qui relie le système à la notification de succès déjà recensée.

Classement : **mini-système d'interface complet à conserver en réserve spécialisée**. Conserver ensemble les panneaux, barres, fonds animés, localisations, portraits, marqueurs et icônes ; ne pas dissocier les mini-portraits de leur système au motif qu'ils ne sont pas les Mugshots de dialogue généraux. Cette famille ne devient pas automatiquement un menu principal de Projet X.

### D. Gacha / tirage Hoopa

Le dossier `Graphics/Pictures/Gacha/` contient quatre ressources :
- `Ring.gif` (640×480, 10 frames) ;
- `Fires.gif` (640×480, 19 frames) ;
- `Hoopa1.png` et `Hoopa2.png` (256×320).

Le script `2555 Hoopa Gacha.rb` référence les deux GIF. Conserver les deux animations, les deux illustrations de Hoopa et leurs relations potentielles comme **présentation de tirage/interaction aléatoire**. La séquence complète, les récompenses et les conditions de déclenchement ne sont pas vérifiées.

### E. Arbre de compétences / progression

Le dossier `Graphics/Pictures/SkillTree/` contient neuf fichiers : `Background.png`, `paper.png`, `scroll_thingy.png`, `selector.gif` et cinq illustrations `chara0..4.png`. Le script `2554 Scroll Tree.rb` référence le fond, le composant de défilement et le sélecteur animé.

Classement : **interface spécialisée de progression/arbre**, à préserver comme système autonome. Les cinq illustrations de personnages font partie de la composition et doivent rester associées à cette famille. Le graphe des compétences, les nœuds, les coûts et les interactions ne sont pas déduits de ces seuls éléments.

### F. Mini-jeu de puzzle à tuiles

Le dossier `Graphics/Pictures/Tile Puzzle/` contient 26 ressources : un fond générique, quatre fonds thématiques (`bgAerodactyl`, `bgHooh`, `bgMew`, `bgOmanyte`), un curseur et plusieurs planches de tuiles de 192×192 pour Aerodactyl, Ho-Oh, Kabuto, Mew et Omanyte, avec variantes numérotées.

Le script `1540 PMinigame_TilePuzzles.rb` référence le curseur. Conserver les fonds, les planches de tuiles, les variantes et le curseur ensemble comme **kit d'interface de mini-jeu**. Les règles du puzzle et la fonction exacte des suffixes `_1.._3` ne sont pas confirmées par le seul rapport de références.

### G. Autres animations et effets de scène — réserve audiovisuelle

Ces ressources ne sont pas toutes des interfaces à proprement parler. Elles doivent néanmoins rester recensées, car elles peuvent servir de transitions, d'effets de scène, de feedback ou de références visuelles dans une phase ultérieure :

- `Graphics/Pictures/megaCutIn/` : `cutin1.png`, `cutin2.png` et `KyleMega.gif` (16 frames), associés au script `2491 MegaCutin.rb`. Il s'agit d'une présentation animée de personnage liée à une action de combat ; la conserver dans une réserve de transitions/cut-ins, sans ouvrir ici l'audit des interfaces Pokémon.
- `Graphics/Pictures/FinalEscena/` : fond animé `background.gif` (8 frames), grande image de nuages, séquences Lugia `Ready`, `Attack`, `Brillo`, versions normales et shiny (GIF de 16 frames) et images fixes intermédiaires. Le script `2575 FinalSceneSea.rb` référence le fond et les nuages. Conserver toutes les variantes normales/shiny et les étapes d'animation.
- `Graphics/Pictures/LuciusFireAnim/` : 113 images réparties entre séquence principale, `BubbleVer`, `ShinyVer` et `ShinyBubbleVer`, avec 28 images numérotées dans chaque série de variantes. À traiter comme séquence de scène/effet de personnage, pas comme écran de menu ; conserver chaque série et sa variante sans fusion.
- `Graphics/Pictures/Rayitos/` : cinq images d'effets lumineux ; `Particles/` : deux ressources de particules. Conserver comme réserve d'effets, sans présumer leur usage précis.
- `NightSea.gif` (8 frames), `NightClouds.png`, `NightThunder.png`, `LluviaOverlay.png`, `LavaOverlay.png`, `FireParticle1.png`, `FireParticle2.png`, `LE.PNG` et `waterpondbubble.png` : éléments d'ambiance, de météo, de milieu ou de feedback environnemental. Certains sont reliés à des scripts de scène ou de carte, mais leur rôle d'interface n'est pas établi pour chacun.
- `FastForward.png`, `FastForward2.png`, `FastForward3.png` restent les indicateurs visuels de vitesse déjà relevés en passe 3 ; ils sont chargés par `PSystem_System.rb`.

Ne pas transformer automatiquement chaque effet de scène en composant d'interface. La règle est de les garder dans l'inventaire audiovisuel général et de les relier à leur script lorsqu'une référence existe.

### H. Périmètre réservé pour la future passe Pokémon

Certains éléments visibles dans les planches appartiennent à des écrans ou systèmes Pokémon spécialisés (par exemple les ressources de `Poffin/`, `PokemonAmie/`, `Summary/`, `EffectivenessCheck/`, les éléments de combat et les cut-ins de Méga-Évolution). Ils ne sont pas audités en détail dans cette consolidation générale, conformément au découpage de travail : ils restent dans l'inventaire source et seront traités dans la passe dédiée aux interfaces Pokémon. Leur report ne signifie ni exclusion ni suppression.

### Tableau de consolidation de la passe 7

| Famille | Références/ressources | Classement provisoire |
|---|---|---|
| Cartes de bénédiction | `Blessings/`, `2552 BlessingCards.rb` | Interface spécialisée à conserver ; composition et interactions à approfondir. |
| Compte à rebours | `Countdown/`, `2221 KyleTeam& Lista Dungeons.rb` | Écran événementiel animé à conserver. |
| Simulation de relations | `DatingSimStuff/`, scripts `2471..2476` | Ensemble d'écrans spécialisés à conserver en réserve. |
| Gacha Hoopa | `Gacha/`, `2555 Hoopa Gacha.rb` | Présentation de tirage à conserver. |
| Arbre de compétences | `SkillTree/`, `2554 Scroll Tree.rb` | Interface de progression à conserver. |
| Puzzle à tuiles | `Tile Puzzle/`, `1540 PMinigame_TilePuzzles.rb` | Kit de mini-jeu à conserver. |
| Cut-in de personnage | `megaCutIn/`, `2491 MegaCutin.rb` | Animation de transition/action ; réserve audiovisuelle. |
| Scène finale Lugia | `FinalEscena/`, `2575 FinalSceneSea.rb` | Séquence de scène animée à conserver. |
| Effets de feu Lucius | `LuciusFireAnim/` | Séquence d'effet/animation à conserver, rôle exact à confirmer. |
| Lumières/particules/météo | `Rayitos/`, `Particles/`, overlays et éléments de scène | Réserve audiovisuelle à conserver et relier aux scripts. |

### État et limites de la passe 7

- Les familles et leurs volumes/fichiers ont été contrôlés dans l'inventaire physique ; les planches de contact ont permis de vérifier visuellement les grandes compositions.
- Les références de scripts citées sont celles présentes dans `SCRIPT_RESOURCE_REFERENCES.md` ; elles confirment des chargements de ressources précis, pas le fonctionnement complet de chaque système.
- Les scripts Ruby complets n'étant pas présents dans l'artefact de revue, les règles, séquences exactes, conditions, minutages et interactions ne sont pas revendiqués comme testés.
- Aucun test runtime ni reconstruction interactive n'a été effectué.
- Les ressources Pokémon spécialisées sont reportées à leur passe dédiée, mais restent à préserver dans l'inventaire général des fichiers source.

La consolidation générale couvre désormais les menus et écrans courants, les dialogues/portraits, la carte, le sac, les options, les notifications et récompenses, ainsi que plusieurs interfaces annexes et mini-jeux. Une vérification finale des familles restantes et des ressources sans classement explicite reste nécessaire avant de considérer cette phase générale comme close.


## Passe 8 — systèmes environnementaux : météo et cycle jour-nuit

### Décision de périmètre pour Projet X

Les ressources météorologiques et jour/nuit de Pokémon Réminiscence ne sont **pas** une simple réserve décorative. Projet X prévoit un cycle météorologique et un cycle jour-nuit : ces fichiers sont donc à préserver comme ressources candidates pour des systèmes environnementaux réels du jeu. Ils doivent rester dans la bibliothèque, avec leurs originaux intacts ; toute conversion, recoloration, découpe, adaptation de résolution ou intégration devra se faire sur une copie distincte.

La conservation porte sur l'ensemble de la chaîne environnementale, et pas uniquement sur les images les plus évidentes :
- visuels de pluie, neige, nuages, brouillard, orage, éclairs, vent, particules et autres phénomènes ;
- fonds et couches d'ambiance diurnes/nocturnes, ciel, mer, nuages et variations de luminosité ;
- overlays plein écran, autotiles, tilesets, fogs et couches de carte ;
- animations GIF et images constituant des séquences ;
- musiques d'ambiance, sons continus et effets sonores météorologiques identifiables ;
- éléments de transition et ressources associées aux changements d'état environnemental.

### Ressources visuelles identifiées dans l'inventaire physique

| Famille | Fichiers source confirmés | Dimensions / animation relevées | Classement Projet X |
|---|---|---|---|
| Pluie | `Graphics/Pictures/LluviaOverlay.png` | 640×480, image fixe | Overlay de pluie à conserver pour adaptation éventuelle. |
| Pluie — terrain | `Graphics/Tilesets/Lluvia.png` | 256×3904 | Tileset environnemental à conserver ; ne pas confondre avec un overlay d'écran. |
| Pluie — autotiles | `Graphics/Autotiles/LluviaAutotileSet.png`, `LluviaAutotileSet2.png` | 384×128 chacun | Autotiles à conserver pour les surfaces/environnements concernés. |
| Neige | `Graphics/Pictures/VNSnow.png`, `Graphics/Pictures/FondosVN/VNSnow.png`, `VNSnowNight.png` | 640×480 chacun | Effets/fonds neigeux ; conserver les variantes et leurs chemins distincts. |
| Nuit — nuages | `Graphics/Pictures/NightClouds.png` | 1152×480 | Couche de ciel nocturne à conserver. |
| Nuit — mer | `Graphics/Pictures/NightSea.gif` | 640×1134, 8 frames | Animation d'ambiance nocturne à conserver intégralement. |
| Nuit — orage | `Graphics/Pictures/NightThunder.png` | 696×480 | Effet d'orage nocturne à conserver. |
| Mer nocturne de scène | `Graphics/Pictures/Countdown/backgroundNight.gif`, `Graphics/Pictures/FondosVN/backgroundNight.gif` | 640×480, 8 frames ; mêmes empreintes dans l'inventaire | Fonds animés nocturnes ; vérifier leur relation/doublon logique avant toute réorganisation, sans supprimer les chemins source. |
| Nuages de scène | `Graphics/Pictures/FinalEscena/Clouds.png` | 2304×648 | Couche nuageuse panoramique ; conserver comme ressource d'ambiance, sans la déclarer automatiquement système météo. |
| Overlay de lave | `Graphics/Pictures/LavaOverlay.png` | 640×480 | Effet environnemental de milieu chaud/volcanique, à conserver séparément de la météo. |
| Lumière | `Graphics/Pictures/LE.PNG` | 64×64 | Ressource lumineuse à préserver ; rôle exact et mode de superposition à confirmer. |
| Feu / particules | `Graphics/Pictures/FireParticle1.png`, `FireParticle2.png`, `Particles/particle1.png`, `particle2.png` | 14×14, 14×14, 44×44, 172×172 | Particules environnementales à conserver ; affectation précise à confirmer. |
| Brouillard / couches de carte | Dossier `Graphics/Fogs/` : notamment `Niebla.png`, `Nubes.png`, `Clouds.png`, `Bosque*.png`, `Palmeral*.png`, `Petalos.png`, `PetalosGIF.gif` et les autres fichiers du dossier | Formats variés ; `PetalosGIF.gif` : 20 frames | Conserver le dossier complet. Séparer les brouillards/nuages réutilisables des couches propres à un décor ou à une scène après examen détaillé. |

Les éléments nommés « nuit » sont des références visuelles pertinentes pour le cycle jour-nuit, mais ils ne prouvent pas à eux seuls l'existence d'un système horaire dans le jeu source. De même, les images neigeuses de fonds VN ne sont pas automatiquement des effets de neige sur la carte : leur fonction doit être respectée et leur réemploi adapté.

### Ressources audio environnementales identifiées

À conserver et à écouter/classer dans une passe audio dédiée :
- `Audio/BGM/Lluvia.ogg` : piste identifiée par son nom comme ambiance de pluie.
- `Audio/BGM/Wind.ogg` : piste identifiée par son nom comme ambiance de vent.
- `Audio/BGS/NEWStorm.ogg` : couche sonore identifiée comme orage/tempête.
- `Audio/SE/PRSFX- Rain.ogg`, `Rain Dance.ogg`, `Sandstorm.ogg`, `Sunny.ogg`, `Sunny Day.ogg`, `Thunder.ogg`, `Wind.ogg`, `Icy Wind1.ogg`, `Icy Wind2.ogg`, `Powder Snow1.ogg` et `Powder Snow2.ogg` : effets sonores présents dans la banque d'effets. Certains noms correspondent aussi à des capacités Pokémon ; ne pas les affecter automatiquement à la météo de carte sans vérification d'écoute et de référence script.
- Les autres sons de vent, tonnerre, pluie, neige ou tempête présents dans `Audio/SE/` restent dans l'inventaire à examiner ; aucun son ne doit être écarté sur la seule base de son nom.

### Règles de réemploi pour le cycle de Projet X

1. **Préserver les originaux** : pas de remplacement ni de modification destructive des fichiers source.
2. **Séparer les couches** : météo (pluie/neige/orage/brouillard/vent/soleil), heure (aube/jour/crépuscule/nuit) et ambiance locale (forêt, mer, volcan, grotte, etc.) sont des dimensions différentes qui peuvent se combiner.
3. **Préserver les animations** : conserver toutes les frames, l'ordre et les durées des GIF ; ne pas réduire une animation à une image fixe.
4. **Conserver les sons associés** : les pistes BGM/BGS et SE identifiables doivent rester disponibles, avec leur rôle confirmé ultérieurement.
5. **Ne pas inventer une couverture** : l'existence d'une ressource pluie ou nuit ne garantit pas que toutes les météos ou toutes les phases horaires soient représentées. Les manques seront listés après l'audit complet.
6. **Prévoir l'adaptation** : les formats, dimensions, transparences, couches et modes de rendu seront comparés au moteur de Projet X avant intégration.
7. **Ne pas confondre météo de carte et météo de combat** : les effets sonores de capacités comme Rain Dance, Sunny Day ou Sandstorm peuvent être des ressources de combat ; leur présence ne prouve pas qu'ils servent au système météorologique extérieur.

### Limites de vérification

Les noms, chemins, dimensions, nombre de frames et empreintes proviennent de l'inventaire physique extrait. Les références de scripts disponibles confirment notamment le chargement de `NightSea`, `NightClouds` et `NightThunder` dans des scripts de scène ; elles ne démontrent pas une implémentation complète de cycle jour-nuit ou de météo dynamique. Les scripts Ruby complets et un test runtime n'étant pas disponibles dans l'artefact de revue, le fonctionnement, le minutage, les transitions, les conditions d'apparition et les associations audio/visuelles restent à vérifier.

### Tableau de décision de la passe 8

| Système Projet X | Décision | État |
|---|---|---|
| Cycle météorologique | Conserver les effets visuels, couches de carte, animations et sons météo candidats | Ressources repérées ; couverture complète et associations à auditer |
| Cycle jour-nuit | Conserver les fonds/couches nocturnes, nuages, mer, éclairs, lumières et animations | Plusieurs ressources identifiées ; phases diurnes/aube/crépuscule à rechercher |
| Ambiances locales | Conserver les fogs, particules, overlays et effets propres aux environnements | Inventaire à affiner par décor et fonction |
| Transitions météo/heure | Conserver toute ressource de fondu, variation lumineuse ou transition candidate | Fonctionnement exact non vérifié |
