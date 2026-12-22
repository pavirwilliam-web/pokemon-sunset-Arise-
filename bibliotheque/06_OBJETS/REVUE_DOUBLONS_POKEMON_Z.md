# Revue des objets et ressources de fabrication extraits de Pokémon Z

Contrôle du 22 décembre 2026. Source : `assets/pokemon-z/IMPORT_MANIFEST.json`. Copies physiques : `bibliotheque/06_OBJETS/fichiers/pokemon-z-items/` et ressources d'interface associées dans `bibliotheque/03_INTERFACE/fichiers/pokemon-z/`.

## Résultat du contrôle de présence

- **3 628 fichiers** dans le groupe source `items`, tous copiés dans la bibliothèque.
- Répartition : **2 975** fichiers dans `Icons/`, dont **649** dans `Icons/Footprints/`, et **4** images dans `Pictures/` (dont les sous-dossiers Mining et ReadyMenu).
- Les 2 975 icônes ne peuvent pas encore être considérées comme 2 975 objets d'inventaire : les noms `iconNNN.png` et variantes `iconNNNs.png` ressemblent à une famille d'icônes indexées Pokémon/forme. Il faut leur associer une table de données avant de les classer comme Poké Balls, soins, objets de combat, CT, objets tenus, etc.
- Les 4 images `Pictures/` sont des ressources d'interface, pas une base de données des objets.

## Contrôle des doublons exacts

Comparaison par SHA-256 sur les copies physiques actuellement inventoriées :

- **0 correspondance SHA-256** entre les fichiers du lot `assets/pokemon-z/items/` et les ressources non-Pokémon-Z déjà copiées, notamment les **2 159 fichiers** de la famille PokéSprite.
- **81 groupes de doublons exacts à l'intérieur du lot Pokémon Z**, représentant **402 copies supplémentaires** au-delà d'un exemplaire par empreinte.
- Ces répétitions ne doivent pas être supprimées automatiquement : plusieurs concernent des empreintes de pas Pokémon et des icônes réutilisées sous plusieurs identifiants. Les chemins d'origine doivent être conservés dans le manifeste, car ils peuvent correspondre à des entrées différentes du jeu même si l'image est identique.
- Aucun doublon exact inter-catégorie n'a été détecté dans les fichiers Pokémon Z copiés.

Un SHA-256 identique prouve l'identité binaire. Un SHA-256 différent ne prouve pas que deux images représentent des objets différents : les variantes remasterisées, changements de palette, de résolution ou d'animation exigent une comparaison visuelle et une association aux données.

## Distinction indispensable pour les Poké Balls et les objets

La comparaison par nom seule est interdite. Une Poké Ball de style Légendes Pokémon : Arceus doit rester une ressource distincte d'une Poké Ball classique si le dessin ou l'animation diffère, même si leur fonction en jeu est la même.

À ce stade, le lot extrait ne fournit pas de noms explicites de Poké Balls dans les noms de fichiers : la majorité est numérotée `iconNNN`. Nous ne pouvons donc pas certifier quelles icônes sont les Poké Balls remasterisées, ni les fusionner avec les entrées PokéSprite. Il faut retrouver la table de correspondance (ID, nom, catégorie, description, origine graphique) ou inspecter les images et les données du jeu source.

## Craft : ce qui est présent et ce qui manque

- Le manifeste comporte **5 images** dans `assets/pokemon-z/interface/Pictures/Crafting/` : elles sont des éléments visuels d'interface.
- Le lot extrait ne comporte pas de catégorie de données/logiciels de jeu décrivant les recettes, les ingrédients, les quantités, les stations, les conditions de fabrication ou le comportement du système.
- Les images de crafting sont donc conservées comme références d'interface, mais **le système de craft et son catalogue de recettes ne sont pas encore récupérés** par cette extraction. Il faudra localiser les données et scripts correspondants dans les fichiers source complets de Pokémon Z, puis les documenter séparément.

## Décision de bibliothèque

1. Garder les fichiers sources et les copies physiques actuelles sans suppression.
2. Garder les 81 groupes d'images répétées documentés par leur chemin, sans supprimer les variantes d'identifiant.
3. Ne pas déclarer la liste des objets complète tant que la table d'ID et les données d'objets ne sont pas retrouvées.
4. Conserver séparément les images de Poké Balls de style Légendes : Arceus dès qu'elles seront identifiées ; ne pas les remplacer par des icônes PokéSprite classiques.
5. Classer ensuite les objets par familles : Balls, soins, objets de combat, objets tenus, baies, pierres/évolutions, CT/CS ou équivalents, objets clés, matériaux de craft, ingrédients, objets de monture et autres catégories réellement présentes dans la source.
6. Récupérer le système de craft comme un ensemble cohérent : recettes, ingrédients, quantités, conditions, stations, icônes et descriptions, pas seulement les images d'interface.

## Limites de ce contrôle

Le contrôle SHA-256 est un contrôle de doublon binaire, pas une reconnaissance visuelle. Il ne permet pas de conclure que deux fichiers aux empreintes différentes ne représentent pas le même objet. Aucune ressource n'a été supprimée ni remplacée pendant cet audit.
