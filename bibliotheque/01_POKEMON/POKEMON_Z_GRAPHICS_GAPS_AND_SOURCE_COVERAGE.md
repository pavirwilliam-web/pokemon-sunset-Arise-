# Pokémon Z — lacunes graphiques et vérification des sources

Dernière vérification : 24 décembre 2026. Les contrôles portent sur le manifeste source complet `assets/pokemon-z/IMPORT_MANIFEST.json` (10 120 entrées) et sur les dossiers de ressources publiés dans le dépôt.

## Empreintes

- Le pack source comprend **649 PNG** : `footprint001.png` à `footprint649.png`.
- Chaque fichier est un PNG 32×32, une seule image par fichier.
- Les 649 fichiers sont répertoriés dans [le catalogue source détaillé](POKEMON_Z_FOOTPRINT_SOURCE_COVERAGE.json), avec leur SHA Git, taille et métadonnées d'image.
- **Aucune des 17 créations Pokémon Z n'a de fichier d'empreinte dédié dans l'archive** : aucun `footprint899.png`, `footprint900.png`, `footprint901.png`, `footprint902.png`, `footprint996.png`, `footprint997.png`, `footprint998.png`, `footprint1007.png` à `footprint1015.png`, ni `footprint1018.png`.
- Aucune correspondance alternative par nom interne n'a été établie.
- Le dossier de 649 empreintes source n'a pas été copié dans `bibliotheque/01_POKEMON/fichiers/pokemon-z/icons/Footprints/` : il reste une ressource source disponible, pas une copie de bibliothèque validée.

## Icônes PC shiny

Les trois icônes manquantes sont également absentes du manifeste source complet ; il n'existe pas de variante suffixée alternative répertoriée pour ces espèces.

| Espèce | Icône normale | Icône shiny |
|---|---|---|
| Soundow | présente | absente |
| Gourmaus | présente | absente |
| Sudrasil | présente | absente |

Les 33 fichiers du manifeste d'import restent les fichiers effectivement copiés : 17 icônes normales, 14 shiny et deux variantes Constellar. Ce chiffre n'est pas une preuve de couverture shiny complète.

## Battlers shiny de Sudrasil

L'archive contient `Graphics/Battlers/1015.png` (face) et `1015b.png` (dos), mais aucune variante `1015s.png` ou `1015sb.png`. Les deux sprites shiny sont donc absents de la source examinée, et pas simplement oubliés lors de la copie.

## Conclusion

Ces éléments restent des lacunes réelles du lot Pokémon Z source. Ne pas fabriquer des empreintes ou des icônes shiny en recolorant automatiquement les images normales : une ressource de remplacement devra être retrouvée dans une source autorisée ou produite spécifiquement, puis validée visuellement et documentée.

## Contrôle des bibliothèques alternatives déjà présentes dans le dépôt

- Le pack GameDataPacks Gen9 de footprints contient 649 images numérotées `0001.png` à `0649.png` (plus son fichier SHA256SUMS). Il ne couvre pas les IDs personnalisés Pokémon Z 899–1018.
- Le pack GameDataPacks Gen9 d'icônes PC contient des sprites normaux et shiny pour les espèces officielles 906–1025. Des fichiers existent donc pour les numéros 996, 998, 1015 et 1018, mais ils représentent les espèces officielles associées à ces numéros, pas Cherrilier, Gourmaus, Sudrasil ou Auretosk. Ils ne sont pas des remplacements acceptables.
- Le seul candidat d'empreinte Re:Union DX déjà classé dans `assets/pokemon/footprints/candidates/reunion-dx/` est `bagon/BAGON.png`, sans rapport démontré avec les créations Pokémon Z.
- Aucun substitut spécifique à Soundow, Gourmaus ou Sudrasil n'a été identifié dans ces bibliothèques alternatives.

**Décision de classement :** conserver ces packs alternatifs comme ressources distinctes, sans les associer aux créations originales sur la seule base d'un numéro de Pokédex identique. Une éventuelle ressource de remplacement doit être vérifiée visuellement et par identité d'espèce avant import.
