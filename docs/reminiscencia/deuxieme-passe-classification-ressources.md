# Réminiscence — deuxième passe de tri par familles de ressources

Source : manifeste de l’archive V2.3 (+DLC 1), 16 346 fichiers. Cette passe affine les chemins et les noms. Elle reste une classification textuelle : aucune image n’a été rendue dans cette étape, donc les contenus visuels et les spritesheets ne sont pas déclarés validés.

## 1. Personnages et PNJ — dossier Graphics/Characters

Le dossier contient 516 fichiers et est explicitement mixte.

### Familles humaines candidates identifiables par leur nom
- 49 fichiers nommés NPC... (familles NPC, NPCa, NPCj, NPCm, NPCz) : candidats PNJ génériques.
- 12 fichiers PORT1.png à PORT12.png : probablement une série de personnages/portraits ou éléments de personnages ; rôle à confirmer visuellement.
- 72 fichiers dont le nom commence par trainer, trchar, trback ou trfront : sprites de dresseurs/personnages ou éléments associés. Vérifier leur usage exact et éviter de les confondre avec des sprites Pokémon.
- Personnages nommés présents : Anthony, Artica, Athan, Bernadette, Enju, Eva, Flint, Fuuo, Gin, Hilda, Kyle, Lucius, Lumeria, Lusamino, Lyssa, Mahina, Mina, Moira, Oliver, Petra, Rivas, Rojo, Sek et Zaza.

### Objets et éléments de décor repérés par nom
AnilloHoopaGrande, AnilloHoopaMini, Balloon, BalloonPop, Balloons, Barrera, Bayas1, Bayas2, Beam, Brecha, Brillo, Cable, CajaDungeon, CofreAzul, CofreCongelado, CofreMonedo, CofreMonedoRaro, Detonador, FlowerPetals, Fountain, Hoguerita, Items1, Lamparas Taberna, Puertas 1, Puertas 2, WaterBeam, Waterball1, Waterball2, arma_crimen, molino bw2, ainsi que les ombres et effets associés.

Ces noms constituent des candidats. Les éléments Hoopa, les objets associés à des Pokémon et les scènes mêlant personnages/Pokémon doivent être séparés selon le contenu réel : le filtre demandé exclut les ressources Pokémon, mais n’exclut pas automatiquement un décor indépendant parce que son nom contient une référence Pokémon.

### Exclusions probables à vérifier
Le dossier contient de nombreux noms d’espèces Pokémon (par exemple Ampharos, Applin, Articuno, Kyogre, Lugia, Ho-Oh, etc.). Ces entrées ne doivent pas rejoindre la bibliothèque de personnages humains/objets. Les sous-dossiers AthanShiny, LuciusShiny, EnjuShiny, FuuoShiny, RaiuShiny et SuineShiny sont mixtes : certains contiennent des personnages humains, d’autres des Pokémon et leurs animations. Ne pas copier ces dossiers en bloc.

## 2. Icônes d’objets — dossier Graphics/Icons

- Total du dossier : 2 161 fichiers.
- IconPoke/ : 1 444 icônes Pokémon, exclues du périmètre.
- Hors IconPoke/ : 717 fichiers candidats à l’interface/aux objets.
- Parmi ces 717 : 709 fichiers dont le nom commence par item (708 numérotés, plus itemBack.png) et 8 fichiers bagPocket1.png à bagPocket8.png.
- Les numéros d’icônes ne sont pas continus : des plages manquent. Il faut donc utiliser le manifeste réel et ne pas fabriquer une séquence complète par nommage.

Les 709 fichiers item... ne sont pas encore identifiés sémantiquement : il faut les relier aux définitions d’objets et aux scripts d’inventaire avant d’établir une correspondance nom d’objet → icône.

## 3. Interface — dossier Graphics/Windowskins et Graphics/Pictures

### Windowskins
117 fichiers. Familles identifiées par les noms :
- fenêtres et cadres : Window.png, Windowskin.png, Windowskin2.png, 001-Blue01.png, darkBox.png, goldskin.png, empty.png;
- choix et sélection : choice 1.png à choice 28.png, choice dp.png, choice ug.png;
- bulles de dialogue : séries speech dp, speech hgss, speech pl, speech ug, speech em, speech frlg, speech rs;
- panneaux : signskin.png, sign hgss..., Jess_Letreros/ (variantes BW, BW2, DPP, HGSS, Let's Go, ORAS, SM, XY).
À conserver pour étude, en relevant les dimensions exactes et la compatibilité avec le système de fenêtres du moteur cible.

### Pictures — 2 093 fichiers
Sous-dossiers les plus importants :
- Mugshots/ : 592 fichiers — portraits de personnages/dialogues, candidats humains à filtrer.
- AthanBubbles/ : 196 — bulles associées à un personnage.
- DatingSimStuff/ : 116 — illustrations/UI de scènes de personnages.
- LuciusFireAnim/ : 113 — animations de personnage/effets à trier.
- MahiBubblesAnim/ : 100 — bulles/dialogues.
- PokemonAmie/ : 88 — probablement interface/visuels Pokémon, à exclure si exclusivement Pokémon.
- PrimichanBubblesAnim/ : 70 — bulles associées à un personnage.
- Titulo/ : 62 — écran titre.
- Logros/ : 38 — succès.
- FondosVN/ : 32 — fonds de scènes/visual novel.
- HelpUI/ : 24 ; Main Menu/ : 24 ; Mapa/ : 14 ; Bolsa/ : 10 ; Teclas/ : 10 ; Opciones/ : 2.
- Autres sous-dossiers : Poffin/ 14, SkillTree/ 9, Gacha/ 4, Summary/ 1, et plusieurs familles de bulles/effets/personnages.

Attention : Pictures/ ne peut pas être traité comme une bibliothèque UI homogène. Les portraits et illustrations doivent être classés dans la bibliothèque personnages ; les écrans et panneaux dans l’UI ; les interfaces exclusivement Pokémon doivent être isolées comme exclues du périmètre courant.

## 4. Animations — Graphics/Animations

829 fichiers au total. Le dossier est fortement orienté animations de capacités/combat Pokémon : celles-ci sont exclues.

Noms repérés comme candidats non-combat à contrôler :
- Custom_Use Item.png — animation d’utilisation d’objet.
- DustandGrass.png, Overworld dust and grass.png, Overworld exclaim.png, Overworld.png — effets d’environnement/overworld.
- Follower_ComeInOut.png — animation de compagnon/entrée-sortie, à vérifier car la ressource peut être Pokémon.
- NEWPortal.png — portail/effet de décor.
- 018-Water01.png, icewater.png, water3.png, weather.png, grass.png, grass2.png, shadow.png, confused.png — noms ambigus ; contrôler l’usage avant de garder.

Les noms de capacités et les effets de coups restent exclus. Une animation d’objet ou d’environnement n’est retenue que si elle n’est pas en réalité une animation Pokémon/attaque.

## 5. Environnements et fonds de combat

À garder dans le périmètre :
- Battlebacks/ : 26 fichiers, tous 640×480 ; 9 PNG statiques et 17 GIF animés.
- Autotiles/ : 82 fichiers.
- Tilesets/ : 29 fichiers.
- Fogs/ : 27 fichiers.
- Panoramas/ : 27 fichiers.
- Transitions/ : 32 fichiers, à distinguer entre transitions d’environnement et effets d’interface.

Les noms des tilesets comprennent notamment Espacio, Granja_Maz, Interiores, IslaAmapolas, JusticiaInterior, KyleChoza, LavaVolcan, Lilycove, Lluvia, MarAbierto, Mina, Nieve, PlayaDungeon, Pueblo Trigo, Risco, Templo_Submarino, TilesetSupremo, Torre, TorreInterior, Torre_Entrada et Volcaino.

## 6. Correspondances à établir avant intégration

1. Relier item000...item800 aux identifiants et noms d’objets des données/scripts, en tenant compte des numéros absents.
2. Relier NPC..., trainer..., trchar..., trback... aux événements de carte et aux classes de personnages.
3. Relier les portraits de Mugshots/ aux dialogues et identifiants de personnages.
4. Relier les fenêtres, menus et images UI aux scripts de fenêtre/menu qui les chargent.
5. Relier les effets d’overworld et d’objets à leurs événements/commandes d’animation.
6. Pour chaque spritesheet retenue : dimensions, nombre de cellules, directions, frames, vitesse, pivot, transparence et mode de découpage.
7. Garder un statut de droits distinct de la compatibilité technique : une ressource trouvée dans l’archive n’est pas automatiquement autorisée à être réutilisée.

## Conclusion de cette passe

Les familles les plus prometteuses à approfondir en premier sont les 717 icônes hors IconPoke, les 117 Windowskins, les personnages/PNJ de Characters, les 592 Mugshots, les interfaces de Pictures et les 26 fonds de combat. Les répertoires mixtes et les animations restent à filtrer visuellement. Aucun fichier brut n’est copié dans le dépôt.
