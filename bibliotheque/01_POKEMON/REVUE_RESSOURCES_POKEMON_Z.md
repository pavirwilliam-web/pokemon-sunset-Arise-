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
