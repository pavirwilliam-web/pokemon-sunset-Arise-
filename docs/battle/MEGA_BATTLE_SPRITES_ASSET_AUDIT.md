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
