# Audit de complétude — mécaniques générales, contenu et préparation technique

Date : 21 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : audit documentaire de préparation ; aucun moteur choisi, aucun développement autorisé ou effectué.

## 1. Objet

Cet audit consolide les lacunes restantes après la publication de la spécification fonctionnelle d'exploration et des systèmes hors combat. Il distingue :
- les règles de conception désormais documentées ;
- les contenus qui dépendent du scénario et du Pokédex régional du propriétaire ;
- les vérifications de ressources et de provenance ;
- les décisions et validations qui ne peuvent intervenir qu'après le choix du moteur.

Il ne crée aucun contenu scénaristique et ne vaut pas autorisation de développement.

## 2. Corpus contrôlé

Documents de référence relus le 21 décembre 2026 :
- `docs/GLOBAL_INVENTORY_AND_ROADMAP.md`
- `docs/CHARTER.md`
- `docs/GENERAL_ASSETS_AUDIT.md`
- `docs/battle/GEN9_BATTLE_DOCUMENTATION_COMPLETENESS_AUDIT.md`
- `docs/EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md`

Les spécifications B1 à B8 et les catalogues spécialisés restent les références détaillées de combat, de capture, de progression, de Méga-Évolution et de Primo-Réversion.

## 3. État des mécaniques générales hors combat

| Domaine | État documentaire | Réserve restante |
|---|---|---|
| Exploration et collisions | Principes fonctionnels documentés, référence Noir 2 / Blanc 2 | Contrôles, dimensions, format des cartes et collisions exactes dépendants du moteur |
| Portes et transitions | Règle fonctionnelle documentée | Lieux, connexions et points d'arrivée dépendants du scénario/cartographie |
| Objets cachés et interactions décor | Principe documenté | Emplacements, conditions et récompenses dépendants du contenu |
| Jour/nuit | Temps fondé sur le temps écoulé en jeu, documenté | Durée et granularité à définir techniquement |
| Météo du monde | Six conditions de départ et distribution par zone avec changements régionaux documentées | Fréquences, durées, paramètres par zone et effets précis à définir |
| Pokémon visibles | Cinq familles de comportements retenues et documentées | Attribution des comportements par espèce et contexte à dériver du Pokédex et du contenu |
| Apparitions massives | Système existant conservé comme événements environnementaux | Espèces, lieux et éligibilité dépendent des données régionales/scénario ; règles générales restent dans B2 |
| Interactions hors combat | Principes documentés selon la génération V | Liste définitive des objets, capacités de terrain et obstacles à établir |
| Économie | Poképièces uniques, marché central par ville, marchand bazar séparé, circuit Mew Caf documentés | Catalogue, prix, stocks, tirages aléatoires et disponibilité à établir |
| Quêtes | Journal, suivi, liberté de réalisation, validation selon la quête et récompense documentés | Toutes les quêtes concrètes et leurs conditions dépendent du scénario |
| Déplacements régionaux | Vélo extérieur, vol via le Baron vers villes/villages visités, nage débloquée pendant l'aventure documentés | Conditions détaillées de nage, interface et paramètres du vol à préciser |

**Conclusion :** les principes généraux de conception des six familles hors combat initialement identifiées sont maintenant documentés. Il n'est pas nécessaire de rouvrir ces décisions générales sans nouvelle information du propriétaire. Les paramètres ouverts ci-dessus sont soit des données de contenu, soit des détails techniques dépendant du moteur.

## 4. Contenu dépendant du scénario et du Pokédex régional

Le scénario et le Pokédex régional préparés par le propriétaire ne sont pas encore intégrés au dépôt dans le corpus contrôlé. Leur absence du dépôt ne signifie pas qu'ils n'existent pas.

Avant de définir les données concrètes, il faudra intégrer les fichiers fournis par le propriétaire et en extraire, sans réécriture créative :
- la liste des lieux, cartes, intérieurs et connexions ;
- les personnages, PNJ, dialogues et services ;
- les quêtes, étapes, conditions, déclencheurs et récompenses ;
- les événements et changements d'état du monde ;
- les espèces, formes, rencontres, apparitions massives et conditions d'apparition ;
- les objets, boutiques, prix et récompenses propres aux lieux ;
- les obstacles, interactions et déplacements spéciaux associés aux lieux ;
- les équipes et niveaux des dresseurs, dominants, boss et autres rencontres.

Aucun de ces contenus ne doit être inventé pour combler les tableaux ou exemples de documentation.

## 5. Combat B1–B8 : état documentaire et corrections à suivre

L'audit de complétude B1–B8 conclut que les principes généraux documentables sans scénario sont largement spécifiés. Les lacunes restantes relèvent principalement des données de contenu, de la calibration et de la validation technique.

| Bloc | État synthétique | Dépendances restantes |
|---|---|---|
| B1 | Règles générales documentées | Données des rencontres et configurations particulières |
| B2 | Flux, capture, sauvegarde et progression d'aventure documentés | Contenus scénario, certains paramètres techniques et tests |
| B3 | Règles d'utilisation des objets et familles de référence documentées | Catalogue final, prix, disponibilité et intégration |
| B4 | Récompenses, Multi Exp personnalisé et EV documentés dans la dernière version B4 | Tests de formule, arrondis, seuils et données de récompenses |
| B5 | Principes tactiques de l'IA documentés | Calibration des scores/profils et tests comparatifs |
| B6 | Formules de capture et exemples documentés | Multiplicateurs définitifs des Balls, valeurs par espèce, RNG et intégration |
| B7 | Principes de Méga-Évolution et Primo-Réversion documentés | Sélection de contenu, conditions scénaristiques, assets et tests |
| B8 | Compatibilité des transformations documentée | Validation d'implémentation et cas de test |

**Correction documentaire à prévoir :** le texte de l'audit B1–B8 comporte encore une ancienne description du Multi Exp comme objet tenu de génération V. Cette description est obsolète. La règle courante est celle de B4 : Multi Exp est un objet rare commun, activable/désactivable depuis le sac. Il faudra corriger les passages obsolètes dans l'audit de complétude afin qu'il ne contredise plus B4.

Les tests et calibrages ne doivent pas être présentés comme réalisés. Ils interviendront après architecture et autorisation de développement.

## 6. Ressources et provenance : lacunes indépendantes du scénario

### 6.1 Provenance GameDataPacks Gen 9 — priorité P0

Le dépôt contient 2 726 PNG de sprites Pokémon overworld Gen 9. La notice locale épingle le commit `1fe96a463dad95e78eabad24601d4fdac7f8de08` et indique un chemin source qui n'a pas été retrouvé dans l'arbre amont consulté à ce commit ni dans la branche vérifiée.

La source exacte du lot local doit être réconciliée avec les fichiers présents : archive d'origine, autre dépôt, autre commit, autre chemin ou autre provenance. Ne pas supprimer, déplacer, modifier ou republier de nouveau ce lot sur la base d'une hypothèse.

### 6.2 Interface Montmoguri

La sélection graphique locale couvre surtout le sac, l'équipe, le stockage et le résumé Pokémon. Elle ne constitue pas une interface complète d'aventure. Les BIN/PAL n'ont pas été décodés et leur conversion vers un moteur web n'est pas démontrée. Les crédits et notices de provenance doivent rester attachés aux ressources.

### 6.3 Sprites humains DS

Les trois collections documentées ont fait l'objet d'un inventaire technique et visuel IA2. Les autorisations de réutilisation sont rapportées oralement par le propriétaire et limitées à un jeu de fan gratuit et non lucratif ; elles ne sont pas vérifiées indépendamment. Les contrôles de transparence effective pixel par pixel et les essais d'animation/runtime restent à faire avant intégration.

### 6.4 Audio

Aucun fichier audio du jeu n'a été identifié dans l'arbre du dépôt lors de l'audit IA2. Les musiques, ambiances et effets sonores propres à Sunset Arise restent à fournir, définir ou sourcer. Cela ne bloque pas la documentation fonctionnelle actuelle.

### 6.5 Cartes et tilesets

Aucun ensemble de cartes/tilesets propres à Sunset Arise, aucun fichier Tiled `.tmx`, `.tmj`, `.tsx` et aucun graphe de région n'ont été trouvés dans l'arbre contrôlé. Les ressources de cartes devront être dérivées du scénario et produites/organisées après validation du pipeline de cartes.

## 7. Moteur, architecture et tests : dépendances ultérieures

Les points suivants ne peuvent pas être déclarés résolus par la documentation seule :
- choix et validation d'un moteur ;
- format des cartes, couches, collisions, événements et transitions ;
- gestion des variables, états, quêtes et événements persistants ;
- système de sauvegarde et récupération après fermeture du navigateur ;
- intégration des combats et des données Pokémon ;
- chargement, découpage et animation des sprites ;
- interface complète et ergonomie tactile ;
- performance et compatibilité iPhone Safari / Android ;
- import/export, versionnement et déploiement web ;
- emballage Android et éventuelle distribution Windows.

DreamMist reste un candidat à tester, pas un moteur adopté. Aucun prototype ou test d'intégration n'est autorisé par le présent audit.

## 8. Plan de clôture des lacunes

| Priorité | Action | Condition / moment |
|---|---|---|
| P0 | Réconcilier la provenance des 2 726 sprites GameDataPacks Gen 9 | Avant toute nouvelle adaptation ou redistribution du lot |
| P1 | Intégrer le scénario et le Pokédex régional fournis par le propriétaire | Quand le propriétaire les transmet ; ne pas les reconstituer |
| P1 | Dériver l'inventaire exhaustif des cartes, lieux, PNJ, quêtes, rencontres et événements | Après intégration du scénario/Pokédex |
| P1 | Corriger la mention obsolète du Multi Exp dans l'audit B1–B8 | Mise à jour documentaire sans changer la règle B4 |
| P1 | Mettre à jour l'inventaire global pour référencer la présente spécification et l'état documentaire hors combat | Consolidation documentaire |
| P2 | Compléter les mappings d'animations et les contrôles de transparence des ressources | Avant intégration des ressources concernées |
| P2 | Décoder/interpréter les BIN/PAL et vérifier les conversions possibles | Après choix du moteur/pipeline graphique |
| P2 | Compléter l'audit relationnel PokéAPI et les filtres de versions | Avant intégration runtime des données |
| P3 | Tester cartes, événements, UI, sauvegardes, performances et compatibilité mobile | Après architecture validée et autorisation explicite de prototype |
| P3 | Définir et intégrer l'audio | Quand la direction audio et le pipeline seront prêts |

## 9. Portes de validation et interdictions

- Les décisions générales d'exploration et hors combat sont documentées ; elles ne sont pas implémentées.
- Les règles B1–B8 sont des spécifications ; elles ne prouvent pas un système jouable ou testé.
- Les données concrètes restent dépendantes du scénario et du Pokédex régional.
- Le moteur n'est pas choisi.
- L'architecture n'est pas validée.
- Aucun développement, prototype, test d'intégration ou publication de jeu n'est autorisé par cet audit.
- L'ancien projet Toryguite doit rester intact.
- Toute nouvelle mission IA2 exige une autorisation et un périmètre explicites du propriétaire.

## 10. Conclusion

Les règles générales hors combat qui pouvaient être définies sans scénario ont maintenant leur spécification dédiée. Les principes généraux du combat sont déjà couverts par B1–B8, sous réserve de mettre à jour l'audit B1–B8 sur le Multi Exp obsolète.

Les principales lacunes restantes se répartissent en trois groupes : (1) contenu à extraire du scénario/Pokédex régional, (2) provenance et préparation de certaines ressources, (3) choix d'architecture et validation technique ultérieurs. La prochaine progression documentaire utile est la consolidation des index centraux et la correction des contradictions documentaires, sans démarrer le développement.


## 11. Revue de cohérence P1.03 à P1.05 — 21 décembre 2026

Cette passe confronte la spécification hors combat, les règles de déclenchement de rencontre B2 et le système de capture B6. Elle porte sur la complétude documentaire fonctionnelle, pas sur une validation du moteur.

### 11.1 P1.03 — Monde vivant et Pokémon visibles

**Couverture confirmée :**
- temps du monde fondé sur le temps écoulé en jeu, sans dépendance à l’heure réelle du téléphone ;
- cycle jour/nuit ;
- six conditions météorologiques de base, distribuées par zone, avec changements régionaux possibles ;
- cinq familles de comportements des Pokémon visibles : déplacement libre, repos/sommeil, fuite ou approche, réaction aux actions du joueur, déplacements/interactions en groupe ;
- séparation entre espèces affectées aux rencontres en hautes herbes et espèces visibles sur la carte dans une même zone ;
- règles des apparitions massives dans B2 §6 : une seule espèce par groupe, durée de sept minutes, plafond de douze individus simultanés, remplacement d'un individu capturé après quinze secondes si le groupe est sous le plafond.

**Réserves maintenues sans blocage de la règle générale :** durée/granularité du cycle jour/nuit, fréquence et durée des météos, correspondance zone-météo, attribution des comportements par espèce, lieux et espèces d'apparitions massives, probabilité et renouvellement des apparitions. Ces éléments sont des paramètres de contenu ou d'équilibrage à établir avec les données régionales/scénario ; aucune valeur ne doit être inventée.

**Conclusion P1.03 :** règles générales suffisamment décrites pour clôture documentaire. Les paramètres ci-dessus restent ouverts pour P3/contenu et la conception technique, sans rouvrir les invariants validés.

### 11.2 P1.04 — Interactions, PNJ et services du monde

**Couverture confirmée :** interaction de principe avec PNJ, objets et éléments du décor ; présence possible d'objets cachés ; prise en charge conceptuelle d'objets utilisables hors combat, d'obstacles et de capacités de terrain ; dialogues, services et conséquences issus du scénario.

**Lacunes non résolues :** aucun contrat fonctionnel commun ne définit encore la priorité d'interaction, les conditions d'activation, l'annulation, la répétition, les états préalables/postérieurs, ni la distinction entre dialogue, service et interaction d'objet. Les identités, dialogues, déclencheurs, listes d'objets, capacités de terrain et obstacles concrets dépendent du scénario et du contenu. Il ne faut pas déduire ces règles des seules références Noir 2 / Blanc 2.

**Revue complémentaire :** la spécification distingue désormais six familles (dialogue PNJ, service, objet/décor, passage, obstacle/capacité, rencontre spéciale par interaction directe) et fournit une fiche de traçabilité minimale pour les interactions concrètes. La règle B2 de démarrage d'un combat contre un dominant par interaction directe est conservée. Cette structuration ne fixe aucun comportement d'activation non approuvé.

**Décisions à obtenir :** sélection/priorité des cibles, distance/orientation, activation automatique ou explicite, répétition, annulation/interruption, persistance après transition/défaite/rechargement et hiérarchie explicite entre règle globale, règle par famille, exception scénaristique et invariant approuvé. Le brief P1.04 détaille désormais huit arbitrages A–H ; la hiérarchie candidate reste non approuvée. Les critères de préparation d'une interaction concrète sont désormais explicites : source, cible/famille, disponibilité, déclencheur, résultat, effets, état après interaction et références croisées.

**Complément de revue :** `P1_04_INTERACTION_RULES_DECISION_BRIEF.md` détaille les huit arbitrages P1-04-A à P1-04-H, les impacts des modèles possibles, la matrice de cohérence des six familles, huit cas fonctionnels d'acceptation et les critères de clôture. La spécification hors combat comporte aussi un contrat documentaire par famille (§5.2.1) et des contrôles de complétude communs (§5.2.2). Ces éléments structurent les fiches et leur vérification sans approuver de règle de gameplay.

**Conclusion P1.04 :** revue documentaire approfondie effectuée, mais sous-étape toujours ouverte. La classification et le modèle de fiche réduisent l'ambiguïté sans inventer de règle de jeu ; les arbitrages généraux et les données scénaristiques restent nécessaires.

### 11.3 P1.05 — Rencontres et capture

**Couverture confirmée :**
- rencontres en hautes herbes, contact avec Pokémon visibles, détection/poursuite par dresseur et interaction directe avec un dominant (B2 §§1.1–1.4) ;
- règles de fuite, interdictions de capture, retour à l'exploration et persistance de l'état (B2 §§3–4, 11) ;
- capture en combat sans capture critique, facteurs Gen V, ordre des arrondis, seuils de secousse et vecteurs numériques de référence (B6 §§2.1–2.3) ;
- capture directe hors combat avec formule personnalisée, classes de difficulté de départ, multiplicateurs des Balls de référence, modificateur de niveau, bonus/durée du Parfum, échec/réessai et stockage (B6 §§3–3.4) ;
- apparitions massives et leur cycle de renouvellement (B2 §6, B6 §4).

**Correction de cohérence appliquée à B2 :** B2 ne dit plus que les coefficients et formules de capture directe restent à définir ; il renvoie à B6, qui les fixe déjà. B2 renvoie également à B6 pour la formule détaillée de capture en combat. La mention laissant ouvert un éventuel dépassement du niveau 100 a été clarifiée, puisque la formule de boss applique déjà explicitement le plafond `min(100, N + 20)`.

**Réserves maintenues :** taux/difficulté `C` par espèce, catalogue final des Balls et multiplicateurs conditionnels non confirmés, espèces et lieux régionaux, données individuelles des rencontres, ainsi que validation technique de l'arithmétique et du générateur aléatoire. Ces éléments relèvent du contenu P3 ou des validations P5/P9 ; aucun test pratique n'a été réalisé.

**Conclusion P1.05 :** règles générales de rencontre et de capture suffisamment décrites pour clôture documentaire ; les données par espèce/lieu et les preuves d'exécution restent ouvertes.

### 11.4 Portée et limites

- Aucun scénario, lieu, PNJ, dialogue, espèce régionale ou équipe de dresseur n'a été inventé.
- Aucun moteur, protocole, format de données ou mécanisme technique n'a été choisi.
- Aucun code, POC, test pratique, intégration ou validation d'assets n'a été effectué.
- Les règles de P1.03 et P1.05 sont clôturées uniquement au niveau documentaire général ; P1.04 reste ouvert.


## 20. Revue fonctionnelle P1.14 — Économie, inventaire et services

**Source principale :** `EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md` §§6 et 10 ; contrôles croisés B2, B3 et B4.

### Couverture confirmée
- Poképièces comme monnaie unique ;
- marché central présent dans chaque ville, avec catégories générales d'objets de capture, de soin et d'exploration ;
- marchand bazar distinct, à stock aléatoire ;
- Mew Caf séparé du marché central ; seule la vente des six objets Pouvoir est précisément attestée dans B4 au sein du corpus contrôlé ;
- sources de Poképièces et ressources : combats de dresseurs et quêtes ; aucun gain monétaire des combats sauvages ;
- coûts de soin après défaite, avec gratuité si le solde est insuffisant ;
- B3 distingue clairement les consommables de combat des objets clés, objets de quête, objets de progression et objets utilisables hors combat.

### Lacunes constatées
- aucun catalogue de produits/prix/disponibilité/stock n'est arrêté ;
- règles d'achat, de vente, de revente, de remboursement, de limite et de réapprovisionnement non définies ;
- liste et fréquence de tirage du bazar non définies ;
- fabrication mentionnée comme catégorie de ressources, mais aucune recette, station, coût, déblocage ou règle de fabrication n'est spécifié ;
- aucun document dédié au Mew Caf n'a été retrouvé dans l'arborescence `docs/` contrôlée ; B4 indique uniquement que les six objets Pouvoir y sont vendus. Les autres services et règles restent une dépendance source/propriétaire ;
- inventaire général hors combat et règles détaillées de circulation des objets ne sont pas consolidés dans un document fonctionnel dédié.

**Complément de revue :** `P1_14_ECONOMY_AND_COMMERCE_DECISION_BRIEF.md` détaille six arbitrages A–F (source/services Mew Caf, fabrication, marché central, bazar et inventaire hors combat), une matrice de traçabilité, neuf cas fonctionnels et les critères de clôture. Les prix, catalogues et fonctions non sourcés restent ouverts ; aucune proposition n'est adoptée.

**Conclusion P1.14 :** les principes sont documentés, mais la sous-étape reste ouverte. Les catalogues, les règles commerciales, la fabrication éventuelle et la source Mew Caf doivent être complétés avant clôture. Aucun prix, article, service ou recette n'a été inventé.

## 21. Revue fonctionnelle P1.15 — Quêtes et progression de campagne

**Sources contrôlées :** spécification exploration §§7 et 10 ; B2 §§7 et 12 ; B4 §§7–10 ; modèle de sauvegarde P2 utilisé uniquement pour vérifier la frontière de persistance.

### Couverture confirmée
- une quête attribuée apparaît dans un onglet dédié et le joueur choisit quand la réaliser ;
- objectifs et conditions sont suivis ;
- la validation peut être automatique, nécessiter un retour au PNJ ou suivre une procédure propre à la quête ;
- la récompense est attribuée après la validation ;
- les quêtes peuvent donner des ressources, des Poképièces et de l'expérience au protagoniste, mais aucune expérience directe aux Pokémon ;
- les quêtes débloquées, en cours et terminées font partie de l'état de campagne conservé ;
- B4 fixe le niveau de Dresseur du protagoniste de 1 à 5 maximum et une progression d'expérience distincte de celle des Pokémon ; les seuils, récompenses et déblocages associés à ces niveaux restent à définir.

### Lacunes constatées
- pas de modèle commun des types d'objectifs, de leur suivi ou de leur agrégation ;
- pas de règles génériques pour échec, abandon, répétition, expiration, suspension ou objectifs cachés ;
- conditions de prérequis, chaînes de quêtes et quêtes simultanées non définies ;
- aucune table de niveaux/récompenses du protagoniste ;
- les services de gestion d'équipe/PC et leurs interactions avec les quêtes ne sont pas décrits de façon exhaustive ;
- contenu réel des quêtes, PNJ, dialogues, déclencheurs, récompenses et conséquences attend le scénario du propriétaire.

**Complément de revue :** `P1_15_QUEST_LIFECYCLE_DECISION_BRIEF.md` décompose les lacunes en sept arbitrages A–G (cycle de vie, agrégation des objectifs, prérequis/branches, simultanéité, répétition/expiration, progression du protagoniste, services équipe/PC), une matrice de traçabilité, neuf cas fonctionnels et des critères de clôture. Les choix restent à confirmer ; le brief ne transforme aucune proposition en règle.

**Conclusion P1.15 :** partiellement documentée, non clôturée. Les règles générales existantes sont réconciliées avec B2/B4 ; les extensions de cycle de vie et les données concrètes ne doivent pas être inventées.

## 22. Portée et limites de la revue P1.14–P1.15

- Les principes déjà validés sont reliés à B2/B3/B4 ; aucune nouvelle devise ou règle de récompense n'est introduite.
- Aucun catalogue de boutique, prix, stock, recette de fabrication, service Mew Caf ou contenu de quête n'a été inventé.
- Le scénario et le Pokédex régional restent une entrée obligatoire du propriétaire pour P1.16.
- Aucun code, test pratique, intégration ou validation d'interface n'a été réalisé.


## 23. P1.16 — Préparation de l'extraction scénario/Pokédex

Une checklist et une matrice de destination ont été publiées dans `P1_16_SCENARIO_POKEDEX_EXTRACTION_CHECKLIST.md`.

CHARTER.md et GLOBAL_INVENTORY_AND_ROADMAP.md confirment que le scénario principal est déjà préparé par le propriétaire et ne doit pas être réécrit. Le contrôle de l'arborescence n'a retrouvé ni sa copie de référence intégrée au dépôt ni un Pokédex régional propriétaire. La distinction est donc : scénario existant côté propriétaire, copie à intégrer ; Pokédex régional distinct à fournir ou désigner. Le snapshot PokéAPI (187 CSV, commit amont épinglé) constitue un référentiel générique ; ses espèces, formes, lieux et rencontres ne peuvent pas être interprétés comme le roster ou les rencontres personnalisés du projet.

La checklist couvre la conservation des sources, la traçabilité par page/section/ligne/cellule, l'extraction des lieux, cartes, PNJ, dialogues, quêtes, événements, rencontres, équipes, espèces/formes, objets, services, récompenses et assets, ainsi que les contrôles de cohérence P1.02–P1.15.

**Conclusion P1.16 :** préparation documentaire terminée ; extraction bloquée jusqu'à l'intégration de la copie de référence du scénario déjà préparé par le propriétaire et à la réception/identification du Pokédex régional. Le scénario ne doit pas être réécrit. Aucun contenu régional, narratif ou de rencontre n'a été créé.


## 24. P1.11 — Harmonisation de la politique d'information de l'IA

B5 §1.4 a été harmonisé avec §§8.2 et 10 : la connaissance préalable de l'équipe complète du joueur est une option avancée proposée, désactivée par défaut et soumise à décision du propriétaire. Tant que cette décision n'est pas prise, les profils n'exploitent que l'état courant du combat et les informations effectivement révélées ou explicitement accessibles.

Cette correction retire l'affirmation contradictoire selon laquelle Sunset Arise aurait déjà adopté la connaissance complète inspirée de Run & Bun. Elle ne résout pas l'arbitrage d'équité, ne définit pas de scouting et ne fixe aucun profil/poids/seuil.

**Conclusion P1.11 :** cohérence documentaire améliorée ; sous-étape toujours ouverte en attente de la décision propriétaire et des données/calibrages de contenu.

## 25. P1.12 — État vérifiable du catalogue Méga et des assets

La spécification B7 §9.1 réconcilie désormais les résultats du catalogue et de l'audit de sprites :
- 93 entrées de Pokédex Z-A / Mega Dimension (87 espèces uniques) ne sont pas équivalentes aux 97 lignes techniques is_mega du snapshot PokeAPI ; Meowstic femelle est signalé comme doublon technique.
- 57 formes techniques ont quatre GIF Showdown présents localement ; les 40 autres ont quatre correspondances PNG EBDX externes chacune, soit 160 fichiers contrôlés.
- Les 160 PNG EBDX ont été vérifiés pour intégrité, transparence, cellules carrées et métadonnées. Pyroar, Golurk, les variantes shiny particulières et le doublon Meowstic nécessitent un traitement explicite dans tout manifeste.
- Les fichiers EBDX et leurs conventions ne sont pas directement intégrables dans le runtime Sunset Arise. Aucun import, conversion ou test dans le runtime final n'a été réalisé.
- Les déclarations d'autorisation du propriétaire sont consignées comme telles, mais les autorisations écrites et crédits par artiste/fichier doivent être traçables ; la licence du code source ne suffit pas à autoriser les sprites.
- Aucun dossier équivalent de ressources Primo ou de cinématique dédiée n'a été retrouvé dans le corpus contrôlé.

**Contrôle complémentaire :** huit GIF de combat Primo (4 par forme, IDs 10077/10078) et les icônes normales/contour des deux Orbes sont présents dans l'arborescence. Le catalogue d'objets a 47/47 icônes historiques en deux variantes, mais aucune des 45 icônes Z-A / Mega Dimension dans les répertoires PokeSprite contrôlés. Aucun asset de cinématique dédié n'a été identifié. Voir les §§6.1 du catalogue des objets et 11 de l'audit des sprites Méga.

**Conclusion P1.12 :** inventaire technique enrichi, mais droits/provenance, roster Sunset Arise, audit technique/visuel des sprites Primo, 45 icônes Z-A, cinématiques, validation des données officielles et intégration restent ouverts. La sous-étape n'est pas clôturée.

## 26. Précisions P1.14–P1.15 — limites des sources

La spécification exploration ne renvoie plus à une documentation Mew Caf supposée disponible : le corpus contrôlé n'établit précisément que la vente des six objets Pouvoir dans B4. Tout autre service, prix ou catalogue attend une source propriétaire.

Pour P1.15, le plafond de progression du protagoniste (niveaux de Dresseur 1 à 5) est déjà fixé par B4 ; seuls les seuils d'expérience, récompenses et déblocages par niveau sont encore ouverts. Cette précision évite de classer le plafond lui-même comme une donnée manquante.


## 27. P1.11 — correction finale de cohérence interne B5 §8.2

La première phrase de B5 §8.2 présentait encore à tort la connaissance complète de l'équipe du joueur comme une capacité déjà permise par §1.4. Elle est harmonisée : cette connaissance reste une option avancée inactive par défaut, soumise à autorisation de scouting explicite du propriétaire. Le fixture d'observation IA P2 V1.2 confirme la frontière par défaut (informations visibles/révélées/explicitement accessibles seulement). Le SHA de B5 change avec cette correction ; le manifeste du fixture pack P2 doit être rafraîchi par son responsable. Aucun fichier P2 n'a été modifié par IA2.
