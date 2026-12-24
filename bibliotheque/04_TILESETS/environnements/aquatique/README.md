# Dossier de bibliothèque

Emplacement réservé aux ressources de cette catégorie. Déposer uniquement les fichiers validés, avec provenance, crédits, dimensions, format et compatibilité documentés. Les animations restent intégrées au dossier de la ressource à laquelle elles appartiennent. Ne pas dupliquer les fichiers entre catégories.


## Planche sous-marine Pokémon Z — inspection visuelle

Source : `assets/pokemon-z/world/Tilesets/Submarino.png`.

La planche a été ouverte et inspectée. Elle contient :
- des surfaces et bordures d'eau turquoise ;
- des parois et blocs rocheux sous-marins ;
- des algues et plantes aquatiques de plusieurs formes ;
- des coraux et petits éléments de fond marin ;
- des structures anciennes/ruinées submergées.

**Classement :** environnement sous-marin confirmé, distinct du simple littoral/plage. La planche reste une source composite : les éléments devront être sélectionnés selon les cartes et ne doivent pas tous être importés ensemble.

Le fichier original reste dans son chemin source ; ce README est un index documentaire, pas une copie ni une validation de licence.


## Océans navigables — autotiles et éléments marins Re:Union DX

Inspection visuelle directe des ressources suivantes :

### Surfaces océaniques
- `assets/reunion-dx/library/Graphics/Autotiles/Sea deep.png` : motif de mer profonde avec vagues/ondulations bleues.
- `Sea.png` : autotile d'eau bleue avec bordure rocheuse/côtière intégrée dans la planche.
- `Sea without shore.png` : variantes de surface marine sans bordure de rivage ; candidat pour l'océan ouvert.
- `GSC_overworld_sea_1.png`, `GSC_overworld_sea_2.png`, `GSC_overworld_sea_3.png` : familles d'autotiles de mer de l'overworld ; les variantes nuit et les variantes avec cascade sont aussi présentes pour certaines familles.
- `GSC_overworld_sea_rocks_1.png` à `GSC_overworld_sea_rocks_3.png` : rochers marins intégrés à des autotiles ; variantes nocturnes disponibles pour certaines.
- `GSC_overworld_sea_bridge_supports.png` : supports de pont/structure en mer, avec variante nocturne.

### Fonds et végétation sous-marins
- `assets/reunion-dx/library/Graphics/Tilesets/Underwater.png` : planche sous-marine violette avec rochers, cavités et éléments de relief ; elle ne montre pas à elle seule un décor complet de récif tropical.
- `Seaweed dark.png`, `Seaweed light.png`, `underwater_seaweed_1.png`, `underwater_seaweed_2.png` : motifs d'algues sous-marines.
- `Underwater dark.png` : autotile de fond sous-marin sombre.
- `Water rock.png` : rochers en eau, candidat pour reliefs/obstacles marins ou fluviaux ; contexte exact à choisir selon la carte.
- `GSC_cave_sea_1.png` à `GSC_cave_sea_4.png` et `GSC_cave_waterfall_1.png` à `_4.png` : variantes de mer et cascades en environnement de grotte ; à classer comme sous-thème grotte aquatique plutôt que plein océan.

### Courants et effets d'eau
- `Water current east.png`, `north.png`, `south.png`, `west.png` : quatre directions de courant aquatique, utiles pour matérialiser des courants marins ou fluviaux après validation de leur rendu.
- `water shine.png` et `water shinee.png` : effets de brillance de surface ; comparaison visuelle/technique à faire avant de les considérer comme variantes ou doublons.

**Bilan provisoire :** la bibliothèque contient déjà plusieurs briques pour mer ouverte, mer profonde, rochers marins, courants et végétation sous-marine. Il reste à identifier un kit cohérent de récifs/coraux, îles tropicales, bateaux jouables et transitions complètes de navigation. Les ressources ne sont pas déplacées ni modifiées.


## Contrôle visuel complémentaire — mer et rochers marins

- `GSC_overworld_sea_1.png` : autotile de surface marine bleu-violet, avec motif d'ondulation ; famille overworld.
- `GSC_overworld_sea_rocks_1.png` : motif d'eau avec rochers/affleurements marins répétés, utilisable pour des zones rocheuses en mer.
- Les familles GSC sont petites et prévues comme autotiles ; leur apparence doit être testée dans le moteur/tilemap d'origine avant de décider de leur échelle et de leur compatibilité.

### Eau cristalline de réserve
- `Crystal_park_water_A.png` : eau violette/bleutée ponctuée de reflets et motifs cristallins. À classer dans le thème magique/cristallin secondaire, potentiellement intéressant pour une zone secrète ou dimensionnelle ; ne pas confondre avec l'océan naturel d'Ovare.
