# Catalogue des créations originales des fangames — Pokémon Sunset Arise

Date de consolidation : 24 décembre 2026

Ce catalogue sépare les créations issues de Pokémon Z et de Pokémon Re:Union DX des 1 025 espèces officielles. Ce sont des **candidates originales à intégrer au catalogue de Sunset Arise**, pas encore des espèces intégrées au moteur ni des décisions définitives sur leur équilibrage ou leur Pokédex régional.

## Pokémon Z — 17 espèces originales

| Espèce | ID dans Pokémon Z | Évolution entrante depuis | État des battlers |
|---|---:|---|---|
| Cefireon | 899 | Évoli | 4/4 |
| Maidible | 900 | Mysdibule | 4/4 |
| Zippectre | 901 | Branette | 4/4 |
| Soundow | 902 | Audino | 4/4 |
| Cherrilier | 996 | Ceriflor | 4/4 ; deux formes PBS à mapper |
| Royaleon | 997 | Évoli | 4/4 |
| Gourmaus | 998 | Famignol | 4/4 ; deux formes PBS à mapper |
| Halcombate | 1007 | Brutalibré | 4/4 |
| Serdupla | 1008 | Séviper | 4/4 |
| Zanghoul | 1009 | Mangriff | 4/4 |
| Freyjynx | 1010 | Lippoutou | 4/4 |
| Fobeto | 1011 | Hypnomade | 4/4 |
| Constellar | 1012 | Séléroc ou Solaroc | 8 battlers ; deuxième série non expliquée |
| Luvourne | 1013 | Lovdisc | 4/4 |
| Marolier | 1014 | Simularbre | 4/4 |
| Sudrasil | 1015 | Simularbre | 2/4 ; shiny avant/dos non trouvé |
| Auretosk | 1018 | Aucun parent entrant déclaré | 4/4 |

- **17 espèces originales**, dont 16 avec une évolution entrante explicitement déclarée dans le PBS ; Auretosk n'a pas de parent entrant référencé.
- **70 battlers** sont présents et les 70 copies de bibliothèque ont été vérifiées.
- Les icônes PC/équipe, empreintes et sprites overworld propres à ces 17 créations n'ont pas été retrouvés dans les familles Pokémon Z actuellement importées. Cela ne prouve pas leur absence de l'archive source complète.
- Cherrilier et Gourmaus ont chacun deux formes PBS pour un seul quadruplet graphique identifié ; Constellar possède une seconde série suffixée `_1` à expliquer.

Détails : [POKEMON_Z_EXCLUSIVES_INDEX.md](POKEMON_Z_EXCLUSIVES_INDEX.md) et [REVUE_RESSOURCES_POKEMON_Z.md](REVUE_RESSOURCES_POKEMON_Z.md).

## Pokémon Re:Union DX — 11 candidates Paradoxe

Les catégories de `species.dat` et `pokemon.ebdx` ont été croisées. Dix entrées sont catégorisées `Paradoxe` dans les données d'espèces ; `IRONSNIPER` est ajouté à la liste candidate parce que ses données de combat le classent `Battle Paradox Pokemon`, malgré la catégorie `Dragon` dans `species.dat`.

1. SOUFFLEMIRACLE — Souffle Miracle
2. DANSEMIRAGE — Danse Mirage
3. REGNECROC — Règne Croc
4. CROQUEVENIN — Faufile Dard
5. CRETEVELOCE — Crête Véloce
6. GENOMEDEFER — Génome-de-fer
7. FORGE — Forge-de-fer
8. FAUXDEFER — Faux-de-fer
9. PLASMADEFER — Plasma-de-fer
10. IRONASSAULT — Assaut-de-fer
11. IRONSNIPER — Canon-de-fer

Couverture source constatée :
- 40 battlers : 9 candidates avec face/dos normal et shiny ; Génome-de-fer et Assaut-de-fer avec face/dos normaux seulement.
- 9 icônes PC normales, aucune icône PC shiny trouvée.
- 9 suiveurs normaux et 9 suiveurs shiny.
- 3 sprites supplémentaires dans `Characters/`, à identifier précisément.
- Aucune empreinte identifiée dans le dossier d'empreintes inspecté.

**70 fichiers** de ces 11 candidates ont été rangés dans la bibliothèque centrale, avec empreintes Git identiques à la source.

## Re:Union DX — 10 autres entrées personnalisées

Ces entrées apparaissent dans `species.dat` sous la catégorie `Jubilee`. Leur classification exacte (espèce, forme, évolution ou autre entrée technique) reste à confirmer ; elles sont conservées comme candidates distinctes des Paradoxes.

| Nom interne | Ressources source constatées |
|---|---|
| IRONFAREWELL | Face/dos normal et shiny, icône PC normale, suiveur normal/shiny |
| CLONEDEFER | Face normale uniquement |
| COUVETERREUR | Face normale uniquement |
| CROQUEVIE | Face normale uniquement |
| ECHODEFER | Face normale uniquement |
| BOBINEDEFER | Face normale uniquement |
| CRACHETOXINE | Face normale uniquement |
| RONGEFUREUR | Face normale uniquement |
| DENTDEFER | Face normale uniquement |
| EXPX24 | Face normale uniquement |

**16 fichiers** de ce lot ont été rangés dans la bibliothèque centrale et vérifiés. Une icône supplémentaire `FORGEDEFER.png` dans la source est un doublon strict de `FORGE.png` (même SHA Git) ; elle n'est pas dupliquée dans la bibliothèque.

### Bilan Re:Union DX

- **21 candidates personnalisées** au total : 11 candidates Paradoxe + 10 entrées de catégorie Jubilee.
- **86 fichiers** copiés et vérifiés dans la bibliothèque centrale (70 + 16).
- **87 chemins source** recensés si l'alias `FORGEDEFER.png` est compté ; 86 fichiers utiles distincts après dédoublonnage de cet alias.
- Les fichiers sont rangés, mais pas intégrés au moteur.

Détails et matrice : [REUNION_DX_ESPECES_PARADOX_ET_RESSOURCES.md](REUNION_DX_ESPECES_PARADOX_ET_RESSOURCES.md).

## Règles de sélection pour Sunset Arise

- Les créations originales de Pokémon Z et de Re:Union DX restent dans ce catalogue séparé des espèces officielles.
- Les créations de catégorie `Big Horn` liées à des franchises tierces sont tenues à part comme contenus crossover/personnages ; elles ne sont pas ajoutées automatiquement au Pokédex.
- **Gigamax est exclu** de Pokémon Sunset Arise : aucune forme Gigamax ne doit être ajoutée au catalogue du jeu ni comptée parmi les ressources à compléter.
- Une ressource présente n'est pas automatiquement validée visuellement, convertie, adaptée ou intégrée au moteur.

## Travaux de couverture restant à effectuer

1. Pokémon Z : rechercher/produire les icônes PC, empreintes et overworld des 17 créations ; résoudre Sudrasil shiny, Cherrilier, Gourmaus et Constellar.
2. Re:Union DX : rechercher/produire les shiny de Génome-de-fer et Assaut-de-fer, les icônes PC manquantes et leurs suiveurs.
3. Re:Union DX : compléter les huit entrées Jubilee qui n'ont qu'une face normale (plus les ressources manquantes des neuf entrées concernées).
4. Vérifier visuellement dimensions, directions, frames, animations et cohérence de chaque ressource avant toute conversion ou intégration.

## Pokémon Z — traduction des talents

La traduction française des **39 talents distincts** utilisés par les 17 espèces originales, avec leur association par espèce et les descriptions PBS traduites, est documentée ici : [POKEMON_Z_TALENTS_TRADUCTION_FR.md](POKEMON_Z_TALENTS_TRADUCTION_FR.md). Les identifiants techniques PBS sont conservés. Les effets personnalisés restent à confronter aux scripts avant intégration.

## Classement central par origine

Les fiches de classement des créations originales sont désormais regroupées sous [`creations-originales/`](creations-originales/README.md) :
- [`creations-originales/pokemon-z/`](creations-originales/pokemon-z/README.md) — matrice des 17 espèces Pokémon Z, état des battlers, icônes, candidats overworld, empreintes et liens vers les données/traductions.
- [`creations-originales/reunion-dx/`](creations-originales/reunion-dx/README.md) — 11 candidates Paradoxe et 10 entrées Jubilee, séparées avec leurs ressources et règles source/cible.

Les binaires ne sont pas déplacés : les emplacements actuels restent canoniques et les manifestes SHA conservent leur traçabilité. Cette étape crée un point d'entrée de bibliothèque organisé ; elle ne signifie pas que les espèces sont intégrées au moteur.
