# Réminiscence — index de lecture des scripts pour les ressources non-Pokémon

Ce document sert à organiser l’inspection du code. Les rôles ci-dessous sont déduits des noms des scripts trouvés dans Data/export ; ils ne constituent pas encore une analyse de leur implémentation.

## Priorité 1 — objets et inventaire

| Script | Sujet à vérifier |
|---|---|
| PItem_Items.rb | Catalogue et identifiants des objets |
| PItem_ItemEffects.rb | Effets et comportements des objets |
| PItem_Sprites.rb | Correspondance objets ↔ icônes/sprites |
| PScreen_Bag.rb | Ancienne interface du sac |
| PScreen_Bag_NEW.rb | Nouvelle interface du sac |
| GiveItemUI.rb | Écrans d’obtention ou de remise d’objet |
| Listas Objetos.rb | Listes et regroupements d’objets |
| Cofres y metodos.rb | Coffres et interactions |
| Efectos Objetos.rb | Effets personnalisés d’objets |
| Prob. Objetos.rb | Probabilités liées aux objets |
| Descripcion Objetos.rb | Descriptions affichées dans l’interface |
| FancyItemGet.rb et FastItemGet.rb | Présentation de l’obtention d’objet |
| Tiendas.rb et PScreen_Mart_OLD.rb | Magasins et écrans de boutique |

Objectif : obtenir une table de correspondance fiable entre identifiant d’objet, nom affiché, icône itemNNN, description, effet et écran qui l’utilise. Les numéros de fichiers manquants ne doivent pas être recréés artificiellement.

## Priorité 1 — personnages, PNJ et événements de carte

| Script | Sujet à vérifier |
|---|---|
| Game_Character.rb | Déplacement et état des personnages |
| Game_Event.rb | Événements de carte et événements interactifs |
| Game_Player.rb | Déplacement du joueur |
| Sprite_Character.rb | Chargement et découpage des sprites |
| Interacciones Personajes.rb | Interactions avec les personnages |
| TrainerDialogues.rb | Dialogues de PNJ/dresseurs |
| Entrenadores.rb et EntrenadoresSupport.rb | Données et comportements de personnages dresseurs |
| Mugshots(Dcha).rb et Mugshots(Izda).rb | Chargement des portraits de dialogue |

Objectif : relier les fichiers NPC..., trainer..., trchar..., trback... et les personnages nommés aux événements et aux scripts qui les affichent. Distinguer les sprites de marche, portraits, sprites de combat de dresseur et illustrations de scène.

## Priorité 1 — fenêtres, menus et interface

| Script | Sujet à vérifier |
|---|---|
| Window.rb | Fenêtres natives |
| SpriteWindow_MK.rb | Fenêtres basées sur sprites |
| DrawText.rb | Rendu de texte |
| Messages.rb | Messages et dialogues |
| TextEntry.rb | Saisie de texte |
| PScreen_PauseMenu.rb et Menu Pausa_NEW.rb | Menu pause |
| PScreen_Options.rb et PScreen_Options_NEW.rb | Options |
| PScreen_Load.rb et PScreen_Load_NEW.rb | Chargement |
| PScreen_Save.rb et PScreen_Save_NEW.rb | Sauvegarde |
| Ayudas UI.rb | Aides et panneaux d’interface |
| Logros.rb | Succès |
| Scene_Controls.rb et PSystem_Controls.rb | Contrôles |
| PScreen_RegionMap.rb et Mapa Global.rb | Carte |

Objectif : établir quelles images de Pictures et Windowskins sont réellement chargées, par quels scripts, et quelles dimensions/tailles de fenêtres sont attendues.

## Priorité 2 — cartes, tilesets et effets environnementaux

| Script | Sujet à vérifier |
|---|---|
| Game_Map.rb | Données et logique de carte |
| Spriteset_Map.rb | Rendu de la carte |
| Tilemap_XP.rb | Rendu des tilesets |
| Tilemap_Perspective.rb | Perspective et affichage des tiles |
| TilemapLoader.rb | Chargement des ressources de carte |
| TileDrawingHelper_NEW.rb et TileDrawingHelper_OLD.rb | Dessin et assemblage des tiles |
| DynamicShadows.rb | Ombres dynamiques |
| ParticleEngine.rb | Particules |
| PBEnvironment.rb et PBWeather.rb | Environnement et météo |
| PField_FieldWeather.rb et Climas.rb | Météo sur les cartes |
| Transitions V17.2.rb et PrepareTransition.rb | Transitions entre scènes |
| Map Transfers.rb, Map Scroll.rb et SetMapTile.rb | Transferts et modifications de carte |
| Step Sounds.rb | Sons de déplacement |

Objectif : documenter les dépendances entre tilesets, autotiles, panoramas, fogs, transitions, météo, ombres et sons.

## Priorité 2 — fonds de combat seulement

Les ressources Pokémon de combat sont hors périmètre, mais les fonds de combat sont conservés. Il faudra donc repérer dans les scripts de scène de combat uniquement :
- la logique qui choisit le fond selon la carte ou l’environnement ;
- le chemin exact des 26 Battlebacks ;
- le traitement des GIF animés et leur cadence ;
- les dimensions, le recadrage et les positions de sol ;
- les dépendances avec les transitions ou effets de scène.

Ne pas étendre cette lecture aux sprites Pokémon, animations d’attaques ou autres ressources de combat exclues.

## Méthode d’inspection à appliquer

Pour chaque script prioritaire, relever uniquement les éléments nécessaires à l’audit :
1. chemins et noms exacts des ressources chargées ;
2. identifiants d’objets/personnages associés ;
3. conventions de découpage des spritesheets et directions ;
4. dimensions, pivots, cadence et transparence attendus ;
5. dépendances entre scripts ;
6. éventuels conflits entre versions OLD et NEW ;
7. statut de réutilisation des ressources, séparé du statut technique.

Aucun rôle technique n’est déclaré confirmé avant lecture du contenu réel du script. Les systèmes Pokémon sans lien avec les fonds de combat restent hors de cet audit.
