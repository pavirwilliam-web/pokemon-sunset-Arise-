# Exigences non fonctionnelles et registre des risques

**Projet :** Pokémon Sunset Arise  
**Statut :** document de préparation d'architecture — exigences à préciser et à valider.  
**Périmètre :** navigateur mobile/desktop en priorité, puis APK Android.  
**Interdiction :** ce document n'autorise ni développement, ni prototype, ni test, ni choix définitif de moteur ou de fournisseur.

## 1. Objectif et méthode

Ce document rassemble les qualités attendues du jeu et les risques techniques qui doivent influencer l'architecture. Il complète :

- `TECHNICAL_REQUIREMENTS_MATRIX.md` ;
- `LOGICAL_GAME_ARCHITECTURE.md` ;
- `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` ;
- les spécifications B1 à B8 et la spécification exploration/hors combat.

Les valeurs chiffrées de performance, de taille, de mémoire, de latence, de durée de sauvegarde et de compatibilité ne sont pas inventées ici. Elles devront être fixées à partir des appareils cibles, du moteur candidat, de mesures reproductibles et des priorités du propriétaire.

### Statuts

- **Exigence** : qualité ou contrainte attendue.
- **À concevoir** : principe établi, mécanisme encore ouvert.
- **À mesurer** : seuil chiffré à établir lors d'une phase de validation autorisée.
- **Dépendant du moteur/plateforme** : faisabilité et limites à comparer.
- **Risque** : événement possible pouvant compromettre qualité, coût, délai ou distribution.

## 2. Performance, mémoire et stabilité

| ID | Exigence | Conséquence d'architecture | Validation future |
|---|---|---|---|
| NFR-PERF-01 | L'exploration doit rester fluide sur des appareils mobiles représentatifs, y compris Android modestes. | Budgets distincts pour simulation, rendu, animations, audio et chargement ; limiter le travail par image. | Mesurer la fluidité sur scènes représentatives et appareils définis. |
| NFR-PERF-02 | Le monde vivant (Pokémon visibles, comportements, météo, groupes et événements) ne doit pas bloquer les commandes ou transitions. | Simulation bornée, fréquence d'actualisation adaptée, distance/visibilité et priorités à concevoir. | Mesurer avec densité d'entités et événements représentatifs. |
| NFR-PERF-03 | Les combats et calculs de règles doivent produire des résultats déterministes lorsque les règles le requièrent et rester suffisamment rapides. | Séparer règles de combat, présentation, animations et accès moteur ; maîtriser l'aléatoire. | Cas fonctionnels reproductibles et profilage. |
| NFR-PERF-04 | La mémoire doit rester maîtrisée sur navigateurs mobiles et appareils Android. | Chargement/déchargement des cartes et ressources, libération des références, plafonds de cache à définir. | Mesurer mémoire au démarrage, en exploration prolongée et lors de transitions. |
| NFR-PERF-05 | Les ressources volumineuses ne doivent pas toutes être chargées au démarrage. | Chargement progressif, regroupement et cache selon la carte/contexte. | Mesurer temps initial, transition de carte et pics mémoire. |
| NFR-STAB-01 | Une erreur de contenu ou de ressource ne doit pas corrompre la sauvegarde ni bloquer définitivement la partie. | Validation des données, erreurs isolées, retour à un état sûr et diagnostic. | Simuler des données/références invalides après autorisation. |
| NFR-STAB-02 | Les sessions prolongées et transitions répétées ne doivent pas provoquer de dégradation cumulative. | Cycle de vie explicite des scènes, entités, ressources et abonnements. | Essais prolongés et répétition de transitions. |

Aucun seuil FPS, RAM, taille mémoire ou temps de chargement n'est approuvé à ce stade.

## 3. Compatibilité navigateur et Android

| ID | Exigence | Conséquence d'architecture | Validation future |
|---|---|---|---|
| NFR-PLAT-01 | Le navigateur mobile est la première cible de livraison. | Choisir une pile compatible avec navigateurs mobiles modernes, stockage navigateur et commandes tactiles. | Matrice de navigateurs et appareils à établir. |
| NFR-PLAT-02 | Le navigateur desktop doit également permettre de jouer. | Interface adaptative et commandes clavier/souris en complément du tactile. | Parcours complet sur desktop. |
| NFR-PLAT-03 | L'APK Android doit être une distribution propre, maintenable et installable. | Chaîne de build, signature, permissions, stockage et mises à jour à définir. | Génération et installation sur appareils représentatifs, après autorisation. |
| NFR-PLAT-04 | Les comptes et profils doivent rester compatibles entre Web et Android. | Format de données et contrats de services indépendants de la plateforme ; migrations contrôlées. | Parcours compte et profil croisés entre plateformes. |
| NFR-PLAT-05 | Les différences d'API et de capacités entre navigateurs et Android doivent être isolées. | Adaptateurs de plateforme ; aucune règle métier ne doit dépendre directement d'une API propre à un seul client. | Revue des capacités et essais croisés. |
| NFR-PLAT-06 | La création et la maintenance doivent être pilotables depuis iPhone autant que possible. | Documenter les tâches réalisables sur mobile et celles nécessitant un environnement cloud ou ordinateur. | Parcours réel de maintenance et publication. |

Les versions minimales de navigateurs et d'Android restent à définir. Aucune compatibilité n'est présumée sur la seule base d'une fiche marketing de moteur.

## 4. Interface, commandes et accessibilité

- **NFR-UX-01 — Adaptation d'écran :** interface utilisable en portrait et paysage si le jeu et le moteur le permettent ; les décisions d'orientation doivent être cohérentes et explicites.
- **NFR-UX-02 — Zones tactiles :** commandes adaptées aux doigts, espacées, visibles et sans dépendance à un pointage précis.
- **NFR-UX-03 — Clavier et souris :** les actions essentielles doivent disposer d'alternatives aux commandes tactiles sur desktop.
- **NFR-UX-04 — Lisibilité :** textes, menus, dialogues, chiffres et indicateurs doivent rester lisibles sur petits écrans ; tailles et contrastes seront vérifiés.
- **NFR-UX-05 — Retours :** toute action importante doit donner un retour compréhensible : réussite, refus, attente, erreur, sauvegarde ou synchronisation.
- **NFR-UX-06 — Confort :** éviter les clignotements agressifs, mouvements non nécessaires et animations impossibles à interrompre lorsque cela est pertinent.
- **NFR-UX-07 — Accessibilité :** prévoir contrastes, informations non communiquées uniquement par la couleur, options de volume et alternatives de contrôle lorsque le moteur le permet.
- **NFR-UX-08 — Continuité :** les interruptions d'appel, de navigateur, d'application ou de réseau ne doivent pas entraîner de perte silencieuse de progression.

Validation future : revue de parcours, tests de lisibilité sur tailles d'écran définies, vérification des commandes et des options d'accessibilité. Les seuils et options exacts restent à spécifier.

## 5. Chargement et gestion des ressources

- **NFR-ASSET-01 :** séparer les ressources nécessaires au démarrage de celles propres à une carte, un combat ou un écran.
- **NFR-ASSET-02 :** charger les ressources progressivement et libérer celles qui ne sont plus utiles.
- **NFR-ASSET-03 :** prévoir un traitement explicite des ressources absentes, invalides ou incompatibles.
- **NFR-ASSET-04 :** versionner les lots de contenu afin qu'une sauvegarde puisse identifier les données de jeu avec lesquelles elle a été créée.
- **NFR-ASSET-05 :** ne pas présumer que les PNG, BIN, PAL, spritesheets, animations ou formats tiers existants sont directement compatibles avec le moteur final.
- **NFR-ASSET-06 :** préserver les crédits, licences, provenances et restrictions d'utilisation lors de toute intégration ultérieure.
- **NFR-ASSET-07 :** aucune ressource actuellement recensée ne doit être modifiée, convertie, importée ou redistribuée dans le cadre de ce document.

Validation future : inventaire de formats, essai d'import contrôlé et revue des droits, uniquement après sélection d'un candidat et autorisation distincte.

## 6. Persistance, stockage et fonctionnement hors ligne

- **NFR-DATA-01 :** une sauvegarde interrompue ne doit pas remplacer la dernière sauvegarde valide.
- **NFR-DATA-02 :** les profils doivent être isolés et récupérables individuellement.
- **NFR-DATA-03 :** les formats de sauvegarde doivent être versionnés et migrables.
- **NFR-DATA-04 :** le stockage navigateur doit être traité comme une capacité limitée et potentiellement effaçable par l'utilisateur, le navigateur ou le système.
- **NFR-DATA-05 :** la stratégie de reprise doit distinguer copie locale, copie cloud, synchronisation en attente et conflit.
- **NFR-DATA-06 :** les limites de quota, les erreurs d'écriture et l'indisponibilité du cloud doivent produire un état visible et une procédure sûre.
- **NFR-DATA-07 :** étudier une stratégie d'export/import de sauvegarde sans supposer qu'elle remplace le cloud.
- **NFR-OFF-01 :** déterminer précisément quelles fonctions restent disponibles hors ligne : exploration, sauvegarde locale, contenu déjà chargé et reprise.
- **NFR-OFF-02 :** les échanges, combats en ligne, authentification distante et présence ne doivent pas être présentés comme disponibles sans leur service réseau.
- **NFR-OFF-03 :** la reprise de synchronisation après retour du réseau doit détecter les divergences et ne jamais écraser aveuglément une révision valide.

Les capacités exactes du mode hors ligne dépendent du moteur, du navigateur, de la stratégie de cache et des règles de compte. Elles restent à démontrer.

## 7. Réseau, synchronisation et multijoueur

- **NFR-NET-01 :** les fonctions réseau doivent tolérer latence, perte de connexion, délai d'attente, reconnexion et messages dupliqués.
- **NFR-NET-02 :** les commandes sensibles doivent être idempotentes ou protégées contre les répétitions.
- **NFR-NET-03 :** les échanges doivent être atomiques : les deux transferts réussissent ensemble ou aucun ne réussit.
- **NFR-NET-04 :** les résultats de combat compétitif doivent être validés par l'autorité définie, pas simplement déclarés par un client.
- **NFR-NET-05 :** la présence sociale ne doit pas donner accès à l'état privé d'une campagne.
- **NFR-NET-06 :** la perte d'une session sociale ne doit pas endommager une sauvegarde de campagne.
- **NFR-NET-07 :** les sessions locales Android doivent avoir une politique de découverte, d'admission, d'expiration et de départ de l'hôte.
- **NFR-NET-08 :** Wi-Fi local et Bluetooth doivent être évalués séparément ; aucun support Bluetooth n'est promis.
- **NFR-NET-09 :** les versions de clients et de contenu doivent être contrôlées avant de rejoindre une session.
- **NFR-NET-10 :** la visibilité sociale, les invitations et les données partagées doivent être contrôlées par des paramètres de confidentialité.

Les objectifs de latence, le nombre maximal de joueurs, les régions de service, les quotas et les coûts sont des décisions ouvertes à instruire après l'audit de faisabilité.

## 8. Sécurité et confidentialité

- **NFR-SEC-01 :** ne jamais stocker les mots de passe en clair ; utiliser un mécanisme d'authentification reconnu ou un fournisseur approprié à sélectionner.
- **NFR-SEC-02 :** authentifier les clients et vérifier les autorisations côté service pour chaque profil et chaque session.
- **NFR-SEC-03 :** protéger les échanges réseau en transit et les données persistantes selon leur sensibilité.
- **NFR-SEC-04 :** ne pas faire confiance aux identifiants, inventaires, Pokémon, résultats ou sauvegardes déclarés par un client sans validation adaptée.
- **NFR-SEC-05 :** limiter les tentatives, abus, rejeux et requêtes anormales.
- **NFR-SEC-06 :** permettre la révocation d'un appareil ou d'une session sans supprimer le compte ou ses profils.
- **NFR-SEC-07 :** collecter le minimum de données personnelles et techniques nécessaire.
- **NFR-SEC-08 :** définir visibilité, consentement, blocage et signalement pour les interactions sociales pertinentes.
- **NFR-SEC-09 :** documenter les politiques de conservation, export et suppression des données.
- **NFR-SEC-10 :** ne jamais exposer les identifiants de connexion ou secrets de compte à un hôte de session locale.

La juridiction, les obligations légales applicables, les fournisseurs et la politique de confidentialité devront être examinés avant ouverture publique des services.

## 9. Maintenabilité, observabilité et exploitation

- **NFR-MAINT-01 :** séparer règles métier, données de contenu, interface, adaptateurs de plateforme et services réseau.
- **NFR-MAINT-02 :** versionner les schémas de données, contrats réseau et lots de contenu.
- **NFR-MAINT-03 :** documenter les procédures de build, publication, mise à jour, retour arrière et restauration.
- **NFR-MAINT-04 :** produire des diagnostics utiles sans enregistrer inutilement des données personnelles ou secrets.
- **NFR-MAINT-05 :** prévoir surveillance des erreurs de sauvegarde, synchronisation, échanges, combats et disponibilité des services.
- **NFR-MAINT-06 :** prévoir sauvegardes de service, restauration et procédure de réponse aux incidents.
- **NFR-MAINT-07 :** garder les coûts récurrents et le travail d'exploitation visibles dans la comparaison des solutions.
- **NFR-MAINT-08 :** éviter une dépendance non documentée à un outil, format propriétaire ou service impossible à exporter.

Les objectifs de disponibilité, fréquence de sauvegarde, délai de rétablissement, budget et charge d'exploitation restent à définir.

## 10. Registre initial des risques

Échelle qualitative : **Élevé / Moyen / À surveiller**. Les niveaux sont des appréciations préliminaires, pas des mesures statistiques.

| ID | Risque | Niveau initial | Prévention / réponse à intégrer | Dépendance |
|---|---|---|---|---|
| RISK-01 | Le moteur candidat ne satisfait pas le Web mobile ou l'APK Android. | Élevé | Critères éliminatoires et preuves de concept ciblées après présélection et autorisation. | Audit moteur et tests futurs |
| RISK-02 | Workflow de création impossible à maintenir depuis iPhone. | Élevé | Cartographier les tâches mobiles/cloud et valider le workflow réel avant engagement. | Outils et hébergement |
| RISK-03 | Limites de stockage navigateur entraînant perte ou indisponibilité de sauvegarde. | Élevé | Cloud, copies locales contrôlées, quotas surveillés, export/import et récupération. | Navigateur/moteur/backend |
| RISK-04 | Conflits multi-appareils écrasant une progression. | Élevé | Révisions, détection de divergence, préservation des branches et récupération explicite. | Service de sauvegarde |
| RISK-05 | Présence parallèle fusionnant involontairement les campagnes. | Élevé | Contextes séparés et invariants d'isolation testables. | Architecture domaine/réseau |
| RISK-06 | Duplication ou perte de Pokémon lors d'un échange interrompu. | Élevé | Transactions atomiques, idempotence et autorité serveur. | Backend transactionnel |
| RISK-07 | Triche ou falsification de résultats en combat en ligne. | Élevé | Validation côté autorité, règles explicites et modèle anti-triche proportionné. | Service de combat |
| RISK-08 | Coût ou complexité d'exploitation du backend supérieur aux moyens du projet. | Élevé | Comparer coûts fixes/variables, quotas, observabilité et maintenance avant choix. | Audit IA2 et architecture cible |
| RISK-09 | Wi-Fi local ou Bluetooth incompatible avec les restrictions de plateforme. | Moyen | Étudier séparément permissions, découverte, transport et cycle de vie. | Android/navigateur |
| RISK-10 | Ressources existantes incompatibles ou droits insuffisants pour la distribution. | Élevé | Provenance, licence, formats et conversions vérifiés avant intégration. | Audit assets |
| RISK-11 | Contenu scénaristique absent provoquant des hypothèses erronées. | Moyen | Laisser les identifiants et contenus spécifiques en attente des fichiers du propriétaire. | Réception scénario/Pokédex |
| RISK-12 | Complexité du monde vivant dégradant les performances mobiles. | Élevé | Simulation bornée, chargement progressif et budgets de ressources mesurés. | Moteur et appareils |
| RISK-13 | Migration de sauvegarde défectueuse rendant un profil illisible. | Élevé | Préserver la révision précédente, valider avant promotion, procédure de restauration. | Format de sauvegarde |
| RISK-14 | Mauvaise gestion des secrets ou données personnelles. | Élevé | Minimisation, contrôle d'accès, révocation et revue de sécurité. | Auth/backend |
| RISK-15 | Dépendance excessive à un fournisseur ou format propriétaire. | Moyen | Contrats abstraits, export des données et plan de sortie documenté. | Choix techniques |
| RISK-16 | Absence de tests sur appareils représentatifs avant publication. | Élevé | Définir une matrice minimale d'appareils et navigateurs avant release. | Ressources de test |

## 11. Mesures à définir avant toute validation technique

Les éléments suivants doivent être renseignés à partir de preuves, pas de suppositions :

1. Appareils iPhone et Android minimaux et représentatifs.
2. Navigateurs et versions minimales supportés.
3. Objectif de fluidité et tolérance aux chutes de performance.
4. Budget mémoire par contexte et pic acceptable.
5. Temps maximal de démarrage et de transition de carte.
6. Taille maximale du téléchargement initial et des mises à jour.
7. Volume de sauvegarde par profil et durée de rétention des révisions.
8. Durée acceptable d'une sauvegarde locale et d'une synchronisation.
9. Nombre maximal de joueurs par type de session.
10. Latence cible pour présence, échange et combat.
11. Disponibilité attendue et budget mensuel des services.
12. Objectifs de récupération et de perte de données acceptables.
13. Options d'accessibilité et de contrôle à livrer.
14. Politique de confidentialité, conservation et suppression.

## 12. Conditions de passage à l'étape suivante

Avant de recommander une architecture cible, il faut :

- confronter ces exigences à l'audit moteur/workflow IA2 et à la revue indépendante IA2 ;
- intégrer l'audit multijoueur IA2 et sa vérification croisée, désormais reçus et examinés ;
- identifier les exigences impossibles, coûteuses ou dépendantes d'un fournisseur ;
- fixer avec le propriétaire les priorités et seuils qui ont un impact produit ;
- distinguer les risques acceptés, mitigés et bloquants ;
- préparer une matrice de validation future sans exécuter les tests.

**Ce document ne constitue pas une validation de faisabilité.** Aucun moteur, backend, service, protocole ou fournisseur n'est choisi. Aucun développement, prototype, import d'assets ou test n'est autorisé.


## 13. Exigences et risques complémentaires issus des revues IA2

Les rapports `IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md`, `IA2_MULTIPLAYER_MODEL_CROSSCHECK.md` et `IA2_INDEPENDENT_ARCHITECTURE_REVIEW.md` ont été reçus et examinés. Ils n'ont exécuté aucun test pratique. Les éléments ci-dessous complètent le registre sans fixer de seuil non mesuré.

### 13.1 Exigences non fonctionnelles complémentaires

| ID | Exigence | Conséquence d'architecture | Validation future |
|---|---|---|---|
| NFR-ARCH-01 | Les domaines métier doivent rester indépendants des scènes, objets et variables runtime GDevelop. | Commandes métier explicites ; adaptateurs de présentation, moteur, stockage et réseau ; dépendances unidirectionnelles. | Revue de modularité et tests de logique hors moteur. |
| NFR-ARCH-02 | Le simulateur de combat doit s'exécuter dans un environnement compatible avec ses dépendances. | Si Showdown est retenu, environnement Node.js distinct du runtime TypeScript Nakama ; alternative possible seulement si conformité B1–B8 démontrée. | Vérification de versions et essai isolé après autorisation. |
| NFR-ARCH-03 | Chaque session de combat doit avoir un propriétaire unique de son état vivant et de l'ordre des commandes. | Choisir explicitement orchestrateur, service de combat ou modèle hybride ; éviter deux autorités concurrentes. | Tests de séquence, reprise et arrêt de service. |
| NFR-ARCH-04 | Les appels interservices doivent être authentifiés, autorisés, bornés et traçables sans secrets. | Authentification service-à-service, rotation/révocation, validation stricte, limites de taille/débit et corrélation. | Revue de sécurité et tests négatifs. |
| NFR-ARCH-05 | La résolution du combat ne doit pas bloquer le chemin critique d'une boucle temps réel par des appels réseau synchrones non maîtrisés. | Traitement asynchrone/ordonnancé à concevoir ; budgets de timeout et de latence à définir. | Mesures de latence et charge sur scénario représentatif. |
| NFR-ARCH-06 | Le résultat d'un combat ne doit appliquer les conséquences persistantes qu'une seule fois. | Résultat versionné, identifiant stable, commit idempotent par le domaine de profil ; statut consultable après timeout. | Tests de rejeu, crash et réponse perdue. |
| NFR-ARCH-07 | Les transactions d'échange doivent couvrir les deux profils et leurs ressources dans une opération métier cohérente. | Vérifier les garanties exactes du stockage et de la transaction multi-propriétaires ; ne pas assimiler une écriture atomique de plusieurs objets à une machine d'état complète d'échange. | Tests de concurrence et de déconnexion. |
| NFR-ARCH-08 | Les opérations de présence doivent rester isolées des données de campagne et être autorisées par profil/session. | Liste blanche sociale côté service ; rejet des références de profil non autorisées ; données de présence éphémères. | Tests négatifs d'accès croisé et d'injection de commandes. |
| NFR-ARCH-09 | Les versions client, contrat, schéma, règles, simulateur et adaptateur doivent être identifiables séparément. | Métadonnées de compatibilité dans session et résultat ; versions épinglées et stratégie de mise à niveau. | Tests de compatibilité et refus des versions incompatibles. |

### 13.2 Risques complémentaires

| ID | Risque | Niveau initial | Prévention / réponse | Dépendance |
|---|---|---|---|---|
| RISK-17 | Showdown est intégré directement au runtime Nakama malgré l'incompatibilité Node.js/Goja. | Élevé / bloquant | Imposer une frontière d'exécution séparée ou choisir un simulateur compatible prouvé ; aucun import direct. | Runtime Nakama et Showdown |
| RISK-18 | Un appel synchrone au simulateur bloque un match Nakama à tick fixe et provoque délais ou désynchronisation. | Élevé | Définir orchestration asynchrone, propriétaire de l'état et budget de latence avant intégration. | Service de combat |
| RISK-19 | Un résultat de combat est validé deux fois ou reste ambigu après perte d'accusé. | Élevé | Identifiant stable, journal d'état et commit idempotent vérifiable. | Domaine de profil |
| RISK-20 | Le service de combat accepte une requête usurpant un compte, profil ou participant. | Élevé | Authentification service-à-service, autorisation côté backend, séquences et validation de session. | Sécurité interservices |
| RISK-21 | La transaction de stockage est confondue avec la transaction métier complète d'un échange. | Élevé | Spécifier réservation, double consentement, expiration, commit/annulation et reprise. | Stockage et service d'échange |
| RISK-22 | Les coûts augmentent en raison d'un service Node.js séparé, des appels interservices et de la supervision. | Moyen/élevé | Inclure hébergement, trafic, logs, disponibilité, sauvegardes, quotas et maintenance dans le comparatif. | Backend et simulateur |
| RISK-23 | Les versions du simulateur, de ses dépendances et des règles divergent entre clients et serveur. | Élevé | Épingler les versions, refuser les sessions incompatibles et tracer le ruleset appliqué. | Pipeline de publication |

### 13.3 Seuils qui restent à définir

Aucune valeur numérique n'est inventée. Avant une validation autorisée, il faudra fixer :
- latence acceptable par action de combat et durée maximale d'attente ;
- nombre de combats simultanés et charge de pointe ;
- taille maximale des équipes, commandes, états et journaux transmis ;
- durée de reconnexion et de conservation d'un match interrompu ;
- coût mensuel maximal du backend et du service de combat ;
- objectifs de disponibilité et de reprise après panne ;
- versions minimales des navigateurs, Android, Node.js, Nakama, GDevelop et simulateur.

### 13.4 État de la phase

Les audits IA2 ont été reçus et leurs constats prioritaires sont intégrés au registre. Les valeurs de performance, appareils de référence, budget, capacité simultanée et niveaux de service restent des arbitrages à préparer avec le propriétaire. Aucune mesure réelle, connexion de service, intégration, POC ou test n'a été réalisé.

## 14. Séparation des arbitrages produit et des seuils mesurables

Le document `TECHNICAL_TARGETS_AND_OWNER_ARBITRATIONS.md` distingue les décisions qui relèvent du propriétaire des mesures qui relèvent d'une future validation technique.

**Arbitrages produit réservés au propriétaire :**
- appareils et navigateurs prioritaires ;
- niveau de fluidité attendu ;
- limites souhaitées de téléchargement et de taille APK ;
- nombre de participants par type de session ;
- plafond de dépenses récurrentes ;
- périmètre hors ligne et périmètre de session locale Android ;
- attentes de conservation/récupération et préférences de confidentialité sociale.

**Mesures techniques futures :**
- FPS/temps d'image, mémoire et chargements ;
- taille réelle des builds et ressources ;
- durées de sauvegarde, synchronisation et restauration ;
- latence, pertes, reconnexion et stabilité réseau ;
- capacité simultanée, consommation de ressources et coût associé ;
- disponibilité et délais de rétablissement.

Les valeurs doivent être mesurées dans des scénarios et sur des appareils identifiés, puis proposées au propriétaire. Une valeur mesurée n'est pas automatiquement une cible approuvée.

**Statut :** aucune cible chiffrée n'est approuvée, aucun benchmark ou test de charge n'a été exécuté. Cette clarification ne modifie ni la référence technique provisoire ni les autorisations : aucun POC, test pratique ou développement n'est lancé.


## 15. Cadre de mesure opérationnel des exigences non fonctionnelles — P2.13

**Statut :** définitions de mesures et protocole proposés ; aucune cible chiffrée produit n'est approuvée et aucune mesure n'a été exécutée.  
**Lien d'arbitrage :** `TECHNICAL_TARGETS_AND_OWNER_ARBITRATIONS.md` (OWNER-TGT-01 à OWNER-TGT-10).

Cette section rend les exigences mesurables sans inventer de seuil. Pour chaque indicateur, le rapport futur doit publier la valeur brute, l'unité, le scénario, l'appareil/OS/navigateur, la version du build, le réseau, le nombre de répétitions, la médiane, le percentile 95 lorsque pertinent, le pire cas observé et les erreurs. Un résultat sans ces métadonnées n'est pas une preuve comparable.

### 15.1 Indicateurs, méthode et conditions de mesure

| ID | Domaine | Indicateur opérationnel | Méthode minimale | Décision propriétaire associée |
|---|---|---|---|---|
| NFR-M01 | Rendu | Temps d'image (ms), FPS médian et bas percentile | Capturer une séquence reproductible pour exploration calme, zone dense, météo/effets, menus et combat ; distinguer chargement initial et régime stable | OWNER-TGT-03 |
| NFR-M02 | Mémoire | Mémoire résidente et pic (MiB), évolution dans le temps | Mesurer après démarrage, transitions répétées, session prolongée et retour au menu ; relever les fuites/croissances persistantes | OWNER-TGT-01/03 |
| NFR-M03 | Chargement | Temps de démarrage, chargement de carte, entrée/sortie de combat (s) | Distinguer cache froid/chaud, réseau lent/indisponible et ressources déjà en cache ; horodatages monotones | OWNER-TGT-03 |
| NFR-M04 | Distribution | Taille transférée initiale, mise à jour et APK (MiB) | Rapporter taille compressée et décompressée, contenu inclus, cache et delta de mise à jour | OWNER-TGT-04 |
| NFR-M05 | Sauvegarde | Durée d'écriture locale, promotion cloud et restauration (s) | Volumes de données documentés ; inclure réponse perdue, interruption, reprise et contrôle d'intégrité | OWNER-TGT-09 |
| NFR-M06 | Synchronisation | Délai de convergence, détection de conflit, temps de reprise (s) | Deux appareils au minimum, horloges non utilisées comme autorité, opérations concurrentes et reconnexion ; vérifier absence de perte/écrasement silencieux | OWNER-TGT-07/09 |
| NFR-M07 | Réseau temps réel | RTT, jitter, pertes, désordre, duplication et reconnexion | Scénarios présence, échange et combat séparés ; consigner région, réseau d'accès, transport et nombre de participants | OWNER-TGT-05 |
| NFR-M08 | Capacité | Sessions et participants simultanés, CPU, RAM, débit et taux d'erreur | Charge progressive, profil de trafic explicite, durée d'observation et point de saturation ; ne pas extrapoler linéairement | OWNER-TGT-05/06 |
| NFR-M09 | Disponibilité | Taux de succès des opérations, indisponibilité et délai de rétablissement | Définir fenêtre d'observation, classes d'erreur, exclusions et dépendances externes ; distinguer disponibilité du jeu et des fonctions réseau | OWNER-TGT-06 |
| NFR-M10 | Récupération | RPO/RTO observés (perte de données et temps de reprise) | Scénarios d'interruption et restauration autorisés, avec révision durable identifiée avant incident et contrôle après reprise | OWNER-TGT-09 |
| NFR-M11 | Session locale Android | Découverte, admission, latence de présence, portée/stabilité, batterie et reprise | Matrice d'appareils/versions, Wi-Fi existant, Wi-Fi Direct et Bluetooth séparés ; veille, changement réseau et refus permission | OWNER-TGT-01/08 |
| NFR-M12 | Accessibilité | Parcours réalisables, commandes, focus, lisibilité et annonces | Revue structurée clavier/tactile, zoom, contraste, lecteurs d'écran et erreurs de formulaire sur écrans représentatifs | OWNER-TGT-01/02 |
| NFR-M13 | Maintenance | Temps/complexité de mise à jour, compatibilité de schéma et reproductibilité du build | Revue de versionnement, migration, dépendances, provenance, rollback et documentation d'exploitation | OWNER-TGT-02/06 |
| NFR-M14 | Confidentialité | Champs exposés, durée de conservation, accès et suppression | Inventaire des flux/logs, vérification liste blanche, contrôle des droits et preuves de purge selon politique approuvée | OWNER-TGT-09/10 |

### 15.2 Règles de protocole et de restitution

1. **Scénario contrôlé :** décrire les préconditions, étapes, données, durée, critères d'arrêt et résultat attendu avant toute mesure.
2. **Appareil identifié :** relever modèle, mémoire disponible si pertinente, version OS, navigateur/WebView, target SDK et état des radios.
3. **Build traçable :** consigner commit, version de l'application, moteur, dépendances, contenu, schéma et règles.
4. **Réseau décrit :** préciser Wi-Fi/mobile, débit mesuré, RTT de base, pertes, région et éventuels relais ; ne pas qualifier un réseau de « bon » sans mesure.
5. **Répétitions :** publier nombre d'essais, médiane et dispersion ; utiliser P95/P99 uniquement si le volume permet une interprétation honnête.
6. **Échecs inclus :** rapporter refus, timeout, crash, reprise, données perdues et valeurs aberrantes ; ne pas supprimer les essais défavorables sans justification.
7. **Séparation mesure/cible :** résultat observé, limite externe, proposition P2 et cible approuvée par le propriétaire sont quatre catégories distinctes.
8. **Reproductibilité :** fournir les scripts/outils et données non sensibles nécessaires à la répétition, ou décrire précisément les étapes manuelles.
9. **Sécurité d'abord :** ne jamais désactiver un contrôle de sécurité pour améliorer artificiellement la performance ; toute dérogation est un test négatif isolé.
10. **Pas de seuil rétroactif :** une mesure ne devient pas une exigence approuvée sans décision explicite du propriétaire.

### 15.3 Dépendances et critères de maturité

- NFR-M01 à M04 dépendent du moteur, des ressources, des appareils et des navigateurs retenus.
- NFR-M05, M06, M08, M09 et M10 dépendent de la topologie backend, du stockage et des contrats de persistance/synchronisation.
- NFR-M07 dépend des transports, de l'autorité de combat et des régions de service.
- NFR-M11 dépend des choix de session locale Android décrits dans `LOCAL_ANDROID_SESSION_CONTRACT.md`.
- NFR-M12 et M13 nécessitent une définition des parcours et de la chaîne de livraison.
- NFR-M14 dépend des décisions de confidentialité/rétention, notamment DEC-39 et OWNER-TGT-10.

P2.13 ne peut pas être clôturée sur la seule présence de ce tableau : il faut que les exigences soient reliées aux sources, que les arbitrages propriétaires soient clairement enregistrés, que les risques aient un propriétaire logique et que les futures preuves soient définies. Les mesures réelles et l'approbation des seuils restent hors de cette étape documentaire.
