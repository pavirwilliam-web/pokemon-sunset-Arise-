# Pokémon Re:Union DX — créations Paradoxe et couverture des ressources

Date du contrôle : 24 décembre 2026

## Sources inspectées

- Données espèces : `assets/reunion-dx/data/source/species.dat` (données binaires Ruby Marshal, conservées intactes).
- Métadonnées combat : `assets/reunion-dx/data/source/pokemon.ebdx` (données binaires EBDX, conservées intactes).
- Sprites de combat : `assets/reunion-dx/library/Graphics/EBDX/Battlers/`.
- Icônes PC/équipe : `assets/reunion-dx/library/Graphics/Pokemon/Icons/` et `Icons shiny/`.
- Sprites de suivi/overworld : `assets/reunion-dx/library/Graphics/Characters/Followers/` et `Followers shiny/`.
- Autres sprites de personnages : `assets/reunion-dx/library/Graphics/Characters/`.

Les fichiers binaires sources ont été décodés en lecture seule pour relever les noms internes et catégories. Les originaux n'ont pas été modifiés.

## Règle des icônes PC/équipe dérivées

La règle générale de fabrication d'une icône miniature depuis le battler de face normal, lorsque l'icône source manque, est définie dans [REGLE_ICONES_DERIVEES_CREATIONS_PERSONNALISEES.md](REGLE_ICONES_DERIVEES_CREATIONS_PERSONNALISEES.md). Les icônes normales existantes doivent être conservées ; les créations non capturables Génome-de-fer et Assaut-de-fer restent exemptées conformément à la décision utilisateur.

## Identification croisée des créations Paradoxe

L'index structuré des 11 candidates, de leurs catégories source et de chaque ressource disponible/manquante est maintenu dans `bibliotheque/01_POKEMON/REUNION_DX_PARADOX_INDEX.json`.

Deux champs indépendants ont été rapprochés :
1. La catégorie Pokédex `Paradoxe` dans `species.dat`.
2. La catégorie de combat `Battle Paradox Pokemon` dans `pokemon.ebdx`.

La première source identifie 10 créations : `SOUFFLEMIRACLE`, `DANSEMIRAGE`, `REGNECROC`, `CROQUEVENIN`, `CRETEVELOCE`, `GENOMEDEFER`, `FORGE`, `FAUXDEFER`, `PLASMADEFER`, `IRONASSAULT`.

La seconde source identifie 9 créations parmi les entrées de combat Paradoxe : `SOUFFLEMIRACLE`, `DANSEMIRAGE`, `REGNECROC`, `CROQUEVENIN`, `CRETEVELOCE`, `FORGE`, `FAUXDEFER`, `PLASMADEFER`, `IRONSNIPER`. Elle contient également les Paradoxes officiels, qui ne sont pas des créations originales de Re:Union DX et ne sont donc pas ajoutés une seconde fois au catalogue.

**Union des deux sources : 11 créations Paradoxe candidates.** L'écart de classification doit être conservé : `GENOMEDEFER` et `IRONASSAULT` sont catégorisés « Paradoxe » dans `species.dat`, mais n'ont pas la catégorie de combat attendue repérée dans `pokemon.ebdx`. `IRONSNIPER`, à l'inverse, porte la catégorie « Dragon » dans `species.dat`, mais « Battle Paradox Pokemon » dans `pokemon.ebdx`.

| Nom interne | Nom affiché dans les données | Classification constatée |
|---|---|---|
| `SOUFFLEMIRACLE` | Souffle Miracle | Paradoxe dans les deux sources |
| `DANSEMIRAGE` | Danse Mirage | Paradoxe dans les deux sources |
| `REGNECROC` | Règne Croc | Paradoxe dans les deux sources |
| `CROQUEVENIN` | Faufile Dard | Paradoxe dans les deux sources |
| `CRETEVELOCE` | Crête Véloce | Paradoxe dans les deux sources |
| `GENOMEDEFER` | Génome-de-fer | Paradoxe dans species.dat uniquement |
| `FORGE` | Forge-de-fer | Paradoxe dans les deux sources |
| `FAUXDEFER` | Faux-de-fer | Paradoxe dans les deux sources |
| `PLASMADEFER` | Plasma-de-fer | Paradoxe dans les deux sources |
| `IRONASSAULT` | Assaut-de-fer | Paradoxe dans species.dat uniquement |
| `IRONSNIPER` | Canon-de-fer | Catégorie combat Paradoxe uniquement |

Les noms affichés sont repris des données source ; les accents et libellés ne sont pas normalisés dans les noms internes.

## Matrice de présence des ressources

Contrôle effectué sur les fichiers physiques du tree Git de `Graphics/`, sans se limiter aux noms annoncés dans un manifeste.

| Création | Face normale | Dos normal | Face shiny | Dos shiny | Icône PC normale | Icône PC shiny | Suiveur normal | Suiveur shiny |
|---|---|---|---|---|---|---|---|---|
| Souffle Miracle | oui | oui | oui | oui | oui | non | oui | oui |
| Danse Mirage | oui | oui | oui | oui | oui | non | oui | oui |
| Règne Croc | oui | oui | oui | oui | oui | non | oui | oui |
| Faufile Dard | oui | oui | oui | oui | oui | non | oui | oui |
| Crête Véloce | oui | oui | oui | oui | oui | non | oui | oui |
| Génome-de-fer | oui | oui | non requis | non requis | non requis | non requis | non requis | non requis |
| Forge-de-fer | oui | oui | oui | oui | oui | non | oui | oui |
| Faux-de-fer | oui | oui | oui | oui | oui | non | oui | oui |
| Plasma-de-fer | oui | oui | oui | oui | oui | non | oui | oui |
| Assaut-de-fer | oui | oui | non requis | non requis | non requis | non requis | non requis | non requis |
| Canon-de-fer | oui | oui | oui | oui | oui | non | oui | oui |

### Alias d'icônes repérés

Deux autres noms de fichiers existent dans la source, mais ne représentent pas deux icônes supplémentaires :
- `FORGEDEFER.png` a exactement le même SHA Git que `FORGE.png`.
- `REGNESABRE.png` a exactement le même SHA Git que `REGNECROC.png`.

Ils sont consignés comme alias dans le manifeste et ne sont pas comptés comme ressources distinctes.

### Bilan physique exact

- **40 sprites de combat** : 9 créations possèdent les quatre vues (face/dos normal + shiny) ; Génome-de-fer et Assaut-de-fer n'ont que face/dos normaux.
- **9 icônes PC/équipe normales** présentes.
- **9 icônes PC/équipe normales** présentes pour les créations qui en disposent dans la source.
- **Aucune icône PC/équipe shiny** n'est fournie dans ce lot ; ce n'est pas une ressource requise.
- **9 suiveurs normaux et 9 suiveurs shiny** présents pour les créations qui disposent de ces sprites.
- **3 fichiers supplémentaires** sous `Graphics/Characters/` : Danse Mirage, Règne Croc et Faux-de-fer. Leur rôle exact dans les animations de déplacement reste à contrôler.
- **Aucune empreinte Pokémon** identifiée pour ces 11 créations dans `Graphics/Pokemon/Footprints/`.
- La présence d'un fichier de suiveur ne valide pas encore ses directions, ses frames, son animation, ses dimensions ni son rendu dans le moteur.

## Ressources absentes mais non requises

Génome-de-fer et Assaut-de-fer disposent des sprites de combat face/dos normaux. Les sprites shiny, les icônes PC/équipe et les sprites suiveurs ne sont pas fournis pour ces deux créations. Ces absences sont acceptées pour Sunset Arise : elles ne bloquent ni leur présence dans le catalogue de ressources ni leur éventuelle utilisation comme adversaires/non-capturables. Il n'est pas prévu de rechercher ou de produire ces fichiers.

Les icônes PC/équipe mentionnées dans la matrice sont les petites images utilisées pour représenter un Pokémon dans les interfaces d'équipe/boîte/PC ; ce ne sont ni les battlers de combat ni les sprites suiveurs. Les icônes shiny ne sont pas requises.

Les éventuelles vérifications complémentaires des autres ressources doivent rester limitées au rangement des fichiers réellement disponibles, sans créer de nouvelles exigences de complétude.

## Autres créations originales repérées, hors classification Paradoxe

Les données `species.dat` contiennent aussi des entrées personnalisées avec d'autres catégories, notamment `IRONFAREWELL`, `CLONEDEFER`, `COUVETERREUR`, `CROQUEVIE`, `ECHODEFER`, `BOBINEDEFER`, `CRACHETOXINE`, `RONGEFUREUR`, `DENTDEFER` et `EXPX24`. Elles ne sont pas mélangées aux 11 candidates Paradoxe dans cette matrice. Elles constituent un lot distinct à classifier et à auditer, ainsi que les autres entrées personnalisées/crossover du fichier.

## Règle d'exclusion Gigamax

Les formes Gigamax sont **exclues de Pokémon Sunset Arise**. Elles ne sont ni ajoutées au catalogue des formes candidates, ni comptées comme ressources à compléter. Les éventuels fichiers suffixés `_gmax` restent hors de la sélection du jeu.

## Copie dans la bibliothèque centrale — 24 décembre 2026

Le premier lot de **86 fichiers graphiques** (11 candidates Paradoxe + 10 entrées Jubilee) a été copié à l'identique dans la bibliothèque centrale. L'import documentaire a ensuite été élargi à l'ensemble des 94 entrées personnalisées identifiées par les données source.

Le manifeste global actuel `bibliotheque/01_POKEMON/REUNION_DX_CUSTOM_SPECIES_GRAPHICS_IMPORT_MANIFEST.json` recense **167 fichiers** copiés depuis `assets/reunion-dx/library/Graphics/` vers `bibliotheque/01_POKEMON/fichiers/reunion-dx/Graphics/` :
- 128 battlers EBDX ;
- 12 icônes PC normales ;
- 10 followers normaux ;
- 10 followers shiny ;
- 6 sprites complémentaires sous `Characters/` ;
- 1 autre graphique.

Le workflow a vérifié **167/167 images lisibles** et **167/167 copies identiques à la source** (SHA Git et comparaison binaire). Les dimensions, formats, modes colorimétriques, transparences et frames sont dans `REUNION_DX_CUSTOM_SPECIES_IMAGE_VALIDATION.json`.

Le manifeste initial des 86 fichiers reste conservé comme trace du premier lot. Le manifeste global de 167 fichiers le complète et devient la référence de copie courante.

Cette opération est un rangement dans la bibliothèque centrale. Les fichiers originaux de Re:Union DX restent inchangés et les copies ne sont pas encore intégrées aux répertoires de ressources actives du jeu.

## État de validation

Ce rapport établit la présence physique des fichiers et les classifications textuelles repérées dans les données sources. Il ne certifie pas encore la conformité visuelle, le bon fonctionnement en jeu, la complétude des animations, les évolutions, ni les autorisations de réutilisation. Les originaux Re:Union DX sont conservés sans modification.


## Lot complémentaire — autres entrées personnalisées

L'examen des noms internes de `species.dat` et de l'arbre graphique de Re:Union DX a également repéré dix entrées personnalisées hors du lot des 11 candidates Paradoxe :

`IRONFAREWELL`, `CLONEDEFER`, `COUVETERREUR`, `CROQUEVIE`, `ECHODEFER`, `BOBINEDEFER`, `CRACHETOXINE`, `RONGEFUREUR`, `DENTDEFER` et `EXPX24`.

Leur classification précise (nouvelle espèce, forme originale, évolution, personnage/crossover ou autre entrée technique) reste à confirmer par décodage des champs de données. Elles sont donc gardées comme **candidates personnalisées**, sans les fusionner avec les 11 candidates Paradoxe.

### Ressources physiques repérées pour ce lot

- `IRONFAREWELL` : face/dos normal, face/dos shiny, icône PC normale et suiveur normal/shiny (7 fichiers).
- Les neuf autres entrées ont chacune un battler de face normal seulement (9 fichiers au total).
- Aucun dos, shiny, icône PC ou suiveur n'a été repéré pour ces neuf entrées dans les chemins inspectés.

**16 fichiers complémentaires** ont été copiés à l'identique dans la bibliothèque centrale, à côté du lot Paradoxe. Le manifeste de copie est étendu de 70 à 86 fichiers. Cette copie reste un rangement documentaire : aucune ressource n'est intégrée au moteur.


### Classification du lot complémentaire — données internes décodées

Le contrôle des chaînes et des champs de `species.dat` confirme que ces dix entrées portent toutes la catégorie source **`Jubilee`**. Elles constituent donc un groupe personnalisé distinct des 11 candidates classées Paradoxe.

| Nom interne | Nom affiché source | Catégorie `species.dat` |
|---|---|---|
| `IRONFAREWELL` | Éclat-de-fer | Jubilee |
| `CLONEDEFER` | Chaos-de-fer | Jubilee |
| `COUVETERREUR` | Couve Terreur | Jubilee |
| `CROQUEVIE` | Croque Vie | Jubilee |
| `ECHODEFER` | Echo-de-fer | Jubilee |
| `BOBINEDEFER` | Bobine-de-fer | Jubilee |
| `CRACHETOXINE` | Crache Toxine | Jubilee |
| `RONGEFUREUR` | Ronge Fureur | Jubilee |
| `DENTDEFER` | Dent-de-fer | Jubilee |
| `EXPX24` | EXP-X24 | Jubilee |

Le nom interne `CLONEDEFER` porte en plus l'étiquette de combat `Battle Clone` dans `pokemon.ebdx`. Cette étiquette ne remplace pas sa catégorie Pokédex `Jubilee`. Pour les neuf autres entrées, aucune étiquette de combat équivalente n'est attribuée ici sans preuve dans les données.

Leur statut dans Sunset Arise reste celui de **candidates originales Re:Union DX à examiner**, et non de Pokémon déjà validés dans le Pokédex du jeu. Il faudra encore relever leurs types, statistiques, talents, attaques, évolutions éventuelles et relations avec les espèces existantes avant de décider de leur statut final.


## Recherche croisée des ressources complémentaires — 24 décembre 2026

Les 21 candidates personnalisées Re:Union DX ont également été recherchées par nom interne dans les autres packs importés : battle, box/PC, empreintes, overworld, Showdown, sprites humains, battlers Pokémon Z et personnages de terrain Pokémon Z. **Aucune correspondance supplémentaire** n'a été trouvée dans ces familles.

Le dépôt ne fournit donc pas, pour les créations Re:Union, d'autres icônes PC shiny, empreintes ou sprites overworld au-delà des 167 fichiers du manifeste global désormais rangés. Les manques de Génome-de-fer, Assaut-de-fer et des neuf entrées Jubilee restent à rechercher dans les archives originales complètes ou à produire plus tard. Les fichiers présents ne sont pas encore vérifiés visuellement pour leurs dimensions, directions, frames ou compatibilité d'animation.


## Audit automatisé complet — workflow GitHub Actions du 24 décembre 2026

Le workflow `.github/workflows/audit-reunion-dx-custom-species.yml` a décodé en lecture seule les deux sources Ruby Marshal (`species.dat` et `pokemon.ebdx`), puis comparé les identifiants d'espèces à la référence officielle PokéAPI épinglée.

Résultats confirmés par le rapport généré :
- **1 763 enregistrements GameData::Species** décodés.
- **94 espèces personnalisées distinctes** après exclusion des espèces officielles et normalisation des alias internes de Nidoran.
- **10 espèces** portent la catégorie Pokédex « Paradoxe » dans `species.dat`.
- **9 créations personnalisées** portent l'étiquette de combat « Battle Paradox Pokemon » dans `pokemon.ebdx`.
- **11 candidates Paradoxe dans l'union des deux sources**, en conservant l'écart de classification de Génome-de-fer, Assaut-de-fer et Canon-de-fer.
- **10 créations de catégorie Jubilee** : les dix noms du lot complémentaire listé plus haut.
- **643 enregistrements de formes non-base de Pokémon officiels** restent séparés des nouvelles espèces.
- **18 488 fichiers graphiques** ont été examinés pour les correspondances de noms.

Répartition des 94 entrées personnalisées :
- 70 catégories « Big Horn » : conservées dans une file de classification séparée, car plusieurs sont des personnages/crossovers et ne doivent pas être ajoutés automatiquement au Pokédex.
- 10 catégories « Paradoxe ».
- 10 catégories « Jubilee ».
- 1 catégorie « Temporal » pour Dialga Primal (`DIALGAA`) : à traiter comme forme spéciale potentielle, pas comme nouvelle espèce confirmée.
- 1 catégorie « Rock » pour Graveler Leader (`GRAVELERLEADER`) : sa fiche indique une évolution sortante vers Golem par Linking Cord ; son statut exact reste à examiner.
- 1 catégorie « Dragon » pour Canon-de-fer (`IRONSNIPER`) : déjà inclus dans l'union des 11 candidates Paradoxe par son étiquette de combat.

Les alias internes Nidoran femelle/mâle sont rattachés aux espèces officielles et ne sont pas conservés comme espèces inédites.

Le rapport machine lisible, avec les noms, catégories, types, chemins des fichiers et matrice de présence, est disponible dans :
`bibliotheque/01_POKEMON/REUNION_DX_CUSTOM_SPECIES_AUDIT.json` et `REUNION_DX_CUSTOM_SPECIES_AUDIT.md`.

Le catalogue transversal des espèces originales Pokémon Z et Re:Union est maintenant :
`bibliotheque/01_POKEMON/INDEX_ESPECES_ORIGINALES_ET_CANDIDATES.md`.

Le workflow n'a pas généré de sprites manquants et n'a pas intégré de ressources au moteur. Les 167 fichiers du manifeste global restent vérifiés individuellement par SHA Git. Gigamax demeure exclu.


## Validation technique des 167 images rangées — 24 décembre 2026

Le workflow a ouvert les 167 images du manifeste global avec Pillow et contrôlé les copies source/bibliothèque :
- **167/167 images lisibles** ; aucune erreur de décodage image.
- **167/167 copies identiques** à la source, avec SHA Git recalculé et comparaison binaire.
- Les dimensions, formats, modes colorimétriques, transparences et nombres de frames sont consignés dans `REUNION_DX_CUSTOM_SPECIES_IMAGE_VALIDATION.json`.
- Le rapport récapitulatif est `REUNION_DX_CUSTOM_SPECIES_IMAGE_VALIDATION.md`.

Cette validation confirme l'intégrité et la lisibilité des fichiers. Elle ne remplace pas le contrôle visuel des dessins, du cadrage, des directions ou de l'animation.


## Exclusion Gigamax — règle du projet

Le contrôle complet du dossier source `assets/reunion-dx/library/Graphics/` a repéré **228 fichiers Gigamax** :
- 156 battlers EBDX ;
- 71 icônes PC ;
- 1 sprite de personnage.

Ils restent dans l'archive source pour conserver l'intégrité de la bibliothèque Re:Union, mais **aucun des 228 fichiers n'est copié dans le miroir central Pokémon** (`bibliotheque/01_POKEMON/fichiers/reunion-dx/Graphics/` : 0 fichier Gigamax).

Le décodage de `species.dat` a aussi trouvé une forme officielle `SNORLAX_2`, affichée « Snorlax Gigamax ». Elle est exclue de la file des formes à examiner. Aucune forme ou ressource Gigamax ne doit être sélectionnée pour Sunset Arise.


### Contrôle des relations d'évolution

Le workflow a rapproché les champs `Evolutions` de tous les enregistrements :
- **0 relation entrante** depuis un Pokémon officiel vers l'une des 94 espèces personnalisées Re:Union.
- **1 relation sortante** depuis une entrée personnalisée : `GRAVELERLEADER` → `GOLEM`, méthode `Item`, objet `LINKINGCORD`.
- Cette relation ne correspond pas à une nouvelle évolution d'un Pokémon officiel vers une espèce personnalisée ; elle décrit l'évolution sortante de l'entrée Graveler Leader.

Les nouvelles évolutions de Pokémon existants sont donc confirmées dans les données PBS de Pokémon Z (17 relations), pas dans les relations d'évolution Re:Union examinées.


La recherche par noms affichés (avec normalisation des accents) a trouvé cinq fichiers supplémentaires par rapport au premier index par identifiant interne : `BICORNE.png`, `CHAOSDEFER.png`, `FAUFILEDARD.png`, `FORGEDEFER.png` et `Gaia.png`. Deux sont des icônes PC alternatives pour Faufile Dard/Croquevenin et Forge-de-fer ; les autres sont des battlers/sprites de personnages d'entités personnalisées classées séparément.


## Réconciliation des ressources des 11 Paradoxes — 24 décembre 2026

Le manifeste central donne **72 chemins physiques** associés aux 11 Paradoxes, tous présents et identiques à leur source par SHA-256 (**72/72**). Le résumé antérieur à 70 ne comptabilisait pas les deux fichiers trouvés par recherche de noms affichés :
- `FAUFILEDARD.png` : icône PC alternative de Faufile Dard/Croquevenin ; son SHA-256 est différent de `CROQUEVENIN.png`, donc c'est bien un visuel distinct à conserver comme variante source.
- `FORGEDEFER.png` : deuxième chemin d'icône de Forge-de-fer ; SHA-256 identique à `FORGE.png`, donc doublon binaire, conservé sans le compter comme visuel distinct.

Trois fichiers `Graphics/Characters/` supplémentaires existent pour Danse Mirage, Faux-de-fer et Règne Croc. Chacun est identique par SHA-256 à son follower normal respectif : ce sont des chemins de compatibilité distincts, pas trois dessins différents.

Le total de 72 correspond aux chemins physiques, et non à 72 dessins uniques. Les 11 Paradoxes sont conservés dans le registre, mais les ressources absentes restent à rechercher : shiny PC pour les 11, et pour Génome-de-fer et Assaut-de-fer les deux battlers shiny, l'icône PC normale et les deux followers.
