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
