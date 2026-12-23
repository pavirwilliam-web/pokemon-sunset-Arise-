# Classement des environnements de combat — Pokémon Sunset Arise

> **Mise à jour du 24 décembre 2026 — classement physique :** les environnements de combat ne sont pas des ressources d'interface. Les copies binaires ont été retirées de `03_INTERFACE/fichiers/` et leur emplacement canonique est désormais `bibliotheque/04_TILESETS/fichiers/environnements-combat/`. Le lot retenu comprend **401 fichiers** : 149 Pokémon Z, 154 Re:Union DX Essentials et 98 PNG EBDX. Le seul fichier supplémentaire du relevé historique de 402 entrées est `Test.gif`, exclu comme animation de test. Le manifeste faisant foi est [`04_TILESETS/ENVIRONNEMENTS_COMBAT_IMPORT.json`](../../../04_TILESETS/ENVIRONNEMENTS_COMBAT_IMPORT.json). Ce dossier conserve les anciens rapports comme historique ; il ne contient plus les copies physiques actives.

Date : 23 décembre 2026

## Règle de classement

Les fonds de combat, plateformes/sols des Pokémon, arrière-plans de scène et éléments de décor de combat constituent une catégorie séparée des interfaces de menus.

Ils ne doivent pas être mélangés avec :
- sacs, équipes, PC/stockage et résumés ;
- fenêtres de dialogue et Windowskins ;
- icônes de navigation et icônes d'objets ;
- transitions de menus et éléments de pause.

## Sources déjà présentes dans le dépôt

### Pokémon Z

Source : `assets/pokemon-z/interface/Battlebacks/`

Inventaire du dépôt : 149 entrées dans ce dossier (fichiers et répertoires).

Familles reconnues par nom :
- `battlebg*.png` : arrière-plans de combat ;
- `playerbase*.png` : plateformes/sols côté joueur ;
- `enemybase*.png` : plateformes/sols côté adversaire.

Conserver les fonds et leurs deux plateformes comme un ensemble cohérent lorsqu'ils partagent le même suffixe. Ne pas dissocier les bases de leur fond sans vérifier le rendu.

### Pokémon Re:Union DX — Battlebacks Essentials

Source : `assets/reunion-dx/library/Graphics/Battlebacks/`

Inventaire du dépôt : 201 entrées dans ce dossier (fichiers et répertoires).

Familles reconnues :
- `*_bg.png` : arrière-plans ;
- `*_base0.png` et `*_base1.png` : sols/plateformes de combat ;
- `*_message.png` : fonds associés aux messages de combat, à traiter séparément des fonds de scène.

Plusieurs variantes environnementales existent : terrain, forêt, grotte, ville, intérieur, neige, eau, sable, roche, etc., parfois avec versions jour/soir/nuit.

### Pokémon Re:Union DX — EBDX

Source : `assets/reunion-dx/library/Graphics/EBDX/Battlebacks/`

Inventaire du dépôt : 102 entrées dans ce dossier (fichiers et répertoires).

Sous-familles :
- `base/` : textures et sols de plateformes ;
- `battlebg/` : arrière-plans de scène ;
- `elements/` : éléments de décor et effets de scène.

`battlebg/Teracristal.png` est conservé dans la bibliothèque comme référence visuelle pour les futurs antres de Méga Férox, inspirés des antres de Zelda. L'original doit rester intact ; toute adaptation sera réalisée sur une copie distincte, renommée selon l'univers de Sunset Arise. Cette conservation comme ressource de référence ne signifie pas que la Téracristallisation est réintroduite dans les mécaniques du jeu. Les autres ressources restent classées comme références/candidates, sans sélection active à ce stade.

## Politique d'intégration

1. Conserver les sources originales à leur emplacement actuel.
2. Créer une sélection dédiée dans la bibliothèque : `03_INTERFACE/ENVIRONNEMENTS_COMBAT/`.
3. Référencer séparément les fonds, les plateformes joueur/adversaire, les sols et les éléments de décor.
4. Préserver les variantes jour/soir/nuit et les correspondances fond/plateformes.
5. Ne pas mélanger ces ressources avec la migration Pokémon Royal des menus.
6. Adapter les images au futur moteur (dimensions, découpage, échelle, positionnement, transparence et format) dans une copie de travail ; ne pas modifier les originaux.
7. Avant activation, vérifier les licences/autorisations et réaliser des tests de composition avec les sprites de combat de Sunset Arise.

## Relation avec Pokémon Royal

Pokémon Royal reste la source prioritaire pour les composants d'interface générale : fenêtres, icônes, éléments de menu, transitions et images UI, après sélection et adaptation.

Les fonds de combat et plateformes ne sont pas à prendre dans Royal pour remplacer les deux ensembles dédiés ci-dessus, sauf ressource exceptionnelle explicitement sélectionnée ultérieurement.

## Note sur le moteur

La bibliothèque est indépendante du moteur. Les ressources de ces trois sources peuvent être adaptées au projet web/mobile, même si leurs formats et conventions proviennent de RPG Maker XP / Essentials / EBDX. La compatibilité doit être obtenue par conversion et adaptation, pas supposée native.
