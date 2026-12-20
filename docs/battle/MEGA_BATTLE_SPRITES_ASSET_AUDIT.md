# Inventaire des sprites de combat des formes Méga

Date : 20 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : audit d'inventaire du dépôt ; aucune importation ni modification d'assets réalisée dans cette étape.

## 1. Résultat de l'audit

Comparaison automatisée des 97 formes techniques du catalogue Méga avec les identifiants de la base PokeAPI présente dans le dépôt (`data/pokemon/pokeapi/v2/csv/pokemon.csv`) et l'arborescence GitHub de `assets/pokemon/showdown/`.

- Formes Méga techniques examinées : **97**.
- Formes disposant des quatre fichiers attendus : **57**.
- Formes sans les fichiers correspondants : **40**.
- Pour chaque forme présente, les quatre variantes existent : sprite animé de face, sprite animé de dos, face chromatique et dos chromatique.
- Les fichiers sont des GIF de sprites de combat identifiés par l'identifiant numérique PokeAPI du Pokémon-forme.
- Les formes manquantes ne sont pas représentées par un sprite Méga dédié dans l'arborescence contrôlée. Le sprite normal de l'espèce de base ne constitue pas un substitut valide à sa forme Méga.

Le contrôle porte sur la présence des fichiers et leur correspondance par identifiant. Il ne certifie pas encore leur qualité visuelle image par image, leur cadence, leur transparence, leur poids en mémoire ni leur rendu sur iPhone/Android.

## 2. Légende des colonnes

- **Face** : `assets/pokemon/showdown/{id}.gif`
- **Dos** : `assets/pokemon/showdown/back/{id}.gif`
- **Face shiny** : `assets/pokemon/showdown/shiny/{id}.gif`
- **Dos shiny** : `assets/pokemon/showdown/back/shiny/{id}.gif`

✓ = fichier trouvé dans le dépôt ; — = fichier absent.

## 3. Correspondance forme par forme

| Identifiant de forme | ID PokeAPI | Face | Dos | Face shiny | Dos shiny | État |
|---|---:|:---:|:---:|:---:|:---:|---|
| venusaur-mega | 10033 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| charizard-mega-x | 10034 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| charizard-mega-y | 10035 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| blastoise-mega | 10036 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| alakazam-mega | 10037 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| gengar-mega | 10038 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| kangaskhan-mega | 10039 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| pinsir-mega | 10040 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| gyarados-mega | 10041 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| aerodactyl-mega | 10042 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| mewtwo-mega-x | 10043 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| mewtwo-mega-y | 10044 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| ampharos-mega | 10045 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| scizor-mega | 10046 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| heracross-mega | 10047 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| houndoom-mega | 10048 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| tyranitar-mega | 10049 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| blaziken-mega | 10050 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| gardevoir-mega | 10051 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| mawile-mega | 10052 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| aggron-mega | 10053 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| medicham-mega | 10054 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| manectric-mega | 10055 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| banette-mega | 10056 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| absol-mega | 10057 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| garchomp-mega | 10058 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| lucario-mega | 10059 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| abomasnow-mega | 10060 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| latias-mega | 10062 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| latios-mega | 10063 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| swampert-mega | 10064 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| sceptile-mega | 10065 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| sableye-mega | 10066 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| altaria-mega | 10067 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| gallade-mega | 10068 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| audino-mega | 10069 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| sharpedo-mega | 10070 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| slowbro-mega | 10071 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| steelix-mega | 10072 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| pidgeot-mega | 10073 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| glalie-mega | 10074 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| diancie-mega | 10075 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| metagross-mega | 10076 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| rayquaza-mega | 10079 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| camerupt-mega | 10087 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| lopunny-mega | 10088 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| salamence-mega | 10089 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| beedrill-mega | 10090 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| clefable-mega | 10278 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| victreebel-mega | 10279 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| starmie-mega | 10280 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| dragonite-mega | 10281 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| meganium-mega | 10282 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| feraligatr-mega | 10283 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| skarmory-mega | 10284 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| froslass-mega | 10285 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| emboar-mega | 10286 | ✓ | ✓ | ✓ | ✓ | Présent (4 variantes) |
| excadrill-mega | 10287 | — | — | — | — | Absent |
| scolipede-mega | 10288 | — | — | — | — | Absent |
| scrafty-mega | 10289 | — | — | — | — | Absent |
| eelektross-mega | 10290 | — | — | — | — | Absent |
| chandelure-mega | 10291 | — | — | — | — | Absent |
| chesnaught-mega | 10292 | — | — | — | — | Absent |
| delphox-mega | 10293 | — | — | — | — | Absent |
| greninja-mega | 10294 | — | — | — | — | Absent |
| pyroar-mega | 10295 | — | — | — | — | Absent |
| floette-mega | 10296 | — | — | — | — | Absent |
| malamar-mega | 10297 | — | — | — | — | Absent |
| barbaracle-mega | 10298 | — | — | — | — | Absent |
| dragalge-mega | 10299 | — | — | — | — | Absent |
| hawlucha-mega | 10300 | — | — | — | — | Absent |
| zygarde-mega | 10301 | — | — | — | — | Absent |
| drampa-mega | 10302 | — | — | — | — | Absent |
| falinks-mega | 10303 | — | — | — | — | Absent |
| raichu-mega-x | 10304 | — | — | — | — | Absent |
| raichu-mega-y | 10305 | — | — | — | — | Absent |
| chimecho-mega | 10306 | — | — | — | — | Absent |
| absol-mega-z | 10307 | — | — | — | — | Absent |
| staraptor-mega | 10308 | — | — | — | — | Absent |
| garchomp-mega-z | 10309 | — | — | — | — | Absent |
| lucario-mega-z | 10310 | — | — | — | — | Absent |
| heatran-mega | 10311 | — | — | — | — | Absent |
| darkrai-mega | 10312 | — | — | — | — | Absent |
| golurk-mega | 10313 | — | — | — | — | Absent |
| meowstic-male-mega | 10314 | — | — | — | — | Absent |
| crabominable-mega | 10315 | — | — | — | — | Absent |
| golisopod-mega | 10316 | — | — | — | — | Absent |
| magearna-mega | 10317 | — | — | — | — | Absent |
| magearna-original-mega | 10318 | — | — | — | — | Absent |
| zeraora-mega | 10319 | — | — | — | — | Absent |
| scovillain-mega | 10320 | — | — | — | — | Absent |
| glimmora-mega | 10321 | — | — | — | — | Absent |
| tatsugiri-curly-mega | 10322 | — | — | — | — | Absent |
| tatsugiri-droopy-mega | 10323 | — | — | — | — | Absent |
| tatsugiri-stretchy-mega | 10324 | — | — | — | — | Absent |
| baxcalibur-mega | 10325 | — | — | — | — | Absent |
| meowstic-female-mega | 10326 | — | — | — | — | Absent |

## 4. Interprétation

Les GIF déjà présents constituent une base de sprites animés de combat pour les formes Méga marquées présentes dans la base PokeAPI. Ils ne constituent **pas** une animation complète de Méga-Évolution : ils représentent l'état du Pokémon pendant le combat, et non la séquence montrant le Dresseur, la Gemme Sésame, la Méga-Gemme, le lien énergétique, l'enveloppement et la transformation.

L'animation dédiée décrite dans `GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md` reste donc à créer ou à obtenir légalement. Les 40 formes absentes nécessitent également des sprites Méga de combat adaptés avant de pouvoir disposer d'une présentation animée cohérente. Les fichiers normaux de ces espèces peuvent exister sans que leur forme Méga soit présente.

## 5. Limites et droits

- Cet inventaire vérifie les chemins et identifiants de fichiers, pas la licence individuelle de chaque sprite.
- Les droits d'utilisation des GIF ont été rapportés par l'utilisateur comme accordés par Smogon ; cette déclaration n'a pas été vérifiée indépendamment.
- La licence MIT de Pokémon Showdown couvre son code et les éléments distribués sous cette licence, mais ne donne pas à elle seule les droits sur les marques Pokémon ni sur les illustrations officielles ou tierces.
- Aucune ressource nouvelle n'a été téléchargée, copiée, convertie ou modifiée pendant cet audit.
- Les 97 lignes correspondent au catalogue technique PokeAPI ; elles ne définissent pas les Méga-Évolutions qui seront retenues dans le Pokédex final de Sunset Arise.

## 6. Sources internes

- Catalogue des formes : `docs/battle/MEGA_EVOLUTION_OFFICIAL_FORMS_CATALOG.md`.
- Données d'identifiants : `data/pokemon/pokeapi/v2/csv/pokemon.csv`.
- Assets contrôlés : `assets/pokemon/showdown/`.
- Source Showdown et provenance : `third_party/pokemon-showdown/SOURCE_MANIFEST.md` et `docs/third-party/pokemon-showdown/LICENSE.md`.
- Spécification de l'animation dédiée : `docs/battle/GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md`.


## 7. Évaluation d'une source externe pour les 40 formes absentes

### 7.1 Open-Source EBDX Renovation Project

Source candidate : https://github.com/ChromeValiant/Pokemon-Essentials-21-With-Unofficial-EBDX et fiche https://eeveeexpo.com/resources/1831/.

La fiche annonce des sprites animés des générations 1 à 9, y compris les Méga-Évolutions de Légendes Pokémon : Z-A. La mise à jour 3.0 du 30 septembre 2026 précise que la refonte couvre toutes les Méga-Évolutions sauf Mewtwo, Rayquaza et Manectric. Elle crédite notamment Aronousqui20 (communauté La Base de Sky) et Ghasty_001. Le projet annonce également des métriques de positionnement pour les sprites animés.

**Intérêt :** piste publique prometteuse pour les formes Méga absentes, en particulier les nouvelles formes Z-A. Les sprites sont conçus pour Pokémon Essentials v21.1 / EBDX ; leur format et leurs métriques devront être adaptés. La présence exacte de chaque forme et de chaque variante (face, dos, shiny) doit encore être contrôlée.

### 7.2 Vérification des droits — non concluante

- Le projet se décrit comme « open-source », mais aucun fichier LICENSE identifiable n'a été trouvé dans l'arborescence du dépôt contrôlée.
- Les crédits attribuent les sprites Méga (à l'exception de Manectric) à Aronousqui et identifient d'autres contributions communautaires. Les crédits ne constituent pas une autorisation de réutilisation, modification, republication et distribution dans un autre jeu.
- Le code, les scripts EBDX et les images sont des catégories de droits distinctes. Le caractère open-source du projet ne prouve pas que chaque sprite est librement réutilisable.
- Le dépôt Smogon précise que sa licence MIT concerne le code, tandis que les sprites restent la propriété de leurs ayants droit ; les créations communautaires ont une situation distincte et leurs auteurs doivent être contactés avant usage.

**Décision :** aucun fichier EBDX n'est copié, importé, converti ou publié dans Sunset Arise. Ne pas utiliser ces sprites ni les redistribuer avant d'avoir obtenu les autorisations écrites des artistes concernés et vérifié les ressources tierces éventuelles.

### 7.3 Autorisations nécessaires avant tout import

Obtenir une autorisation explicite couvrant :
1. téléchargement et extraction des fichiers identifiés ;
2. utilisation dans Pokémon Sunset Arise, navigateur et Android ;
3. modification, conversion, redimensionnement, recadrage et adaptation des métriques ;
4. republication dans le dépôt GitHub public et distribution avec le jeu ;
5. utilisation gratuite et conditions de crédit ;
6. liste précise des fichiers / formes concernés et provenance des éventuelles contributions tierces.

Une autorisation pour les sprites ne couvre pas automatiquement les effets visuels, sons, scripts ou animations de transformation EBDX.

### 7.4 Autres pistes

- **Smogon / Pokémon Showdown :** les sprites déjà présents dans notre dépôt reposent sur l'autorisation rapportée par l'utilisateur. Cette autorisation ne s'étend pas automatiquement à d'autres artistes ou ressources.
- **PokeAPI/sprites :** agrégateur utile pour retrouver des visuels, mais ne constitue pas une source indépendante de droits.
- **Créations originales :** solution de repli si les permissions ne peuvent être obtenues, avec des sprites créés spécifiquement pour le projet.

### 7.5 Références

- Fiche EBDX : https://eeveeexpo.com/resources/1831/
- Historique des mises à jour (version 3.0, 30 septembre 2026) : https://eeveeexpo.com/resources/1831/updates
- Dépôt EBDX : https://github.com/ChromeValiant/Pokemon-Essentials-21-With-Unofficial-EBDX
- Dépôt Smogon : https://github.com/smogon/sprites
- Dépôt PokeAPI/sprites : https://github.com/PokeAPI/sprites


## 8. Correspondance des 40 formes absentes avec les sprites EBDX

### 8.1 Résultat du contrôle de couverture

Le commit source EBDX `8580c34b75fa359e5345674ad2c49b243d879699` porte le message « Z-A base & DLC megas, courtesy of La Base de Sky community ». L'inspection de ce commit montre **196 fichiers PNG** répartis en quatre variantes par forme : face, dos, face shiny et dos shiny. Le commit source comporte 49 formes techniques ; parmi elles, les **40 lignes techniques absentes** de notre inventaire initial ont toutes une correspondance de quatre fichiers. Les neuf autres sont des formes pour lesquelles notre dépôt possède déjà une entrée de sprite, mais dont la version EBDX est également disponible.

Les correspondances ci-dessous ont été établies à partir des fichiers effectivement modifiés dans le commit source, puis contrôlées dans l'arborescence actuelle du dépôt EBDX. Pour chaque nom de fichier indiqué, les quatre chemins existent :
- `Graphics/Pokemon/Front/{FICHIER}.png`
- `Graphics/Pokemon/Back/{FICHIER}.png`
- `Graphics/Pokemon/Front shiny/{FICHIER}.png`
- `Graphics/Pokemon/Back shiny/{FICHIER}.png`

| Forme technique du catalogue Sunset Arise | Nom de fichier EBDX |
|---|---|
| excadrill-mega | `EXCADRILL_1` |
| scolipede-mega | `SCOLIPEDE_1` |
| scrafty-mega | `SCRAFTY_1` |
| eelektross-mega | `EELEKTROSS_1` |
| chandelure-mega | `CHANDELURE_1` |
| chesnaught-mega | `CHESNAUGHT_1` |
| delphox-mega | `DELPHOX_1` |
| greninja-mega | `GRENINJA_3` |
| pyroar-mega | `PYROAR_1` |
| floette-mega | `FLOETTE_6` |
| malamar-mega | `MALAMAR_1` |
| barbaracle-mega | `BARBARACLE_1` |
| dragalge-mega | `DRAGALGE_1` |
| hawlucha-mega | `HAWLUCHA_1` |
| zygarde-mega | `ZYGARDE_4` |
| drampa-mega | `DRAMPA_1` |
| falinks-mega | `FALINKS_1` |
| raichu-mega-x | `RAICHU_2` |
| raichu-mega-y | `RAICHU_3` |
| chimecho-mega | `CHIMECHO_1` |
| absol-mega-z | `ABSOL_2` |
| staraptor-mega | `STARAPTOR_1` |
| garchomp-mega-z | `GARCHOMP_2` |
| lucario-mega-z | `LUCARIO_2` |
| heatran-mega | `HEATRAN_1` |
| darkrai-mega | `DARKRAI_1` |
| golurk-mega | `GOLURK_1` |
| meowstic-male-mega | `MEOWSTIC_2` |
| crabominable-mega | `CRABOMINABLE_1` |
| golisopod-mega | `GOLISOPOD_1` |
| magearna-mega | `MAGEARNA_2` |
| magearna-original-mega | `MAGEARNA_3` |
| zeraora-mega | `ZERAORA_1` |
| scovillain-mega | `SCOVILLAIN_1` |
| glimmora-mega | `GLIMMORA_1` |
| tatsugiri-curly-mega | `TATSUGIRI_3` |
| tatsugiri-droopy-mega | `TATSUGIRI_4` |
| tatsugiri-stretchy-mega | `TATSUGIRI_5` |
| baxcalibur-mega | `BAXCALIBUR_1` |
| meowstic-female-mega (ligne technique à ne pas compter comme forme officielle distincte) | `MEOWSTIC_3` |

**Couverture vérifiée : 40/40 lignes techniques, quatre variantes chacune (160 fichiers).** Cela ne signifie pas 40 Méga-Évolutions officielles distinctes : la ligne Mistigrix femelle demeure le doublon technique déjà signalé dans le catalogue.

### 8.2 Provenance et crédits à conserver

- Le commit source attribue ces sprites Z-A et DLC à la communauté **La Base de Sky**.
- Le README du dépôt EBDX crédite les sprites Méga (hors Manectric) à **Aronousqui20** et renvoie vers sa galerie DeviantArt : https://www.deviantart.com/aronousqui20/gallery.
- Le commit ajoute également le classeur `Créditos_Sprites_Megas ZA_y_DLC_Actualizado.xlsx`, qui doit être conservé comme référence de crédits lors de l'import. Son détail n'a pas été extrait dans cet audit ; les attributions fichier par fichier ne sont donc pas certifiées ici.
- L'utilisateur confirme avoir obtenu les autorisations des artistes concernés. Cette autorisation est enregistrée comme déclaration de l'utilisateur ; elle n'a pas été vérifiée indépendamment par l'assistant. Les crédits et conditions communiqués par les artistes devront être repris sans les élargir.

### 8.3 Périmètre proposé pour l'import

- Importer uniquement les 40 correspondances de ce tableau (160 PNG) dans un répertoire dédié, sans remplacer les 57 formes déjà présentes dans `assets/pokemon/showdown/`.
- Ne pas importer les neuf autres formes de la livraison source dans cette première opération : elles ne sont pas nécessaires pour combler les absences recensées.
- Conserver les noms d'origine et la provenance ; établir un manifeste reliant chaque nom EBDX au slug de forme Sunset Arise.
- Ne pas renommer les suffixes EBDX en identifiants Showdown/PokeAPI avant d'avoir vérifié le mapping du moteur et les métriques.
- Avant import, contrôler dimensions, transparence, nombre de frames, cadence implicite, poids, cohérence face/dos et shiny, ainsi que les éventuels fichiers atypiques.
- Ces PNG sont des sprites animés de combat / planches d'animation EBDX ; ils ne constituent pas l'animation cinématique de Méga-Évolution déjà spécifiée séparément.

**Statut après cette étape :** inventaire et correspondance terminés ; aucun asset n'a encore été copié ou modifié dans le dépôt Sunset Arise. L'import sera une étape distincte, après le contrôle technique des fichiers et de leurs crédits.
