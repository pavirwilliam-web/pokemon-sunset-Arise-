# Pokémon Re:Union DX — créations originales candidates

Ce sous-catalogue sépare les 11 candidates Paradoxe des 10 entrées Jubilee. Les données et ressources source sont conservées sous `assets/reunion-dx/`, les copies de bibliothèque sous `bibliotheque/01_POKEMON/fichiers/reunion-dx/`.

## 11 candidates Paradoxe

Souffle Miracle, Danse Mirage, Règne Croc, Faufile Dard, Crête Véloce, Génome-de-fer, Forge-de-fer, Faux-de-fer, Plasma-de-fer, Assaut-de-fer et Canon-de-fer.

La liste est l'union des catégories de `species.dat` et des étiquettes de combat de `pokemon.ebdx`. Les écarts de classification de Génome-de-fer, Assaut-de-fer et Canon-de-fer sont conservés dans le rapport source.

### Couverture graphique observée

- 40 battlers : 9 ensembles face/dos normal + shiny ; Génome-de-fer et Assaut-de-fer n'ont que face/dos normaux.
- 9 icônes PC normales ; 0 shiny PC pour les 11.
- 9 suiveurs normaux et 9 shiny ; Génome-de-fer et Assaut-de-fer absents.
- 3 chemins de Characters supplémentaires sont des doublons de followers par SHA, pas trois dessins supplémentaires.
- 0 empreinte identifiée.
- Les 72 chemins liés aux 11 Paradoxes sont copiés et SHA-vérifiés dans la bibliothèque.

**Génome-de-fer — règle de capture Sunset Arise :** le taux source Re:Union DX de 0 % décrit sa non-capturabilité dans le jeu d'origine. Dans Sunset Arise, Génome-de-fer sera capturable. Son taux cible reste à définir/équilibrer ; ne jamais recopier le 0 % source comme valeur cible.

## 10 entrées Jubilee — lot séparé

Éclat-de-fer (`IRONFAREWELL`), Chaos-de-fer (`CLONEDEFER`), Couve Terreur, Croque Vie, Echo-de-fer, Bobine-de-fer, Crache Toxine, Ronge Fureur, Dent-de-fer et EXP-X24.

Leur catégorie source `Jubilee` est connue, mais leur statut exact (espèce, forme, évolution ou autre entrée technique) doit être validé par les champs de données complets avant de les classer définitivement comme Pokémon jouables.

- Éclat-de-fer : 7 ressources repérées (battlers face/dos normaux et shiny, icône PC normale, suiveur normal/shiny).
- Les 9 autres : un battler face normal chacun dans les chemins examinés.
- Les 167 ressources du manifeste global Re:Union couvrent 94 espèces personnalisées au total, pas seulement les 21 candidates de ce sous-catalogue.

## Références canoniques

- [Audit détaillé Paradoxe et ressources](../../REUNION_DX_ESPECES_PARADOX_ET_RESSOURCES.md)
- [Index Paradoxe JSON](../../REUNION_DX_PARADOX_INDEX.json)
- [Audit complet des espèces personnalisées](../../REUNION_DX_CUSTOM_SPECIES_AUDIT.md)
- [Validation d'images](../../REUNION_DX_CUSTOM_SPECIES_IMAGE_VALIDATION.md)
- [Catalogue transversal](../../CATALOGUE_CREATIONS_ORIGINALES_FANGAMES.md)

## Emplacements physiques canoniques

- Sources : `assets/reunion-dx/library/Graphics/`
- Copies bibliothèque : `bibliotheque/01_POKEMON/fichiers/reunion-dx/Graphics/`
- Manifeste global : `REUNION_DX_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json`

Le workflow a déclaré 167/167 images lisibles et copies identiques. Cela valide l'intégrité binaire, pas le cadrage, l'apparence, la compatibilité d'animation ou l'intégration au moteur.

## Règles de sélection

- Conserver les 11 candidates Paradoxe et les 10 entrées Jubilee séparées.
- Ne pas transformer le taux de capture source de Génome-de-fer (0 %) en règle de Sunset Arise.
- Aucune forme Gigamax n'est sélectionnée ni à compléter.
- Aucune des ressources listées ici n'est déclarée intégrée au moteur de Sunset Arise.

## Revue des ressources du lot Jubilee

Le manifeste global des ressources Re:Union DX a été filtré pour isoler les dix entrées Jubilee. Le nouveau [manifeste de revue Jubilee](../../fichiers/reunion-dx/REUNION_DX_JUBILEE_GRAPHICS_REVIEW_MANIFEST.json) contient **17 fichiers**, tous déclarés identiques à leur source par SHA-256.

| Entrée | Battlers | Icône PC | Suiveur | Autre |
|---|---:|---:|---:|---|
| Éclat-de-fer (`IRONFAREWELL`) | 4 (face/dos normal + shiny) | 1 | normal + shiny | — |
| Chaos-de-fer (`CLONEDEFER`) | 1 face normal | — | — | `CHAOSDEFER.png` (Characters, mapping à confirmer) |
| Couve Terreur (`COUVETERREUR`) | 1 face normal | — | — | — |
| Croque Vie (`CROQUEVIE`) | 1 face normal | — | — | — |
| Echo-de-fer (`ECHODEFER`) | 1 face normal | — | — | — |
| Bobine-de-fer (`BOBINEDEFER`) | 1 face normal | — | — | — |
| Crache Toxine (`CRACHETOXINE`) | 1 face normal | — | — | — |
| Ronge Fureur (`RONGEFUREUR`) | 1 face normal | — | — | — |
| Dent-de-fer (`DENTDEFER`) | 1 face normal | — | — | — |
| EXP-X24 (`EXPX24`) | 1 face normal | — | — | — |

**Bilan graphique :** 13 battlers, 1 icône PC, 2 suiveurs et 1 sprite Characters. Les neuf entrées autres qu'Éclat-de-fer n'ont pas encore une couverture combat complète ; seule Éclat-de-fer possède ici une série complète de battlers et un duo de suiveurs. Chaos-de-fer a un sprite Characters supplémentaire, mais son rôle précis n'est pas encore confirmé.

La catégorie source Jubilee et la présence de ressources ne suffisent pas à décider si une entrée est un Pokémon jouable, une forme, une évolution ou une création de crossover. Le classement reste en revue et ne les ajoute pas automatiquement aux 28 espèces du registre jouabilité.
**Réconciliation de la catégorie source :** l'extraction de `species.dat` a aussi repéré une entrée officielle, `TOGEKISS`, étiquetée `Jubilee`. Elle ne fait pas partie des dix créations additionnelles du manifeste `additional_original_species` et n'est donc pas ajoutée au lot de créations originales. Le dossier de données la consigne séparément comme entrée de catégorie non candidate.
Le premier lot d'import historique ne contenait que 16 fichiers Jubilee. Le manifeste global élargi de 167 ressources révèle aussi `Graphics/Characters/CHAOSDEFER.png`, associé à `CLONEDEFER` ; il porte le total de la revue Jubilee à 17 fichiers. Ce sprite Characters est donc une ressource supplémentaire repérée dans l'inventaire global, pas un fichier à ajouter artificiellement au manifeste initial de 86 éléments.
## Dossiers de données décodées

- [Dossiers de jouabilité — synthèse Markdown](../../CUSTOM_SPECIES_PLAYABILITY_DOSSIERS.md) — 11 Paradoxes, 10 créations Jubilee examinées séparément et exclusion des entrées non candidates.
- [Dossiers JSON complets](../../CUSTOM_SPECIES_PLAYABILITY_DOSSIERS.json) — données sources décodées, statistiques, types, talents, attaques, capacités, métadonnées et limites par entrée.
## Audits transversaux complémentaires

- [Compatibilités CT des 28 espèces personnalisées](../../CUSTOM_SPECIES_TM_COMPATIBILITY.md).
- [Audit des capacités signature et mécaniques personnalisées](../../CUSTOM_SPECIES_SIGNATURE_MOVES_AUDIT.md).
- [Validation des 167 ressources graphiques Re:Union DX](../../REUNION_DX_CUSTOM_SPECIES_IMAGE_VALIDATION.md) — intégrité et lisibilité des copies, pas validation visuelle en jeu.
