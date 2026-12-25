# État des bibliothèques et travaux restants

État relevé sur `main` le 25 décembre 2026. Les chiffres ci-dessous proviennent des manifestes et rapports déjà présents dans le dépôt ; ils ne remplacent pas un contrôle visuel exhaustif de chaque ressource.

## 1. Bibliothèque Re:Union DX (bibliothèque appelée « XDRP » dans la demande)

Emplacement principal : `assets/reunion-dx/`.

### Données brutes

`assets/reunion-dx/data/source/` contient 39 fichiers de données brutes, consignés dans `assets/reunion-dx/data/DATA_IMPORT_MANIFEST.json`. Les domaines couverts comprennent notamment :
- espèces, formes, métriques et Pokédex ;
- capacités, talents, types, objets, baies ;
- données de dresseurs, équipes et tournois ;
- rencontres et paramètres de donjons ;
- cartes, connexions, métadonnées et tilesets ;
- messages de jeu, dont anglais et français ;
- correspondances capacités/animations et règles.

Les fichiers sont conservés comme sources. Plusieurs sont des formats binaires propres au jeu (`.dat`, `.ebdx`, listes, etc.). Ils ne sont pas automatiquement compatibles avec RPG Maker XP, Essentials ou PSDK. Il faudra les décoder/exporter et remapper les données utiles au moteur choisi.

### Bibliothèque graphique

`assets/reunion-dx/library/Graphics/` contient une grande collection de ressources. Les familles présentes comprennent notamment :
- `Battlers` : sprites de combat avant/arrière et variantes ;
- `Animations` : effets de capacités, animations d'état et effets d'environnement ;
- `Battlebacks` : fonds de combat et bases associées, avec certains dossiers `unused` ;
- `Characters` : personnages, PNJ, Pokémon d'overworld, suiveurs et autres sprites ;
- autres familles graphiques du pack (à cartographier selon les besoins du moteur).

Il s'agit d'une bibliothèque de ressources, pas d'une scène de jeu déjà assemblée. Les noms de fichiers, conventions de cadrage, transparences, animations, variantes shiny et compatibilités doivent être vérifiés au moment de l'import.

### Réconciliation du staging

Le rapport `assets/reunion-dx/RECONCILIATION_STAGING_VS_LIBRARY.md` indique, pour le périmètre comparé :
- 19 171 fichiers dans le staging ;
- 18 490 déjà importés dans la bibliothèque source ;
- 681 exclus selon la politique d'interface ;
- 0 fichier manquant ;
- 0 différence de taille ou de SHA-256.

Répartition déclarée dans ce rapport :
| Catégorie | Staging | Importés | Exclus |
|---|---:|---:|---:|
| Pokémon | 4 122 | 4 121 | 1 |
| Personnages / PNJ | 4 416 | 4 416 | 0 |
| Objets | 990 | 989 | 1 |
| Environnements / tilesets | 569 | 569 | 0 |
| Interface | 635 | 0 | 635 |
| Combats / effets | 8 439 | 8 395 | 44 |

Les ressources UI exclues ne sont pas déclarées perdues : le rapport dit qu'elles restent dans le staging. La bibliothèque UI de Pokémon Z a été privilégiée pour Sunset Arise. Les chemins d'origine sont conservés afin d'éviter les doublons.

**Ce que ce rapport prouve :** l'intégrité du périmètre comparé au moment de la réconciliation. **Ce qu'il ne prouve pas :** compatibilité avec le futur moteur, qualité de chaque image, droits de redistribution, ni couverture fonctionnelle complète du jeu.

## 2. Ressources Pokémon Z

Emplacement : `assets/pokemon-z/`.

Le dépôt contient des ressources réparties notamment entre :
- `interface/` : animations, fonds de combat et éléments d'interface ;
- `pokemon/` et `battle/` : ressources Pokémon et combat ;
- `characters/` : personnages ;
- `items/` : objets ;
- `world/` : éléments d'environnement ;
- `source-data/` : données source Pokémon Z.

Les manifestes `IMPORT_MANIFEST.json` et `source-data/SOURCE_DATA_MANIFEST.json` permettent de retrouver provenance, chemin source, dimensions, taille et empreintes pour les imports consignés. Le README de `source-data` précise que les données brutes ont été copiées sans modification et que les scripts, plugins, exécutables et fichiers audio ne font pas partie de cet import.

À faire : vérifier chaque famille nécessaire, les formats d'origine et les droits avant conversion ou redistribution. Ne pas exécuter ni importer aveuglément les données binaires.

## 3. Autres ressources déjà rangées dans le dépôt

| Emplacement | Contenu repéré | À faire plus tard |
|---|---|---|
| `assets/pokemon/battle/` | Sprites de combat, sources candidates, ressources EBDX et Mega | Vérifier couverture avant/arrière, formes, shiny, animations et formats |
| `assets/pokemon/box/` | Icônes de boîte/équipe et ressources candidates | Compléter les espèces/formes manquantes et uniformiser le cadrage |
| `assets/pokemon/overworld/` | Pokémon visibles sur la carte / suiveurs | Vérifier couverture, directions, animations et comportement de marche |
| `assets/pokemon/footprints/` | Empreintes | Vérifier les espèces manquantes |
| `assets/characters/overworld/` | Packs de personnages/overworld, dont ressources DS | Sélectionner les bases de dresseurs et PNJ cohérentes avec l'esthétique voulue |
| `assets/items/pokesprite/` | Icônes d'objets | Vérifier complétude, attribution et licence |
| `assets/audio/` | Musiques, ambiances, cris Pokémon et effets sonores | Vérifier droits, attribution, formats et alternatives utilisables |

Les dossiers `candidates` indiquent des ressources candidates ou en cours de classement ; leur présence ne vaut pas validation finale.

## 4. Priorités de reprise de la bibliothèque

1. **Sauvegarder le dépôt complet** et ses manifestes avant toute manipulation.
2. Faire un index humain des grandes familles et des sources, sans déplacer les fichiers.
3. Pour chaque pack, conserver : source d'origine, auteur, URL d'origine si connue, autorisation exacte, attribution exigée, permission de modification/conversion, permission de redistribution publique et date/preuve.
4. Faire une matrice de compatibilité avec le moteur finalement choisi : format, taille, transparence, animation, convention de nommage, conversion nécessaire.
5. Vérifier les lacunes Pokémon : formes, variantes régionales, shiny, sprites avant/arrière, suiveurs/overworld, icônes PC/équipe, Mega et formes spéciales.
6. Compléter l'index des personnages, objets, tilesets, interfaces, battlebacks, effets et sons.
7. Ne jamais supprimer les sources originales après conversion : conserver source + version convertie + fiche de conversion.

## 5. Droits et prudence

Le propriétaire a signalé avoir obtenu certaines autorisations verbales auprès de créateurs de ressources, parfois avec enregistrement d'appel. Ces déclarations doivent être vérifiées pack par pack avant une redistribution publique : une autorisation d'utilisation dans un projet non lucratif ne couvre pas nécessairement la modification, la conversion, le réhébergement dans un dépôt public ou la redistribution sur navigateur/mobile.

Les éléments Pokémon officiels restent soumis aux droits de leurs titulaires. Le dépôt public ne constitue pas, à lui seul, une autorisation de republier ces ressources. Garder les preuves d'autorisation hors des informations sensibles et consigner uniquement les conditions utiles dans un registre.

## 6. Éléments externes à récupérer — IMPORTANT

Le propriétaire doit récupérer depuis son compte cloud **le fichier qui contient les paramètres d'apparition des Pokémon** (rencontres/spawns : espèces, zones, conditions, probabilités, niveaux ou paramètres associés).

- Le nom exact du fichier et son emplacement cloud ne sont pas connus dans le dépôt actuel.
- Ne pas remplacer ce fichier par les données de rencontres de Re:Union DX ou Pokémon Z : il s'agit d'un fichier externe du projet qui doit être récupéré tel quel.
- À la reprise, télécharger une copie originale, la conserver dans une sauvegarde privée, puis décider avec le moteur choisi comment en extraire les paramètres.
- Ajouter ensuite au dépôt un export documenté si les droits et le format le permettent ; garder la source originale intacte.

C'est un élément de reprise obligatoire : sans lui, la configuration d'apparition définie séparément risque d'être oubliée, même si le reste de la bibliothèque est conservé.
