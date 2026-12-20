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
