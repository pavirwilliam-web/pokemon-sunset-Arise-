# Réserve d'architecture urbaine et de bâtiments publics

Cette catégorie regroupe les planches de villes, quartiers, maisons, boutiques, centres et infrastructures. Elle reste distincte :
- des cinq biomes naturels principaux ;
- des villages secondaires (index `villages/`) ;
- du dossier côtier d'Ovare, qui conserve ses besoins spécifiques de plage, front de mer, port et navigation.

## Sources examinées

Dossier source principal : `assets/reunion-dx/library/Graphics/Tilesets/`.

### Planches de villes

- `tileset_ville_algatia.png`
- `tileset_ville_celadopole.png`
- `tileset_ville_parmanie.png`
- `tileset_ville_route.png`
- `tileset_ville_route_azuria.png`
- `tileset_ville_route_5.png`
- `tileset_ville_route_10.png`
- `tileset_ville_route_12.png`
- `tileset_ville_hoenn.png`
- `tileset_ville_hoenn_2.png`

Inspection visuelle : ces planches partagent une base de sols, végétation, arbres, rochers, clôtures, panneaux et mobilier urbain, mais leurs façades et bâtiments varient. Les planches Hoenn comportent aussi des structures modernes/techniques et des plateformes. Elles constituent des réserves urbaines complémentaires, sans être toutes des environnements côtiers.

### Maisons, centres et commerces

- `tileset_maisons_centres_boutiques.png` : planche composite dense avec façades, bâtiments commerciaux, éléments de Centre Pokémon, comptoirs, mobilier et objets de service.
- Les éléments individuels devront être isolés et examinés à grande échelle avant de déterminer quels bâtiments correspondent aux fonctions prévues dans les villes du jeu.

### Catégorie côtière — lien avec Ovare

- `tileset_ville__route_carmin_sur_mer.png` : planche urbaine comprenant bâtiments, végétation, clôtures, panneaux, mobilier extérieur, un voilier et structures bleues/turquoise potentiellement liées au bord de mer. Candidat urbain côtier direct, mais ne constitue pas à lui seul un port complet.
- Pour le quai et les navires, consulter le dossier `../cotier/README.md` et les ressources `embarcadere.png`, `Harbour interior.png`, `Boat.png`, `Boat2.png`.

## Statut et critères de sélection

**Réserve documentaire urbaine confirmée visuellement**, non validée pour l'intégration finale. Les noms de villes d'origine ne déterminent pas leur usage dans Pokémon Sunset Arise.

Avant toute sélection, comparer :
- résolution et taille réelle des pixels ;
- grille, dimensions et proportions des bâtiments ;
- perspective, contours, ombres et palette ;
- raccords entre sols, façades et éléments de décor ;
- cohérence avec la direction artistique retenue pour le jeu.

Ne pas fusionner automatiquement ces planches avec Ovare ni avec la réserve de villages forestiers. Conserver tous les originaux intacts ; toute adaptation future doit être enregistrée dans un fichier distinct.

## Réserve d'intérieurs et d'équipements de bâtiments — Pokémon Z

Dossier source : `assets/pokemon-z/world/Tilesets/`. Le répertoire contient 15 planches d'intérieur :
`InteriorZ1.png`, `InteriorZ2.png`, `InteriorZ2Aux.png`, `InteriorZ2BW.png`, `InteriorZ3.png`, `InteriorZ4.png`, `InteriorZ5.png`, `InteriorZ6.png`, `InteriorZ7.png`, `InteriorZ8.png`, `InteriorZ9.png`, `InteriorZ10.png`, `InteriorZ11.png`, `InteriorZ12.png`, ainsi que `InteriorZMalvo.png` (15 fichiers au total).

### Inspection visuelle effectuée

Planches ouvertes : `InteriorZ1` à `InteriorZ6`, `InteriorZ8`, `InteriorZ10`, `InteriorZ12`, `InteriorZMalvo` et `InteriorZ2BW`.

Éléments visibles dans ces planches composites :
- revêtements de sols et murs, panneaux et bordures intérieures ;
- portes, cadres, fenêtres et éléments de séparation ;
- comptoirs, tables, chaises, étagères, armoires et rangements ;
- équipements techniques, machines, écrans et objets décoratifs ;
- plusieurs variantes de palettes, dont une version monochrome `InteriorZ2BW.png` ;
- certaines planches tardives (notamment Z10/Z12) ajoutent des éléments visuels plus inhabituels, effets lumineux et décors spéciaux.

### Limites de classification

Les planches sont des atlas composites très denses. La présence d'un comptoir ou d'un appareil ne permet pas à elle seule de conclure qu'il s'agit d'un Centre Pokémon, d'un hôtel, d'une gare ou d'un laboratoire précis. Les fonctions de bâtiments devront être identifiées case par case, avec agrandissements et comparaison aux plans complets.

**Statut :** importante réserve d'intérieurs et d'équipements architecturaux confirmée visuellement. Les bâtiments fonctionnels (gare, hôtel, hôpital/centre de soins, mairie, musée, laboratoire) ne sont pas encore validés individuellement. Les planches restent candidates et leur compatibilité avec la direction artistique du jeu n'est pas validée.
