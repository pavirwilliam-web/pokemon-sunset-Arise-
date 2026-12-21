# Sous-étapes officielles P1 et P2 — Pokémon Sunset Arise

**Version :** 1.0  
**Date de référence :** 21 décembre 2026
**Dernière réconciliation des statuts :** 21 décembre 2026, après relecture des livrables référencés.  
**Document maître global :** [PROJECT_MASTER_ROADMAP_AND_STATUS.md](../PROJECT_MASTER_ROADMAP_AND_STATUS.md)  
**Règle :** ce document détaille P1 et P2 sans modifier les phases globales P0–P12. Les identifiants P1.01, P2.01, etc. sont stables.

## 1. Règles de suivi

- Une sous-étape peut contenir plusieurs documents et tâches.
- **Terminé** signifie que le livrable documentaire attendu existe et a été relu ; cela ne signifie jamais implémenté ou testé.
- **Documenté — clôture à vérifier** signifie que la règle existe, mais qu'une correction, une revue croisée ou une validation de complétude reste nécessaire.
- **En cours** signifie qu'un travail documentaire est encore nécessaire.
- **En attente du propriétaire** signifie qu'une entrée du propriétaire est indispensable ; aucune donnée ne doit être inventée.
- **À faire** signifie que le travail n'est pas encore suffisamment effectué.
- Les tests pratiques, POC, intégrations et développement sont hors de P1/P2 et exigent une autorisation distincte.

# 2. P1 — Documentation fonctionnelle du jeu

**Nombre officiel de sous-étapes : 17 — 9 terminées, 8 ouvertes ou dépendantes.**  
**Objectif de sortie :** les règles fonctionnelles du périmètre jouable sont décrites, cohérentes entre elles et traçables. Les éléments qui dépendent du scénario/Pokédex sont identifiés sans être inventés.

| ID | Sous-étape | Périmètre / livrable attendu | État au 21-12-2026 |
|---|---|---|---|
| P1.01 | Inventaire et périmètre fonctionnel | Indexer les systèmes, leurs documents sources, les décisions propriétaires et les dépendances ; identifier les trous de couverture. | **Terminé** — audit initial réalisé et références centrales recensées ; les mises à jour ultérieures ne remettent pas cette sous-étape à zéro. |
| P1.02 | Exploration et déplacement sur la carte | Déplacement, collisions de principe, portes, transitions, intérieurs/extérieurs, interactions avec le décor et objets cachés. | **Terminé** — spécification fonctionnelle publiée et relue ; les dimensions, collisions exactes et formats de cartes dépendant du moteur sont explicitement reportés vers P2/P4/P5 et ne bloquent pas P1.02. |
| P1.03 | Monde vivant et Pokémon visibles | Temps de jeu, jour/nuit, météos, comportements des Pokémon visibles, déplacements, repos, réactions, groupes et apparitions massives. | **Terminé au niveau des règles générales** — cycle de jeu, six météos, cinq familles de comportements, séparation des modes de rencontre et cycle des apparitions massives documentés. Les fréquences et données par zone/espèce restent des paramètres de contenu/équilibrage (P3), sans bloquer la règle générale. Voir audit de complétude §11.1. |
| P1.04 | Interactions, PNJ et services du monde | Interaction avec PNJ/objets, dialogues en principe, services, obstacles et capacités de terrain ; distinguer règles générales et contenu scénaristique. | **Revue documentaire approfondie — non clôturé** — six familles, fiche minimale, contrat documentaire par famille (§5.2.1–5.2.2) et note de décision avec huit arbitrages A–H, neuf cas d'acceptation et critères de clôture publiés. La règle B2 d'interaction directe avec un Dominant est conservée. Sélection/priorité, distance/orientation, activation, répétition, annulation, persistance et hiérarchie des niveaux de règles restent à arbitrer ; données concrètes attendent la copie de référence du scénario. |
| P1.05 | Rencontres et capture des Pokémon | Rencontres d'aventure, capture en combat, capture directe des Pokémon visibles, Balls, Parfums, formules, restrictions et apparitions massives. | **Terminé au niveau des règles générales** — B2/B6 couvrent les déclencheurs, restrictions, fuite, capture Gen V sans capture critique, capture directe chiffrée et apparitions massives. Les valeurs par espèce/lieu et validations d'exécution restent P3/P5/P9. Incohérences B2/B6 réconciliées ; voir audit de complétude §11.3. |
| P1.06 | Formats de combat et règles de rencontre (B1) | Formats simples/doubles/particuliers, composition des équipes, règles des Primas l'Arena, Dominants et conditions de rencontre. | **Terminé pour les règles générales** — B1 est approuvé et documenté ; les équipes, lieux et configurations concrètes relèvent des données de contenu P3, sans rouvrir les règles générales. |
| P1.07 | Mécaniques tactiques Pokémon Gen 9 | Types, dégâts, précision, capacités, attaques, statuts, effets secondaires, objets tenus, météo, terrains, protections et effets de terrain. | **Terminé au niveau documentaire général** — le corpus Gen 9 est présent et l'audit confirme la couverture des règles générales ; les tests de conformité et d'intégration restent des validations ultérieures, pas des tâches documentaires P1.07. |
| P1.08 | Déroulement d'un combat d'aventure (B2) | Initialisation, choix d'actions, ordre des tours, résolution, changements, K.-O., fin de combat, retour à l'exploration et état de sauvegarde. | **Terminé pour le flux fonctionnel général** — B2 décrit le cycle de combat et ses issues ; les données de rencontre et les vérifications d'exécution restent dans P3/P5/P9. |
| P1.09 | Sac et objets utilisables en combat (B3) | Objets utilisables, restrictions, consommations, action du Pokémon actif, catégories d'objets et séparation combat/hors combat. | **Terminé pour les règles d'utilisation** — B3 documente les catégories, restrictions, consommations et catalogue de référence ; la sélection finale, les prix et la disponibilité relèvent du contenu P3. |
| P1.10 | Récompenses et progression après combat (B4) | EXP, Multi Exp, EV, argent, objets, progression, règles des Pokémon participants et non-participants, arrondis et cas limites. | **En cours — matrice de cas limites et vecteurs numériques approfondis** — B4 distingue le principe établi (participants à 100 % et enveloppe unique de 60 %) des propositions d'arrondi floor, reliquat, s = 1, admissibilité niveau 100 et K.-O. sans auteur identifiable. §2.2.3 ajoute les répartitions conditionnelles complètes pour 1 à 5 réservistes et une séquence à deux K.-O. illustrant la réévaluation des réservistes par K.-O. Quatre arbitrages propriétaire restent nécessaires ; P2.10 est cohérent sur le principe et conserve les limites ouvertes. Aucun contrat P2 modifié. |
| P1.11 | Intelligence artificielle des adversaires (B5) | Choix d'attaques, changements, objets, priorités tactiques, profils de difficulté, règles d'adaptation et comportement attendu. | **Documenté — revue fonctionnelle approfondie** — sélection d'actions légales, scoring tactique, changements, objets, combats doubles et lien explicite avec Méga-Évolution B7 couverts. Politique de connaissance de l'équipe du joueur à arbitrer ; B5 §§1.4/8.2/10 harmonisés : équipe complète = option avancée inactive par défaut, scouting explicite requis. Le fixture P2 V1.2 doit rafraîchir son blob SHA B5 après correction ; profils/poids/seuils à configurer avec les rencontres. Benchmarks non réalisés. Voir audit de complétude §§17–19. |
| P1.12 | Méga-Évolution et Primo-Résurgence (B7) | Conditions, activation, objets requis, formes, compatibilité, restrictions, retours à la forme normale et règles propres au jeu. | **Documenté — inventaire assets enrichi, non clôturé** — 57 × 4 GIF Showdown présents et 40 × 4 PNG EBDX externes contrôlés techniquement pour les formes Méga ; 4 GIF de combat présents pour chacune des deux formes Primo ; icônes normales/contour des deux Orbes présentes. Sur 92 Méga-Gemmes, 47 icônes historiques sont présentes et 45 icônes Z-A manquent dans les deux variantes. Aucun asset EBDX importé ni cinématique dédiée identifiée. Les fixtures fonctionnelles P2 V1.3 B7/B8 ont été relues par IA2 et correspondent aux règles sources ; elles ne valident ni disponibilité régionale ni assets. Droits/crédits, roster propriétaire, audit technique des sprites Primo, icônes manquantes, données officielles et intégration restent ouverts. Voir B7 §9.1, catalogue objets §6.1, audit de complétude §25 et MEGA_BATTLE_SPRITES_ASSET_AUDIT.md. |
| P1.13 | Compatibilité des transformations et formes (B8) | Compatibilité des formes, transitions, données, capacités, objets et interactions avec les règles de combat. | **Terminé au niveau des règles générales** — la matrice et la spécification B8 couvrent les compatibilités documentables ; les données du Pokédex final, les assets et les tests d'implémentation restent hors de cette clôture documentaire. |
| P1.14 | Économie, inventaire et services spécialisés | Poképièces, marché central, bazar, fabrication éventuelle, Mew Caf, services et circulation des objets. | **Documenté en principes — revue croisée précisée** — monnaie unique, marché par ville, bazar distinct et sources de revenus/soins réconciliés avec B2/B3/B4. Six arbitrages A–F et neuf cas fonctionnels sont détaillés dans le brief P1.14 ; pour le Mew Caf, seule la vente des six objets Pouvoir est précisément attestée. Catalogues, prix, stocks, achat/vente, fabrication et inventaire général hors combat restent à sourcer/arbitrer. Voir audit de complétude §§20 et 26. |
| P1.15 | Quêtes, progression narrative et gestion de campagne | Journal des quêtes, objectifs, conditions, validation, récompenses, progression du joueur, équipe/PC et services de gestion des Pokémon. | **Partiellement documenté — revue croisée précisée** — journal, suivi des objectifs, modes de validation, récompenses et persistance réconciliés avec B2/B4. B4 fixe le niveau de Dresseur de 1 à 5 maximum ; seuils, récompenses et déblocages restent ouverts. Sept arbitrages A–G et neuf cas fonctionnels sont détaillés dans le brief P1.15 ; contenu réel et services équipe/PC restent à sourcer. Voir audit de complétude §§21 et 26. |
| P1.16 | Déclinaison fonctionnelle du scénario et du Pokédex régional | Extraire lieux, cartes, connexions, PNJ, dialogues, quêtes, rencontres, espèces, formes, équipes, objets et événements depuis les fichiers du propriétaire. | **En cours — source scénario reçue, extraction P1 à réaliser** — le propriétaire a transmis la bible du scénario (PDF, 60 pages), désormais archivée dans `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md`, avec un registre initial de divergences dans `docs/scenario/FAN_GAME_SCENARIO_DECISION_REGISTER.md`. La checklist d'extraction et la matrice de destination restent à exécuter par le propriétaire P1 ; le Pokédex régional distinct n'est pas fourni. Aucune donnée de contenu inventée. |
| P1.17 | Audit final de cohérence fonctionnelle | Vérifier contradictions, règles manquantes, dépendances, exceptions, termes et critères d'acceptation ; mettre à jour l'index. | **En cours — audit consolidé initial publié** — état P1.01–P1.17, dépendances, réserves inter-systèmes et critères de sortie consolidés dans `P1_17_FUNCTIONAL_CONSISTENCY_AUDIT.md`. Non clôturé : P1.04, P1.10–P1.12 et P1.14–P1.16 conservent des règles, arbitrages ou sources ouvertes. |

### 2.1 Références centrales P1

- [Audit de complétude des systèmes généraux](GENERAL_SYSTEMS_DOCUMENTATION_COMPLETENESS_AUDIT.md)
- [Spécification exploration et systèmes hors combat](EXPLORATION_AND_OVERWORLD_SYSTEMS_SPECIFICATION.md)
- [Audit de complétude du combat Gen 9](battle/GEN9_BATTLE_DOCUMENTATION_COMPLETENESS_AUDIT.md)
- Dossier [battle](battle/) : spécifications B1–B8 et documents mécaniques spécialisés.

### 2.2 Critères de clôture P1

P1 ne sera déclarée terminée que lorsque :
1. les 17 sous-étapes ont un statut de sortie explicite ;
2. les règles générales ne présentent plus de contradiction connue ;
3. les règles propriétaires sont distinguées des propositions et paramètres ouverts ;
4. les systèmes de combat et hors combat sont reliés sans doublons contradictoires ;
5. les éléments dépendant du scénario/Pokédex sont intégrés après réception, ou explicitement enregistrés comme dépendance acceptée pour la suite ;
6. l'audit de complétude est à jour et les documents de référence sont indexés.

Les paramètres dépendant du moteur (dimensions, collisions exactes, formats, performance, etc.) ne bloquent pas la clôture fonctionnelle s'ils sont clairement reportés vers P2/P4/P5.

# 3. P2 — Architecture logique, contrats et sécurité

**Nombre officiel de sous-étapes : 19 — 4 terminées, 15 ouvertes ou dépendantes.**  
**Objectif de sortie :** architecture logique et contrats cohérents, frontières de responsabilité explicites, exigences traçables, risques connus et décisions ouvertes attribuées. P2 ne choisit pas à elle seule le moteur définitif et ne réalise aucun POC.

| ID | Sous-étape | Périmètre / livrable attendu | État au 21-12-2026 |
|---|---|---|---|
| P2.01 | Transformer les besoins fonctionnels en exigences techniques | Matrice des exigences, identifiants stables, priorités, dépendances, source fonctionnelle et preuve future attendue. | **Terminé** — matrice initiale des exigences et traçabilité NET/SAVE publiées et relues ; les nouvelles exigences éventuelles seront ajoutées à cette base sans recommencer P2.01. |
| P2.02 | Architecture logique indépendante du moteur | Couches, modules, flux, commandes, événements, données et principes d'indépendance vis-à-vis du moteur. | **Terminé au niveau de l'architecture logique indépendante du moteur** — architecture logique publiée et relue ; les ajustements suivent les exigences nouvelles sans remettre le livrable initial à zéro. |
| P2.03 | Responsabilités et frontières entre domaines | Propriétaires des données et mutations, contrôles d'autorisation, frontières client/jeu/services, absence de double écriture. | **Documenté — frontières et chaîne d'autorisation réconciliées, non clôturé** — la matrice §8.1 distingue désormais les règles logiques déjà précisées (suppression/fencing, validation import-restauration, révocation au commit, idempotence par domaine) des choix encore ouverts (reprise de création partielle, propagation physique, transaction/outbox-inbox, rétention et preuve interservices). Les frontières échange et Battle Authority restent cohérentes avec leurs contrats. Aucun mécanisme physique ni test/POC. |
| P2.04 | Modèles de données métier | Modèles compte, profil, appareil, session, campagne, Pokémon, équipe, inventaire, monde, quête et référentiels. | **Partiellement documenté — catalogue métier consolidé, ambiguïté de possession des objets tenue explicite** — `BUSINESS_DATA_MODEL_CATALOG_AND_OWNERSHIP.md` recense les entités, attributs conceptuels, propriétaires, relations et invariants ; `CAMPAIGN_PROGRESSION_AND_STORY_GATE_ARCHITECTURE.md` détaille les jalons et le gate Coliseum. La relation canonique entre objet tenu (`OwnedPokemon`), quantité d'inventaire (`InventoryEntry`), retrait/utilisation et transfert du Pokémon n'est pas établie par les sources : elle est désormais enregistrée comme décision de modèle ouverte, sans inventer de règle P1. Une seconde clarification distingue désormais le périmètre de persistance de la campagne (save lineage) de la propriété métier : la collection Pokémon reste propriétaire des Pokémon/équipes/PC et Inventaire/Économie des quantités et monnaies, même si ces données sont sauvegardées dans la lignée du profil. Les schémas de champs exhaustifs, données de contenu, formules de progression et choix physiques restent ouverts. Les identités stables des positions Party/PC, les contraintes d'unicité des memberships ordonnés et la cardinalité/propriété des emplacements de boîtes PC ne sont pas définies ; l'invariant logique d'une seule position par Pokémon est conservé, sans inventer de clés physiques ni de capacité. La revue croisée a aussi relevé que l'identité, le rattachement à une `QuestInstance`, la référence/version d'`ObjectiveDefinition` et les contraintes de cardinalité/unicité de `ObjectiveProgress` ne sont pas explicités par les sources ; ce point reste ouvert, sans règle inventée. La revue des états PNJ/événements confirme également que l'identité stable et la portée d'unicité des enregistrements `NPCState`/`WorldEventState`, la représentation durable des choix de dialogue, ainsi que le cycle de vie des instances de déclencheur (répétition, expiration, complétion et effet/récompense) ne sont pas déterminés par les sources examinées ; aucune cardinalité ni politique de répétition n'est présumée. |
| P2.05 | Persistance, sauvegardes et cycle de vie des données | Données locales/cloud, révisions, promotion, restauration, migration, conflits, hors-ligne, suppression, export et rétention. | **Documenté — import/export et limites des copies externes précisés, arbitrages ouverts** — le cycle de suppression et ses contrats (§27/§12/§16) sont complétés par le protocole sync §15 et le modèle de persistance §§14.9–14.12/19 : provenance non-authentifiante, exports non révocables à distance, import hors ligne non promu, cible/profil vérifiés, anti-rejeu, validation sémantique, migration et refus de résurrection. SAVE-IMPORT-01 à 12, SAVE-CLIENT-IMPORT-08 et SEC-ID-18 à 20 sont raccordés ; le principe de liste blanche est établi et exclut secrets/données hors profil, sans transférer d'identité ni de droits ; l'inventaire exhaustif des champs reste à établir par domaine. DEL-01 à DEL-12 et DEC-43 à DEC-48 restent non approuvés ; le brief `PERSISTENCE_SYNC_OWNER_DECISION_BRIEF.md` regroupe les options de conflit, hors ligne, rétention des révisions, idempotence, reprise d'infrastructure et compatibilité des migrations. Format, chiffrement, expiration, rétention et mécanismes physiques restent ouverts. SAVE-13 précise le traitement sûr des opérations au résultat inconnu (SYNC-13 à 17) ; SAVE-14 formalise la reprise sans perte des événements/curseurs et les checkpoints cohérents (SYNC-18 à 24). Les durées, stockage et mécanismes physiques restent ouverts. Aucun test/POC. |
| P2.06 | Contrats conceptuels clients ↔ services | Opérations, enveloppes, erreurs, événements, authentification, autorisation, idempotence, versionnement et observabilité. | **Documenté au niveau conceptuel — contrats import/export détaillés** — §§27–34 définissent les opérations de suppression, la coordination sync/suppression, les opérations logiques d'export/import et la reprise des flux d'événements par curseur/checkpoint (§31 et §34). Le périmètre de confidentialité/liste blanche des exports est défini en §29.6 (SAVE-CLIENT-IMPORT-08). Les statuts de transfert, validation, promotion et suppression restent distincts. Aucun endpoint, transport, payload physique ou choix technologique n'est choisi ; aucune validation pratique. |
| P2.07 | Identité, comptes, profils et autorisations | Sessions, installations, propriété des profils, quota de trois profils, création/suppression, révocation et opérations sensibles. | **Revue croisée documentaire terminée — non clôturé, contrat de suppression précisé** — §12 du contrat identité/profils formalise préconditions, états d'autorisation, fencing au point d'effet, idempotence, statut et règle de quota. Le modèle compte/profil §16 est raccordé. DEC-32 à DEC-39 et DEL-01 à DEL-12 restent ouverts/non approuvés ; SEC-ID-01 à SEC-ID-10 et ID-DEL-01 à ID-DEL-09 restent non exécutés. Conception physique et arbitrages propriétaire requis. Voir [revue croisée P2.07](architecture/P2_07_IDENTITY_PROFILE_CROSS_REVIEW.md) et [journal de réconciliation](architecture/IDENTITY_PROFILE_REVIEW_REMEDIATION_LOG.md). |
| P2.08 | Synchronisation cloud et cohérence multi-appareils | Révisions, synchronisation, conflits, reprise, fonctionnement dégradé, import/export et intégrité des sauvegardes. | **Revue croisée documentaire approfondie — import/export et reprise post-restauration complétés, non clôturé** — le protocole §§15–21, le contrat client/services §§28, 30, 31, 34–35, le modèle de persistance §§14.9–14.12/19–22 et les revues §§10–11/18 couvrent les courses suppression/fencing ↔ promotion, restauration historique, migration, reconnexion hors ligne, exports externes non révocables, provenance, anti-rejeu, validation sémantique et reprise après restauration d'infrastructure. SAVE-IMPORT-01 à 12, SAVE-CLIENT-IMPORT-08 et SEC-ID-18 à 20 restent des cas futurs non exécutés ; le principe de liste blanche est défini ; l'inventaire exhaustif des champs exportables reste à formaliser par domaine. SAVE-13 et SYNC-13 à SYNC-17 cadrent les résultats inconnus ; SAVE-14 et SYNC-18 à SYNC-24 les curseurs/checkpoints ; SAVE-15 et SYNC-25 à SYNC-29 la restauration de branche sans recul de tête ; SAVE-16 et SYNC-30 à SYNC-38 la compatibilité interversions ; SAVE-17 et SYNC-39 à SYNC-45 la coordination durable inter-domaines ; SAVE-18 et SYNC-46 à SYNC-56 la réconciliation post-restore, l'isolement en cas de preuves manquantes/contradictoires, les événements/outbox/inbox, les restaurations partielles et le maintien du fencing ; SAVE-19 et SYNC-57 à SYNC-64 définissent l'autorité métier, les critères de recevabilité, la preuve complète des opérations composées et les états de réconciliation. DEC-43 à DEC-48 restent des arbitrages ouverts ; aucun test réalisé. |
| P2.09 | Architecture des échanges Pokémon | Invitations, réservation/transaction, validation, transfert atomique, reprise, anti-doublon et cohérence des profils. | **Contrat transactionnel détaillé publié — revue croisée à poursuivre** — machine d'état, réservations, double confirmation versionnée, revalidation des deux Pokémon au commit, transfert tout-ou-rien, idempotence et 14 cas TRADE documentés. Le modèle de menaces TH-TRA-01 à TH-TRA-10, les contrôles SEC-TRA-01 à SEC-TRA-10 et la frontière des domaines sont raccordés. Les règles d'éligibilité restent dépendantes de P1 ; durée des réservations, auto-échange, stockage/coordination physique et preuves futures restent ouverts. Aucun test réalisé. |
| P2.10 | Autorité et architecture des combats en ligne | Autorité par combat, admission, commandes, séquences, RNG, journal/snapshots, reprise, résultat et commit de récompense. | **Contrat détaillé corrigé — clôture non acquise** — BA-01 à BA-05 et BA-08 réconciliés ; BA-07 résolu par la formule des Primas déjà approuvée dans B1 et par les fixtures N=97–100. BA-06 partiellement avancé : catalogue CR-10 et pack V1.18 (intégration B1–B8 et BA-GAME-14 ; races d'expiration/finalisation, fencing aux points d'effet, rejeu outbox/inbox et reconnexion) couvrent des cas B1–B8 représentatifs et CR-01 à CR-10 ; B2 inclut déclencheurs, capture, égalité, boss/gardiens et persistance, B3 inclut familles et effets exacts d'objets ; B7/B8 couvrent désormais activation, météos, états et transformations croisées ; les catalogues Méga existants (97 formes techniques, 92 gemmes) sont raccordés et leurs lacunes connues consignées ; les cinq IDs B4 manquants sont tracés. Restent ouverts : séquencement tactique complet B2, inventaire final B3, validation des catalogues de formes B7/B8, cinq talents Z-A non confirmés et 45 icônes Z-A absentes, matrice d'accès B5 (12 fixtures) et matrice de décision tactique (14 fixtures) publiées ; V1.18 ajoute 8 fixtures d'intégration B1–B8 via [matrice](architecture/BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md) et BA-GAME-14 ; V1.17 ajoute les cas de course BA-02, fencing BA-03, publication/consommation BA-04, reconnexion BA-05 et commit après expiration de bail ; poids/seuils/profils, scouting et rétention restent ouverts, arbitrages B4, données scénario/Pokédex et choix techniques ; aucune validation pratique. Revue croisée : [P2.10](architecture/P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md). Voir [journal](architecture/BATTLE_AUTHORITY_REVIEW_REMEDIATION_LOG.md), [catalogue](architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md) et [pack V1.18](architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md). ; audit protocolaire publié : [traçabilité](architecture/BATTLE_AUTHORITY_PROTOCOL_TRACEABILITY_AUDIT.md) ; proposition §26 du contrat détaillé pour les trois frontières atomiques, explicitement en attente d'approbation ; rétention post-combat à arbitrer ; aucun test pratique. |
| P2.11 | Présence parallèle et confidentialité sociale | Avatars visibles, liste blanche, consentement, visibilité, blocage, invitations et isolation stricte des campagnes. | **Documenté en principes — détails ouverts** — invariant décrit ; règles de visibilité et cycle de vie à finaliser. |
| P2.12 | Sessions locales Android (Wi-Fi et Bluetooth) | Modèle hôte/client local, découverte, sécurité, synchronisation, déconnexion et limites navigateur/Android. | **Exigences identifiées — conception à compléter** — Wi-Fi prioritaire à étudier, Bluetooth optionnel ; aucune faisabilité démontrée. |
| P2.13 | Exigences non fonctionnelles et risques | Performance, mémoire, compatibilité, accessibilité, taille, chargement, réseau, coûts, maintenance et exploitation. | **Documenté — seuils non fixés** — registre de risques présent ; arbitrages propriétaire et mesures futures nécessaires. |
| P2.14 | Modèles de menaces et architecture de sécurité | Actifs, acteurs, frontières de confiance, menaces, contrôles, journaux, secrets, anti-rejeu et preuves futures. | **Documenté — menaces suppression/rétention et export/import ajoutées, validation pratique ultérieure** — TH-PRO-05, TH-SAV-08 à 14, TH-OPS-04/05/06 et SEC-ID-11 à SEC-ID-20 sont raccordés aux exigences SAVE-06 à SAVE-12 et aux cas SAVE-IMPORT-01 à 12 / SAVE-CLIENT-IMPORT-08 ; contrôles techniques non testés. |
| P2.15 | Compatibilité architecturale des ressources et données | Formats, chargement, animations, cartes, UI, audio, provenance/licences et adaptation au pipeline futur. | **Partiellement documenté** — audits présents ; certaines provenances, conversions et compatibilités restent à vérifier. |
| P2.16 | Architecture technique provisoire et comparaison des candidats | Déclinaison candidate moteur/backend/combat, critères éliminatoires, dépendances, coûts, risques et solutions de repli. | **Terminé comme architecture candidate documentaire** — comparaison et référence provisoire GDevelop + Nakama + candidat Showdown documentées ; le choix définitif reste réservé à P4 et la faisabilité pratique à P5. |
| P2.17 | Registre des décisions et arbitrages propriétaire | Décisions établies, principes proposés, orientations provisoires, questions ouvertes, responsable et preuve nécessaire. | **En cours** — DEC-32 à DEC-39 restent ouverts selon leur portée ; DEC-40 reste résolu par la formule B1 approuvée. DEL-01 à DEL-12, DEC-43 à DEC-48, les états/statuts candidats et la règle de libération du quota ne sont pas des décisions approuvées ; ils attendent arbitrage propriétaire. |
| P2.18 | Revues indépendantes IA2 et réconciliation | Revue des contrats et matrices, réception des rapports, classification des réserves, corrections et vérification documentaire. | **En cours** — revues Battle Authority et Identité/Profils reçues ; réserves à traiter. Lia numéro deux attend de nouvelles instructions selon le propriétaire. |
| P2.19 | Audit final et clôture de l'architecture documentaire | Vérifier exigences, contrats, frontières, menaces, fermer ou attribuer chaque écart et préparer la décision P4/P5. | **À faire** — cohérence globale et risques bloquants non déclarés clos. |

### 3.1 Références centrales P2

- [Plan de travail de la phase architecture](architecture/ARCHITECTURE_PHASE_WORKPLAN.md)
- [Architecture logique](architecture/LOGICAL_GAME_ARCHITECTURE.md)
- [Matrice des exigences techniques](architecture/TECHNICAL_REQUIREMENTS_MATRIX.md)
- [Contrats clients/services](architecture/CLIENT_SERVICE_CONTRACTS.md)
- [Contrat identité et autorisation des profils](architecture/IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md)
- [Modèle compte/profil/sauvegarde](architecture/ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md)
- [Cycle de vie des données et cohérence](architecture/PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md)
- [Suppression, rétention et récupération des données](architecture/PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md)
- [Protocole de synchronisation et résolution des conflits](architecture/CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md)
- [Matrice des responsabilités et frontières](architecture/DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md)
- [Registre des décisions d'architecture](architecture/ARCHITECTURE_DECISION_REGISTER.md)
- [Exigences non fonctionnelles et risques](architecture/NON_FUNCTIONAL_REQUIREMENTS_AND_RISK_REGISTER.md)
- [Contrat détaillé Battle Authority](architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md)
- [Modèles de menaces](architecture/BATTLE_AUTHORITY_SECURITY_THREAT_MODEL.md) et (architecture/IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md)
- [Traçabilité exigences, contrats, menaces et preuves](architecture/REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md)
- [Revue IA2 Identité/Profils](architecture/IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW.md)
- [Revue IA2 Battle Authority](architecture/IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW.md)

### 3.2 Critères de clôture P2

P2 ne sera déclarée terminée que lorsque :
1. les exigences importantes ont une source, un propriétaire logique et un critère de vérification ;
2. les domaines et frontières de responsabilité ne se contredisent pas ;
3. les contrats critiques couvrent identité, profils, sauvegardes, synchronisation, échanges, combat en ligne et présence ;
4. les menaces critiques ont des contrôles proposés et des preuves futures définies ;
5. les réserves IA2 ont été acceptées, corrigées ou explicitement arbitrées ;
6. les décisions techniques ouvertes sont consignées avec leur responsable et leur phase de résolution ;
7. aucune hypothèse provisoire n'est présentée comme une technologie validée ;
8. l'audit final de cohérence est publié.

# 4. Relation entre P1, P2 et les autres phases

- P1 définit **ce que le jeu doit faire** et les règles visibles par le joueur.
- P2 définit **comment les responsabilités, les données et les échanges doivent être structurés**, sans imposer prématurément le moteur définitif.
- P3 fournit les contenus concrets (scénario, Pokédex régional, cartes, personnages et ressources).
- P4 tranche le moteur et la pile technique finale.
- P5 seulement permet les validations pratiques/POC autorisés.

P1 et P2 peuvent avancer en parallèle. Une règle P1 peut entraîner une exigence P2 ; une contrainte P2 peut signaler une règle P1 impossible ou ambiguë. Toute modification doit être répercutée dans les deux registres sans changer leurs identifiants.

# 5. Règle de mise à jour

À chaque bilan :
- conserver exactement les 17 identifiants P1.01–P1.17 ;
- conserver exactement les 19 identifiants P2.01–P2.19 ;
- mettre à jour uniquement les statuts, les preuves et les notes ;
- ajouter une nouvelle sous-étape seulement si une lacune réelle n'entre dans aucune sous-étape actuelle ;
- consigner toute fusion/suppression et son motif ;
- ne jamais compter un rapport IA2 comme une validation technique, ni une spécification comme une fonctionnalité développée.

## 6. Historique

- **2026-12-21 — Version 1.23 :** revue croisée des courses suppression ↔ synchronisation/restauration/migration. Protocole cloud sync §15, contrat client/services §28, modèle général de persistance §19, revue P2.08 §10 et traçabilité §14.3 enrichis. DEL-SYNC-01 à 10 et DEL-CLIENT-01 à 05 ajoutés comme preuves futures ; P2.05/P2.06/P2.08/P2.17 restent ouvertes selon leur portée ; aucun mécanisme physique, test ou POC.

- **2026-12-21 — Version 1.22 :** contrats de suppression raccordés au niveau client/services (§27), identité/profils (§12) et modèle compte/profil/sauvegarde (§16). La traçabilité §14.2 relie les exigences SAVE-06 à SAVE-12 aux vérifications DEL-API-01 à 08 et ID-DEL-01 à 09. P2.05/P2.06/P2.07/P2.17 enrichies sans nouvelle clôture ; statuts, quota, récupération, rétention et purge restent à arbitrer ; aucun test/POC.

- **2026-12-21 — Version 1.21 :** raccordement du cycle de suppression aux exigences SAVE-06 à SAVE-12, aux menaces TH-PRO-05/TH-SAV-08/09/TH-OPS-04/05/06, aux vérifications futures SEC-ID-11 à SEC-ID-17 et aux propriétaires logiques des domaines. Matrice des exigences, modèle de menaces, matrice de responsabilités et traçabilité consolidés ; P2.03/P2.05/P2.14/P2.17 restent ouvertes ; aucune durée, politique juridique ou technologie choisie, aucun test/POC.

- **2026-12-21 — Version 1.19 :** ajout de `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md` ; formalisation documentaire du fencing de suppression, des opérations en vol, de la prévention de résurrection, de l'inventaire des branches/candidates et du nettoyage des orphelins. Le document de persistance, le protocole cloud sync et le registre de décisions (DEC-06/38/39) sont raccordés ; P2.05 reste ouverte, DEL-01 à DEL-12 non approuvées, aucune durée ni technologie choisie, aucun test/POC.

- **2026-12-21 — Version 1.18 :** ajout de `BUSINESS_DATA_MODEL_CATALOG_AND_OWNERSHIP.md` : catalogue logique des entités compte/profil/campagne/monde/quêtes/Pokémon/inventaire/combats/échanges/sauvegardes, relations, propriétaires et invariants inter-domaines. P2.04 enrichie sans clôture ; aucun schéma physique ni contenu manquant inventé.



- **2026-12-21 — Version 1.17 :** ajout de `CAMPAIGN_PROGRESSION_AND_STORY_GATE_ARCHITECTURE.md` à partir des faits canoniques déjà confirmés pour le seuil Coliseum ; P2.04/P2.05 enrichies sans fermer leurs sous-étapes ni modifier la bible du scénario. Les poids des routes, le schéma final et les choix physiques restent ouverts.



- **2026-12-21 — Version 1.0 :** création des décompositions stables P1 (17 sous-étapes) et P2 (19 sous-étapes), à partir du corpus documentaire présent dans le dépôt et du plan de travail architecture existant.
- **2026-12-21 — Version 1.1 :** relecture des spécifications P1, de l'audit B1–B8 et des livrables d'architecture ; clôture documentaire de P1.01, P1.02, P1.06, P1.07, P1.08, P1.09, P1.13, P2.01, P2.02, P2.06 et P2.16. Les validations pratiques, données P3 et arbitrages P4 restent explicitement séparés.
- **2026-12-21 — Version 1.2 :** P2.10 réconciliée après revue IA2 : correction de la règle Multi Exp et précisions contractuelles sur expiration/finalisation, fencing, publication/rejeu d'événements, séquences de commandes et attestation. BA-06 et BA-07 restent ouverts ; aucun statut de clôture n'est accordé.
- **2026-12-21 — Version 1.3 :** P2.07 renforcée après revue IA2 : ajouts contractuels sur liaison d'identité, anti-énumération, limitation de débit, révocation/opérations en vol, support, versions clientes, audit et récupération. Les arbitrages propriétaire restent ouverts ; aucun statut de clôture n'est accordé.
- **2026-12-21 — Version 1.4 :** matrice d'idempotence et de préconditions par opération ajoutée au contrat identité ; les durées de rétention et les arbitrages propriétaire restent ouverts.

- **2026-12-21 — Version 1.5 :** clôture documentaire générale de P1.03 et P1.05 après revue croisée de la spécification hors combat et des dossiers B2/B6 ; correction des renvois obsolètes de B2 vers B6. P1.04 reste ouvert, car les règles génériques d'interaction ne sont pas encore suffisamment spécifiées. Le total passe à 9/17 ; données de scénario/Pokédex et validations pratiques restent distinctes.
- **2026-12-21 — Version 1.6 :** revue croisée P2.08 approfondie ; harmonisation explicite du contrôle atomique de la révision parente au point de promotion dans le modèle de persistance et la matrice de traçabilité. Statut maintenu ouvert pour les décisions techniques et preuves futures ; aucun test pratique.

- **2026-12-21 — Version 1.6 :** ajout dans B4 d'une proposition de calcul individuel avec Multi Exp actif, d'arrondis entiers pour l'enveloppe de réserve, d'exemples numériques et de cas limites. La proposition n'est pas déclarée approuvée ; P1.10 reste ouverte en attente des arbitrages du propriétaire et de la réconciliation P2.10.

- **2026-12-21 — Version 1.7 :** revue fonctionnelle approfondie P1.11/P1.12 ; B5 relié explicitement à B7 pour la décision de Méga-Évolution adverse et réserve sur les informations connues par l'IA ; cohérence B7/Primo/B8 vérifiée au niveau documentaire. Aucun benchmark, test de combat, validation d'assets ou clôture de P1.11/P1.12 n'est revendiqué.

- **2026-12-21 — Version 1.8 :** revue croisée P1.14/P1.15 ; économie réconciliée avec B2/B3/B4, dépendance Mew Caf identifiée comme source manquante dans `docs/`, règles de quêtes et récompenses réconciliées avec B2/B4 et sauvegarde de campagne. Les deux sous-étapes restent ouvertes ; aucun catalogue, prix, recette, état de quête ou contenu narratif n'a été inventé.

- **2026-12-21 — Version 1.9 :** préparation P1.16 terminée : checklist et mapping des extractions vers P1.02–P1.15 publiés ; le snapshot PokéAPI est explicitement limité à un référentiel générique. P1.16 reste en attente des fichiers scénario et Pokédex régional du propriétaire.

- **2026-12-21 — Version 1.10 :** première consolidation de P1.17 publiée dans `P1_17_FUNCTIONAL_CONSISTENCY_AUDIT.md`. L'audit reste en cours ; aucune clôture de P1 ni validation pratique n'est revendiquée.

- **2026-12-21 — Version 1.11 :** revue documentaire P1.04 approfondie ; ajout d'une taxonomie des interactions et d'une fiche fonctionnelle de traçabilité. Les règles générales non approuvées sont listées comme décisions ouvertes ; P1.04 n'est pas clôturé.

- **2026-12-21 — Version 1.12 :** P1.10 — matrice de cas limites Multi Exp et vecteurs arithmétiques ajoutés à B4 ; distinction clarifiée entre principe de distribution établi et détails arithmétiques encore soumis au propriétaire. P1.10 reste ouvert.

- **2026-12-21 — Version 1.13 :** P1.12 — rapprochement du catalogue de référence et de l'audit technique des 160 PNG EBDX ; statut des droits, des ressources Primo/cinématiques et de l'intégration clarifié. P1.12 reste ouvert.

- **2026-12-21 — Version 1.14 :** P1.14–P1.15 — formulation Mew Caf resserrée sur la seule règle attestée dans B4 (six objets Pouvoir) ; plafond du protagoniste (niveaux 1–5) distingué de ses seuils/récompenses encore ouverts. Les deux sous-étapes restent ouvertes.

- **2026-12-21 — Version 1.13 :** création de P1_OWNER_DECISION_REGISTER.md, registre central des décisions attendues du propriétaire pour P1.04, P1.10–P1.12 et P1.14–P1.16 ; lien ajouté à l'audit P1.17. Aucune option proposée n'est approuvée par ce registre.

- **2026-12-21 — Version 1.14 :** P1.12 — contrôle statique des huit GIF de combat Primo, des icônes des Orbes et des 92 icônes Méga (47 présentes, 45 Z-A absentes) ; l'absence de cinématique dédiée est maintenue. P1.12 reste ouvert.

- **2026-12-21 — Version 1.14 :** P1.16 corrigé à partir de CHARTER.md et GLOBAL_INVENTORY_AND_ROADMAP.md : le scénario existe côté propriétaire et doit être intégré sans réécriture ; seule sa copie de référence manque au dépôt. Le Pokédex régional reste une entrée distincte.

- **2026-12-21 — Version 1.7 :** approfondissement documentaire P2.09 avec contrat transactionnel détaillé et 14 cas de conformité ; DEC-08 et la traçabilité NET-05 raccordés. P2.09 reste ouverte ; aucun test ni mécanisme réel n'est implémenté.

- **2026-12-21 — Version 1.8 :** raccordement de P2.09 au modèle de menaces et à la matrice des frontières : TH-TRA-01 à TH-TRA-10, SEC-TRA-01 à SEC-TRA-10 et responsabilités inter-domaines publiés. P2.09 reste ouverte ; aucun test pratique.
- **2026-12-21 — Version 1.9 :** P2.10 approfondie : publication du pack de fixtures documentaires V1, réconciliation de BA-07 avec la décision B1 déjà approuvée (DEC-40 corrigée), et raccordement des fixtures B1/B4 au catalogue CR-10. BA-06 reste partiel ; aucun test exécuté.
- **2026-12-21 — Version 1.10 :** revue croisée P2.10 publiée ; cohérence du contrat détaillé avec les contrats interservices, de persistance et de responsabilité vérifiée au niveau documentaire ; statut historique de la revue Showdown actualisé. P2.10 reste ouverte ; aucune validation pratique.
- **2026-12-21 — Version 1.11 :** pack de fixtures CR-10 étendu aux cas B2/B3/B6 et catalogue actualisé ; BA-06 reste partiel, aucune exécution de test.
- **2026-12-21 — Version 1.12 :** ajout de la fixture B5 sur la frontière d'information du profil IA par défaut ; scouting avancé toujours soumis à arbitrage propriétaire. BA-06 reste partiel ; aucun test exécuté.
- **2026-12-21 — Version 1.13 :** pack de fixtures V1.7 : extension des cas B2 sur le cycle de vie/sauvegarde et B3 sur les familles d'objets ; catalogue CR-10 raccordé. Les séquences de tour et le stockage réel restent non prouvés.
- **2026-12-21 — Version 1.14 :** pack V1.8 : extension des fixtures B8 sur le timing Méga/Primo, statuts, pièges d'entrée, K.-O., Morphing et changements de forme ordinaires ; catalogue BA-GAME-12 raccordé. Couverture complète encore ouverte ; aucun test exécuté.
- **2026-12-21 — Version 1.13 :** ajout de fixtures représentatives B7/B8 (Rayquaza, Primo-Kyogre/Groudon, coexistence Méga/Primo et compatibilité par forme) et raccordement à CR-10. Couverture complète non acquise ; aucun test exécuté.
- **2026-12-21 — Version 1.14 :** ajout de fixtures protocolaires synthétiques pour les familles CR-01/02/04/06/07/08/09/10 ; catalogue CR-10 raccordé. Elles restent documentaires et non exécutées ; BA-06 demeure ouvert.
- **2026-12-21 — Version 1.15 :** ajout de fixtures protocolaires CR-03 (restauration RNG) et CR-05 (rejet d'action invalide/hors fenêtre) ; revue P2.10 actualisée. BA-06 reste ouvert ; aucune validation pratique.
- **2026-12-21 — Version 1.16 :** ajout de fixtures B1 pour formats simple/double/Prima 3v3 et restrictions Dominant ; rosters/statistiques Dominant restent dépendants du contenu. BA-06 reste ouvert ; aucun test exécuté.

- **2026-12-21 — Version 1.15 :** ajout de `P1_04_INTERACTION_RULES_DECISION_BRIEF.md`, détaillant les options/impacts des sept arbitrages, la matrice des six familles, huit cas d'acceptation et les critères de clôture P1.04. Aucune règle non approuvée n'est introduite.

- **2026-12-21 — P1.10 revue croisée IA2 :** publication de P1_10_MULTI_EXP_P2_10_CROSS_REVIEW.md. Les invariants B4/P2.10 sont cohérents ; la chronologie de participation/réserve après un K.-O. est ajoutée comme clarification propriétaire P1-10-E. Aucun fichier P2 n'a été modifié.

- **2026-12-21 — P1.11 :** correction d'une phrase obsolète dans B5 §8.2 après revue du fixture P2 V1.2 ; la connaissance complète de l'équipe reste inactive par défaut et nécessite un scouting approuvé. Le responsable P2 doit rafraîchir le blob SHA B5 dans le manifeste de fixtures ; IA2 n'a modifié aucun fichier P2.

- **2026-12-21 — Revue IA2 des fixtures P2 B7/B8 :** addendum V1.3 contrôlé contre B7, Primo et B8 ; aucun écart fonctionnel matériel relevé. Les fixtures préservent la distinction entre compatibilité mécanique, disponibilité du Pokédex régional et droits/assets. P1.13 n'est pas rouverte ; P1.12 reste ouverte.

- **2026-12-21 — Version 1.16 :** P1.04 complétée par l'arbitrage H sur la hiérarchie entre règles globales, règles par famille, exceptions scénaristiques et invariants approuvés ; brief, spécification, audit de complétude et P1.17 synchronisés. P1.04 reste ouvert.

- **2026-12-21 — Version 1.18 :** publication du brief P1.15 sur le cycle de vie des quêtes ; sept arbitrages A–G, matrice des invariants et neuf cas fonctionnels ajoutés ; P1.15 maintenue ouverte.

- **2026-12-21 — P2.10 / Version 1.17 :** pack V1.7 étendu aux frontières B2/B3 (cycle de vie, sauvegarde stable et familles d'objets) ; pack V1.8 étendu au timing/état des transformations B8. Catalogue CR-10 et revue croisée raccordés. BA-06 reste ouvert ; aucun test exécuté.

- **2026-12-21 — P2.10 / Version 1.18 :** actualisation des SHA B4/B5 après modifications des sources par Lia numéro deux ; ajout de fixtures B4 sur la chronologie par K.-O., l'entrant tardif, le participant remplacé auteur du K.-O. et les calculs Multi Exp activés/désactivés. B5 §8.2 renforcé ; scouting avancé toujours soumis au propriétaire. BA-06 reste ouvert ; aucun test exécuté.

- **2026-12-21 — Version 1.20 :** publication du brief P1.14 sur l'économie et les commerces ; six arbitrages A–F, matrice des invariants et neuf cas fonctionnels ajoutés ; P1.14 maintenue ouverte.


- **2026-12-21 — P2.10 / audit de traçabilité protocolaire :** comparaison des clauses §§5–6 et 11–13 aux fixtures V1.17/V1.18 ; identification de trois lacunes de précision et d'une décision de rétention, sans dupliquer les fixtures existantes. BA-06 reste partiel ; aucune validation pratique.


- **2026-12-21 — P2.10 / tables de reprise protocolaire :** publication de `BATTLE_AUTHORITY_PROTOCOL_RECOVERY_DECISION_TABLE.md`, compagnon de l'audit GAP-01 à GAP-03. Les états candidats, matrices de crash/reprise et décisions propriétaire sont explicités sans choisir de technologie ni ajouter de fixtures avant approbation. P2.10 reste ouverte ; BA-06 reste partiel ; aucun test/POC pratique.


- **2026-12-21 — Complément P2.05/P2.08/P2.14 — import/export et provenance :** revue du parcours SAVE-04 existant ; ajout des précisions sur l'état non synchronisé, les exports externes non révocables, l'autorisation de la cible, le refus de résurrection après suppression, l'import hors ligne non promu, l'anti-rejeu, la validation sémantique et la migration non destructive. Ajout de SAVE-IMPORT-01 à 10, TH-SAV-10 à 12 et SEC-ID-18/19, avec traçabilité et revue croisée. P2.05/P2.08 restent ouvertes ; aucune expiration, technologie, politique de chiffrement ou duplication n'est approuvée ; aucun test/POC.

- **2026-12-21 — P2.06 / P2.05 / P2.08 :** ajout du contrat client/services §29 pour les opérations d'export local/cloud, prévisualisation, import/restauration, vérification de cible, anti-rejeu, erreurs et parcours hors ligne ; raccordement à la traçabilité §14.4. Les contrats restent conceptuels, sans endpoint ni schéma réseau ; aucun test/POC.

- **2026-12-21 — Version 1.24 :** audit complémentaire du périmètre de confidentialité des exports/imports. Client/services §29.6 et persistance §14.12 précisent la liste blanche des données du profil, l'exclusion des secrets et données de profils frères, et l'absence de transfert de droits/identité via fichier. Menaces TH-SAV-13/14, cas SAVE-IMPORT-11/12 et traçabilité §14.5 ajoutés. P2.05/P2.06/P2.08/P2.14 enrichies sans clôture ; liste exacte des champs, format et vérifications automatisées restent ouverts ; aucun test/POC.


- **Complément Version 1.24 — périmètre d'export :** P2.05/P2.06/P2.08/P2.14 raccordées à la liste blanche de données de campagne, l'exclusion des secrets et données de profils frères, et l'interdiction de transporter identité/droits via export. SAVE-IMPORT-11/12, SAVE-CLIENT-IMPORT-08, TH-SAV-13/14 et SEC-ID-20 sont des critères documentaires non exécutés. Aucun format, champ exhaustif ou contrôle automatisé n'est choisi.


- **Complément Version 1.25 — arbitrages persistance/synchronisation :** création de `PERSISTENCE_SYNC_OWNER_DECISION_BRIEF.md` et inscription de DEC-43 à DEC-48 au registre. Les options couvrent conflit, hors ligne, rétention des révisions, clés d'idempotence, restauration d'infrastructure et compatibilité des migrations. P2.05/P2.08/P2.17 restent ouvertes ; aucune option, durée ou technologie n'est approuvée ; aucun test/POC.


- **Complément Version 1.26 — cohérence des références export/confidentialité :** contrat client/services §29 renvoie désormais aux §§14.1–14.12. La revue P2.08 §12 distingue le principe de liste blanche déjà défini de l'inventaire exhaustif des champs encore à établir par domaine. P2.05/P2.08 restent ouvertes ; aucun format ni champ exhaustif n'est approuvé ; aucun test/POC.


- **Complément Version 1.27 — reprise idempotente au résultat inconnu :** protocole cloud sync §16, contrat client/services §30 et persistance §7.1 distinguent NOT_ACCEPTED, UNKNOWN_OPERATION et STATUS_UNAVAILABLE. SAVE-13 et SYNC-13 à SYNC-17 interdisent de déduire l'échec d'une absence de statut et de rejouer aveuglément après expiration/inconnue de la preuve idempotente. P2.05/P2.06/P2.08/P2.17 restent ouvertes ; DEC-46/47 non arbitrées ; aucun délai, stockage, test ou POC.


- **Complément Version 1.28 — cohérence des événements et curseurs :** protocole cloud sync §17, contrat client/services §31 et persistance §7.2 définissent l'identité/portée du curseur, l'application contiguë, l'état local récupérable avant avancement, la frontière checkpoint/instantané et le repli autoritaire en cas de trou ou de curseur invalide. SAVE-14 et SYNC-18 à SYNC-24 ajoutent les critères documentaires. P2.08 reste ouverte ; rétention, transport, stockage/checkpoint physique et tests restent ouverts ; aucun POC.


- **Complément Version 1.29 — restauration de branche sans recul de tête :** protocole cloud sync §18, persistance §4.5 et contrat client/services §32 imposent une nouvelle révision enfant de la tête cloud courante, la conservation immuable de la source, une revalidation conditionnelle au commit et une nouvelle décision explicite si la tête a changé. SAVE-15 et SYNC-25 à SYNC-29 ajoutent les critères documentaires. P2.08 reste ouverte ; atomicité physique, rétention des branches, UX et validation pratique restent à arbitrer ; aucun test/POC.

- **Complément Version 1.30 — compatibilité interversions et migration non destructive :** protocole cloud sync §19, persistance §20 et contrat client/services §33 distinguent les versions de schéma/format, de contenu/dépendances, de règles et de build/capacités client. Les règles interdisent les mutations par ancien client incompatible et la suppression/default silencieux de données inconnues ; elles couvrent migration candidate, source préservée, interruption, concurrence, downgrade et reconnexion après mise à jour. SYNC-30 à SYNC-38, SAVE-CLIENT-VERSION-01 à 06 et SAVE-16 sont raccordés à la revue P2.08 §16 et à la traçabilité §14.11. DEC-48, matrice de versions, support, conservation opaque, outillage et rétention restent ouverts ; P2.08 non clôturée, aucun test/POC/migration réelle.

- **Complément Version 1.31 — cohérence des opérations durables inter-domaines :** protocole cloud sync §20, persistance §21, contrat client/services §34 et revue P2.08 §17 formalisent l'identifiant/empreinte, le coordinateur, les propriétaires d'effets, les étapes préparées/commises, le statut global après preuve durable, la reprise sans double effet, les événements après commit et les compensations sûres uniquement. SYNC-39 à SYNC-45 et SAVE-17 sont raccordés à la traçabilité §14.12. Les contrats spécialisés Trade et Battle Authority restent les références de leur domaine ; coordination physique, outbox/inbox, rétention et compensations par effet restent ouvertes. P2.08 non clôturée ; aucun test/POC.


- **Complément Version 1.32 — restauration d'infrastructure et réconciliation post-restore :** protocole cloud sync §21, persistance §22, contrat client/services §35, revue P2.08 §18, traçabilité §14.13, matrice SAVE-18 et contrat de suppression §13 couvrent le risque qu'un snapshot restaure des statuts/opérations/inbox/outbox/cursors plus anciens que des effets métier déjà appliqués. Les règles imposent l'isolement avant reprise, la réconciliation par preuves des domaines propriétaires, l'absence de rejeu aveugle, la gestion des snapshots incohérents/restaurations partielles, la conservation du fencing postérieur au snapshot et le respect des contrats Trade/Battle Authority. Cas SYNC-46 à SYNC-56 ajoutés. DEC-47 reste ouverte ; aucune stratégie de backup/PITR, RPO/RTO, technologie, génération globale, rétention ou ordre de reprise n'est choisi. P2.08 reste ouverte ; aucun test/POC/benchmark/intégration/validation pratique.

- **Complément Version 1.33 — autorité et recevabilité des preuves post-restore :** protocole cloud sync §22, persistance §23, contrat client/services §36, revue P2.08 §19, traçabilité §14.14, matrice SAVE-19, contrat suppression §14 et brief DEC-47 précisent les attestations minimales, l'autorité du domaine propriétaire, la distinction effet métier/livraison/consommation, la preuve complète des opérations composées et les états logiques CONFIRMED_COMMITTED, CONFIRMED_NOT_APPLIED, PARTIAL, INDETERMINATE et CONTRADICTORY. SYNC-57 à SYNC-64 ajoutés. DEC-47 reste ouverte ; aucune signature, clé, horloge, journal, quorum, stockage ou autorité physique n'est choisi. P2.08 reste ouverte ; aucun test/POC/benchmark/intégration/validation pratique.
