# État global des ressources Méga-Évolution

Dernière mise à jour : 23 décembre 2026  
Périmètre : ressources nécessaires à la représentation et à la future intégration des Méga-Évolutions dans Pokémon Sunset Arise.  
Statut : inventaire documentaire initial fondé sur les fichiers et rapports actuellement présents dans le dépôt. Ce document ne vaut pas validation visuelle ni validation en jeu.

## 1. Déjà présents dans le dépôt

### Sprites de combat EBDX
- 96 formes visuelles recensées dans la source EBDX (pour 93 entrées de couverture utilisées par le projet).
- Quatre variantes par forme : face, dos, face shiny, dos shiny.
- 384 fichiers de sprites de combat importés ou déjà identiques.
- Les 480 fichiers EBDX du manifeste (384 sprites + 96 icônes PC Gen 9) ont été contrôlés par SHA-256.
- Destination : `assets/pokemon/battle/mega/ebdx/`.
- Rapport et manifeste : `IMPORT_EBDX_MEGA_REPORT.md`, `IMPORT_EBDX_MEGA_MANIFEST.json`, `COUVERTURE_MEGA_93_FORMES.md`.

### Icônes PC / équipe
- Couverture déclarée : 93/93 entrées normales et 93/93 shiny dans le rapport de couverture.
- 48 formes visuelles Gen 9 disposent en plus d'icônes normales et shiny EBDX, soit 96 fichiers.
- Les icônes héritées PokéSprite et les icônes EBDX ne doivent pas être comptées deux fois.

### Méga-Gemmes et objets-clés
- 47 fichiers d'icônes de Méga-Gemmes présents dans `assets/items/pokesprite/items/mega-stone/`.
- Icônes de Méga-Anneau, Méga-Bracelet, Méga-Charme et Méga-Manchette présentes dans les dossiers PokéSprite.
- Présence des images vérifiée par l'arborescence du dépôt seulement ; le mapping complet objet ↔ espèce/formes et la couverture de toutes les gemmes restent à établir.

### Interface et éléments visuels complémentaires
- Pokémon Z : `battleMegaEvo.png` et `battleMegaEvoBox.png` présents sous `assets/ui/sunset-arise/complements/pokemon-z/Pictures/`.
- Re:Union DX staging contient des candidats UI Méga : `megaButton.png`, `megaButton_en.png`, `symMega.png`, `cursor_mega.png`, `icon_mega.png`. Ils restent en staging et ne sont pas considérés comme intégrés à la bibliothèque sélectionnée.
- Re:Union DX n'est pas une autorisation automatique de copie : ne pas importer ces fichiers sans confirmer leur provenance et leur portée d'utilisation.

### Primo-Résurgence
- Icônes normales et shiny de Groudon Primo et Kyogre Primo signalées présentes (2/2 dans chaque variante).
- Elles sont suivies séparément et ne sont pas comptées comme Méga-Évolutions.
- Les sprites de combat, animations et effets de Primo-Résurgence ne sont pas confirmés par ce constat d'icônes.

## 2. Ressources manquantes ou non intégrées

### Seize GIF fournis par le propriétaire — intégrés

- Les 16 fichiers binaires `IMG_1950.gif` à `IMG_1965.gif` sont présents dans `assets/pokemon/battle/mega/animated/`.
- Les 16 copies binaires ont été intégrées dans `bibliotheque/01_POKEMON/mega_evolution/animations-proprietaire/`.
- Le manifeste `MANIFEST_16_GIFS.json` enregistre l'identité, la vue, la variante, la taille et le SHA Git de chaque fichier ; le SHA Git de chaque copie correspond à celui de sa source.
- Quatre formes disposent d'un ensemble complet de quatre vues : Méga-Ohmassacre, Méga-Brutalibré, Méga-Draïeul et Méga-Floette.
- Les 92 autres formes visuelles sur les 96 recensées n'ont pas encore de GIF animés fournis dans ce dossier. Elles disposent néanmoins des quatre sprites statiques EBDX selon le rapport de couverture.
- Ces GIF sont des animations de Pokémon en combat ; ils ne doivent pas être confondus avec les animations de déclenchement de Méga-Évolution.

### Animations de transformation et effets
- Aucun ensemble complet et confirmé d'animations de déclenchement de Méga-Évolution n'est actuellement recensé comme intégré.
- Il faut distinguer : animation du Pokémon en combat, séquence de transformation, aura/flash/particules, effets sonores et animation d'interface.
- Les GIF du propriétaire sont enregistrés comme sprites animés de combat potentiels ; ils ne sont pas automatiquement considérés comme animations de transformation.

### Sprites overworld
- Aucun pack complet de Méga-Pokémon overworld n'est confirmé dans l'arborescence actuellement recensée.
- À récupérer uniquement si le jeu doit afficher les formes Méga sur la carte ; sinon, cette catégorie peut rester facultative.

### Données et intégration fonctionnelle
Les ressources graphiques seules ne rendent pas la Méga-Évolution jouable. Les éléments suivants restent à concevoir/intégrer plus tard, au stade moteur :
- association de chaque forme à son espèce de base et à sa Méga-Gemme ;
- définition des formes X/Y et des formes alternatives ;
- données de forme, statistiques, types, talents et règles de transformation ;
- vérification de l'objet tenu et activation de la Méga-Évolution pendant le combat ;
- limite d'utilisation par combat et retour à la forme normale à la fin du combat ;
- compatibilité avec les sprites face/dos/shiny, icônes, Pokédex, équipe et boîtes PC ;
- affichage de l'état Méga dans l'interface et gestion des cas où une forme n'a pas de ressource ;
- effets visuels/sonores et transitions.

Aucun de ces points n'est déclaré implémenté par la seule présence des images.

## 3. Prochaines actions de récupération dans la bibliothèque

1. Compléter, si souhaité, les GIF animés des 92 autres formes visuelles Méga ; les 16 GIF actuels sont déjà archivés dans la bibliothèque.
2. Chercher une source autorisée pour les animations de transformation et les effets Méga manquants ; importer seulement les fichiers ciblés, sans copier de scripts ou plugins tiers.
3. Établir la liste des icônes de Méga-Gemmes attendues et rapprocher chaque icône de son objet/formulaire, sans remplacer de fichier existant différent.
4. Identifier si des sprites overworld Méga existent dans les packs déjà autorisés ; ne pas en inventer ni les considérer indispensables avant décision de conception.
5. Compléter les ressources graphiques manquantes avant de lancer l'intégration moteur.

## 4. Garde-fous

- Priorité actuelle : compléter la bibliothèque avec les bons fichiers manquants.
- Ne pas lancer maintenant d'audit visuel exhaustif, de comparaison graphique, d'adaptation de formats ou de travail moteur.
- Les vérifications déjà faites portent sur présence, arborescence, manifeste et SHA-256 ; elles ne prouvent pas le rendu correct en jeu.
- Ne pas annoncer une ressource comme intégrée sans preuve de présence et, lorsque disponible, de son empreinte.
- Conserver les sources, crédits, permissions rapportées et limites de réutilisation avec chaque import.
