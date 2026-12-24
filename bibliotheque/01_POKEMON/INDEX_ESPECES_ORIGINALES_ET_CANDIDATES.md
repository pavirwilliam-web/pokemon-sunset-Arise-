# Catalogue central — espèces originales et créations candidates

Mise à jour : 24 décembre 2026

Ce catalogue rapproche les espèces inédites de Pokémon Z et les créations relevées dans Re:Union DX. Il sert de liste de référence documentaire pour la bibliothèque Pokémon. Il recense actuellement **28 espèces personnalisées principales** dans le registre (17 Pokémon Z + 11 candidates Paradoxe Re:Union). Les 10 créations de catégorie Jubilee sont conservées séparément comme candidates à classifier avant promotion au Pokédex ; le vivier documentaire contient donc 38 candidates, sans compter les autres entités de jeu. Il ne signifie pas que ces espèces sont déjà intégrées au moteur.

## Pokémon Z — 17 espèces originales confirmées par le PBS

Le workflow d'indexation Pokémon Z compare les 1 018 entrées PBS à la référence officielle et retient 17 espèces originales. Les 70 battlers sont présents dans la bibliothèque centrale, lisibles **70/70** et identiques à la source **70/70**. Les 33 icônes PC (17 normales + 14 shiny + 2 variantes Constellar) sont copiées, lisibles **33/33** et identiques à leur source **33/33**.

- 899 — Cefireon (CEFIREON)
- 900 — Maidible (MAIDIBLE)
- 901 — Zippectre (ZIPPECTRE)
- 902 — Soundow (SOUNDOW)
- 996 — Cherrilier (CHERRILIER)
- 997 — Royaleon (ROYALEON)
- 998 — Gourmaus (GOURMAUS)
- 1007 — Halcombate (HALCOMBATE)
- 1008 — Serdupla (SERDUPLA)
- 1009 — Zanghoul (ZANGHOUL)
- 1010 — Freyjynx (FREYJYNX)
- 1011 — Fobeto (FOBETO)
- 1012 — Constellar (CONSTELLAR)
- 1013 — Luvourne (LUVOURNE)
- 1014 — Marolier (MAROLIER)
- 1015 — Sudrasil (SUDRASIL)
- 1018 — Auretosk (AURETOSK)

Référence détaillée : `bibliotheque/01_POKEMON/POKEMON_Z_EXCLUSIVES_INDEX.md` et `POKEMON_Z_EXCLUSIVES_INDEX.json`. Manifeste des icônes copiées : `POKEMON_Z_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json`, miroir central `bibliotheque/01_POKEMON/fichiers/pokemon-z/icons/`.

### Nouvelles évolutions Pokémon Z détectées dans les 1 018 entrées PBS

Le rapprochement inverse de tous les champs `Evolutions` confirme **17 relations d'évolution entrantes** vers ces créations, couvrant 16 des 17 espèces (Constellar a deux sources). Auretosk n'a pas de parent déclaré.

| Pokémon existant | Nouvelle évolution | Condition PBS |
|---|---|---|
| Évoli | Cefireon | Item : PLUMAEOLICA |
| Mysdibule | Maidible | Niveau 45 |
| Branette | Zippectre | Niveau 40 |
| Nanméouïe (Audino) | Soundow | Niveau 40 |
| Ceriflor | Cherrilier | Niveau 32 |
| Évoli | Royaleon | Item : PELUCAREGIA |
| Famignol | Gourmaus | Niveau 38 |
| Brutalibré | Halcombate | Niveau 55 |
| Séviper | Serdupla | Niveau 52 |
| Mangriff | Zanghoul | Niveau 52 |
| Lippoutou (Jynx) | Freyjynx | Niveau 65 |
| Hypnomade | Fobeto | Niveau 65 |
| Séléroc | Constellar | Séléroc + Solaroc dans l'équipe |
| Solaroc | Constellar | Solaroc + Séléroc dans l'équipe |
| Lovdisc | Luvourne | Niveau 60 |
| Ossatueur | Marolier | Niveau 65 |
| Simularbre | Sudrasil | Niveau 70 |

Les noms d'objets et conditions sont conservés tels que déclarés dans le PBS. Les 17 relations sont détaillées dans `POKEMON_Z_EXCLUSIVES_INDEX.json` et le tableau du rapport Markdown.

Réserves déjà identifiées : Sudrasil n'a pas de battlers shiny ; Cherrilier et Gourmaus déclarent deux formes mais n'ont qu'un seul quadruplet de battlers ; Constellar a une seconde série distincte non nommée dans le PBS. Les icônes PC ont maintenant été retrouvées et copiées : 33 fichiers pour les 17 espèces (17 normales et 14 shiny), avec 33/33 copies vérifiées. Il manque encore trois icônes shiny (Soundow, Gourmaus et Sudrasil). Les empreintes et overworld restent à rechercher dans les sources complètes.

## Re:Union DX — 11 candidates Paradoxe selon l'union des deux données

Les catégories de `species.dat` et les métadonnées `Battle Paradox Pokemon` de `pokemon.ebdx` ne coïncident pas totalement. L'union donne 11 candidates :

- CRETEVELOCE
- CROQUEVENIN
- DANSEMIRAGE
- FAUXDEFER
- FORGE
- GENOMEDEFER
- IRONASSAULT
- IRONSNIPER
- PLASMADEFER
- REGNECROC
- SOUFFLEMIRACLE

- 10 sont classées « Paradoxe » dans `species.dat`.
- 9 créations personnalisées sont marquées par l'étiquette de combat « Battle Paradox Pokemon » dans `pokemon.ebdx`.
- `GENOMEDEFER` et `IRONASSAULT` ont la catégorie Paradoxe dans les données d'espèce mais pas l'étiquette de combat repérée.
- `IRONSNIPER` est classé « Dragon » dans les données d'espèce mais porte l'étiquette de combat Paradoxe.

Couverture :
- 9/11 ont face/dos normal + shiny.
- 2/11 (`GENOMEDEFER`, `IRONASSAULT`) n'ont que face/dos normaux.
- 9/11 ont une icône PC normale et un follower normal/shiny.
- 0/11 n'a d'icône PC shiny distincte dans les chemins inspectés.
- Aucune empreinte n'a été trouvée dans les dossiers contrôlés.

## Re:Union DX — 10 créations de catégorie Jubilee

- BOBINEDEFER — Bobine-de-fer
- CLONEDEFER — Chaos-de-fer
- COUVETERREUR — Couve Terreur
- CRACHETOXINE — Crache Toxine
- CROQUEVIE — Croque Vie
- DENTDEFER — Dent-de-fer
- ECHODEFER — Echo-de-fer
- EXPX24 — EXP-X24
- IRONFAREWELL — Éclat-de-fer
- RONGEFUREUR — Ronge Fureur

Couverture physique :
- `IRONFAREWELL` possède face/dos normal, face/dos shiny, icône PC normale et follower normal/shiny (7 fichiers).
- Les neuf autres n'ont qu'un battler face normal chacun.
- Les 16 fichiers de ce lot ont été ajoutés à la bibliothèque centrale et vérifiés.

## Autres espèces personnalisées et formes à examiner

Le décodage de `species.dat` a relevé 94 espèces personnalisées distinctes après normalisation des alias Nidoran. Ce nombre ne doit pas être interprété comme 94 Pokémon supplémentaires à ajouter automatiquement au Pokédex : il comprend des entrées de crossover, des personnages et des formes spéciales.

- 70 entrées de catégorie « Big Horn » : 70 entrées. Leurs entrées Pokédex source sont toutes des placeholders « . » ; plusieurs noms renvoient clairement à des personnages/crossovers (Mega Man, Deltarune, Yu-Gi-Oh!, etc.). Elles sont donc conservées comme entités de jeu à classifier, sans les ajouter au Pokédex Pokémon.
- Autres entrées hors catégories Paradoxe/Jubilee/Big Horn : 3 enregistrements à classifier. Le graphe Re:Union ne montre aucune évolution entrante depuis un Pokémon officiel vers une création personnalisée ; la seule évolution sortante personnalisée est GRAVELERLEADER → GOLEM par LINKINGCORD.
- Les formes non-base de Pokémon officiels sont gardées séparément : 643 enregistrements à comparer aux formes officielles, sans les compter comme nouvelles espèces.
- Les alias internes de Nidoran femelle/mâle sont rattachés aux espèces officielles et exclus du décompte personnalisé.

### Liste Big Horn conservée pour classification

- AGATHION
- AGIDO
- ANDRAS
- ARCHANGE
- ARSENE
- BASS
- BATTY
- BERITH
- BICORN
- BIGBRUTE
- BILLY
- BLINDSECT
- BLOK
- BLUEYES
- CAVENRAGE
- DASH
- DEVILER
- ELECMAN
- ELEMPEROR
- ELIGOR
- FIREMAN
- FLASHMAN
- FROLION
- GAIAA
- GEANROC
- GREGAR
- HARPIE
- HATHY
- HEELNAVI
- INCUBUS
- JIGSAWRY
- KAMOSHIDA
- KANKRELAT
- KELDO
- KILLPLANT
- KRABE
- KRIS
- LADJINN
- LANCER
- LUSTRIER
- MAGECHAOS
- MAGEOMBRE
- MANDRAKE
- MAUDRAGON
- METTAUR
- OBELISK
- OMBRETTE
- OSIRIS
- PALADIN
- PYROJACK
- REDEYES
- RENONCE
- RUDINN
- SCUTTLEST
- SEIRARYU
- SHADEMAN
- SILKY
- SPADASSIN
- SPAMTONNEO
- SPIKEY
- SPOOKY
- SUSIE
- SWORDY
- TARENTULE
- THOUSANDRAGON
- TRUMPY
- ULTIMATE
- WILLIAM
- ZERA
- ZOLGA

### Autres entrées à classifier

- DIALGAA — Temporal
- GRAVELERLEADER — Rock
- MEGAMAN — Temporal

## Ressources Re:Union DX rangées dans la bibliothèque centrale

Le manifeste global `bibliotheque/01_POKEMON/REUNION_DX_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json` contient **167 fichiers** repérés pour les 94 entrées personnalisées de Re:Union DX.

| Famille | Nombre |
|---|---:|
| Battlers EBDX | 128 |
| Icônes PC normales | 12 |
| Followers normaux | 10 |
| Followers shiny | 10 |
| Sprites Characters supplémentaires | 6 |
| Autres graphiques | 1 |
| **Total** | **167** |

Le workflow a contrôlé les 162 images : **167/167 lisibles** et **162/162 copies centrales identiques à leur source**, sans échec de décodage ni écart binaire. Les dimensions, modes, transparences et frames sont dans `REUNION_DX_CUSTOM_SPECIES_IMAGE_VALIDATION.json`.

Le premier lot de 86 fichiers ciblait les 11 candidates Paradoxe et les 10 entrées Jubilee. Le manifeste global a ensuite été étendu à 167 fichiers grâce à la recherche par noms internes et noms affichés : cinq correspondances supplémentaires ont été trouvées (BICORNE, CHAOSDEFER, FAUFILEDARD, FORGEDEFER et GAIA). Cela ajoute notamment deux icônes PC alternatives pour Croquevenin et Forge. Ce rangement élargi ne signifie pas que les crossovers/personnages doivent rejoindre le Pokédex.

Répertoire central : `bibliotheque/01_POKEMON/fichiers/reunion-dx/Graphics/`.


## Registre principal à 28 espèces

Le registre structuré utilisé comme liste principale des créations Pokémon est `bibliotheque/01_POKEMON/CUSTOM_POKEMON_SPECIES_REGISTRY.md` (JSON associé : `CUSTOM_POKEMON_SPECIES_REGISTRY.json`). Il contient les 17 espèces Pokémon Z et les 11 candidates Paradoxe Re:Union, avec leurs évolutions d'origine, sprites disponibles, ressources manquantes et état des copies centrales. Les 10 Jubilee restent hors de ce registre principal en attendant leur classification.

Dossiers de données jouables : `bibliotheque/01_POKEMON/CUSTOM_SPECIES_PLAYABILITY_DOSSIERS.md` et JSON associé. Les 28 fiches contiennent les types, stats, talents, capacités par niveau et compatibilités CT Pokémon Z ; les données de combat et d'apprentissage brutes des 11 Paradoxes Re:Union sont également extraites. Les effets de talents/capacités et les correspondances de CT restent à mapper avant intégration moteur.

## Règles de sélection

- Les espèces Pokémon Z originales et les créations Re:Union identifiées ci-dessus restent dans la bibliothèque de candidats à intégrer au Pokédex de Sunset Arise.
- Les entrées de crossover/personnages et les formes spéciales ne sont pas promues automatiquement comme nouvelles espèces.
- Toute relation d'évolution doit provenir des données source ; ne pas en inventer.
- Les sprites manquants doivent être recherchés dans les archives originales ou produits ultérieurement avec validation, jamais simulés par une simple copie de sprite normal.
- Les formes Gigamax sont exclues du jeu et de tous les futurs catalogues de sélection. L'audit du Graphics source Re:Union a repéré 228 fichiers Gigamax (156 battlers, 71 icônes et 1 sprite de personnage) ; **0** n'a été copié dans le miroir central. La forme Snorlax Gigamax (SNORLAX_2) est également exclue des 643 formes officielles à examiner.
- La validation des dimensions, animations, empreintes, compatibilité des formats et intégration moteur reste à faire.

## Workflows d'automatisation

- Re:Union DX : `.github/workflows/audit-reunion-dx-custom-species.yml` — décode les données Ruby Marshal, compare les espèces à la référence officielle, indexe les catégories Paradoxe et les fichiers graphiques, puis publie les rapports.
- Pokémon Z : `.github/workflows/index-pokemon-z-exclusives.yml` — indexe les 17 espèces originales, les battlers, les formes PBS et les évolutions déclarées.
