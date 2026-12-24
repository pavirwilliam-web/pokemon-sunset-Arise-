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


## Contrôle de présence des sources et fonctions de bâtiments — 24/12/2026

Un contrôle de l'arborescence Git de la branche `main` a été effectué avant de poursuivre l'identification détaillée.

### Résultat du contrôle des planches Re:Union DX

Les noms déjà consignés dans les relevés précédents — notamment `tileset_maisons_centres_boutiques.png`, les planches `tileset_ville_*.png` et `tileset_ville__route_carmin_sur_mer.png` — ne ressortent pas dans l'arborescence actuellement renvoyée pour la branche `main`. Le répertoire `assets/reunion-dx/library/Graphics/Tilesets/` n'y est pas présent sous ce chemin.

Conséquence : les observations visuelles antérieures sont conservées comme relevés documentaires, mais je ne peux pas faire ici de nouvel agrandissement/crop de ces fichiers ni prétendre avoir vérifié leur présence physique actuelle. Il faudra réconcilier ces références avec les archives/manifests ou le dépôt source avant de les traiter comme des fichiers disponibles dans la bibliothèque active.

### Inventaire Pokémon Z : bâtiments extérieurs

Le répertoire `assets/pokemon-z/world/Tilesets/` est bien présent dans l'arborescence et contient, en plus des 15 atlas `InteriorZ*`, plusieurs familles extérieures :
- saisons : `ExteriorPrimavera*`, `ExteriorVerano*`, `ExteriorOtono*`, `ExteriorInvierno*` ;
- environnements/lieux particuliers : `ExteriorFinal*`, `ExteriorEpilogo.png`, `ExteriorExtranjero.png`, `ExteriorRaro*` ;
- autres planches : `Intro.png`, `Prueba.png`, ainsi que les atlas de grottes `Cueva1.png` à `Cueva4.png`.

Ces fichiers constituent des pistes pour rechercher des façades, installations et équipements extérieurs. Leur nom seul ne permet cependant pas d'identifier une gare, un hôtel, un centre de soins, une mairie, un musée, un laboratoire ou un phare. Leur inspection visuelle détaillée reste à effectuer avant toute attribution fonctionnelle.

### État des bâtiments fonctionnels

| Fonction recherchée | État après ce contrôle |
|---|---|
| Maisons et boutiques | Références visuelles antérieures consignées ; présence physique Re:Union DX à réconcilier. Forest Village CC0 reste une réserve distincte déjà documentée. |
| Centre Pokémon / centre de soins | Des éléments évoquant un Centre Pokémon ont été relevés dans l'ancien atlas composite Re:Union DX ; sous-ensembles non isolés et présence actuelle du fichier non vérifiée. |
| Gare / station | Non identifiée de manière certaine dans les planches contrôlables ici. |
| Hôtel / hébergement | Non identifié de manière certaine. |
| Mairie / administration | Non identifiée de manière certaine. |
| Musée | Non identifié de manière certaine. |
| Laboratoire | Des équipements techniques/machines existent dans les atlas d'intérieur Pokémon Z, mais aucun laboratoire complet n'est confirmé. |
| Phare | Non identifié de manière certaine dans les sources contrôlées ici. |
| Port / installations maritimes | Références de quai et de navires déjà documentées dans le dossier côtier ; ne pas confondre avec un bâtiment public urbain. |

**Conclusion provisoire :** la bibliothèque possède une réserve architecturale intérieure et des candidats de façades, mais le catalogue des bâtiments fonctionnels n'est pas encore fermé. « Non identifié » signifie qu'aucune fonction n'a été confirmée par inspection suffisante ; cela ne prouve pas l'absence de la ressource dans toutes les archives d'origine.


## Inventaire des atlas extérieurs Pokémon Z à examiner — 24/12/2026

Le contrôle de l'arborescence Git confirme **27 atlas extérieurs** dans `assets/pokemon-z/world/Tilesets/`. Cet inventaire est fondé sur les chemins physiques de la branche, pas sur une interprétation visuelle des images.

### Familles recensées

- **Printemps (5)** : `ExteriorPrimavera.png`, `ExteriorPrimavera2.png`, `ExteriorPrimavera3.png`, `ExteriorPrimavera4.png`, `ExteriorPrimavera5.png`.
- **Été (3)** : `ExteriorVerano.png`, `ExteriorVerano2.png`, `ExteriorVerano3.png`.
- **Automne (3)** : `ExteriorOtono.png`, `ExteriorOtono2.png`, `ExteriorOtono3.png`.
- **Hiver (4)** : `ExteriorInvierno.png`, `ExteriorInvierno2.png`, `ExteriorInvierno3.png`, `ExteriorInvierno4.png`.
- **Final (5)** : `ExteriorFinal1.png`, `ExteriorFinal1Aux.png`, `ExteriorFinal2.png`, `ExteriorFinal3.png`, `ExteriorFinal3Aux.png`.
- **Autres ensembles (7)** : `ExteriorEpilogo.png`, `ExteriorExtranjero.png`, `ExteriorRaro1.png`, `ExteriorRaro2.png`, `ExteriorRaro3.png`, `Intro.png`, `Prueba.png`.

Total : 27. Les quatre `Cueva*.png` sont des atlas de grottes et `Submarino.png` est l'atlas sous-marin ; ils sont hors de ce total extérieur.

### Limite de l'audit à ce stade

Les noms des fichiers saisonniers indiquent une organisation par saison, mais ne prouvent ni les objets présents ni l'existence de bâtiments fonctionnels. Les familles Final, Épilogue, Extranjero, Raro, Intro et Prueba sont des catégories de source dont le contenu doit être lu sur les planches, sans leur attribuer d'avance un rôle urbain.

L'inspection visuelle détaillée de ces 27 atlas n'a pas pu être menée dans cette passe : l'accès disponible a confirmé leur présence et leurs noms, mais n'a pas permis de récupérer les images sous une forme exploitable pour les agrandir et les découper. **Aucune nouvelle identification de gare, hôtel, mairie, musée, laboratoire ou phare n'est donc revendiquée.** Ce travail reste ouvert et devra être fait à partir des images réellement inspectables.

### Ordre de contrôle recommandé pour la prochaine passe

1. Atlas extérieurs non saisonniers : `ExteriorFinal*`, `ExteriorEpilogo`, `ExteriorExtranjero`, `ExteriorRaro*`, `Intro`, `Prueba` ; ce sont les candidats les plus importants à vérifier pour les installations particulières.
2. Atlas saisonniers : comparer les quatre saisons pour séparer les changements de palette/état des vrais éléments architecturaux distincts.
3. Réconcilier les références Re:Union DX précédemment observées avec les fichiers réellement présents dans la branche ou les archives d'origine.
4. N'enregistrer une fonction de bâtiment que si la façade, les éléments distinctifs ou le contexte visuel l'établissent clairement.
