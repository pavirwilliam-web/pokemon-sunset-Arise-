# Matrice de correspondance B1–B8 ↔ Pokémon Showdown

**Date :** 21 décembre 2026  
**Statut :** analyse documentaire statique et recommandation d'adaptation. Aucune intégration, exécution de combat, comparaison par tests, modification du moteur ou POC n'a été effectuée.  
**Référence Showdown étudiée :** snapshot `fffbaec21d70695badea6bdf6b6c2d2747c56954`.  
**Référence de règles Sunset Arise :** documents `docs/battle/`, décisions du propriétaire et spécifications B1–B8.

## 1. Conclusion générale

Pokémon Showdown est un **candidat sérieux pour fournir une partie du noyau de simulation de combat**, mais il ne constitue pas un moteur d'aventure prêt à l'emploi.

Il couvre de manière substantielle les mécaniques tactiques ordinaires : résolution des attaques, dégâts, types, capacités, objets tenus, statuts, météo, terrains, changements et déroulement des tours. Toutefois, plusieurs règles Sunset Arise sont des règles d'aventure ou des extensions personnalisées : progression et récompenses, sac consommant l'action, capture directe sur la carte, Dominants, niveaux adaptatifs, IA inspirée de Run & Bun, sauvegarde de la rencontre, et séparation entre état du combat et état de campagne.

**Verdict global : couverture partielle, avec adaptation métier importante obligatoire.** Le snapshot de Showdown ne doit pas être considéré comme un moteur déjà compatible avec B1–B8.

## 2. Légende de la matrice

- **Couverture native probable** : le simulateur possède déjà le système générique dans son propre environnement ; il faut encore vérifier la version et les règles exactes.
- **Partielle / adaptation** : une partie des règles ou des données existe, mais la règle Sunset Arise demande configuration, orchestration ou code spécifique.
- **À construire hors simulateur** : fonctionnalité d'aventure, de progression, de persistance ou d'interface qui n'est pas le rôle de Showdown.
- **Bloquée par contenu** : dépend du scénario, du Pokédex régional ou de paramètres non encore fournis.
- **Non validée pratiquement** : aucun test d'intégration ou de comportement Sunset Arise n'a été exécuté.

Ces statuts sont des conclusions documentaires, pas des résultats d'essais.

## 3. Correspondance synthétique B1–B8

| Dossier | Règle ou système Sunset Arise | Couverture Showdown estimée | Travail spécifique requis | Verdict documentaire |
|---|---|---|---|---|
| **B1** | Formats simples/doubles, rencontres et équipes | Le simulateur gère plusieurs formats de combat et des positions multiples ; les formats compétitifs ne sont pas les règles d'aventure du projet | Définir les formats autorisés par rencontre ; simple par défaut, double explicite ; équipes et ordre ; niveaux réels ; Primas l'Arena : six Pokémon, exception 3 contre 3 et niveaux des cinq premiers à min(100, N + 2), dernier à min(100, N + 3) ; Dominants : min(100, N + 10 + rang) | **Partielle / adaptation** |
| **B2** | Déclenchement, déroulement, fuite, transition et état de rencontre | Le cœur de tour, actions, changements, K.-O. et fin de combat est bien représenté | Construire déclenchement depuis la carte, annulation/priorité d'événements, transition exploration/combat, règles de fuite, reprise de campagne et sauvegarde de l'état d'aventure | **Partielle / adaptation** |
| **B3** | Sac et objets utilisables en combat | Showdown gère surtout les objets tenus et les actions de combat ; son protocole de choix ne remplace pas le sac d'aventure | Ajouter le catalogue du sac, disponibilité/inventaire, consommation de l'action du Pokémon actif, règles de soin/capture/fuite et restrictions des rencontres | **À construire hors simulateur** |
| **B4** | EXP, EV, récompenses, progression du joueur et Multi Exp personnalisé | Les calculs de combat et les données de Pokémon sont présents ; l'économie de progression d'une aventure n'est pas fournie comme système complet | Implémenter attribution après chaque K.-O., règles Gen5 retenues, Multi Exp (100 % participants + enveloppe 60 % réservistes selon spécification), EV, monnaies/récompenses et progression du protagoniste | **À construire hors simulateur** |
| **B5** | IA des adversaires, tactiques avancées | Showdown possède des composants d'IA de combat, mais cela ne prouve pas l'équivalence avec Run & Bun ni l'IA d'aventure attendue | Étudier les algorithmes utiles, construire les profils de dresseurs, connaissances autorisées de l'équipe, règles d'objets et de changement ; éviter avantages artificiels ; tests comparatifs de niveau | **Partielle / adaptation majeure** |
| **B6** | Capture en combat et capture directe hors combat | Les données de Poké Balls et espèces existent ; la capture d'aventure n'est pas le cœur du simulateur compétitif | Implémenter le calcul Gen V sans capture critique, règles de cibles interdites, inventaire Balls et capture directe sur carte avec formule propre, parfum et comportements associés | **À construire hors simulateur** |
| **B7** | Paramètres de combat liés au scénario | Showdown peut recevoir des données d'équipe, de format et d'état initial, mais ne sait pas définir le contenu narratif du projet | Attendre le scénario ; produire ensuite les données de rencontre (dresseurs, équipes, niveaux, scripts, événements, restrictions et récompenses) sans inventer de contenu | **Bloquée par scénario** |
| **B8** | Méga-Évolution, Primo-Résurgence, changements de forme et exclusions | Les mécaniques historiques et changements de forme existent dans différentes générations/règles de Showdown ; leur disponibilité dans un format Gen9 personnalisé n'est pas automatiquement garantie | Adapter et vérifier les règles Sunset Arise : une Méga par dresseur, Primo indépendante, formes Z-A si retenues, ordre d'événements, objets protégés, animations ; supprimer toute option Téracristal | **Partielle / adaptation majeure** |

## 4. Analyse détaillée

### B1 — Formats et rencontres

**Règles de référence à traduire précisément**
- Simple par défaut ; double uniquement si la rencontre le déclare.
- Les champions des Primas l'Arena ont six Pokémon ; les cinq premiers sont au niveau `min(100, N + 2)` et le sixième à `min(100, N + 3)`, avec `N` égal au niveau maximal de l'équipe du joueur au début du combat.
- Les Dominants suivent `min(100, N + 10 + rang du dominant)` ; le rang est une donnée de progression et non une valeur à inventer dans le simulateur.
- La sélection 3 contre 3 des Primas l'Arena doit être gérée comme une règle de rencontre spécifique, pas supposée être un format compétitif natif.

**Ce que Showdown peut apporter**
- représentation d'un combat simple et d'un combat double ;
- positions, cibles, changements, équipes et actions simultanées ;
- paramètres de format et restrictions propres au format.

**Ce qui n'est pas acquis**
- le comportement d'aventure par défaut de Sunset Arise ;
- le calcul adaptatif des niveaux des Primas l'Arena et des dominants ;
- l'exception 3 contre 3 où le joueur apporte six Pokémon mais trois sont sélectionnés aléatoirement ;
- les rencontres et exceptions pilotées par le scénario.

**À adapter :** un adaptateur de rencontre doit traduire les données de rencontre en format et état initial du simulateur. Il doit aussi calculer les niveaux adaptatifs exacts (avec plafond 100), appliquer la règle de sélection 3 contre 3, conserver le format réellement autorisé et refuser les options compétitives non prévues. Showdown ne doit pas être supposé responsable de ces règles de progression.

### B2 — Déroulement du combat et état de l'aventure

**Ce que Showdown peut apporter**
- file d'actions, ordre des tours, priorité, résolution des effets ;
- changements volontaires/forcés, entrée, pièges, K.-O. et états de fin ;
- événements de combat et état interne nécessaires à la simulation.

**À construire hors simulateur**
- déclenchement d'un combat à partir d'un contact sur la carte, d'un champ de vision de dresseur ou d'une interaction avec un dominant ;
- gestion de l'événement prioritaire qui annule une rencontre en préparation ;
- transition visuelle entre exploration et combat ;
- règles de fuite particulières (interdite contre dresseurs, Dominants, boss et gardiens de temple) ;
- retour vers l'exploration et mise à jour atomique de la campagne ;
- persistance/reprise de la rencontre dans le cycle de sauvegarde du jeu.

Le simulateur peut être responsable de l'état tactique du combat ; le jeu reste responsable de la rencontre et de la campagne. Le déclenchement d'un Dominant exige l'interaction directe prévue par B2. Les règles spécifiques des Dominants (Poké Balls interdites, fuite interdite, absence d'objets de soin, immunités aux statuts majeurs et déclenchement d'un boost à 50 % de PV) doivent être appliquées par une couche de rencontre/adaptation et vérifiées contre la spécification dédiée ; elles ne découlent pas du simple format Showdown.

### B3 — Sac et objets de combat

Le catalogue Showdown de 249 objets contient les données utiles aux objets de combat, mais son audit précise que les hooks sérialisés ne contiennent pas les fonctions exécutables. Les objets tenus et leur cycle d'activation sont documentés en profondeur ; cela ne crée pas le système d'inventaire du joueur.

La règle Sunset Arise selon laquelle l'utilisation d'un objet du sac consomme l'action du Pokémon actif doit être portée par l'orchestrateur d'aventure ou par une extension contrôlée du protocole de choix. Il faut éviter de la confondre avec l'activation automatique d'un objet tenu.

### B4 — Récompenses et progression

Le simulateur fournit des données et une résolution de combat, pas le système complet de progression de Sunset Arise.

À implémenter autour du simulateur :
- attribution d'EXP après chaque K.-O. selon B4 ;
- règles de participation, Pokémon K.-O. et changements de niveau successifs ;
- Multi Exp activable dans le sac, avec les parts personnalisées ;
- EV uniquement selon la règle de participation approuvée ;
- récompenses monétaires, progression du protagoniste, récompenses de rencontre et règles spécifiques aux Dominants.

Les calculs doivent être réalisés à partir d'un résultat de combat fiable et finalisé, et non à partir d'une notification déclarée par le client.

### B5 — IA des adversaires

La présence d'un composant d'IA dans Showdown ne permet pas de conclure que les profils tactiques correspondent à l'objectif Run & Bun.

À comparer dans une étude dédiée :
- qualité des choix d'attaques et de cibles ;
- choix de remplacement et anticipation des menaces ;
- utilisation des capacités, objets et interactions complexes ;
- capacité à exploiter les informations d'équipe explicitement autorisées ;
- niveau de difficulté configurable par dresseur ;
- coût de calcul et latence ;
- comportement reproductible et absence d'information interdite.

**Recommandation :** conserver une interface d'IA indépendante du simulateur. Le moteur de combat doit exposer un état d'observation contrôlé et recevoir une action légale ; le profil d'IA ne doit pas modifier les règles de combat ni disposer d'informations non autorisées. Les tactiques Run & Bun doivent être étudiées et spécifiées séparément avant toute prétention de parité.

### B6 — Capture

Deux systèmes distincts doivent être conservés :
1. capture pendant le combat, avec la formule Gen V documentée dans B6, sans capture critique ;
2. capture directe hors combat, mécanique propre à Sunset Arise, calculée à partir de la difficulté/taux de capture de l'espèce, du niveau, de la Ball et du bonus temporaire de Parfum (durée en pas). Les coefficients/formules numériques de capture directe restent à définir.

Le simulateur et sa base peuvent fournir des données de Pokémon, de Poké Balls et de taux de capture, mais ne remplacent pas le système de capture directe, les contrôles de rencontre, les restrictions de cible et l'intégration au sac et à la sauvegarde.

**Point d'attention :** la formule de capture en combat choisie par Sunset Arise est une référence Gen V, alors que le profil principal des mécaniques tactiques est Gen9. Il faut donc isoler explicitement le calcul de capture au lieu de laisser une formule de capture Gen9 du simulateur s'appliquer implicitement.

### B7 — Paramètres dépendant du scénario

Ce dossier ne peut pas être entièrement fermé tant que le scénario et les paramètres de contenu correspondants ne sont pas fournis. Showdown n'est pas une source de vérité pour :
- identité des dresseurs et boss ;
- composition de leurs équipes ;
- niveaux fixes et exceptions ;
- événements, scripts et restrictions ;
- espèces/formes disponibles dans les rencontres ;
- récompenses propres à une rencontre.

**Décision :** B7 reste bloqué par le contenu du propriétaire. Aucun contenu fictif ne doit être créé pour remplir la matrice.

### B8 — Transformations et formes

Les sources Showdown contiennent des mécaniques de formes et des implémentations liées à plusieurs générations. Cela ne garantit pas que toutes les transformations voulues sont actives dans le format Gen9 utilisé.

L'adaptateur devra vérifier :
- Méga-Évolution limitée à une utilisation par dresseur et par combat ;
- compatibilité des espèces, formes et Méga-Gemmes ;
- exception de Rayquaza avec Draco-Ascension ;
- Primo-Résurgence automatique à l'entrée pour Kyogre/Groudon avec orbe correspondant ;
- indépendance du compteur de Méga-Évolution ;
- coexistence des météos primordiales et Souffle Delta ;
- persistance de forme après retrait, K.-O. et réanimation selon la spécification ;
- règles spécifiques des formes Méga Z, sans importer automatiquement la jauge/durée de Legends: Z-A ;
- absence de Téracristallisation dans l'interface, les formats, les données de rencontre et les actions autorisées.

Le traitement des animations, effets visuels et sprites est du ressort du client GDevelop et de son pipeline d'assets, pas du simulateur de règles.

## 5. Couverture transversale du noyau de combat

| Système | État documentaire de Showdown | Réserve pour Sunset Arise |
|---|---|---|
| Types et efficacité | Couverture des relations de type présente dans les données et le moteur | Exclure les effets Téracristal/Stellaire non applicables ; vérifier toutes les exceptions retenues |
| Attaques et ciblage | 685 attaques dans la base ; résolution et modes de cible documentés | Hooks non sérialisés ; comportements particuliers à adapter ; vérifier chaque attaque retenue |
| Capacités | 310 capacités dans la base ; 297 entrées ont au moins un hook déclaré | Les hooks ne sont pas des fonctions dans le JSON ; 13 capacités sans hook déclaré nécessitent lecture du code ; toutes les interactions ne sont pas prouvées |
| Objets | 249 objets ; 162 entrées avec hook sérialisé | 87 sans hook sérialisé ; inventaire du joueur et effets aventure à part |
| Conditions et statuts | 35 conditions recensées, 33 à examiner avant usage | N'activer que les conditions explicitement retenues ; Dynamax et grêle sont exclus de la référence documentée |
| Météo et terrains | Systèmes et événements documentés | Effets primordiaux, durées et règles d'aventure doivent correspondre aux spécifications du projet |
| Calcul des dégâts | Pipeline complexe documenté | Les arrondis et modificateurs doivent être vérifiés par cas de référence ; aucun test Sunset Arise n'a été exécuté |
| Changement et K.-O. | Chemins de changement et remplacement documentés | Formats d'aventure et règles personnalisées à configurer |
| Base statique | 911 Pokémon/formes, 685 attaques, 310 capacités, 249 objets | Une base JSON n'exécute pas les callbacks ; la couverture du catalogue ne prouve pas la couverture de comportement |
| Événements/tours | Architecture événementielle et ordre de résolution documentés | Correspondance exacte à tester ; adapter la sortie de protocole au client et aux sauvegardes |

## 6. Contraintes d'intégration déjà identifiées

### 6.1 Exécution séparée de Nakama

Le runtime JavaScript/TypeScript intégré à Nakama repose sur Goja et n'offre pas l'environnement Node.js requis par Pokémon Showdown. Il ne faut donc pas planifier un import direct de Showdown dans le runtime Nakama.

La piste cohérente avec l'architecture provisoire est :
- Nakama pour comptes, profils, sauvegardes, matchmaking/présence et orchestration des services ;
- un service de combat Node.js séparé pour exécuter le simulateur ;
- une API interne authentifiée et bornée entre Nakama et le service de combat ;
- un adaptateur de combat qui convertit les règles/états Sunset Arise vers le protocole du simulateur et filtre les résultats retournés.

Cette piste reste une hypothèse d'architecture à examiner, pas une intégration validée.

### 6.2 Frontière des responsabilités

Showdown ne doit pas devenir propriétaire de :
- la progression de campagne ;
- les inventaires persistants et monnaies ;
- les échanges de Pokémon ;
- la sauvegarde globale ;
- les rencontres et scripts de scénario ;
- la présence parallèle ;
- les données privées d'un joueur.

Il doit être limité à la simulation tactique de la rencontre, selon les règles et données explicitement autorisées.

### 6.3 Licences et données

Le snapshot de code Showdown indiqué dans le dépôt est distribué sous licence MIT ; les notices et attributions requises doivent être conservées pour les portions réutilisées. Cette licence ne confère pas de droits sur les marques Pokémon, les personnages, les sprites officiels ni les illustrations de tiers. Les données, assets et autres sources doivent faire l'objet de vérifications distinctes.

## 7. Risques prioritaires avant tout POC

1. **Risque de dérive de génération :** les mécaniques tactiques Gen9, la capture Gen5 et les transformations historiques/Z-A ne forment pas un seul format Showdown standard. Le profil Sunset Arise doit expliciter les règles hybrides.
2. **Risque hooks/données :** les noms de hooks dans le JSON ne contiennent pas leur code. Utiliser le JSON seul ne produit pas le comportement.
3. **Risque de périmètre :** les règles d'aventure B1–B8 ne sont pas couvertes par un simulateur compétitif.
4. **Risque d'autorité :** le client ne doit pas pouvoir imposer les résultats, les récompenses ou les changements persistants.
5. **Risque IA :** une IA intégrée ne prouve pas le niveau tactique Run & Bun.
6. **Risque d'exécution :** Showdown Node.js doit être isolé de Nakama Goja et sécurisé.
7. **Risque de maintenance/licence :** figer la révision, conserver les notices, surveiller les dépendances et séparer les données de jeu des assets tiers.

## 8. Étapes recommandées pour une validation future

Ces étapes ne sont pas autorisées par le présent document. Elles indiquent uniquement l'ordre logique à proposer si le propriétaire décide d'ouvrir les POC :

1. **Conformité de format :** créer une table de règles explicite du profil Sunset Arise et identifier les règles Showdown à désactiver ou remplacer.
2. **Cas unitaires de référence :** comparer quelques combats simples/doubles, dégâts, statuts, capacités et objets aux résultats attendus documentés.
3. **Cas personnalisés :** tester l'action du sac, capture Gen V, Dominants, Prima l'Arena, Méga et Primo.
4. **Adaptateur isolé :** vérifier le cycle requête/réponse, l'état de combat, les erreurs, les limites et la reproductibilité.
5. **Service Node séparé :** seulement après approbation, examiner l'exécution isolée et l'authentification interservices.
6. **IA et performance :** évaluer séparément la qualité tactique, le coût et la latence.

Chaque étape nécessite un GO distinct si elle constitue un POC ou une modification technique.

## 9. Décisions et dépendances restant ouvertes

- Les règles de scénario B7 attendent le contenu fourni par le propriétaire.
- Le Pokédex régional et la disponibilité des formes/orbes attendent le fichier de contenu.
- Les cinq profils Méga Z-A dont les talents restent non confirmés dans les audits précédents ne doivent pas être complétés par supposition.
- Les seuils d'équivalence de combat et la liste de tests de référence doivent être approuvés.
- Le choix final entre réutilisation directe de Showdown, adaptation ciblée ou moteur indépendant dépend des résultats des essais autorisés.
- La licence MIT du code ne règle pas les droits des marques, personnages, données et assets tiers.

## 10. Conclusion

Showdown est un **candidat de moteur de simulation tactique**, pas un moteur complet de combat d'aventure Sunset Arise. Son noyau peut potentiellement éviter de réécrire une grande quantité de logique Pokémon, mais B1–B8 exigent une couche métier importante et une vérification précise des différences de génération.

La recommandation est de conserver provisoirement le simulateur derrière une interface/adaptateur indépendant, sans le considérer comme définitivement sélectionné ni compatible. B7 reste dépendant du scénario ; B8 reste soumis aux vérifications de formes et de contenu. Aucun POC, test ou intégration n'a été réalisé ou autorisé par cette matrice.


## 11. Contrôle de cohérence B1–B8 effectué le 21 décembre 2026

La matrice a été relue contre les spécifications B1 à B6 et les documents de Méga-Évolution / Primo-Résurgence disponibles dans `docs/battle/`. Corrections de précision intégrées : niveaux adaptatifs exacts des Primas l'Arena et des Dominants ; séparation entre capture Gen V en combat et capture directe hors combat ; dépendance aux paramètres encore ouverts pour cette dernière ; rappel que les restrictions de Dominants relèvent de règles de rencontre personnalisées. B7 reste bloqué par les fichiers de scénario du propriétaire. Les règles B8 restent à valider au niveau du comportement réel du format personnalisé, même si les mécaniques sont documentées.

**Limite de cette relecture :** contrôle documentaire des spécifications et de la matrice uniquement. Elle ne remplace ni lecture exhaustive de chaque hook de Showdown, ni comparaison de cas de référence, ni POC. Aucun test, exécution ou intégration n'a été effectué.
