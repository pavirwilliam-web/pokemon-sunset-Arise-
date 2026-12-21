# Plan de travail — Phase architecture technique

Date : 21 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : phase de préparation d'architecture autorisée ; référence provisoire GDevelop + Nakama + candidat Showdown approuvée ; aucun développement ni POC autorisé.

## 1. Objectif

Décliner et valider progressivement l'architecture de référence provisoire GDevelop + Nakama + candidat Showdown, avant toute autorisation de preuve pratique ou de développement.

Contraintes de base :
- navigateur mobile et desktop comme première cible ;
- iPhone comme environnement principal de pilotage de la création ;
- distribution Android sous forme d'APK propre dans une étape ultérieure ;
- aventure Pokémon 2D riche : exploration, cartes, PNJ, événements, combats, capture, quêtes, progression, économie et sauvegardes ;
- respect des spécifications B1 à B8 et de la spécification exploration/hors combat ;
- ne pas présumer que les ressources graphiques existantes sont toutes compatibles ;
- le scénario et le Pokédex régional sont en attente de réception : leurs données détaillées restent des points d'extension, pas des données à inventer.

## 2. Travaux de ChatGPT

### A. Transformer les spécifications en exigences techniques
**Complément persistance publié :** `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` formalise la classification des données, les cycles de vie compte/profil/sauvegarde, la promotion atomique des révisions, la cohérence multi-appareils, les limites hors ligne, les reprises idempotentes et les questions de rétention/export. Il complète `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` et `CLIENT_SERVICE_CONTRACTS.md` sans sélectionner de technologie ni autoriser de test.


**État au 21 décembre 2026 :** matrice initiale publiée puis consolidée avec des exigences explicites BATTLE-08 à BATTLE-13 (formats spéciaux des Primas l'Arena, règles des Dominants, capture directe, Multi Exp personnalisé, exclusion de la Téracristallisation et coexistence Méga/Primo). Voir `TECHNICAL_REQUIREMENTS_MATRIX.md`. Cette consolidation reste documentaire ; la traçabilité indépendante IA2 B est également livrée et publiée dans `IA2_REQUIREMENTS_TRACEABILITY_AUDIT.md` (commit `856174dc81f620a47456d6c12f49ce6bb7c6b96c`).

Créer une matrice avec :
- identifiant d'exigence ;
- règle ou besoin source ;
- comportement attendu ;
- priorité ;
- dépendance moteur ;
- méthode de validation ultérieure ;
- statut : documenté, à préciser, dépend du scénario, dépend du moteur ou à tester.

Les règles décidées dans B1–B8 et la spécification d'exploration ne doivent pas être réinterprétées silencieusement.

### B. Définir l'architecture logique indépendante du moteur

Décrire au minimum les domaines suivants :
1. application, navigation et interface ;
2. monde, cartes, collisions, transitions et exploration ;
3. temps de jeu, cycle jour/nuit, météo et comportements des Pokémon visibles ;
4. entités, PNJ, dialogues, interactions et événements ;
5. données Pokémon : espèces, formes, stats, talents, capacités, objets et évolutions ;
6. équipes, combats, règles, IA, capture et transformations ;
7. quêtes, progression du protagoniste, récompenses et économie ;
8. inventaire, boutiques, fabrication et stockage ;
9. sauvegarde, chargement, reprise et migration ;
10. audio, animations, effets et gestion des ressources ;
11. distribution Web et emballage Android.

Pour chaque domaine, préciser responsabilités, données détenues, entrées/sorties, événements émis/reçus, dépendances et erreurs à gérer.

### C. Concevoir les données et la persistance

Préparer des modèles conceptuels pour :
- partie/profil et état de campagne ;
- Pokémon individuels, équipes et stockage ;
- inventaire, argent, objets et ressources ;
- état du monde, temps, météo et événements ;
- cartes, connexions, déclencheurs et entités ;
- quêtes, objectifs, conditions et récompenses ;
- dresseurs, équipes, rangs et compteurs de revanche ;
- paramètres, sauvegardes, versions de schéma et récupération.

Les identifiants, lieux, rencontres, dialogues, récompenses et espèces spécifiques qui dépendent du scénario/Pokédex restent à renseigner après réception des fichiers.

### D. Exigences non fonctionnelles

Établir des exigences et risques relatifs à :
- fluidité et mémoire sur iPhone et appareils Android modestes ;
- commandes tactiles, orientations et tailles d'écran ;
- chargement progressif des cartes et ressources ;
- sauvegardes robustes, atomiques si possible, avec récupération après interruption ;
- limites du stockage navigateur et stratégie d'export/import ;
- fonctionnement hors ligne ou dégradé, selon capacités du moteur ;
- sécurité et validation des données ;
- accessibilité, lisibilité et confort de jeu.

### E. Compatibilité des ressources

Relier les ressources recensées aux besoins d'architecture : sprites d'exploration, sprites Pokémon, UI, icônes, animations, cartes, audio et données. Distinguer ressource présente, format connu, licence/provenance, adaptation probable et compatibilité non démontrée. Aucun asset ne doit être modifié ou importé durant cette phase.

### F. Validation du moteur et du workflow

Référence provisoire approuvée : GDevelop comme moteur/client principal. DreamMist reste une solution de repli si GDevelop échoue aux critères éliminatoires. Préparer une batterie de preuves de concept à exécuter uniquement après autorisation spécifique :
- ouvrir et éditer un projet depuis le workflow iPhone/cloud prévu ;
- créer une carte et gérer collisions/transitions ;
- gérer un PNJ, dialogue, variables, événements et quête ;
- charger des spritesheets et animations ;
- exécuter un combat représentatif de la complexité B1–B8 ;
- sauvegarder, fermer, relancer et récupérer l'état ;
- tester navigateur mobile et desktop ;
- générer et installer un APK Android ;
- mesurer performance, mémoire, taille et limites de publication.

Ne pas lancer ces tests ni créer un prototype sans autorisation.

## 3. Coordination avec IA2

IA2 a remis son audit indépendant des moteurs et outils, de leur maturité, de leurs licences, des coûts et du workflow iPhone/Web/Android dans `docs/architecture/IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md` (commit `6eda0657bd596cd58030f4a7e0269b4c52295bd9`). La revue de ChatGPT et la réconciliation avec l'architecture sont consignées dans `docs/architecture/IA2_ENGINE_AND_WORKFLOW_AUDIT_REVIEW.md`.

ChatGPT ne délègue pas à IA2 la conception de l'architecture logique. Les deux travaux seront rapprochés après remise du rapport.

## 4. Livrables attendus

1. Matrice des exigences techniques.
2. Architecture logique indépendante du moteur.
3. Modèles conceptuels de données et stratégie de persistance.
4. Exigences non fonctionnelles et analyse des risques.
5. Matrice de compatibilité ressources/besoins.
6. Plan de preuves de concept et critères éliminatoires.
7. Architecture cible argumentée après comparaison avec l'audit IA2.

Les documents détaillés seront créés progressivement, après vérification des fichiers existants pour éviter les doublons.

### G. Validation de la référence provisoire backend et combat

- **Nakama** est le backend de référence provisoire ; vérifier identité, profils, stockage versionné, transactions d'échange, présence isolée, temps réel, sécurité, coûts et exploitation.
- **Pokémon Showdown** est uniquement un candidat à adaptation du simulateur de combat ; comparer ses règles, formats de données, moteur de résolution et dépendances aux spécifications B1–B8, y compris les Dominants et Méga-Évolutions.
- **Supabase** reste le backend de repli à comparer si Nakama ne satisfait pas les exigences ; ne pas ajouter Colyseus sans besoin temps réel non couvert.
- La sélection provisoire n'autorise ni clonage, ni import, ni intégration, ni POC.

## 5. Hors périmètre

- aucun code ou prototype ;
- aucun moteur techniquement validé définitivement ; la référence provisoire GDevelop est approuvée mais reste à prouver ;
- aucune modification ou importation d'assets ;
- aucun contenu de scénario/Pokédex inventé ;
- aucune modification de Toryguite ;
- aucun développement avant validation de l'architecture et GO explicite du propriétaire.

## 6. Porte de validation

La phase architecture est terminée seulement lorsque les exigences, les modules, les données, les sauvegardes, le workflow de création, la distribution, les risques et la référence technique ont été suffisamment définis et que les preuves requises ont été examinées. Le propriétaire a approuvé une référence provisoire GDevelop + Nakama + candidat Showdown ; cela ne remplace pas la validation technique finale. Le développement commence uniquement après validation finale et GO explicite.
---

## 7. Extension du périmètre — comptes, synchronisation et multijoueur

Ajoutée le 21 décembre 2026 à la suite des besoins exprimés par le propriétaire. Cette extension fait partie de la préparation d'architecture ; elle n'autorise aucun développement ni test.

### 7.1 Exigences à intégrer

- Comptes communs navigateur/Android, utilisables indépendamment de la plateforme de création.
- Séparation explicite compte utilisateur, profils de partie (maximum trois) et appareils/sessions.
- Synchronisation cloud des profils entre appareils, avec intégrité, versionnement, reprise et résolution des conflits.
- Échanges Pokémon et combats en ligne utilisables depuis le navigateur et les clients Android.
- Sessions locales Android hébergées par un joueur, avec Wi-Fi local prioritaire à étudier et Bluetooth optionnel.
- Présence de plusieurs avatars dans un même espace de monde.
- Isolation stricte des campagnes individuelles malgré la présence partagée : aucune propagation implicite des quêtes, dialogues, PNJ, événements, rencontres, inventaires, équipes, Pokémon ou sauvegardes.

### 7.2 Travail d'architecture ChatGPT

1. Définir les frontières entre compte, profil, appareil, session en ligne et session locale.
2. Décrire les responsabilités des services d'authentification, synchronisation cloud, transactions d'échange, combats en ligne et présence.
3. Définir les contrats conceptuels entre clients Web/Android et services réseau, sans choisir prématurément de fournisseur.
4. Définir le modèle d'autorité pour les opérations sensibles, l'idempotence, les transactions atomiques, la validation et la protection contre rejeu.
5. Décrire la gestion des conflits de sauvegarde et les scénarios de déconnexion/reconnexion.
6. Formaliser l'invariant de **Présence parallèle** et les contextes individuels de résolution des interactions.
7. Préparer les critères de faisabilité et de validation future pour Wi-Fi local et Bluetooth.
8. Comparer ces besoins aux résultats de l'audit IA2 avant de proposer une architecture cible.

### 7.3 Évaluation technique indépendante requise

L'audit IA2 doit comparer les candidats et les solutions backend possibles sur :
- identité/authentification multiplateforme ;
- stockage cloud et synchronisation ;
- échanges et combats en ligne ;
- présence et sessions ;
- réseau local Android Wi-Fi/Bluetooth ;
- sécurité, confidentialité, coûts, quotas et maintenance ;
- limites spécifiques aux navigateurs mobiles et à Android.

Les capacités natives, les services externes et le développement spécifique doivent être distingués et sourcés. Aucune solution ne doit être considérée comme validée sans preuve.

### 7.4 Scénarios de validation ultérieure — non exécutés

Après sélection d'une architecture candidate et autorisation spécifique, préparer des essais contrôlés :
- créer un compte sur Android puis s'authentifier dans un navigateur, et effectuer le parcours inverse ;
- synchroniser un profil entre deux appareils, interrompre une synchronisation et vérifier la récupération ;
- effectuer un échange et simuler une déconnexion à chaque étape critique ;
- lancer un combat en ligne depuis des clients de plateformes différentes ;
- rejoindre une session Android par Wi-Fi local ; évaluer séparément Bluetooth ;
- vérifier que deux avatars sont visibles tandis que les quêtes, dialogues, PNJ, événements, rencontres, inventaires et sauvegardes restent indépendants ;
- quitter/rejoindre une session et vérifier l'absence de corruption ou de fusion de campagnes.

Ces essais sont des critères futurs uniquement. Aucun prototype, service, code réseau ou test n'est autorisé à ce stade.


## 8. Déclinaison de l'architecture de référence provisoire

La combinaison approuvée est désormais la base documentaire :
- GDevelop : client et présentation, Web d'abord puis Android ;
- Nakama : backend candidat pour identité, profils, sauvegardes, services sociaux et orchestration multijoueur ;
- Pokémon Showdown : candidat à adaptation derrière un Battle Engine Adapter, sans intégration présumée.

Le détail des frontières, flux, données, sécurité, versions et dépendances figure dans `PROVISIONAL_TECHNICAL_ARCHITECTURE.md`.

### Travaux documentaires suivants
1. Préparer une matrice de validation GDevelop couvrant workflow iPhone, scènes/cartes, collisions, événements, ressources, sauvegarde et export Web/Android.
2. Préparer une matrice de conformité Showdown contre B1–B8, en identifiant explicitement les extensions et règles non couvertes.
3. Préparer une matrice de validation Nakama pour identité, trois profils, synchronisation versionnée, conflits, idempotence et échanges atomiques.
4. Préciser le modèle d'autorité des combats en ligne et la frontière d'exécution du simulateur.
5. Formaliser les tests futurs de Présence parallèle et de réseau local Wi-Fi, sans les exécuter.

### Limites impératives
- Les matrices et critères restent documentaires.
- Aucun POC, prototype, test pratique, clonage, import de code, achat, abonnement ou déploiement n'est autorisé par le présent plan.
- Scénario et Pokédex régional restent en attente des fichiers du propriétaire.
- Toute porte de preuve pratique exige un GO distinct et explicite.

## 9. Protocole de validation pratique future

Le protocole détaillé des essais POC-01 à POC-14 est maintenant consigné dans `POC_VALIDATION_PROTOCOL.md`. Il précise les prérequis, critères de réussite, preuves attendues, portes de validation et conditions d'arrêt.

Cette publication complète la préparation documentaire de la validation ; elle ne lance aucun essai. Les appareils et seuils de performance restent à décider, les environnements et coûts à approuver, et chaque phase A à D nécessite un GO explicite distinct du propriétaire.



## 10. Intégration de l'audit IA2 multijoueur — 21 décembre 2026

L'audit multijoueur IA2 et sa vérification croisée ont été reçus et examinés :
- `IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md` ;
- `IA2_MULTIPLAYER_MODEL_CROSSCHECK.md`.

**Résultat :** alignement conceptuel satisfaisant avec le modèle compte/profil/appareil/session et les exigences NET-01 à NET-16 ; aucune contradiction fondamentale identifiée. Les conclusions sont intégrées dans `PROVISIONAL_TECHNICAL_ARCHITECTURE.md`, `OPEN_ARCHITECTURE_DECISIONS_AND_RECOMMENDATIONS.md` et `ARCHITECTURE_DECISION_REGISTER.md`.

**Conséquences :**
1. Nakama reste la référence provisoire approuvée en DEC-24, sans validation métier ; Supabase et Firebase restent des candidats à comparer par fonction.
2. La synchronisation offline doit conserver les révisions et conflits ; aucun last-write-wins aveugle n'est acceptable pour une campagne.
3. Les échanges exigent une transaction serveur atomique et idempotente.
4. L'autorité des combats reste à arbitrer ; WebRTC/WebSocket ne sont que des pistes de transport.
5. Présence parallèle conserve l'isolation stricte des campagnes côté service.
6. Wi-Fi local Android reste prioritaire à étudier ; Nearby Connections et Wi-Fi Direct ne prouvent pas l'interopérabilité navigateur ; Bluetooth reste optionnel.

**Statut des missions IA2 :** la mission multijoueur et la revue indépendante A sont terminées et leurs rapports ont été consultés. La mission B (traçabilité indépendante) a été autorisée, réalisée et livrée dans `IA2_REQUIREMENTS_TRACEABILITY_AUDIT.md` ; elle est close.

**Travail ChatGPT après la revue A :** contrat conceptuel interservices du combat publié dans `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` ; architecture provisoire et contrats client/service mis à jour ; exigences non fonctionnelles enrichies avec NFR-ARCH-01 à NFR-ARCH-09 et risques RISK-17 à RISK-23. Les choix de topologie, transport, propriétaire de l'état vivant, latence, charge et budget restent ouverts.

**Aucune validation pratique n'a été exécutée.** Aucun fournisseur ou protocole final n'est sélectionné ; aucun compte, service, prototype, code, POC ou déploiement n'a été créé. Les phases de validation restent bloquées jusqu'à GO spécifique du propriétaire.

## 11. Cibles techniques et arbitrages réservés au propriétaire

Le document `TECHNICAL_TARGETS_AND_OWNER_ARBITRATIONS.md` formalise les informations à obtenir avant de fixer les seuils non fonctionnels.

### 11.1 Arbitrages produit à recueillir
- appareils et navigateurs prioritaires ;
- niveau de fluidité attendu et compromis acceptables ;
- limites souhaitées de téléchargement initial, mises à jour et APK ;
- nombre de participants visé par type de session ;
- budget mensuel de départ et règle d'évolution ;
- fonctions qui doivent rester disponibles hors ligne ;
- périmètre minimum de la session locale Android ;
- attentes de conservation/récupération des sauvegardes et préférences de confidentialité sociale.

Ces choix sont réservés au propriétaire. Ils ne doivent pas être remplacés par des valeurs supposées par ChatGPT ou IA2.

### 11.2 Mesures à réaliser uniquement après GO pratique
FPS/temps d'image, mémoire, chargements, poids réel des builds, durées de sauvegarde/synchronisation/restauration, latence, reconnexion, capacité simultanée, consommation serveur, disponibilité et workflow de publication.

Chaque résultat devra préciser appareil, version, scénario, réseau, répétitions et méthode. Les seuils proposés à partir des mesures devront ensuite être approuvés par le propriétaire.

### 11.3 État et interdictions
- Aucun seuil chiffré n'est fixé par ce plan.
- Aucun benchmark, test de charge, essai réseau ou test d'appareil n'est lancé.
- Les validations pratiques restent bloquées jusqu'à un GO distinct pour la phase concernée.
- La mission IA2 B reste en attente de GO ; elle n'est pas incluse dans cette étape.
- Scénario et Pokédex régional restent en attente des fichiers du propriétaire.

## 12. Porte documentaire — traçabilité des arbitrages et exigences

La traçabilité des dix arbitrages OWNER-TGT-01 à OWNER-TGT-10 est ajoutée à `TECHNICAL_REQUIREMENTS_MATRIX.md` et enregistrée en DEC-29.

### Résultat attendu de cette porte
- chaque arbitrage propriétaire pointe vers les exigences qu'il conditionne ;
- les décisions produit restent distinctes des mesures techniques ;
- les exigences mesurables conservent leur statut « à mesurer » jusqu'à preuve autorisée ;
- toute décision ultérieure entraîne la mise à jour coordonnée des exigences et contrats concernés.

### Étape suivante de ChatGPT
Consolider les contrats conceptuels et les responsabilités par domaine (compte/profil, sauvegarde/synchronisation, échange, combat, présence et session locale) en une matrice de responsabilités et de frontières, sans figer les fournisseurs ni les transports non décidés.

### Limites
Aucun seuil ni arbitrage produit n'est fermé par cette porte. Aucun POC, test pratique ou développement n'est lancé. La mission IA2 B reste en attente d'un GO distinct ; le scénario et le Pokédex régional restent en attente des fichiers du propriétaire.

## 13. Matrice des responsabilités et frontières par domaine

Le document `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` consolide les responsabilités de compte/identité, profils, campagne, sauvegarde/synchronisation, contenu, échanges, combats, simulateur, présence, session locale et sécurité.

Cette étape vise à éviter :
- les doubles autorités sur une même donnée persistante ;
- les écritures de campagne par le client ou l'hôte local sans autorisation ;
- la confusion entre transport et autorité métier ;
- la fuite d'état de campagne dans la présence ;
- les commits répétés ou partiels d'échanges et résultats de combat.

### Vérifications documentaires suivantes
1. vérifier que les contrats client/service couvrent chaque domaine et flux ;
2. vérifier que la persistance décrit les révisions, transactions, reprise et cycle de vie correspondants ;
3. vérifier que la matrice des exigences référence les bons contrats et invariants ;
4. maintenir les décisions de fournisseur, transport, capacité et budget ouvertes tant que les preuves et arbitrages requis manquent.

Aucun test ou développement n'est lancé. La mission IA2 B reste en attente de GO distinct.

## 14. Audit croisé exigences, contrats et persistance

Le document `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` relie chaque exigence NET-01 à NET-16 et SAVE-01 à SAVE-05 aux contrats client/service et au cycle de vie de persistance.

### Résultat
- traçabilité individuelle des 21 exigences ;
- distinction entre garantie métier et capacité native d'un fournisseur ;
- identification de cinq groupes d'écarts encore ouverts : SAVE-02, SAVE-04, NET-06, NET-09/12 et NET-13/15 ;
- précisions documentaires ajoutées pour le calendrier de sauvegarde et le parcours export/import.

### Suite documentaire
Spécifier les états de sauvegarde autorisés dès que les règles de jeu et le scénario le permettent ; définir les arbitrages de politique sociale et de cycle de vie des données ; maintenir l'autorité du combat ouverte jusqu'à comparaison des modèles candidats.

Aucun test, POC, développement, choix de fournisseur ou déploiement n'est lancé. Mission IA2 B et fichiers scénario/Pokédex restent en attente.

## 15. Porte documentaire — stratégie SAVE-04 navigateur

Le parcours conceptuel de sauvegarde navigateur, export/import et récupération est détaillé dans `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §14 et relié à SAVE-04 dans la matrice de traçabilité.

### Résultat documentaire
- séparation entre copie locale, révision cloud et export manuel ;
- précautions de stockage navigateur potentiellement évictable ;
- enveloppe d'export, contrôle d'intégrité et exclusions de secrets ;
- import avec aperçu, validation, vérification du profil cible et restauration en branche ;
- traitement explicite des conflits, corruptions, incompatibilités et pertes de stockage ;
- absence de remplacement destructif et validation métier des données compétitives.

### Restent à décider / démontrer
Format et API de stockage, algorithme d'intégrité, chiffrement, quotas, nombre de révisions, rétention, comportement exact du moteur et compatibilité des navigateurs. Ces éléments nécessiteront les arbitrages et une validation pratique autorisée distinctement.

**Statut :** SAVE-04 est précisé au niveau conceptuel, pas techniquement validé. Aucun code, POC, test, benchmark ou déploiement n'a été lancé. La mission IA2 B reste en attente de GO distinct.

## 16. Porte documentaire — NET-06 autorité des combats en ligne

Le document `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md` compare les modèles serveur, déterministe vérifiable, pair-à-pair et hybride, puis formule une recommandation.

### Résultat documentaire
- serveur autoritaire recommandé pour les matchs en ligne officiels, compétitifs ou récompensés ;
- responsabilités séparées entre identité/admission, autorité de match, simulateur, clients et commit de profil ;
- règle d'un propriétaire unique de l'état vivant par battle_id ;
- intentions client uniquement, séquences, RNG serveur, événements de référence ;
- résultat versionné et commit de profil idempotent ;
- reprise après déconnexion/redémarrage et séparation des sessions locales Android.

### Arbitrages encore nécessaires
Approbation du propriétaire, choix du simulateur, emplacement physique du Battle Authority, transport, journal/snapshot, politique de délai/abandon, récompenses par type de match, contestation/rétention et seuils de performance/coût.

**Statut :** recommandation documentaire, pas décision approuvée ni validation technique. Aucun POC, test, code, intégration ou déploiement n'est lancé. La mission IA2 B reste en attente de GO distinct.


## 12. Revue de l'audit IA2 moteurs et workflow — 21 décembre 2026

Le rapport IA2 `IA2_ENGINE_AND_WORKFLOW_FEASIBILITY_AUDIT.md` a été reçu et confronté à l'architecture provisoire. La revue `IA2_ENGINE_AND_WORKFLOW_AUDIT_REVIEW.md` retient les points suivants :

- La référence provisoire GDevelop + Nakama + candidat Showdown reste celle approuvée dans le cadrage ; elle n'est pas une validation pratique ni une sélection irréversible.
- DreamMist est un candidat à comparer, mais le plafond documentaire de cartes, les règles de combat Génération III, la Ligue non démontrée, le pipeline APK non établi et le risque AGPL empêchent de le traiter comme solution prête.
- GDevelop correspond mieux au workflow iPhone et à la cible Web/Android, mais les systèmes Pokémon, les sauvegardes de campagne et l'ergonomie réelle sur iPhone restent à prouver.
- Construct 3 reste un comparateur secondaire en raison des limites d'édition mobile et de son modèle d'abonnement.
- L'audit IA2 ne remplace pas les matrices dédiées à Nakama et à la conformité de Showdown contre B1–B8. Ces travaux restent documentaires et sans POC.
- Les données de scénario et le Pokédex régional restent attendus ; aucun volume de cartes ou contenu régional ne doit être supposé.

Aucun moteur n'est définitivement validé. Les POC-01 à POC-14 restent interdits jusqu'à un GO pratique explicite du propriétaire.


## 13. Matrice de validation du backend Nakama — 21 décembre 2026

La matrice documentaire NAKAMA_VALIDATION_MATRIX.md relie les exigences NET-01 à NET-16 aux capacités Nakama à prouver, aux garanties applicatives à construire et aux critères des futurs essais. Toutes les capacités spécifiques à Nakama restent « à vérifier » tant qu'une documentation officielle versionnée ou une preuve reproductible n'a pas été examinée.

La matrice ne présume pas que le stockage Nakama fournit des transactions métier multi-profils, une synchronisation hors ligne sans conflit ou les garanties d'un échange atomique. Elle distingue les fonctions natives, le code serveur spécifique, un éventuel service externe et les fonctions hors du périmètre Nakama (notamment le réseau local Android).

La référence Nakama reste provisoire. Supabase et Firebase demeurent des comparateurs ; aucune décision de fournisseur n'est prise. Les essais de concurrence, transaction, reconnexion, présence et sécurité ne peuvent être lancés qu'après GO pratique explicite du propriétaire.


## 14. Matrice de validation du moteur GDevelop — 21 décembre 2026

La matrice GDEVELOP_VALIDATION_MATRIX.md relie les exigences de jeu et de production aux capacités du client GDevelop : édition iPhone, scènes/cartes, événements, données, ressources, sauvegardes, intégration réseau, export Web et packaging Android. Elle distingue les capacités documentées dans l'audit IA2 des fonctions Sunset Arise qui restent à construire et des preuves qui nécessitent un POC.

GDevelop reste le moteur/client de référence provisoire approuvé, sans validation pratique. Les essais POC-01 à POC-05, POC-06 à POC-10 et POC-13/14 restent bloqués jusqu'à autorisation spécifique du propriétaire.


## 15. Revue croisée Showdown ↔ contrat interservices — 21 décembre 2026

La revue SHOWDOWN_CONTRACT_CROSS_REVIEW.md confronte la matrice B1–B8 à BATTLE_SERVICE_INTERSERVICE_CONTRACT.md. Elle confirme la cohérence de la séparation Nakama/Node.js/Showdown et consigne les contrats encore manquants : propriété unique de l'état vivant, sérialisation et reprise de l'état, RNG, validation des commandes/résultats, idempotence de bout en bout, versions épinglées et frontière de commit des conséquences de campagne.

Cette revue reste documentaire. Elle ne choisit pas le propriétaire final de l'état de combat, le transport, l'orchestrateur, la stratégie de persistance ni le fournisseur. Elle ne lance aucun POC et n'autorise aucun développement. Les arbitrages du propriétaire et le contenu scénario/Pokédex restent des prérequis distincts.


## 17. Contrat technique détaillé du Battle Authority — 21 décembre 2026

Le document `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` formalise les dix lacunes CR-01 à CR-10 relevées dans la revue croisée Showdown ↔ contrat interservices.

### Couverture documentaire ajoutée
1. Autorité logique unique par `battle_id`, responsabilités et fencing contre un ancien propriétaire.
2. Cycle de vie du combat et transitions terminales.
3. Snapshot d'admission immuable et commandes validées/idempotentes.
4. Journal, snapshots, séquences et reprise après panne sans reconstruction depuis le client.
5. RNG serveur versionné, restaurable et non révélé ; contrôle de sérialisation du simulateur comme condition bloquante.
6. Validation serveur des actions et règles Sunset Arise, avec ambiguïtés B1–B8 explicitement non résolues par supposition.
7. Versions épinglées du contrat, simulateur, adaptateur, ruleset, données et schémas.
8. Transport asynchrone, ordre autoritaire, accusés distincts, backpressure et erreurs.
9. Séparation de l'état complet, des observations joueurs et des observations IA.
10. Attestation du résultat, commit profil idempotent et corpus de conformité futur.

### Points laissés ouverts
- Le serveur autoritaire reste une recommandation documentaire soumise à approbation finale du propriétaire.
- Nakama reste candidat pour le plan de contrôle ; le Battle Authority est une responsabilité logique, son hébergement physique et son transport restent à choisir.
- Showdown demeure candidat ; son RNG, sa sérialisation et sa conformité B1–B8 ne sont pas testés.
- La formule des niveaux des champions des Primas l'Arena doit être réconciliée avec la décision finale du propriétaire.
- B7 reste bloqué par le scénario et le Pokédex régional.
- Délais, abandon, égalité, récompenses, conservation des traces, capacité et budget restent à arbitrer/mesurer.

**Statut :** les dix lacunes sont traitées au niveau contractuel documentaire ; le document doit encore être relu et approuvé. Aucune API définitive, aucun code, service, test, POC, intégration, benchmark ou déploiement n'a été réalisé. Cette étape n'autorise aucune activité pratique.


## 18. Raccordement du contrat détaillé Battle Authority aux domaines et à la persistance

Après la rédaction de `BATTLE_AUTHORITY_DETAILED_CONTRACT.md`, les documents voisins ont été mis à jour pour éviter que le nouveau niveau de détail reste isolé.

Documents raccordés :
- `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` §13 : séparation entre frontière interservices et garanties détaillées de l'autorité ;
- `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §16 : distinction entre état tactique temporaire, journaux/snapshots techniques de reprise et révisions durables de campagne ;
- `CLIENT_SERVICE_CONTRACTS.md` §25 : clarification du statut de recommandation serveur autoritaire et des décisions encore ouvertes ;
- `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §7 : autorité unique par battle_id et propriété des conséquences par le domaine Profil ;
- `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` §7 : mise à jour de la couverture documentaire NET-06 et des preuves encore requises.

### Résultat de cette étape

- CR-01 à CR-10 disposent maintenant d'un contrat détaillé et d'un raccordement explicite aux contrats interservices et à la persistance.
- La notion de session « éphémère » est clarifiée : elle concerne son cycle de vie métier, sans interdire un journal/snapshot temporaire durable pour reprendre un match.
- L'état tactique et ses traces ne deviennent pas des sauvegardes de campagne.
- Le Battle Authority ne modifie pas les profils ; le domaine Profil reste seul propriétaire du commit durable.
- La recommandation serveur autoritaire reste soumise à l'approbation du propriétaire ; aucune topologie, technologie ou politique de match n'est figée.

**Statut :** consolidation documentaire publiée. Aucun schéma API définitif, code, POC, test pratique, benchmark, intégration ou déploiement n'a été réalisé. La revue indépendante IA2 du contrat détaillé est autorisée séparément et son rapport reste attendu.


## 19. Modèle de menaces Battle Authority — 21 décembre 2026

Le document `BATTLE_AUTHORITY_SECURITY_THREAT_MODEL.md` complète le contrat détaillé par une analyse documentaire des actifs, acteurs, frontières de confiance et scénarios d'abus.

### Couverture ajoutée
- 22 menaces identifiées, notamment falsification client, usurpation compte/profil, rejeu, fuite d'informations cachées, split-brain, falsification interservices, exposition de secrets, altération de journaux/snapshots, manipulation RNG, divergence de versions, déni de service, double commit et chaîne de build compromise.
- Contrôles transversaux proposés pour authentification et autorisation interservices, secrets, fencing, anti-rejeu, projections confidentielles et audit.
- 12 vérifications de sécurité futures avec critères de réussite.

### Limites et statut
Cette analyse est indépendante du fournisseur et ne choisit ni mécanisme d'authentification, ni hébergement, ni stockage, ni transport. Les mécanismes concrets restent à sélectionner après arbitrage et vérification des capacités.

**Statut :** modèle de menaces publié, proposé et non approuvé définitivement ; aucune implémentation, analyse dynamique, fuzzing, test d'intrusion, POC ou déploiement n'a été effectué. Toute vérification pratique exige un GO distinct du propriétaire. La revue indépendante IA2 du contrat détaillé reste une tâche séparée et n'est pas remplacée par ce document.


## 20. Traçabilité et contrat de sécurité interservices — 21 décembre 2026

Après le modèle de menaces Battle Authority, deux raccordements documentaires ont été publiés :

- `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` §8 : correspondance TH-BAT-01 à TH-BAT-22 avec les contrats, domaines responsables et preuves futures ; dépendances SEC-01 à SEC-12 ; mise à jour du statut NET-13.
- `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` §14 : enveloppe minimale des messages internes sensibles, autorisation par opération et contexte, fraîcheur/anti-rejeu, fencing au point d'effet, confidentialité et questions techniques ouvertes.

### Résultat
Les exigences de sécurité ne restent plus uniquement dans le modèle de menaces : elles sont reliées aux frontières interservices et à la traçabilité NET-13. Les rôles logiques sont distingués des composants physiques non sélectionnés.

### Restent ouverts
Mécanisme d'identité interservices, credentials et rotation, format canonique, stockage durable des idempotency keys, autorité de fencing, segmentation réseau, journaux/rétention, quotas et seuils. La sécurité du réseau local Android Wi-Fi/Bluetooth reste hors de ce modèle et demandera une analyse séparée.

**Statut :** consolidation documentaire uniquement. Aucun fournisseur, protocole, secret, infrastructure ou format définitif choisi ; aucun code, POC, test de sécurité, fuzzing, test de charge, intégration ou déploiement réalisé. Les vérifications SEC-01 à SEC-12 restent non exécutées et exigent un GO pratique distinct.


## 21. Modèle de menaces — identité, profils et sauvegardes

Le document `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` étend l'analyse de sécurité aux comptes, sessions, installations, profils, campagnes et révisions de sauvegarde.

### Couverture documentaire ajoutée
- 20 scénarios de menace couvrant vol/rejeu de session, révocation, confusion compte-profil-installation, énumération, liaison frauduleuse, accès inter-profils, quota concurrent, fuite sociale, mauvaise cible de sauvegarde, rollback, corruption, import manipulé, privilèges opérateur et chaîne de livraison.
- 10 vérifications futures SEC-ID-01 à SEC-ID-10 avec critères de réussite et portes préalables.
- Raccordement aux domaines propriétaires Compte/Identité, Profils, Profil et Synchronisation/Sauvegarde.

### Suite documentaire
- Raccorder ces menaces aux exigences NET/SAVE et aux contrats concernés.
- Maintenir séparées les preuves documentaires et les validations pratiques.
- Traiter séparément la sécurité du réseau local Android Wi-Fi/Bluetooth avant toute validation de cette fonction.

### Limites et statut
Aucun fournisseur d'identité, stockage, protocole, mécanisme de session ou politique de rétention n'est sélectionné. Aucun audit dynamique, test d'intrusion, test de concurrence, POC, code, intégration ou déploiement n'a été réalisé. Les vérifications SEC-ID-01 à SEC-ID-10 exigent un GO pratique distinct du propriétaire.


## 22. Consolidation des contrats — identité, profils et sauvegardes

Après la publication du modèle de menaces identité/profils/sauvegardes, les contrats de référence ont été raccordés :

- `CLIENT_SERVICE_CONTRACTS.md` §26 : contexte d'autorisation, contrôles des opérations, révocation et confidentialité des réponses ;
- `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` §15 : invariants de sécurité du compte, des profils, des sauvegardes et de la présence ;
- `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §8 : responsabilités de contrôle par domaine ;
- `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` §10 : traçabilité de la consolidation.

### Résultat documentaire
Les identifiants fournis par le client ne sont pas des preuves de droit ; les domaines propriétaires vérifient chacun leurs invariants ; le quota de trois profils reste atomique ; la révocation est séparée de la suppression ; la sauvegarde candidate ne remplace pas une tête valide avant validation ; la présence ne révèle pas la campagne.

### Restent ouverts
Fournisseur/mécanisme d'identité, durée et renouvellement des sessions, propagation de révocation, transactions de quota et de sauvegarde, cryptographie, rétention et politique de journalisation. Les seuils et comportements exacts nécessitent arbitrage ou preuve technique.

**Statut :** raccordement documentaire uniquement. Aucun code, schéma API définitif, POC, test, audit dynamique, intégration ou déploiement. SEC-ID-01 à SEC-ID-10 restent non exécutés et nécessitent un GO pratique distinct.
