# Matrice des exigences techniques — consolidation

Date : 21 décembre 2026  
Projet : Pokémon Sunset Arise  
Statut : exigences documentées à confronter à l'architecture de référence provisoire GDevelop + Nakama + candidat Showdown et à ses capacités réelles.  
La référence provisoire est approuvée, mais aucun développement ni test d'intégration n'a été effectué.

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
| BATTLE-08 | Les combats des Primas l'Arena doivent gérer une équipe adverse de six Pokémon et la rencontre spéciale 3 contre 3 : le joueur apporte six Pokémon, trois sont sélectionnés aléatoirement selon B1 ; les cinq premiers membres du champion sont à min(100, N + 2), le sixième à min(100, N + 3). | B1, § formats spéciaux et niveaux adaptatifs. | Documenté ; sélection et adaptation à concevoir | Tests de sélection, ordre, niveaux et plafond 100. |
| BATTLE-09 | Les Dominants doivent respecter leur formule de niveau min(100, N + 10 + rang), leur déclenchement après interaction directe, l'interdiction de capture/fuite/objets de soin, l'immunité aux statuts principaux et leur renforcement unique à 50 % de PV ou moins. | B1 §5.2 ; B2 §1.4 et règles de rencontre ; B5. | Documenté ; paramètres par Dominant dépendants du scénario | Tests de seuil, déclenchement unique, immunités, restrictions et allié. |
| BATTLE-10 | La capture directe hors combat doit être un flux indépendant, sans facteur PV/statut, fondé sur l'espèce, le niveau, la Ball et le bonus temporaire du Parfum mesuré en pas. | B2 §5 ; B6. | Facteurs documentés ; formule et coefficients numériques à définir | Tests de probabilité et limites après définition de la formule. |
| BATTLE-11 | Le Multi Exp personnalisé doit donner 100 % de l'expérience individuelle normale aux participants et répartir une enveloppe fixe de 60 % entre les Pokémon restés en réserve ; les réservistes ne reçoivent pas d'EV. | B4 §2.2. | Documenté ; calculs et arrondis à tester | Tests avec 0 à 5 réservistes, K.-O., remplacements et EV. |
| BATTLE-12 | La Téracristallisation doit être absente des systèmes, interfaces, données de rencontre et règles ; elle ne doit pas être activable par un format Showdown standard. | Décision de conception et spécification Méga-Évolution. | Documenté | Revue des formats et tests de refus lors d'une future validation autorisée. |
| BATTLE-13 | Méga-Évolution et Primo-Résurgence doivent coexister selon leurs règles distinctes : Méga-Évolution soumise au dispositif/gemme et à la limite du Dresseur ; Primo-Résurgence automatique à l'entrée avec l'orbe correspondant et indépendante de cette limite. | Spécifications Méga-Évolution et Primo-Résurgence. | Documenté ; compatibilité du simulateur à vérifier | Tests de forme, ordre d'activation, objets, talents et coexistence. |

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
| SAVE-04 | La solution de stockage doit tenir compte des limites et politiques de conservation du navigateur mobile ; le parcours d'export/import doit préserver la provenance, l'intégrité, la compatibilité, l'autorisation de la cible et la dernière révision valide. | Cible Web mobile ; `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§14.1–14.12 ; `CLIENT_SERVICE_CONTRACTS.md` §29. | Documenté conceptuellement ; format, chiffrement, expiration éventuelle, duplication et validation sur moteur/appareil restent ouverts. | Vérifier persistance navigateur, export non synchronisé, import mauvaise cible, anti-rejeu, contenu falsifié, suppression/fencing et migration. |
| SAVE-05 | Les données sauvegardées doivent être versionnées afin de permettre une évolution contrôlée des formats. | Exigence d'ingénierie à concevoir. | À concevoir | Tests de migration et de compatibilité de versions. |

## 6. Interface, ressources et performances

| ID | Exigence | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| UI-01 | L'interface doit être utilisable au tactile et adaptée aux tailles d'écran mobiles. | Cible iPhone/Android. | À concevoir / À valider sur appareil | Tests de navigation, commandes et lisibilité. |
| UI-02 | Les ressources graphiques, animations et sons doivent être chargés dans des formats adaptés au moteur retenu ; la compatibilité ne doit pas être présumée. | Audits généraux des ressources. | À concevoir | Import d'essai et contrôle visuel/technique autorisés ultérieurement. |
| PERF-01 | Le jeu doit maîtriser mémoire, taille des ressources, temps de chargement et fluidité sur appareils mobiles. | Cible Web/Android. | À concevoir / À valider sur appareil | Profilage sur appareils représentatifs. |
| PERF-02 | Les systèmes de monde vivant (Pokémon visibles, météo, événements et animations) doivent pouvoir fonctionner sans dégrader l'exploration. | Spécification exploration. | À concevoir | Mesures de performance avec scènes représentatives. |

## 7. Portes de validation et interdictions

- GDevelop est le moteur/client de référence provisoire approuvé ; la capacité réelle et la validation technique restent à démontrer.
- DreamMist reste un candidat à évaluer, pas une décision.
- Cette matrice est une extraction initiale, pas une certification de faisabilité.
- Les lignes « dépend du scénario/Pokédex » attendent les fichiers du propriétaire.
- Les lignes « à valider sur moteur/appareil » nécessitent un candidat et une autorisation de preuve de concept.
- Aucun code, prototype, import d'assets ou test d'intégration n'est autorisé par cette matrice.
- Le développement ne commencera qu'après validation explicite de l'architecture et GO du propriétaire.
---

## Extension — exigences comptes, cloud et multijoueur (21 décembre 2026)

Statut : besoins exprimés et documentés ; architecture et faisabilité non validées. Les identifiants ci-dessous complètent la matrice existante.

| ID | Domaine | Exigence vérifiable attendue | Priorité | Dépendance / statut |
|---|---|---|---|---|
| NET-01 | Compte multiplateforme | Un compte créé depuis l'APK peut se connecter au navigateur, et inversement. | Haute | Authentification commune ; à étudier |
| NET-02 | Profils | Le compte donne accès à un maximum de trois profils de partie indépendants ; compte, profil et appareil ont des identifiants distincts. | Haute | Modèle d'identité/profil à définir |
| NET-03 | Progression multi-appareil | Un profil peut retrouver une progression cohérente sur un autre appareil après authentification et synchronisation. | Haute | Cloud, versionnement et conflits à définir |
| NET-04 | Intégrité de sauvegarde | Une synchronisation interrompue ou conflictuelle ne détruit jamais la dernière sauvegarde valide. | Haute | Autorité et stratégie de reprise à définir |
| NET-05 | Échanges en ligne | Les joueurs peuvent échanger des Pokémon depuis les clients compatibles, y compris navigateur ; transactions atomiques, sans duplication ni perte. | Haute | Service autoritaire à étudier |
| NET-06 | Combats en ligne | Les joueurs peuvent lancer et terminer des combats en ligne depuis navigateur et Android ; les résultats officiels/récompensés sont validés par une autorité serveur unique. | Haute | Modèle serveur autoritaire recommandé dans BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT ; arbitrage propriétaire, moteur, transport et règles de déconnexion ouverts |
| NET-07 | Session locale Android | Un joueur Android peut héberger une session locale rejoignable par d'autres appareils compatibles. | Moyenne/haute | Wi-Fi local prioritaire à étudier |
| NET-08 | Bluetooth local | La possibilité d'héberger/rejoindre via Bluetooth est évaluée séparément ; aucune compatibilité n'est présumée. | Optionnelle | Étude de faisabilité |
| NET-09 | Présence dans le monde | Les avatars des joueurs d'une session partagée sont visibles et leurs données de présence se synchronisent. | Haute | Session réseau et réplication minimale |
| NET-10 | Isolation des campagnes | Chaque joueur conserve son scénario, ses quêtes, dialogues, PNJ, événements, rencontres, Pokémon, inventaire, équipe et sauvegarde. | Critique | Invariant d'architecture |
| NET-11 | Interactions privées | Les interactions de campagne d'un joueur ne déclenchent ni ne modifient la progression narrative de l'autre joueur, même dans un espace visuellement partagé. | Critique | Isolation par profil/contexte |
| NET-12 | Interactions partagées | Seules les interactions sociales explicitement autorisées (ex. présence, emotes, échange ou défi accepté) sont communes. | Haute | Règles de consentement à définir |
| NET-13 | Sécurité | Authentification, autorisation, communications protégées, validation des opérations sensibles et prévention du rejeu/double exécution. | Critique | Backend et modèle de menace à étudier |
| NET-14 | Déconnexion | Une déconnexion pendant présence, échange, combat ou synchronisation suit des règles explicites et préserve les profils. | Haute | Résilience et reprise |
| NET-15 | Confidentialité | La présence, les invitations et les données de compte/profil ont des règles de visibilité et d'accès contrôlées. | Haute | Politique de confidentialité à définir |
| NET-16 | Compatibilité commune | Échanges, combats et comptes reposent sur des interfaces utilisables par navigateur et APK, sans logique métier dupliquée par plateforme. | Haute | Architecture multiplateforme |

### Invariant de conception — « Présence parallèle »

Le monde peut afficher plusieurs avatars, mais chaque joueur continue de résoudre sa propre campagne. Le partage de présence ne partage pas l'état narratif. Quêtes, dialogues, PNJ, déclencheurs, événements, rencontres, inventaires, équipes, Pokémon et sauvegardes sont isolés par profil. Une interaction avec un élément de campagne est traitée dans le contexte du joueur qui l'effectue ; elle n'altère pas l'état de l'autre. Les actions communes doivent être explicitement conçues et autorisées.

### Questions de faisabilité à comparer entre candidats

- Support des clients Web et Android pour les connexions en ligne et la reconnexion.
- Besoin et possibilités d'un backend indépendant du moteur : comptes, authentification, profils, stockage cloud, échanges, combats et présence.
- Modèle d'autorité serveur et transactions atomiques pour les opérations sensibles.
- Synchronisation multi-appareil, gestion des conflits et fonctionnement hors ligne/dégradé.
- Sessions locales Android par Wi-Fi ; contraintes de découverte et de réseau.
- Bluetooth : API, permissions, compatibilité, limites de débit et restrictions Android.
- Coûts, quotas, hébergement, sécurité, confidentialité et maintenance.

Aucun fournisseur, protocole, moteur ou backend n'est choisi. Les tests de preuve de concept restent interdits avant validation de l'architecture et autorisation explicite.


## 8. Précisions de traçabilité — règles de combat

Les lignes BATTLE-08 à BATTLE-13 détaillent des exigences qui étaient auparavant regroupées dans BATTLE-01 à BATTLE-07. Elles ne changent pas les décisions de gameplay : elles rendent explicites les comportements qui devront être pris en charge par les données de rencontre, le domaine de combat ou l'adaptateur du simulateur. Les paramètres individuels des Dominants et les contenus de rencontres restent dépendants des fichiers du propriétaire.

**Limite :** cette consolidation est documentaire. Elle ne prouve pas que GDevelop, Nakama ou Pokémon Showdown satisfont ces exigences et n'autorise aucun test ou développement.


## 9. État de faisabilité documentaire après l'audit IA2

L'audit IA2 `IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md` et sa vérification croisée `IA2_MULTIPLAYER_MODEL_CROSSCHECK.md` précisent le niveau de faisabilité des exigences NET-01 à NET-16. Cette lecture ne transforme pas les exigences en fonctions réalisées.

| Exigences | État issu de l'audit documentaire | Conséquence pour la conception |
|---|---|---|
| NET-01 — Compte multiplateforme | Capacités d'authentification Web/Android documentées ; parcours Sunset Arise non testé | Comparer Auth Supabase/Firebase et référence Nakama ; prévoir récupération et liaison de comptes |
| NET-02 — Trois profils | Règle métier non fournie automatiquement par les fournisseurs | Contrôle backend atomique, y compris demandes concurrentes |
| NET-03/04 — Synchronisation et intégrité | Partiel ; aucune solution ne garantit seule une synchronisation de campagne sans conflit | Révisions, comparaison parent/tête, sauvegarde valide, récupération et conflits explicites |
| NET-05 — Échanges | Transactions de base possibles ; opération métier non fournie prête à l'emploi | Service autoritaire, tout-ou-rien, idempotence, réservation et reprise |
| NET-06 — Combats | Transport documenté ; recommandation d'autorité serveur unique formulée ; conformité B1–B8 non validée | Arbitrage propriétaire requis ; ne pas accepter un résultat déclaré par le client ; domaine de profil commit au plus une fois |
| NET-07/08 — Session locale et Bluetooth | Options Android documentées ; compatibilité réelle à tester ; Bluetooth navigateur limité | Wi-Fi prioritaire à étudier ; Bluetooth reste optionnel et ne doit pas être promis entre APK et navigateur |
| NET-09 à NET-12 — Présence et isolation | Primitives sociales disponibles ; isolation métier à concevoir | Liste blanche côté service ; commandes sociales distinctes des commandes de campagne |
| NET-13 à NET-16 — Sécurité, reprise, confidentialité et interfaces communes | Capacités partielles et exigences applicatives encore à définir | Autorisations côté service, idempotence, cycle de vie des données, contrats communs et tests négatifs ultérieurs |

**Précautions spécifiques aux candidats :**
- Firestore documente une politique « dernière écriture gagnante » pour des écritures concurrentes d'un même document ; ne pas l'utiliser seule pour la progression de campagne.
- Les transactions Realtime Database en attente ne sont pas conservées à travers un redémarrage ; elles ne remplacent pas un journal transactionnel métier.
- Supabase fournit PostgreSQL/Auth/RLS/Realtime mais la synchronisation offline et la résolution de conflits doivent être conçues.
- Nearby Connections est une piste native Android ; elle ne garantit pas la participation d'un navigateur Web.
- WebRTC et WebSocket sont des options de transport, pas une autorité de combat ni une solution métier complète.

**Statut général :** audit documentaire terminé ; aucun fournisseur, protocole ou transport sélectionné par IA2 ; aucun service connecté, test, prototype ou POC réalisé. Chaque ligne NET reste à valider dans le produit après autorisation distincte.

## 10. Traçabilité des cibles techniques et arbitrages propriétaire

Le document `TECHNICAL_TARGETS_AND_OWNER_ARBITRATIONS.md` devient la référence pour distinguer les décisions produit des mesures techniques futures. La table ci-dessous relie ces arbitrages aux exigences existantes afin d'éviter les seuils isolés ou contradictoires.

| Arbitrage | Exigences principalement concernées | Ce que la décision débloque | Ce qu'elle ne prouve pas |
|---|---|---|---|
| OWNER-TGT-01 — Appareils minimaux | NFR-PLAT-01 à 06, NFR-PERF-01 à 05, PERF-01/02 | Matrice d'appareils de référence et priorités de compatibilité | Que le moteur tient les performances sur ces appareils |
| OWNER-TGT-02 — Navigateurs | NFR-PLAT-01, 02, 05 | Matrice de navigateurs et versions à examiner | Compatibilité réelle de toutes les fonctions |
| OWNER-TGT-03 — Fluidité | NFR-PERF-01 à 05, NFR-STAB-02 | Objectifs de qualité à mesurer | FPS ou stabilité réels avant benchmark autorisé |
| OWNER-TGT-04 — Taille/installation | NFR-ASSET-01 à 05, NFR-PLAT-03, PERF-01 | Enveloppes produit pour Web, mises à jour et APK | Taille réelle des builds et ressources |
| OWNER-TGT-05 — Multijoueur | NFR-NET-01 à 10, NET-05 à 12, NFR-ARCH-01 à 09 | Scénarios de capacité par type de session | Capacité simultanée, latence ou coût réel |
| OWNER-TGT-06 — Budget | NFR-MAINT-07, RISK-08, RISK-15 | Plafond de dépense et compromis d'exploitation | Facture réelle sous charge de production |
| OWNER-TGT-07 — Hors ligne | NFR-DATA-04 à 07, NFR-OFF-01 à 03, SAVE-01 à 05 | Périmètre fonctionnel hors connexion et reprise attendue | Persistance effective de chaque navigateur/moteur |
| OWNER-TGT-08 — Session locale Android | NFR-NET-07/08, NET-07/08, NFR-SEC-10 | Périmètre minimal et contraintes d'usage local | Interopérabilité, découverte ou stabilité Wi-Fi/Bluetooth |
| OWNER-TGT-09 — Conservation/récupération | NFR-DATA-01 à 07, NFR-MAINT-06, SAVE-03 à 12 | Politique de rétention et objectifs de récupération | Durées et coûts réels de restauration |
| OWNER-TGT-10 — Confidentialité sociale | NFR-NET-10, NFR-SEC-07 à 10, NET-10 à 15 | Valeurs par défaut de visibilité et règles sociales | Sécurité effective sans revue et tests autorisés |

### Règles de traçabilité

- Une décision propriétaire doit référencer les exigences qu'elle influence ; elle ne les valide pas automatiquement.
- Une exigence « à mesurer » reste dans cet état tant qu'une preuve reproductible n'a pas été produite.
- Une mesure ne peut pas être transformée en seuil accepté sans approbation explicite du propriétaire.
- Si une décision modifie le périmètre, les exigences et les contrats concernés doivent être révisés ensemble.
- Les identifiants OWNER-TGT ne sont pas des décisions prises : ils sont des questions structurées encore ouvertes.

**Statut :** consolidation documentaire uniquement ; aucun seuil, appareil, navigateur, budget ou nombre de joueurs n'est approuvé par cette table. Aucun test ni POC n'a été exécuté.

## 11. Traçabilité croisée contrats et persistance

Le document `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` relie individuellement NET-01 à NET-16 et SAVE-01 à SAVE-12 aux sections des contrats client/service et du cycle de vie des données.

Les écarts documentaires encore ouverts sont explicités :
- SAVE-02 : les moments sûrs de sauvegarde dépendent des états de jeu et du scénario ;
- SAVE-04 : le parcours conceptuel export/import et récupération est détaillé dans PERSISTENCE §§14.1–14.12 ; provenance, état non synchronisé, limites des copies externes, autorisation de cible, anti-rejeu et validation métier sont précisés ; API, format, chiffrement, expiration éventuelle, duplication et tests sur navigateur restent ouverts ;
- NET-06 : une recommandation serveur autoritaire et une frontière de commit de résultat sont documentées ; approbation propriétaire, moteur, topologie, reprise et règles de déconnexion restent ouverts ;
- NET-09/NET-12 : les règles détaillées de présence, visibilité, blocage, invitations et expiration restent à arbitrer ;
- NET-13/NET-15 : modèle de menace, gestion des secrets, journaux et durées de conservation restent à préciser.

**Statut :** correspondances documentaires établies ; aucune exigence n'est déclarée implémentée ou testée. Les mesures et validations restent soumises à GO spécifique.


## 12. Exigences SAVE-06 à SAVE-12 — suppression, rétention et anti-résurrection

Ces exigences complètent SAVE-01 à SAVE-05 sans modifier leur portée. Leur source fonctionnelle et leur cycle logique sont détaillés dans `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md`. Les exigences sont des garanties attendues, pas une politique juridique ou un choix de mécanisme.

| ID | Exigence vérifiable attendue | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| SAVE-06 | Les demandes de suppression de compte, de profil et de révocation d'installation doivent avoir des portées et effets distincts ; la suppression ciblée ne doit jamais affecter un profil voisin ou un autre compte. | Modèle compte/profil, matrice de domaines §8, complément suppression §§2–4. | Documenté conceptuellement ; règles de récupération et quota à arbitrer. | Tests croisés de portée, propriété et isolation ; profil actif/archivé/supprimé comptabilisé selon décision approuvée. |
| SAVE-07 | Une suppression acceptée doit établir une frontière durable qui interdit les nouvelles mutations et promotions non autorisées ; les opérations en vol sont réconciliées selon leur point de commit et leur domaine propriétaire. | Complément suppression §§3 et 5 ; protocole cloud sync §11. | Garantie logique candidate ; fencing physique non choisi. | Tests de course suppression/upload/promotion, import, migration, échange, résultat de combat et événement retardé. |
| SAVE-08 | L'inventaire de suppression couvre tête, historiques, branches divergentes, candidates, transferts partiels, événements, curseurs, snapshots, caches et dérivés rattachés au profil. Le nettoyage des orphelins ne doit pas supprimer une donnée encore référencée ou appartenant à autrui. | Complément suppression §§6–7. | Documenté conceptuellement ; inventaire technique et collecte à concevoir. | Tests d'inventaire complet, références croisées, reprise idempotente et absence de suppression croisée. |
| SAVE-09 | Les données de campagne, traces minimales, transactions, présence, sauvegardes d'infrastructure et objets temporaires doivent avoir des politiques de rétention distinctes et des exceptions limitées par finalité et accès. | Complément suppression §7 ; DEC-39 ; OWNER-TGT-09. | Catégories documentées ; durées et exceptions non décidées. | Revue de conformité de la matrice de rétention, des rôles d'accès, de la purge et de la restauration après incident. |
| SAVE-10 | Les limites des copies locales hors ligne et des exports déjà téléchargés doivent être présentées honnêtement ; le service ne doit pas prétendre effacer à distance un appareil inaccessible ou un fichier déjà livré. | Complément suppression §§4.2, 7 et 8 ; persistance §14.9 ; client/services §29.1. | Documenté conceptuellement ; UX et comportement client à concevoir. | Vérifier messages, parcours d'export, révocation et synchronisation au retour en ligne. |
| SAVE-11 | Le traitement d'une demande de suppression doit être idempotent, consultable et distinguer blocage des accès, suppression logique, exceptions de rétention et purge physique différée. | Complément suppression §9 ; contrats d'opérations durables. | Documenté conceptuellement ; contrat d'opération et statuts définitifs à concevoir. | Répétition avec même identifiant, réponse perdue, reprise partielle et consultation du statut sans double effet. |
| SAVE-12 | Aucune synchronisation, restauration, migration, outbox ou candidate retardée ne peut réactiver un profil après son point de fencing ; les identifiants de profil supprimés ne doivent pas être réutilisés sans décision explicite. | Complément suppression §§5 et 8 ; protocole cloud sync §11. | Invariant candidat ; mécanisme anti-résurrection et politique d'identifiant à arbitrer. | Tests de rejeu d'anciennes commandes/révisions et de restauration depuis sauvegarde d'infrastructure après suppression. |

**Limites :** SAVE-06 à SAVE-12 ne fixent aucune durée, période de grâce, obligation juridique, politique de récupération, méthode d'effacement ou technologie. Les preuves sont futures et requièrent les choix P4 ainsi qu'un GO pratique distinct en P5/P9.

### Références complémentaires P2.05 / suppression

- [Cycle de suppression, rétention et récupération](PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md)
- [Traçabilité exigences, contrats, menaces et preuves](REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md) §14
- [Propriétaires de données et responsabilités de suppression](DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md) §10
- [Menaces identité/profils/sauvegardes — suppression](IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md) §10

SAVE-06 à SAVE-12 complètent maintenant le lien entre cycle de suppression et exigences futures. Les contrôles restent documentaires ; aucune validation pratique n'est acquise.

### Contrats opérationnels associés à SAVE-06 à SAVE-12

- [Client/services — suppression et statut consultable](CLIENT_SERVICE_CONTRACTS.md) §27
- [Identité/profils — autorisation et états de suppression](IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md) §12
- [Modèle compte/profil/sauvegarde — propriété et cycle de vie](ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md) §16
- [Traçabilité exigences, contrats et preuves](REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md) §14.2

Les états publics de suivi ne doivent pas être confondus avec les états internes du profil ou la preuve de purge physique. Les vérifications DEL-API-01 à DEL-API-08 et ID-DEL-01 à ID-DEL-09 restent futures et non exécutées.

### Coordination suppression ↔ synchronisation ↔ restauration ↔ migration

- Protocole de sync : `CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md` §15.
- Contrat client/services : `CLIENT_SERVICE_CONTRACTS.md` §28.
- Modèle général de persistance : `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §19.
- Revue croisée P2.08 : `P2_08_CLOUD_SYNC_CROSS_REVIEW.md` §10.
- Traçabilité des cas : `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` §14.3.

La garantie est un ordre logique entre fencing et promotion, non une technologie choisie. Les cas DEL-SYNC-01 à 10 et DEL-CLIENT-01 à 05 restent futurs, non exécutés, et exigent un GO pratique distinct après arbitrage P4.


## Complément — arbitrages propriétaire persistance/synchronisation (21 décembre 2026)

Le brief `PERSISTENCE_SYNC_OWNER_DECISION_BRIEF.md` regroupe DEC-43 à DEC-48 :
- politique de résolution des conflits et expérience joueur ;
- périmètre hors ligne et reprise multi-appareils ;
- conservation des révisions ;
- durée/profondeur de conservation des clés d'idempotence et statuts ;
- autorité de réconciliation après restauration d'infrastructure ;
- compatibilité et stratégie de migration des sauvegardes.

**Statut :** questions ouvertes, aucune option approuvée. Ce complément n'ajoute aucune valeur chiffrée et n'autorise aucun test pratique. Les invariants SAVE et DEL existants restent applicables.


## Complément — périmètre de confidentialité des exports (P2.05/P2.08)

Le principe de liste blanche est établi dans le modèle de persistance §14.12 et le contrat client/services §29.6 : seules les données du profil ciblé nécessaires à la reprise de campagne sont admissibles, avec exclusions explicites des secrets et données hors profil. L'inventaire exhaustif des champs exportables reste à définir par domaine avant l'implémentation. Cette distinction ne constitue pas une autorisation de collecte plus large.


## 13. Exigence SAVE-13 — reprise sûre des opérations de synchronisation incertaines

| ID | Exigence | Source | État | Vérification future |
|---|---|---|---|---|
| SAVE-13 | Une opération de synchronisation dont le résultat est inconnu ne doit jamais être considérée comme échouée sur la seule absence de réponse ou de statut. Le client conserve la même intention/clé/empreinte, distingue absence prouvée, état inconnu et indisponibilité de consultation, et bloque tout rejeu automatique lorsque la garantie de déduplication est expirée ou inconnue. | Protocole cloud sync §16 ; client/services §30 ; persistance §7.1. | Garantie documentaire ; rétention et preuves physiques ouvertes (DEC-46/47). | SYNC-13 à SYNC-17 : timeout, statut indisponible, expiration de preuve, non-acceptation prouvée et clé réutilisée avec autre empreinte. |

SAVE-13 complète SAVE-03, SAVE-04, SAVE-07, SAVE-11 et SAVE-12. Elle ne fixe ni durée de déduplication, ni mécanisme de stockage, ni procédure technique de récupération.


## 14. Exigence SAVE-14 — reprise sans perte des flux d'événements

| ID | Exigence | Source | État | Vérification future |
|---|---|---|---|---|
| SAVE-14 | Le client ne doit avancer un curseur que pour une séquence contiguë dont l'état correspondant est récupérable localement. Les instantanés doivent être liés à un checkpoint cohérent du même flux ; les trous, curseurs invalides et changements d'époque déclenchent une resynchronisation autoritaire plutôt qu'un saut. Les événements restent des notifications et ne remplacent pas le statut durable du domaine propriétaire. | Protocole cloud sync §17 ; client/services §31 ; persistance §7.2. | Garantie documentaire ; stockage/checkpoint et rétention restent à concevoir. | SYNC-18 à SYNC-24 : doublon, désordre, crash état/curseur, snapshot concurrent, curseur invalide, trou non récupérable et événement non autoritaire. |

SAVE-14 complète SAVE-03, SAVE-04 et SAVE-13. Aucun transport, stockage ou test n'est choisi/réalisé.


## 15. Exigence SAVE-15 — restauration de branche sans recul de la tête

| ID | Exigence | Source | État | Vérification future |
|---|---|---|---|---|
| SAVE-15 | La restauration d'une branche conflictuelle ou d'une révision historique doit préserver la source et créer une nouvelle révision enfant de la tête cloud courante. La tête attendue est revalidée au commit ; si elle a changé, aucune promotion n'a lieu et une nouvelle décision explicite est requise. La résolution est idempotente, traçable et soumise au fencing de suppression. | Protocole cloud sync §18 ; persistance §4.5 ; client/services §32. | Garantie documentaire ; atomicité, rétention et UX restent à concevoir. | SYNC-25 à SYNC-29 : branche historique, tête modifiée pendant choix, réponse perdue, empreinte modifiée et fencing concurrent. |

SAVE-15 complète SAVE-03, SAVE-04, SAVE-12, SAVE-13 et SAVE-14. Aucun test/POC n'est réalisé.

## 16. Exigence SAVE-16 — compatibilité interversions et migration non destructive

| ID | Exigence vérifiable attendue | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| SAVE-16 | Toute sauvegarde, branche ou candidate doit être évaluée séparément selon son schéma/format, ses versions et dépendances de contenu, ses règles de jeu/progression et les capacités/build du client. Un ancien client ne peut pas écrire selon une interprétation incompatible après migration cloud. Les champs ou références inconnus ne sont jamais supprimés, réinitialisés ou remplacés silencieusement par des valeurs par défaut : ils sont préservés sans interprétation si cette capacité est garantie, sinon la mutation est bloquée et une mise à niveau/récupération est requise. Toute migration est isolée sur une candidate, traçable, validée par les domaines propriétaires, idempotente, soumise à la comparaison de tête et au fencing, et conserve la source ainsi que la dernière tête valide en cas d'échec. | Protocole cloud sync §19 ; persistance §20 ; client/services §33 ; revue P2.08 §16 ; DEC-48. | Garantie documentaire ; matrice des versions, support client, conservation opaque, outillage et rétention des sources restent ouverts. | SYNC-30 à SYNC-38 ; SAVE-CLIENT-VERSION-01 à 06 : ancien client, champ/référence inconnue, contenu absent, chaîne incomplète, interruption, migrations concurrentes, downgrade/correction. |

SAVE-16 complète SAVE-04, SAVE-12 et SAVE-15. Elle ne fixe aucune version minimale, durée de support, politique de compatibilité, format, technologie ni procédure de migration physique. Les vérifications restent futures et exigent un GO pratique distinct.

## 17. Exigence SAVE-17 — cohérence des opérations durables inter-domaines

| ID | Exigence vérifiable attendue | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| SAVE-17 | Toute opération durable qui traverse plusieurs domaines doit déclarer un identifiant et une empreinte stables, un coordinateur, les effets attendus et leurs propriétaires, leurs préconditions, ainsi qu'un statut consultable. Un résultat global n'est déclaré commis qu'après preuve durable de tous les effets requis. Les étapes déjà commises sont retrouvées à la reprise sans double application ; les événements ne sont publiés qu'après durabilité et sont dédupliqués par les consommateurs. Une compensation n'est autorisée que si elle est définie comme sûre, idempotente et approuvée par le propriétaire de l'effet. Une mutation locale non encore promue dans le cloud reste explicitement non synchronisée. | Persistance §21 ; client/services §34 ; revue P2.08 §17 ; matrice de frontières ; contrats Trade et Battle Authority. | Garantie documentaire ; transaction/coordination physique, outbox/inbox, preuve de commit, rétention et compensations restent à concevoir. | SYNC-39 à SYNC-45 ; TRADE-07/11 ; BA-CR-04/06 ; DEL-SYNC-01 à 09. |

SAVE-17 complète SAVE-03/04/07/11/12 et NET-05/06/14. Les vérifications sont futures et exigent un GO pratique distinct.


## 18. Exigence SAVE-18 — réconciliation sûre après restauration d'infrastructure

| ID | Exigence vérifiable attendue | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| SAVE-18 | Après restauration d'un ou plusieurs stockages, aucune écriture métier ne reprend avant réconciliation du périmètre restauré avec les preuves durables des domaines propriétaires. Le statut global d'une opération est reconstruit à partir de preuves suffisantes des effets attendus ; le recul d'un statut, d'une inbox/outbox, d'un checkpoint ou d'un curseur ne justifie jamais un rejeu aveugle. Les événements redélivrés sont dédupliqués sans double effet. Les snapshots incohérents/restaurations partielles et les preuves manquantes ou contradictoires restent isolés. Les suppressions/révocations postérieures au snapshot restent effectives. Les contrats Trade et Battle Authority conservent leur autorité métier spécialisée. | Cloud sync §21 ; persistance §22 ; client/services §35 ; revue P2.08 §18 ; contrat suppression ; contrats Trade et Battle Authority. | Garantie documentaire ; capacité des preuves indépendantes, stratégie de restauration, coordination physique, checkpoints, outbox/inbox, génération et rétention restent à décider. | SYNC-46 à SYNC-56 ; TRADE-01 à 14 ; BA-CR-04/06 ; DEL-SYNC-01 à 09. |

SAVE-18 complète SAVE-13 à SAVE-17 et les exigences de suppression/révocation. Aucune stratégie de sauvegarde, RPO/RTO, technologie, ordre de reprise ou génération globale n'est sélectionné.

## 19. Exigence SAVE-19 — preuves propriétaires recevables après restauration

| ID | Exigence vérifiable attendue | Source / fondement | Statut | Vérification future |
|---|---|---|---|---|
| SAVE-19 | Toute attestation de reprise identifie opération, empreinte, effet, domaine propriétaire, état/frontière de commit, portée d'ordre, contexte de restauration, intégrité/provenance et validité au point de décision. Le coordinateur ne s'auto-certifie pas. Une opération composée n'est globalement commise que lorsque tous les effets requis sont attestés. Effet métier, livraison et consommation restent distincts. Preuves partielles, absentes, périmées ou contradictoires conduisent à récupération ciblée ou isolement, jamais à rejeu aveugle. Trade, Battle Authority, profil et suppression conservent leurs autorités propriétaires. | Cloud sync §22 ; persistance §23 ; client/services §36 ; revue P2.08 §19 ; contrats Trade/Battle/suppression. | Contrat documentaire ; format, autorité physique, protection contre falsification/rejeu, conservation et résolution restent à décider. | SYNC-57 à SYNC-64 ; TRADE-01 à 14 ; BA-CR-04/06 ; DEL-SYNC-01 à 09. |

SAVE-19 complète SAVE-18 : la première exigence porte sur la réconciliation post-restore ; la seconde sur la qualité minimale et l'autorité des preuves utilisées.
