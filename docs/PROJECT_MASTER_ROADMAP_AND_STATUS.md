# Feuille de route maîtresse et état officiel — Pokémon Sunset Arise

**Version :** 1.0  
**Date de référence :** 23 décembre 2026  
**Dépôt :** https://github.com/pavirwilliam-web/pokemon-sunset-Arise-  
**Statut global :** préparation documentaire et architecture ; aucun prototype du jeu ni développement de production commencé.

> **Règle de référence :** ce document est la source unique pour répondre à « où en est le projet ? ». Les autres documents restent les sources détaillées de leur domaine, mais ne créent pas une nouvelle feuille de route. Lorsqu'une évolution est nécessaire, on met à jour cette feuille de route en conservant les mêmes phases et identifiants.

## 1. Comment lire et maintenir cette feuille de route

- Les phases et leurs identifiants sont stables. On ne les renumérote pas à chaque nouvelle découverte.
- Une tâche nouvelle est rattachée à une phase existante. Une phase n'est ajoutée que si elle représente une vraie étape du cycle de vie qui n'est couverte par aucune phase.
- Une tâche peut être ajoutée, divisée, fusionnée ou retirée, mais le motif et l'impact sur le plan doivent être consignés ici.
- Les statuts sont : **Terminé**, **En cours**, **À faire**, **En attente du propriétaire**, **Bloqué**, **Non commencé**.
- « Documenté » ne veut pas dire « décidé », « implémenté », « testé » ou « validé en pratique ».
- Une phase n'est terminée que lorsque ses critères de sortie sont vérifiés. Une simple liste de documents créés ne suffit pas.
- Les GO du propriétaire restent nécessaires pour les prototypes, tests pratiques, intégrations, développement, déploiement et toute mission IA2 qui dépasse une autorisation déjà donnée.

## 2. Les phases globales officielles

| ID | Phase | Contenu et résultat attendu | Critère de sortie |
|---|---|---|---|
| P0 | Vision, périmètre et décisions produit | Vision du jeu, plateformes cibles, expérience souhaitée, règles majeures, priorités et contraintes du propriétaire. | Les décisions structurantes sont consignées ; les éléments qui relèvent encore du scénario ou d'un choix du propriétaire sont explicitement identifiés. |
| P1 | Documentation fonctionnelle du jeu | Spécifications des systèmes : exploration, Pokémon visibles, capture, combats, progression, objets, économie, arènes, événements, sauvegardes, social et règles particulières. | Les systèmes nécessaires au premier périmètre jouable sont décrits sans contradictions majeures ; les règles non tranchées sont enregistrées. |
| P2 | Architecture logique, contrats et sécurité | Domaines, responsabilités, flux, contrats client/services, identité, profils, sauvegardes, synchronisation, autorité des combats, multijoueur, sécurité et exigences non fonctionnelles. | Les contrats essentiels sont cohérents, les revues sont traitées, les frontières et décisions ouvertes sont explicites, et les risques bloquants sont connus. |
| P3 | Contenus, données et ressources | Intégration du scénario fourni par le propriétaire, Pokédex régional, cartes, personnages, dialogues, événements, données Pokémon, sprites, sons, UI et preuves de provenance/licence. | Les contenus du premier périmètre sont présents, structurés, attribués à leurs sources et exploitables dans le pipeline retenu. |
| P4 | Choix définitif du moteur et de la pile technique | Comparaison finale des moteurs et services, compatibilité iPhone/Web, workflow, backend, combat, stockage, coûts, licences et distribution. | Le propriétaire approuve une pile cohérente avec les besoins et les contraintes ; les responsabilités de chaque composant sont définies. |
| P5 | Validation pratique et prototype technique | POC autorisés : édition depuis iPhone, scène top-down, collisions, événements, combat, sauvegarde, connexion, synchronisation, performance, export Web et essai Android si pertinent. | Les scénarios de validation prioritaires réussissent sur les appareils/environnements ciblés ; les limites et coûts sont mesurés ; décision documentée de poursuivre ou de changer de solution. |
| P6 | Prototype jouable / tranche verticale | Une petite portion représentative du jeu, de l'écran titre à une zone jouable, avec déplacement, interaction, Pokémon, combat, capture, progression et sauvegarde. | La tranche est jouable de bout en bout, sur navigateur mobile, et démontre que le pipeline de création et de mise à jour fonctionne. |
| P7 | Production du contenu et des systèmes complets | Construction des régions/cartes, scénario, quêtes, PNJ, équipes, rencontres, combats, économie, progression, UI, audio et contenu final. | Le contenu prévu pour la version cible est intégré ; les systèmes fonctionnent ensemble ; les éléments manquants sont explicitement arbitrés. |
| P8 | Intégration en ligne et fonctionnalités multi-appareils | Comptes, profils, progression Web/Android, sauvegardes cloud, échanges, combats en ligne, présence sociale, invitations et mode local Android prévu. | Les parcours multi-appareils et réseau passent les tests fonctionnels, de sécurité, de reprise et de cohérence. |
| P9 | Assurance qualité, équilibrage et préparation de sortie | Tests fonctionnels, régressions, sécurité, performance, compatibilité navigateurs/appareils, équilibrage, accessibilité, sauvegarde/restauration et corrections. | Aucun défaut bloquant connu ; critères de sortie, capacité, restauration et expérience sont acceptés par le propriétaire. |
| P10 | Publication Web | Hébergement, domaine éventuel, builds, sauvegardes, observabilité, support, politique de mise à jour et mise en ligne navigateur. | Version Web publiée, accessible et surveillée ; procédure de mise à jour et de retour arrière vérifiée. |
| P11 | Application Android (APK) | Emballage ou client Android propre, compte partagé, progression synchronisée, tests appareils, distribution et mises à jour. | APK signé et testé ; parcours compte/sauvegarde et fonctionnalités Android annoncées sont validés. |
| P12 | Version Windows (optionnelle) | Étude puis production d'un exécutable Windows si le propriétaire maintient cette priorité. | Version Windows distribuable et testée, sans compromettre les versions Web et Android. |

**Dépendances importantes :**
- P3 et P4 avancent en partie en parallèle : le scénario détaillé et le Pokédex régional sont nécessaires à la production du contenu, mais ne doivent pas empêcher l'étude ni le choix raisonné du moteur.
- P5 exige un moteur/candidat suffisamment défini et un GO pratique distinct. POC ne signifie pas démarrage de la production complète.
- P6 est le passage entre faisabilité technique et production à grande échelle.
- P8 est préparée dans P2, mais son intégration réelle arrive après qu'un client jouable existe.
- P11 dépend de la stabilisation de la version Web ; P12 reste optionnelle et ultérieure.

## 3. État officiel au 21 décembre 2026

| Phase | Statut | État précis et preuves |
|---|---|---|
| P0 — Vision et périmètre | **Terminé, avec mises à jour continues** | Vision, priorité navigateur mobile, workflow depuis iPhone, compte/progression partagés, multijoueur souhaité et grandes orientations de gameplay sont documentés. Les décisions nouvelles du propriétaire sont intégrées au fil de l'eau. |
| P1 — Documentation fonctionnelle | **En cours — 9/17 sous-étapes clôturées** | Neuf sous-étapes documentaires sont maintenant marquées terminées après relecture des livrables, dont P1.03 (monde vivant) et P1.05 (rencontres/capture) au niveau des règles générales. Les autres restent ouvertes pour règles incomplètes, données de contenu, arbitrages ou audit final. Le scénario détaillé et le Pokédex régional ne sont pas encore intégrés. |
| P2 — Architecture et sécurité | **En cours — 18/19 sous-étapes engagées ; 4 terminées** | Le compteur d'activité documentaire est désormais visible : 18 sous-étapes sur 19 ont un travail ou un livrable identifiable (4 terminées, 14 encore ouvertes/en cours/documentées ou dépendantes, 1 à faire : P2.19). Les compléments récents P2.11 (présence parallèle) et P2.13 (cadre de mesure NFR) sont comptabilisés comme avancement, sans être déclarés clos. Aucun test pratique n'est revendiqué ; les arbitrages et réserves restent suivis dans le détail P2. |
| P3 — Contenus et ressources | **Partiellement documenté / intégration en attente** | Des audits et inventaires de ressources existent. Une revue documentaire dédiée aux chibis/box sprites et icônes de menu Gen 8 est publiée dans [POKEMON_BOX_AND_MENU_SPRITES_GEN8_SOURCE_REVIEW.md](resources/POKEMON_BOX_AND_MENU_SPRITES_GEN8_SOURCE_REVIEW.md) : PokéSprite est le candidat prioritaire pour les boîtes PC, PokeAPI un complément possible pour les icônes carrées. Aucun fichier n'a été importé dans cette revue ; le propriétaire confirme que toutes les autorisations nécessaires pour ces ressources ont déjà été obtenues. Le scénario et le Pokédex régional attendent les fichiers du propriétaire. Les crédits/conditions convenus doivent être conservés et la couverture finale des ressources reste à consolider. |
| P4 — Choix moteur/pile | **À faire** | Des candidats et audits existent ; aucune pile définitive n'est approuvée. GDevelop/Nakama/Showdown constituent une piste architecturale provisoire, pas un choix validé. |
| P5 — Validation pratique / POC | **Non commencé** | L'audit de validation pratique indique explicitement qu'aucun test iPhone, serveur, simulateur ou intégration Sunset Arise n'a été exécuté. |
| P6 — Prototype jouable | **Non commencé** | Aucun prototype jouable Sunset Arise n'existe. |
| P7 — Production complète | **Non commencée** | Aucun développement de production du jeu n'a commencé. |
| P8 — Intégration en ligne | **Non commencée** | Les contrats et besoins sont documentés en partie ; aucun backend Sunset Arise ni flux réel Web/Android n'est déployé. |
| P9 — QA et préparation sortie | **Non commencé** | Aucun cycle QA du jeu n'a été effectué. |
| P10 — Publication Web | **Non commencée** | Aucun build ni déploiement jouable de Sunset Arise. |
| P11 — APK Android | **Non commencé** | Aucun APK Sunset Arise produit. |
| P12 — Windows | **Non commencé / optionnel** | Aucun exécutable produit ; priorité après Web et Android. |

### Position exacte du projet

**Nous sommes dans P1 + P2, avec P3 préparée partiellement.** Le travail actuel est encore documentaire : finir les spécifications et les contrats, intégrer les résultats des revues, clarifier les décisions ouvertes, puis préparer le choix final de la pile technique (P4).

Le projet n'est donc ni au stade prototype, ni au stade développement du jeu. Il ne faut pas annoncer de pourcentage global : les phases n'ont pas le même poids et aucun calcul pondéré approuvé n'existe.

## 4. Travaux récents et état des revues

### Architecture Identité / Profils
- Contrat : [IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md](architecture/IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md).
- Modèle de menaces : [IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md](architecture/IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md).
- Traçabilité : [REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md](architecture/REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md).
- Frontières entre domaines : [DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md](architecture/DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md).
- Revue indépendante IA2 : [IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW.md](architecture/IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW.md).

**IA numéro 2 :** le propriétaire indique que la mission de revue Identité/Profils est terminée et que Lia numéro deux attend les prochaines instructions. Le rapport est bien présent dans le dépôt. Son verdict est « cohérent avec réserves importantes » ; il relève notamment la liaison d'identité, l'anti-énumération, les opérations en cours lors d'une révocation, les accès support, les versions clientes, le cycle de vie des profils et les journaux d'audit. La revue est documentaire uniquement : aucun test ni validation technique. La prochaine action de coordination est d'examiner et traiter ce rapport avant de définir une nouvelle mission. Aucune nouvelle mission n'est créée par cette feuille de route.

### Validation pratique
- [PRACTICAL_VALIDATION_STATUS_AUDIT.md](architecture/PRACTICAL_VALIDATION_STATUS_AUDIT.md) : GDevelop, Nakama, Showdown et leur combinaison restent non validés en pratique.
- Les GO nécessaires à POC/tests ne sont pas inclus dans le présent statut.

### Registre des décisions et arbitrages
- [TECHNICAL_TARGETS_AND_OWNER_ARBITRATIONS.md](architecture/TECHNICAL_TARGETS_AND_OWNER_ARBITRATIONS.md) : seuils techniques et choix réservés au propriétaire.
- Les décisions ouvertes sont conservées dans les registres spécialisés ; cette feuille de route indique leur phase, sans les recopier ni les trancher.

## 5. Prochaines actions dans l'ordre — sans changer les phases

1. Poursuivre P2.07 après la revue croisée documentaire publiée : consolider la matrice commune idempotence/statut/rétention, puis soumettre DEC-32 à DEC-39 au propriétaire ; conserver les choix non décidés comme ouverts.
2. Continuer la fermeture documentaire de P1 : vérifier les systèmes et règles encore incomplets, sans inventer le scénario ni le Pokédex régional.
3. Continuer P2 : compléter le catalogue CR-10 et les fixtures restantes de BA-06 pour P2.10 ; BA-07 a été résolu par la décision B1 approuvée ; P2.08 dispose maintenant d'un protocole logique de synchronisation et de cas SYNC-01 à SYNC-12, à relire avec les contrats dépendants avant toute proposition de clôture. Poursuivre ensuite les modèles de données, les échanges, la présence, les sessions locales et l'audit architecture.
4. Mettre à jour les inventaires P3 uniquement à partir des ressources réellement disponibles et des preuves de provenance/licence ; attendre les fichiers du propriétaire pour le scénario et le Pokédex régional.
5. Préparer la décision P4 : comparer les candidats selon les critères du projet, les coûts, le workflow iPhone, les possibilités Web/Android et les besoins réseau.
6. Présenter au propriétaire un bilan de préparation et demander ses arbitrages/GO avant P5.

Ces actions sont l'ordre de travail actuel, pas une nouvelle liste de phases. Elles seront remplacées par les prochaines actions de la même phase une fois terminées.

## 6. Règle de compte rendu pour les prochaines demandes « où en est-on ? »

À chaque demande de statut :
1. repartir de ce document ;
2. afficher les mêmes phases P0 à P12 dans le même ordre ;
3. ne modifier que les statuts et preuves réellement nouveaux ;
4. signaler séparément les changements de périmètre, les tâches ajoutées/retirées et leur justification ;
5. donner la phase active et la prochaine action concrète ;
6. ne jamais transformer une recherche documentaire en test pratique, ni une spécification en fonctionnalité implémentée.

Le document [GLOBAL_INVENTORY_AND_ROADMAP.md](GLOBAL_INVENTORY_AND_ROADMAP.md) reste l'inventaire détaillé historique des moyens et ressources. En cas de différence de statut quotidien, **la présente feuille de route maîtresse fait foi** ; les documents spécialisés restent la preuve détaillée de chaque sujet.

## 7. Historique des changements de la feuille de route

- **2026-12-21 — Version 1.0 :** création de la feuille de route maîtresse P0–P12, fixation des critères de sortie, état initial des phases et règle de mise à jour stable. Aucun moteur n'est choisi et aucun travail pratique n'est autorisé par cette création.


## 8. Décomposition officielle des phases actives P1 et P2

Les phases P1 et P2 disposent maintenant d'une décomposition détaillée et stable :
- **P1 — Documentation fonctionnelle : 17 sous-étapes**, identifiées P1.01 à P1.17 ; **9 terminées**, 8 encore ouvertes ou dépendantes.
- **P2 — Architecture, contrats et sécurité : 19 sous-étapes**, identifiées P2.01 à P2.19 ; **4 terminées**, 15 encore ouvertes ou dépendantes.

Le détail des objectifs, livrables, statuts au 21 décembre 2026, références documentaires et critères de clôture est maintenu dans [PROJECT_P1_P2_SUBPHASES.md](PROJECT_P1_P2_SUBPHASES.md).

**Règle obligatoire pour les prochains bilans :** conserver les phases P0–P12 et, pour P1/P2, les identifiants P1.01–P1.17 et P2.01–P2.19. Ne modifier que les statuts et les preuves. Toute sous-étape nouvelle, fusionnée ou supprimée doit être justifiée et historisée dans les deux documents. Le document détaillé ne crée pas une feuille de route concurrente : il développe les deux phases actives de la feuille de route maîtresse.

- **2026-12-21 — Version 1.1 :** ajout du lien vers la décomposition détaillée P1/P2 et fixation des nombres et identifiants officiels de sous-étapes.
- **2026-12-21 — Version 1.2 :** réconciliation des statuts après relecture des livrables : 9/17 sous-étapes P1 et 4/19 sous-étapes P2 clôturées au niveau documentaire. Les phases P1 et P2 restent en cours ; aucun test pratique, prototype ou développement n'est ajouté à ce bilan.

## 9. Organisation de travail ChatGPT / Lia numéro deux

La répartition de responsabilité est fixée et détaillée dans [DUAL_AI_WORKING_AGREEMENT.md](coordination/DUAL_AI_WORKING_AGREEMENT.md).

- **ChatGPT est responsable de P2** (architecture, contrats, données, persistance, sécurité et audit final).
- **Lia numéro deux est responsable de P1** (documentation fonctionnelle et audit final).
- Les deux responsables avancent de manière autonome dans leurs sous-étapes ouvertes, sans recréer les livrables déjà clôturés.
- Les échanges et rapports internes entre les deux IA sont en anglais ; les comptes rendus au propriétaire sont en français.
- Une revue croisée P1 ↔ P2 est obligatoire avant clôture des deux phases.
- Cette répartition ne modifie pas le statut de départ : **P1 = 9/17** et **P2 = 4/19** sous-étapes clôturées au 21 décembre 2026.
- Aucun POC, test pratique, développement, intégration ou déploiement n'est autorisé par cette organisation ; ces étapes conservent leur GO distinct du propriétaire.



## 10. Avancement documentaire P2 après mise en place de la répartition — 21 décembre 2026

La répartition ChatGPT/P2 et Lia numéro deux/P1 est publiée dans [DUAL_AI_WORKING_AGREEMENT.md](coordination/DUAL_AI_WORKING_AGREEMENT.md). Le mandat autonome P1 de Lia numéro deux est détaillé dans [LIA2_P1_AUTONOMOUS_MANDATE.md](coordination/LIA2_P1_AUTONOMOUS_MANDATE.md).

Travaux documentaires P2 commencés, sans changement du décompte de clôture (P2 reste 4/19) :
- **P2.10 Battle Authority :** contrat détaillé corrigé après revue IA2 ; BA-01 à BA-05 et BA-08 ont reçu des clauses plus précises ; catalogue CR-10 initial publié ; BA-06 reste partiel (fixtures B1/B4 publiées, autres domaines à compléter) ; BA-07 est résolu par B1 approuvé. Références : [contrat](architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md), [journal](architecture/BATTLE_AUTHORITY_REVIEW_REMEDIATION_LOG.md), [catalogue](architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md).
- **P2.07 Identité/Profils :** contrat renforcé après revue IA2 ; ajout du flux de récupération/liaison, des règles de révocation en vol, de l'anti-énumération, de l'audit, du support et de la matrice d'idempotence. Les arbitrages propriétaire restent ouverts. Références : [contrat](architecture/IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md), [flux récupération](architecture/ACCOUNT_RECOVERY_AND_IDENTITY_LINKING_FLOW.md), [journal](architecture/IDENTITY_PROFILE_REVIEW_REMEDIATION_LOG.md).
- **P2.17 Registre des décisions :** les arbitrages propriétaires issus des revues sont enregistrés sous DEC-32 à DEC-40 dans [ARCHITECTURE_DECISION_REGISTER.md](architecture/ARCHITECTURE_DECISION_REGISTER.md).

Ces travaux sont des corrections et compléments documentaires. Ils ne constituent ni une implémentation, ni une validation pratique, ni une autorisation de POC.


## 7. Mise à jour documentaire P2.08 — 21 décembre 2026

Un protocole logique dédié de synchronisation cloud et de résolution des conflits a été publié dans `architecture/CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md`. La matrice de traçabilité NET/SAVE et le registre des sous-étapes P1/P2 renvoient désormais à ce protocole.

**Apport documentaire :** machine d'état de synchronisation, enveloppe d'opération, promotion conditionnelle au moment du commit, gestion des écritures concurrentes, bail éventuel sans dépendance de sécurité, préservation des branches divergentes, reconnexion/curseurs/événements, matrice de défaillances et cas de conformité SYNC-01 à SYNC-12.

**Statut inchangé :** P2 reste en cours ; P2.08 n'est pas clôturée car la revue croisée des contrats et les choix techniques (stockage, bail/fencing physique, format, rétention et UX) restent ouverts. Aucun code, POC, test pratique, intégration ou déploiement n'a été effectué.

- **2026-12-21 — Version 1.3 :** clôture documentaire générale de P1.03 (monde vivant) et P1.05 (rencontres/capture) après revue de cohérence B2/B6 et des règles hors combat. P1 passe à 9/17 ; P1.04 reste ouvert pour préciser les règles génériques d'interaction. Aucun contenu scénario/Pokédex ni test pratique n'est ajouté.


## 11. Dossier d'audit indépendant et recommandation DreamMist — 21 décembre 2026

Un dossier consolidé destiné à une IA indépendante est publié dans [EXTERNAL_AI_TECHNICAL_AUDIT_BRIEF.md](coordination/EXTERNAL_AI_TECHNICAL_AUDIT_BRIEF.md). Il synthétise la vision, les règles fonctionnelles, l'architecture P2, l'état P0–P12, les revues IA2, les décisions ouvertes et les preuves manquantes. Il demande une analyse critique sans écriture dans le dépôt ni travail pratique.

**Organisation officielle des IA :**
- ChatGPT : responsable P2.
- Lia numéro deux : responsable P1.
- Aucune IA numéro un n'est définie dans l'organisation. Une IA externe peut être sollicitée ponctuellement pour un audit indépendant ; elle ne devient pas un troisième responsable permanent et ne change pas la répartition P1/P2.

**Directive propriétaire sur DreamMist :** son utilisation/réutilisation est très fortement recommandée pour les tâches orientées réalisation, afin de faciliter le développement, à condition de vérifier d'abord la faisabilité et les limites d'intégration. Pour les tâches d'analyse seule, DreamMist n'est pas requis et ne remplace pas l'analyse indépendante. DreamMist ne remplace pas automatiquement la référence provisoire GDevelop + Nakama + candidat Showdown. La compatibilité, le rôle exact et le périmètre réutilisable doivent être établis avant toute adoption.

**Statut :** cette directive est une orientation de réutilisation et une priorité d'étude, pas une intégration approuvée ni une autorisation de POC, import, développement ou déploiement. P1 reste 9/17 et P2 reste 4/19 ; aucun test pratique n'est ajouté.


## 12. Audit externe du 21 décembre 2026

Le rapport PDF de l'auditeur externe a été intégré dans [EXTERNAL_AUDIT_2026-12-21_REVIEW_AND_ACTION_REGISTER.md](audits/EXTERNAL_AUDIT_2026-12-21_REVIEW_AND_ACTION_REGISTER.md). Ce registre distingue les constats confirmés, les contradictions non résolues, les propositions et les vérifications futures.

Points de pilotage à conserver :
- Le README et les deux anciens briefs racine décrivaient une gouvernance obsolète ; le README a été réaligné et les briefs IA historiques marqués comme remplacés. La gouvernance active est ChatGPT=P2 et Lia numéro deux=P1.
- Le statut du scénario reste à vérifier par inventaire des sources : un ancien brief affirme qu'il existe, tandis que les documents P1 récents attendent les fichiers de référence. Aucun scénario ne doit être réécrit ni inventé.
- Aucune pile finale n'est adoptée. GDevelop/Nakama/Showdown restent une référence provisoire ; DreamMist est un candidat de réutilisation à évaluer, pas une adoption.
- Les propositions DreamMist (usage hébergé, fork avec simulateur/service adaptés, ou pile GDevelop/Nakama/Showdown) sont consignées pour comparaison P4/P5.
- Le POC DreamMist sur téléphone proposé par l'auditeur n'est pas autorisé par le présent audit. Un GO pratique séparé reste obligatoire.
- L'audit externe n'a pas examiné les contrats P1/P2 ; il ne remplace donc pas les revues internes ni la vérification des preuves de clôture.

Aucun statut P1/P2 ni aucune phase P0–P12 n'est automatiquement clôturé ou rouvert par la réception de cet audit.


### Revue croisée P2.08 — 21 décembre 2026

La revue documentaire croisée est maintenant publiée dans `architecture/P2_08_CLOUD_SYNC_CROSS_REVIEW.md`. Les contrats client/services, le modèle compte/profil, le cycle de vie de persistance, le protocole de synchronisation et la matrice NET/SAVE ont été comparés.

**Résultat :** aucun conflit bloquant détecté entre les invariants de parenté, candidate, promotion conditionnelle, idempotence, branches hors ligne et restauration. P2.08 reste ouverte : durée de conservation des statuts idempotents, nettoyage des candidates orphelines, atomicité physique de la promotion, intégrité des transferts segmentés, migration, UX de conflit et arbitrages de stockage/rétention restent à documenter ou décider.

Le statut détaillé P2.08 a été actualisé dans `PROJECT_P1_P2_SUBPHASES.md`. Le total officiel P2 reste **4/19 terminées** : cette revue améliore la preuve documentaire d'une sous-étape ouverte, sans la clôturer. Aucun test ou POC n'a été exécuté.


## 12. Complément de revue P2.08 — 21 décembre 2026

La revue croisée de synchronisation a été enrichie après détection d'une précision insuffisante entre le protocole cloud et le modèle général de persistance. Le modèle exige maintenant explicitement une comparaison atomique de la révision parente au point de promotion, même si un précontrôle a déjà été réalisé avant le transfert. En cas de tête cloud modifiée, la candidate reste récupérable et la tête courante n'est pas déplacée.

Références :
- [Cycle de vie et persistance §4.2](architecture/PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md)
- [Matrice de traçabilité §12.3](architecture/REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md)
- [Revue croisée P2.08 §9](architecture/P2_08_CLOUD_SYNC_CROSS_REVIEW.md)

**Effet sur l'état officiel :** P2.08 reste ouverte ; le nombre de sous-étapes clôturées ne change pas (P2 reste 4/19). Cette correction est documentaire uniquement. Les mécanismes de stockage/transaction, la rétention, les migrations et l'UX restent à instruire ; aucun test ni POC n'a été effectué.


## 13. Complément de travail P2.09 — 21 décembre 2026

Un contrat détaillé des transactions d'échange Pokémon a été publié : [POKEMON_TRADE_TRANSACTION_CONTRACT.md](architecture/POKEMON_TRADE_TRANSACTION_CONTRACT.md). Il formalise la machine d'état, les réservations, le consentement des deux joueurs lié à une version des termes, la revalidation des deux profils et Pokémon au point de commit, le transfert tout-ou-rien, l'idempotence, la reprise après déconnexion et 14 cas de conformité futurs.

Le contrat client/service renvoie maintenant vers ce document ; DEC-08 et la matrice de traçabilité NET-05 ont été actualisés. Les règles d'éligibilité des Pokémon et les effets éventuels d'un échange restent dépendants des spécifications P1 : aucune règle non fournie n'a été inventée.

**Effet sur l'état officiel :** P2.09 reste ouverte pour revue croisée et arbitrages (durées, auto-échange, rétention, stockage/coordination physique). Le total de sous-étapes clôturées ne change pas : P2 reste 4/19. Aucun code, test, POC ou intégration n'a été effectué.


## 14. Complément de sécurité et de frontières P2.09 — 21 décembre 2026

Le contrat d'échange a été raccordé au modèle de menaces et à la matrice des responsabilités :
- `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` §9 : TH-TRA-01 à TH-TRA-10 et SEC-TRA-01 à SEC-TRA-10 ;
- `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §9 : séparation Identité/Compte, Profils, Campagne/Profil, Transaction d'échange et Présence ;
- `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` §13.3 : correspondance NET-05, menaces, domaines et vérifications futures.

**Effet sur l'état officiel :** P2.09 reste ouverte pour revue finale et arbitrages. Le décompte officiel ne change pas : P2 reste 4/19. Les cas SEC-TRA sont des vérifications futures ; aucun test, code ou POC n'a été effectué.


## 15. P2.10 — fixtures Battle Authority et réconciliation BA-07 — 21 décembre 2026

Le pack [BATTLE_AUTHORITY_FIXTURE_PACK_V1.md](architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md) a été publié et relié au [catalogue CR-10](architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md). Il fournit des fixtures source-dérivées pour les frontières de niveau des Primas (N=97 à 100) et les exemples numériques/participation Multi Exp de B4. Les arrondis/reliquats, l'interprétation `s=1`, l'éligibilité niveau 100 et les K.-O. sans auteur identifiable restent explicitement conditionnels à l'approbation du propriétaire.

La relecture de B1 a confirmé que la formule Primas était déjà approuvée par le propriétaire le 20 décembre 2026 (§§5.1, 5.3 et 9). DEC-40 et le contrat Battle Authority ont été corrigés pour retirer une réserve obsolète ; BA-07 est résolu documentairement. BA-06 est partiellement avancé mais reste ouvert pour les autres cas B1–B8 et les fixtures génériques.

**Effet sur l'état officiel :** P2.10 reste ouverte ; P2 reste à 4/19 sous-étapes clôturées. Aucun code, test, POC, benchmark ou validation pratique n'a été effectué.


## 16. Revue croisée P2.10 — 21 décembre 2026

La revue [P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md](architecture/P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md) a comparé le contrat Battle Authority détaillé aux contrats interservices, de persistance, de frontières de domaines et aux sources B1/B4. Aucun conflit fondamental n'a été relevé dans les invariants de propriété, de résultat idempotent, de reprise et de séparation des données.

Une contradiction documentaire BA-07 a été corrigée : la formule des Primas était déjà approuvée dans B1, contrairement à DEC-40 et à certaines lignes historiques du contrat. Le pack [BATTLE_AUTHORITY_FIXTURE_PACK_V1.md](architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md) documente les frontières N=97–100 et les exemples/états de participation B4. Les propositions d'arrondi Multi Exp demeurent conditionnelles à l'approbation du propriétaire.

**État :** BA-07 résolu documentairement ; BA-06 partiellement avancé et toujours ouvert. P2.10 reste non clôturée. P2 reste officiellement à 4/19. Aucun test, POC, benchmark, intégration ou validation pratique n'a été effectué.


## 17. Extension des fixtures Battle Authority B2/B3/B6 — 21 décembre 2026

Le pack [BATTLE_AUTHORITY_FIXTURE_PACK_V1.md](architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md) a été étendu (V1.1) et le [catalogue CR-10](architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md) raccordé :
- B2 : K.-O. simultané, défaite équipe complète, dresseur déjà battu et frontière de sauvegarde stable ;
- B3 : utilisation d'une Potion consommant l'action, objet sans effet, action indépendante en double et interdiction de soin contre Dominant ;
- B6 : vecteurs numériques de capture en combat sans capture critique et exemples numériques de capture directe.

Ces fixtures sont dérivées des SHA sources indiqués dans le pack. Elles définissent des attentes documentaires, pas des résultats d'exécution. BA-06 reste ouvert pour les formats/restrictions B1, la couverture B2/B3 complémentaire, B5, B7/B8 et les cas génériques d'autorité, de reprise et de commit.

**État officiel inchangé :** P2.10 ouverte ; P2 reste 4/19. Aucun test, POC, benchmark ou intégration n'a été exécuté.


## 18. Extension des fixtures Battle Authority B5 — 21 décembre 2026

Le pack de fixtures V1.2 ajoute `BA-FX-B5-OBSERVATION-DEFAULT-01`, fondé sur B5 §§1.4, 8.2 et 9–10 : l'IA par défaut ne reçoit que l'état courant et les informations effectivement visibles/révélées ou explicitement autorisées. Le cas d'une connaissance préalable complète de l'équipe reste bloqué en attente de la décision propriétaire sur le scouting avancé. Le catalogue CR-10 référence la fixture.

**État :** BA-06 est partiellement avancé ; les pondérations, la qualité tactique et les benchmarks de l'IA ne sont pas évalués. Aucun test pratique n'a été exécuté. P2.10 reste ouverte et P2 reste 4/19.


## 19. Extension des fixtures Battle Authority B7/B8 — 21 décembre 2026

Le pack V1.3 et le catalogue CR-10 incluent des fixtures représentatives des transformations : exception Méga de Rayquaza, limite d'une Méga-Évolution par Dresseur, déclenchements automatiques de Primo-Kyogre et Primo-Groudon, coexistence Méga/Primo, compatibilité de Floette Éternelle versus Floette ordinaire, Zygarde Forme Parfaite et choix de variante X/Y par la gemme.

Ces cas contrôlent des règles mécaniques documentées ; ils ne prouvent pas la disponibilité des espèces dans le Pokédex régional, l'exhaustivité du catalogue de formes, les droits/assets, les animations ou le runtime. La couverture B7/B8 reste partielle.

**État officiel :** BA-06 reste ouvert ; P2.10 non clôturée ; P2 reste 4/19. Aucun test pratique n'a été exécuté.


## 20. Fixtures protocolaires génériques Battle Authority — 21 décembre 2026

Le pack V1.4 formalise des fixtures synthétiques pour les familles CR-01/02/04/06/07/08/09/10 : admission inter-profils, fencing, reprise après perte d'accusé, idempotence de commande, séquences, commit du résultat, versions épinglées, rejeu outbox, projections privées et course expiration/finalisation. Le catalogue CR-10 référence ces identifiants.

Les identifiants et empreintes symboliques ne sont pas des secrets ni de vraies empreintes cryptographiques. Ces fixtures ne sont pas exécutables et ne prouvent pas le comportement d'un stockage ou d'un simulateur. Les tests de concurrence, panne, RNG, sécurité et commit réel restent en P5 après GO distinct.

**État officiel inchangé :** BA-06 reste ouvert ; P2.10 non clôturée ; P2 reste 4/19. Aucun test pratique n'a été effectué.


## 21. Fixtures Battle Authority CR-03/CR-05 — 21 décembre 2026

Le pack V1.5 et le catalogue CR-10 ajoutent des fixtures protocolaires pour :
- CR-03 : restauration de l'état RNG exact après résolution, perte d'accusé et reprise ; si le simulateur retenu ne peut pas prouver cette restauration, le match ne doit pas être repris comme déterministe ;
- CR-05 : rejet d'une commande hors fenêtre ou d'une action illégale selon le ruleset épinglé, sans mutation de l'état, de la séquence, des PP, de l'inventaire, du RNG ou des récompenses.

Ces fixtures restent synthétiques et documentaires. Les capacités RNG du simulateur et les fixtures concrètes d'actions doivent encore être vérifiées. Aucun test n'a été exécuté.

**État officiel inchangé :** P2.10 reste ouverte, BA-06 partiel ; P2 reste 4/19.


## 22. Fixtures B1 — formats et restrictions Dominant — 21 décembre 2026

Le pack V1.6 et le catalogue CR-10 ajoutent des fixtures pour le combat simple par défaut, le combat double explicitement déclaré, la sélection Prima 3v3 (trois parmi six de chaque côté), les restrictions de capture/soins/statuts des Dominants et le déclenchement unique de leur renforcement à 50 % PV.

Les équipes concrètes, les statistiques renforcées de chaque Dominant et le choix technique d'entrée de son allié restent à définir à partir du contenu et des preuves de faisabilité. Aucun Pokémon, équipe ou donnée de scénario n'a été inventé.

**État officiel :** BA-06 reste ouvert ; P2.10 non clôturée ; P2 reste 4/19. Aucun test pratique n'a été effectué.


## 19. Extension des fixtures Battle Authority B2/B3 — V1.7 — 21 décembre 2026

Le pack [BATTLE_AUTHORITY_FIXTURE_PACK_V1.md](architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md) §13 et le catalogue CR-10 BA-GAME-03/04 ont été étendus :
- **B2 :** priorité d'événement annulant une rencontre en préparation, restrictions de fuite, capture réussie comme issue terminale, retour après victoire/défaite, sauvegarde manuelle bloquée en combat/événement, autosauvegarde uniquement à un état stable et conservation des champs persistants de campagne.
- **B3 :** restauration PV avec plafonnement, rappel valide/invalide, restauration PP, remède de statut, hausse de statistique, protection d'équipe, objets de fuite et exclusion de Cendre Sacrée en combat.

Ces cas sont des attentes documentaires dérivées de B2/B3. Ils ne spécifient pas un ordonnanceur tactique complet ni une sérialisation réelle. Les tests de reprise, d'interruption d'écriture et de résolution simultanée restent à faire en P5 après autorisation distincte.

**État officiel inchangé :** P2.10 ouverte ; P2 reste 4/19. Aucun test, POC, benchmark, intégration ou validation pratique n'a été effectué.


## 20. Extension des fixtures Battle Authority B2/B3/B8 — V1.8 — 21 décembre 2026

Le pack V1.8 ajoute à BA-GAME-12 des cas B8 couvrant l'événement post-Méga unique, la séparation Méga/Primo, la conservation des statuts, les pièges d'entrée, le comportement distinct après K.-O., le blocage de Méga sous Morphing/Imposteur, les changements de forme ordinaires et la non-importation des règles de jauge de Pokémon Legends: Z-A. Le catalogue CR-10 référence les nouveaux IDs.

La couverture B2/B3 avait également été élargie en V1.7. Ces cas sont des fixtures documentaires source-dérivées ; la compatibilité complète du catalogue de formes, la prise en charge du simulateur, le stockage et les séquences de tour ne sont pas démontrés.

**État officiel inchangé :** P2.10 ouverte ; P2 reste 4/19. Aucun test, POC, benchmark, intégration ou validation pratique n'a été effectué.


## 23. Fixtures B4/B5 — actualisation des sources et chronologie EXP — 21 décembre 2026

Après les modifications de B4 et B5 par Lia numéro deux, les SHA de ces deux sources ont été rafraîchis dans le pack de fixtures V1.9 et le manifeste du catalogue CR-10.

- **B4 :** la participation est évaluée pour chaque K.-O. ; un Pokémon entré après un K.-O. ne reçoit pas de gain rétroactif ; un participant remplacé qui porte le K.-O. reste la référence de l'enveloppe de réserve s'il n'est pas K.-O. ; les vecteurs Multi Exp activé/désactivé sont distingués. Les propositions `floor`, reliquat, `s=1`, admissibilité niveau 100 et certains K.-O. restent soumises à approbation propriétaire.
- **B5 :** §8.2 précise que l'accès anticipé à l'équipe complète du joueur n'est possible que par un scouting explicitement approuvé et déclaré dans les données de rencontre. La fixture IA par défaut reste alignée sur l'absence de connaissance cachée.

**État officiel :** BA-06 partiel ; P2.10 reste ouverte ; P2 reste 4/19. Aucun test pratique n'a été effectué.


## 11. Revue croisée P2.07 — 21 décembre 2026

La revue [P2_07_IDENTITY_PROFILE_CROSS_REVIEW.md](architecture/P2_07_IDENTITY_PROFILE_CROSS_REVIEW.md) a été publiée et le [journal de réconciliation](architecture/IDENTITY_PROFILE_REVIEW_REMEDIATION_LOG.md) actualisé.

**Résultat documentaire :** aucun conflit normatif matériel détecté entre le contrat identité/profils, le flux récupération/liaison, les contrats client/services, le modèle compte/profil, la persistance, la traçabilité NET/SAVE et le modèle de menaces.

**État :** P2.07 reste ouverte. DEC-32 à DEC-39 demeurent des arbitrages du propriétaire. La consolidation commune clé d'idempotence, charge canonique, précondition/version, statut durable, comportement de conflit et rétention reste à faire ; la propagation physique/fencing de révocation dépend des choix techniques ultérieurs. SEC-ID-01 à SEC-ID-10 ne sont pas exécutés et exigent un GO distinct.

Cette revue est documentaire uniquement : aucun fournisseur, protocole, seuil, délai, durée de rétention, code, test ou POC n'a été choisi ou exécuté. Le total officiel P2 reste 4/19 sous-étapes clôturées.


## 24. Extension des fixtures Battle Authority B2/B3 — V1.10 — 21 décembre 2026

Le pack de fixtures passe à V1.10 et le catalogue CR-10 a été raccordé aux nouveaux identifiants.

- **B2 :** fixtures documentaires supplémentaires pour les déclencheurs herbes hautes, Pokémon visibles, détection des dresseurs et interaction Dominant ; échec de capture avec consommation de Ball, absence de Ball et fuite possible, capture interdite, égalité traitée comme défaite, restrictions des boss/gardiens et persistance au retour à l'exploration.
- **B3 :** effets nommés supplémentaires pour Potion Max, Guérison, restauration PP, rappels, confusion, Muscle +, Précision +, plafonds sans effet, cibles de réserve, ordre objet-avant-attaques et exclusions du sac de combat.
- **Références :** [pack V1.10](architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md), [catalogue CR-10](architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md), [revue croisée P2.10](architecture/P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md), [journal de réconciliation](architecture/BATTLE_AUTHORITY_REVIEW_REMEDIATION_LOG.md).

**Statut :** P2.10 reste ouverte ; BA-06 est partiellement avancé. Le séquencement tactique complet B2, l'inventaire final B3, les matrices B7/B8 et les dépendances propriétaire restent ouverts. Aucun test, POC, benchmark, intégration ou validation pratique n'a été effectué.


## 25. Extension des fixtures Battle Authority B7/B8 — V1.11 — 21 décembre 2026

Le pack de fixtures passe à V1.11 et le catalogue CR-10 référence de nouveaux cas B7/Primo/B8.

- **B7 Méga :** préconditions dispositif/gemme/rencontre, ordre d'action avec la Vitesse Méga, conservation des attributs individuels, protection de la gemme, statuts, Chute Libre et absence de double application par l'animation.
- **B7 Primo :** refus d'Orbe incompatible, ordre des pièges avant transformation et indépendance du compteur Méga.
- **B8 :** remplacement des météos spéciales et ordre d'activation, non-remplacement par météo ordinaire, événement post-Méga unique, persistance des états, séparation des changements ordinaires, refus du cumul non documenté, Relais, attaques en deux tours et non-importation des règles de jauge Z-A.

**Limite importante :** les fixtures sont des cas d'interaction, pas la table exhaustive de toutes les formes officielles. Les 93 entrées de référence mentionnées dans B7 doivent être normalisées (forme, gemme, types, statistiques, talent, source) puis comparées au Pokédex réellement retenu pour Sunset Arise. Aucune disponibilité régionale, licence ou compatibilité runtime n'est déduite du catalogue de référence.

**Statut :** BA-06 reste partiel ; P2.10 reste ouverte. Aucun test, POC, benchmark, intégration ou validation pratique n'a été effectué.


## 26. Correction de traçabilité B4 — pack Battle Authority V1.12 — 21 décembre 2026

Un contrôle catalogue → pack a détecté cinq identifiants B4 référencés par BA-GAME-05/07 mais absents du corps du pack. Le §18 V1.12 les définit maintenant : entrée tardive, participant remplacé auteur du K.-O., calcul Gen V Multi Exp désactivé, calcul Multi Exp activé `s=1` conditionnel, et K.-O. séquentiels avec montée de niveau. Les attentes `s=1`, entrée tardive et arrondis restent conditionnelles aux arbitrages du propriétaire. Le SHA de B4 n'a pas changé.

**Statut :** traçabilité des cinq IDs corrigée ; BA-06 reste partiel et P2.10 ouverte. Aucun test ou POC n'a été exécuté.


## 27. Raccordement des catalogues Méga existants — Battle Authority V1.13 — 21 décembre 2026

La revue du dépôt a retrouvé deux catalogues déjà présents et les a reliés à BA-GAME-11/CR-10 :
- `MEGA_EVOLUTION_OFFICIAL_FORMS_CATALOG.md` : 93 entrées officielles de référence, 87 espèces uniques, 97 lignes techniques PokeAPI ; distinction des 48 profils Z-A officiels et de la ligne technique Mistigrix femelle non distincte.
- `MEGA_STONES_AND_PRIMAL_ORBS_CATALOG.md` : 92 Méga-Gemmes, 86 espèces, mappings explicites X/Y/Z et gemmes partagées, Orbes Bleu/Rouge.
- Réserves connues : cinq talents Z-A non confirmés, divergence Méga-Staross (profil classique 100 + Coloforce vs profil Z-A 140 sans talent), noms français à vérifier, roster Sunset Arise non décidé, 45 icônes Z-A absentes dans les répertoires audités.

Le pack V1.13 ajoute les fixtures de comptage, mapping, exceptions, séparation catalogue/roster et état des icônes. Les catalogues existent : le travail restant concerne leur validation et les dépendances contenu/asset/runtime, pas leur création.

**Statut :** BA-06 partiel ; P2.10 reste ouverte. Aucun test, POC, benchmark, intégration ou validation pratique n'a été effectué.


## 28. Réconciliation de provenance P2.10 — pack Battle Authority V1.14 — 21 décembre 2026

La vérification de cohérence a confirmé que BA-01 est déjà réconcilié dans le contrat détaillé §8 et dans le journal : les participants admissibles reçoivent leur EXP individuelle, les réservistes se partagent une seule enveloppe de 60 % et les cas d'arrondi/admissibilité non approuvés restent conditionnels. Le manifeste du pack V1.13 contenait toutefois l'ancien SHA du contrat Battle Authority. Le pack passe en V1.14 et épingle le SHA courant `53554272f03110c7a9bc5fb9406f7a4f52dee8eb`. Les SHA des sources fonctionnelles B1–B8 ont été recontrôlés et sont inchangés. Le registre P2.10 et le journal de réconciliation pointent désormais vers V1.14.

**Effet sur l'état officiel :** BA-01 confirmé réconcilié documentairement ; BA-06 reste partiel et P2.10 reste ouverte. Le total P2 reste **4/19 sous-étapes terminées**. Aucun test, POC, implémentation, benchmark ou validation pratique n'a été effectué.


## 29. Matrice d'accès de l'IA adverse B5 — Battle Authority V1.15 — 21 décembre 2026

Publication de `docs/architecture/B5_AI_INFORMATION_ACCESS_MATRIX.md` et de 12 fixtures supplémentaires au §21 du pack. La matrice sépare données de rencontre de l'IA, état visible/révélé, informations cachées du joueur, commandes non résolues, RNG et scouting. La règle par défaut reste limitée aux informations courantes, révélées ou explicitement autorisées ; aucun scouting implicite.

Les arbitrages P1-11-A (connaissance préalable de l'équipe complète) et P1-11-B (étendue du scouting) restent au propriétaire. La durée de rétention des révélations, les paramètres tactiques et la calibration restent ouverts. Aucun test, benchmark ou POC n'a été exécuté.


## 29. Matrice de décision tactique de l'IA adverse B5 — Battle Authority V1.16 — 21 décembre 2026

Publication de `docs/architecture/B5_AI_TACTICAL_DECISION_MATRIX.md` et ajout de 14 fixtures au §22 du pack, reliées à BA-GAME-13. Le pipeline impose l'observation autorisée, la génération de candidats, le filtre de légalité avant scoring, l'évaluation, les contraintes de rencontre, le départage RNG autoritatif, puis la revalidation par le moteur. Les familles tactiques couvertes comprennent attaques, statuts, boosts, récupération, changements, objets, doubles, Méga, profils sauvages, égalités et équité.

Les coefficients, seuils, profils, profondeur d'anticipation, scouting, mémoire des révélations et cible Run & Bun restent non validés. Aucun test, benchmark, POC ou intégration n'a été exécuté.


## 30. Renforcement du corpus de conformité Battle Authority — V1.17 — 21 décembre 2026

Le pack Battle Authority V1.17 (§23) et le catalogue CR-10 ont été étendus avec des cas documentaires supplémentaires : les deux issues possibles de la course expiration/finalisation (BA-02), le rejet d'un ancien propriétaire à chaque frontière d'effet durable (BA-03), le crash du publisher avant envoi et la perte d'accusé après application par le consommateur (BA-04), la reprise du compteur de commande après reconnexion (BA-05), et la reprise idempotente d'un commit RESULT_PENDING après expiration du bail d'exécution (CR-06).

Les nouveaux IDs sont BA-CR02-02/03, BA-CR01-03, BA-CR08-02/03, BA-CR04-03 et BA-CR06-02. Les clauses du contrat détaillé étaient déjà présentes ; cette livraison améliore la reproductibilité des scénarios et la traçabilité catalogue → fixture, sans introduire de technologie ni arbitrage propriétaire.

**Statut :** BA-06 reste partiel ; P2.10 reste ouverte ; P2 demeure à **4/19 sous-étapes terminées**. Aucun test de concurrence, crash, stockage, broker, fencing ou simulateur n'a été exécuté.


## 31. Réception et archivage de la bible du scénario — 21 décembre 2026

Le propriétaire a transmis le PDF **« Fan game Pokémon – bible du scénario »** (60 pages, daté du 16 décembre 2026). Une section dédiée a été créée :

- [Index scénario et décisions](scenario/README.md)
- [Bible complète — transcription des 60 pages](scenario/FAN_GAME_SCENARIO_BIBLE.md)
- [Registre des divergences et décisions à demander](scenario/FAN_GAME_SCENARIO_DECISION_REGISTER.md)

La transcription conserve les formulations, propositions et points « reste à décider » du PDF sans arbitrage silencieux. La revue initiale a consigné 18 sujets à confirmer ou compléter (dont divergences entre listes de champions, chronologie de Luc, attribution de l'arène de Johtomne, déclenchement du Coliseum, règles de soin et décisions de fin). La répartition des 17 plaques a été contrôlée arithmétiquement et totalise bien 7 + 6 + 4.

**Limites et statut :** l'image de carte de la page 4 est décrite dans le document textuel, mais le PDF binaire original n'a pas été ajouté au dépôt par cette intégration. Les données de Pokédex, équipes, inventaire, recettes, ressources et récompenses reportées aux pages 54–60 restent à fournir. Aucun arbitrage créatif n'est réputé approuvé par le présent archivage. Le registre P1/P2 a été actualisé uniquement pour refléter la réception de la source : P1.16 passe de « En attente du propriétaire » à « En cours — source scénario reçue, extraction P1 à réaliser ». Aucun autre statut P1/P2 n'est modifié ; P2 reste à 4/19.


## 32. Intégration documentaire Battle Authority B1–B8 — V1.18 — 21 décembre 2026

Publication de [BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md](architecture/BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md), qui relie les responsabilités fonctionnelles B1–B8 aux frontières d'autorité : admission/snapshot, commandes, objets, IA, capture, changements, Méga/Primo/formes, K.-O./récompenses et résultat final/persistance. Le pack de fixtures passe en V1.18 avec huit fixtures d'intégration ; le catalogue CR-10 les relie à BA-GAME-14 ; le contrat détaillé §25 et le journal de remédiation §14 sont actualisés.

Les points non résolus restent explicitement ouverts : ordonnanceur B2, cas conditionnels Multi Exp B4, scouting/calibration B5, roster/assets/runtime B7/B8 et entrées scénario/Pokédex. Aucun contenu de scénario n'a été inventé. P2.10 reste ouverte, BA-06 partiel et P2 reste à 4/19. Aucun test, POC, benchmark, intégration ou validation pratique n'a été exécuté.


## 33. Audit de traçabilité protocolaire Battle Authority — 21 décembre 2026

Publication de [BATTLE_AUTHORITY_PROTOCOL_TRACEABILITY_AUDIT.md](architecture/BATTLE_AUTHORITY_PROTOCOL_TRACEABILITY_AUDIT.md). L'audit confronte le contrat détaillé §§5–6 et 11–13 aux fixtures V1.17/V1.18 et au catalogue CR-10.

Les garanties déjà documentées (identité/hash de commande, séquences participant, fencing, outbox/rejeu, course expiration/finalisation et commit terminal) sont reconnues comme existantes ; aucune fixture redondante n'a été ajoutée. Trois lacunes de précision sont isolées : réservation atomique d'un même `command_id sous soumissions simultanées, atomicité effet métier/inbox côté consommateur, et récupération d'un trou ou d'un événement hors ordre. La rétention post-combat des commandes reste à arbitrer.

**Statut officiel inchangé :** P2.10 reste ouverte, BA-06 reste partiel et P2 reste à 4/19 sous-étapes clôturées. Aucun code, test, POC, benchmark, intégration ou validation pratique n'a été réalisé.


## 34. Proposition d'addendum protocolaire Battle Authority — 21 décembre 2026

Le contrat détaillé [Battle Authority §26](architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md) propose des règles pour la réservation atomique des commandes, l'effet consommateur couplé à l'inbox/cursor et la récupération des séquences d'événements manquantes. Ces règles restent explicitement **en attente d'approbation du propriétaire** ; elles ne changent pas le baseline fonctionnel approuvé.

L'audit de traçabilité et la revue croisée ont été alignés sur cette proposition. Aucun nouveau fixture n'a été ajouté avant arbitrage. La rétention post-combat reste à décider. **P2.10 reste ouverte, BA-06 reste partiel ; aucun test, POC, benchmark ou validation pratique n'a été exécuté.**


## 35. Matrices de reprise protocolaire Battle Authority — 21 décembre 2026

Publication de [BATTLE_AUTHORITY_PROTOCOL_RECOVERY_DECISION_TABLE.md](architecture/BATTLE_AUTHORITY_PROTOCOL_RECOVERY_DECISION_TABLE.md), document compagnon de l'audit §33 et de la proposition d'addendum §34. Il transforme les trois lacunes GAP-01 à GAP-03 en tables de cycle de vie, points de crash/reprise, règles candidates de curseur contigu et décisions propriétaire encore ouvertes.

Le document distingue les effets consommateur transactionnels locaux des effets externes nécessitant idempotence aval ou réconciliation. Il ne choisit aucune technologie, durée de rétention, portée de clé, politique de poison-event ou format de snapshot. Toutes les règles restent des propositions non approuvées ; aucun nouveau fixture n'est ajouté avant arbitrage. **P2.10 reste ouverte, BA-06 partiel, P2 reste à 4/19 ; aucun code, test, POC, benchmark ou validation pratique.** Aucun fichier du scénario n'a été consulté.

## 20. Réconciliation des frontières de domaines P2.03 — 21 décembre 2026

La matrice `architecture/DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §8.1 a été réconciliée avec les contrats Identité/Profils, client/services, persistance et suppression les plus récents. Les points précédemment listés comme des écarts génériques sont maintenant classés selon leur état réel : suppression et fencing logique précisés ; import/restauration avec responsabilités réparties précisées ; révocation revalidée au point d'effet durable ; idempotence et responsabilité par domaine précisées. Restent ouverts la reprise d'une création de profil partielle, la propagation physique du fencing, les garanties physiques transaction/outbox-inbox, la preuve interservices et les politiques de rétention.

Le statut P2.03 a été actualisé dans `PROJECT_P1_P2_SUBPHASES.md`. P2.03 reste ouverte et P2 reste à **4/19** sous-étapes clôturées. Aucun choix fournisseur, schéma API, code, test, POC ou validation pratique n'a été ajouté.

## 21. Première réconciliation des possessions d'objets P2.04 — 21 décembre 2026

La lecture croisée du catalogue métier, du modèle compte/profil/sauvegarde, des frontières de domaines, du cycle de persistance et des contrats client/services confirme les propriétaires principaux des données : Compte/Identité, Profils, Campagne/Profil, Collection Pokémon, Inventaire/Économie, Référentiel de contenu, Échange, Battle Authority, Présence/Session et Synchronisation/Sauvegarde. Les relations campagne/profil, collection/profil, snapshot de combat/instance Pokémon et transaction d'échange/propriété de collection sont explicitement séparées.

Un point de modèle reste toutefois insuffisamment défini : le catalogue cite un objet tenu dans les attributs de `OwnedPokemon`, tandis que `InventoryEntry` porte les quantités d'objets, sans préciser la représentation canonique de la possession, le retrait de l'inventaire lors de l'équipement, ni le traitement lors de l'utilisation ou du transfert du Pokémon. Le catalogue et le registre P2.04 signalent désormais cette lacune comme décision ouverte. La revue a également clarifié qu'une donnée incluse dans la lignée de sauvegarde de campagne n'est pas, de ce seul fait, possédée par le domaine Campagne : la collection Pokémon conserve l'autorité sur les instances/équipes/PC et Inventaire/Économie sur les quantités et monnaies. Cette distinction sépare périmètre d'agrégat de persistance et propriété métier, conformément au tableau des domaines du catalogue. Aucune règle fonctionnelle P1 ni structure physique n'a été inventée.

La revue des relations de quêtes a identifié un second point ouvert : `ObjectiveProgress` est cité avec `QuestInstance` et `ObjectiveDefinition`, mais les sources ne précisent pas son identité stable, son rattachement exact à l'instance, la version de définition référencée, ni les cardinalités/contraintes d'unicité. Le catalogue et le registre P2.04 le consignent comme lacune de modèle, sans fixer de contrainte non approuvée. La lecture croisée des contrats d'échange, de combat et de persistance n'a pas révélé de contradiction supplémentaire dans leurs frontières principales : le snapshot de combat reste distinct du Pokémon persistant, le transfert de propriété n'intervient qu'au commit atomique de l'échange, et les révisions de sauvegarde restent dans une lignée sans réécriture de l'historique. L'audit des relations Party/PC confirme l'invariant logique d'une seule position de collection par Pokémon et le rôle de simples références pour les équipes prédéfinies, mais les identités stables des positions, les contraintes d'unicité des memberships ordonnés et la cardinalité/propriété des emplacements de boîtes PC ne sont pas définies par les sources. Cette lacune est enregistrée dans le catalogue et le registre P2.04 ; aucune capacité ni clé physique n'est supposée.

**Statut :** P2.04 reste partiellement documentée et ouverte. Les champs exhaustifs, les données de contenu, les formules de progression et plusieurs décisions de modèle restent à établir. P2 demeure à **4/19** sous-étapes terminées. Aucun code, test, POC ou validation pratique n'a été réalisé.


## 36. Recherche documentaire des chibis / box sprites Gen 8 — 21 décembre 2026

Publication de [POKEMON_BOX_AND_MENU_SPRITES_GEN8_SOURCE_REVIEW.md](resources/POKEMON_BOX_AND_MENU_SPRITES_GEN8_SOURCE_REVIEW.md).

- **Candidat prioritaire :** PokéSprite, répertoire `pokemon-gen8`, box sprites 68 × 56 px, avec métadonnées d'espèces/formes et variantes shiny communautaires. La collection couvre Sword/Shield et ses DLC ; plusieurs espèces plus anciennes réutilisent des sprites précédents adaptés au canevas Gen 8.
- **Complément possible :** PokeAPI Sprites, icônes de menu Sword/Shield 68 × 68 px, avec variante femelle lorsqu'elle existe. Ces icônes carrées ne sont pas automatiquement interchangeables avec les box sprites.
- **Périmètre :** interfaces équipe, boîtes PC, sélection et listes/Pokédex ; distinction explicite avec les sprites de combat et d'exploration. Gen 9 exclue de cette recherche.
- **Droits :** le propriétaire confirme que toutes les autorisations nécessaires sont déjà obtenues pour les ressources concernées. Conserver les crédits et respecter les conditions convenues ; aucun blocage de droits n'est ouvert pour ces ressources.
- **État :** recherche et documentation uniquement. Aucun téléchargement massif, import, conversion, intégration UI ou test n'a été effectué. La P3 reste partiellement documentée ; aucun changement des décomptes P1/P2.


## 37. Correction de statut — autorisations des chibis Gen 8 — 21 décembre 2026

Le propriétaire confirme explicitement que **toutes les autorisations nécessaires ont déjà été obtenues** pour les ressources Pokémon concernées, y compris les box sprites et icônes de menu Gen 8 examinés dans la revue PokéSprite/PokeAPI.

La revue [POKEMON_BOX_AND_MENU_SPRITES_GEN8_SOURCE_REVIEW.md](resources/POKEMON_BOX_AND_MENU_SPRITES_GEN8_SOURCE_REVIEW.md) a été corrigée : les droits ne sont plus indiqués comme un blocage ou comme non établis. Les crédits et conditions convenus restent à respecter et à reporter dans les métadonnées de provenance. Aucun fichier n'a été téléchargé ou importé pendant cette correction documentaire.


## 38. Audit des ressources d'environnement et des shiny overworld — 21 décembre 2026

Publication de [OVERWORLD_ENVIRONMENT_AND_SHINY_POKEMON_ASSET_AUDIT.md](resources/OVERWORLD_ENVIRONMENT_AND_SHINY_POKEMON_ASSET_AUDIT.md).

- **Pokémon overworld Gen 9 :** le dépôt contient déjà 2 726 PNG dans le pack GameDataPacks Scarlet/Violet, dont 1 025 fichiers normaux et 1 025 fichiers shiny canoniques, plus 323 fichiers shiny supplémentaires pour des formes/variantes. Le mapping espèces/formes reste à vérifier ; ces comptes de fichiers ne constituent pas une validation visuelle exhaustive.
- **Pokémon overworld DS Gen 4/5 :** les packs PurpleZaffre contiennent quelques Pokémon et quelques variantes shiny, mais ne constituent pas une couverture complète de toutes les espèces et formes.
- **Environnement :** le pack DS Gen 4 comprend 11 autotiles et 47 fichiers d'animations/effets, ainsi que quelques objets. Il n'existe pas encore de collection organisée et complète de tilesets pour les sols, transitions, arbres, bâtiments, intérieurs, rochers et accessoires du monde. Aucun répertoire audio dédié n'a été trouvé.
- **Shiny visible :** le besoin du propriétaire est enregistré : le shiny doit être sélectionné avant sa première apparition, être visible dans sa palette shiny dès sa sortie de l'herbe, puis recevoir une petite animation d'étoiles et un son court déclenchés une seule fois à la révélation. Le statut shiny doit rester identique lors du passage au combat et de la capture.
- **Piste de tileset :** The Pixel Nook (Retro RPG Overworld and Indoors) est ajouté comme candidat à examiner visuellement ; il n'est ni approuvé ni importé. Les conditions d'utilisation de nouveaux packs tiers doivent être vérifiées séparément des autorisations déjà obtenues pour les ressources existantes.

**Statut :** audit documentaire et besoin fonctionnel consignés. Le pack shiny Gen 9 existe déjà dans le dépôt ; le mapping et l'intégration restent à faire. La collection de tilesets d'environnement reste incomplète. Aucun test, POC, benchmark, import de nouveau pack tiers ou intégration moteur n'a été effectué.

## 22. Revue des identités d'états PNJ et événements du monde — 21 décembre 2026

La revue croisée de `BUSINESS_DATA_MODEL_CATALOG_AND_OWNERSHIP.md`, `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md`, `CAMPAIGN_PROGRESSION_AND_STORY_GATE_ARCHITECTURE.md` et `EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md` confirme la propriété des états PNJ, dialogues et événements par la campagne privée du profil, distincte des définitions statiques de contenu. Le contrat de progression fixe déjà l'identité stable des jalons et l'idempotence du gate Coliseum ; ces règles ne suffisent toutefois pas à définir tous les états PNJ/événements.

Lacunes supplémentaires inscrites dans le catalogue et le registre P2.04 : identité stable et portée d'unicité de `NPCState`/`WorldEventState` par rapport aux définitions de contenu et à la campagne ; caractère durable ou non des choix/historiques de dialogue ; identité d'une instance de déclencheur et règles de répétition, expiration, complétion et attribution d'effet/récompense. La spécification Overworld interdit d'inventer dialogues, branches et conséquences : aucune règle fonctionnelle n'est ajoutée. Les clés physiques, cardinalités et politiques de rétention restent ouvertes.

**Effet sur l'état officiel :** P2.04 reste ouverte ; P2 reste à **4/19** sous-étapes clôturées. Revue documentaire uniquement ; aucun code, test, POC, intégration ou déploiement.


## 22. Identité des rencontres et cycle de vie des apparitions massives — 21 décembre 2026

La revue croisée de B2, B4, de la spécification exploration/hors combat, du catalogue métier, du contrat de progression de campagne, de la Battle Authority et du cycle de persistance confirme les règles fonctionnelles B2 suivantes : rencontres par hautes herbes et par Pokémon visibles distinctes dans une même zone ; capture directe d'un Pokémon visible sans combat ; apparition massive consacrée à une seule espèce, durant sept minutes, avec un maximum de douze individus simultanés et remplacement d'un individu capturé après quinze secondes tant que le groupe est actif. La probabilité de déclenchement et le renouvellement après la fin restent ouverts.

Le modèle métier ne définit pas encore l'identité stable d'une occurrence d'apparition massive, l'identité des individus générés, ni le lien de cycle de vie entre individu visible, tentative de combat/capture et instance Pokémon capturée. Il reste également à déterminer quelles données d'apparition sont éphémères ou durables, comment traiter expiration/interruption/reconnexion/restauration des apparitions et de leur remplacement en attente, et comment rendre capture/remplacement idempotents. La règle de sept minutes ne suffit pas à déduire que le compte à rebours doit être sauvegardé ou repris après rechargement/hors ligne.

Le catalogue métier consigne ces lacunes dans la nouvelle sous-section 4.3.1. Aucun identifiant physique, politique de timer, durée de rétention, nouvelle règle de spawn ou contenu régional n'a été inventé.

La revue confirme aussi que B4 définit les catégories de récompenses (ressources pour combat sauvage ; Poképièces et ressources pour combat de dresseur ; ressources, Poképièces et XP du protagoniste pour quête), mais que les quantités/tables de récompenses et tables des rencontres spéciales restent des données de contenu ouvertes. Le contrat de progression impose qu'un résultat de combat soit attesté par Battle Authority puis validé et appliqué par Campaign/Profile ; il ne doit pas écrire directement la sauvegarde. L'idempotence globale du résultat/récompense est déjà un invariant de Battle Authority. Aucun second mécanisme de récompense n'est créé ici.

**Statut :** P2.04 reste ouverte ; P2 reste à **4/19** sous-étapes clôturées. Aucun code, test, POC, intégration ou validation pratique n'a été réalisé.



## 39. Import des sprites PC/équipe et des premiers tilesets — 21 décembre 2026

Deux workflows de récupération ont été exécutés avec succès.

### Sprites Pokémon d'affichage et interface Galar

- Workflow : `.github/workflows/import-galar-ui-and-pokesprite.yml`
- Exécution réussie : https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50868236401
- PokéSprite Gen 8 : 1 352 sprites box normaux et 1 353 sprites box shiny, soit 2 710 fichiers avec cinq images de support, dans `assets/pokemon/box/pokesprite/gen8/`.
- Interface Galar : 13 fichiers du menu équipe, 56 fichiers du système de stockage PC, 23 fichiers du résumé Pokémon et 13 fichiers du sac.
- Icônes d'objets PokéSprite : 1 074 fichiers normaux et 1 074 fichiers avec contour.
- Les crédits, notices et fichiers de licence/contributeurs sont conservés dans `docs/third-party/`.

### Premiers tilesets environnement et donjon

- Workflow : `.github/workflows/import-cc0-world-tilesets.yml`
- Exécution réussie : https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50868355217
- Puny World (CC0, tuiles 16×16) : terrains, arbres, relief, chemins, eau animée, bâtiments et ressources naturelles.
- Puny Dungeon (CC0, tuiles 16×16) : base de donjon, murs, eau animée, torches, pièges et éléments interactifs.
- Sources, provenance CC0 et empreintes SHA-256 : `docs/third-party/shade-puny-tilesets/ASSET_SOURCES.md`.

**État réel :** les fichiers ont été récupérés et leur présence dans le dépôt a été vérifiée. Les sprites PC/équipe ne sont pas encore raccordés aux identifiants espèce/forme de l'interface. Les tilesets sont une première base, pas une bibliothèque complète ni une validation de leur adéquation visuelle finale. Aucun moteur, construction de carte, test runtime, POC ou benchmark n'a été lancé.


## 39. Import complémentaire de végétation — Puny Trees — 21 décembre 2026

Publication de l'extension CC0 **Puny Trees** de MarmadileManteater, qui ajoute des groupes d'arbres/forêt denses au-delà des arbres espacés du tileset de base.

- Workflow : `.github/workflows/import-puny-tree-extension.yml`
- Exécution réussie : https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50868781978
- Fichier importé : `assets/tilesets/environment/cc0/puny-trees/puny-trees-tileset.png` (1 665 octets).
- Source : https://opengameart.org/content/puny-trees
- Licence affichée par la source : CC0 1.0 ; SHA-256 et provenance : `docs/third-party/marmadilemanteater-puny-trees/ASSET_SOURCES.md`.

**Précaution d'assemblage :** l'auteur présente Puny Trees comme extension de Puny Characters. Il est conservé comme feuille supplémentaire de végétation ; aucune compatibilité automatique avec tous les autotiles Puny World n'est présumée.

**État réel des ressources monde :** trois feuilles CC0 sont désormais présentes (Puny World, Puny Dungeon, Puny Trees). Elles constituent une base de départ, pas un kit complet de cartes. Les autres besoins — diversité des bâtiments Pokémon, intérieurs, meubles, biomes, transitions, rochers/props et effets — restent à couvrir. Aucun montage de carte ni test moteur n'a été effectué.


## 40. Récupération d'une feuille candidate pour maisons et intérieurs — 21 décembre 2026

- Workflow : `.github/workflows/import-modern-houses-candidate.yml`
- Exécution réussie : https://github.com/pavirwilliam-web/pokemon-sunset-Arise-/actions/runs/50869020111
- Fichier récupéré : `assets/tilesets/candidates/cc0/ritpop-modern-houses/tiletest.png` (18 513 octets).
- Créateur : Ritpop ; source : https://opengameart.org/content/modern-houses-tileset-topdown
- Licence indiquée par la source : CC0.
- Provenance, dimensions du fichier et SHA-256 : `docs/third-party/ritpop-modern-houses/ASSET_SOURCES.md`.

**Statut :** la feuille est conservée comme candidate, pas encore validée pour composer les cartes. La source indique un usage top-down et des maisons/intérieurs, mais la grille de tuiles exacte, la palette et la compatibilité avec Puny World doivent encore être vérifiées visuellement avant de la promouvoir dans les tilesets actifs.


## 23. Propriété et persistance des captures et récompenses — 21 décembre 2026

La revue croisée de B2, B4, B6, du catalogue métier, du contrat Battle Authority, du contrat d'échange, du modèle de sauvegarde et des frontières de domaines confirme les propriétaires : Collection Pokémon possède les OwnedPokemon capturés ; Inventaire / Économie possède les quantités de Poké Balls, les ressources et les Poképièces ; Battle Authority possède le résultat du combat ; Campaign / Profile valide et applique les conséquences de campagne. La lignée de sauvegarde du profil conserve ces données sans fusionner leurs propriétaires métier.

Les contrats existants couvrent déjà l'identité result_id, le commit au plus une fois des conséquences d'un résultat de combat, l'identité durable des EconomyOperation et l'invariant général d'idempotence des récompenses, consommations et opérations de monnaie. B4/B2 définissent les catégories de récompenses, mais les quantités et tables concrètes restent des données de contenu ouvertes. Aucune règle de montant ou de récompense n'est ajoutée.

Une lacune distincte subsiste pour l'acquisition par capture : B2/B6 couvrent les tentatives en combat et la capture directe hors combat, cette dernière ne créant aucun battle_id. Le catalogue ne définit pas l'identité durable d'une tentative, le lien entre individu ciblé, tentative, consommation de Ball et pokemon_instance_id créé, ni la reprise idempotente après une réponse perdue. La frontière de récupération entre la consommation détenue par Inventaire / Économie et la création détenue par Collection Pokémon n'est pas explicitée. Pour la capture en combat, le résultat de capture doit également rester distinguable des récompenses ordinaires de victoire. Ces lacunes sont ajoutées au catalogue §6.6 et au descriptif P2.04 ; aucune transaction physique ni nouvelle règle de capture n'est présumée.

**Statut :** P2.04 reste ouverte ; P2 demeure à **4/19** sous-étapes clôturées. Aucun code, test, POC, intégration ou validation pratique n'a été réalisé.



## 41. Identité et reprise des récompenses de quêtes — 21 décembre 2026

La revue croisée du catalogue métier, de l'architecture de progression, du contrat de persistance, de B4, du brief économie P1.14 et du contrat Battle Authority confirme la séparation des autorités : Campaign / Profile possède les instances de quête, les faits de progression, l'éligibilité/réclamation et l'expérience du protagoniste ; Inventory / Economy possède les quantités d'objets, les Poképièces et les EconomyOperation ; Content Catalogue possède les définitions de récompenses versionnées. B4 établit que les quêtes peuvent accorder ressources, Poképièces et expérience du protagoniste, sans expérience directe aux Pokémon. Les quantités et tables restent à définir par le contenu.

La lacune ne porte pas sur une nouvelle règle de récompense, mais sur son modèle durable : identité et unicité du claim/grant, distinction entre objectif achevé, quête achevée, récompense éligible, réclamation acceptée et effets appliqués, lien traçable vers chaque EconomyOperation et vers l'effet d'expérience protagoniste, ainsi que reprise idempotente d'une attribution partielle après panne ou réponse perdue. Le contrat générique de persistance exige déjà des opérations composées récupérables ; le result_id de Battle Authority ne couvre que les commits de résultats de combat et ne définit pas l'identité d'une réclamation de quête. Les propriétaires métier restent distincts, même dans la même lignée de sauvegarde.

Le catalogue §5.5 et §12 et le registre P2 sont enrichis. Aucune politique de claim, cardinalité, clé physique, transaction, outbox/inbox ou compensation n'est présumée ; aucune règle de montant n'est ajoutée.

**Statut :** P2.04 reste ouverte ; P2 demeure à **4/19** sous-étapes clôturées. Aucun code, test, POC, intégration ou validation pratique n'a été réalisé.


## 42. Frontière de propriété des objets et stockage — 21 décembre 2026

La revue du catalogue métier, de B3, de P1.14, de la progression de campagne et de B4 confirme trois autorités distinctes : Content Catalogue possède les définitions d'objets versionnées ; Inventory / Economy possède les quantités `InventoryEntry` et les opérations qui les modifient ; Campaign / Profile possède les faits de quête et de progression. B3 ne définit que le sous-ensemble des objets utilisables en combat et exclut les objets clés et ceux exclusivement utilisables hors combat des actions de combat.

La décision P1.14 confirme que le modèle global reste incomplet : catégories de rangement, capacité/limites, empilement, consommables hors combat, objets clés/de quête, transfert vers PC ou stockage et acquisition/consommation hors combat ne sont pas définis. Les documents ne permettent pas de conclure si un objet clé/de quête doit être un InventoryEntry quantifié, un fait de campagne ou une représentation liée évitant le double comptage. `PCStorage` désigne le rangement des Pokémon et ne prouve pas l'existence d'un stockage d'objets dans le PC.

Le catalogue §7.4 et §12 ainsi que le registre P2.04 sont enrichis pour tracer ces frontières et dépendances. Aucune règle de perte, consommation, transfert, capacité, empilement, persistance ou stockage n'est ajoutée ; aucune architecture physique n'est choisie. Le périmètre fonctionnel non résolu demeure une dépendance P1.14.

**Statut :** P2.04 reste ouverte ; P2 demeure à **4/19** sous-étapes clôturées. Aucun code, test, POC, intégration ou validation pratique n'a été réalisé.


## 43. Objets tenus, consommation automatique des Baies et échanges — 21 décembre 2026

La revue ciblée du catalogue métier, de B3, de B2/B4, du contrat d'échange, de la persistance et du brief économie confirme que `OwnedPokemon` peut porter une référence d'objet tenu, tandis que `InventoryEntry` porte les quantités d'objets. Le catalogue précise déjà que cette référence ne constitue pas une seconde preuve de propriété et que la relation de garde/comptabilisation entre les deux n'est pas définie. Il n'existe donc pas de base documentaire pour décider si l'équipement retire une unité de l'inventaire, comment un objet est détaché, ni comment éviter qu'une même unité soit comptée deux fois.

B3 §11.1 sépare explicitement les Baies tenues et leurs déclenchements automatiques des actions ordinaires du sac de combat. Les règles B3 relatives aux objets consommés depuis le sac ne définissent donc pas le cycle durable d'une Baie déclenchée automatiquement : identité de consommation, lien au résultat autoritaire du combat, mise à jour de l'objet tenu et reprise sans double consommation après rejeu ou réponse perdue restent à préciser. Le document B3 renvoie ce sujet à un système dédié d'objets tenus ; aucune règle supplémentaire de Baie n'est inventée ici.

Le contrat Trade §5 indique explicitement que l'éligibilité des objets tenus et leurs effets d'échange doivent provenir des spécifications P1. Son commit atomique actuel décrit les transferts des deux Pokémon et le résultat de transaction, mais ne spécifie pas si l'objet tenu accompagne le Pokémon, est détaché ou produit une opération d'inventaire. L'atomicité de propriété du Pokémon ne permet pas de présumer l'une de ces règles. Il faut encore définir la frontière de commit/récupération entre Collection Pokémon et Inventaire / Économie pour préserver la cohérence sans perte ni duplication.

**Effet documentaire :** le catalogue §6.3 et le registre P2.04 sont enrichis pour tracer explicitement la séparation B3 et le renvoi P1 du contrat Trade. Les règles d'équipement/retrait, de comptabilisation, de consommation automatique, de persistance et de transfert restent ouvertes. P2.04 demeure partiellement documentée ; P2 reste à **4/19** sous-étapes clôturées. Aucun code, test, POC, intégration ou validation pratique n'a été réalisé.


## 44. Importations et complétude de la bibliothèque — 23 décembre 2026

Cette mise à jour distingue les fichiers réellement importés, les fichiers volontairement exclus, les index de ressources et les extractions encore en cours. Elle ne clôt aucune phase de documentation, d'architecture ou de validation du moteur.

### 44.1 Méga-Évolutions — import terminé

- Workflow d'import EBDX : run 51272392047, succès.
- Source épinglée : ChromeValiant/Pokemon-Essentials-21-With-Unofficial-EBDX, commit 884b3c798e780a4403e997a83c65de2512da3c20.
- 93 entrées du Pokédex Méga ; 96 formes visuelles représentées dans le pack (variantes Magearna/Tatsugiri comprises).
- 384 sprites de combat front/dos normaux et shiny ; 48 paires d'icônes PC Gen 9 normales/shiny ; total 480 fichiers.
- Audit SHA-256 : 480/480 valides ; couverture actuelle : 93/93 entrées avec icônes normales et shiny, 96/96 formes visuelles avec les quatre sprites de combat.
- Les 48 anciennes paires d'icônes restent celles du pack PokéSprite Gen 8 ; aucun doublon n'a été créé.
- Rapport : bibliotheque/01_POKEMON/MEGA_COUVERTURE/COUVERTURE_MEGA_93_FORMES.md.
- Primo-Résurgence reste séparée : les icônes Groudon/Kyogre normales et shiny sont déjà présentes (2/2).

Les dix GIF Méga consignés dans le README ne sont pas présents en binaires dans le dépôt. Le workflow IMPORT_OWNER_MEGA_GIFS fonctionne maintenant en mode attente sans échouer en l'absence des fichiers. Ces GIF restent un complément facultatif : la couverture des sprites de combat est déjà assurée par les 96 formes EBDX. Leur import attend le dépôt des fichiers dans incoming/mega-gifs/.

### 44.2 Re:Union DX — réconciliation terminée, pas de nouvel import requis

- Workflow RECONCILE_REUNION_DX_STAGING_AND_LIBRARY : run 51273176667, succès.
- 19 171 ressources recensées dans le staging : 18 490 importées dans assets/reunion-dx/library/ ; 681 exclues explicitement par la politique existante, car Pokémon Z est la source UI retenue.
- 0 ressource manquante ; 0 différence de taille ou de SHA-256 ; les 681 fichiers exclus restent préservés dans le staging.
- Les 4 416 ressources personnages/PNJ et les 569 ressources environnement/tilesets sont déjà présentes dans la bibliothèque source avec les mêmes empreintes que le staging.
- Index des 569 ressources environnement : bibliotheque/04_TILESETS/REUNION_DX_IMPORT_INDEX.csv.
- Rapport : assets/reunion-dx/RECONCILIATION_STAGING_VS_LIBRARY.md.

Ne pas relancer l'import des 4 416 personnages/PNJ ou des 569 tilesets. Ne pas promouvoir les 681 fichiers UI exclus sans changement explicite de la politique de sélection d'interface.

### 44.3 Pokémon Z — espèces originales et ressources ciblées

- Comparaison du PBS avec la référence officielle PokéAPI épinglée : 1 018 entrées PBS analysées ; 17 espèces originales/exclusives identifiées ; 1 000 espèces officielles exclues ; Missingno (5 fichiers) exclu du Pokédex et conservé comme ressource auxiliaire.
- 70 battlers sont associés aux 17 espèces ; 70/70 copies de bibliothèque ont une empreinte SHA-256 identique.
- Index : bibliotheque/01_POKEMON/POKEMON_Z_EXCLUSIVES_INDEX.md ; données PBS structurées : bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z/POKEMON_Z_EXCLUSIVE_SPECIES_DATA.json.
- Sudrasil n'avait pas ses deux fichiers shiny dans le lot initial. Cherrilier et Gourmaus déclarent chacun deux formes PBS, mais une seule série de battlers était identifiée ; Constellar possède des suffixes _1 à interpréter.
- Six slots protagonistes A–F sont définis dans metadata.txt. Des fichiers de même nom existent dans d'autres packs, mais leurs empreintes diffèrent ; ils ne sont pas considérés comme les binaires Pokémon Z confirmés.

Workflow d'extraction ciblée : run 51274228503 a téléchargé et analysé l'archive (36/42 références de sprites protagonistes trouvées, Sudrasil shiny 0/2), mais sa publication a échoué car elle tentait d'ajouter deux fichiers shiny absents. Le second run 51274327553 est en cours sur l'ancienne révision du commit step. Pour éviter de versionner l'archive temporaire de 826 Mo, le dépôt possède maintenant un .gitignore pour work/ et node_modules/, et le workflow sur main stage uniquement les dossiers/rapports ciblés avec des tests d'existence. Cette correction déclenche un troisième run après la fin du run en cours ; ne pas relancer manuellement. Après publication, lire les rapports pour connaître les six références protagonistes restantes et les candidats de formes 996/998/1012.

### 44.4 Données de craft et talents Pokémon Z

- Audit source craft : run 51272467465, succès. 255 scripts analysés ; 38 scripts candidats avec termes craft ; 118 correspondances dans Crafteo ; 69 entrées PBS items liées aux ingrédients/fabrication ; 64 entrées de culture de baies.
- Rapports : bibliotheque/09_DONNEES_ET_MECANIQUES/catalogues-pokemon-z/RAPPORT_AUDIT_CRAFT_SOURCE_POKEMON_Z.md et .json.
- Cet audit identifie les sections candidates mais ne constitue pas encore l'extraction structurée des recettes, quantités, effets et conditions de déblocage. Cette étape reste ouverte.
- Un déclenchement push supplémentaire (run 51275640401) a échoué avant extraction parce que les entrées workflow_dispatch n'étaient pas disponibles dans l'événement push et que MEGA_FILE_URL était vide. Le rapport du run réussi 51272467465 reste la référence ; ne pas relancer l'audit complet pour cette seule erreur. Avant la prochaine extraction de recettes, utiliser un déclenchement manuel avec le lien MEGA ou corriger les valeurs par défaut du workflow.
- Audit talents : run 51272998485, succès ; rapports internes publiés.
- Audit CT officiel : reste abandonné sur demande du propriétaire ; ne pas le relancer.

### 44.5 Ressources restant réellement à importer ou à fournir

1. Lire le résultat du workflow d'extraction ciblée Pokémon Z ; compléter les formes et ressources originales uniquement selon les preuves trouvées.
2. Importer les dix GIF Méga si le propriétaire les redépose dans incoming/mega-gifs/.
3. Audio : ambiances, sons de déplacement/interactions et bruitages complémentaires restent à acquérir depuis une source autorisée ; les musiques restent en attente des fichiers ROM fournis par le propriétaire.
4. Textes et polices : corpus propre au jeu et polices retenues à fournir/sélectionner ; ne pas inventer les textes du scénario.
5. Cartes et Pokédex régional : les documents originaux sont déjà importés ; extraction structurée et croisement des 54 pages restent à effectuer, sans résoudre les incohérences de scénario réservées à Lia numéro deux.
6. Objets : les ressources et les 906 entrées sont déjà acquises ; l'association des icônes aux entrées reste un travail de structuration, pas une nouvelle récupération générale.
7. Interface : la sélection Galar/Montblanc est déjà acquise ; l'assemblage et l'adaptation des écrans relèvent des étapes de conception/architecture ultérieures, pas d'une nouvelle importation.

### 44.6 Garde-fous de suivi

- Une ressource présente dans assets/reunion-dx/library ou une autre bibliothèque source ne doit pas être déclarée absente uniquement parce qu'elle n'a pas été recopiée dans une catégorie de bibliothèque organisée.
- Une ressource exclue par politique n'est pas une ressource manquante.
- Un audit de couverture ne prouve pas une compatibilité moteur.
- Ne jamais écraser un fichier existant différent ; conserver provenance, crédits et SHA-256.
- La documentation reste prioritaire : aucun prototype ni développement du moteur n'est démarré par cette mise à jour.


## 45. Tranche jouable J0–J7 — autorisation limitée du propriétaire (24 décembre 2026)

**Autorisation :** le propriétaire a explicitement donné GO pour la mission `docs/FIRST_PLAYABLE_SLICE_MISSION.md`. Cette autorisation couvre uniquement le périmètre J0–J7 décrit dans cette mission (TypeScript strict, Vite, Phaser 3, `@pkmn/sim`, prologue Unovar réduit, navigateur mobile portrait, sauvegarde locale). Elle prime sur les anciennes mentions générales d'absence d'autorisation pour ce seul périmètre. Elle ne valide pas le moteur en pratique, ne modifie pas les phases P0–P12 et n'autorise ni backend, ni comptes, ni multijoueur, ni Android, ni achat, ni modification de Toryguite. La publication d'assets protégés reste soumise à l'inventaire des fichiers et à l'accord spécifique demandé par la mission.

### 45.1 J0 — audit documentaire et technique

**Statut : TERMINÉ — audit statique du dépôt uniquement.** Consultation ciblée de la mission, de la feuille de route, de la décision Phaser, des documents de combat, de la bible/du registre de scénario et des index d'assets. Aucun clone local, aucune installation, aucun test, aucune exécution de code, aucune intégration et aucun déploiement n'ont été effectués.

**État technique vérifié :**
- La racine ne contient pas encore de `package.json`, de `vite.config`, de dossier `src/` ni de projet Phaser/Vite jouable. Les 65 workflows GitHub Actions visibles sont principalement des audits, imports et générations de données ; aucun pipeline général de lint/tests/build/Pages pour le jeu n'a été identifié.
- La base statique `data/battle/gen9_battle_database.json` est présente (4 686 498 octets) et son audit documente 911 Pokémon/formes, 685 attaques et 50 896 entrées de learnsets Gen 9. Les trois starters sont présents dans cette base : Bulbizarre (`bulbasaur`), Ouisticram (`chimchar`) et Grenousse (`froakie`). Les attaques marquées niveau 1 sont respectivement `growl/tackle`, `leer/scratch` et `growl/pound`. Ce contrôle de données ne prouve pas que le simulateur fonctionne dans Safari ni que les traductions françaises sont prêtes.
- Le snapshot tiers présent est `pokemon-showdown@0.11.11`, avec son code source et sa licence MIT. Son `package.json` ne déclare pas `@pkmn/sim` comme dépendance ; aucun projet applicatif racine ne référence encore cette bibliothèque. L'intégration et la vérification de l'API `@pkmn/sim` restent donc le point critique de J2.
- Les cartes de `bibliotheque/05_CARTES/` sont actuellement des index/documentations, pas des cartes jouables Phaser. 507 fichiers `Map001.rxdata` à `Map507.rxdata` sont référencés dans les données sources Pokémon Z, mais aucune correspondance vérifiée entre ces cartes et Unovar n'a été établie. Les RXDATA ne sont pas directement utilisables par Phaser.
- Le pack Analog Studios Forest Village v2 est présent avec 46 planches annoncées, des étals, boutiques, bâtiments et intérieurs ; sa provenance CC0 1.0 est documentée dans son propre dossier. C'est un candidat solide pour composer un marché, pas une carte Unovar déjà assemblée.
- Les tilesets Pokémon Z et les packs Analog Studios Fantasy/Dungeon fournissent des candidats d'extérieurs, de forêt, de marais, de végétation et d'intérieurs. Aucun assemblage de route/jungle Unovar avec collisions et connexions n'est validé.
- Le pack overworld Gen 5 contient notamment `BW_192_Champion_Cynthia.png`, ainsi que des sprites génériques de docteur/infirmière. Aucun sprite overworld correspondant avec certitude au rival Luc n'a été identifié. Les candidats présents ne sont pas encore validés visuellement dans le moteur.
- Les CSV PokéAPI et la base Showdown fournissent des données de référence, mais aucune table de rencontres sauvages propre à Unovar ni aucun Pokédex régional final n'ont été confirmés dans ce périmètre.
- La provenance CC0 du pack Forest Village est documentée. Les permissions rapportées par le propriétaire pour des packs de sprites ne sont pas une preuve de licence Pokémon ni une validation indépendante de leur périmètre de redistribution. Les sprites Pokémon, cris et musiques restent exclus d'une publication publique par défaut ; la bande-son BW2 est exclue.

**Limites :** les résultats ci-dessus sont des vérifications de présence, de structure et de documentation GitHub. Ils ne valent ni inspection visuelle exhaustive, ni test d'intégration, ni validation de performance, ni avis juridique.

### 45.2 Estimation de travail — J1 à J7

Estimations en jours de travail, sous réserve que les portes d'arrêt soient respectées et que les décisions du propriétaire arrivent sans délai. Ce ne sont pas des dates calendaires ni des garanties.

| Jalon | Travail principal | Estimation |
|---|---|---:|
| J1 | Squelette Vite/Phaser/TypeScript, lint, Vitest, CI, page vide HTTPS accessible sur iPhone | 0,5–1 j |
| J2 | Preuve `@pkmn/sim` dans Safari, starter data, déterminisme, mesure du bundle et du chargement | 1–2 j |
| J3 | Façade `BattleSession`, adaptateur de protocole, événements typés et tests | 2–3 j |
| J4 | Scène de combat mobile, commandes et placeholders | 1,5–2,5 j |
| J5 | Carte courte, déplacements/collisions, interactions PNJ et rencontres | 2,5–4 j |
| J6 | Capture, fuite, XP/niveaux, soin et sauvegarde locale versionnée | 2–3 j |
| J7 | Sélection finale des assets autorisés, audio, parcours complet et validation iPhone | 1,5–2,5 j |
| **Total J1–J7** |  | **11,5–18 j** |

Prévoir en plus **2 à 4 jours de marge** pour les problèmes Safari, le poids du simulateur, les conversions d'assets et les corrections issues des essais sur téléphone. J2 est la porte technique majeure : en cas d'échec, arrêt et présentation d'options avant J3.

### 45.3 Décisions et confirmations attendues du propriétaire avant les jalons concernés

1. **Limite narrative du prologue jouable :** la bible commence par le réveil sur la plage, le sentier dans la jungle, Jane et Watson avant le laboratoire de Cynthia. La mission J0–J7 résume le parcours en commençant par l'écran titre puis le choix du starter chez Cynthia. Confirmer si cette tranche doit commencer directement chez Cynthia ou inclure aussi la séquence plage/Jane/Watson.
2. **Rencontres sauvages :** fournir jusqu'à trois espèces Unovar issues du Pokédex régional, ou autoriser explicitement trois espèces provisoires clairement marquées comme telles. Ne pas déduire les espèces de la seule base PokéAPI.
3. **Duel contre Luc :** la mission fixe le choix du starter avec l'avantage de type ; la bible confirme qu'il prend l'un des deux starters restants et que le duel ouvre la route. Confirmer le niveau de son Pokémon pour le duel (le héros commence au niveau 1 selon DEC-SC-10 ; le niveau de Luc n'est pas fixé par les éléments consultés).
4. **Soin après défaite :** la bible indique un soin payant auprès du soigneur du marché, mais ne donne pas le prix ni le solde initial du joueur dans les données disponibles. Fixer le montant ou autoriser un soin provisoire sans transaction dans cette tranche.
5. **Sprites non identifiés :** confirmer si un placeholder générique est acceptable pour Luc et, si nécessaire, pour les personnages du marché jusqu'à ce qu'une correspondance exacte soit validée.

La liste exhaustive des fichiers réellement servis, avec leur source/licence/autorisation et leur risque de publication, sera présentée avant J7 et avant tout déploiement public contenant ces ressources. Aucun feu vert global sur les assets n'est déduit du GO J0–J7.

### 45.4 État de la tranche et règle d'arrêt

- J0 : **terminé** (audit documentaire statique et estimation remis).
- J1 à J7 : **non commencés**.
- Aucun code, aucune dépendance, aucun fichier de jeu, aucun test, aucune CI de jeu et aucun déploiement n'ont été créés par J0.
- La feuille de route globale P0–P12 conserve ses identifiants et ses statuts ; cette tranche est un périmètre d'exécution limité, pas une déclaration que P4/P5/P6 ou le moteur complet sont validés.
- **Arrêt obligatoire après J0.** Attendre les réponses du propriétaire aux décisions ci-dessus avant de créer la branche de J1.

## 46. Tranche J0–J7 — clôture de J1 (24 décembre 2026)

**Décisions du propriétaire reçues après J0 :**
- Départ directement chez Cynthia.
- Trois espèces sauvages maximum ; choix libre dans les données disponibles et espèces provisoires autorisées, à signaler comme telles.
- Starter du joueur au niveau 5 ; Pokémon de Luc au niveau 5 également.
- Prix provisoire du soin complet au marché : **100 Poképièces par passage**, valeur configurable et à rééquilibrer.
- Sprite provisoire de Luc choisi parmi les ressources disponibles ; sélection visuelle et compatibilité moteur à confirmer.

**J1 — Socle projet et page navigateur :**
- Branche : `feat/j1-vite-phaser-shell`, créée depuis `audit/j0-unovar-readiness`.
- Ajout de `package.json` avec scripts Vite (dev/build/preview/typecheck), Phaser 3 comme dépendance et TypeScript/Vite comme outils de développement.
- Ajout de `index.html`, `vite.config.ts`, `tsconfig.json`, point d'entrée `src/main.ts` et style mobile `src/style.css`.
- Page configurée en français, viewport mobile avec prise en compte des safe areas, canvas Phaser redimensionnable et rendu pixel-art.
- `.gitignore` complété en conservant les règles préexistantes.
- Aucun contenu de jeu, aucune ressource Pokémon, aucune donnée narrative et aucune règle de combat n'ont été intégrés à ce jalon.

**Limites de validation :**
- Les fichiers sont déposés sur la branche GitHub, mais aucune installation npm, génération de lockfile, compilation TypeScript/Vite, exécution locale ou test Safari/iPhone n'a été effectué.
- Les versions de dépendances sont déclarées ; leur résolution et la compatibilité réelle restent à vérifier au jalon de validation technique prévu.
- Aucun déploiement ni publication d'assets n'a été effectué.
- J1 est donc un socle de code créé, pas encore un build vérifié ni une page testée sur appareil.

**État :** J1 — code de base déposé ; vérification de build et test navigateur restent à effectuer. Continuer uniquement dans le périmètre J2 autorisé, sans prétendre que J1 est validé en pratique.

## 47. Tranche J0–J7 — travail J2 (24 décembre 2026)

**J2 — Vérification ciblée du simulateur Gen 9 côté navigateur :**
- Branche : `feat/j2-pkmn-sim-browser`, créée depuis la tête de la branche J1 `feat/j1-vite-phaser-shell`.
- Dépendance `@pkmn/sim` ajoutée et épinglée à la version exacte `0.11.3`. Le paquet est une extraction du simulateur Pokémon Showdown, fournit des types TypeScript et est conçu pour être utilisable dans le navigateur via un bundler.
- Une sonde minimale `src/core/battle/simulator-check.ts` appelle `Dex.forGen(9)` et vérifie la présence des données Bulbizarre et Charge (Tackle).
- La scène de démarrage importe cette sonde et affiche un état indicatif du moteur.
- Le snapshot `third_party/pokemon-showdown/snapshot` reste conservé comme source de référence ; son propre `sim/README.md` indique que son API de package Node.js ne fonctionne pas dans les navigateurs. Il n'est donc pas importé dans le client Web.
- Aucun système de combat, BattleSession, IA adverse, protocole de tour ou règle personnalisée n'est encore développé : ces éléments restent dans le périmètre J3 et suivants.
- Réserve de compatibilité : `@pkmn/sim` ne fournit pas les formats de combat aléatoires ni toute la configuration de formats du serveur Showdown ; les équipes doivent être fournies par le jeu et les formats nécessaires doivent être vérifiés.

**Validation non effectuée :**
- Aucun `npm install`, lockfile, build Vite, typecheck, exécution navigateur ou test Safari/iPhone n'a été réalisé.
- La sonde est écrite mais son exécution réelle reste à prouver. L'ajout de la dépendance n'est pas une preuve de compatibilité runtime.
- Aucun asset Pokémon, aucune musique et aucune ressource tierce protégée ne sont inclus dans ce changement.

**État J2 :** intégration statique préparée ; jalon **non clôturé** tant que le paquet n'a pas été installé, compilé et exécuté dans un navigateur mobile. Ne pas commencer J3 avant cette porte de validation.

- Après le GO de poursuite, ajout du workflow `.github/workflows/j2-browser-check.yml` pour installer les dépendances puis exécuter `npm run build` sur GitHub Actions.
- Exécution GitHub Actions observée : run `51635015606`, job `browser-build`, statut encore `in_progress` au dernier contrôle ; checkout en cours, installation et build pas encore commencés. Aucune conclusion de réussite/échec ne peut être tirée à ce stade.

- Premier run CI `51635015606` terminé en échec avant installation : `actions/setup-node` ne trouvait pas de lockfile car le workflow activait `cache: npm`. Il ne s'agit pas d'un échec de compilation ; les étapes npm ont été ignorées.
- Correction du workflow : retrait du cache npm (aucun lockfile n'est encore présent).
- Nouveau run CI `51635270031` terminé avec succès : checkout, configuration Node.js, installation des dépendances (`npm install`) et étape `Type-check and build` (`npm run build`) toutes terminées avec `conclusion: success`.
- Cette réussite valide l'installation et la compilation automatisées sur runner GitHub, mais pas l'exécution réelle de la sonde dans Safari/iPhone. La validation mobile manuelle reste obligatoire.
- **État J2 :** build CI réussi ; jalon toujours **non clôturé** en attente de l'essai runtime dans Safari sur iPhone. Ne pas commencer J3 avant cette vérification. PR #5 reste ouverte et non fusionnée ; aucun déploiement n'a été effectué.


## 49. Tranche J0–J7 — démarrage de J3 : BattleSession et contrôles mobiles (24 décembre 2026)

**Porte d'entrée J2 :**
- Le propriétaire a ouvert la prévisualisation GitHub Pages dans Google Chrome sur iPhone.
- La capture fournie montre l'écran Phaser et le statut « Moteur Gen 9 chargé ».
- J2 est considéré validé pour le build et le chargement runtime du module dans Chrome iPhone. Cette preuve ne valide pas encore une partie jouable ni les commandes de combat.

**Périmètre J3 autorisé :**
- Construire une façade `BattleSession` autour des flux `BattleStreams` de `@pkmn/sim`.
- Exposer les événements de protocole utiles sous forme typée.
- Ajouter les commandes tactiles D-pad/A/B et conserver un mapping clavier, y compris AZERTY/QWERTY.
- Ne pas démarrer la scène de combat complète, l'exploration, les rencontres, la capture, la progression ou la sauvegarde, réservées aux jalons suivants.

**Travail déposé sur `feat/j3-battle-session-touch-controls` :**
- `src/core/battle/battle-session.ts` : façade avec démarrage de session, envoi d'un choix pour p1/p2, lecture asynchrone et conversion des lignes turn/request/win/tie/error en événements typés.
- `src/input/mobile-controls.ts` : D-pad à quatre directions, boutons A/B, événements direction-down/direction-up/action, maintien/relâchement tactile, adaptation au redimensionnement et mapping clavier flèches/WASD/ZQSD, Entrée/Espace et Échap/Retour arrière.
- `src/main.ts` : montage du contrôleur dans la scène Phaser de démarrage afin que les commandes soient visibles dans la prévisualisation.
- `docs/J3_BATTLE_SESSION_AND_MOBILE_CONTROLS.md` : contrats, portée et plan de vérification.
- `.github/workflows/j3-browser-check.yml` : workflow de build/typecheck pour la PR J3.

**Limites et validations restantes :**
- Les commandes tactiles émettent des événements ; elles ne déplacent pas encore de personnage et ne déclenchent pas de menu ou d'action de combat tant que les scènes correspondantes ne sont pas développées.
- Aucune bataille réelle n'a encore été exécutée via BattleSession.
- Build CI confirmé sur les deux événements push et pull_request : runs `51640213876` et `51640219262`, tous deux `completed/success`. Dans chaque run, `npm install` et `npm run build` sont terminés avec succès.
- Aucun essai tactile réel de ces six commandes sur Chrome iPhone n'a encore été effectué.
- Aucun nouvel asset ni nouvelle dépendance n'a été ajouté.

**État :** build CI réussi, J3 reste en attente de l'essai tactile réel sur Chrome iPhone et de la validation de la façade par un test de combat automatisé. PR #9 ouverte et non fusionnée. Aucun déploiement de cette branche n'a été effectué. Arrêt à ce jalon ; attendre le GO du propriétaire avant J4. Ne pas fusionner dans `main`.
