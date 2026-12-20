# Catalogue de référence des Méga-Évolutions officielles

Date de constitution : 20 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : inventaire de référence ; disponibilité dans le jeu non décidée  
Décision de périmètre : toutes les Méga-Évolutions officielles, y compris Pokémon Legends: Z-A et le DLC Mega Dimension.

## 1. Portée et méthode de comptage

Le Pokédex Méga-Évolution de Pokémon Legends: Z-A après Mega Dimension recense **93 entrées** correspondant à **87 espèces uniques**. Parmi ces entrées, **81 sont directement accessibles dans le jeu** et **12 sont distribuées via Cadeau Mystère ou récompenses de saisons de combats classés**. Certaines variantes sont regroupées dans une seule entrée de Pokédex : les trois formes de Tatsugiri et les deux couleurs de Magearna. À l'inverse, plusieurs espèces avec deux formes Méga possèdent des entrées distinctes (par exemple Charizard X/Y).

La base PokeAPI déjà présente dans le dépôt contient **97 formes de données marquées `is_mega`**. Ce nombre technique est supérieur aux 93 entrées du Pokédex Z-A car les formes de données séparent certaines variantes visuelles/formelles (notamment les formes de Tatsugiri et Magearna, ainsi que Meowstic femelle). Ces deux nombres ne sont donc pas contradictoires : ils ne comptent pas la même unité.

Ce catalogue conserve les **97 formes techniques** pour éviter de perdre des données de formes distinctes. Le tableau reprend les identifiants, types, statistiques de base et talents disponibles dans la base PokeAPI importée dans le dépôt. Les 97 lignes ne doivent toutefois pas être interprétées automatiquement comme 97 entrées officielles distinctes du Pokédex Z-A : les variantes de Tatsugiri et Magearna sont séparées dans les données techniques, et la présence d'une ligne Mega Meowstic femelle doit être vérifiée par rapport aux sources officielles avant de la considérer comme une forme jouable distincte. Les données manquantes doivent être complétées et vérifiées avec les sources officielles avant implémentation.

## 2. Statut de disponibilité dans Legends: Z-A

Les 12 formes signalées comme événementielles ou liées aux récompenses de combats classés sont :
- Mega Greninja
- Mega Chesnaught
- Mega Delphox
- Mega Diancie
- Mega Mewtwo X
- Mega Mewtwo Y
- Mega Zeraora
- Mega Baxcalibur
- Mega Sceptile
- Mega Swampert
- Mega Blaziken
- Mega Garchomp Z

Les 81 autres entrées du Pokédex Méga-Évolution sont directement accessibles dans le jeu de référence (jeu de base ou DLC selon la forme). Ce statut décrit uniquement Legends: Z-A ; il ne fixe pas l'obtention dans Sunset Arise.

## 3. Inventaire technique des formes

Ordre des statistiques : PV / Attaque / Défense / Attaque Spéciale / Défense Spéciale / Vitesse. Les identifiants sont conservés en anglais pour rester stables et correspondre aux fichiers de données. Les talents affichés sont ceux présents dans la base PokeAPI du dépôt ; « à compléter » signale une absence de valeur dans cette extraction et non l'absence de talent dans le jeu.

| Forme Méga (identifiant de données) | Espèce de base | Types | Stats de base PV/Att/Déf/Atq Spé/Déf Spé/Vit | Talent de la forme | Origine | Disponibilité Z-A |
|---|---|---|---:|---|---|---|
| venusaur-mega | venusaur | grass / poison | 80 / 100 / 123 / 122 / 120 / 80 | thick-fat | XY | Catalogue de jeu |
| charizard-mega-x | charizard | fire / dragon | 78 / 130 / 111 / 130 / 85 / 100 | tough-claws | XY | Catalogue de jeu |
| charizard-mega-y | charizard | fire / flying | 78 / 104 / 78 / 159 / 115 / 100 | drought | XY | Catalogue de jeu |
| blastoise-mega | blastoise | water | 79 / 103 / 120 / 135 / 115 / 78 | mega-launcher | XY | Catalogue de jeu |
| alakazam-mega | alakazam | psychic | 55 / 50 / 65 / 175 / 105 / 150 | trace | XY | Catalogue de jeu |
| gengar-mega | gengar | ghost / poison | 60 / 65 / 80 / 170 / 95 / 130 | shadow-tag | XY | Catalogue de jeu |
| kangaskhan-mega | kangaskhan | normal | 105 / 125 / 100 / 60 / 100 / 100 | parental-bond | XY | Catalogue de jeu |
| pinsir-mega | pinsir | bug / flying | 65 / 155 / 120 / 65 / 90 / 105 | aerilate | XY | Catalogue de jeu |
| gyarados-mega | gyarados | water / dark | 95 / 155 / 109 / 70 / 130 / 81 | mold-breaker | XY | Catalogue de jeu |
| aerodactyl-mega | aerodactyl | rock / flying | 80 / 135 / 85 / 70 / 95 / 150 | tough-claws | XY | Catalogue de jeu |
| mewtwo-mega-x | mewtwo | psychic / fighting | 106 / 190 / 100 / 154 / 100 / 130 | steadfast | XY | Événement / récompense classée |
| mewtwo-mega-y | mewtwo | psychic | 106 / 150 / 70 / 194 / 120 / 140 | insomnia | XY | Événement / récompense classée |
| ampharos-mega | ampharos | electric / dragon | 90 / 95 / 105 / 165 / 110 / 45 | mold-breaker | XY | Catalogue de jeu |
| scizor-mega | scizor | bug / steel | 70 / 150 / 140 / 65 / 100 / 75 | technician | XY | Catalogue de jeu |
| heracross-mega | heracross | bug / fighting | 80 / 185 / 115 / 40 / 105 / 75 | skill-link | XY | Catalogue de jeu |
| houndoom-mega | houndoom | dark / fire | 75 / 90 / 90 / 140 / 90 / 115 | solar-power | XY | Catalogue de jeu |
| tyranitar-mega | tyranitar | rock / dark | 100 / 164 / 150 / 95 / 120 / 71 | sand-stream | XY | Catalogue de jeu |
| blaziken-mega | blaziken | fire / fighting | 80 / 160 / 80 / 130 / 80 / 100 | speed-boost | XY | Événement / récompense classée |
| gardevoir-mega | gardevoir | psychic / fairy | 68 / 85 / 65 / 165 / 135 / 100 | pixilate | XY | Catalogue de jeu |
| mawile-mega | mawile | steel / fairy | 50 / 105 / 125 / 55 / 95 / 50 | huge-power | XY | Catalogue de jeu |
| aggron-mega | aggron | steel | 70 / 140 / 230 / 60 / 80 / 50 | filter | XY | Catalogue de jeu |
| medicham-mega | medicham | fighting / psychic | 60 / 100 / 85 / 80 / 85 / 100 | pure-power | XY | Catalogue de jeu |
| manectric-mega | manectric | electric | 70 / 75 / 80 / 135 / 80 / 135 | intimidate | XY | Catalogue de jeu |
| banette-mega | banette | ghost | 64 / 165 / 75 / 93 / 83 / 75 | prankster | XY | Catalogue de jeu |
| absol-mega | absol | dark | 65 / 150 / 60 / 115 / 60 / 115 | magic-bounce | XY | Catalogue de jeu |
| garchomp-mega | garchomp | dragon / ground | 108 / 170 / 115 / 120 / 95 / 92 | sand-force | XY | Catalogue de jeu |
| lucario-mega | lucario | fighting / steel | 70 / 145 / 88 / 140 / 70 / 112 | adaptability | XY | Catalogue de jeu |
| abomasnow-mega | abomasnow | grass / ice | 90 / 132 / 105 / 132 / 105 / 30 | snow-warning | XY | Catalogue de jeu |
| latias-mega | latias | dragon / psychic | 80 / 100 / 120 / 140 / 150 / 110 | levitate | XY | Catalogue de jeu |
| latios-mega | latios | dragon / psychic | 80 / 130 / 100 / 160 / 120 / 110 | levitate | XY | Catalogue de jeu |
| swampert-mega | swampert | water / ground | 100 / 150 / 110 / 95 / 110 / 70 | swift-swim | ROSA | Événement / récompense classée |
| sceptile-mega | sceptile | grass / dragon | 70 / 110 / 75 / 145 / 85 / 145 | lightning-rod | ROSA | Événement / récompense classée |
| sableye-mega | sableye | dark / ghost | 50 / 85 / 125 / 85 / 115 / 20 | magic-bounce | ROSA | Catalogue de jeu |
| altaria-mega | altaria | dragon / fairy | 75 / 110 / 110 / 110 / 105 / 80 | pixilate | ROSA | Catalogue de jeu |
| gallade-mega | gallade | psychic / fighting | 68 / 165 / 95 / 65 / 115 / 110 | inner-focus | ROSA | Catalogue de jeu |
| audino-mega | audino | normal / fairy | 103 / 60 / 126 / 80 / 126 / 50 | healer | ROSA | Catalogue de jeu |
| sharpedo-mega | sharpedo | water / dark | 70 / 140 / 70 / 110 / 65 / 105 | strong-jaw | ROSA | Catalogue de jeu |
| slowbro-mega | slowbro | water / psychic | 95 / 75 / 180 / 130 / 80 / 30 | shell-armor | ROSA | Catalogue de jeu |
| steelix-mega | steelix | steel / ground | 75 / 125 / 230 / 55 / 95 / 30 | sand-force | ROSA | Catalogue de jeu |
| pidgeot-mega | pidgeot | normal / flying | 83 / 80 / 80 / 135 / 80 / 121 | no-guard | ROSA | Catalogue de jeu |
| glalie-mega | glalie | ice | 80 / 120 / 80 / 120 / 80 / 100 | refrigerate | ROSA | Catalogue de jeu |
| diancie-mega | diancie | rock / fairy | 50 / 160 / 110 / 160 / 110 / 110 | magic-bounce | ROSA | Événement / récompense classée |
| metagross-mega | metagross | steel / psychic | 80 / 145 / 150 / 105 / 110 / 110 | tough-claws | ROSA | Catalogue de jeu |
| rayquaza-mega | rayquaza | dragon / flying | 105 / 180 / 100 / 180 / 100 / 115 | delta-stream | ROSA | Catalogue de jeu |
| camerupt-mega | camerupt | fire / ground | 70 / 120 / 100 / 145 / 105 / 20 | sheer-force | ROSA | Catalogue de jeu |
| lopunny-mega | lopunny | normal / fighting | 65 / 136 / 94 / 54 / 96 / 135 | scrappy | ROSA | Catalogue de jeu |
| salamence-mega | salamence | dragon / flying | 95 / 145 / 130 / 120 / 90 / 120 | aerilate | ROSA | Catalogue de jeu |
| beedrill-mega | beedrill | bug / poison | 65 / 150 / 40 / 15 / 80 / 145 | adaptability | ROSA | Catalogue de jeu |
| clefable-mega | clefable | fairy / flying | 95 / 80 / 93 / 135 / 110 / 70 | magic-bounce | Legends Z-A / Mega Dimension | Catalogue de jeu |
| victreebel-mega | victreebel | grass / poison | 80 / 125 / 85 / 135 / 95 / 70 | innards-out | Legends Z-A / Mega Dimension | Catalogue de jeu |
| starmie-mega | starmie | water / psychic | 60 / 100 / 105 / 130 / 105 / 120 | huge-power | Legends Z-A / Mega Dimension | Catalogue de jeu |
| dragonite-mega | dragonite | dragon / flying | 91 / 124 / 115 / 145 / 125 / 100 | multiscale | Legends Z-A / Mega Dimension | Catalogue de jeu |
| meganium-mega | meganium | grass / fairy | 80 / 92 / 115 / 143 / 115 / 80 | mega-sol | Legends Z-A / Mega Dimension | Catalogue de jeu |
| feraligatr-mega | feraligatr | water / dragon | 85 / 160 / 125 / 89 / 93 / 78 | dragonize | Legends Z-A / Mega Dimension | Catalogue de jeu |
| skarmory-mega | skarmory | steel / flying | 65 / 140 / 110 / 40 / 100 / 110 | stalwart | Legends Z-A / Mega Dimension | Catalogue de jeu |
| froslass-mega | froslass | ice / ghost | 70 / 80 / 70 / 140 / 100 / 120 | snow-warning | Legends Z-A / Mega Dimension | Catalogue de jeu |
| emboar-mega | emboar | fire / fighting | 110 / 148 / 75 / 110 / 110 / 75 | mold-breaker | Legends Z-A / Mega Dimension | Catalogue de jeu |
| excadrill-mega | excadrill | ground / steel | 110 / 165 / 100 / 65 / 65 / 103 | piercing-drill | Legends Z-A / Mega Dimension | Catalogue de jeu |
| scolipede-mega | scolipede | bug / poison | 60 / 140 / 149 / 75 / 99 / 62 | shell-armor | Legends Z-A / Mega Dimension | Catalogue de jeu |
| scrafty-mega | scrafty | dark / fighting | 65 / 130 / 135 / 55 / 135 / 68 | intimidate | Legends Z-A / Mega Dimension | Catalogue de jeu |
| eelektross-mega | eelektross | electric | 85 / 145 / 80 / 135 / 90 / 80 | eelevate | Legends Z-A / Mega Dimension | Catalogue de jeu |
| chandelure-mega | chandelure | ghost / fire | 60 / 75 / 110 / 175 / 110 / 90 | infiltrator | Legends Z-A / Mega Dimension | Catalogue de jeu |
| chesnaught-mega | chesnaught | grass / fighting | 88 / 137 / 172 / 74 / 115 / 44 | bulletproof | Legends Z-A / Mega Dimension | Événement / récompense classée |
| delphox-mega | delphox | fire / psychic | 75 / 69 / 72 / 159 / 125 / 134 | levitate | Legends Z-A / Mega Dimension | Événement / récompense classée |
| greninja-mega | greninja | water / dark | 72 / 125 / 77 / 133 / 81 / 142 | protean | Legends Z-A / Mega Dimension | Événement / récompense classée |
| pyroar-mega | pyroar | fire / normal | 86 / 88 / 92 / 129 / 86 / 126 | fire-mane | Legends Z-A / Mega Dimension | Catalogue de jeu |
| floette-mega | floette | fairy | 74 / 85 / 87 / 155 / 148 / 102 | fairy-aura | Legends Z-A / Mega Dimension | Catalogue de jeu |
| malamar-mega | malamar | dark / psychic | 86 / 102 / 88 / 98 / 120 / 88 | contrary | Legends Z-A / Mega Dimension | Catalogue de jeu |
| barbaracle-mega | barbaracle | rock / fighting | 72 / 140 / 130 / 64 / 106 / 88 | tough-claws | Legends Z-A / Mega Dimension | Catalogue de jeu |
| dragalge-mega | dragalge | poison / dragon | 65 / 85 / 105 / 132 / 163 / 44 | regenerator | Legends Z-A / Mega Dimension | Catalogue de jeu |
| hawlucha-mega | hawlucha | fighting / flying | 78 / 137 / 100 / 74 / 93 / 118 | no-guard | Legends Z-A / Mega Dimension | Catalogue de jeu |
| zygarde-mega | zygarde | dragon / ground | 216 / 70 / 91 / 216 / 85 / 100 | à compléter | Legends Z-A / Mega Dimension | Catalogue de jeu |
| drampa-mega | drampa | normal / dragon | 78 / 85 / 110 / 160 / 116 / 36 | berserk | Legends Z-A / Mega Dimension | Catalogue de jeu |
| falinks-mega | falinks | fighting | 65 / 135 / 135 / 70 / 65 / 100 | defiant | Legends Z-A / Mega Dimension | Catalogue de jeu |
| raichu-mega-x | raichu | electric | 60 / 135 / 95 / 90 / 95 / 110 | electric-surge | Legends Z-A / Mega Dimension | Catalogue de jeu |
| raichu-mega-y | raichu | electric | 60 / 100 / 55 / 160 / 80 / 130 | no-guard | Legends Z-A / Mega Dimension | Catalogue de jeu |
| chimecho-mega | chimecho | psychic / steel | 75 / 50 / 110 / 135 / 120 / 65 | levitate | Legends Z-A / Mega Dimension | Catalogue de jeu |
| absol-mega-z | absol | dark / ghost | 65 / 154 / 60 / 75 / 60 / 151 | sharpness | Legends Z-A / Mega Dimension | Catalogue de jeu |
| staraptor-mega | staraptor | fighting / flying | 85 / 140 / 100 / 60 / 90 / 110 | contrary | Legends Z-A / Mega Dimension | Catalogue de jeu |
| garchomp-mega-z | garchomp | dragon | 108 / 130 / 85 / 141 / 85 / 151 | levitate | Legends Z-A / Mega Dimension | Événement / récompense classée |
| lucario-mega-z | lucario | fighting / steel | 70 / 100 / 70 / 164 / 70 / 151 | aura-guard | Legends Z-A / Mega Dimension | Catalogue de jeu |
| heatran-mega | heatran | fire / steel | 91 / 120 / 106 / 175 / 141 / 67 | water-compaction | Legends Z-A / Mega Dimension | Catalogue de jeu |
| darkrai-mega | darkrai | dark | 70 / 120 / 130 / 165 / 130 / 85 | à compléter | Legends Z-A / Mega Dimension | Catalogue de jeu |
| golurk-mega | golurk | ground / ghost | 89 / 159 / 105 / 70 / 105 / 55 | unseen-fist | Legends Z-A / Mega Dimension | Catalogue de jeu |
| meowstic-male-mega | meowstic | psychic | 74 / 48 / 76 / 143 / 101 / 124 | trace | Legends Z-A / Mega Dimension | Catalogue de jeu |
| crabominable-mega | crabominable | fighting / ice | 97 / 157 / 122 / 62 / 107 / 33 | iron-fist | Legends Z-A / Mega Dimension | Catalogue de jeu |
| golisopod-mega | golisopod | bug / steel | 75 / 150 / 175 / 70 / 120 / 40 | tough-claws | Legends Z-A / Mega Dimension | Catalogue de jeu |
| magearna-mega | magearna | steel / fairy | 80 / 125 / 115 / 170 / 115 / 95 | à compléter | Legends Z-A / Mega Dimension | Catalogue de jeu |
| magearna-original-mega | magearna | steel / fairy | 80 / 125 / 115 / 170 / 115 / 95 | à compléter | Legends Z-A / Mega Dimension | Catalogue de jeu |
| zeraora-mega | zeraora | electric | 88 / 157 / 75 / 147 / 80 / 153 | à compléter | Legends Z-A / Mega Dimension | Événement / récompense classée |
| scovillain-mega | scovillain | grass / fire | 65 / 138 / 85 / 138 / 85 / 75 | spicy-spray | Legends Z-A / Mega Dimension | Catalogue de jeu |
| glimmora-mega | glimmora | rock / poison | 83 / 90 / 105 / 150 / 96 / 101 | adaptability | Legends Z-A / Mega Dimension | Catalogue de jeu |
| tatsugiri-curly-mega | tatsugiri | dragon / water | 68 / 65 / 90 / 135 / 125 / 92 | special-order | Legends Z-A / Mega Dimension | Catalogue de jeu |
| tatsugiri-droopy-mega | tatsugiri | dragon / water | 68 / 65 / 90 / 135 / 125 / 92 | special-order | Legends Z-A / Mega Dimension | Catalogue de jeu |
| tatsugiri-stretchy-mega | tatsugiri | dragon / water | 68 / 65 / 90 / 135 / 125 / 92 | special-order | Legends Z-A / Mega Dimension | Catalogue de jeu |
| baxcalibur-mega | baxcalibur | dragon / ice | 115 / 175 / 117 / 105 / 101 / 87 | thermal-exchange | Legends Z-A / Mega Dimension | Événement / récompense classée |
| meowstic-female-mega | meowstic | psychic | 74 / 48 / 76 / 143 / 101 / 124 | trace | Legends Z-A / Mega Dimension | Catalogue de jeu |

## 4. Système distinct : Primo-Résurgence

La Primo-Résurgence n'est pas une Méga-Évolution et ses deux formes ne sont pas incluses dans le décompte des Méga-Évolutions. Elle doit néanmoins figurer dans l'inventaire des transformations spéciales du jeu :

| Espèce | Forme | Objet tenu | Types | Stats de base PV/Att/Déf/Atq Spé/Déf Spé/Vit | Talent |
|---|---|---|---|---|---|
| Kyogre | Primo-Kyogre | Orbe Bleu | Eau | 100 / 150 / 90 / 180 / 160 / 90 | Mer Primaire |
| Groudon | Primo-Groudon | Orbe Rouge | Sol / Feu | 100 / 180 / 160 / 150 / 90 / 90 | Terre Finale |

Ces deux formes sont déjà présentes dans les données PokeAPI du dépôt sous les identifiants `kyogre-primal` et `groudon-primal`. Leur disponibilité dans Sunset Arise reste à décider avec le Pokédex final. Les Orbes Bleu et Rouge sont des objets tenus distincts des Méga-Gemmes. La Primo-Résurgence se déclenche automatiquement à l'entrée en combat et peut coexister avec une Méga-Évolution.

La spécification complète est publiée dans `PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md`.

## 5. Croisement avec le contenu de Sunset Arise

L'inspection du dépôt a trouvé des données PokeAPI sous `data/pokemon/pokeapi/v2/csv/`, dont `pokemon.csv`, `pokemon_forms.csv`, `pokemon_species.csv`, `pokemon_types.csv`, `pokemon_stats.csv` et `pokemon_abilities.csv`. Le fichier `pokemon_forms.csv` comporte 97 formes marquées `is_mega=1`.

En revanche, le dépôt ne contient pas encore de Pokédex final validé pour Sunset Arise ni de liste d'espèces jouables/rencontrables approuvée. Le catalogue ci-dessus est donc une **liste de référence candidate**, pas une déclaration que toutes ces espèces seront présentes dans le jeu. Aucune espèce ne doit être ajoutée automatiquement au roster de Sunset Arise à partir de ce seul catalogue.

Pour chaque forme, la future décision de contenu devra vérifier :
1. si l'espèce de base appartient au Pokédex retenu pour Sunset Arise ;
2. si la forme Méga sera disponible ou exclue ;
3. si la Méga-Gemme correspondante sera présente ;
4. la méthode d'obtention de la Méga-Gemme (exploration, quête, récompense de dominant ou autre contenu explicitement conçu) ;
5. les éventuelles exceptions de fonctionnement propres à l'espèce.

## 6. Données restant à compléter

- Vérification de chaque talent et des éventuelles valeurs manquantes dans les sources officielles.
- Association exacte entre chaque forme et sa Méga-Gemme, y compris Rayquaza qui constitue une exception et n'utilise pas de Méga-Gemme.
- Noms français officiels des formes et des Méga-Gemmes.
- Données complètes des espèces et formes qui ne sont pas présentes dans la version PokeAPI importée.
- Disponibilité définitive dans le Pokédex Sunset Arise.
- Sources, licences et disponibilité des sprites, modèles, effets visuels et animations.

## 7. Sources et provenance

- Bulbapedia, liste du Pokédex Méga-Évolution de Legends: Z-A : https://bulbapedia.bulbagarden.net/wiki/MEdex
- Bulbapedia, données de comptage et distinction entre 93 entrées, 87 espèces, 81 entrées directement accessibles et 12 formes événementielles : https://bulbapedia.bulbagarden.net/wiki/MEdex
- Serebii, nouvelles Méga-Évolutions du DLC Mega Dimension : https://www.serebii.net/legendsz-a/dlc-megaevolutions.shtml
- Données PokeAPI importées dans le dépôt : `data/pokemon/pokeapi/v2/csv/` (notamment `pokemon_forms.csv`, `pokemon.csv`, `pokemon_types.csv`, `pokemon_stats.csv`, `pokemon_abilities.csv`).
- Primo-Résurgence (Kyogre et Groudon) : `PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md`.

## 8. Conclusion

Le catalogue de référence complet est maintenant inventorié au niveau des formes techniques. Il reste à le croiser avec le Pokédex final de Sunset Arise avant de décider quelles Méga-Évolutions seront réellement jouables. Cette étape est documentaire : aucun moteur, aucune animation et aucun asset n'a été implémenté ou importé par ce document.
