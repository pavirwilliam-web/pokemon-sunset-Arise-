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
