# Extraction ciblée — protagonistes Pokémon Z

- Ressources protagonistes uniques importées/identiques : **36/42**
- Ressources manquantes ou ambiguës : **6**

- boy_dive_offset — missing — aucun chemin trouvé
- girl_dive_offset — missing — aucun chemin trouvé
- boy_dive_offset1 — missing — aucun chemin trouvé
- girl_dive_offset1 — missing — aucun chemin trouvé
- boy_dive_offset2 — missing — aucun chemin trouvé
- girl_dive_offset2 — missing — aucun chemin trouvé

Les fichiers existants différents ne sont jamais écrasés. Les chemins source sont conservés.

## Vérification complémentaire des fichiers de la bibliothèque

Le répertoire source exact est :

`assets/pokemon-z/characters/targeted-extraction/Pokemon Z v2.19/Graphics/Characters/`

Contrôle des 67 entrées du répertoire :

- **31 PNG** liés aux Pokémon originaux (numéros d'espèces et alias) : traités dans la catégorie `01_POKEMON`, pas dans le lot protagonistes.
- **36 PNG** de personnages humains : les 36 fichiers attendus sont présents dans la source et dans la bibliothèque Personnages.
- Les **36/36 SHA-1 GitHub** des copies correspondent à la source dans `fichiers/pokemon-z/targeted-extraction/...`.
- Les mêmes **36/36** existent également dans `fichiers/pokemon-z-characters/targeted-extraction/...`; les deux destinations de bibliothèque sont identiques entre elles.

### Composition des 36 fichiers présents

| Famille | Fichiers | Total |
|---|---|---:|
| Vélo | `boy_bike`, `girl_bike` et suffixes 1/2 | 6 |
| Course | `boy_run`, `girl_run` et suffixes 1/2 | 6 |
| Surf | `boy_surf_offset`, `girl_surf_offset` et suffixes 1/2 | 6 |
| Pêche | `boy_fish_offset`, `girl_fish_offset` et suffixes 1/2 | 6 |
| Pêche en surf | `boy_fishsurf_offset`, `girl_fishsurf_offset` et suffixes 1/2 | 6 |
| Sprites de dresseurs | `trchar000.png` à `trchar005.png` | 6 |
| **Total présent** | | **36** |

Les six absents sont précisément les variantes de plongée : `boy_dive_offset`, `girl_dive_offset`, `boy_dive_offset1`, `girl_dive_offset1`, `boy_dive_offset2`, `girl_dive_offset2`.

**État à ne pas confondre :** 36/42 signifie que les fichiers demandés ont été retrouvés et que les copies sont identiques ; cela ne certifie ni le rendu visuel, ni le découpage des poses, ni le raccordement aux contrôles de déplacement de Sunset Arise. Les deux chemins de bibliothèque sont conservés pour l'instant ; ils sont des doublons binaires exacts, pas deux lots de ressources différents.
