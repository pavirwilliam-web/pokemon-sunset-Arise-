# Re:Union DX — réconciliation staging / bibliothèque source

- Fichiers dans le staging : **19171**
- Fichiers déjà importés dans la bibliothèque source : **18490**
- Fichiers exclus par la politique UI : **681**
- Fichiers manquants : **0**
- Différences SHA-256 / taille : **0**
- Total pris en compte : **19171/19171**

## Détail par catégorie

| Catégorie | Staging | Importés | Exclus par politique | Manquants |
|---|---:|---:|---:|---:|
| 01_POKEMON | 4122 | 4121 | 1 | 0 |
| 02_PERSONNAGES_PNJ | 4416 | 4416 | 0 | 0 |
| 03_OBJETS | 990 | 989 | 1 | 0 |
| 04_ENVIRONNEMENT_TILESETS | 569 | 569 | 0 | 0 |
| 06_INTERFACE | 635 | 0 | 635 | 0 |
| 07_COMBATS_EFFETS | 8439 | 8395 | 44 | 0 |

## Confirmation des ressources environnement
- **569 tilesets/autotiles** sont déjà présents dans la bibliothèque source et référencés dans bibliotheque/04_TILESETS/REUNION_DX_IMPORT_INDEX.csv.
- Aucun binaire n'est recopié dans les dossiers de catégories : le chemin source est conservé pour éviter les doublons.

## Politique
- Les 681 ressources UI restent exclues de la bibliothèque source car Pokémon Z est la source UI retenue pour Sunset Arise.
- Elles restent toutefois conservées dans le staging, avec leurs empreintes.
- Aucun fichier n'est supprimé, déplacé ou écrasé par ce workflow.
