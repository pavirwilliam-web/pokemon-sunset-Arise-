# Revue des battlers extraits de Pokémon Z

Date du contrôle : 22 décembre 2026  
Source canonique : `assets/pokemon-z/pokemon/battlers/`  
Copie bibliothèque : `bibliotheque/01_POKEMON/fichiers/pokemon-z/battlers/`

## Résultat du rangement

- **5 659 PNG** dans la source Pokémon Z.
- **5 659/5 659** copies physiques vérifiées dans la bibliothèque après synchronisation GitHub Actions.
- Destination de bibliothèque : `bibliotheque/01_POKEMON/fichiers/pokemon-z/battlers/`.
- Manifeste de traçabilité : `bibliotheque/INVENTAIRE_COPIES_PHYSIQUES.json` (chemin source, chemin copié, taille et SHA-256 pour chaque fichier).
- Les originaux restent conservés dans `assets/pokemon-z/pokemon/battlers/`.

Exécution de synchronisation : workflow `Synchroniser les fichiers physiques de la bibliothèque`, run **51172712983**, conclusion **success**. Total global du manifeste de copies après cette opération : **18 283 fichiers**, aucune racine source manquante.

## Contenu réellement constaté

Le manifeste source Pokémon Z classe ces 5 659 fichiers dans un seul groupe : `pokemon`. Il s'agit exclusivement de fichiers PNG.

- Identifiants numériques de battlers observés : **000 à 1018**.
- Identifiants absents de cette plage attendue jusqu'à 1025 : **1019, 1020, 1021, 1022, 1023, 1024 et 1025**.
- Des variantes supplémentaires existent pour certains identifiants, avec des suffixes et des fichiers numérotés `_1`, `_2`, etc.
- Ressources non assimilables directement à une espèce : `egg.png`, `eggCracks.png`, `substitute.png`, `substitute_back.png` et `trainer024-2.png`. Elles doivent rester identifiées comme ressources auxiliaires, pas comme Pokémon.

## Convention de nommage à contrôler

Les suffixes observés comprennent notamment :

| Suffixe | Interprétation de travail |
|---|---|
| aucun | battler standard |
| `b` | vue arrière |
| `s` | variante shiny |
| `sb` | variante shiny arrière |
| `f`, `fb`, `fs`, `fsb` | variantes femelles et combinaisons correspondantes |
| `_1`, `_2`, etc. | fichiers additionnels pour un identifiant ; forme exacte à identifier |

Cette table est une **hypothèse de lecture des noms**, pas une certification. Il faudra confirmer la convention avec le format de Pokémon Z / Pokémon Essentials et inspecter les images avant d'associer automatiquement un fichier à une forme officielle.

## Premier tri pour enrichir la base de données

### À conserver comme candidats prioritaires
- Les vues avant et arrière normales.
- Les variantes shiny correspondantes.
- Les variantes femelles lorsqu'elles existent.
- Les fichiers additionnels `_1`, `_2`, etc., tant que leur rôle n'est pas identifié.

### À conserver dans les ressources auxiliaires
- Œufs et fissures d'œuf.
- Substituts face et dos.
- Sprite de dresseur.

### À ne pas déclarer comme validé à ce stade
- Aucun fichier n'est encore déclaré conforme au standard visuel pixel-art Génération 5.
- Aucune animation ne doit être considérée comme fonctionnelle simplement parce que son PNG est présent : les dimensions très variables indiquent notamment des planches/spritesheets à décoder.
- Aucune forme alternative ne doit être rattachée automatiquement à une espèce sur la seule base d'un suffixe ou d'un numéro de fichier.
- Les identifiants 1019–1025 ne sont pas couverts par ce lot.

## Conclusion

Les 5 659 fichiers Pokémon Z sont désormais physiquement rangés dans la rubrique Pokémon de la bibliothèque et traçables individuellement. Ils constituent un **lot de candidats à examiner**, pas une base déjà validée. La prochaine étape utile est de décoder la structure des planches, confirmer la convention de nommage, puis produire une matrice espèce + forme + vue + shiny/femelle avant de sélectionner les ressources à intégrer dans la base de données.


## Filtrage des espèces originales/exclusives — 23 décembre 2026

Comparaison automatisée du PBS Pokémon Z avec la référence officielle PokéAPI épinglée au commit `acf7a9d3a061c6865648e8dc6ce970ae664962fc`.

- 1 018 entrées PBS analysées.
- **17 espèces originales/exclusives** identifiées par leur nom interne absent du Pokédex officiel.
- 1 000 espèces officielles exclues du lot Pokémon Z.
- Nidoran femelle/mâle normalisés comme espèces officielles malgré leurs noms internes particuliers.
- Missingno (5 fichiers) exclu du Pokédex original et conservé comme ressource auxiliaire.
- **70 fichiers battlers** associés aux 17 espèces ; les 70 copies bibliothèque ont une empreinte SHA-256 identique à la source.

| ID Pokémon Z | Espèce originale | Fichiers battlers | Couverture actuelle |
|---:|---|---:|---|
| 899 | Cefireon | 4 | front/dos normaux et shiny |
| 900 | Maidible | 4 | front/dos normaux et shiny |
| 901 | Zippectre | 4 | front/dos normaux et shiny |
| 902 | Soundow | 4 | front/dos normaux et shiny |
| 996 | Cherrilier | 4 | front/dos normaux et shiny ; deux formes PBS à vérifier |
| 997 | Royaleon | 4 | front/dos normaux et shiny |
| 998 | Gourmaus | 4 | front/dos normaux et shiny ; deux formes PBS à vérifier |
| 1007 | Halcombate | 4 | front/dos normaux et shiny |
| 1008 | Serdupla | 4 | front/dos normaux et shiny |
| 1009 | Zanghoul | 4 | front/dos normaux et shiny |
| 1010 | Freyjynx | 4 | front/dos normaux et shiny |
| 1011 | Fobeto | 4 | front/dos normaux et shiny |
| 1012 | Constellar | 8 | front/dos normaux et shiny ; variantes _1 non expliquées |
| 1013 | Luvourne | 4 | front/dos normaux et shiny |
| 1014 | Marolier | 4 | front/dos normaux et shiny |
| 1015 | Sudrasil | 2 | front/dos normaux ; shiny absent |
| 1018 | Auretosk | 4 | front/dos normaux et shiny |

Index détaillé :
- `POKEMON_Z_EXCLUSIVES_INDEX.md`
- `POKEMON_Z_EXCLUSIVES_INDEX.json`
- `POKEMON_Z_EXCLUSIVES_FILES.csv`
- Données PBS structurées : `bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z/POKEMON_Z_EXCLUSIVE_SPECIES_DATA.json`

## Protagonistes Pokémon Z

Le PBS metadata déclare six slots jouables A–F, avec les sprites dresseur `trchar000` à `trchar005` et leurs variantes de déplacement. Des fichiers portant certains de ces noms existent dans les packs Re:Union DX et VanillaSunshine déjà présents, mais leurs empreintes diffèrent : ils ne sont donc **pas considérés comme les binaires Pokémon Z confirmés**. Les versions exactes de l'archive Pokémon Z restent à récupérer ou à comparer avant intégration.

## Importation restante propre aux espèces originales

- Récupérer les deux battlers shiny de Sudrasil s'ils existent dans la source.
- Vérifier les variantes distinctes de Cherrilier et Gourmaus.
- Identifier le rôle des variantes Constellar suffixées `_1`.
- Compléter les ressources graphiques additionnelles propres aux 17 espèces (icônes, empreintes, followers/overworld, animations) uniquement lorsqu'elles sont identifiées comme telles.
- Récupérer les versions exactes des sprites des six protagonistes ; ne pas substituer automatiquement des fichiers de même nom provenant d'autres packs.

- Les 5 659 battlers du lot source restent conservés dans l'archive de provenance pour traçabilité ; l'index de sélection ne retient que les 17 espèces originales. Aucun battler officiel n'est supprimé de l'archive source ni ajouté à la sélection Pokémon Z exclusive.


## Évolutions originales et formes — vérification PBS du 24 décembre 2026

Rapprochement effectué sur les champs `Evolutions=` de l'ensemble du fichier PBS `pokemon.txt`. Les relations suivantes sont explicitement déclarées par le jeu :

| Nouvelle espèce | Pokémon d'origine | Méthode déclarée |
|---|---|---|
| Cefireon | Évoli | Objet `PLUMAEOLICA` |
| Royaleon | Évoli | Objet `PELUCAREGIA` |
| Maidible | Mysdibule (Mawile) | Niveau 45 |
| Zippectre | Branette | Niveau 40 |
| Soundow | Nanméouïe (Audino) | Niveau 40 |
| Cherrilier | Ceriflor (Cherrim) | Niveau 32 |
| Gourmaus | Famignol (Maushold) | Niveau 38 |
| Halcombate | Brutalibré (Hawlucha) | Niveau 55 |
| Serdupla | Séviper | Niveau 52 |
| Zanghoul | Mangriff (Zangoose) | Niveau 52 |
| Freyjynx | Lippoutou (Jynx) | Niveau 65 |
| Fobeto | Hypnomade (Hypno) | Niveau 65 |
| Constellar | Séléroc (Lunatone) ou Solaroc (Solrock) | Présence de l'autre espèce dans l'équipe |
| Luvourne | Lovdisc (Luvdisc) | Niveau 60 |
| Marolier | Simularbre (Sudowoodo) | Niveau 65 |
| Sudrasil | Simularbre (Sudowoodo) | Niveau 70 |
| Auretosk | Aucun parent référencé | Aucune évolution entrante trouvée dans le PBS |

**Résultat : 16/17** espèces originales ont une évolution entrante explicitement déclarée depuis un Pokémon existant. Auretosk est la seule sans parent référencé dans les champs `Evolutions=` de ce PBS ; elle reste une création originale, mais son origine doit rester non déterminée.

### Formes à ne pas confondre avec les espèces

- Cherrilier déclare deux formes PBS : `Overcast Form` et `Sunshine Form`. Pourtant, un seul quadruplet de battlers (face/dos normal et shiny) est actuellement indexé. Le partage éventuel des sprites entre formes n'est pas validé.
- Gourmaus déclare deux formes PBS : `Familia de cuatro` et `Familia de tres`. Un seul quadruplet de battlers est indexé ; le mapping graphique des deux formes reste à vérifier.
- Constellar ne déclare pas de `FormNames` dans son bloc PBS, mais possède deux séries de quatre battlers : `1012.png`, `1012b.png`, `1012s.png`, `1012sb.png` et les mêmes fichiers suffixés `_1`. Les deux séries sont physiquement présentes et différentes par taille/empreinte ; leur signification exacte n'est pas documentée dans le PBS consulté. Ne pas les baptiser forme alternative ou Méga sans preuve.
- Les 16 autres espèces ont un quadruplet de battlers normal/shiny avant/arrière, tandis que Sudrasil n'a que les deux battlers normaux. Ces constats concernent les fichiers de combat, pas encore les icônes PC, empreintes ou overworld.

Aucune relation d'évolution ni forme n'a été inventée pour compléter le tableau.


## Ressources complémentaires des 17 créations — 24 décembre 2026

Le lot Pokémon Z contient 70 battlers correspondant aux 17 espèces exclusives. Ces 70 fichiers existent dans `assets/pokemon-z/pokemon/battlers/` et dans `assets/pokemon-z/interface/Battlers/` ; les SHA Git sont identiques pour les 70 fichiers. Les 70 copies de la bibliothèque centrale sont elles aussi déjà vérifiées.

La recherche ciblée dans les autres familles importées de `assets/pokemon-z/` n'a retrouvé aucun fichier correspondant à ces 17 espèces pour les icônes PC/équipe, les empreintes, les followers/overworld ou les sprites de terrain. Ces catégories sont donc **non trouvées dans le lot importé**, et doivent rester listées comme ressources à récupérer/rechercher ; cela ne prouve pas leur absence de l'archive originale complète.

Rappel des points à résoudre :
- Sudrasil : deux sprites shiny de combat manquants dans le lot importé.
- Cherrilier : deux formes PBS, un seul quadruplet de battlers indexé.
- Gourmaus : deux formes PBS, un seul quadruplet de battlers indexé.
- Constellar : deuxième série complète de quatre fichiers `_1` au dessin visuellement distinct ; aucune forme correspondante n'est déclarée dans le PBS consulté.
- Auretosk : création originale sans parent d'évolution entrant référencé dans le PBS.
- Les 16 autres espèces ont une évolution entrante explicitement déclarée ; voir le tableau des parents et méthodes dans `POKEMON_Z_EXCLUSIVES_INDEX.md`.


## Recherche croisée des ressources manquantes dans les autres packs importés — 24 décembre 2026

Une recherche par nom interne exact a été effectuée pour les 17 créations Pokémon Z dans les autres familles de ressources déjà présentes dans le dépôt :

| Famille inspectée | Fichiers physiques | Correspondance par nom interne |
|---|---:|---:|
| `assets/pokemon/battle/` | 6 728 | aucune |
| `assets/pokemon/box/` | 5 969 | aucune |
| `assets/pokemon/footprints/` | 652 | aucune |
| `assets/pokemon/overworld/` | 2 728 | aucune |
| `assets/pokemon/showdown/` | 6 352 | aucune |
| `assets/characters/overworld/` | 1 070 | aucune |
| Re:Union DX `Graphics/Pokemon/` | 4 072 | aucune |
| Re:Union DX `Graphics/Characters/` | 4 230 | aucune |
| Pokémon Z `world/Characters/` | 66 | aucune |

**Conclusion limitée au dépôt actuellement importé :** aucun sprite PC/équipe, aucune empreinte, aucun follower/overworld ni autre ressource portant le nom interne des 17 créations n'a été retrouvé en dehors des battlers Pokémon Z déjà recensés. Les dossiers inspectés ne prouvent pas l'absence de ces ressources dans les archives originales complètes ou sur d'autres sources autorisées.

Les besoins restent donc ouverts : icônes PC/équipe, empreintes et sprites overworld pour les 17 espèces ; shiny face/dos de Sudrasil ; mapping de formes Cherrilier/Gourmaus et deuxième série Constellar.
