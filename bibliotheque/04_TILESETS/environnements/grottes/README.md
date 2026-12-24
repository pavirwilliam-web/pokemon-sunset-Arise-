# Grottes et cavernes — réserve de thèmes environnementaux

Cette catégorie est un **thème de réserve**, pas un sixième biome actuellement retenu. Elle regroupe les ressources souterraines utilisables avec plusieurs biomes (montagne, désert, neige, jungle) et des cavernes spéciales.

## Inspection visuelle : famille `grottes_1` à `grottes_7`

- `grottes_1.png` : planche de grotte avec sols rocheux, eau souterraine, entrée, rochers, passerelles/échelles, panneaux, toiles et cristaux.
- `grottes_2.png` : variante froide/glacée, avec glace, stalagmites et formations bleues.
- `grottes_3.png` : variante violette/rosée de la planche de grotte.
- `grottes_4.png` : variante terre/brun de la planche de grotte.
- `grottes_5.png` : variante sombre, avec entrée plus organique, clôtures/éléments en bois et cristaux.
- `grottes_6.png` : variante ocre/jaune et verdâtre, avec sols et rochers recolorés.
- `grottes_7.png` : planche composite qui reprend une partie des éléments des autres variantes et contient aussi de grands dégradés/éléments de fond. Ne pas la compter comme une nouvelle collection entièrement indépendante.

## Classement d'usage
- **Grotte générique** : `grottes_1` et `grottes_4`.
- **Grotte glacée** : `grottes_2`, à rapprocher du biome enneigé.
- **Grotte étrange / cristalline** : cristaux visibles dans plusieurs planches ; thème spécial, pas une montagne ordinaire.
- **Grotte sombre / organique** : `grottes_5`.
- **Variantes de palette** : `grottes_3` et `grottes_6`.
- **Planche de synthèse** : `grottes_7`.

## Autres ressources de cavernes
- `Pokemon-Tilesets-Meteor Cave a.png` : rocher/météorite et quelques structures, plutôt site d'impact.
- `Snow cave floor.png`, `Snow cave highlight.png` et `Snow cave ice border.png` : transitions/sols de grotte glacée.
- `Brown cave sand.png` : sable de grotte, utile au sous-sol désertique.
- `Blue cave floor.png`, `Blue cave mud.png`, `Green cave floor.png`, `Red cave floor.png`, `Red cave highlight.png`, `White cave floor.png` et `White cave highlight.png` : autotiles de cavernes à répartir par palette et fonction.

## Réserve
Ne pas intégrer toutes les variantes dans chaque biome. Conserver les fichiers sources intacts et sélectionner les palettes selon les régions et les besoins du scénario, qui reste en attente.

## Autres grands tilesets de grottes inspectés

- `Caves.png` : planche composite très large, réunissant de nombreuses familles de sols, murs, rochers, entrées et transitions de grottes, avec plusieurs palettes (terre, roche, glace et variantes colorées). À traiter comme une bibliothèque de composants et non comme un seul biome uniforme.
- `hoenncavetiles1.png` : très grande planche composite avec décors intérieurs et extérieurs, éléments de grotte, roches, eau et objets divers. Elle nécessite un tri par sous-élément avant affectation.
- `hoenncavetiles2.png` : planche composite apparentée, avec éléments de décor variés et larges aplats de couleurs/fonds. Ne pas compter chaque partie comme un environnement autonome.

Ces trois planches sont des sources de composants souterrains à dépouiller. Le classement final doit se faire à partir des éléments isolés, pas de l'intégralité de la planche.


## Famille Pokémon Z : Cueva1 à Cueva4 — inspection visuelle

Les quatre planches `assets/pokemon-z/world/Tilesets/Cueva1.png` à `Cueva4.png` ont été ouvertes.

- **Cueva1** : planche composite de grotte sombre, avec sols et bordures rocheuses, éléments de parois, entrées/structures, végétation souterraine et objets de décor. Plusieurs familles de palettes sont regroupées sur la même planche.
- **Cueva2** : reprend une grande partie de la structure et des familles de composants de Cueva1, avec des différences de variantes et d'éléments. À traiter comme une variante/complément, pas comme un biome autonome.
- **Cueva3** : comporte davantage de surfaces bleu-cyan et d'éléments lumineux/cristallins, avec composants de grotte et structures. Candidat de caverne spéciale/cristalline ou aquatique souterraine, à décider selon les éléments retenus.
- **Cueva4** : planche composite de grotte avec variantes de sols, parois et éléments de décor. Plusieurs éléments sont communs aux autres Cueva.

### Classement consolidé
- Grotte rocheuse générique : Cueva1, Cueva2, Cueva4.
- Grotte lumineuse / cristalline / cyan : Cueva3 (candidat, certains composants doivent être isolés avant d'affecter un thème précis).
- Ces planches sont des sources de composants et ne doivent pas être importées intégralement dans chacun des biomes.

Les planches Cueva de Pokémon Z complètent la réserve transversale `environnements/grottes/`. Elles ne créent pas un nouveau biome extérieur.


## Revalidation visuelle — Cueva1 à Cueva4

Les quatre planches Pokémon Z ont été réouvertes individuellement pendant le dépouillement actuel. La lecture confirme leur caractère composite et les familles décrites plus haut : Cueva1/Cueva2/Cueva4 pour les composants de grotte rocheuse, Cueva3 pour une palette bleu-cyan et des éléments lumineux/cristallins. Cueva3 reste un candidat de caverne spéciale ; la seule planche ne suffit pas à confirmer un environnement sous-marin complet.

**Limite de l'inspection :** les aperçus globaux ne sont pas assez détaillés pour attribuer chaque petit sprite, identifier les doublons exacts ou dresser un inventaire objet par objet. Ne pas extraire ou intégrer les planches entières comme si elles formaient quatre cartes indépendantes.



## Sous-thèmes de cavernes et installations souterraines — contrôle visuel

### Cavernes naturelles / géologiques
- `assets/reunion-dx/library/Graphics/Tilesets/Caves.png` : très grande planche composite réunissant de nombreux motifs de grottes, sols, parois et formations rocheuses de palettes différentes. On y distingue notamment des ensembles rocheux bruns, gris, blancs, bleutés et verdâtres, ainsi que des éléments glacés. C'est une réserve polyvalente pour plusieurs cavernes ; le fichier doit être découpé/étudié par zones avant de sélectionner les éléments pour une carte précise.
- `hoenncavetiles1.png` et `hoenncavetiles2.png` : grandes planches de cavernes de Hoenn déjà repérées ; conserver comme ressources de cavernes polyvalentes, sans attribuer toutes leurs parties à une seule sous-catégorie avant inspection détaillée.
- `Pokemon-Tilesets-Meteor Cave a.png` : petites formations rocheuses, amas/minéraux et éléments de passage/structure ; candidat pour une grotte météoritique ou rocheuse, mais la planche seule est limitée.

### Grottes aquatiques
- `aqua_cave.png` : planche de salle/couloir souterrain aux teintes bleues ; ressemble à une installation ou salle aménagée plutôt qu'à une grotte naturelle complète. À classer provisoirement comme intérieur souterrain bleu/technique.
- Les autotiles `GSC_cave_sea_1.png` à `_4.png` et `GSC_cave_waterfall_1.png` à `_4.png` restent des motifs d'eau et de cascade en contexte de caverne.

### Cavernes artificielles / bases souterraines
Les planches `magma_cave.png`, `flare_cave.png`, `aqua_cave.png` et `helio_cave.png` ont été ouvertes : elles partagent une structure de base intérieure technique avec panneaux, portes, consoles et murs colorés selon une palette/faction. Malgré le mot "cave" dans leur nom, elles ne représentent pas une grotte naturelle de lave ou une caverne aquatique. Les classer comme installations/base souterraine thématique, pas comme biome volcanique ou grotte naturelle.
- `rocket_cave.png` : planche d'installation/base de la Team Rocket, avec murs, portes, mobilier, consoles et objets techniques ; intérieur artificiel souterrain.

### Volcan / lave
- `assets/reunion-dx/library/Graphics/Autotiles/lava_autotile_by_dormdude.png` : motif d'autotile de lave rouge/orange en fusion, visuellement confirmé.
- `GSC_lava_1a.png` à `GSC_lava_4b.png` : série d'autotiles de lave animée/variantes. Ces éléments permettent de matérialiser des coulées ou bassins de lave, mais un tileset complet de volcan (parois, cratère, roches volcaniques, végétation adaptée) reste à constituer.

### Ruines souterraines
- `Ruins interior.png` : planche d'intérieur de ruines avec murs en pierre, portes/encadrements et éléments de structure ancienne ; les zones rouges quadrillées sont des emplacements transparents/vides de la planche, pas des motifs de décor. Réserve pour ruines antiques ou souterraines.

## Réserve supplémentaire — grottes Analog Studios fantasy_ v2.0 (CC0)

- Source : `assets/tilesets/environment/candidates/cc0/analog-studios-fantasy-v2/cave_/`.
- Provenance globale : `../PROVENANCE.md` à la racine du pack fantasy_ ; licence indiquée CC0 1.0 Universal, grille 16×16.
- `cave_.png` inspectée visuellement : ensemble de sols/parois de caverne en plusieurs palettes (brun, bleu-gris et orange/rouge), avec bordures et raccords. Les variantes de couleur doivent être considérées comme des options de grotte et non automatiquement comme lave.
- Compléments présents : ressources, clôtures/murs, fontaine, ponts statiques et animation de pont, ainsi qu'une planche de voie/rail.
- Classement : réserve de grotte modulaire CC0 ; compatibilité artistique et détail de chaque objet à vérifier avant intégration.


## Contrôle complémentaire des faux positifs — 24/12/2026

Trois planches dont le nom contient « cave » ou « base » ont été ouvertes individuellement afin de vérifier leur nature réelle :

- `assets/reunion-dx/library/Graphics/Tilesets/getho_cave.png` : atlas d'une salle sportive/arène intérieure, avec terrain central, tribunes/gradins, panneaux, portes et mobilier. **Ce n'est pas une grotte naturelle** ; classer dans les intérieurs sportifs/arènes.
- `assets/reunion-dx/library/Graphics/Tilesets/plasme_cave.png` : atlas d'une installation intérieure technique, avec sols sombres, cloisons, portes, consoles et équipements. **Ce n'est pas une grotte aquatique** ; classer dans les bases/intérieurs techniques.
- `assets/reunion-dx/library/Graphics/Tilesets/flare_base.png` : éléments de base/laboratoire industriel, panneaux, portes, machines et robot. **Ce n'est pas un environnement volcanique ni une caverne** ; classer dans les installations techniques.

Ces vérifications confirment que le mot « cave » dans un nom de fichier ne suffit pas à le classer comme environnement souterrain naturel. Aucun binaire n'a été déplacé ou modifié.
