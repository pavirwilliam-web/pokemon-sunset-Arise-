# Audit d’intégrité des copies physiques de la bibliothèque

Audit comparant chaque entrée de INVENTAIRE_COPIES_PHYSIQUES.json à son fichier source et à sa copie physique. Les empreintes SHA-256 sont recalculées.

- Entrées examinées : **32902**
- Sources absentes : **0**
- Copies bibliothèque absentes : **0**
- Écarts de taille ou SHA-256 : **0**

## Pokémon Royal

- Fichiers Royal inventoriés : **1175**
- Candidats d’interface : **1141**
- Ressources exclues (fonds/sols/plateformes de combat) archivées séparément : **32**
- Écrans titre exclus et archivés séparément : **2**

## Répartition par rubrique

- 01_POKEMON : **5660**
- 02_PERSONNAGES : **3850**
- 03_INTERFACE : **7877**
- 04_TILESETS : **339**
- 06_OBJETS : **5788**
- 07_AUDIO : **2565**
- 08_EFFETS_VISUELS : **6784**
- 09_DONNEES_ET_MECANIQUES : **39**

## Racines sources absentes du mapping

- assets/reunion-dx/staging/02_PERSONNAGES_PNJ
- assets/reunion-dx/staging/04_ENVIRONNEMENT_TILESETS

## Fichiers sources absents

- Aucun.

## Copies physiques absentes

- Aucun.

## Fichiers dont le contenu diffère

- Aucun.

L’audit vérifie la fidélité des copies inventoriées ; il ne juge pas leur qualité artistique, leur compatibilité moteur ni l’exhaustivité de la source d’origine.


## Import postérieur à cet audit — 24 décembre 2026

Après l'audit SHA-256 de 32 902 copies ci-dessus, 401 fichiers d'environnements de combat ont été ajoutés à `04_TILESETS/fichiers/environnements-combat/`. Ils ont été créés dans l'arborescence Git en réutilisant les blobs sources existants : le SHA Git de chaque copie est donc identique à celui de sa source. Ce lot supplémentaire n'est pas présenté comme un nouveau recalcul SHA-256 de l'ensemble de la bibliothèque. Son inventaire est dans [ENVIRONNEMENTS_COMBAT_IMPORT.json](04_TILESETS/ENVIRONNEMENTS_COMBAT_IMPORT.json).

Le total physique connu passe ainsi à 33 303 fichiers (32 902 de l'ancien audit + 401 nouveaux). Les originaux `assets/` sont inchangés.
