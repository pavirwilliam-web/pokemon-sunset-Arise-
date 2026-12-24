# Pokémon Z — associations entre cartes et tilesets

**Date de vérification : 24/12/2026**  
**Source :** `assets/pokemon-z/source-data/Data/Tilesets.rxdata`, `Data/MapInfos.rxdata` et `Data/Map001.rxdata` à `Data/Map020.rxdata`.

## Méthode et niveau de preuve

Les fichiers RXDATA originaux restent conservés sans modification dans `assets/pokemon-z/source-data/Data/`. Leur structure a été lue par un décodeur statique limité aux types de données Marshal nécessaires (tableaux, hashes, objets, chaînes, symboles et valeurs primitives). Aucun script du jeu, plugin ou exécutable Pokémon Z n'a été lancé. Cette lecture n'écrit rien dans les fichiers sources.

- `Tilesets.rxdata` contient un tableau de 51 positions : 48 tilesets nommés (IDs 1 à 48), puis deux entrées vides (IDs 49 et 50).
- `MapInfos.rxdata` contient 507 entrées de cartes, avec leurs noms, ordres et relations parent/enfant.
- Le manifeste de données confirme 507 fichiers `Map001.rxdata` à `Map507.rxdata`.
- Les 20 premières cartes ont été lues individuellement : chacune expose un champ `@tileset_id`. Les correspondances ci-dessous sont donc des associations de configuration réelles, pas des suppositions visuelles.
- Les 447 autres cartes (061 à 507) restent à parcourir pour compléter la matrice exhaustive.

## Référentiel des 48 tilesets nommés

Le champ « Atlas » donne le nom de fichier attendu dans `assets/pokemon-z/world/Tilesets/`. Les autotiles sont les noms enregistrés dans la configuration, et non une validation de leur contenu graphique.

| ID | Nom du tileset | Atlas | Autotiles configurés |
|---:|---|---|---|
| 1 | Exterior Primavera | `ExteriorPrimavera.png` | agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 2 | Interior 1 | `InteriorZ1.png` | — |
| 3 | Cueva 1 | `Cueva1.png` | chispa1–4 |
| 4 | Exterior Otono | `ExteriorOtono.png` | agua, florOtono, florOtonoGrande, florOtonoGrandeTop |
| 5 | Exterior Verano | `ExteriorVerano.png` | agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 6 | Exterior Verano 2 | `ExteriorVerano2.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 7 | Interior 2 | `InteriorZ2.png` | — |
| 8 | Exterior Verano 3 | `ExteriorVerano3.png` | agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande |
| 9 | Interior 3 | `InteriorZ3.png` | agua |
| 10 | Interior 2Aux | `InteriorZ2Aux.png` | — |
| 11 | Interior 2 BW | `InteriorZ2BW.png` | — |
| 12 | Interior 4 | `InteriorZ4.png` | — |
| 13 | Exterior Primavera 2 | `ExteriorPrimavera2.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 14 | Exterior Primavera 3 | `ExteriorPrimavera3.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 15 | Intro | `Intro.png` | agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 16 | Interior 5 | `InteriorZ5.png` | — |
| 17 | Exterior Primavera 4 | `ExteriorPrimavera4.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 18 | Interior Malvo | `InteriorZMalvo.png` | aguaSombria, aguaSombriaSombra |
| 19 | Interior 6 | `InteriorZ6.png` | — |
| 20 | Exterior Otono 2 | `ExteriorOtono2.png` | catarata, agua, florOtono, florOtonoGrande, florOtonoGrandeTop |
| 21 | Exterior Invierno | `ExteriorInvierno.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 22 | Cueva 2 | `Cueva2.png` | chispa1–4 |
| 23 | Exterior Invierno 2 | `ExteriorInvierno2.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 24 | Interior 7 | `InteriorZ7.png` | — |
| 25 | Interior 8 | `InteriorZ8.png` | — |
| 26 | Exterior Invierno 3 | `ExteriorInvierno3.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 27 | Cueva 3 | `Cueva3.png` | chispa1–4 |
| 28 | Submarino | `submarino.png` | — |
| 29 | Exterior Otono 3 | `ExteriorOtono3.png` | catarata, agua, florOtono, florOtonoGrande, florOtonoGrandeTop |
| 30 | Exterior Invierno 4 | `ExteriorInvierno4.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 31 | Interior 9 | `InteriorZ9.png` | — |
| 32 | Exterior Primavera 5 | `ExteriorPrimavera5.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 33 | Exterior Raro 1 | `ExteriorRaro1.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 34 | Exterior Raro 2 | `ExteriorRaro2.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 35 | Exterior Raro 3 | `ExteriorRaro3.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 36 | Exterior Final 1 | `ExteriorFinal1.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 37 | Exterior Final 2 | `ExteriorFinal2.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 38 | Interior 10 | `InteriorZ10.png` | — |
| 39 | Interior 11 | `InteriorZ11.png` | — |
| 40 | Cueva 4 | `Cueva4.png` | chispa1–4 |
| 41 | Exterior Final 1Aux | `ExteriorFinal1Aux.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 42 | Exterior Final 3 | `ExteriorFinal3.png` | catarataNaranja, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 43 | Exterior Extranjero | `ExteriorExtranjero.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 44 | Interior 12 | `InteriorZ12.png` | — |
| 45 | ArmaDefinitiva | `ArmaDefinitiva.png` | — |
| 46 | Exterior Final 3Aux | `ExteriorFinal3Aux.png` | catarataCueva, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |
| 47 | ArmaDefinitiva 2 | `ArmaDefinitiva2.png` | — |
| 48 | Exterior Epilogo | `ExteriorEpilogo.png` | catarata, agua, florAmarilla, florAmarillaGrande, florAmarillaGrandeTop, florLilaGrande, florLilaGrandeTop |

Les IDs 49 et 50 sont des entrées vides dans le tableau de configuration et ne sont pas comptés comme tilesets utilisables.

## Correspondances de cartes vérifiées — cartes 001 à 020

| Fichier carte | Nom dans MapInfos | Tileset ID | Tileset / atlas |
|---|---|---:|---|
| `Map001.rxdata` | Intro | 1 | Exterior Primavera / `ExteriorPrimavera.png` |
| `Map002.rxdata` | Pirineos de Kalos | 1 | Exterior Primavera / `ExteriorPrimavera.png` |
| `Map003.rxdata` | Pueblo Lienzo | 1 | Exterior Primavera / `ExteriorPrimavera.png` |
| `Map004.rxdata` | Casa | 2 | Interior 1 / `InteriorZ1.png` |
| `Map005.rxdata` | Laboratorio Flare | 2 | Interior 1 / `InteriorZ1.png` |
| `Map006.rxdata` | Torre de Guardia Sur | 2 | Interior 1 / `InteriorZ1.png` |
| `Map007.rxdata` | Ruta 1 | 1 | Exterior Primavera / `ExteriorPrimavera.png` |
| `Map008.rxdata` | Bodega | 2 | Interior 1 / `InteriorZ1.png` |
| `Map009.rxdata` | Pueblo Vinilo | 1 | Exterior Primavera / `ExteriorPrimavera.png` |
| `Map010.rxdata` | Centro Pokémon | 2 | Interior 1 / `InteriorZ1.png` |
| `Map011.rxdata` | Casa | 2 | Interior 1 / `InteriorZ1.png` |
| `Map012.rxdata` | Chateau Merlot | 2 | Interior 1 / `InteriorZ1.png` |
| `Map013.rxdata` | Chateau Merlot | 2 | Interior 1 / `InteriorZ1.png` |
| `Map014.rxdata` | Ruta 2 | 1 | Exterior Primavera / `ExteriorPrimavera.png` |
| `Map015.rxdata` | Granja Gogoat | 2 | Interior 1 / `InteriorZ1.png` |
| `Map016.rxdata` | Cueva Grisalla | 3 | Cueva 1 / `Cueva1.png` |
| `Map017.rxdata` | Ciudad Grisalla | 1 | Exterior Primavera / `ExteriorPrimavera.png` |
| `Map018.rxdata` | Centro Pokémon | 2 | Interior 1 / `InteriorZ1.png` |
| `Map019.rxdata` | Casa | 2 | Interior 1 / `InteriorZ1.png` |
| `Map020.rxdata` | Bastión Pokémon | 2 | Interior 1 / `InteriorZ1.png` |

## Priorité pour la suite : Prueba et ExteriorVerano

- `ExteriorVerano.png` est explicitement enregistré comme tileset ID **5**, nom de configuration **Exterior Verano**. Les autotiles d'eau et de fleurs sont également déclarés dans sa configuration.
- Les cartes 001 à 060 ne référencent pas encore les IDs 5, 6 ou 8 : elles utilisent notamment les IDs 1, 2, 3, 4 et 32. Il ne faut donc pas leur attribuer `ExteriorVerano.png`.
- `Prueba.png` n'apparaît pas parmi les 48 atlas nommés de `Tilesets.rxdata`. Cela ne prouve pas qu'il est inutilisé : il peut s'agir d'un atlas non référencé, d'un élément de test, ou d'une ressource appelée autrement. Il faut rechercher son nom dans les autres configurations et confronter les chemins d'images.
- L'identification visuelle antérieure de façades/maisons, petites structures en bois, étals, objets de rue, chariots possibles, végétation, sols et éléments aquatiques de `Prueba.png` reste un relevé général ; aucun nombre de bâtiments distincts ni aucune fonction publique spécialisée n'est confirmé.
- L'inspection visuelle antérieure d'`ExteriorVerano.png` a relevé des façades/maisons, petites constructions, éléments de marché/étal, chariots, clôtures et végétation. Les correspondances de configuration ne remplacent pas une inspection visuelle case par case.

## Étapes restantes

1. Parcourir les cartes 061 à 507 et construire la table complète `Map ID → nom → tileset ID → atlas`.
2. Vérifier si les IDs 5, 6 et 8 (`ExteriorVerano*`) sont effectivement référencés, puis relever les noms de cartes correspondants.
3. Contrôler les autres fichiers de configuration et les éventuelles références d'images pour comprendre le statut de `Prueba.png`.
4. Examiner `TilesetsTemp.rxdata` séparément : sa structure est différente et son rôle n'est pas encore établi.
5. Ne pas attribuer de fonction architecturale précise aux atlas sur la seule base de leur nom ou de la carte qui les utilise.


## Extension du relevé — cartes 021 à 060

Les cartes 021 à 060 ont également été lues individuellement. Les noms viennent de `MapInfos.rxdata`; les IDs viennent du champ `@tileset_id` de chaque fichier de carte.

| Carte | Nom | Tileset ID | Atlas |
|---:|---|---:|---|
| 021 | Bastión Pokémon | 2 | `InteriorZ1.png` |
| 022 | Cuartel Mosquetero | 2 | `InteriorZ1.png` |
| 023 | Ruta 3 | 1 | `ExteriorPrimavera.png` |
| 024 | Pueblo Acrílico | 1 | `ExteriorPrimavera.png` |
| 025 | Pueblo Acrílico | 2 | `InteriorZ1.png` |
| 026 | Hospicio Acrílico | 2 | `InteriorZ1.png` |
| 027 | Ruta 4 | 1 | `ExteriorPrimavera.png` |
| 028 | Bosque Ladera | 1 | `ExteriorPrimavera.png` |
| 029 | Pueblo Collage | 1 | `ExteriorPrimavera.png` |
| 030 | Centro Pokémon | 2 | `InteriorZ1.png` |
| 031 | Aserradero | 2 | `InteriorZ1.png` |
| 032 | Bosque Errante | 32 | `ExteriorPrimavera5.png` |
| 033 | Transición | 2 | `InteriorZ1.png` |
| 034 | Casa | 2 | `InteriorZ1.png` |
| 035 | Chateau Rosillon | 2 | `InteriorZ1.png` |
| 036 | Chateau Rosillon | 4 | `ExteriorOtono.png` |
| 037 | Chateau Rosillon | 2 | `InteriorZ1.png` |
| 038 | Chateau Rosillon | 4 | `ExteriorOtono.png` |
| 039 | Vieja Biblioteca | 4 | `ExteriorOtono.png` |
| 040 | Vieja Biblioteca | 4 | `ExteriorOtono.png` |
| 041 | Ruta 6 | 4 | `ExteriorOtono.png` |
| 042 | Pueblo Profano | 4 | `ExteriorOtono.png` |
| 043 | Pantano Profano | 4 | `ExteriorOtono.png` |
| 044 | Pantano Profano | 4 | `ExteriorOtono.png` |
| 045 | Cueva Lóbrega | 3 | `Cueva1.png` |
| 046 | Bosque Ladera | 1 | `ExteriorPrimavera.png` |
| 047 | Catacumbas Meridionales | 2 | `InteriorZ1.png` |
| 048 | Guardería Pokémon | 2 | `InteriorZ1.png` |
| 049 | Casa | 2 | `InteriorZ1.png` |
| 050 | Casa | 2 | `InteriorZ1.png` |
| 051 | Cueva Refulgente | 3 | `Cueva1.png` |
| 052 | Ruta 2 | 1 | `ExteriorPrimavera.png` |
| 053 | Ruta 3 | 1 | `ExteriorPrimavera.png` |
| 054 | Cueva Grisalla | 3 | `Cueva1.png` |
| 055 | Ruta 5 | 4 | `ExteriorOtono.png` |
| 056 | Ruta 5 | 4 | `ExteriorOtono.png` |
| 057 | Pantano Profano | 4 | `ExteriorOtono.png` |
| 058 | Santuario de los Reyes | 4 | `ExteriorOtono.png` |
| 059 | Ciudad Óleo | 4 | `ExteriorOtono.png` |
| 060 | Centro Pokémon | 2 | `InteriorZ1.png` |

**Constat à ce stade :** parmi les cartes 001 à 060, aucune ne référence les tilesets ID 5, 6 ou 8 (les trois entrées `Exterior Verano*`). En revanche, l'ID 4 (`ExteriorOtono.png`) et l'ID 32 (`ExteriorPrimavera5.png`) sont utilisés. Cette absence est limitée aux 60 premières cartes inspectées et ne permet pas de conclure pour l'ensemble des 507 cartes.


## Extension du relevé — cartes 061 à 100

Les noms ci-dessous proviennent de `MapInfos.rxdata`. Les IDs de tileset proviennent des fichiers individuels de cartes. Les noms accentués peuvent apparaître avec un encodage incorrect dans la source extraite ; ils sont reproduits ici tels que lus, sans correction spéculative.

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 061 | BastiÃ³n PokÃ©mon | 2 | `InteriorZ1.png` |
| 062 | Casa | 2 | `InteriorZ1.png` |
| 063 | CafÃ© Bohemien | 2 | `InteriorZ1.png` |
| 064 | Casa | 2 | `InteriorZ1.png` |
| 065 | Intro de verdad | 1 | `ExteriorPrimavera.png` |
| 066 | Carruaje | 2 | `InteriorZ1.png` |
| 067 | Pirineos de Kalos | 1 | `ExteriorPrimavera.png` |
| 068 | Casa Grande | 2 | `InteriorZ1.png` |
| 069 | BastiÃ³n PokÃ©mon | 2 | `InteriorZ1.png` |
| 070 | Ruta 6 | 4 | `ExteriorOtono.png` |
| 071 | Escena Aster 1 | 1 | `ExteriorPrimavera.png` |
| 072 | Escena Aster 2 | 2 | `InteriorZ1.png` |
| 073 | Madriguera Profunda | 4 | `ExteriorOtono.png` |
| 074 | Pueblo Profano | 4 | `ExteriorOtono.png` |
| 075 | Pueblo Profano | non lu | — |
| 076 | Ruta 7 Norte | 4 | `ExteriorOtono.png` |
| 077 | Casa | 2 | `InteriorZ1.png` |
| 078 | Cueva Refulgente | 3 | `Cueva1.png` |
| 079 | Ruta 7 Sur | 4 | `ExteriorOtono.png` |
| 080 | Ciudad Novarte | 5 | `ExteriorVerano.png` |
| 081 | Taller Quemado | 9 | `InteriorZ3.png` |
| 082 | Centro PokÃ©mon | 2 | `InteriorZ1.png` |
| 083 | Casa | 9 | `InteriorZ3.png` |
| 084 | BastiÃ³n PokÃ©mon | 7 | `InteriorZ2.png` |
| 085 | BastiÃ³n PokÃ©mon | 7 | `InteriorZ2.png` |
| 086 | Chateau Lanto | 7 | `InteriorZ2.png` |
| 087 | BastiÃ³n PokÃ©mon | 10 | `InteriorZ2Aux.png` |
| 088 | Chateau Lanto | 7 | `InteriorZ2.png` |
| 089 | BastiÃ³n PokÃ©mon | 10 | `InteriorZ2Aux.png` |
| 090 | Academia Novarte | 7 | `InteriorZ2.png` |
| 091 | Ruta 8 Oeste | 5 | `ExteriorVerano.png` |
| 092 | Chateau Lanto | 11 | `InteriorZ2BW.png` |
| 093 | Casa | 9 | `InteriorZ3.png` |
| 094 | Chateau Lanto | 11 | `InteriorZ2BW.png` |
| 095 | Chateau Lanto | 11 | `InteriorZ2BW.png` |
| 096 | Ruta 10 | 6 | `ExteriorVerano2.png` |
| 097 | Ruta 9 | 6 | `ExteriorVerano2.png` |
| 098 | Casa | 7 | `InteriorZ2.png` |
| 099 | Colina de Tormenta | 5 | `ExteriorVerano.png` |
| 100 | Ruta 8 Este | 5 | `ExteriorVerano.png` |

**Carte 075 :** la lecture statique s'interrompt sur un marqueur Marshal non pris en charge par le décodeur limité utilisé pour ce relevé. Son tileset n'est donc pas renseigné ; aucune valeur n'est déduite.

**Nouveau résultat important :** le tileset ID 5 (`ExteriorVerano.png`) est effectivement référencé par les cartes 080, 091, 099 et 100. Le tileset ID 6 (`ExteriorVerano2.png`) est référencé par les cartes 096 et 097. Dans les cartes 001 à 100, l'ID 8 (`ExteriorVerano3.png`) n'a pas encore été observé.


## Extension du relevé — cartes 101 à 120

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 101 | Escena | 6 | `ExteriorVerano2.png` |
| 102 | Pueblo Petroglifo | 6 | `ExteriorVerano2.png` |
| 103 | Ruta 9 | 6 | `ExteriorVerano2.png` |
| 104 | Centro PokÃ©mon | 2 | `InteriorZ1.png` |
| 105 | TransiciÃ³n | 2 | `InteriorZ1.png` |
| 106 | Fort LeviatÃ¡n | non lu | — |
| 107 | Ruta 11 | 8 | `ExteriorVerano3.png` |
| 108 | Chateau Lanto | 5 | `ExteriorVerano.png` |
| 109 | Chateau Lanto | 7 | `InteriorZ2.png` |
| 110 | Ruta 11 | 8 | `ExteriorVerano3.png` |
| 111 | Chateau Lanto | 7 | `InteriorZ2.png` |
| 112 | Chateau Lanto | 7 | `InteriorZ2.png` |
| 113 | Pueblo BodegÃ³n | 6 | `ExteriorVerano2.png` |
| 114 | Centro PokÃ©mon | 2 | `InteriorZ1.png` |
| 115 | BastiÃ³n PokÃ©mon | 7 | `InteriorZ2.png` |
| 116 | Restaurante Le Chonk | 9 | `InteriorZ3.png` |
| 117 | Casa | 9 | `InteriorZ3.png` |
| 118 | Santuario Prosperidad | 6 | `ExteriorVerano2.png` |
| 119 | Santuario Prosperidad | 3 | `Cueva1.png` |
| 120 | CÃ¡mara DruÃ­dica | 3 | `Cueva1.png` |

**Carte 106 :** la lecture du fichier s'arrête sur un marqueur Marshal non pris en charge ; son tileset reste non renseigné. Aucun ID n'est extrapolé depuis le nom de la carte.

**Résultat actualisé :** l'ID 8 (`ExteriorVerano3.png`) est maintenant confirmé sur les cartes 107 et 110 (toutes deux nommées « Ruta 11 »). L'ID 6 apparaît aussi sur 101, 102, 103, 113 et 118 ; l'ID 5 apparaît sur la carte 108. La famille complète des trois atlas `ExteriorVerano*` est donc effectivement utilisée dans les cartes 001–120.


## Extension du relevé — cartes 121 à 130

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 121 | Ruta 9 | 6 | `ExteriorVerano2.png` |
| 122 | Hotel ExÃ³tico | 7 | `InteriorZ2.png` |
| 123 | Isla Certijo | 8 | `ExteriorVerano3.png` |
| 124 | Fort LeviatÃ¡n | 9 | `InteriorZ3.png` |
| 125 | Fort LeviatÃ¡n | 9 | `InteriorZ3.png` |
| 126 | Fort LeviatÃ¡n | 9 | `InteriorZ3.png` |
| 127 | Petrocueva | 3 | `Cueva1.png` |
| 128 | Catacumbas Septentrionales | 12 | `InteriorZ4.png` |
| 129 | CÃ¡mara DruÃ­dica | 3 | `Cueva1.png` |
| 130 | EstaciÃ³n de Servicio | 6 | `ExteriorVerano2.png` |

L'ID 8 (`ExteriorVerano3.png`) est aussi associé à la carte 123, « Isla Certijo ». Les autres cartes de ce lot utilisent les atlas indiqués dans le tableau.


## Extension du relevé — cartes 131 à 150

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 131 | Cueva Grisalla | 2 | `InteriorZ1.png` |
| 132 | Hospicio Caduco | 3 | `Cueva1.png` |
| 133 | Escena Manifestacion | 8 | `ExteriorVerano3.png` |
| 134 | Casa | 2 | `InteriorZ1.png` |
| 135 | Centro PokÃ©mon | 7 | `InteriorZ2.png` |
| 136 | Escena 3 | 3 | `Cueva1.png` |
| 137 | Batalla de Kalos Este | 13 | `ExteriorPrimavera2.png` |
| 138 | El Arma Definitiva | 13 | `ExteriorPrimavera2.png` |
| 139 | Ciudad Grisalla | 13 | `ExteriorPrimavera2.png` |
| 140 | Ciudad Grisalla | 13 | `ExteriorPrimavera2.png` |
| 141 | Hospicio Caduco | 13 | `ExteriorPrimavera2.png` |
| 142 | Escena Caldero | 2 | `InteriorZ1.png` |
| 143 | Biblioteca Yantra | 12 | `InteriorZ4.png` |
| 144 | Casa | 12 | `InteriorZ4.png` |
| 145 | Palacio Luminalia | 12 | `InteriorZ4.png` |
| 146 | Balneario Oculto | 13 | `ExteriorPrimavera2.png` |
| 147 | El Arma Definitiva | 13 | `ExteriorPrimavera2.png` |
| 148 | Centro PokÃ©mon | 13 | `ExteriorPrimavera2.png` |
| 149 | BastiÃ³n PokÃ©mon | 12 | `InteriorZ4.png` |
| 150 | Escena | 12 | `InteriorZ4.png` |

**Vérification complémentaire des IDs :** la table `Tilesets.rxdata` confirme l'ID 12 = `InteriorZ4.png` et l'ID 13 = `ExteriorPrimavera2.png`. Les noms de cartes sont reproduits tels qu'extraits de `MapInfos.rxdata`, y compris les séquences d'encodage altérées déjà présentes dans la source.


## Extension du relevé — cartes 151 à 170

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 151 | BastiÃ³n PokÃ©mon | 1 | `ExteriorPrimavera.png` |
| 152 | Escena 4 | 14 | `ExteriorPrimavera3.png` |
| 153 | Laboratorio Flare | 2 | `InteriorZ1.png` |
| 154 | El Arma Definitiva | 2 | `InteriorZ1.png` |
| 155 | Casa | 13 | `ExteriorPrimavera2.png` |
| 156 | GambÃ³n Rouge | 13 | `ExteriorPrimavera2.png` |
| 157 | FÃ¡brica de PokÃ©ball | 13 | `ExteriorPrimavera2.png` |
| 158 | Lugar Misterioso | 2 | `InteriorZ1.png` |
| 159 | BastiÃ³n PokÃ©mon | 13 | `ExteriorPrimavera2.png` |
| 160 | BastiÃ³n PokÃ©mon | 14 | `ExteriorPrimavera3.png` |
| 161 | Palacio Luminalia | 14 | `ExteriorPrimavera3.png` |
| 162 | Escena | 14 | `ExteriorPrimavera3.png` |
| 163 | Casa | 14 | `ExteriorPrimavera3.png` |
| 164 | BastiÃ³n PokÃ©mon | 2 | `InteriorZ1.png` |
| 165 | Escena 1 | 5 | `ExteriorVerano.png` |
| 166 | FÃ¡brica de PokÃ©ball | 13 | `ExteriorPrimavera2.png` |
| 167 | Biblioteca Yantra | 13 | `ExteriorPrimavera2.png` |
| 168 | Chateau Lanto | 15 | `Intro.png` |
| 169 | Palacio Luminalia | 13 | `ExteriorPrimavera2.png` |
| 170 | Escena Final | 15 | `Intro.png` |

**Vérification des atlas :** les IDs 14 et 15 correspondent respectivement à `ExteriorPrimavera3.png` et `Intro.png` dans `Tilesets.rxdata`. Tous les fichiers `Map151.rxdata` à `Map170.rxdata` ont livré un champ `@tileset_id` interprétable par le lecteur statique. Les noms sont conservés tels que lus dans `MapInfos.rxdata`, y compris l'encodage altéré de certains caractères.


## Extension du relevé — cartes 171 à 190

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 171 | BastiÃ³n PokÃ©mon | 15 | `Intro.png` |
| 172 | Escena 2 | 16 | `InteriorZ5.png` |
| 173 | Pueblo Fresco | 13 | `ExteriorPrimavera2.png` |
| 174 | Ruta 25 | 2 | `InteriorZ1.png` |
| 175 | BastiÃ³n PokÃ©mon | 2 | `InteriorZ1.png` |
| 176 | Escenas Finales P1 | 2 | `InteriorZ1.png` |
| 177 | Sima Ardiente | 2 | `InteriorZ1.png` |
| 178 | Pueblo Cromlech | 2 | `InteriorZ1.png` |
| 179 | Cuartel Mosquetero | 2 | `InteriorZ1.png` |
| 180 | Cuartel Mosquetero | 2 | `InteriorZ1.png` |
| 181 | Casa | 2 | `InteriorZ1.png` |
| 182 | Ruta 16 | 16 | `InteriorZ5.png` |
| 183 | Gran Hotel Luminalia | 16 | `InteriorZ5.png` |
| 184 | Chateau Lanto | 16 | `InteriorZ5.png` |
| 185 | Escenas Finales P1 | 16 | `InteriorZ5.png` |
| 186 | Cueva de la Cascada | 16 | `InteriorZ5.png` |
| 187 | Afueras de Cromlech | 16 | `InteriorZ5.png` |
| 188 | Ruta 3 | 16 | `InteriorZ5.png` |
| 189 | Casa | 17 | `ExteriorPrimavera4.png` |
| 190 | Escena | 16 | `InteriorZ5.png` |

**Note de lecture :** les fichiers Map171–Map190 ont tous fourni un champ `@tileset_id` lisible. Les IDs 16 et 17 sont identifiés dans la table source des tilesets comme `InteriorZ5.png` et `ExteriorPrimavera4.png`. Les noms de cartes sont reproduits tels qu'extraits de `MapInfos.rxdata`, y compris les caractères mal encodés.


## Extension du relevé — cartes 191 à 210

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 191 | Laboratorio | 16 | `InteriorZ5.png` |
| 192 | BastiÃ³n PokÃ©mon | 16 | `InteriorZ5.png` |
| 193 | Carruaje | 16 | `InteriorZ5.png` |
| 194 | Cueva Psique | 2 | `InteriorZ1.png` |
| 195 | Afueras de Cromlech | 1 | `ExteriorPrimavera.png` |
| 196 | Pueblo AcrÃ­lico | 13 | `ExteriorPrimavera2.png` |
| 197 | Casa de Entrenamiento | 13 | `ExteriorPrimavera2.png` |
| 198 | Molino Fresco | 3 | `Cueva1.png` |
| 199 | Gran Hotel Luminalia | 3 | `Cueva1.png` |
| 200 | Academia Novarte | 3 | `Cueva1.png` |
| 201 | Carruaje 2 | 3 | `Cueva1.png` |
| 202 | GalerÃ­a de Arte | 16 | `InteriorZ5.png` |
| 203 | Ruta 25 | 16 | `InteriorZ5.png` |
| 204 | Pueblo AcrÃ­lico | 16 | `InteriorZ5.png` |
| 205 | Huerto VÃ¡nitas | 14 | `ExteriorPrimavera3.png` |
| 206 | Ruta 18 | 16 | `InteriorZ5.png` |
| 207 | Gran Hotel Luminalia | 18 | `InteriorZMalvo.png` |
| 208 | Ruta 8 Oeste | 18 | `InteriorZMalvo.png` |
| 209 | PrisiÃ³n del Olvido | 18 | `InteriorZMalvo.png` |
| 210 | Bosque Errante | 2 | `InteriorZ1.png` |

**Note de lecture :** les 20 fichiers Map191–Map210 ont fourni un champ `@tileset_id` interprétable. L'ID 18 correspond à `InteriorZMalvo.png`, identifié dans la table source `Tilesets.rxdata`. Les noms sont conservés tels qu'extraits de `MapInfos.rxdata`, sans correction des caractères mal encodés.


## Extension du relevé — cartes 211 à 230

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 211 | Ruta 25 | 14 | `ExteriorPrimavera3.png` |
| 212 | Hospicio AcrÃ­lico | 16 | `InteriorZ5.png` |
| 213 | Ruta 13 | 16 | `InteriorZ5.png` |
| 214 | Ruta 18 | 16 | `InteriorZ5.png` |
| 215 | Catedral SeÃ±orial | 16 | `InteriorZ5.png` |
| 216 | Chateau Lanto | 18 | `InteriorZMalvo.png` |
| 217 | PrisiÃ³n del Olvido | 16 | `InteriorZ5.png` |
| 218 | Ruta 23 | 1 | `ExteriorPrimavera.png` |
| 219 | Ruta 25 | 16 | `InteriorZ5.png` |
| 220 | Ruta 4 | 2 | `InteriorZ1.png` |
| 221 | Casa | 4 | `ExteriorOtono.png` |
| 222 | Sima Ardiente | 17 | `ExteriorPrimavera4.png` |
| 223 | Cueva de los Reflejos | 17 | `ExteriorPrimavera4.png` |
| 224 | Casa | 17 | `ExteriorPrimavera4.png` |
| 225 | PrisiÃ³n del Olvido | 17 | `ExteriorPrimavera4.png` |
| 226 | Bosque Errante | 19 | `InteriorZ6.png` |
| 227 | El Arma Definitiva | 19 | `InteriorZ6.png` |
| 228 | Bosque Ladera | 19 | `InteriorZ6.png` |
| 229 | Ruta 13 | 3 | `Cueva1.png` |
| 230 | Pueblo Mosaico | 17 | `ExteriorPrimavera4.png` |

**Note de lecture :** les 20 fichiers Map211–Map230 ont livré un champ `@tileset_id` lisible. L'ID 19 correspond à `InteriorZ6.png` dans la table source `Tilesets.rxdata`. Les noms sont conservés tels qu'extraits de `MapInfos.rxdata`, sans correction des caractères mal encodés. Les associations sont documentaires et ne constituent pas une validation visuelle de l'adéquation des atlas.


## Extension du relevé — cartes 231 à 250

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 231 | Ruta 25 | 17 | `ExteriorPrimavera4.png` |
| 232 | Chateau Lanto | 20 | `ExteriorOtono2.png` |
| 233 | PrisiÃ³n del Olvido | 20 | `ExteriorOtono2.png` |
| 234 | Villa Pokemon | 20 | `ExteriorOtono2.png` |
| 235 | Ruta 26 | 24 | `InteriorZ7.png` |
| 236 | Pueblo Collage | 24 | `InteriorZ7.png` |
| 237 | Ciudad Luminalia - Sur | 20 | `ExteriorOtono2.png` |
| 238 | Balneario Oculto | 22 | `Cueva2.png` |
| 239 | Pueblo Cromlech | 2 | `InteriorZ1.png` |
| 240 | Chateau Lanto | 2 | `InteriorZ1.png` |
| 241 | PrisiÃ³n del Olvido | 2 | `InteriorZ1.png` |
| 242 | Centro PokÃ©mon | 21 | `ExteriorInvierno.png` |
| 243 | El Arma Definitiva | 22 | `Cueva2.png` |
| 244 | Centro PokÃ©mon | 2 | `InteriorZ1.png` |
| 245 | Ciudad Luminalia - Este | 22 | `Cueva2.png` |
| 246 | Ruta 20 | 2 | `InteriorZ1.png` |
| 247 | Torre Maestra | 23 | `ExteriorInvierno2.png` |
| 248 | Ruta 10 | 1 | `ExteriorPrimavera.png` |
| 249 | PrisiÃ³n del Olvido | 19 | `InteriorZ6.png` |
| 250 | Ruta 22 | 17 | `ExteriorPrimavera4.png` |

**Note de lecture :** les 20 fichiers Map231–Map250 ont fourni un champ `@tileset_id` lisible. Les IDs 20 à 24 sont bien relevés, mais leur nom d'atlas n'est pas encore attribué ici : la correspondance exacte doit être confirmée dans la structure complète de `Tilesets.rxdata` plutôt que déduite de l'ordre des chaînes extraites. Les noms de cartes sont conservés tels qu'extraits de `MapInfos.rxdata`.


## Extension du relevé — cartes 251 à 270

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 251 | Torre Maestra | 17 | `ExteriorPrimavera4.png` |
| 252 | Ruta 9 | 17 | `ExteriorPrimavera4.png` |
| 253 | PrisiÃ³n del Olvido | 19 | `InteriorZ6.png` |
| 254 | Ruta 22 | 19 | `InteriorZ6.png` |
| 255 | CorazÃ³n del Arma | 21 | `ExteriorInvierno.png` |
| 256 | Bosque Errante | 21 | `ExteriorInvierno.png` |
| 257 | Ciudad Luminalia - Norte | 1 | `ExteriorPrimavera.png` |
| 258 | Casa de la Pintora | 23 | `ExteriorInvierno2.png` |
| 259 | Torre Maestra | 2 | `InteriorZ1.png` |
| 260 | Casa | 2 | `InteriorZ1.png` |
| 261 | Sima Ardiente | 19 | `InteriorZ6.png` |
| 262 | Pueblo Sanguino | 19 | `InteriorZ6.png` |
| 263 | CorazÃ³n del Arma | 19 | `InteriorZ6.png` |
| 264 | Centro PokÃ©mon | 19 | `InteriorZ6.png` |
| 265 | Centro PokÃ©mon | 19 | `InteriorZ6.png` |
| 266 | Escena Aster 3 | 19 | `InteriorZ6.png` |
| 267 | TransiciÃ³n | 19 | `InteriorZ6.png` |
| 268 | Nom non isolé de façon fiable | 23 | `ExteriorInvierno2.png` |
| 269 | Expansiones de Luminalia - Sur | 20 | `ExteriorOtono2.png` |
| 270 | CorazÃ³n del Arma | 20 | `ExteriorOtono2.png` |

**Note de lecture :** les 20 fichiers Map251–Map270 ont livré un champ `@tileset_id` interprétable. Les IDs 20, 21 et 23 sont rencontrés dans ce lot; les IDs 22 et 24 déjà relevés dans le lot précédent ne sont pas encore associés à un nom d'atlas ici. Les noms sont conservés tels qu'extraits lorsqu'ils sont isolables; pour la carte 268, l'extraction de la chaîne de nom dans `MapInfos.rxdata` n'a pas permis d'isoler proprement l'entrée. Les associations décrivent les références des données et ne valident pas visuellement l'adéquation des atlas.


## Extension du relevé — cartes 271 à 290

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 271 | Ruta 8 Oeste | 24 | `InteriorZ7.png` |
| 272 | Casa | 24 | `InteriorZ7.png` |
| 273 | El Arma Definitiva | 2 | `InteriorZ1.png` |
| 274 | Casa | 2 | `InteriorZ1.png` |
| 275 | Nom non isolé de façon fiable | 2 | `InteriorZ1.png` |
| 276 | Escena 1 | 24 | `InteriorZ7.png` |
| 277 | Ruta 8 Este | 24 | `InteriorZ7.png` |
| 278 | Hospicio Caduco | 20 | `ExteriorOtono2.png` |
| 279 | Ciudad Fluxus | 15 | `Intro.png` |
| 280 | ??? | 24 | `InteriorZ7.png` |
| 281 | Chateau Rosillon | 24 | `InteriorZ7.png` |
| 282 | FÃ¡brica de PokÃ©ball | 24 | `InteriorZ7.png` |
| 283 | TransiciÃ³n | 21 | `ExteriorInvierno.png` |
| 284 | Escena 2 | 20 | `ExteriorOtono2.png` |
| 285 | Escena | 21 | `ExteriorInvierno.png` |
| 286 | Antigua Forja Inundada | 25 | `InteriorZ8.png` |
| 287 | Gran Hotel Luminalia | 21 | `ExteriorInvierno.png` |
| 288 | Chateau Rosillon | 21 | `ExteriorInvierno.png` |
| 289 | Escena Melia 1 | 3 | `Cueva1.png` |
| 290 | Ciudad Romantis | 26 | `ExteriorInvierno3.png` |

**Note de lecture :** les 20 fichiers Map271–Map290 ont livré un champ `@tileset_id` interprétable. Les IDs 25 et 26 apparaissent pour la première fois dans ce lot. Les IDs 20, 21, 24, 25 et 26 ne reçoivent pas de nom d'atlas tant que leur correspondance n'a pas été confirmée dans la structure source. Les entrées de nom des cartes 275 et 280 sont conservées comme non fiables/non résolues, sans reconstruction à partir des chaînes voisines.


## Extension du relevé — cartes 291 à 310

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 291 | TransiciÃ³n | 30 | `ExteriorInvierno4.png` |
| 292 | CorazÃ³n del Arma | 26 | `ExteriorInvierno3.png` |
| 293 | Pueblo Petroglifo | 2 | `InteriorZ1.png` |
| 294 | Ruta 19 | 25 | `InteriorZ8.png` |
| 295 | EstaciÃ³n Luminalia | 2 | `InteriorZ1.png` |
| 296 | Chateau Rosillon | 9 | `InteriorZ3.png` |
| 297 | Intro Auxiliar | 23 | `ExteriorInvierno2.png` |
| 298 | Bosque Errante | 27 | `Cueva3.png` |
| 299 | Escena 3 | 23 | `ExteriorInvierno2.png` |
| 300 | Ruta 9 | 3 | `Cueva1.png` |
| 301 | Ruta 15 | 3 | `Cueva1.png` |
| 302 | Cueva Desenlace | 2 | `InteriorZ1.png` |
| 303 | Torre Prisma | 3 | `Cueva1.png` |
| 304 | Chateau Rosillon | 19 | `InteriorZ6.png` |
| 305 | Escena Melia 2 | 19 | `InteriorZ6.png` |
| 306 | Bosque Errante | 2 | `InteriorZ1.png` |
| 307 | Pueblo Cromlech | 2 | `InteriorZ1.png` |
| 308 | Centro PokÃ©mon | 7 | `InteriorZ2.png` |
| 309 | FÃ¡brica de PokÃ©ball | 19 | `InteriorZ6.png` |
| 310 | BahÃ­a Azul | 26 | `ExteriorInvierno3.png` |

**Note de lecture :** les 20 fichiers Map291–Map310 ont livré un champ `@tileset_id` interprétable. Deux nouveaux IDs apparaissent dans ce lot : 27 (carte 298) et 30 (carte 291). Les noms des atlas correspondant aux IDs 20 à 30 restent à confirmer dans la structure source complète; les IDs 2, 3, 7, 9 et 19 sont associés aux atlas déjà référencés. Les noms de cartes sont conservés tels qu'extraits de `MapInfos.rxdata`.


## Extension du relevé — cartes 311 à 330

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 311 | Vieja Biblioteca | 2 | `InteriorZ1.png` |
| 312 | Intro de verdad de la buena | 2 | `InteriorZ1.png` |
| 313 | Cueva Desenlace | 2 | `InteriorZ1.png` |
| 314 | Bosque Errante | 29 | `ExteriorOtono3.png` |
| 315 | Escena 4 | 3 | `Cueva1.png` |
| 316 | TransiciÃ³n | 29 | `ExteriorOtono3.png` |
| 317 | FÃ¡brica de PokÃ©ball | 27 | `Cueva3.png` |
| 318 | Cueva Talasia | 27 | `Cueva3.png` |
| 319 | Vieja Biblioteca | 27 | `Cueva3.png` |
| 320 | Intro de verdad de la buena 2 | 26 | `ExteriorInvierno3.png` |
| 321 | CafÃ© PedrÃ­n | 25 | `InteriorZ8.png` |
| 322 | Escena 5 | 25 | `InteriorZ8.png` |
| 323 | Fort LeviatÃ¡n | 28 | `submarino.png` |
| 324 | Ruta 16 | 28 | `submarino.png` |
| 325 | Bosque Errante | 27 | `Cueva3.png` |
| 326 | Columna Lanza | 27 | `Cueva3.png` |
| 327 | Ruta 6 | 27 | `Cueva3.png` |
| 328 | Palacio Luminalia | 27 | `Cueva3.png` |
| 329 | Cueva Desenlace | 26 | `ExteriorInvierno3.png` |
| 330 | Escenas Finales | 25 | `InteriorZ8.png` |

**Note de lecture :** les 20 fichiers Map311–Map330 ont livré un champ `@tileset_id` interprétable. Les IDs 25, 26, 27, 28 et 29 sont observés dans ce lot, mais leurs noms d'atlas ne sont pas encore résolus. Les IDs 2 et 3 renvoient aux atlas déjà identifiés. Les noms de cartes sont conservés tels qu'extraits de `MapInfos.rxdata`, sans correction spéculative de l'encodage.


## Extension du relevé — cartes 331 à 350

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 331 | Ruta 11 | 26 | `ExteriorInvierno3.png` |
| 332 | Gruta Helada | 25 | `InteriorZ8.png` |
| 333 | Bosque Errante | 26 | `ExteriorInvierno3.png` |
| 334 | Pueblo Profano | 2 | `InteriorZ1.png` |
| 335 | BastiÃ³n PokÃ©mon | 28 | `submarino.png` |
| 336 | OrfebrerÃ­a | 28 | `submarino.png` |
| 337 | Ciudad 1 | 28 | `submarino.png` |
| 338 | Escena 1 | 29 | `ExteriorOtono3.png` |
| 339 | Chateau Lanto | 29 | `ExteriorOtono3.png` |
| 340 | Centro PokÃ©mon | 29 | `ExteriorOtono3.png` |
| 341 | Bosque Errante | 29 | `ExteriorOtono3.png` |
| 342 | Pantano Profano | 29 | `ExteriorOtono3.png` |
| 343 | Centro PokÃ©mon | 29 | `ExteriorOtono3.png` |
| 344 | BastiÃ³n PokÃ©mon | 29 | `ExteriorOtono3.png` |
| 345 | Ciudad 2 | 31 | `InteriorZ9.png` |
| 346 | Chateau Lanto | 2 | `InteriorZ1.png` |
| 347 | TransiciÃ³n | 1 | `ExteriorPrimavera.png` |
| 348 | Bosque Errante | 29 | `ExteriorOtono3.png` |
| 349 | Pueblo Cromlech | 3 | `Cueva1.png` |
| 350 | Pantano Profano | 3 | `Cueva1.png` |

**Note de lecture :** les 20 fichiers Map331–Map350 ont livré un champ `@tileset_id` interprétable. L'ID 31 apparaît pour la première fois (carte 345). Les IDs 25 à 31 restent sans nom d'atlas confirmé; les associations déjà établies pour les IDs 1, 2 et 3 sont reprises. Les noms de cartes sont conservés tels qu'extraits de `MapInfos.rxdata`.


## Extension du relevé — cartes 351 à 370

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 351 | Centro PokÃ©mon | 3 | `Cueva1.png` |
| 352 | TransiciÃ³n | 16 | `InteriorZ5.png` |
| 353 | Manantial Profundo | 32 | `ExteriorPrimavera5.png` |
| 354 | Ruta 11 | 36 | `ExteriorFinal1.png` |
| 355 | Casa | 32 | `ExteriorPrimavera5.png` |
| 356 | Bosque Errante | 32 | `ExteriorPrimavera5.png` |
| 357 | Escena 2 | 2 | `InteriorZ1.png` |
| 358 | Cueva LÃ³brega | 33 | `ExteriorRaro1.png` |
| 359 | Casa | 33 | `ExteriorRaro1.png` |
| 360 | Centro PokÃ©mon | 33 | `ExteriorRaro1.png` |
| 361 | Ilusiones 1 | 35 | `ExteriorRaro3.png` |
| 362 | Chateau Lanto | 35 | `ExteriorRaro3.png` |
| 363 | Ruta 17 | 2 | `InteriorZ1.png` |
| 364 | Ruta 23 | 2 | `InteriorZ1.png` |
| 365 | Pueblo Lienzo | 32 | `ExteriorPrimavera5.png` |
| 366 | Bosque Ladera | 32 | `ExteriorPrimavera5.png` |
| 367 | CafÃ© Soleil | 32 | `ExteriorPrimavera5.png` |
| 368 | Casa | 32 | `ExteriorPrimavera5.png` |
| 369 | Ilusiones 2 | 32 | `ExteriorPrimavera5.png` |
| 370 | Chateau Lanto | 32 | `ExteriorPrimavera5.png` |

**Note de lecture :** les 20 fichiers Map351–Map370 ont livré un champ `@tileset_id` interprétable. Nouveaux IDs rencontrés : 32, 33, 35 et 36. Les IDs 2, 3 et 16 sont associés à des atlas déjà identifiés. Les IDs 32, 33, 35 et 36 restent sans nom d'atlas confirmé; les noms des cartes sont conservés tels qu'extraits de `MapInfos.rxdata`.


## Extension du relevé — cartes 371 à 390

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 371 | Gruta Helada | 32 | `ExteriorPrimavera5.png` |
| 372 | Pesadilla del Circo | 32 | `ExteriorPrimavera5.png` |
| 373 | EpÃ­logo | 36 | `ExteriorFinal1.png` |
| 374 | Catacumbas Meridionales | 38 | `InteriorZ10.png` |
| 375 | CafÃ© Concordia | 39 | `InteriorZ11.png` |
| 376 | PrisiÃ³n del Olvido | 37 | `ExteriorFinal2.png` |
| 377 | Ilusiones 3 | 38 | `InteriorZ10.png` |
| 378 | Pueblo BodegÃ³n | 38 | `InteriorZ10.png` |
| 379 | Casa | 38 | `InteriorZ10.png` |
| 380 | EstaciÃ³n Luminalia | 38 | `InteriorZ10.png` |
| 381 | EpÃ­logo 2 | 37 | `ExteriorFinal2.png` |
| 382 | GuarderÃ­a PokÃ©mon | 37 | `ExteriorFinal2.png` |
| 383 | CafÃ© Can Can | 38 | `InteriorZ10.png` |
| 384 | Ciudad Fractal | 32 | `ExteriorPrimavera5.png` |
| 385 | Guarida Team Flare | 38 | `InteriorZ10.png` |
| 386 | Centro PokÃ©mon | 38 | `InteriorZ10.png` |
| 387 | Gruta Helada | 32 | `ExteriorPrimavera5.png` |
| 388 | Ruta 24 | 32 | `ExteriorPrimavera5.png` |
| 389 | EpÃ­logo 3 | 38 | `InteriorZ10.png` |
| 390 | Casa | 38 | `InteriorZ10.png` |

**Note de lecture :** les 20 fichiers Map371–Map390 ont livré un champ `@tileset_id` interprétable. Nouveaux IDs rencontrés : 37, 38 et 39. Les IDs 32 et 36 réapparaissent. Aucun nom d'atlas n'est attribué aux IDs 32 et supérieurs sans confirmation dans la table source. Les noms sont conservés tels qu'extraits de `MapInfos.rxdata`.


## Extension du relevé — cartes 391 à 410

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 391 | Casa | 35 | `ExteriorRaro3.png` |
| 392 | Centro PokÃ©mon | 35 | `ExteriorRaro3.png` |
| 393 | Guarida Team Flare | 38 | `InteriorZ10.png` |
| 394 | BastiÃ³n PokÃ©mon | 2 | `InteriorZ1.png` |
| 395 | Casa | 12 | `InteriorZ4.png` |
| 396 | Vieja JugueterÃ­a | 2 | `InteriorZ1.png` |
| 397 | Otro Lugar | 39 | `InteriorZ11.png` |
| 398 | TransiciÃ³n | 38 | `InteriorZ10.png` |
| 399 | SalÃ³n Furfrou | 2 | `InteriorZ1.png` |
| 400 | Casa | 38 | `InteriorZ10.png` |
| 401 | Carpa | 38 | `InteriorZ10.png` |
| 402 | Ciudad Batik | 12 | `InteriorZ4.png` |
| 403 | Restaurante Le Chonk | 38 | `InteriorZ10.png` |
| 404 | Costa Sanguina | 38 | `InteriorZ10.png` |
| 405 | Casa | 39 | `InteriorZ11.png` |
| 406 | Catedral SeÃ±orial | 2 | `InteriorZ1.png` |
| 407 | Cueva Refulgente | 38 | `InteriorZ10.png` |
| 408 | Casa | 38 | `InteriorZ10.png` |
| 409 | Escena Liga | 39 | `InteriorZ11.png` |
| 410 | Circo Sanguino | 39 | `InteriorZ11.png` |

**Note de lecture :** les 20 fichiers Map391–Map410 ont livré un champ `@tileset_id` interprétable. Les IDs 2 et 12 renvoient aux atlas déjà identifiés (`InteriorZ1.png`, `InteriorZ4.png`). Les IDs 35, 38 et 39 réapparaissent; leurs noms d'atlas restent à confirmer. Les noms sont conservés tels qu'extraits de `MapInfos.rxdata`.


## Extension du relevé — cartes 411 à 430

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 411 | Otro Lugar | 39 | `InteriorZ11.png` |
| 412 | Batalla de Kalos Este | 39 | `InteriorZ11.png` |
| 413 | Ruta 2 | 39 | `InteriorZ11.png` |
| 414 | Catedral SeÃ±orial | 42 | `ExteriorFinal3.png` |
| 415 | Pesadilla del Circo | 39 | `InteriorZ11.png` |
| 416 | Escena Entrenamiento 1 | 44 | `InteriorZ12.png` |
| 417 | Santuario Prosperidad | 39 | `InteriorZ11.png` |
| 418 | Ruta 3 | 39 | `InteriorZ11.png` |
| 419 | GalerÃ­a de Arte | 39 | `InteriorZ11.png` |
| 420 | Isla Montesanto | 40 | `Cueva4.png` |
| 421 | Otro Lugar | 42 | `ExteriorFinal3.png` |
| 422 | Santuario Prosperidad | 37 | `ExteriorFinal2.png` |
| 423 | Escena Entrenamiento 2 | 39 | `InteriorZ11.png` |
| 424 | Ciudad Yantra | 39 | `InteriorZ11.png` |
| 425 | Escena | 39 | `InteriorZ11.png` |
| 426 | Batalla de Kalos Este | 16 | `InteriorZ5.png` |
| 427 | Cueva Grisalla | 14 | `ExteriorPrimavera3.png` |
| 428 | Casa | 47 | `ArmaDefinitiva2.png` |
| 429 | Ciudad Yantra | 39 | `InteriorZ11.png` |
| 430 | Escena Entrenamiento 3 | 39 | `InteriorZ11.png` |

**Note de lecture :** les 20 fichiers Map411–Map430 ont livré un champ `@tileset_id` interprétable. Les IDs 14 et 16 renvoient aux atlas déjà identifiés (`ExteriorPrimavera3.png` et `InteriorZ5.png`). Les IDs 37, 39, 40, 42, 44 et 47 restent à résoudre; aucune association n'est déduite du nom de la carte.


## Extension du relevé — cartes 431 à 450

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 431 | Escena Mega 1 | 38 | `InteriorZ10.png` |
| 432 | Puerta Yantra | 37 | `ExteriorFinal2.png` |
| 433 | Criptas de Luminalia | 3 | `Cueva1.png` |
| 434 | Ruta 5 | 37 | `ExteriorFinal2.png` |
| 435 | Antigua Forja Inundada | 14 | `ExteriorPrimavera3.png` |
| 436 | Maraña Oscura | 14 | `ExteriorPrimavera3.png` |
| 437 | Escena Mega 2 | 32 | `ExteriorPrimavera5.png` |
| 438 | Hotel Exótico | 32 | `ExteriorPrimavera5.png` |
| 439 | Pantano Profano | 32 | `ExteriorPrimavera5.png` |
| 440 | Orfanato | 32 | `ExteriorPrimavera5.png` |
| 441 | Antigua Forja Inundada | 32 | `ExteriorPrimavera5.png` |
| 442 | Puerta Yantra | 32 | `ExteriorPrimavera5.png` |
| 443 | Isla Certijo | 33 | `ExteriorRaro1.png` |
| 444 | Almacén de Pokémon | 33 | `ExteriorRaro1.png` |
| 445 | Torre Prisma | 33 | `ExteriorRaro1.png` |
| 446 | Sala del Árbol Eterno | 2 | `InteriorZ1.png` |
| 447 | Escena | 15 | `Intro.png` |
| 448 | Santuario de los Reyes | 14 | `ExteriorPrimavera3.png` |
| 449 | Escena | 36 | `ExteriorFinal1.png` |
| 450 | Torre Prisma | 41 | `ExteriorFinal1Aux.png` |

**Note de lecture :** les 20 fichiers Map431–Map450 ont livré un champ `@tileset_id` interprétable. Les IDs 2, 3, 14 et 15 renvoient aux atlas déjà identifiés (`InteriorZ1.png`, `Cueva1.png`, `ExteriorPrimavera3.png`, `Intro.png`). Les IDs 32, 33, 36, 37, 38 et 41 restent à résoudre; aucune association n'est déduite du nom de la carte.


## Extension du relevé — cartes 451 à 470

Les noms proviennent de `MapInfos.rxdata` et les IDs du champ `@tileset_id` lu dans chaque fichier de carte. Les atlas des IDs déjà confirmés sont indiqués ; les autres restent à confirmer dans la table source.

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 451 | Almacén de Pokémon | 14 | `ExteriorPrimavera3.png` |
| 452 | Torre Prisma | 2 | `InteriorZ1.png` |
| 453 | Sala del Árbol Eterno | 37 | `ExteriorFinal2.png` |
| 454 | Escena | 37 | `ExteriorFinal2.png` |
| 455 | Santuario de los Reyes | 1 | `ExteriorPrimavera.png` |
| 456 | Escena | 1 | `ExteriorPrimavera.png` |
| 457 | Torre Prisma | 19 | `InteriorZ6.png` |
| 458 | Pirineos de Kalos | 37 | `ExteriorFinal2.png` |
| 459 | Fort Leviatán | 15 | `Intro.png` |
| 460 | Centro Pokémon | 43 | `ExteriorExtranjero.png` |
| 461 | Bastión Pokémon | 42 | `ExteriorFinal3.png` |
| 462 | Ciudad Óleo | 42 | `ExteriorFinal3.png` |
| 463 | Palacio Luminalia | 2 | `InteriorZ1.png` |
| 464 | Fort Leviatán | 2 | `InteriorZ1.png` |
| 465 | Pirineos de Kalos | 40 | `Cueva4.png` |
| 466 | Maraña Oscura | 42 | `ExteriorFinal3.png` |
| 467 | Escena 1 | 42 | `ExteriorFinal3.png` |
| 468 | Palacio Luminalia | 31 | `InteriorZ9.png` |
| 469 | Centro Pokémon | 30 | `ExteriorInvierno4.png` |
| 470 | Bastión Pokémon | 45 | `ArmaDefinitiva.png` |


## Extension du relevé — cartes 471 à 490

Les noms proviennent de `MapInfos.rxdata` et les IDs du champ `@tileset_id` lu dans chaque fichier de carte. Les atlas des IDs déjà confirmés sont indiqués ; les autres restent à confirmer dans la table source.

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 471 | Maraña Oscura | 45 | `ArmaDefinitiva.png` |
| 472 | Fort Leviatán | 45 | `ArmaDefinitiva.png` |
| 473 | Pirineos de Kalos | 45 | `ArmaDefinitiva.png` |
| 474 | Escena 2 | 45 | `ArmaDefinitiva.png` |
| 475 | Fondo del Lago | 45 | `ArmaDefinitiva.png` |
| 476 | Bastión Pokémon | 45 | `ArmaDefinitiva.png` |
| 477 | Palacio Luminalia | 45 | `ArmaDefinitiva.png` |
| 478 | Torre Prisma | 2 | `InteriorZ1.png` |
| 479 | Pirineos de Kalos | 46 | `ExteriorFinal3Aux.png` |
| 480 | Petrocueva | 42 | `ExteriorFinal3.png` |
| 481 | Fondo del Lago | 42 | `ExteriorFinal3.png` |
| 482 | Palacio Luminalia | 42 | `ExteriorFinal3.png` |
| 483 | Casa | 46 | `ExteriorFinal3Aux.png` |
| 484 | Escena 3 | 46 | `ExteriorFinal3Aux.png` |
| 485 | Torre Prisma | 46 | `ExteriorFinal3Aux.png` |
| 486 | Centro Pokémon | 45 | `ArmaDefinitiva.png` |
| 487 | Catacumbas Septentrionales | 37 | `ExteriorFinal2.png` |
| 488 | Café Bohemien | 47 | `ArmaDefinitiva2.png` |
| 489 | Escena Crisanto | 16 | `InteriorZ5.png` |
| 490 | Antigua Forja Inundada | 47 | `ArmaDefinitiva2.png` |


## Extension du relevé — cartes 491 à 507

Les IDs proviennent du champ `@tileset_id` lu dans chaque fichier de carte. Les noms des cartes 502–507 n'ont pas pu être isolés de façon fiable avec le décodeur limité de `MapInfos.rxdata` ; ils sont donc laissés explicitement non résolus. Le nom `???` de la carte 498 est conservé tel qu'il apparaît dans la source.

| Carte | Nom dans MapInfos | Tileset ID | Atlas |
|---:|---|---:|---|
| 491 | Escena 4 | 47 | `ArmaDefinitiva2.png` |
| 492 | Cámara Druídica | 47 | `ArmaDefinitiva2.png` |
| 493 | Casa | 47 | `ArmaDefinitiva2.png` |
| 494 | Expansiones de Luminalia - Oeste | 47 | `ArmaDefinitiva2.png` |
| 495 | Casa | 47 | `ArmaDefinitiva2.png` |
| 496 | Escena Crisanto 2 | 42 | `ExteriorFinal3.png` |
| 497 | Antigua Forja Inundada | 42 | `ExteriorFinal3.png` |
| 498 | ??? | 42 | `ExteriorFinal3.png` |
| 499 | Expansiones de Luminalia - Este | 47 | `ArmaDefinitiva2.png` |
| 500 | Hostal Batik | 42 | `ExteriorFinal3.png` |
| 501 | Estación de Servicio | 42 | `ExteriorFinal3.png` |
| 502 | Nom non isolé de façon fiable | 42 | `ExteriorFinal3.png` |
| 503 | Nom non isolé de façon fiable | 1 | `ExteriorPrimavera.png` |
| 504 | Nom non isolé de façon fiable | 1 | `ExteriorPrimavera.png` |
| 505 | Nom non isolé de façon fiable | 48 | `ExteriorEpilogo.png` |
| 506 | Nom non isolé de façon fiable | 48 | `ExteriorEpilogo.png` |
| 507 | Nom non isolé de façon fiable | 48 | `ExteriorEpilogo.png` |


## Table source `Tilesets.rxdata` — décodage vérifié

Le fichier `assets/pokemon-z/source-data/Data/Tilesets.rxdata` a été relu depuis le dépôt (blob SHA `e86e68dab7b9a2076e0afa362f0520f811c59ff0`). Son en-tête est Ruby Marshal 4.8. La structure a été parcourue jusqu'à la fin du flux : 1 813 808 octets consommés, aucun octet restant. Le tableau contient 51 entrées : l'entrée d'index 0 est `nil`, puis les IDs 1 à 50. Les objets `RPG::Tileset` exposent `@id`, `@name` et `@tileset_name`.

| ID | Nom source (`@name`) | Nom de fichier (`@tileset_name`) |
|---:|---|---|
| 1 | Exterior Primavera | `ExteriorPrimavera` |
| 2 | Interior 1 | `InteriorZ1` |
| 3 | Cueva 1 | `Cueva1` |
| 4 | Exterior Otono | `ExteriorOtono` |
| 5 | Exterior Verano | `ExteriorVerano` |
| 6 | Exterior Verano 2 | `ExteriorVerano2` |
| 7 | Interior 2 | `InteriorZ2` |
| 8 | Exterior Verano 3 | `ExteriorVerano3` |
| 9 | Interior 3 | `InteriorZ3` |
| 10 | Interior 2Aux | `InteriorZ2Aux` |
| 11 | Interior 2 BW | `InteriorZ2BW` |
| 12 | Interior 4 | `InteriorZ4` |
| 13 | Exterior Primavera 2 | `ExteriorPrimavera2` |
| 14 | Exterior Primavera 3 | `ExteriorPrimavera3` |
| 15 | Intro | `Intro` |
| 16 | Interior 5 | `InteriorZ5` |
| 17 | Exterior Primavera 4 | `ExteriorPrimavera4` |
| 18 | Interior Malvo | `InteriorZMalvo` |
| 19 | Interior 6 | `InteriorZ6` |
| 20 | Exterior Otono 2 | `ExteriorOtono2` |
| 21 | Exterior Invierno | `ExteriorInvierno` |
| 22 | Cueva 2 | `Cueva2` |
| 23 | Exterior Invierno 2 | `ExteriorInvierno2` |
| 24 | Interior 7 | `InteriorZ7` |
| 25 | Interior 8 | `InteriorZ8` |
| 26 | Exterior Invierno 3 | `ExteriorInvierno3` |
| 27 | Cueva 3 | `Cueva3` |
| 28 | Submarino | `submarino` |
| 29 | Exterior Otono 3 | `ExteriorOtono3` |
| 30 | Exterior Invierno 4 | `ExteriorInvierno4` |
| 31 | Interior 9 | `InteriorZ9` |
| 32 | Exterior Primavera 5 | `ExteriorPrimavera5` |
| 33 | Exterior Raro 1 | `ExteriorRaro1` |
| 34 | Exterior Raro 2 | `ExteriorRaro2` |
| 35 | Exterior Raro 3 | `ExteriorRaro3` |
| 36 | Exterior Final 1 | `ExteriorFinal1` |
| 37 | Exterior Final 2 | `ExteriorFinal2` |
| 38 | Interior 10 | `InteriorZ10` |
| 39 | Interior 11 | `InteriorZ11` |
| 40 | Cueva 4 | `Cueva4` |
| 41 | Exterior Final 1Aux | `ExteriorFinal1Aux` |
| 42 | Exterior Final 3 | `ExteriorFinal3` |
| 43 | Exterior Extranjero | `ExteriorExtranjero` |
| 44 | Interior 12 | `InteriorZ12` |
| 45 | ArmaDefinitiva | `ArmaDefinitiva` |
| 46 | Exterior Final 3Aux | `ExteriorFinal3Aux` |
| 47 | ArmaDefinitiva 2 | `ArmaDefinitiva2` |
| 48 | Exterior Epilogo | `ExteriorEpilogo` |

Les IDs 49 et 50 existent dans la table, mais leurs champs `@name` et `@tileset_name` sont vides ; ils ne sont donc pas assimilés à des atlas utilisables. Les associations de cartes sont résolues par correspondance exacte entre `@tileset_id` dans chaque `MapXXX.rxdata` et `@id` dans cette table.
