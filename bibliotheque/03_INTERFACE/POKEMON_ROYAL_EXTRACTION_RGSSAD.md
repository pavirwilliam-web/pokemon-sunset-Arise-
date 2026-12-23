# Pokémon Royal — extraction des interfaces depuis Game.rgssad

Date : 23 décembre 2026 — workflow de déchiffrement corrigé; sortie temporaire créée par l'outil

## Constat

L'archive Pokémon Royal v0.1.14 contient 6 780 entrées ZIP et le conteneur chiffré `JUEGO/Game.rgssad` (504 201 369 octets). Le premier workflow ne cherchait que des répertoires graphiques déjà extraits ; il n'a donc récupéré que trois polices de l'outil de mise à jour.

## Correction

Le workflow `.github/workflows/stage-pokemon-royal-interface.yml` extrait maintenant `Game.rgssad` avec RPG Maker Decrypter (uuksu/RPGMakerDecrypter, version 3.0.4, licence MIT), puis recherche les familles graphiques :
- Graphics/Pictures
- Graphics/Windowskins
- Graphics/Transitions
- Graphics/Icons
- Graphics/Animations
- Fonts

L'écran titre est exclu. Les fichiers extraits sont déposés dans un nouveau staging et copiés en miroir dans la bibliothèque avec vérification SHA-256.

## Sécurité de la migration

Cette extraction ne remplace ni ne supprime les interfaces Galar/Montmoguri ni les compléments Pokémon Z. Le remplacement ne sera fait qu'après inventaire et contrôle des ressources effectivement extraites, afin de ne pas remplacer une bibliothèque existante par un staging incomplet.

## Contrôle des évolutions

Le manifeste recense les ressources dont les noms évoquent les évolutions, les changements de forme, les Méga-Évolutions ou le Dynamax. Ce repérage par nom ne suffit pas à certifier une animation : les spritesheets et ressources de données devront être examinés séparément.

## État au 23 décembre 2026 — blocage de la source

- Le téléchargement initial du ZIP v0.1.14 a réussi (814,1 Mio) et l'archive interne `Game.rgssad` a été isolée (504 201 369 octets).
- Le workflow a été corrigé pour employer l'option CLI `--reconstruct-project` et ne plus précréer le dossier de sortie.
- Lors de la dernière relance, l'ancienne URL MediaFire directe a renvoyé une page HTML de 33 202 octets au lieu du ZIP : lien direct expiré/invalide.
- Le workflow est désormais manuel et exige une URL MediaFire de page de téléchargement encore valide ou une URL directe vers le ZIP.
- Aucun remplacement des interfaces actives n'a été effectué. Les trois polices de l'ancien staging restent identifiées comme ressources de l'outil de mise à jour, pas comme interface graphique du jeu.


## Analyse du dernier échec et correction du 23 décembre 2026

Le run `51429783793` confirme que les étapes de téléchargement/vérification du ZIP et de déchiffrement de `Game.rgssad` ont réussi. L'échec se situe dans l'étape de catalogage, avant le commit des ressources.

La cause bloquante dans le workflow était le garde-fou qui refuse d'écrire si `assets/ui/pokemon-royal/extracted-staging/` ou son miroir de bibliothèque existe déjà. Ces deux dossiers existent volontairement : ils contiennent le premier lot d'interface déjà audité. Le workflow ne pouvait donc jamais y déposer une seconde extraction sans risquer de les écraser.

Correction appliquée : la nouvelle extraction RGSSAD utilisera deux emplacements distincts, sans toucher au premier staging :

- `assets/ui/pokemon-royal/extracted-staging-rgssad/`
- `bibliotheque/03_INTERFACE/fichiers/pokemon-royal/extracted-staging-rgssad/`

Le garde-fou reste actif sur ces nouveaux chemins : si une extraction RGSSAD existe déjà, le workflow s'arrête plutôt que de l'écraser. Les deux anciens dossiers et leurs empreintes restent inchangés.

**État :** correction du chemin de sortie enregistrée dans le workflow. Le téléchargement et le déchiffrement avaient déjà fonctionné lors du run précédent ; il reste à relancer le workflow avec une URL d'archive Royal v0.1.14 encore valide pour produire le staging complet contenant les scripts/données reconstitués. Aucun nouveau fichier extrait n'est encore confirmé.


### Sécurisation complémentaire du déclenchement

Le workflow est maintenant déclenché uniquement à la demande (`workflow_dispatch`). Le déclenchement automatique lors d'une modification du fichier workflow a été retiré : il relançait inutilement le téléchargement avec l'ancienne URL MediaFire connue comme invalide. Le champ `source_url` est désormais obligatoire et aucune URL expirée n'est utilisée par défaut.

La prochaine exécution doit donc être lancée manuellement avec une nouvelle URL officielle valide. Elle écrira dans le nouveau staging `extracted-staging-rgssad`, sans toucher aux 1 173 ressources déjà présentes dans l'ancien staging.


## Extraction RGSSAD réussie — 23 décembre 2026, 23 h

Le workflow `51455490174` s'est terminé avec `completed / success`.

- Archive ZIP vérifiée : SHA-256 `451817369816245566e28c84ad078ca8781a863e2711048f49583c56fbd3ba62`.
- Déchiffrement de `Game.rgssad` et reconstruction du projet : étape réussie.
- Extraction et catalogage : étape réussie.
- Commit du staging : étape réussie.
- 1 173 fichiers d'interface catalogués et copiés en miroir.
- Les deux emplacements possèdent les mêmes SHA de dossiers pour `Fonts` et `Graphics`, ce qui confirme le miroir Git.

Répartition extraite :
| Famille | Fichiers |
|---|---:|
| Graphics/Animations | 712 |
| Graphics/Transitions | 189 |
| Graphics/Pictures | 128 |
| Graphics/Windowskins | 111 |
| Graphics/Icons | 16 |
| Fonts | 17 |
| **Total** | **1 173** |

Le manifeste contient 10 correspondances de noms liées aux évolutions/formes. Il indique deux sources de polices : le dossier `Fonts` du projet et les polices embarquées dans `Data/Ruby Library 3.3.0/rdoc/generator/template/darkfish/fonts`. Il faudra donc distinguer les polices du jeu de celles de la documentation Ruby avant de choisir une police pour l'interface.

### Chemins confirmés

- Staging : `assets/ui/pokemon-royal/extracted-staging-rgssad/`
- Miroir bibliothèque : `bibliotheque/03_INTERFACE/fichiers/pokemon-royal/extracted-staging-rgssad/`
- Manifeste : `assets/ui/pokemon-royal/extracted-staging-rgssad/POKEMON_ROYAL_INTERFACE_MANIFEST.json`

### Limite à conserver dans le suivi

Le workflow a reconstruit le projet dans son espace temporaire, mais ne copie dans le dépôt que les familles d'interface énumérées ci-dessus. Les scripts Ruby et les données du jeu ne sont pas publiés dans le staging. L'analyse des appels réels aux animations reste donc à faire à partir d'une extraction temporaire contrôlée, sans redistribuer le code source Royal. Aucun atlas Phaser ni remplacement de l'interface active n'a été généré.


### Réconciliation avec l'ancien miroir de bibliothèque

Une comparaison des arbres Git a montré que les différences entre l'ancien miroir `extracted-staging` et son staging source ne sont pas des corruptions de fichiers : l'ancien miroir applique volontairement les exclusions documentées.

Écarts constatés dans les dossiers directs :
- Animations : 8 fichiers de bases de terrain (Electric, Grassy, Misty, Psychic — bases joueur et adversaire) exclus de l'ancien miroir.
- Transitions : 24 fichiers de présentation/combat exclus de l'ancien miroir.
- Pictures : `Titulo.PNG` et `InicioVideo.PNG` exclus de l'ancien miroir et conservés dans l'archive dédiée aux écrans titre.

Cela correspond aux 32 ressources de combat et aux 2 ressources titre précédemment archivées. Les SHA des fichiers communs sont identiques. Les différences de SHA des dossiers parents sont donc attendues et reflètent ces exclusions, pas des modifications binaires.

**Point de vigilance corrigé dans le suivi :** le nouveau staging RGSSAD est une copie d'extraction brute, pas une bibliothèque UI prête à l'emploi. Il contient les 8 bases de terrain, les ressources de transition exclues et les deux images titre. Le test du workflow qui devait exclure les titres ne reconnaît pas encore les noms espagnols `Titulo.PNG` et `InicioVideo.PNG` ; ils restent donc présents dans cette extraction. Ils ne sont pas promus dans l'interface active. L'ancien archivage demeure la référence pour ces exclusions. Ne pas recopier le nouveau staging brut dans les ressources UI actives.


## Préparation de l'analyse des scripts consommateurs — 23 décembre 2026

Un analyseur de références a été ajouté à `scripts/interface/analyze_pokemon_royal_animation_references.py`.

### Fonctionnement

- Il lit les fichiers texte/scripts présents dans le projet déchiffré et les scripts extraits temporairement de `Data/Scripts.rxdata`, si ce conteneur est présent.
- Il rapproche les noms des 712 fichiers de `Graphics/Animations` des références textuelles trouvées dans les scripts.
- Il relève également des noms d'API d'animation possibles (heuristique), les fichiers source, les numéros de ligne et une empreinte SHA-256 de la ligne, sans conserver la ligne elle-même.
- Il produit un CSV de correspondances et un résumé JSON.
- Il dresse aussi l'inventaire des noms de fichiers de `Data/`, sans copier leur contenu.
- Aucun script, code source, donnée de sauvegarde ou fichier de jeu Royal n'est ajouté au dépôt. Seuls les rapports de métadonnées sont téléversés comme artefact GitHub Actions avec une rétention de 30 jours.

### Nouveau mode du workflow

Le workflow `.github/workflows/stage-pokemon-royal-interface.yml` possède désormais l'entrée booléenne `analysis_only`.

- `false` : comportement historique, analyse puis staging des ressources si les emplacements sont libres.
- `true` : téléchargement/déchiffrement et génération de l'artefact d'analyse uniquement ; les étapes de staging et de commit sont ignorées. Ce mode évite toute collision avec les dossiers déjà extraits.

Artefact attendu : `pokemon-royal-animation-reference-analysis`.

### Limites d'interprétation

Une référence de nom trouvée dans un script n'établit pas à elle seule que l'animation est jouée dans tous les cas. Les correspondances sont à examiner avec les numéros de ligne et les candidats d'API, puis à relier aux événements et aux données de combat. Les appels construits dynamiquement, les identifiants numériques et les animations référencées par index peuvent ne pas être repérés par la recherche de noms. L'analyseur ne prétend donc pas fournir une couverture complète du runtime.

### État

Le script et le mode d'analyse seule sont enregistrés dans GitHub. Le dépôt ne propose pas d'action connectée permettant de déclencher directement un nouveau `workflow_dispatch` depuis cette session. Pour produire l'artefact, il reste à lancer manuellement **Stage Pokemon Royal interface resources**, renseigner l'URL ZIP/page source valide, puis activer `analysis_only`. Le run ne touchera alors pas aux deux stagings déjà présents.


### Garde-fou de désérialisation

## Correction du lecteur de Scripts.rxdata — 24 décembre 2026

Le run `51460892655` a bien téléchargé et déchiffré le projet, mais l'analyse n'a extrait aucun script : le code appelait `Marshal.load` avec les options `permitted_classes` et `permitted_symbols`, qui ne sont pas prises en charge par Ruby `Marshal.load`. L'erreur `ArgumentError` venait de cette incompatibilité, pas d'une archive corrompue.

Le correctif remplace cette désérialisation par `scripts/interface/extract_pokemon_royal_scripts_rxdata.py`, un lecteur Python restreint du format Marshal :
- il ne lance pas Ruby pour désérialiser, n'instancie aucune classe Ruby et n'exécute aucun hook sérialisé ;
- il accepte uniquement les types primitifs/structures attendus (tableaux, chaînes, entiers, symboles, références, valeurs nulles/booléennes, tables de hachage et grands entiers) ;
- tout type Marshal non pris en charge provoque un arrêt explicite (« fail closed »), sans tentative de chargement permissif ;
- les scripts décompressés restent dans `/tmp`, utilisés uniquement pour l'analyse de références ; aucun code Royal n'est publié.

Le workflow contient maintenant un test de non-régression : il fabrique un petit `Scripts.rxdata` synthétique avec Ruby `Marshal.dump`, puis vérifie que le lecteur restreint extrait deux entrées. Le vrai fichier Royal est ensuite traité par le même lecteur. Le mode `analysis_only=true` continue d'empêcher toute modification des deux dossiers de staging.

**Commit du lecteur :** `0b3f019c4de0c02b9d3755e5f124f8a6d8951a90`.  
**Commit du workflow corrigé :** `16de48b2762d40c65d89bccf5437f2011b6af2a9`.

Le test automatisé du workflow et l'analyse de l'archive réelle restent à exécuter sur GitHub Actions. Tant que ce nouveau run n'a pas confirmé un nombre d'entrées extraites supérieur à zéro, les appels d'animations et leur compatibilité runtime restent non établis.


## Résultat du run 15 et correction du filtrage — 24 décembre 2026

Le run GitHub Actions `51462849635` s'est terminé avec `completed / success`. Il confirme :
- déchiffrement RGSSAD réussi ;
- test du lecteur Marshal restreint réussi, y compris une chaîne compressée de longueur supérieure à 127 octets ;
- extraction réelle de `Data/Scripts.rxdata` : **574 entrées extraites, aucune erreur** ;
- mode `analysis_only` respecté : les étapes d'extraction/copie et de commit du staging ont été ignorées.

Cependant, le rapport a révélé un défaut indépendant dans l'analyseur : `text_source_files_scanned = 0`, `reference_rows = 0`. La cause a été identifiée dans le filtre des dossiers exclus : il examinait les composants du chemin absolu du runner. Comme tous les fichiers se trouvent sous `/tmp/`, le composant `tmp` provoquait l'exclusion de toutes les sources, y compris les 574 scripts extraits.

### Correctif enregistré

- Commit analyseur : `af5089ada18a699e38e3919b9d926e5d764c28bb`.
- Commit workflow : `916bf9d3afe9451223a826b0cef7b3187e6140c5`.
- Le filtre examine désormais les composants relatifs à chaque racine analysée, et non le chemin absolu du runner.
- Un test de non-régression a été ajouté au workflow : il crée une animation fictive et un script externe sous `/tmp/`, puis vérifie qu'une source est analysée et que la référence est trouvée.

**État actuel :** le lecteur Marshal est validé sur le vrai fichier Royal et 574 entrées sont extraites temporairement. En revanche, aucune référence réelle parmi les 712 animations n'est encore validée : il faut relancer manuellement le workflow sur le dernier commit, avec `analysis_only = true`, puis vérifier le test du chemin temporaire, le nombre de scripts analysés et les correspondances obtenues. Aucun code source Royal n'est publié et aucun staging existant n'est modifié.
