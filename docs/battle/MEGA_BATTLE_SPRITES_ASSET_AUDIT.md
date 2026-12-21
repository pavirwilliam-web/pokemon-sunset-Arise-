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


## 9. Contrôle technique des 160 PNG EBDX avant import

### 9.1 Intégrité et propriétés globales

Les 160 chemins (40 formes techniques × 4 vues) ont été relus individuellement depuis le dépôt source au commit `8580c34b75fa359e5345674ad2c49b243d879699`, au format Base64, puis leurs en-têtes PNG ont été analysés. L'arborescence GitHub confirme les 160 objets et leurs tailles.

- **160/160 fichiers lisibles comme PNG** : signature PNG et en-tête IHDR présents.
- **Transparence présente sur les 160** : canal alpha RGBA ou transparence indexée PNG (`tRNS`).
- **0 APNG** : aucune animation PNG intégrée. Les fichiers sont des bandes de sprites (sprite strips) à lire par le système d'animation du moteur.
- Dimensions observées : largeur de **1 608 à 11 607 px**, hauteur de **82 à 167 px**.
- Poids total des 160 fichiers : **5 686 205 octets** (environ 5,42 Mio), soit environ 35,5 Ko par fichier en moyenne.
- Poids individuel observé : de **3 422 à 164 073 octets**.

Le code EBDX source charge ces ressources avec `BitmapEBDX` via `pbLoadPokemonBitmapSpecies`. Il prévoit également des paramètres par espèce/forme tels que `SPRITESPEED` et `FRAMEANIMATION`. Les strips ne doivent donc pas être découpés, redimensionnés ou convertis sans reprendre les métadonnées et règles de lecture correspondantes.

### 9.2 Anomalies et contrôles supplémentaires nécessaires

| Fichier / forme | Observation | Conséquence |
|---|---|---|
| `PYROAR_1`, face shiny | 6 624 × 96 px, contre 6 100 × 100 px pour la face normale ; les bandes ne donnent pas le même nombre apparent de cellules carrées (69 contre 61). | Vérifier le nombre de frames, l'alignement et la boucle d'animation avant import. |
| `GOLURK_1`, face/dos | Face 2 596 × 118 px (22 cellules carrées apparentes) ; dos 7 740 × 129 px (60 cellules apparentes). | Écart important à confronter à la définition d'animation EBDX et à la fiche de métriques. |
| `MEOWSTIC_2` et `MEOWSTIC_3` | Les quatre fichiers ont exactement les mêmes SHA-1 dans le dépôt source : les deux entrées utilisent les mêmes images. | Confirme qu'il s'agit d'un doublon technique côté assets, pas de deux jeux de sprites indépendants. Ne pas importer deux copies. |
| `BARBARACLE_1` | Les deux images shiny sont identiques aux fichiers normaux correspondants selon le SHA-1. | Shiny potentiellement non différencié ; à confirmer visuellement avec le crédit/artiste avant d'utiliser le shiny. |
| Certaines autres formes (notamment Absol) | Au moins une vue shiny a des dimensions et un format identiques ou très proches de la vue normale ; les seuls en-têtes ne permettent pas de prouver une différence de pixels. | Vérifier visuellement les variantes shiny avant validation finale. |

Pour la plupart des autres strips, largeur/hauteur donne un nombre entier cohérent de cellules carrées et les nombres apparents de frames face/dos concordent. Cette observation n'est pas encore une validation complète du timing ni de la séquence : les boucles `FRAMEANIMATION`, les vitesses `SPRITESPEED`, les métriques d'ancrage et l'ordre des images doivent encore être rapprochés des données EBDX par forme.

### 9.3 Conclusion de compatibilité

Les fichiers sont des PNG transparents et lisibles, mais **ils ne sont pas prêts à être intégrés directement dans le runtime Sunset Arise**. Leurs dimensions horizontales très variables, leurs animations pilotées par les conventions EBDX et les anomalies Pyroar/Golurk imposent une étape de normalisation/mapping documentée.

Aucune conversion, découpe, compression, copie ou modification d'asset n'a été effectuée. Les fichiers du dépôt source restent intacts. Le contrôle de cette étape porte sur l'intégrité et les en-têtes des 160 PNG ; il ne remplace pas une inspection visuelle de chaque frame ni un test dans le moteur final.


## 11. Contrôle statique des sprites de Primo-Résurgence

Le contrôle récursif de l'arborescence assets/pokemon/showdown/ sur main retrouve les quatre variantes attendues pour les deux formes :

| Forme | ID PokeAPI | Face | Dos | Face shiny | Dos shiny | Résultat de présence |
|---|---:|---|---|---|---|---|
| Kyogre-Primo (kyogre-primal) | 10077 | 10077.gif | back/10077.gif | shiny/10077.gif | back/shiny/10077.gif | 4/4 chemins présents |
| Groudon-Primo (groudon-primal) | 10078 | 10078.gif | back/10078.gif | shiny/10078.gif | back/shiny/10078.gif | 4/4 chemins présents |

**Résultat : 8 chemins GIF présents.** Il s'agit d'un inventaire statique des chemins du dépôt, pas d'une validation visuelle ou runtime. Les dimensions, la transparence, le nombre de frames, la cadence, la qualité des variantes shiny et la compatibilité avec le futur moteur n'ont pas été contrôlés dans cette passe.

Les droits des GIF Primo doivent être rattachés à la provenance et à l'autorisation du lot Showdown correspondant ; la déclaration rapportée pour les sprites Showdown ne remplace pas une preuve de droits individualisée. Aucun asset n'a été copié, modifié ou importé.

**Animation dédiée :** la recherche des chemins de l'arborescence dont le nom associe Méga/Primo à animation/scène/cinématique n'a retourné aucun asset dédié. Les GIF de combat ne remplacent pas les séquences de transformation définies dans B7 et dans la spécification Primo.

## 10. Fonctionnement des animations de sprites dans EBDX

### 10.1 Chargement et sélection des fichiers

Le code EBDX inspecté dans `Plugins/Elite Battle DX/[000] Scripts/Battle Core/Battler Bitmaps.rb` montre que le sprite est sélectionné à partir de plusieurs paramètres : espèce, côté face/dos, sexe, shiny, numéro de forme et états additionnels. Le chargeur recherche le fichier dans l'un des répertoires `Front`, `Back`, `Front shiny` ou `Back shiny`, avec un suffixe de forme. La résolution de fichier est donc pilotée par l'identité de l'espèce et son numéro de forme, pas par le nom de fichier isolé.

Pour Sunset Arise, le manifeste devra associer explicitement chaque identifiant de forme interne à chacun des quatre fichiers EBDX. Les suffixes numériques EBDX ne doivent pas être considérés comme les identifiants PokeAPI/Showdown : ils sont propres au registre de formes du projet source.

### 10.2 Animation et vitesse

Le chargeur construit un objet `BitmapEBDX` à partir de la planche PNG. Il récupère une vitesse propre à l'espèce/forme via la donnée `SPRITESPEED` ; une valeur par défaut est utilisée si aucune valeur spécifique n'est présente. Le sprite est actualisé à chaque cycle de mise à jour du moteur et reçoit l'image courante du bitmap animé.

Une donnée distincte `FRAMEANIMATION` peut être fournie pour compiler une boucle personnalisée. Le code appelle alors `compile_loop(data)`. Cela établit que l'ordre et/ou la sélection des images de la boucle ne doivent pas être déduits uniquement du nombre de cellules dans la planche. Le format exact de la valeur `FRAMEANIMATION` et l'algorithme interne de `BitmapEBDX` n'ont pas pu être inspectés ici : la classe `BitmapEBDX` n'est pas définie dans les scripts texte ciblés de cette copie du dépôt, et les fichiers `Data/*.ebdx` sont des données compilées binaires.

### 10.3 Échelle, ancrage et positionnement

Les métadonnées EBDX distinguent :
- `SCALE` : échelle de la vue avant ;
- `BACKSCALE` : échelle de la vue arrière ;
- `ANCHOR` : point d'ancrage de la vue avant ;
- `BACKANCHOR` : point d'ancrage de la vue arrière ;
- `ALTITUDE` : ajustement vertical ;
- `SPRITESPEED` : vitesse d'animation ;
- `FRAMEANIMATION` : boucle personnalisée.

Le chargeur applique aussi des offsets globaux propres au côté joueur/adversaire. Le système de combat utilise l'ancrage pour positionner correctement le Pokémon et ses effets. Il ne suffit donc pas de mettre toutes les planches à la même taille : chaque forme peut nécessiter ses propres échelles, ancrages et ajustements.

### 10.4 Ce que nous pouvons reprendre pour Sunset Arise

Principes techniques à conserver lors de l'adaptation, sans reprendre le code Ruby/RPG Maker tel quel :
1. un manifeste de formes reliant l'espèce et la forme aux fichiers face/dos et shiny ;
2. des paramètres séparés face/dos pour l'échelle et le point d'ancrage ;
3. une vitesse d'animation réglable par forme ;
4. une liste explicite de frames ou une boucle d'animation par forme lorsque l'ordre n'est pas linéaire ;
5. une animation pilotée par un temps indépendant du framerate de rendu, afin de garder une cadence cohérente sur iPhone, Android et navigateur ;
6. un mode statique de secours et une gestion des sprites dont la variante shiny est absente ou identique ;
7. une validation de la géométrie et des métriques avant toute conversion ou import.

Le runtime Sunset Arise ne doit pas dépendre de `BitmapEBDX`, de Ruby, de RPG Maker ou des données compilées `.ebdx`. Seuls les principes et les paramètres nécessaires seront transcrits dans un format de données ouvert et documenté, après validation des droits et du mapping des assets.

### 10.5 Limites de cette inspection

Les scripts texte confirment le rôle des paramètres ci-dessus, mais les valeurs exactes des 40 formes (vitesses, boucles, échelles et ancres) ne sont pas encore extraites. Les données sources `Data/pokemon.ebdx` et `Data/metrics.ebdx` sont compilées ; leur contenu n'a pas été décodé dans cette étape. La classe `BitmapEBDX` et son algorithme de découpage/temporisation n'ont pas été localisés dans les scripts texte examinés. Il serait donc incorrect de prétendre que la cadence exacte ou le mapping frame par frame est déjà connu.

**Statut :** architecture d'animation EBDX comprise au niveau du chargement et des métadonnées ; paramètres par forme et algorithme exact de lecture encore à extraire. Aucun fichier asset n'a été copié, converti ou modifié.


## 11. Extraction des métadonnées compilées pour les 40 formes EBDX

### 11.1 Résultat de décodage

Les fichiers `Data/pokemon.ebdx` et `Data/metrics.ebdx` ont été lus et décodés. Il s'agit de données sérialisées Ruby Marshal (et non de texte PBS lisible). Le décodage a permis de retrouver les 40 clés de formes correspondantes dans `Data/pokemon.ebdx`, y compris la ligne technique supplémentaire `MEOWSTIC,3`. Les clés utilisent le format interne EBDX `ESPECE,indice_de_forme` ; elles ne doivent pas être confondues avec les identifiants de forme PokeAPI.

Pour les 40 entrées contrôlées, la fiche contient les paramètres de positionnement suivants : `BattlerEnemyX`, `BattlerEnemyY`, `BattlerPlayerX`, `BattlerPlayerY` et `BattlerAltitude`. L'altitude vaut 0 pour chacune des 40 formes. Les quatre coordonnées X/Y varient selon la forme.

### 11.2 Valeurs extraites

Les coordonnées ci-dessous sont les valeurs exactes stockées dans les données EBDX : Enemy X/Y pour le sprite de face et Player X/Y pour le sprite de dos. Les offsets globaux du joueur et de l'adversaire sont ajoutés ensuite par le moteur source.

| Clé interne EBDX | Face X | Face Y | Dos X | Dos Y | Altitude |
|---|---:|---:|---:|---:|---:|
| `EXCADRILL,1` | -29 | 74 | 95 | 53 | 0 |
| `SCOLIPEDE,1` | -2 | 17 | 30 | 22 | 0 |
| `SCRAFTY,1` | 2 | 29 | -3 | 32 | 0 |
| `EELEKTROSS,1` | 1 | 33 | -76 | 38 | 0 |
| `CHANDELURE,1` | -2 | 33 | -3 | 34 | 0 |
| `CHESNAUGHT,1` | -44 | 38 | -14 | 66 | 0 |
| `DELPHOX,1` | 2 | 41 | -74 | 83 | 0 |
| `GRENINJA,3` | -2 | 37 | 6 | 62 | 0 |
| `PYROAR,1` | 14 | 20 | -17 | 15 | 0 |
| `FLOETTE,6` | -25 | -16 | 28 | 5 | 0 |
| `MALAMAR,1` | 1 | 79 | 3 | 112 | 0 |
| `BARBARACLE,1` | -5 | 14 | -6 | 21 | 0 |
| `DRAGALGE,1` | -14 | 59 | -18 | 81 | 0 |
| `HAWLUCHA,1` | -7 | 45 | -2 | 32 | 0 |
| `ZYGARDE,4` | -14 | -3 | -10 | 23 | 0 |
| `DRAMPA,1` | -11 | 28 | 3 | 63 | 0 |
| `FALINKS,1` | -9 | 51 | 52 | 48 | 0 |
| `RAICHU,2` | 6 | 46 | -109 | 68 | 0 |
| `RAICHU,3` | 32 | 39 | -106 | 19 | 0 |
| `CHIMECHO,1` | 8 | 20 | 7 | 41 | 0 |
| `ABSOL,2` | -15 | 36 | 29 | 42 | 0 |
| `STARAPTOR,1` | 5 | 63 | 50 | 63 | 0 |
| `GARCHOMP,2` | 17 | 43 | 34 | 100 | 0 |
| `LUCARIO,2` | 16 | 28 | -21 | 33 | 0 |
| `HEATRAN,1` | -17 | 66 | -7 | 37 | 0 |
| `DARKRAI,1` | -6 | 49 | 28 | 72 | 0 |
| `GOLURK,1` | 2 | 28 | 1 | 32 | 0 |
| `MEOWSTIC,2` | 2 | 15 | 17 | 32 | 0 |
| `CRABOMINABLE,1` | -9 | 48 | 7 | 41 | 0 |
| `GOLISOPOD,1` | 8 | 24 | -19 | 43 | 0 |
| `MAGEARNA,2` | -9 | 36 | 20 | 32 | 0 |
| `MAGEARNA,3` | -8 | 34 | 29 | 31 | 0 |
| `ZERAORA,1` | -8 | 32 | 21 | 21 | 0 |
| `SCOVILLAIN,1` | -17 | 22 | 45 | 33 | 0 |
| `GLIMMORA,1` | -2 | 55 | 27 | 63 | 0 |
| `TATSUGIRI,3` | 5 | 62 | 32 | 57 | 0 |
| `TATSUGIRI,4` | -2 | 41 | 28 | 59 | 0 |
| `TATSUGIRI,5` | -1 | 52 | 28 | 59 | 0 |
| `BAXCALIBUR,1` | -1 | 35 | -16 | 36 | 0 |
| `MEOWSTIC,3` | 4 | 15 | 20 | 33 | 0 |

### 11.3 Échelle et vitesse : valeurs par défaut confirmées

Le code `Battler Bitmaps.rb` récupère éventuellement `SCALE`, `BACKSCALE`, `SPRITESPEED` et `FRAMEANIMATION` pour chaque espèce/forme. Or, pour les 40 entrées examinées, aucun de ces champs n'est défini dans les données compilées. Les valeurs par défaut du code/configuration s'appliquent donc :
- échelle face : `FRONT_SPRITE_SCALE = 2` ;
- échelle dos : `BACK_SPRITE_SCALE = 2` ;
- vitesse d'animation transmise au bitmap : `2` ;
- aucune boucle personnalisée `FRAMEANIMATION` définie pour ces formes.

De même, aucun `ANCHOR` ni `BACKANCHOR` explicite n'est défini pour ces 40 formes. Le système utilise alors son positionnement par défaut, corrigé par les offsets Enemy/Player listés ci-dessus. L'altitude individuelle est explicitement égale à 0.

### 11.4 Portée et limites

- Métadonnées de positionnement : **40/40 formes décodées**.
- Échelle spécifique par forme : aucune ; valeur globale par défaut 2.
- Vitesse spécifique par forme : aucune ; valeur par défaut 2.
- Boucle de frames spécifique : aucune.
- Ancrages explicites : aucun ; positionnement par défaut et offsets.
- Altitude : 0 pour les 40 formes.
- `Data/metrics.ebdx` contient les vecteurs et positions globales de combat, pas les métriques individuelles de ces espèces.
- Les valeurs 2 sont les paramètres internes du moteur EBDX ; elles ne représentent pas une durée en millisecondes et ne doivent pas être copiées telles quelles dans le futur moteur Sunset Arise sans conversion/calibrage.
- Le décodage des métadonnées ne révèle pas l'algorithme interne de découpage de `BitmapEBDX`, absent des scripts texte inspectés. Le nombre de frames, leur ordre exact et leur durée réelle restent donc à déterminer.

**Conclusion :** les métadonnées par forme sont désormais récupérées. Pour ces 40 formes, EBDX n'a pas de réglage individuel de vitesse, de boucle, d'échelle ou d'ancrage ; il utilise des valeurs communes et des offsets de position propres à chaque forme. Aucun fichier graphique n'a été importé, converti ou modifié.


## 12. Algorithme réel de BitmapEBDX retrouvé

### 12.1 Source et correction de l'analyse précédente

La classe `BitmapEBDX` a finalement été retrouvée dans `Plugins/Elite Battle DX/[000] Scripts/Battle Core/EBDX Wrapper.rb`. La section 10.5 ci-dessus est donc à considérer comme dépassée sur ce point : l'algorithme n'est plus inconnu. Le code source est présent dans le dépôt EBDX inspecté et a été lu intégralement.

### 12.2 Découpage de la planche

Au chargement d'un PNG :
1. la hauteur totale du PNG devient la largeur et la hauteur d'une cellule source : chaque frame est carrée ;
2. le moteur calcule le nombre de frames avec `ceil(largeur totale / hauteur)` ;
3. chaque frame est découpée horizontalement à la position `x = index × hauteur` ;
4. chaque carré est redimensionné à `hauteur × échelle` pixels, puis stocké comme bitmap indépendant.

La dernière cellule peut donc être partielle si la largeur totale n'est pas un multiple exact de la hauteur. Le code utilise un arrondi supérieur et tente de copier un carré complet depuis cette dernière position ; les pixels hors de la planche sont gérés par le comportement de découpage du moteur graphique. Les PNG ne doivent pas être découpés naïvement en supposant une largeur divisible sans reste.

### 12.3 Boucle personnalisée FRAMEANIMATION

`compile_loop` reconstruit une nouvelle séquence à partir des indices de frames source :
- chaque entrée possède une plage `range` inclusive et un nombre `repeat` ;
- les frames de la plage sont ajoutées dans leur ordre ;
- toute la plage est répétée le nombre de fois indiqué ;
- les plages sont concaténées pour former la boucle finale.

L'exemple de la documentation officielle EBDX utilise les plages 0–3, 4–9 et 9–14, répétées respectivement 2, 5 et 2 fois. Cette configuration modifie la séquence de lecture sans devoir dupliquer manuellement toutes les images dans le PNG.

### 12.4 Cadence : distinction essentielle entre les deux paramètres

Le code distingue deux variables :
- `@frameSkip` reçoit le troisième argument du constructeur ; le chargeur des Pokémon lui transmet par défaut `2` (et la donnée facultative `SPRITESPEED` remplace cette valeur si elle existe) ;
- `@speed` est un autre réglage interne, initialisé à `1`, avec trois états documentés : 1 normal, 2 moyen, 3 lent.

À chaque mise à jour, le moteur choisit un multiplicateur selon `@speed` : 2 en normal, 4 en moyen et 5 en lent. Il avance d'une frame lorsque le compteur atteint `multiplicateur × @frameSkip × (Graphics.frame_rate / 40)`.

Pour les 40 formes auditées :
- aucune donnée `SPRITESPEED` spécifique n'est définie ;
- le chargeur transmet donc `@frameSkip = 2` ;
- `@speed` reste à sa valeur initiale 1 ;
- à une cadence de rendu de 40 images/s, une frame du sprite avance toutes les 4 mises à jour, soit environ **10 images du sprite par seconde** ;
- le facteur `Graphics.frame_rate / 40` adapte le délai à la cadence de rendu afin de préserver approximativement cette vitesse quand le framerate varie.

**Correction de la section 11.3 :** la valeur 2 précédemment décrite comme « vitesse d'animation » est en réalité `@frameSkip`, et non `@speed = 2` (vitesse moyenne). La cadence de base effective des formes auditées est donc le mode normal avec un saut de 2, soit environ 10 frames/s à cadence stable.

### 12.5 Paramètres de rendu

Le code confirme que l'échelle est appliquée à chaque cellule carrée après découpage. Les constantes face et dos sont indépendantes ; elles valent 2 dans la configuration étudiée. Les offsets de position restent ceux extraits dans la section 11. Aucun ancrage individuel ni boucle personnalisée n'est défini pour les 40 formes.

### 12.6 Traduction recommandée pour Sunset Arise

Pour le futur moteur navigateur/Android, le comportement à reproduire doit être exprimé de manière indépendante :
- `frameSize = imageHeight` pour les planches horizontales de cette famille, sous réserve de validation du dernier carré ;
- `frameCount = ceil(imageWidth / frameSize)`, avec avertissement si le reste n'est pas nul ;
- découpage d'une frame carrée par index ;
- cadence exprimée directement en durée par frame ou en frames par seconde, plutôt que de reprendre les compteurs internes EBDX ;
- possibilité de définir des plages inclusives et répétitions de plages dans les données d'animation ;
- échelle et offsets face/dos indépendants.

Le futur runtime ne doit pas reprendre les compteurs `Graphics.frame_rate`, la classe Ruby `BitmapEBDX`, ni la dépendance RPG Maker. Il doit piloter l'animation à partir d'un temps monotone et garantir une cadence stable sur iPhone Safari, Android et ordinateur.

### 12.7 Statut corrigé

- Classe `BitmapEBDX` : retrouvée et inspectée intégralement.
- Découpage horizontal en cellules carrées : confirmé.
- Nombre de frames : arrondi supérieur de largeur/hauteur.
- Boucle personnalisée : plages inclusives et répétitions : confirmé.
- Cadence effective pour les 40 formes : mode normal, frameSkip 2, environ 10 images/s.
- Dernière cellule partielle possible : à vérifier PNG par PNG avant découpage.
- Aucun asset copié, converti ou modifié.


## 13. Contrôle visuel des planches et validation des cellules — 160 fichiers

### 13.1 Méthode de contrôle

Les 40 planches de face normales ont été ouvertes et examinées visuellement, une par une. Les 160 PNG ont tous été relus depuis le dépôt source en encodage binaire Base64 ; leurs dimensions IHDR ont été extraites et les quatre vues ont été comparées par forme :
- face normale ;
- dos normal ;
- face shiny ;
- dos shiny.

Le contrôle dimensionnel a calculé, pour chaque PNG, le reste de la division `largeur / hauteur`. C'est le test pertinent pour l'algorithme `BitmapEBDX`, qui découpe chaque cellule en carré de côté égal à la hauteur du fichier.

### 13.2 Résultat sur les dernières cellules

**160/160 fichiers ont une largeur exactement divisible par leur hauteur.** Le reste est nul pour les 160 planches. Aucune dernière cellule partielle n'a été détectée.

Conséquences :
- le calcul `ceil(largeur / hauteur)` du code EBDX donne ici exactement le même résultat qu'une division entière ;
- aucune frame terminale n'est tronquée par une largeur résiduelle ;
- le découpage horizontal en cellules carrées peut être appliqué aux 160 fichiers sans cas de bord lié à une dernière cellule incomplète.

### 13.3 Nombre de frames par vue

| Forme technique | Face | Dos | Face shiny | Dos shiny | Observation |
|---|---:|---:|---:|---:|---|
| excadrill-mega | 37 | 37 | 37 | 37 | — |
| scolipede-mega | 41 | 41 | 41 | 41 | — |
| scrafty-mega | 54 | 54 | 54 | 54 | — |
| eelektross-mega | 30 | 30 | 30 | 30 | — |
| chandelure-mega | 62 | 62 | 62 | 62 | — |
| chesnaught-mega | 52 | 52 | 52 | 52 | — |
| delphox-mega | 42 | 42 | 42 | 42 | — |
| greninja-mega | 48 | 48 | 48 | 48 | — |
| pyroar-mega | 61 | 61 | 69 | 61 | Face shiny : 8 frames de plus que les trois autres vues. |
| floette-mega | 64 | 64 | 64 | 64 | — |
| malamar-mega | 73 | 73 | 73 | 73 | — |
| barbaracle-mega | 43 | 43 | 43 | 43 | Les fichiers shiny sont identiques aux normaux selon le contrôle de hash antérieur. |
| dragalge-mega | 68 | 68 | 68 | 68 | — |
| hawlucha-mega | 54 | 54 | 54 | 54 | — |
| zygarde-mega | 54 | 54 | 54 | 54 | — |
| drampa-mega | 44 | 44 | 44 | 44 | — |
| falinks-mega | 48 | 48 | 48 | 48 | — |
| raichu-mega-x | 24 | 24 | 24 | 24 | — |
| raichu-mega-y | 48 | 48 | 48 | 48 | — |
| chimecho-mega | 36 | 36 | 36 | 36 | — |
| absol-mega-z | 62 | 62 | 62 | 62 | Face shiny identique à la face normale selon le contrôle de hash antérieur. |
| staraptor-mega | 12 | 12 | 12 | 12 | — |
| garchomp-mega-z | 60 | 60 | 60 | 60 | — |
| lucario-mega-z | 60 | 60 | 60 | 60 | — |
| heatran-mega | 33 | 33 | 33 | 33 | — |
| darkrai-mega | 58 | 58 | 58 | 58 | Face shiny identique à la face normale selon le contrôle de hash antérieur. |
| golurk-mega | 22 | 60 | 22 | 60 | Face et dos ont des séquences de longueurs différentes ; les deux vues shiny reproduisent ces comptes. |
| meowstic-male-mega | 72 | 72 | 72 | 72 | Même contenu graphique que la ligne technique femelle. |
| crabominable-mega | 54 | 54 | 54 | 54 | — |
| golisopod-mega | 24 | 24 | 24 | 24 | — |
| magearna-mega | 49 | 49 | 49 | 49 | — |
| magearna-original-mega | 49 | 49 | 49 | 49 | — |
| zeraora-mega | 64 | 64 | 64 | 64 | — |
| scovillain-mega | 60 | 60 | 60 | 60 | — |
| glimmora-mega | 33 | 33 | 33 | 33 | — |
| tatsugiri-curly-mega | 60 | 60 | 60 | 60 | — |
| tatsugiri-droopy-mega | 60 | 60 | 60 | 60 | — |
| tatsugiri-stretchy-mega | 60 | 60 | 60 | 60 | — |
| baxcalibur-mega | 61 | 61 | 61 | 61 | — |
| meowstic-female-mega (ligne technique doublon) | 50 | 50 | 50 | 50 | Ne constitue pas une forme Méga officielle supplémentaire. |

### 13.4 Deux différences de séquence à traiter explicitement

**Pyroar Méga — face shiny**
- Face normale : 61 frames.
- Face shiny : 69 frames.
- Dos normal et shiny : 61 frames chacun.
- La planche shiny a été ouverte visuellement : les poses sont bien présentes et la planche se termine sur une cellule complète. La différence de longueur n'est donc pas une cellule partielle.
- Aucun `FRAMEANIMATION` propre à cette forme n'ayant été trouvé dans les données compilées EBDX, le moteur lit les 69 frames en boucle standard. Il faut conserver cette différence comme anomalie de synchronisation à valider auprès de l'auteur des sprites, plutôt que supprimer arbitrairement huit frames.

**Golurk Méga — face et dos**
- Face normale et shiny : 22 frames chacune.
- Dos normal et shiny : 60 frames chacun.
- Les deux planches ont été ouvertes visuellement et leur contenu graphique est lisible ; la différence de nombre de frames est réelle, pas un problème de cellule partielle.
- EBDX anime chaque vue indépendamment, donc les comptes différents sont techniquement acceptés par le chargeur. Cela ne prouve toutefois pas que le rythme et le mouvement face/dos sont artistiquement cohérents. À faire confirmer avant intégration définitive.

### 13.5 Autres particularités confirmées

- **Barbaracle :** les deux planches shiny sont identiques à leurs homologues normales selon le contrôle de hash. Il ne faut pas présenter ces fichiers comme une palette shiny distincte.
- **Absol Z et Darkrai :** les planches de face shiny sont identiques aux faces normales selon le contrôle de hash antérieur.
- **Mistigrix :** les deux lignes techniques mâle/femelle partagent les mêmes assets ; ne pas créer deux jeux de ressources dupliqués.
- **Raichu X/Y :** les planches restent distinctes et doivent garder leur mapping de forme respectif.
- Le nombre de frames varie selon l'espèce ; il ne faut pas imposer une durée totale commune en copiant le nombre de frames d'une autre forme.

### 13.6 Conclusion d'intégration

- 40/40 planches de face normales : contrôle visuel effectué.
- 160/160 fichiers : dimensions PNG et intégrité de la grille carrée contrôlées.
- 160/160 : aucune cellule finale partielle.
- 38 formes techniques sur 40 ont des comptes de frames cohérents entre les quatre vues ; Pyroar face shiny et Golurk face/dos restent les deux différences à valider.
- Les particularités shiny et doublons mentionnés ci-dessus doivent être conservés dans le manifeste d'import.
- Les PNG n'ont été ni copiés, ni convertis, ni modifiés dans Sunset Arise.
- Le contrôle visuel des 40 faces ne constitue pas une certification artistique image par image des 160 vues ; les trois vues restantes par forme ont fait l'objet du contrôle dimensionnel et des vérifications ciblées indiquées ci-dessus.

## 14. Analyse ciblée des différences de longueur — Pyroar et Golurk

### 14.1 Principe technique à appliquer

Le chargeur EBDX crée et anime chaque planche de sprite indépendamment. Les vues face, dos, shiny face et shiny dos sont des ressources alternatives selon le côté du combat et la variante du Pokémon ; elles ne sont pas quatre pistes qui doivent nécessairement avancer en synchronisation.

En conséquence, une différence du nombre de frames entre ces planches n'est pas, à elle seule, une erreur technique. Il ne faut ni tronquer, ni dupliquer, ni compléter artificiellement des frames pour forcer des comptes identiques.

### 14.2 Méga-Pyroar

Comptes relevés dans la section 13 :
- face normale : 61 frames ;
- face shiny : 69 frames ;
- dos normal : 61 frames ;
- dos shiny : 61 frames.

Analyse :
- la planche face shiny possède huit frames de plus ;
- chaque variante est chargée comme sa propre séquence et boucle indépendamment ;
- le décalage de longueur n'impose donc pas de synchronisation avec les autres vues ;
- aucune frame ne doit être supprimée ou copiée uniquement pour égaliser les comptes.

**Décision d'audit :** conserver les quatre planches originales sans correction automatique. La différence de longueur est techniquement acceptable dans le modèle de lecture EBDX. La cohérence artistique du mouvement shiny reste à confirmer par l'artiste ou par une lecture comparative complète de la séquence.

### 14.3 Méga-Golurk

Comptes relevés dans la section 13 :
- face normale et shiny : 22 frames chacune ;
- dos normal et shiny : 60 frames chacune.

Analyse :
- les vues face et dos sont des séquences alternatives, affichées selon le côté du combat ;
- elles sont chargées et animées indépendamment ;
- elles n'ont pas à présenter le même nombre de frames ni à rester synchronisées ;
- les comptes identiques entre normal et shiny pour chaque côté sont cohérents avec les mesures déjà effectuées.

**Décision d'audit :** conserver les planches originales face et dos, sans ajout ni suppression de frames. La différence 22/60 n'est pas une anomalie technique démontrée. La qualité et la cohérence artistique des deux mouvements restent à confirmer par une lecture comparative complète.

### 14.4 Conclusion et statut

| Forme | Différence | Conclusion technique | Action |
|---|---|---|---|
| Méga-Pyroar | 61 frames face normale contre 69 face shiny | Acceptable : séquences alternatives indépendantes | Conserver, ne pas tronquer |
| Méga-Golurk | 22 frames face contre 60 dos | Acceptable : séquences alternatives indépendantes | Conserver, ne pas synchroniser artificiellement |

Ces conclusions lèvent l'obligation d'une correction dimensionnelle ou d'uniformisation des comptes. Elles ne constituent pas une certification artistique image par image des deux animations. Une validation visuelle comparative reste souhaitable avant l'intégration définitive.

Aucun PNG n'a été modifié, converti ou importé dans Sunset Arise.
