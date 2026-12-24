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

Le manifeste contient **33 chemins** : 17 icônes normales et 14 espèces avec icône shiny (14/17), plus deux variantes supplémentaires pour Constellar (`icon1012_1.png` et `icon1012s_1.png`). Les icônes shiny absentes sont celles de Soundow, Gourmaus et Sudrasil. Les 33 copies sont déclarées identiques à leur source dans le manifeste.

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
## Fiches détaillées des 17 espèces

- [Fiches de données source des 17 espèces](FICHES_DONNEES_17_ESPECES.md) — types, statistiques, talents, attaques par niveau, capacités de reproduction, formes, évolutions, taux source, groupes d'œufs et état des ressources.
- Les compatibilités CT ne sont pas présentes dans le JSON structuré utilisé pour ces fiches ; elles restent à importer depuis l'audit PBS des CT. Ne pas confondre le champ `Compatibility` (groupes d'œufs) avec les CT.
## Règle des icônes PC/équipe

La règle générale pour dériver une icône depuis un battler de face lorsqu'une icône source manque est documentée dans [REGLE_ICONES_DERIVEES_CREATIONS_PERSONNALISEES.md](../../REGLE_ICONES_DERIVEES_CREATIONS_PERSONNALISEES.md). Les 17 icônes normales Pokémon Z existantes sont déjà présentes et validées : elles ne doivent pas être remplacées. Les éventuelles icônes shiny absentes ne doivent pas être inventées.
## Compatibilités CT

- La matrice PBS des CT compatibles pour les 17 espèces est intégrée aux [fiches détaillées](FICHES_DONNEES_17_ESPECES.md).
- [Rapport d'audit des 108 CT Pokémon Z](../../../09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z/RAPPORT_AUDIT_CT_INTERNE.md) et [matrice JSON par espèce](../../../09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z/POKEMON_Z_EXCLUSIVE_TM_COMPATIBILITY.json).
- Sudrasil et Auretosk n'ont pas de section de compatibilité dans le `tm.txt` analysé ; leur 0 CT est une lacune de données à investiguer, pas une compatibilité nulle validée.
## Audit des talents PBS

- [Rapport d'audit des talents](../../../09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z/RAPPORT_AUDIT_TALENTS_INTERNE.md) — 17/17 espèces, 39 talents distincts associés, aucune référence sans définition dans le PBS.
- [Rapport JSON détaillé](../../../09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z/RAPPORT_AUDIT_TALENTS_INTERNE.json) — définitions espagnoles source et association espèce/talent.
- Les descriptions traduites sont dans [POKEMON_Z_TALENTS_TRADUCTION_FR.md](../../POKEMON_Z_TALENTS_TRADUCTION_FR.md). Les effets runtime restent à vérifier dans les scripts du jeu source.
## Audits transversaux complémentaires

- [Compatibilités CT des 28 espèces personnalisées](../../CUSTOM_SPECIES_TM_COMPATIBILITY.md) — CT Pokémon Z et Re:Union rapprochées des objets source.
- [Audit des capacités signature et mécaniques personnalisées](../../CUSTOM_SPECIES_SIGNATURE_MOVES_AUDIT.md) — capacités candidates et codes d'effets à vérifier.
- [Validation des 70 battlers Pokémon Z](../../POKEMON_Z_EXCLUSIVE_BATTLER_VALIDATION.md).
- [Validation des 33 icônes PC Pokémon Z](../../POKEMON_Z_EXCLUSIVE_ICON_VALIDATION.md).
## Sprites Characters candidats pour overworld / suiveurs

Le contrôle direct des deux arbres Git a identifié **31 fichiers Pokémon** dans `assets/pokemon-z/characters/targeted-extraction/Pokemon Z v2.19/Graphics/Characters/`, tous copiés à l'identique dans la bibliothèque (31/31 SHA Git correspondants). Ils représentent **30 contenus uniques**, car `auretosk.png` est un alias binaire exact de `1018.png`.

- 17/17 espèces ont au moins un sprite Characters normal candidat.
- 11/17 ont aussi un candidat shiny.
- Candidats shiny absents : Maidible, Zippectre, Soundow, Gourmaus, Marolier et Sudrasil.
- Constellar possède deux variantes supplémentaires `_1` dont le mapping forme reste à confirmer.
- Les 36 autres fichiers du dossier source sont des sprites humains (joueur/personnages) et ne sont pas mélangés au catalogue Pokémon.

**Ces fichiers ne sont pas encore validés comme suiveurs animés** : directions, nombre de frames, dimensions de cellule, vitesse et comportement doivent être inspectés avant de les déclarer prêts pour le jeu.

- [Manifeste Characters détaillé (SHA, chemins, mapping par espèce)](../../fichiers/pokemon-z/characters/POKEMON_Z_CHARACTER_CANDIDATES_MANIFEST.json)
**Métadonnées des 31 PNG Characters :** 20 fichiers en 256×256, 8 en 256×384, 2 en 320×320 et 1 en 256×288. Aucun ne contient de contrôles APNG ; si une animation existe, elle doit être encodée dans la feuille de sprites et son découpage n'est pas encore établi. Les copies source/bibliothèque sont toutes concordantes dans l'audit PNG.
## Vérification complète des lacunes graphiques

- [Rapport des lacunes et couverture des sources](../../POKEMON_Z_GRAPHICS_GAPS_AND_SOURCE_COVERAGE.md) — 649 empreintes génériques disponibles dans l'archive, mais aucune empreinte dédiée pour les 17 créations ; trois icônes PC shiny et les deux battlers shiny de Sudrasil sont absents de la source.
- [Catalogue SHA des 649 empreintes source](../../POKEMON_Z_FOOTPRINT_SOURCE_COVERAGE.json) — inventaire intégral, dimensions et vérification des noms attendus.

**Précision importante :** « 649 empreintes présentes » décrit le pack générique de la source ; cela ne signifie pas que les créations Pokémon Z disposent d'empreintes dédiées ni que ces 649 fichiers ont été copiés dans la bibliothèque centrale.
- [Revue visuelle des 31 sprites Characters](../../POKEMON_Z_CHARACTER_SPRITES_VISUAL_REVIEW.md) — feuilles 4×4 observées, dimensions hétérogènes, anomalie visuelle Luvourne et seconde variante Constellar documentées. Les sprites restent candidats, non validés dans le moteur.
