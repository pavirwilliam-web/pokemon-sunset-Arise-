# Audit ciblé des 681 ressources Re:Union DX exclues de la bibliothèque

## Résultat vérifié

- 681 fichiers exclus par politique, mais présents dans `assets/reunion-dx/staging/`.
- 0 fichier manquant, 0 divergence SHA-256, 0 entrée orpheline dans la réconciliation.
- Aucun binaire copié par cet audit : ce document ne modifie pas la sélection UI Galar/Montblanc.
- Le manifeste Re:Union classe 635 fichiers dans `06_INTERFACE`, 44 dans `07_COMBATS_EFFETS`, 1 dans `03_OBJETS` et 1 dans `01_POKEMON`.

## Répartition des 635 fichiers `06_INTERFACE`

- `Graphics/Pictures` : 19 fichier(s)
- `Graphics/UI/Bag` : 58 fichier(s)
- `Graphics/UI/Battle` : 29 fichier(s)
- `Graphics/UI/Computer` : 16 fichier(s)
- `Graphics/UI/Controls help` : 8 fichier(s)
- `Graphics/UI/Debug` : 6 fichier(s)
- `Graphics/UI/Field move` : 2 fichier(s)
- `Graphics/UI/Hall of Fame` : 2 fichier(s)
- `Graphics/UI/Load` : 2 fichier(s)
- `Graphics/UI/Mail` : 12 fichier(s)
- `Graphics/UI/Mart` : 2 fichier(s)
- `Graphics/UI/Mining` : 9 fichier(s)
- `Graphics/UI/Move Reminder` : 3 fichier(s)
- `Graphics/UI/Naming` : 13 fichier(s)
- `Graphics/UI/Party` : 52 fichier(s)
- `Graphics/UI/Phone` : 5 fichier(s)
- `Graphics/UI/Pokedex` : 32 fichier(s)
- `Graphics/UI/Pokegear` : 7 fichier(s)
- `Graphics/UI/Ready Menu` : 2 fichier(s)
- `Graphics/UI/Slot Machine` : 16 fichier(s)
- `Graphics/UI/Storage` : 54 fichier(s)
- `Graphics/UI/Summary` : 84 fichier(s)
- `Graphics/UI/Tile Puzzle` : 11 fichier(s)
- `Graphics/UI/Town Map` : 17 fichier(s)
- `Graphics/UI/Trainer Card` : 5 fichier(s)
- `Graphics/UI/Triple Triad` : 4 fichier(s)
- `Graphics/UI/Voltorb Flip` : 8 fichier(s)
- `Graphics/UI/category.png` : 1 fichier(s)
- `Graphics/UI/down_arrow.png` : 1 fichier(s)
- `Graphics/UI/evolution_bg.png` : 1 fichier(s)
- `Graphics/UI/hatch_bg.png` : 1 fichier(s)
- `Graphics/UI/itemstorage_bg.PNG` : 1 fichier(s)
- `Graphics/UI/jukebox_bg.png` : 1 fichier(s)
- `Graphics/UI/left_arrow.png` : 1 fichier(s)
- `Graphics/UI/minimap_tiles.png` : 1 fichier(s)
- `Graphics/UI/mysterygift_bg.png` : 1 fichier(s)
- `Graphics/UI/pause_arrow.png` : 1 fichier(s)
- `Graphics/UI/purifychamber_bg.png` : 1 fichier(s)
- `Graphics/UI/right_arrow.png` : 1 fichier(s)
- `Graphics/UI/sel_arrow.png` : 1 fichier(s)
- `Graphics/UI/sel_arrow_white.png` : 1 fichier(s)
- `Graphics/UI/shiny.png` : 1 fichier(s)
- `Graphics/UI/statuses.png` : 1 fichier(s)
- `Graphics/UI/trade_bg.png` : 1 fichier(s)
- `Graphics/UI/types.png` : 1 fichier(s)
- `Graphics/UI/up_arrow.png` : 1 fichier(s)
- `Graphics/Windowskins` : 111 fichier(s)
- `poke_updater/share` : 1 fichier(s)

## Ressources candidates à réexaminer

### Éléments potentiellement complémentaires à Galar/Montblanc

- 44 fichiers classés `07_COMBATS_EFFETS` incluent des éléments d'interface de combat, dont boutons/curseurs Méga, icônes Méga/Primo-Résurgence, databox et barres d'état. Ils sont distincts de l'interface générale et méritent un tri séparé pour le combat.
- 635 fichiers `06_INTERFACE` contiennent des sous-systèmes complets : sac, équipe, PC/stockage, résumé Pokémon, Pokédex, carte, menu, boutique, etc. Ils peuvent servir de référence ou combler un écran non couvert, mais ne doivent pas remplacer globalement le pack choisi.
- Les 4 ressources sous `Graphics/Characters` et `Graphics/Pokemon` sont probablement des ressources de followers/overworld ou d'empreintes, mal rangées dans la catégorie interface ; elles doivent être réorientées vers leur vraie catégorie avant toute décision d'import.
- Les fenêtres/skins de dialogue sont nombreuses (familles DP/HGSS/FRLG et variantes). Elles ne correspondent pas automatiquement à la direction UI Galar choisie.

### Liste des 44 ressources de combat exclues

- `Graphics/EBDX/Pictures/UI/battleBoxOwned.png`
- `Graphics/EBDX/Pictures/UI/megaButton.png`
- `Graphics/EBDX/Pictures/UI/megaButton_en.png`
- `Graphics/EBDX/Pictures/UI/status.png`
- `Graphics/EBDX/Pictures/UI/symMega.png`
- `Graphics/Pictures/VPM/overlay_status.png`
- `Graphics/UI/Battle/ability_bar.png`
- `Graphics/UI/Battle/cursor_command.png`
- `Graphics/UI/Battle/cursor_fight.png`
- `Graphics/UI/Battle/cursor_mega.png`
- `Graphics/UI/Battle/cursor_shift.png`
- `Graphics/UI/Battle/cursor_target.png`
- `Graphics/UI/Battle/databox_normal.png`
- `Graphics/UI/Battle/databox_normal_foe.png`
- `Graphics/UI/Battle/databox_safari.png`
- `Graphics/UI/Battle/databox_thin.png`
- `Graphics/UI/Battle/databox_thin_foe.png`
- `Graphics/UI/Battle/icon_ball.png`
- `Graphics/UI/Battle/icon_ball_empty.png`
- `Graphics/UI/Battle/icon_ball_faint.png`
- `Graphics/UI/Battle/icon_ball_status.png`
- `Graphics/UI/Battle/icon_mega.png`
- `Graphics/UI/Battle/icon_numbers.png`
- `Graphics/UI/Battle/icon_own.png`
- `Graphics/UI/Battle/icon_primal_Groudon.png`
- `Graphics/UI/Battle/icon_primal_Kyogre.png`
- `Graphics/UI/Battle/icon_statuses.png`
- `Graphics/UI/Battle/judgment.png`
- `Graphics/UI/Battle/overlay_command.png`
- `Graphics/UI/Battle/overlay_exp.png`
- `Graphics/UI/Battle/overlay_fight.png`
- `Graphics/UI/Battle/overlay_hp.png`
- `Graphics/UI/Battle/overlay_lineup.png`
- `Graphics/UI/Battle/overlay_lv.png`
- `Graphics/UI/Battle/overlay_message.png`
- `Graphics/UI/Debug/anim_editor_arrows.png`
- `Graphics/UI/Debug/anim_editor_battle_bg.png`
- `Graphics/UI/Debug/anim_editor_battler_back.png`
- `Graphics/UI/Debug/anim_editor_battler_front.png`
- `Graphics/UI/Debug/anim_editor_frame_icons.png`
- `Graphics/UI/Debug/battle_message.png`
- `Graphics/UI/Voltorb Flip/flipAnimation.png`
- `Graphics/UI/evolution_bg.png`
- `Graphics/UI/statuses.png`

## Comparaison avec le pack Galar/Montblanc

- Fichiers du pack Galar/Montblanc repérés dans l'arbre GitHub : 122.
- 11 collisions de nom de fichier avec les 681 exclusions ont été observées ; aucune n'a le même SHA-256 dans les deux inventaires.
- Les collisions de nom sont génériques (par exemple `cursor.png`, `tiles.png`, `down_arrow.png`) et ne prouvent pas une équivalence visuelle ou fonctionnelle.
- Il faut donc comparer par écran et rôle, pas par simple nom de fichier.

## Prochaine décision technique

1. Examiner d'abord les 44 ressources de combat pour ne conserver que les éléments utiles à une interface de combat Gen 5/Gen 9 avec Méga et Primo-Résurgence, sans Téracristallisation.
2. Examiner ensuite les groupes sac, équipe, PC, résumé, Pokédex et carte seulement si un écran précis manque dans Montblanc.
3. Réorienter les fichiers followers/empreintes vers les catégories personnages/Pokémon ; ne pas les traiter comme UI.
4. Importer uniquement une sélection justifiée, en conservant le staging et les SHA-256 d'origine.

## Inventaire des sous-dossiers exclus

- `Graphics/Characters` : 4
- `Graphics/EBDX` : 45
- `Graphics/Icons` : 20
- `Graphics/Pictures` : 19
- `Graphics/Pokemon` : 3
- `Graphics/UI/Bag` : 58
- `Graphics/UI/Battle` : 29
- `Graphics/UI/category.png` : 1
- `Graphics/UI/Computer` : 16
- `Graphics/UI/Controls help` : 8
- `Graphics/UI/Debug` : 6
- `Graphics/UI/down_arrow.png` : 1
- `Graphics/UI/evolution_bg.png` : 1
- `Graphics/UI/Field move` : 2
- `Graphics/UI/Hall of Fame` : 2
- `Graphics/UI/hatch_bg.png` : 1
- `Graphics/UI/itemstorage_bg.PNG` : 1
- `Graphics/UI/jukebox_bg.png` : 1
- `Graphics/UI/left_arrow.png` : 1
- `Graphics/UI/Load` : 2
- `Graphics/UI/Mail` : 12
- `Graphics/UI/Mart` : 2
- `Graphics/UI/minimap_tiles.png` : 1
- `Graphics/UI/Mining` : 9
- `Graphics/UI/Move Reminder` : 3
- `Graphics/UI/mysterygift_bg.png` : 1
- `Graphics/UI/Naming` : 13
- `Graphics/UI/Party` : 52
- `Graphics/UI/pause_arrow.png` : 1
- `Graphics/UI/Phone` : 5
- `Graphics/UI/Pokedex` : 32
- `Graphics/UI/Pokegear` : 7
- `Graphics/UI/purifychamber_bg.png` : 1
- `Graphics/UI/Ready Menu` : 2
- `Graphics/UI/right_arrow.png` : 1
- `Graphics/UI/sel_arrow_white.png` : 1
- `Graphics/UI/sel_arrow.png` : 1
- `Graphics/UI/shiny.png` : 1
- `Graphics/UI/Slot Machine` : 16
- `Graphics/UI/statuses.png` : 1
- `Graphics/UI/Storage` : 54
- `Graphics/UI/Summary` : 84
- `Graphics/UI/Tile Puzzle` : 11
- `Graphics/UI/Town Map` : 17
- `Graphics/UI/trade_bg.png` : 1
- `Graphics/UI/Trainer Card` : 5
- `Graphics/UI/Triple Triad` : 4
- `Graphics/UI/types.png` : 1
- `Graphics/UI/up_arrow.png` : 1
- `Graphics/UI/Voltorb Flip` : 8
- `Graphics/Windowskins` : 111
- `poke_updater/share` : 1
