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

- confronter ces exigences à l'audit moteur/workflow IA2 ;
- recevoir et analyser séparément l'audit multijoueur IA2 après son GO explicite ;
- identifier les exigences impossibles, coûteuses ou dépendantes d'un fournisseur ;
- fixer avec le propriétaire les priorités et seuils qui ont un impact produit ;
- distinguer les risques acceptés, mitigés et bloquants ;
- préparer une matrice de validation future sans exécuter les tests.

**Ce document ne constitue pas une validation de faisabilité.** Aucun moteur, backend, service, protocole ou fournisseur n'est choisi. Aucun développement, prototype, import d'assets ou test n'est autorisé.
