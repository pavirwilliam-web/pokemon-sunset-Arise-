# Pokémon Z — créations originales (17 espèces)

Ce dossier est la porte d'entrée documentaire des 17 espèces inédites de Pokémon Z. Les binaires restent dans les emplacements de bibliothèque vérifiés indiqués ci-dessous ; ce dossier centralise leurs fiches, états et liens sans créer de copies supplémentaires non manifestées.

## Espèces

| ID Z | Nom | Battlers face/dos normal + shiny | Icône PC normale | Icône PC shiny | Overworld / suiveur | Empreinte |
|---:|---|---|---|---|---|---|
| 899 | Cefireon | 4/4 | oui | oui | candidats à vérifier | non identifiée |
| 900 | Maidible | 4/4 | oui | oui | candidat à vérifier | non identifiée |
| 901 | Zippectre | 4/4 | oui | oui | candidat à vérifier | non identifiée |
| 902 | Soundow | 4/4 | oui | non | candidat à vérifier | non identifiée |
| 996 | Cherrilier | 4/4 | oui | oui | candidats à vérifier ; formes non mappées | non identifiée |
| 997 | Royaleon | 4/4 | oui | oui | candidats à vérifier | non identifiée |
| 998 | Gourmaus | 4/4 | oui | non | candidat à vérifier ; formes non mappées | non identifiée |
| 1007 | Halcombate | 4/4 | oui | oui | candidats à vérifier | non identifiée |
| 1008 | Serdupla | 4/4 | oui | oui | candidats à vérifier | non identifiée |
| 1009 | Zanghoul | 4/4 | oui | oui | candidats à vérifier | non identifiée |
| 1010 | Freyjynx | 4/4 | oui | oui | candidats à vérifier | non identifiée |
| 1011 | Fobeto | 4/4 | oui | oui | candidats à vérifier | non identifiée |
| 1012 | Constellar | 8 battlers ; série _1 à identifier | oui | oui | candidats à vérifier ; série _1 à mapper | non identifiée |
| 1013 | Luvourne | 4/4 | oui | oui | candidats à vérifier | non identifiée |
| 1014 | Marolier | 4/4 | oui | oui | candidats à vérifier | non identifiée |
| 1015 | Sudrasil | face/dos normaux seulement ; shiny manquants | oui | non | candidat à vérifier | non identifiée |
| 1018 | Auretosk | 4/4 | oui | oui | candidats à vérifier | non identifiée |

Les 33 icônes (17 normales + 16 shiny) ont une copie centrale vérifiée dans le manifeste ; le rapport d'index antérieur indiquait 14/17 shiny. Cette matrice doit être réconciliée avant toute déclaration de complétude : les trois absences signalées sont Soundow, Gourmaus et Sudrasil, donc le total attendu à vérifier est **14/17 shiny**, pas 16/17. La présence de 33 chemins manifestés ne prouve pas à elle seule 17 icônes shiny : contrôler les entrées exactes du manifeste.

## Données et traduction

- [Index espèces exclusives](../../POKEMON_Z_EXCLUSIVES_INDEX.md)
- [Dossiers de jouabilité des espèces personnalisées](../../CUSTOM_SPECIES_PLAYABILITY_DOSSIERS.md)
- [Traduction française des talents Pokémon Z](../../POKEMON_Z_TALENTS_TRADUCTION_FR.md)
- [Catalogue transversal des créations originales](../../CATALOGUE_CREATIONS_ORIGINALES_FANGAMES.md)
- [Revue détaillée des battlers](../../REVUE_RESSOURCES_POKEMON_Z.md)

## Emplacements physiques canoniques

- Battlers source : `assets/pokemon-z/pokemon/battlers/`
- Battlers bibliothèque : `bibliotheque/01_POKEMON/fichiers/pokemon-z/battlers/`
- Icônes source : `assets/pokemon-z/items/Icons/`
- Icônes bibliothèque : `bibliotheque/01_POKEMON/fichiers/pokemon-z/icons/`
- Candidats characters/followers : `assets/pokemon-z/pokemon/characters/` et `bibliotheque/01_POKEMON/fichiers/pokemon-z/characters/` (mapping individuel à vérifier).

Les 70 battlers et leurs copies bibliothèque ont été déclarés identiques dans le rapport d'audit. Les icônes sont tracées par `POKEMON_Z_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json`. Ne pas compter les sprites characters comme suiveurs animés validés tant que directions, frames, taille et correspondance de forme ne sont pas inspectées.

## État de validation

- Données PBS des 17 espèces : présentes dans les sources importées ; fiches détaillées à vérifier contre les sources structurées.
- Talents : traduction documentaire déposée ; effets runtime non vérifiés, car les scripts/plugins d'effets ne sont pas dans le périmètre de données importé.
- Battlers : copies vérifiées, validation visuelle et des formes encore requise.
- Icônes PC : manifestées ; réconcilier le décompte par shiny avant clôture.
- Overworld/followers : candidats présents dans les extractions, mais aucune espèce n'est encore déclarée animée et validée.
- Empreintes : 0/17 identifiée.
- Gigamax : exclu.
