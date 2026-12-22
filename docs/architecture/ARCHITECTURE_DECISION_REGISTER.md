# Registre des décisions d'architecture — Pokémon Sunset Arise

Date : 21 décembre 2026  
Statut : document de pilotage de la phase architecture ; architecture de référence provisoire approuvée par le propriétaire le 21 décembre 2026, validation pratique non réalisée.  
Périmètre : décisions techniques transversales, dépendances, preuves attendues et arbitrages réservés au propriétaire.

## 1. Objet et règle de lecture

Ce registre centralise les décisions prises, les orientations provisoires et les questions encore ouvertes afin d'éviter qu'une hypothèse répétée dans plusieurs documents soit prise pour un choix validé.

Il complète, sans les remplacer :
- `LOGICAL_GAME_ARCHITECTURE.md` — domaines et responsabilités du jeu ;
- `TECHNICAL_REQUIREMENTS_MATRIX.md` — exigences fonctionnelles et techniques ;
- `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` — modèle conceptuel compte/profil/appareil/session ;
- `CLIENT_SERVICE_CONTRACTS.md` — contrats conceptuels client/service ;
- `NON_FUNCTIONAL_REQUIREMENTS_AND_RISK_REGISTER.md` — qualités attendues et risques ;
- `ARCHITECTURE_CANDIDATE_COMPARISON_MATRIX.md` — comparaison initiale des candidats ;
- `OPEN_SOURCE_PROJECTS_REUSE_AUDIT.md` — audit complémentaire des projets open source réutilisables ;
- `ARCHITECTURE_PHASE_WORKPLAN.md` — périmètre et portes de validation ;
- `POC_VALIDATION_PROTOCOL.md` — protocole préparatoire des essais POC-01 à POC-14 ;
- `OPEN_ARCHITECTURE_DECISIONS_AND_RECOMMENDATIONS.md` — analyse des arbitrages encore ouverts.

### 1.1 Statuts normalisés

- **Établi** : besoin ou contrainte exprimé et documenté ; cela ne signifie pas que la solution technique est implémentée.
- **Principe d'architecture proposé** : règle structurante proposée par ChatGPT, à examiner par le propriétaire.
- **Orientation provisoire** : piste de travail qui reste réversible et non sélectionnée.
- **À instruire** : nécessite recherche documentaire, audit ou comparaison.
- **À prouver** : nécessite une preuve de concept ou un essai contrôlé ultérieur, après autorisation.
- **Arbitrage propriétaire** : décision de produit, de coût, de plateforme ou de compromis qui ne doit pas être prise par ChatGPT ou IA2.
- **Bloqué par une entrée** : dépend d'un fichier ou d'une information non encore fournie.

Aucun statut ne vaut autorisation de coder, prototyper, tester, déployer, acheter ou importer des ressources.

## 2. Base établie du projet

| ID | Élément | Statut | Référence |
|---|---|---|---|
| BASE-01 | Navigateur mobile et desktop comme première cible de distribution. | Établi | Matrice exigences PLAT-01 |
| BASE-02 | APK Android propre comme cible de distribution ultérieure. | Établi | Matrice exigences PLAT-02 |
| BASE-03 | iPhone comme environnement principal de pilotage de la création, dans la mesure du possible. | Établi | Matrice exigences PLAT-03 |
| BASE-04 | Exécutable Windows éventuellement ultérieur, non prioritaire. | Établi | Matrice exigences PLAT-05 |
| BASE-05 | Référence fonctionnelle Pokémon Noir 2/Blanc 2 pour déplacement, collisions, interactions et transitions. | Établi | Spécification exploration |
| BASE-06 | Règles de combat et de progression B1–B8 à respecter sans substitution silencieuse. | Établi | Documents B1–B8 |
| BASE-07 | Maximum de trois profils de partie indépendants par compte. | Établi | B2, NET-02 |
| BASE-08 | Comptes utilisables entre navigateur et APK, dans les deux sens. | Établi | NET-01 |
| BASE-09 | Synchronisation de progression entre appareils. | Établi | NET-03, NET-04 |
| BASE-10 | Échanges et combats en ligne accessibles depuis les plateformes compatibles, navigateur compris. | Établi | NET-05, NET-06 |
| BASE-11 | Sessions locales Android : Wi-Fi prioritaire à étudier ; Bluetooth optionnel et séparé. | Établi comme besoin, faisabilité non démontrée | NET-07, NET-08 |
| BASE-12 | Présence parallèle : avatars visibles, campagnes individuelles strictement isolées. | Établi comme invariant de produit | NET-09 à NET-12 |
| BASE-13 | Scénario et Pokédex régional fournis par le propriétaire, encore attendus. | Bloqué par une entrée | Consigne de coordination |
| BASE-14 | Orientation actuelle du moteur client : Phaser + TypeScript, avec systèmes métier découplés ; décision du 22 décembre 2026. Le backend et le moteur de combat restent à arbitrer séparément. | Orientation technique retenue par le propriétaire ; validation pratique non réalisée | `DECISION_MOTEUR_CLIENT_PHASER.md` |
| BASE-14a | Aucun composant tiers n'est cloné, intégré ou exécuté ; aucun prototype ni test pratique n'a été autorisé par ce choix. | Établi | DEC-24 |
| BASE-15 | Aucun développement, prototype, test d'intégration ou import d'assets n'est autorisé à ce stade. | Établi | Plan de phase architecture |

## 3. Principes d'architecture proposés

Ces principes sont des propositions structurantes, pas des choix de produits ou de technologies.

### P-01 — Séparer les règles métier des plateformes

Les règles Pokémon, les états de campagne, les calculs de combat, les captures, les quêtes et l'économie ne doivent pas être dupliqués dans des implémentations différentes pour navigateur et Android. Les adaptateurs de plateforme gèrent les capacités propres au navigateur ou à Android ; ils ne redéfinissent pas les règles du jeu.

**À vérifier :** capacité du moteur candidat à appeler une logique commune et à partager les données/contrats entre Web et APK.

### P-02 — Distinguer contenu statique et état de partie

Les catalogues Pokémon, capacités, objets, cartes, dialogues et définitions de quêtes sont des données de référence versionnées. L'état évolutif d'un profil contient les changements du joueur et de sa campagne. Les deux catégories doivent pouvoir évoluer et être validées séparément.

**À vérifier :** formats d'import, validation de schéma, références stables et migration lors d'une mise à jour du contenu.

### P-03 — Une autorité explicite par catégorie de données

Chaque donnée doit avoir un propriétaire logique et une règle d'autorité. Une interface cliente peut afficher ou préparer une action, mais ne doit pas pouvoir s'attribuer seule une opération sensible qui doit être validée par un service ou par le contexte local autorisé.

**À préciser :** autorité du profil hors ligne, synchronisation, échanges, combats classés/non classés, présence et sessions locales.

### P-04 — Préserver les sauvegardes valides

Une sauvegarde en cours ne doit jamais rendre irrécupérable la dernière version valide. Les écritures critiques doivent prévoir validation, version, intégrité, reprise et gestion des interruptions. Une stratégie « dernière écriture gagne » sans contrôle n'est pas acceptable pour les conflits de profils.

**À vérifier :** garanties réelles du stockage choisi et mécanisme de récupération sur navigateur mobile et Android.

### P-05 — Présence réseau minimale et isolée

La présence d'un autre avatar ne donne pas accès à son état de campagne. Les données répliquées pour la présence doivent être limitées à ce qui est nécessaire à l'affichage et aux interactions sociales autorisées. Les interactions de scénario sont résolues dans le profil de leur initiateur.

**Invariant obligatoire :** un visiteur ne modifie pas les quêtes, dialogues, PNJ, événements, rencontres, inventaires, équipes, Pokémon ou sauvegardes de l'hôte, et inversement.

### P-06 — Transactions sensibles explicites

Échanges, récompenses et autres opérations qui déplacent ou créent des actifs doivent avoir des identifiants d'opération, des contrôles d'autorisation, des règles d'idempotence et des résultats récupérables après déconnexion. Une opération ne doit pas être exécutée deux fois parce qu'un client répète une requête.

**À vérifier :** mécanismes transactionnels et limites de chaque backend candidat.

### P-07 — Architecture observable et récupérable

Les erreurs de chargement, de sauvegarde, de synchronisation et de réseau doivent être identifiables sans exposer les secrets ou données privées. Les opérations doivent produire assez de traces techniques pour diagnostiquer une panne et reprendre proprement.

**À préciser :** politique de journalisation, durée de conservation, données personnelles exclues et outils d'exploitation.

### P-08 — Garder les dépendances remplaçables autant que raisonnablement possible

Les interfaces entre jeu, moteur, identité, stockage cloud et services multijoueur doivent limiter le verrouillage fournisseur. La portabilité n'est pas absolue : son coût doit être comparé au coût et à la complexité d'une solution trop abstraite.

**À arbitrer :** niveau de portabilité acceptable au regard du budget, du temps et de la capacité de maintenance.

## 4. Registre des décisions et questions ouvertes

| ID | Sujet | État actuel | Ce qui manque avant décision |
|---|---|---|---|
| DEC-01 | Moteur/runtime principal | **Phaser + TypeScript : orientation retenue le 22 décembre 2026 ; validation pratique non réalisée.** Cette orientation remplace GDevelop comme référence moteur client. | Prototype limité après achèvement B2–B8 et préparation d'architecture ; GO spécifique requis |
| DEC-02 | Éditeur et workflow de production depuis iPhone | **Workflow de développement distant/cloud avec Phaser : à définir et prouver.** L'iPhone reste l'appareil principal de pilotage ; aucune installation locale des outils n'est présumée. | Vérifier édition, tests, débogage, compilation et publication depuis navigateur/environnement distant ; GO spécifique requis |
| DEC-03 | Backend en ligne | **Nakama : référence provisoire approuvée via DEC-24 ; non validée métier.** L'audit IA2 recommande de comparer aussi Supabase/Firebase par fonction ; il ne sélectionne aucun fournisseur. | Comparaison fonctionnelle identité/stockage/synchronisation/transactions/présence/temps réel/exploitation/coûts ; vérifier Nakama et options de repli sans présumer qu'un SDK fournit les règles métier |
| DEC-04 | Fournisseur d'identité/authentification | Supabase Auth et Firebase Authentication documentés comme candidats, non sélectionnés | Parcours Web/APK, récupération, sécurité, coût et dépendance |
| DEC-05 | Stockage et base de données cloud | Comparaison IA2 disponible ; aucune base sélectionnée | Modèle de données, transactions, sauvegardes, quotas et restauration |
| DEC-06 | Synchronisation multi-appareil | Protocole logique publié dans `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md` : machine d'état, promotion conditionnelle, conflits récupérables, reprise idempotente et cas de conformité ; aucun mécanisme physique choisi | Stockage local/cloud, comparaison optimiste ou bail/fencing, format, rétention, UX de conflit et fonctionnement hors ligne à arbitrer/valider |
| DEC-07 | Autorité des combats en ligne | Deux modèles documentés, non arbitrés : serveur autoritaire ou simulation déterministe vérifiable | Menaces, anti-triche, latence, B1–B8, validation des actions et reconnexion |
| DEC-08 | Transactions d'échange | Contrat détaillé publié dans `POKEMON_TRADE_TRANSACTION_CONTRACT.md` : machine d'état, réservations, double confirmation versionnée, revalidation au commit, atomicité tout-ou-rien et reprise idempotente ; non implémenté | Durées de réservation/offre, auto-échange, règles d'éligibilité P1, rétention, stockage/coordination physique et preuves P5 |
| DEC-09 | Transport temps réel Web/Android | WebRTC et WebSocket documentés comme pistes ; aucun transport choisi | Signalisation, relais éventuels, compatibilité, latence, confidentialité et reconnexion |
| DEC-10 | Présence parallèle | Invariant établi ; primitives de présence documentées ; liste blanche sociale à définir | Champs publiés, fréquence, interpolation, visibilité, rétention et tests d'isolation |
| DEC-11 | Nombre maximal de joueurs par session | Arbitrage propriétaire | Objectif de conception, coût et résultats de charge futurs |
| DEC-12 | Session locale Android par Wi-Fi | Nearby Connections, Wi-Fi Direct et NSD/mDNS documentés comme options ; aucune sélection | Découverte, permissions, appareils/versions, mode hôte et fonctionnement sans Internet |
| DEC-13 | Session locale Bluetooth | Option secondaire ; Web Bluetooth limité et non universel selon l'audit IA2 | API Android, permissions, débit, portée, stabilité et intérêt réel |
| DEC-14 | Jeu hors ligne et mode dégradé | Besoin à préciser | Fonctions autorisées hors ligne, synchronisation différée et conflits |
| DEC-15 | Version minimale Android et navigateurs | Arbitrage propriétaire | Appareils réellement visés et matrice de compatibilité |
| DEC-16 | Seuils de performance et mémoire | Ouvert | Appareils de référence et budgets mesurables |
| DEC-17 | Budget récurrent et plafond de coût | Arbitrage propriétaire | Budget outils, backend, stockage, trafic et maintenance |
| DEC-18 | Politique de confidentialité et visibilité sociale | À concevoir ; audit croisé précise export, suppression, rétention et révocation des installations | Visibilité, invitations, blocage, données de présence, journaux et conservation |
| DEC-19 | Stratégie de migration des sauvegardes | Principe requis, format ouvert ; détails de politique décomposés dans DEC-48 | Schémas, compatibilité descendante, sauvegardes de sécurité et rollback ; voir DEC-48 pour les versions supportées, les données inconnues et les appareils anciens |
| DEC-20 | Cartes, contenu et données régionales | Bloqué par fichiers du propriétaire | Réception du scénario/Pokédex ; ne pas inventer les données |
| DEC-21 | Compatibilité et droits des ressources | À instruire | Provenance, licences, autorisations, formats et usages de distribution |
| DEC-22 | Réutilisation de projets open source | Audit documentaire complémentaire publié ; aucun composant sélectionné ou intégré | Vérifier les versions, licences et dépendances ; comparer GDevelop, Nakama, Colyseus et les références Pokémon avec les contraintes éliminatoires ; aucune réutilisation sans autorisation |
| DEC-23 | Comparaison moteur + backend + temps réel | Comparaison consolidée publiée ; décision de référence désormais consignée en DEC-24 | Suivre les portes de faisabilité et les arbitrages encore ouverts ; aucun POC sans autorisation |
| DEC-24 | Architecture de référence provisoire historique | **Décision du 21 décembre 2026 : GDevelop + Nakama + étude d'adaptation ciblée de Pokémon Showdown.** Cette référence moteur a été remplacée le 22 décembre 2026 par l'orientation Phaser + TypeScript documentée dans `DECISION_MOTEUR_CLIENT_PHASER.md`. Les éléments backend Nakama et étude Showdown ne sont pas automatiquement validés ni annulés : ils restent à comparer séparément. | Ne plus traiter GDevelop comme moteur client retenu. Réconcilier séparément backend, combat, coûts, licences, sécurité et maintenance. Aucun POC sans autorisation spécifique.
| DEC-26 | Arbitrages transversaux (autorité des données, hors ligne, combat, migration, confidentialité, session locale) | Analyse et recommandations conditionnelles publiées dans `OPEN_ARCHITECTURE_DECISIONS_AND_RECOMMENDATIONS.md` ; aucun arbitrage propriétaire effectué. | Recueillir les décisions du propriétaire et décliner les choix dans les contrats ; ne pas confondre recommandations et décisions approuvées.

## 5. Dépendances et ordre de résolution

L'ordre ci-dessous évite de choisir un outil avant de connaître les contraintes qui peuvent l'éliminer.

1. **Consolider les exigences** : contrôler les liens entre spécifications B1–B8, exploration, NET-01 à NET-16 et modules MOD-01 à MOD-17.
2. **Consolider les audits IA2 reçus** : moteur/workflow et faisabilité multijoueur ; exploiter la vérification croisée sans confondre preuve documentaire et test pratique.
3. **Comparer les contraintes éliminatoires** : workflow iPhone, Web mobile, APK, systèmes de jeu, réseau, licence, coûts et maintenance.
4. **Définir une architecture de référence indépendante des fournisseurs** : responsabilités client, noyau de règles, stockage local, services en ligne et flux de données.
5. **Prendre l'orientation Phaser comme référence actuelle du moteur client** : Phaser + TypeScript, avec séparation des systèmes métier. Le backend (dont Nakama) et le moteur de combat (dont l'étude Showdown) restent des décisions séparées et non validées.
6. **Faire arbitrer les compromis encore ouverts** : joueurs/session, hors ligne, versions minimales, budget et Bluetooth.
7. **Préparer les preuves ciblées** avec critères d'acceptation mesurables ; ne pas les exécuter avant autorisation spécifique.
8. **Présenter les résultats et risques au propriétaire** pour validation technique finale.
9. **Seulement après validation technique et GO explicite**, planifier le développement et les tests.

### Dépendances bloquantes

- La sélection du moteur dépend de la faisabilité Web/Android, du workflow de production et de la charge réelle des systèmes Pokémon.
- La sélection du backend dépend des besoins de synchronisation, de transaction, de présence, de combat et de coûts.
- La conception détaillée des données de contenu dépend du scénario et du Pokédex régional.
- Les seuils de performance dépendent des appareils minimaux et du nombre de joueurs ciblé.
- Les POC dépendent d'une présélection argumentée et d'une autorisation spécifique.

## 6. Preuves à exiger avant toute sélection

Une affirmation commerciale ou une simple présence dans une documentation ne prouve pas que le besoin du projet est satisfait.

Pour chaque candidat, la fiche de preuve devra indiquer :
- le besoin et les exigences concernés ;
- la source officielle et sa date/version ;
- la capacité native, le service externe ou le développement spécifique requis ;
- les plateformes et versions couvertes ;
- les limites et conditions d'utilisation ;
- les coûts connus, quotas et dépendances ;
- le statut : confirmé documentairement, partiel, non vérifié, absent ou contradictoire ;
- le test pratique futur nécessaire, son critère de réussite et son autorisation.

Aucun candidat ne peut être déclaré compatible sur la seule base d'une fonctionnalité annoncée si les restrictions de navigateur mobile, d'export Android, de licence ou de plan tarifaire peuvent l'empêcher.

## 7. Points de contrôle spécifiques au multijoueur

Avant de valider une architecture multijoueur, démontrer sur documents puis, après autorisation, par essais que :

1. un compte créé sur Android fonctionne sur navigateur et inversement ;
2. les trois profils maximum restent indépendants et correctement rattachés au compte ;
3. une synchronisation interrompue ne détruit pas la dernière sauvegarde valide ;
4. une même opération d'échange ne peut pas être validée deux fois ;
5. une déconnexion pendant un échange ne crée ni perte ni duplication de Pokémon ;
6. les combats ont une règle d'autorité, de résultat et de reconnexion explicite ;
7. la présence partagée ne réplique pas les états privés de campagne ;
8. le Wi-Fi local Android est étudié indépendamment du réseau Internet ;
9. Bluetooth reste optionnel tant que ses limites et sa valeur ne sont pas démontrées ;
10. les contrôles de sécurité et de confidentialité s'appliquent côté service, et non uniquement dans l'interface cliente.

## 8. Décisions réservées au propriétaire

ChatGPT peut documenter, comparer, relever les risques et recommander une option avec ses preuves. Il ne doit pas décider à la place du propriétaire :
- du moteur/runtime final ;
- du backend et des fournisseurs payants ;
- du budget et du plafond de dépenses ;
- du nombre maximal de joueurs par session ;
- de la version minimale des appareils ;
- du compromis entre fonctionnalités hors ligne et complexité cloud ;
- de l'inclusion du Bluetooth ;
- de l'acceptation d'un workflow nécessitant ponctuellement un ordinateur ;
- de la validation finale de l'architecture ;
- du démarrage du développement et des tests.

## 9. État de la phase au moment de la rédaction

- Architecture logique : documentée, proposition à examiner.
- Modèle compte/profil/sauvegarde : documenté conceptuellement.
- Contrats client/service : documentés conceptuellement.
- Exigences non fonctionnelles et risques : documentés initialement.
- Comparaison initiale des candidats : publiée ; synthèse consolidée `ARCHITECTURE_FINAL_CANDIDATE_REVIEW.md` publiée ; combinaison de référence provisoire approuvée en DEC-24.
- Audit complémentaire des projets open source : publié ; GDevelop et Nakama retenus comme référence provisoire ; Pokémon Showdown retenu uniquement comme candidat à adaptation du simulateur de combat ; aucun code tiers intégré.
- Réconciliation de l'audit IA2 multijoueur : publiée ; aucun fournisseur ni protocole sélectionné.
- Audit IA2 moteur/workflow : publié antérieurement.
- Audit IA2 multijoueur : rapport publié et consulté ; vérification croisée IA2 également publiée et consultée.
- Scénario/Pokédex régional : en attente des fichiers du propriétaire.
- Architecture de référence provisoire : GDevelop + Nakama + candidat Showdown pour la simulation des combats ; approuvée par le propriétaire, non validée techniquement.
- Architecture finale après preuves : non validée.
- Développement, prototypes, tests pratiques et déploiement : non autorisés.

**Prochaine étape de ChatGPT :** décliner DEC-24 dans l'architecture logique et les contrats client/service, en gardant les interfaces suffisamment séparées pour remplacer un candidat si une preuve échoue ; préparer ensuite les critères de validation ciblés. Le scénario/Pokédex régional reste en attente. Aucun POC ni développement avant autorisation spécifique.

---
**Rappel impératif :** DEC-24 est une architecture de référence provisoire approuvée, pas une validation technique finale ni une autorisation de développement. Aucun code, prototype, test pratique, déploiement, achat ou import d'assets n'est autorisé par sa publication.


## 10. Déclinaison technique de DEC-24 — 21 décembre 2026

**DEC-25 — Architecture technique de référence provisoire détaillée**

- **Décision :** décliner GDevelop comme client de jeu, Nakama comme backend candidat, et Pokémon Showdown comme candidat à adaptation derrière un Battle Engine Adapter.
- **Statut :** architecture documentaire détaillée ; non validée par prototype ou test.
- **Frontière essentielle :** Nakama orchestre identité, profils, persistance et services multijoueurs ; le simulateur résout les combats via un adaptateur isolé. Ne pas supposer que le runtime Nakama exécute directement les dépendances Node.js de Showdown.
- **Règle de données :** le simulateur renvoie un résultat structuré ; les services propriétaires valident et appliquent les conséquences persistantes.
- **Règle de portabilité :** contrats métier, données et règles restent séparés des API GDevelop/Nakama/Showdown.
- **Présence parallèle :** seule une liste blanche de données sociales est répliquée ; les campagnes, quêtes, PNJ, rencontres, équipes et inventaires restent individuels.
- **Toujours ouvert :** organisation interne GDevelop, runtime/hébergement de l'adaptateur Showdown, autorité exacte du combat, schéma de stockage, transports, hébergeur, coûts et capacités réelles.
- **Preuves futures :** portes A à E décrites dans `PROVISIONAL_TECHNICAL_ARCHITECTURE.md`.
- **Interdiction maintenue :** aucun clonage, import, code, POC, test pratique, achat ou déploiement sans autorisation distincte.
- **Dépendances en attente :** scénario/Pokédex régional restent à fournir par le propriétaire.

**Prochaine étape documentaire de ChatGPT :** préparer les matrices de validation traçables GDevelop, Nakama et Showdown/B1–B8. Ne lancer aucune preuve pratique sans GO distinct.


## 11. Mise à jour — réception et réconciliation de l'audit multijoueur IA2

**DEC-27 — Audit IA2 multijoueur et vérification croisée**

- **Statut :** livrables reçus et examinés ; alignement conceptuel confirmé, aucune contradiction fondamentale relevée.
- **Sources :** `IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md` et `IA2_MULTIPLAYER_MODEL_CROSSCHECK.md`.
- **Effet :** les exigences compte/profil/appareil/session, synchronisation versionnée, transaction d'échange, autorité de combat, présence isolée et session locale Android sont consolidées dans les documents d'architecture.
- **Précision backend :** Nakama demeure la référence provisoire DEC-24. Supabase et Firebase restent des candidats de comparaison, non des remplacements approuvés.
- **Limites :** aucun fournisseur, protocole, base, transport ou modèle d'autorité n'est sélectionné par IA2 ; aucun service n'a été connecté et aucun test réel n'a été effectué.
- **Missions IA2 :** audit multijoueur et revue indépendante A terminés et consultés. La matrice de traçabilité B reste soumise à un GO distinct et n'est pas lancée.
- **Interdiction maintenue :** aucun POC, développement, intégration ou déploiement n'est autorisé par cet audit.


## 12. Mise à jour — contrat interservices du combat et comparaison backend

**DEC-28 — Frontière interservices du simulateur de combat**

- **Statut :** contrat conceptuel préparé après la revue indépendante IA2 ; non implémenté et non testé.
- **Référence :** `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md`.
- **Invariant :** le runtime TypeScript Nakama ne peut pas héberger directement le simulateur Node.js Showdown ; si Showdown est conservé, son exécution doit être séparée.
- **Exigences ajoutées :** propriétaire unique de l'état vivant par combat, commandes séquencées/idempotentes, authentification service-à-service, résolution non bloquante du chemin temps réel et commit unique du résultat dans le domaine de profil.
- **Toujours ouvert :** topologie du match, service maître, transport, persistance de l'état temporaire, versions, délais, capacité et coût.
- **Comparaison backend :** `ARCHITECTURE_CANDIDATE_COMPARISON_MATRIX.md` enrichie par les résultats IA2 ; Nakama reste la référence provisoire DEC-24, Supabase et Firebase sont des candidats non sélectionnés.
- **Limite :** cette entrée n'autorise aucun code, service, POC, test pratique ou déploiement.

## 13. Mise à jour — traçabilité des cibles techniques et arbitrages propriétaire

**DEC-29 — Cadre de traçabilité des seuils non fonctionnels**

- **Statut :** cadre documentaire créé ; aucune valeur ni aucun arbitrage produit n'est approuvé par cette entrée.
- **Référence principale :** `TECHNICAL_TARGETS_AND_OWNER_ARBITRATIONS.md`.
- **Traçabilité :** `TECHNICAL_REQUIREMENTS_MATRIX.md` relie les dix arbitrages OWNER-TGT-01 à OWNER-TGT-10 aux exigences NFR, NET, SAVE et PERF concernées.
- **Principe :** le propriétaire décide des objectifs de produit (appareils, qualité attendue, tailles, nombre de participants, budget, hors ligne, sessions locales, rétention et confidentialité). Les mesures techniques caractérisent ensuite les candidats ; elles ne décident pas seules des objectifs.
- **Conséquence :** aucune cible chiffrée ne doit être inventée. Les résultats futurs devront préciser appareil, navigateur/version, scénario, réseau, méthode et répétitions, puis être soumis à approbation.
- **Toujours ouvert :** appareils/navigateurs minimaux, fluidité, taille, capacité, budget, périmètre hors ligne/local, rétention et préférences de confidentialité.
- **Limite :** DEC-29 ne modifie pas DEC-24/DEC-25, ne valide aucun candidat et n'autorise ni benchmark, POC, test, développement, achat ou déploiement.

## 14. Mise à jour — matrice des responsabilités et frontières par domaine

**DEC-30 — Frontières logiques des domaines**

- **Statut :** responsabilités conceptuelles consolidées ; aucun fournisseur, protocole ou runtime final n'est sélectionné par cette entrée.
- **Référence :** `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md`.
- **Alignement :** compte/identité, profils, campagne, sauvegarde/synchronisation, contenu, échange, combat/simulateur, présence, session locale et sécurité sont distingués par propriétaire logique, rôle client, rôle service et interdictions.
- **Invariants rappelés :** un propriétaire logique par donnée persistante ; transaction atomique pour les échanges ; résultat de combat appliqué au plus une fois ; simulateur sans écriture directe dans les profils ; présence sans état privé de campagne ; hôte local sans privilège persistant.
- **Toujours ouvert :** fournisseurs, autorités d'exécution précises, transport, topologie du combat, persistance du simulateur, Wi-Fi/Bluetooth, capacité, budget et politique de rétention.
- **Limite :** DEC-30 est documentaire. Aucun schéma de base/API, code, service, POC, test pratique ou déploiement n'est créé ou autorisé.

## 15. Mise à jour — recommandation sur l'autorité des combats en ligne

**DEC-31 — Modèle d'autorité des combats en ligne (recommandation non approuvée)**

- **Statut :** recommandation documentaire soumise au propriétaire ; aucune décision finale n'est prise à sa place.
- **Référence :** `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md`.
- **Recommandation :** serveur autoritaire pour les combats en ligne officiels, compétitifs ou récompensés.
- **Répartition proposée :** Nakama candidat pour identité/admission/coordination ; Battle Authority logique unique pour l'état vivant, l'ordre, le RNG et la résolution ; service de profil pour vérifier et appliquer les conséquences persistantes au plus une fois.
- **Condition Showdown :** si Showdown est retenu, son exécution se fait dans un service Node.js séparé qui porte l'autorité du match ; Nakama ne constitue pas une seconde autorité de simulation.
- **Sessions locales :** l'hôte Android éventuel est traité séparément ; aucun résultat local non vérifiable ne doit attribuer de récompense compétitive ni modifier un classement.
- **Toujours ouvert :** approbation propriétaire, simulateur, topologie physique, transport, journal/snapshot et reprise, délais/abandons, politique de récompenses, traces et rétention, capacité et coût.
- **Limite :** DEC-31 n'approuve pas définitivement ce modèle et n'autorise aucun code, service, POC, test pratique, benchmark, intégration ou déploiement.


## 16. Arbitrages propriétaires issus des revues P2.07 et P2.10 — 21 décembre 2026

Les éléments ci-dessous sont des questions à soumettre au propriétaire. Les exigences de sécurité conceptuelles sont documentées, mais aucun seuil, facteur, délai ou comportement produit n'est décidé par ChatGPT.

| ID | Sujet | Proposition / état documentaire | Décision attendue du propriétaire |
|---|---|---|---|
| DEC-32 | Preuve renforcée pour liaison d'identité et nouvel appareil | Le contrat exige une preuve récente, confirmation indépendante lorsque disponible, notification et possibilité d'annulation ; aucun facteur n'est choisi. | Facteurs acceptés, niveau de preuve, canaux de confirmation et exceptions. |
| DEC-33 | Récupération de compte | Le flux conceptuel est documenté dans ACCOUNT_RECOVERY_AND_IDENTITY_LINKING_FLOW.md ; méthodes et durées ouvertes. | Facteurs de récupération, nombre de preuves, notifications, délai de sécurité et traitement des sessions existantes. |
| DEC-34 | Anti-énumération et limitation de débit | Réponses publiques résistantes à l'énumération et contrôles anti-abus exigés ; aucun seuil chiffré inventé. | Seuils, fenêtres, stratégie de défi et politique de déblocage, après mesure. |
| DEC-35 | Révocation et sessions en cours | Point de linéarisation documentaire défini au commit durable ; mécanisme et propagation physique restent à concevoir. | Délai maximal acceptable, durées de session et exceptions hors ligne. |
| DEC-36 | Accès support / break-glass | Accès just-in-time, temporaire, motivé, limité et audité ; aucun accès permanent général implicite. | Support autorisé, périmètre de contenu privé, approbation et procédure d'urgence. |
| DEC-37 | Version minimale client par opération | Exigence de politique de compatibilité ajoutée au contrat ; aucun seuil ni calendrier fixé. | Versions minimales, période de dépréciation et opérations autorisées pour clients obsolètes. |
| DEC-38 | Cycle de vie des profils et quota de trois | Machine d'états et table de comptabilisation obligatoires ; le complément `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md` décrit les états candidats de suppression, le fencing et les opérations en vol. | Quels états (suppression en cours, archive, récupération) consomment une place et quand elle est libérée ; rétractation et restauration éventuelles. Voir DEL-01, DEL-03 et DEL-05. |
| DEC-39 | Rétention des journaux et statuts d'idempotence | Minimisation, intégrité et audit d'accès exigés ; le complément `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md` distingue données de campagne, traces, transactions, présence, sauvegardes d'infrastructure et objets temporaires. Durées non fixées. | Durées par catégorie, accès, export, exceptions, purge des sauvegardes et suppression. Voir DEL-04, DEL-07 et DEL-12. |
| DEC-40 | Niveaux adaptatifs des Primas près du niveau 100 | **Résolu par la décision propriétaire déjà publiée dans B1 §5.1, §5.3 et §9 (20 décembre 2026) : cinq Pokémon à min(100, N + 2), sixième à min(100, N + 3).** BA-07 ne reste plus ouvert ; le contrat Battle Authority et le catalogue CR-10 doivent refléter cette source approuvée. | Aucun arbitrage de formule restant ; vérifier uniquement que les implémentations futures respectent les fixtures de frontière N=97 à 100. |

**Sources :** IDENTITY_PROFILE_REVIEW_REMEDIATION_LOG.md, ACCOUNT_RECOVERY_AND_IDENTITY_LINKING_FLOW.md, BATTLE_AUTHORITY_REVIEW_REMEDIATION_LOG.md et BATTLE_AUTHORITY_DETAILED_CONTRACT.md.

Aucune décision de ce tableau n'est réputée prise par sa publication. Les arbitrages seront présentés au propriétaire de manière groupée lorsque les documents P2 seront suffisamment consolidés.


## 17. Mise à jour documentaire DEC-06 — protocole de synchronisation

Le protocole `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md` formalise les garanties logiques de synchronisation. Il ne sélectionne pas la stratégie physique de coordination des écritures : comparaison optimiste seule, bail ou mécanisme équivalent restent à comparer. Le contrôle de parenté et la promotion conditionnelle restent obligatoires quel que soit le choix. Aucun seuil, fournisseur, stockage ou délai n'est décidé par cette mise à jour.


## 18. DEC-41 — Priorité d'étude et recommandation d'utilisation de DreamMist

- **Orientation propriétaire :** DreamMist (https://dreammist.games) est très fortement recommandé comme projet externe à réutiliser pour les tâches orientées réalisation, afin de faciliter le développement.
- **Condition préalable :** vérifier la source canonique, la licence, la maintenance, les capacités réelles, les extensions, la compatibilité navigateur/mobile/iPhone, l'export Android, les données/sauvegardes, les systèmes de jeu et les frontières d'intégration.
- **Analyse seule :** DreamMist n'est pas requis pour les tâches d'analyse documentaire, de comparaison, de revue d'architecture ou de sécurité ; ces travaux doivent rester indépendants.
- **Relation avec DEC-24/DEC-25 :** DreamMist n'annule pas automatiquement la référence provisoire GDevelop + Nakama + candidat Showdown. L'audit doit établir s'il peut remplacer GDevelop, le compléter, remplacer certains modules, ou ne pas être retenu.
- **Statut :** priorité d'étude/recommandation forte, mais intégration non décidée et faisabilité non prouvée. La décision finale appartient au propriétaire.
- **Interdiction maintenue :** aucun clonage, import, code, POC, test, achat ou déploiement n'est autorisé par DEC-41 ; GO distinct requis.
- **Audit indépendant :** voir `docs/coordination/EXTERNAL_AI_TECHNICAL_AUDIT_BRIEF.md`.


## 8. Revue externe et suivi des options moteur

Le rapport externe du 21 décembre 2026 et sa réconciliation sont consignés dans [docs/audits/EXTERNAL_AUDIT_2026-12-21_REVIEW_AND_ACTION_REGISTER.md](../audits/EXTERNAL_AUDIT_2026-12-21_REVIEW_AND_ACTION_REGISTER.md).

### DEC-42 — Statut de DreamMist et options de réutilisation après audit externe

- **Statut :** à instruire ; aucune adoption finale ni autorisation de POC.
- **Constat :** l'auditeur considère DreamMist utile pour prototyper cartes et récit, mais insuffisant tel quel pour les règles modernes, Méga-Évolution/Primo-Résurgence, échanges, PvP et monde partagé. Les commandes tactiles en jeu et l'APK ne sont pas démontrés dans le rapport.
- **Options à comparer :**
  1. DreamMist hébergé, limité à la validation de cartes/récit/confort mobile ;
  2. fork DreamMist avec remplacement du combat et ajout des services réseau nécessaires ;
  3. GDevelop + Nakama + Showdown comme composants séparés, avec construction des cartes/événements/interface.
- **Principe :** ne pas empiler DreamMist et GDevelop pour remplir le même rôle sans frontière d'architecture justifiée.
- **Vérifications obligatoires :** dépôt source et licence AGPL-3.0 alléguée, obligations de publication du code modifié hébergé, droits distincts des assets, état de maintenance, limites réelles de cartes, formats/export, sauvegarde, tactile en jeu, mobile, Android, compatibilité du moteur de combat et intégration réseau.
- **Porte de décision :** comparaison documentaire en P4 ; toute preuve pratique relève de P5 et nécessite un GO explicite du propriétaire.
- **Limite :** les chiffres de commits/étoiles/forks et les limites de DreamMist cités dans le PDF sont des observations datées du rapport, pas des métriques actuelles garanties.

DEC-42 ne remplace pas DEC-24/DEC-25 et ne rend pas GDevelop, Nakama, Showdown ou DreamMist définitivement sélectionnés.

## 19. Complément de décision — suppression, rétention et récupération des données

Référence documentaire : `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md`.

Le complément décline les zones déjà ouvertes par DEC-06, DEC-38 et DEC-39. Il ne crée pas de décision propriétaire supplémentaire et ne transforme pas ses identifiants DEL en décisions approuvées.

- **DEC-06 — synchronisation :** toute promotion doit respecter l'état de suppression et le fencing du profil ; une candidate retardée ne peut pas devenir tête après suppression.
- **DEC-38 — cycle de vie du profil :** la suppression, la récupération, l'archivage éventuel et la comptabilisation du quota doivent être arbitrés ensemble.
- **DEC-39 — rétention :** les durées et exceptions doivent être décidées par catégorie, en séparant contenu de campagne, traces minimales, transactions, présence, sauvegardes d'infrastructure et objets temporaires.
- **DEL-01 à DEL-12 :** questions de cadrage proposées dans le document de suppression ; elles restent non approuvées et ne remplacent pas les DEC du présent registre.

**Limites :** aucun délai, mécanisme physique, procédure juridique, méthode d'effacement ou droit de récupération n'est choisi. Aucun code, test, POC ou déploiement n'est autorisé.


## 20. Arbitrages propriétaire — persistance et synchronisation

Référence : [PERSISTENCE_SYNC_OWNER_DECISION_BRIEF.md](PERSISTENCE_SYNC_OWNER_DECISION_BRIEF.md).

| ID | Sujet | État | Décision attendue |
|---|---|---|---|
| DEC-43 | Expérience joueur lors d'un conflit de synchronisation | Options A/B/C documentées ; aucune option approuvée. | Choix guidé, branche secondaire en attente ou résolution assistée limitée ; présentation des différences et retour arrière. |
| DEC-44 | Politique hors ligne et reprise multi-appareils | Options A/B/C documentées ; aucune option approuvée. | Activités autorisées/interdites hors ligne, concurrence inter-appareils et règles de reprise. |
| DEC-45 | Conservation des révisions de campagne | Options A/B/C documentées ; aucune durée ni limite approuvée. | Fenêtre, jalons protégés, branches concurrentes et exceptions. À coordonner avec DEC-39. |
| DEC-46 | Conservation des clés d'idempotence/statuts | Options A/B/C documentées ; aucune durée approuvée. | Durée par catégorie, preuve minimale, statut après expiration et cohérence avec suppression. |
| DEC-47 | Autorité après restauration d'infrastructure | Options A/B/C documentées ; aucune autorité technique approuvée. | Registre séparé, journal durable ou restauration isolée ; critère de réouverture. |
| DEC-48 | Compatibilité des migrations de sauvegarde | Options A/B/C documentées ; aucune politique de versions approuvée. | Migration directe, étapes intermédiaires ou refus conservatoire ; versions supportées. |

Ces arbitrages complètent DEC-06, DEC-38 et DEC-39 sans les remplacer. Ils ne modifient aucun invariant de sécurité déjà publié. Aucune option ne devient une décision propriétaire par sa seule inscription au registre. Aucun test, POC ou implémentation n'est autorisé.
