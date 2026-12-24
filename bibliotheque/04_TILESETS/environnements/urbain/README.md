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


## Inspection visuelle des atlas extérieurs spéciaux — première passe

Les images ont maintenant été récupérées depuis les fichiers binaires de la branche et examinées visuellement. Cette passe porte sur `ExteriorFinal1.png`, `ExteriorFinal1Aux.png`, `ExteriorFinal2.png`, `ExteriorFinal3.png`, `ExteriorEpilogo.png`, `ExteriorExtranjero.png`, `ExteriorRaro1.png`, `ExteriorRaro2.png`, `ExteriorRaro3.png`, `Intro.png`, `Prueba.png` et un échantillon saisonnier (`ExteriorPrimavera.png`).

### Résultats visuels confirmés

- **`Prueba.png` :** planche extérieure distincte, avec plusieurs éléments architecturaux complets et lisibles : façades/maisons de tailles et styles différents, structures en bois, petits bâtiments de type boutique/étal, objets de rue et éléments de transport ressemblant à des chariots. On voit aussi végétation, arbres, sols, chemins et éléments aquatiques. C'est la piste la plus directement exploitable de cette passe pour poursuivre l'inventaire de façades. Les bâtiments ne portent toutefois aucun signe assez net pour les identifier comme gare, hôtel, mairie, musée ou centre de soins.
- **`ExteriorFinal1.png`, `ExteriorFinal1Aux.png`, `ExteriorFinal2.png`, `ExteriorFinal3.png` :** atlas très hauts et composites. Ils présentent un grand ensemble d'objets de décor extérieur, végétation, éléments de sol, structures et variantes architecturales. Les planches se recoupent fortement visuellement ; ne pas compter leurs éléments répétés comme des bâtiments distincts sans comparaison pixel à pixel et découpage.
- **`ExteriorEpilogo.png` :** reprend une grande partie de la bibliothèque de décor commun et ajoute des éléments plus singuliers, dont des formes végétales/minérales lumineuses et des objets de décor spéciaux. Réserve d'environnement particulier ; aucune fonction de bâtiment public confirmée.
- **`ExteriorExtranjero.png` :** atlas largement apparenté au décor extérieur commun, avec quelques éléments supplémentaires/variantes. Le nom « Extranjero » n'est pas une preuve d'architecture étrangère ou d'un type de ville particulier.
- **`ExteriorRaro1.png`, `ExteriorRaro2.png`, `ExteriorRaro3.png` :** réserves de décors atypiques. On y voit des objets/éléments inhabituels, des variantes de végétation et de structure ; `ExteriorRaro2.png` contient notamment un grand motif lumineux violet de type effet/zone spéciale. Ne pas classer ces effets comme bâtiment sans contexte.
- **`Intro.png` :** planche de décor extérieur composite, avec végétation, terrain et objets/structures. Elle recoupe plusieurs éléments des atlas communs et ne confirme pas un bâtiment fonctionnel précis.
- **`ExteriorPrimavera.png` (échantillon saisonnier) :** confirme une base d'objets extérieurs proche des autres atlas, avec variations/ajouts liés à l'ensemble saisonnier. Il faudra comparer les autres saisons avant de distinguer les vrais nouveaux objets des variantes de palette ou d'état.

### Conséquence pour le catalogue des bâtiments

La présence de façades et de bâtiments génériques est maintenant confirmée visuellement dans `Prueba.png` et dans les atlas composites. En revanche, **aucune fonction spécialisée n'est encore identifiée avec certitude** : gare, hôtel, mairie, musée, laboratoire complet, hôpital/centre de soins ou phare restent non confirmés. Les équipements techniques repérés dans les atlas intérieurs ne suffisent pas à eux seuls à prouver un laboratoire.

### Prochaine vérification ciblée

- Découper `Prueba.png` par zones pour faire un inventaire des façades, boutiques/étals et objets de rue sans confondre les frames ou variantes.
- Inspecter les autres saisons (été, automne, hiver) pour repérer les éléments architecturaux stables et les variantes saisonnières.
- Revenir aux atlas intérieurs Pokémon Z pour isoler les ensembles comptoirs/équipements et rechercher une fonction explicite, sans la déduire d'un appareil isolé.


## Comparaison saisonnière — échantillon été / automne / hiver

Images examinées : `ExteriorVerano.png`, `ExteriorOtono.png`, `ExteriorInvierno.png`. Cette comparaison reste une lecture visuelle des planches entières ; elle ne remplace pas un découpage tile par tile ni une comparaison pixel à pixel des variantes.

- **Été — `ExteriorVerano.png` :** planche plus courte et visuellement distincte des grands atlas composites. Elle regroupe plusieurs éléments extérieurs et plusieurs structures reconnaissables : maisons/façades de styles variés, petites constructions, éléments de marché/étal, chariots, clôtures et végétation. On y voit aussi des structures plus imposantes et des éléments de décor urbain. À isoler plus tard pour déterminer quelles façades sont des variantes de bâtiments déjà connus et lesquelles sont réellement propres à cette planche.
- **Automne — `ExteriorOtono.png` :** reprend très largement la composition et les familles d'objets des atlas extérieurs communs. Les différences ne sont pas assez établies à cette échelle pour déclarer de nouveaux modèles architecturaux. À ce stade, le traiter comme variante saisonnière/atlas composite, sans décompte additionnel de bâtiments.
- **Hiver — `ExteriorInvierno.png` :** conserve également une grande part du décor extérieur commun, avec des éléments saisonniers ou spéciaux supplémentaires ; des éléments végétaux/cristallins rose-violet ressortent visuellement. La présence d'un bâtiment hivernal précis ou d'une station de ski n'est pas confirmée par cette seule planche.

### Bilan provisoire des bâtiments

Les atlas `Prueba.png` et `ExteriorVerano.png` sont les deux pistes les plus utiles à ce stade pour établir un inventaire des façades et petites constructions. Les planches Final, Epilogo, Extranjero et Raro sont des réserves composites et/ou spéciales ; les saisons automne et hiver ne justifient pas encore de nouveaux types de bâtiments. Aucune fonction publique spécialisée (gare, hôtel, mairie, musée, laboratoire, centre de soins, phare) n'est confirmée.

### Suite ciblée

Faire un relevé séparé des silhouettes architecturales réellement distinctes dans `Prueba.png` et `ExteriorVerano.png`, en distinguant : maison, bâtiment commercial probable, étal, structure utilitaire, bâtiment non déterminé. Garder les fonctions précises en « non identifiées » tant que les détails/indices ne les prouvent pas.


## Réconciliation avec le manifeste physique Pokémon Z — 24/12/2026

Le manifeste `assets/pokemon-z/IMPORT_MANIFEST.json` a été filtré sur le chemin `assets/pokemon-z/world/Tilesets/`. Il confirme **49 fichiers PNG** dans ce répertoire, et non 27 au total :

| Famille | Nombre | Classement documentaire |
|---|---:|---|
| Extérieurs saisonniers et spéciaux recensés plus haut | 27 | Réserve extérieure ; inventaire détaillé ci-dessus |
| Intérieurs `InteriorZ*` | 15 | Réserve d'intérieurs et d'équipements |
| Grottes `Cueva1-4` | 4 | Réserve souterraine distincte |
| `Submarino.png` | 1 | Réserve sous-marine distincte |
| `ArmaDefinitiva.png`, `ArmaDefinitiva2.png` | 2 | Atlas spéciaux à examiner séparément ; ne pas les intégrer arbitrairement aux extérieurs classiques |
| **Total** | **49** | **49 fichiers physiques référencés par le manifeste** |

Le manifeste donne également les dimensions : la plupart des atlas ont une largeur de 256 px et une hauteur importante (jusqu'à 31 236 px pour certaines planches saisonnières/spéciales). `Prueba.png` est référencé en 256 × 10 000 px ; `Submarino.png` en 288 × 2 868 px. Ces métadonnées expliquent pourquoi un aperçu complet ne suffit pas à identifier chaque bâtiment et pourquoi les découpages doivent être réalisés sur des zones ciblées.

Cette vérification réconcilie le compte physique avec le manifeste, mais **ne remplace pas une inspection visuelle case par case**. Les relevés visuels antérieurs de `Prueba.png` et `ExteriorVerano.png` restent des observations générales ; aucun décompte exact de façades distinctes ni aucune fonction publique spécialisée n'est ajouté ici. Les deux atlas `ArmaDefinitiva*` sont ajoutés à la file d'inspection, sans présumer de leur contenu.


## Vérification de la chaîne d'import et des données de tilesets — 24/12/2026

Le workflow `.github/workflows/import-pokemon-z-assets.yml` télécharge l'archive Pokémon Z v2.19.0 fournie au dépôt, puis lance `scripts/pokemon_z/extract_selected_assets.py` et `extract_source_data.py`. Le premier valide les images avec Pillow, conserve leurs dimensions/format/mode dans `assets/pokemon-z/IMPORT_MANIFEST.json`, et classe les fichiers provenant des répertoires `Tilesets`, `Autotiles`, `Panoramas` et `Fogs` dans le bucket documentaire `world`. Cela explique pourquoi les atlas sont rangés sous `assets/pokemon-z/world/Tilesets/` et non sous un bucket nommé `tilesets`.

### Métadonnées confirmées pour les prochaines inspections

| Fichier | Dimensions | Taille | SHA du contenu (manifeste : taille uniquement) |
|---|---:|---:|---|
| `Prueba.png` | 256 × 10 000 px | 554 003 octets | — |
| `ExteriorVerano.png` | 256 × 15 433 px | 781 771 octets | — |
| `ExteriorVerano2.png` | 256 × 19 070 px | 847 308 octets | — |
| `ExteriorVerano3.png` | 256 × 15 722 px | 798 376 octets | — |
| `ArmaDefinitiva.png` | 256 × 20 162 px | 512 357 octets | — |
| `ArmaDefinitiva2.png` | 256 × 20 162 px | 743 605 octets | — |

Les deux atlas `ArmaDefinitiva*` sont donc bien des images PNG validées par le processus d'import, mais leur nom ne permet pas de déterminer leur contenu ni leur utilité dans le jeu.

### Données de configuration d'origine

Le manifeste des données source confirme également la présence de `Data/Tilesets.rxdata` (1 813 808 octets, SHA-256 `09ddfb707bc1381ba857957020d06ce757ad422a60e4391600b0fa82dcff34e0`) et `Data/TilesetsTemp.rxdata` (1 476 304 octets, SHA-256 `b085e3b1419bd83009233ae7c5a61560afbf9c339dc4c5ea2925e2d20040fc2d`). Ils sont copiés comme données brutes et le README source précise qu'ils ne sont ni exécutés ni désérialisés. Ils pourraient contenir des associations/configurations de tilesets, mais leur contenu n'est **pas** interprété ici : aucune correspondance atlas ↔ carte ou rôle de bâtiment n'en est déduit.

**Conséquence :** les images et les données de configuration sont toutes deux conservées dans le dépôt, mais leur rapprochement sémantique reste ouvert. La prochaine étape sûre est une inspection par découpes d'images lisibles, puis, dans une phase distincte et contrôlée, une lecture documentaire des structures de données sans exécuter le jeu source.


## Contrôle complémentaire de planches techniques et sportives — 24/12/2026

Les planches suivantes ont été ouvertes et classées selon leur contenu réel, sans se fier uniquement à leur nom :

- `assets/reunion-dx/library/Graphics/Tilesets/getho_cave.png` : salle sportive/arène intérieure avec terrain central, tribunes, panneaux et mobilier. À référencer dans les intérieurs sportifs/arènes, pas dans les grottes.
- `assets/reunion-dx/library/Graphics/Tilesets/plasme_cave.png` : intérieur technique sombre avec cloisons, portes, consoles et équipements. À référencer dans les installations/base techniques, pas dans les cavernes aquatiques.
- `assets/reunion-dx/library/Graphics/Tilesets/flare_base.png` : éléments industriels et de laboratoire, machines, portes, panneaux et robot. Réserve d'installation technique, pas de biome volcanique.
- `assets/reunion-dx/library/Graphics/Tilesets/gn 6.png` : atlas composite comprenant des personnages/objets, mobilier, éléments de bâtiments et équipements modernes/techniques ; présence de quelques éléments végétaux ne suffit pas à le classer comme biome naturel. Conserver dans la réserve urbaine/technique jusqu'à identification détaillée des composants.

Ces entrées sont des références documentaires aux originaux. Aucun fichier n'a été copié ou déplacé.
