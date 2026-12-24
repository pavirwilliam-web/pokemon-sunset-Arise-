# Dossier de bibliothèque

Emplacement réservé aux ressources de cette catégorie. Déposer uniquement les fichiers validés, avec provenance, crédits, dimensions, format et compatibilité documentés. Les animations restent intégrées au dossier de la ressource à laquelle elles appartiennent. Ne pas dupliquer les fichiers entre catégories.


## Bord de mer — ressources Gen 4 inspectées

Source : `assets/characters/overworld/ds/source-packs/gen4-purplezaffre/Ultimate Gen 4 Overworlds Pack/Animations & Others/`.

- `Beach1.png` : bande d'animation de vagues bleues et sable clair.
- `Beach2.png` : variante de vagues aux tons gris/bleutés.

**Classement :** transitions animées de plage/littoral, et non décorations de biome terrestre. Elles renforcent la réserve côtière. Elles ne sont pas ajoutées aux cinq biomes retenus.


## Inventaire complémentaire — plage, rivage et navigation

Inspection visuelle directe des ressources Re:Union DX :

### Transitions plage / mer
- `assets/reunion-dx/library/Graphics/Autotiles/Beach_tile.png` : autotile animé/répété de petites surfaces d'eau bleue bordées d'une frange claire. Candidat de bordure/plage ; ce n'est pas à lui seul une plage complète.
- `Beach_tile (1).png` : même taille (13 806 octets) et même famille de nom que `Beach_tile.png`. À comparer pixel par pixel avant de déclarer un doublon.
- `Beach_tile_transparent.png` : variante avec transparence, utile à tester pour les superpositions.
- `Sand shore.png` : autotile de sable clair avec plusieurs états de bordure eau/sable. Ressource directement pertinente pour les plages d'Ovare et les rivages des îles.
- `Sand.png` : sol sableux simple, déjà classé comme sol désertique ; peut aussi être candidat de sable de plage après vérification de compatibilité visuelle avec `Sand shore.png`.

### Palmiers et îlots
- `assets/reunion-dx/library/Graphics/Tilesets/Pokemon-Tilesets-Egypt001.png` : palmiers isolés et groupe de palmiers confirmés visuellement. Ils peuvent alimenter un secteur côtier/oasis d'Ovare, même si leur style actuel est antique/désertique ; vérifier le rendu avant de les retenir définitivement pour la ville.
- `assets/reunion-dx/library/Graphics/Autotiles/Water-Tree.png` et `Water-Tree_transparent.png` : petites îles arborées entourées d'eau, en plusieurs états. Candidats pour îlots/rochers végétalisés ; pas des palmiers.

### Vagues côtières
- Pack Gen 4 PurpleZaffre : `Beach1.png` et `Beach2.png`, bandes d'animation de vagues déjà recensées dans ce dossier.
- Les ressources ci-dessus couvrent des transitions et motifs de rivage, mais ne constituent pas encore un kit complet de plage aménagée (parasols, chaises, cabanes, promenade, port de pêche, pontons).

## Ressources de navigation / port à examiner séparément
- `assets/reunion-dx/library/Graphics/Tilesets/Boat.png` et `Boat2.png` : planches composites montrant un grand navire, des ponts/passerelles, garde-corps, éléments de cabine et mobilier. Elles semblent davantage orientées vers un bateau/navire aménagé que vers un petit port de pêche. Les éléments précis doivent être sélectionnés selon le besoin d'Ovare ; ne pas les décrire comme un port complet.


## Inspection complémentaire — port, navire et personnages de pêche

### `Harbour interior.png`
Source : `assets/reunion-dx/library/Graphics/Tilesets/Harbour interior.png`.

Inspection visuelle directe : planche composite d'intérieur portuaire/navire, avec murs et sol carrelé, étagères/rangements, caisses, éléments de mobilier, deux embarcations/navires représentés en coupe ou en vue partielle, et un élément bleu ressemblant à un équipement/engin marin. **Classement : intérieur portuaire ou intérieur de navire**, pas quai extérieur. Ressource utile pour un bâtiment d'Ovare ou une zone intérieure liée à la navigation, après vérification du raccord avec les autres tilesets.

### Personnages liés à la pêche
- `assets/reunion-dx/library/Graphics/Characters/Red_Fishing.png` : personnage en animation de pêche, avec canne/gestuelle de lancer ou de remontée. Personnage/animation de gameplay, pas décoration.
- `assets/reunion-dx/library/Graphics/Characters/bNPCFisher.png` : sprite d'un PNJ pêcheur avec plusieurs directions/états. Peut servir à peupler le port, la plage ou les quais d'Ovare.

Ces deux ressources confirment la présence de personnages liés à la pêche dans la bibliothèque, mais ne remplacent pas un tileset de quai.

### État des manques
Toujours pas de quai extérieur complet, de petit bateau clairement pilotable, de phare ou de mobilier de plage confirmé dans les planches examinées. À rechercher dans les autres catégories et packs avant de conclure à l'absence.


## Découverte majeure — embarcadere.png

Source : assets/reunion-dx/library/Graphics/Tilesets/embarcadere.png (19 669 octets).

Inspection visuelle directe de la planche complète :
- segments de quai/ponton avec bordure bleue et éléments d'amarrage ;
- portions de ponton en bois et barrières/clôtures ;
- caisses et petits équipements de port ;
- petit voilier isolé ;
- très grand navire à plusieurs ponts, représenté en plusieurs grandes sections/sprites ;
- éléments de mobilier et de signalétique portuaire.

**Classement :** c'est la ressource la plus directement pertinente trouvée jusqu'ici pour construire le port extérieur d'Ovare. Elle fournit des éléments de quai et des navires représentés en sprites. En revanche, la planche seule ne prouve pas que le voilier ou le grand navire sont pilotables : ils peuvent être décoratifs, événements ou moyens de transport scénarisés. La navigation jouable reste à vérifier séparément.

## Complément navire — Boat.png et Boat2.png

Réinspection visuelle directe :
- les deux planches contiennent des éléments de grand navire/passager : coursives, rambardes, escaliers, ponts, cabines, mobilier, plantes en pot et éléments techniques ;
- Boat2.png présente des zones transparentes/rouges de découpe ou de repérage ; ne pas traiter ces aplats rouges comme des éléments de décor.
- Elles semblent surtout adaptées à l'aménagement et à l'intérieur/structure d'un navire, tandis que embarcadere.png fournit les éléments extérieurs de port et des silhouettes de bateaux.

**Ovare :** associer potentiellement embarcadere.png (quais et navires extérieurs) à Harbour interior.png (intérieur portuaire) et aux planches Boat* (aménagements de navire), après vérification de leur compatibilité de style et de grille.


## Complément urbain côtier — Route Carmin-sur-Mer et villes de Hoenn

### tileset_ville__route_carmin_sur_mer.png
Source : assets/reunion-dx/library/Graphics/Tilesets/tileset_ville__route_carmin_sur_mer.png.

Inspection visuelle directe : planche composite de ville comprenant façades et bâtiments, arbres et végétation urbaine, clôtures, panneaux, mobilier extérieur, éléments de route et plusieurs structures liées au bord de mer. Un voilier est visible dans la planche, ainsi que des éléments bleus/turquoise pouvant évoquer des pontons ou plateformes portuaires. **Candidat pertinent pour le quartier côtier d'Ovare**, mais la planche est composite et ses éléments doivent être sélectionnés séparément ; elle ne prouve pas à elle seule un port complet ni un bateau pilotable.

### tileset_ville_hoenn.png et tileset_ville_hoenn_2.png
Inspection visuelle directe des deux planches : elles contiennent des bâtiments urbains variés, arbres, mobilier, clôtures et éléments de ville moderne. Certaines structures industrielles/techniques et plateformes turquoise sont visibles. Elles peuvent enrichir les quartiers urbains ou portuaires d'Ovare, mais leur compatibilité visuelle avec le style retenu doit être évaluée. Ne pas les classer automatiquement comme littoral : aucun élément de mer/plage n'est dominant dans ces planches.

### Plage.png
Source : assets/reunion-dx/library/Graphics/Autotiles/Plage.png.

Autotile répétitif d'eau bleu clair avec bordure sable/écume très claire, en plusieurs états. Candidat de transition plage/eau peu profonde. À distinguer de Sand shore.png, qui présente une transition de sable plus directement terrestre.

### GSC_whirlpool.png
Autotile animé de tourbillon en spirale. Élément marin spécial pour courants dangereux, vortex ou événement de navigation ; ce n'est pas une texture d'océan ordinaire.

## Comparaison complémentaire des tilesets de villes — pertinence pour Ovare

Les planches suivantes ont été ouvertes visuellement dans `assets/reunion-dx/library/Graphics/Tilesets/` :

- `tileset_ville__route_carmin_sur_mer.png` : rappel confirmé d'une planche urbaine avec façades, végétation, panneaux, clôtures et mobilier, mais aussi un voilier et des structures bleues/turquoise pouvant évoquer des plateformes portuaires. C'est le candidat urbain côtier le plus direct examiné ici ; les éléments portuaires ne forment pas à eux seuls un quai complet.
- `tileset_ville_route_azuria.png` : base urbaine partagée avec plusieurs façades supplémentaires, notamment une grande structure vitrée/bleutée et des éléments de bordure/escaliers. Potentiel pour un quartier urbain proche de l'eau, mais la planche ne montre pas de quai ou de plage explicite.
- `tileset_ville_route_5.png` et `tileset_ville_route_12.png` : base de ville similaire, avec façades commerciales/maisons, panneaux, clôtures et structures de bâtiment. Réserve urbaine générique, pas un kit maritime.
- `tileset_ville_route_10.png` : bâtiments supplémentaires dont une structure haute à façade verte/noire ; usage urbain/technique possible, sans preuve de fonction portuaire.
- `tileset_ville_algatia.png`, `tileset_ville_celadopole.png`, `tileset_ville_parmanie.png` : feuilles bâties sur une base commune de sols, végétation, arbres, rochers, mobilier et clôtures, mais avec des ensembles de bâtiments et palettes distincts. Elles enrichissent le catalogue urbain ; les noms de ville ne prouvent pas que chaque bâtiment soit adapté à Ovare.
- `tileset_ville_hoenn.png` et `tileset_ville_hoenn_2.png` : structures urbaines modernes/techniques, bâtiments, végétation et mobilier. À considérer comme réserve urbaine ou infrastructure, pas comme environnement côtier par défaut.
- `tileset_maisons_centres_boutiques.png` : planche dense de bâtiments et façades, éléments de Centre Pokémon, boutiques et mobilier commercial. Candidat pour les services urbains d'Ovare, mais chaque élément doit être isolé et vérifié avant sélection.

### Classement provisoire pour Ovare

1. Candidats côtiers directs : `tileset_ville__route_carmin_sur_mer.png` et `embarcadere.png`.
2. Compléments urbains possibles : `tileset_ville_route_azuria.png`, `tileset_ville_route_5.png`, `tileset_ville_route_10.png`, `tileset_ville_route_12.png`, ainsi que les feuilles Algatia/Céladopole/Parmanie.
3. Services et bâtiments publics/commerciaux : `tileset_maisons_centres_boutiques.png`.
4. Intérieurs portuaires/navires : `Harbour interior.png`, `Boat.png` et `Boat2.png`.

Aucun de ces candidats n'est validé pour l'intégration finale. Comparer taille des pixels, palette, perspective, grille, ombres et raccords avant assemblage. Les éléments urbains génériques ne doivent pas faire disparaître les besoins propres à Ovare : plage, palmiers, front de mer, quais, port et accès à la navigation.


## Planche insulaire complémentaire — 24/12/2026

- `assets/reunion-dx/library/Graphics/Tilesets/ilelointaine.png` : atlas composite ouvert et examiné. Il rassemble des sols herbeux et sableux, des arbres et autres éléments végétaux, du mobilier et plusieurs bâtiments de styles variés, dont des structures modernes.
- **Classement provisoire :** réserve d'île / extérieur habité à caractère insulaire, à conserver en référence. Le visuel global ne permet pas de confirmer un kit côtier complet : pas de preuve suffisante d'un quai, d'une plage aménagée ou d'un système de navigation dans cette planche.
- Ne pas compter cette planche comme un biome jungle confirmé. Ses composants végétaux restent à isoler et à examiner à plus grande échelle avant toute affectation aux cinq biomes principaux.
