# Revue des animations de combat Pokémon Z

Contrôle du lot graphique déjà importé dans le dépôt — 22 décembre 2026.

## Résultat de l'inventaire

Le manifeste `assets/pokemon-z/IMPORT_MANIFEST.json` contient **12 fichiers** dans la famille `battle`. Les 12 sont présents dans l'inventaire des copies physiques et rangés sous :

`bibliotheque/08_EFFETS_VISUELS/fichiers/pokemon-z-battle/`

| Fichier source | Dimensions | Taille |
|---|---:|---:|
| `GEN8- PyroBall.png` | 960 × 768 | 37 983 o |
| `PRAS- Crafty Shield.png` | 960 × 192 | 1 632 o |
| `PRAS- Electro Ball.png` | 960 × 572 | 6 440 o |
| `PRAS- Energy Ball.png` | 960 × 572 | 6 631 o |
| `PRAS- Guillotine BG.png` | 512 × 384 | 1 540 o |
| `PRAS- Guillotine.png` | 384 × 192 | 884 o |
| `PRAS- Gyro Ball.png` | 960 × 192 | 3 964 o |
| `PRAS- Quiver Dance.png` | 960 × 192 | 1 415 o |
| `PRAS- Shadow Ball.png` | 960 × 192 | 6 094 o |
| `PRAS- Weatherball.png` | 960 × 1344 | 25 201 o |
| `scratchbattle.png` | 960 × 960 | 11 402 o |
| `shadowball.png` | 960 × 960 | 101 938 o |

## Contrôle des doublons exacts

Comparaison des empreintes SHA-256 issues de `bibliotheque/INVENTAIRE_COPIES_PHYSIQUES.json` :

- **12 empreintes uniques sur 12 fichiers** dans le lot Pokémon Z : aucun doublon binaire exact interne.
- Comparaison avec les **13 autres fichiers** de ressources d'animations/combats déjà recensés dans l'inventaire (dont `assets/pokemon/battle/`) : aucun partage d'empreinte exacte avec les 12 fichiers Pokémon Z.
- Les deux fichiers `PRAS- Shadow Ball.png` et `shadowball.png` ont des noms proches, mais leurs tailles sont différentes (6 094 o contre 101 938 o) et leurs SHA-256 sont distincts : **ils ne doivent pas être fusionnés ni supprimés**.

## Limite importante : fichiers graphiques ≠ animations complètes vérifiées

Le manifeste d'import donne une seule image PNG par entrée et indique `frames: 1`. Cela ne permet pas de certifier que les animations sont complètes, correctement découpées en cellules, ni reliées à leurs séquences d'affichage, timings, sons ou IDs de mouvements. Certaines images peuvent être des planches/spritesheets, des fonds ou des éléments d'animation.

Pour valider le fonctionnement complet, il faut retrouver dans le dépôt les données et scripts source qui référencent les animations (par exemple la base d'animations de combat et les définitions des mouvements). L'audit graphique actuel ne prouve pas que toutes les animations du jeu source ont été extraites.

## Décision de conservation

- Conserver les 12 fichiers et leurs variantes.
- Ne supprimer aucun fichier sur la base d'un nom similaire.
- Conserver les chemins sources et empreintes SHA-256 dans l'inventaire physique.
- Compléter l'audit dès que les données/scripts source présents dans le dépôt auront été localisés.
