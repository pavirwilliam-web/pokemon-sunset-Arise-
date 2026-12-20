# Matrice initiale des exigences techniques

Date : 21 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : première extraction documentaire ; exigences à confronter à l'architecture et aux capacités du moteur.  
Aucun moteur n'est choisi. Aucun développement ni test d'intégration n'a été effectué.

## Légende des statuts

- **Documenté** : comportement décidé dans une spécification du projet.
- **À concevoir** : exigence claire, solution technique encore à définir.
- **Dépend du scénario/Pokédex** : règle technique générale connue, contenu concret attendu dans les fichiers du propriétaire.
- **À valider sur moteur/appareil** : faisabilité non démontrée.
- **Hors périmètre actuel** : ne doit pas être implémenté dans cette phase.

## 1. Cibles et contraintes de production

| ID | Exigence | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| PLAT-01 | Le jeu doit être jouable dans un navigateur, priorité à l'expérience mobile. | Vision projet et inventaire global. | À valider sur moteur/appareil | Essais sur iPhone et navigateurs mobiles représentatifs. |
| PLAT-02 | Une distribution Android sous forme d'APK propre doit être possible après la version Web. | Vision projet. | À valider sur moteur/appareil | Générer, installer, lancer et mettre à jour un APK. |
| PLAT-03 | La création et la maintenance doivent être pilotables depuis iPhone autant que possible ; les tâches nécessitant un environnement cloud ou un ordinateur doivent être identifiées. | Contrainte de production du propriétaire. | À concevoir | Parcours réel de création/édition depuis iPhone. |
| PLAT-04 | Le projet doit rester maintenable : formats documentés, séparation des données et du code, versionnement et procédure de publication. | Exigence d'ingénierie déduite du cycle de vie du projet. | À concevoir | Revue du dépôt, procédure de build et restauration. |
| PLAT-05 | Un futur exécutable Windows est secondaire et ne doit pas compromettre la cible Web/Android. | Vision projet. | Documenté | Vérifier la faisabilité après choix du moteur ; non bloquant initialement. |

## 2. Monde, cartes et exploration

| ID | Exigence | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| WORLD-01 | Déplacement, collisions, interactions avec le décor et transitions doivent prendre Pokémon Noir 2/Blanc 2 comme référence fonctionnelle. | Spécification exploration/hors combat. | Documenté | Tests de déplacement, collision, portes, passages et interactions. |
| WORLD-02 | Le monde doit gérer plusieurs cartes/zones connectées et les transitions entre elles. | Spécification exploration ; contenu cartographique dépendant du scénario. | À concevoir / Dépend du scénario | Charger une zone, changer de carte, restaurer l'état attendu. |
| WORLD-03 | Le temps du monde avance selon le temps écoulé en jeu, pas selon l'horloge réelle du téléphone. | Spécification exploration. | Documenté | Tests d'avancement, pause, fermeture et reprise. |
| WORLD-04 | Le monde doit prendre en charge six météos initiales : pluie, soleil, neige, orage, tempête de sable et brouillard. | Spécification exploration. | Documenté | Transitions météo, effets visuels/sonores et état sauvegardé. |
| WORLD-05 | Les Pokémon visibles doivent pouvoir se déplacer et manifester les comportements documentés : repos/sommeil, approche/fuite, réaction au joueur et interactions de groupe. | Spécification exploration. | Documenté | Scénarios de comportement et mesure des performances. |
| WORLD-06 | Les apparitions massives doivent être gérées comme des événements environnementaux, selon les règles déjà décidées. | B2 et spécification exploration. | Documenté ; paramètres de contenu dépendants du Pokédex/scénario | Tests des limites simultanées, durée, renouvellement et délai global. |
| WORLD-07 | Les moyens de déplacement retenus (vélo, vol, nage) doivent être pris en charge selon leurs conditions de déblocage et restrictions. | Spécification exploration. | Documenté ; destinations dépendantes du scénario | Tests d'accès, restrictions et transitions. |
| WORLD-08 | Les cartes, lieux, connexions, obstacles et déclencheurs spécifiques ne doivent pas être inventés avant réception du scénario/Pokédex et des décisions de cartographie. | Consigne de coordination du propriétaire. | Dépend du scénario/Pokédex | Importer et contrôler les données source lorsqu'elles seront reçues. |

## 3. Données Pokémon et combats

| ID | Exigence | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| BATTLE-01 | Le système doit pouvoir représenter les règles de combat définies dans B1–B8 sans les remplacer par des règles standard différentes. | Spécifications docs/battle. | Documenté ; intégration à concevoir | Tests de conformité par cas fonctionnels. |
| BATTLE-02 | Les combats simples et doubles doivent être gérés selon le format déclaré par la rencontre. | B1. | Documenté | Tests des deux formats et de leurs transitions. |
| BATTLE-03 | Le moteur doit prendre en charge les données de Pokémon nécessaires : espèces/formes, statistiques, talents, capacités, objets, évolutions et états individuels. | B3, B6, B7, B8 et données de référence. | À concevoir | Validation des données et tests de chargement. |
| BATTLE-04 | L'IA adverse doit pouvoir évaluer les actions et changements selon la spécification B5, sans triche ni bonus cachés. | B5. | Documenté au niveau fonctionnel ; calibrage à venir | Batterie de combats représentatifs et audit des décisions. |
| BATTLE-05 | Capture en combat et capture directe hors combat doivent être deux flux distincts conformes à B2/B6. | B2 et B6. | Documenté ; intégration à concevoir | Tests probabilistes reproductibles et cas limites. |
| BATTLE-06 | Méga-Évolution et Primo-Résurgence doivent respecter les règles et compatibilités documentées. | B7/B8 et documents associés. | Documenté ; intégration à concevoir | Tests de transitions, formes, talents, objets et états. |
| BATTLE-07 | Les règles d'EXP, Multi Exp et EV de B4 doivent être implémentables avec des calculs déterministes et testables. | B4. | Documenté ; détails d'arrondis à tester | Tests unitaires de répartition, K.-O., EV et arrondis. |

## 4. Progression, économie et contenu

| ID | Exigence | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| GAME-01 | Le système de quêtes doit gérer objectifs, conditions, suivi et validation selon le type de quête. | Spécification exploration. | Documenté ; données dépendantes du scénario | Tests de progression et de validation. |
| GAME-02 | La progression du protagoniste et les déblocages associés doivent être persistants. | B2/B4. | Documenté ; seuils et récompenses dépendants du scénario | Tests de seuils, sauvegarde et reprise. |
| GAME-03 | L'économie utilise les Poképièces et les circuits de boutiques décidés. | Spécification exploration et B3. | Documenté ; catalogues/prix dépendants du scénario | Tests d'achat, vente, inventaire et monnaies. |
| GAME-04 | Le contenu concret (PNJ, dialogues, quêtes, récompenses, rencontres, boutiques, prix, lieux et événements) doit être importé depuis les fichiers du propriétaire. | Scénario/Pokédex régional en attente. | Dépend du scénario/Pokédex | Contrôle de cohérence après réception. |

## 5. Sauvegardes et fiabilité

| ID | Exigence | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| SAVE-01 | Le système doit prendre en charge plusieurs profils de partie indépendants selon les règles B2. | B2. | Documenté ; stockage à concevoir | Créer, charger, supprimer et isoler les profils. |
| SAVE-02 | La sauvegarde manuelle doit respecter les restrictions de contexte définies ; la sauvegarde automatique intervient uniquement aux moments sûrs prévus. | B2. | Documenté ; intégration à concevoir | Tests des états autorisés/interdits. |
| SAVE-03 | Après fermeture brutale ou interruption, le jeu doit pouvoir récupérer la dernière sauvegarde valide. | B2. | Documenté ; mécanisme à concevoir | Tests d'interruption et corruption simulée. |
| SAVE-04 | La solution de stockage doit tenir compte des limites et politiques de conservation du navigateur mobile ; une stratégie d'export/import ou de sauvegarde externe devra être étudiée. | Cible Web mobile ; risque technique à instruire. | À concevoir / À valider sur moteur/appareil | Tests de persistance après fermeture, mise à jour et nettoyage du stockage. |
| SAVE-05 | Les données sauvegardées doivent être versionnées afin de permettre une évolution contrôlée des formats. | Exigence d'ingénierie à concevoir. | À concevoir | Tests de migration et de compatibilité de versions. |

## 6. Interface, ressources et performances

| ID | Exigence | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| UI-01 | L'interface doit être utilisable au tactile et adaptée aux tailles d'écran mobiles. | Cible iPhone/Android. | À concevoir / À valider sur appareil | Tests de navigation, commandes et lisibilité. |
| UI-02 | Les ressources graphiques, animations et sons doivent être chargés dans des formats adaptés au moteur retenu ; la compatibilité ne doit pas être présumée. | Audits généraux des ressources. | À concevoir | Import d'essai et contrôle visuel/technique autorisés ultérieurement. |
| PERF-01 | Le jeu doit maîtriser mémoire, taille des ressources, temps de chargement et fluidité sur appareils mobiles. | Cible Web/Android. | À concevoir / À valider sur appareil | Profilage sur appareils représentatifs. |
| PERF-02 | Les systèmes de monde vivant (Pokémon visibles, météo, événements et animations) doivent pouvoir fonctionner sans dégrader l'exploration. | Spécification exploration. | À concevoir | Mesures de performance avec scènes représentatives. |

## 7. Portes de validation et interdictions

- Aucun moteur n'est choisi à ce stade.
- DreamMist reste un candidat à évaluer, pas une décision.
- Cette matrice est une extraction initiale, pas une certification de faisabilité.
- Les lignes « dépend du scénario/Pokédex » attendent les fichiers du propriétaire.
- Les lignes « à valider sur moteur/appareil » nécessitent un candidat et une autorisation de preuve de concept.
- Aucun code, prototype, import d'assets ou test d'intégration n'est autorisé par cette matrice.
- Le développement ne commencera qu'après validation explicite de l'architecture et GO du propriétaire.
