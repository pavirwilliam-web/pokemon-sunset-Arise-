# Poursuite de la recherche — données source des personnages Pokémon Z

Contrôle du 22 décembre 2026, à la suite de la revue des sprites de personnages et PNJ.

## 1. Ce qui est établi

Le manifeste actuellement présent dans le dépôt est `assets/pokemon-z/IMPORT_MANIFEST.json`. Il décrit 10 120 fichiers graphiques répartis dans six familles : battlers, interface, personnages, objets, monde et animations de combat.

Dans ce périmètre extrait :
- 16 images sont rangées sous `assets/pokemon-z/characters/` ;
- 66 images sont rangées sous `assets/pokemon-z/world/Characters/` ;
- les 16 premières sont déjà copiées dans `bibliotheque/02_PERSONNAGES/fichiers/pokemon-z-characters/` ;
- les 66 secondes sont rangées dans les ressources de monde, et ne doivent pas être automatiquement reclassées comme PNJ humains.

La revue détaillée demeure : `bibliotheque/02_PERSONNAGES/REVUE_PERSONNAGES_PNJS_POKEMON_Z.md`.

## 2. Recherche des données de cartes et d'événements

Les recherches ciblées dans l'index de code GitHub du dépôt sur les termes suivants n'ont renvoyé aucun fichier indexé :
- `MapInfos`, `Map001`, `Game_Map` ;
- extensions `.rxdata` et `.rvdata2` ;
- `PBS`, `trainer024`, `Graphics/Characters` ;
- noms de paquet/archives liés à `Pokemon Z v2.19`.

**Limite importante :** une recherche sans résultat dans l'index de code n'est pas une preuve d'absence dans le dépôt. Elle peut échouer si les fichiers sont binaires, volumineux, non indexés ou stockés sous des noms inattendus. Le connecteur GitHub utilisé pour ce contrôle ne fournit pas ici de parcours récursif de l'arbre complet du dépôt ; aucune conclusion d'exhaustivité sur les autres dossiers ne peut donc être tirée de cette recherche seule.

## 3. Protagonistes et PNJ : décision inchangée

- Protagonistes masculin/féminin : toujours **non identifiés**.
- Les images de cartes dresseur et le battler `trainer024-2.png` ne sont pas requalifiés en sprites overworld sans preuve.
- Les personnages nommés présents dans `characters/` restent des candidats à examiner visuellement et à relier aux événements.
- Les arbres à baies et états de plantation restent des objets/événements de monde, pas des PNJ.
- Aucune animation, pose, variante ou association d'événement n'est déclarée complète sur la seule base des dimensions PNG.

## 4. Données de jeu encore à retrouver

La suite de l'audit nécessite le paquet source complet de Pokémon Z v2.19 ou ses fichiers de données séparés, notamment :
- données de cartes et événements, avec références aux noms de graphismes ;
- données/scripts des personnages et dresseurs ;
- données des objets et leurs textes ;
- recettes, ingrédients, quantités, stations et conditions du crafting ;
- descriptions et données des capacités et talents ;
- données et règles de monture, si le jeu en possède.

Il faut ensuite résoudre les références de graphismes vers les fichiers réellement utilisés, puis vérifier visuellement les planches d'animation et les variantes. Ne pas fabriquer de correspondances à partir de noms supposés.

## 5. Prochaine étape concrète

Retrouver ou rendre accessible dans le dépôt le paquet source complet ou un export de ses dossiers de données (pas seulement le lot de PNG déjà extrait). Une fois ces fichiers disponibles, lancer l'analyse des événements/cartes pour dresser la liste exhaustive des graphismes de personnages référencés, puis copier uniquement les ressources pertinentes dans la bibliothèque en conservant les originaux et les chemins source.

## État

Cette passe a confirmé la limite documentaire du lot importé, mais **n'a pas retrouvé de nouvelles ressources de protagonistes ou de PNJ**. Aucun fichier source ni aucune copie physique n'a été supprimé, déplacé ou remplacé.
