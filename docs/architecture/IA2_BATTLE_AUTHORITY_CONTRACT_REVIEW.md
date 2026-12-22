# Revue indépendante IA2 — Contrat détaillé Battle Authority

**Projet :** Pokémon Sunset Arise  
**Mission :** revue documentaire ponctuelle autorisée le 21 décembre 2026  
**Verdict global :** cohérent avec réserves importantes  
**Nature :** revue documentaire uniquement ; aucun code, POC, test d'exécution, benchmark, intégration ou déploiement.

## 1. Résumé exécutif

Le contrat détaillé améliore nettement les documents précédents : il définit une autorité logique unique par combat, le gel des données d'admission, le séquencement et la déduplication des commandes, la reprise par snapshot/journal, les exigences RNG, les vues filtrées, le versionnement, les accusés de traitement et le commit idempotent du résultat.

La structure générale est cohérente avec le contrat interservices, le modèle d'autorité, la matrice des responsabilités et la persistance. Aucun motif documentaire ne permet toutefois de déclarer le contrat techniquement validé : la sérialisation/restauration du simulateur, le contrôle du RNG, le fencing effectif, les transactions/outbox, la sécurité interservices et les performances restent à prouver.

**Un écart majeur de fidélité aux règles est identifié :** le §8 du contrat réduit la distribution Multi Exp au « Pokémon actif » recevant 100 % de l'EXP, alors que B4 prévoit 100 % de l'EXP individuelle normale pour chaque Pokémon ayant participé, y compris après remplacement. L'enveloppe de réserve est également calculée à partir de l'EXP du participant qui a mis K.-O. l'adversaire. Le texte du contrat doit être corrigé avant d'être considéré fidèle à B4.

Les autres réserves prioritaires portent sur la course entre expiration et finalisation, la concrétisation du fencing, l'absence de protocole explicite de publication/rejeu des événements, la sémantique des séquences de commande et le niveau encore générique du corpus CR-10.

## 2. Constats détaillés

| ID | Gravité | Référence | Preuve / constat | Conséquence | Correction recommandée |
|---|---|---|---|---|---|
| BA-01 | **Bloquant** | Contrat détaillé §8 ; B4 §2.2 et §10 ; matrice technique BATTLE-11 | Le contrat dit « le Pokémon actif reçoit 100 % de l'EXP prévue ». B4 dit que chaque Pokémon ayant participé reçoit 100 % de son EXP individuelle normale, même s'il a été remplacé avant le K.-O. B4 définit séparément l'enveloppe de 60 % pour les Pokémon jamais envoyés sur le terrain, calculée depuis l'EXP du participant qui a porté le K.-O. | Le contrat peut conduire à n'accorder l'EXP qu'au Pokémon présent au moment du K.-O., en excluant à tort les participants remplacés. Cela change une règle approuvée. | Remplacer la formulation par la règle exacte de B4 : chaque participant admissible reçoit 100 % de son EXP individuelle ; les Pokémon jamais entrés se partagent une enveloppe unique de 60 % calculée sur l'EXP du participant ayant mis K.-O. Préciser les bénéficiaires K.-O. et les arrondis comme dépendances de B4. |
| BA-02 | **Majeur** | Contrat détaillé §3, §12.1 et §13 | §3 permet à tout état non terminal de devenir EXPIRED, ce qui inclut RESULT_PENDING. La liste des transitions vers ABORTED s'arrête à RESOLVING et ne mentionne pas RESULT_PENDING. §12.1 interdit le commit si la session est expirée. La priorité atomique entre résultat terminal, expiration et commit n'est pas décrite. | Une course entre finalisation et expiration peut conduire deux composants à prendre des décisions incompatibles ou laisser un résultat en attente sans issue explicite. | Définir une transition conditionnelle unique et sérialisée pour sceller le résultat, expirer ou annuler. Préciser le sort de RESULT_PENDING, le droit de reprise d'un commit déjà engagé et la règle qui prévaut en cas de concurrence. Ajouter des cas de panne/concurrence correspondants. |
| BA-03 | **Majeur** | Contrat détaillé §2 et §6.3 ; contrat interservices §2 et §7 | Le fencing est exigé et l'ancien propriétaire ne doit plus publier ni commiter. Le contrat ne précise cependant pas comment l'époque/jeton monotone est lié à chaque écriture d'état, publication d'événement et demande de commit, ni comment le stockage ou le service destinataire rejette atomiquement un jeton périmé. | L'invariant d'autorité unique est formulé, mais sa protection contre un ancien processus encore vivant n'est pas démontrée par le contrat. | Exiger que chaque mutation et effet externe porte l'époque de fencing, vérifiée par l'autorité de stockage/consommateur au point d'effet. Définir la comparaison atomique et le comportement de rejet d'un propriétaire périmé. Garder le choix technologique ouvert. |
| BA-04 | **Majeur** | Contrat détaillé §5, §6.1, §11 et §14 ; contrat interservices §5–7 | Les commandes et états doivent être durables et les accusés distinguent reçu, validé, en file, résolu et durable. En revanche, le protocole de diffusion des événements après résolution n'explicite pas de journal/outbox durable, de curseur de publication, ni de déduplication côté destinataire. | Après un crash entre la persistance et la diffusion, un événement peut ne pas être livré ; après diffusion et perte d'accusé, il peut être rediffusé. La resynchronisation par snapshot aide, mais le contrat ne définit pas la garantie de livraison/rejeu des événements. | Définir l'événement comme élément durable associé à la séquence et préciser outbox/cursor, accusé, reprise, ordre et déduplication côté client. À défaut, spécifier explicitement que les événements sont des notifications et que seule la lecture d'un état versionné fait foi. |
| BA-05 | **Majeur** | Contrat détaillé §5 et §14 ; revue croisée CR-04/CR-05 | client_command_seq est déclaré monotone par participant et expected_battle_seq sert à contrôler la fraîcheur. Le traitement indique de vérifier la séquence, mais ne définit pas complètement la politique des trous, des répétitions de séquence avec un autre command_id, des commandes concurrentes d'un même participant ou du redémarrage du compteur client. | Deux commandes distinctes peuvent présenter une séquence client identique ou sautée sans règle contractuelle précise ; la détection de rejeu et le diagnostic deviennent ambigus. | Définir la portée de chaque compteur, l'autorité qui l'attribue, les règles de gap/duplicate/out-of-order, le comportement après reconnexion et la relation entre séquence participant et séquence de combat. |
| BA-06 | **Majeur** | Contrat détaillé §14 et §17 CR-10 ; matrice Showdown B1–B8 | Le corpus liste des familles de tests (Primas, Dominants, objets, EXP/EV, capture, Méga/Primo), mais ne fournit pas encore les fixtures, préconditions, commandes et résultats attendus détaillés pour chaque règle. §14 reconnaît que chaque cas doit encore être spécifié et que les valeurs doivent provenir des règles approuvées. | CR-10 est couvert comme intention et structure, pas encore comme corpus directement exécutable ou suffisamment précis pour une revue d'implémentation. | Marquer CR-10 « partiel » jusqu'à création d'un index de cas versionné, avec liens B1–B8, données d'entrée, résultat attendu, preuve et propriétaire de validation. Ne pas inventer les cas dépendant du scénario B7. |
| BA-07 | **Majeur** | Contrat détaillé §8 ; B1 §5.1–5.3 et §11 ; matrice technique BATTLE-08 | La formule des champions Primas est donnée comme cinq premiers à min(100, N + 2), sixième à min(100, N + 3), mais le contrat dit que la formule doit être réconciliée avec la décision finale du propriétaire. B1 §5.1–5.3 décrit pourtant le calcul et le plafond de 100, tandis que B1 §11 indique que la gestion des niveaux adaptatifs lorsque le joueur approche du niveau maximal reste à décider. | Le contrat conserve à juste titre une réserve, mais les sources de règles ne sont pas parfaitement alignées sur le traitement près du niveau maximal. Il ne faut pas figer le ruleset à partir de la seule matrice. | Demander une décision explicite du propriétaire sur la portée du plafond et la règle quand N est proche de 100 ; tracer cette décision dans B1, la matrice technique et le ruleset avant implémentation. |
| BA-08 | **Observation** | Contrat détaillé §4, §10 et §12 ; matrice Nakama NET-06/13/14 | Les versions de contrat, simulateur, adaptateur, ruleset, données, snapshot et événements sont épinglées. L'attestation d'origine reste toutefois décrite comme « signature ou mécanisme équivalent à choisir » ; le cycle des clés, la révocation et les droits de vérification ne sont pas détaillés. | La provenance du résultat est exigée, mais le contrat ne donne pas encore de politique complète de confiance et de révocation. | Maintenir le choix du mécanisme ouvert, mais ajouter les exigences minimales de gestion des clés, rotation/révocation, identité du service émetteur et validation par le service de résultat. |

### Synthèse des gravités

- **Bloquant :** BA-01 (fidélité au Multi Exp B4).
- **Majeurs :** BA-02 à BA-07.
- **Observation :** BA-08.
- Aucun constat ne justifie de modifier les documents sources dans le cadre de cette mission ; les corrections sont proposées à leur propriétaire.

## 3. Matrice de couverture CR-01 à CR-10

| Critère | Statut documentaire | Références du contrat | Évaluation indépendante |
|---|---|---|---|
| CR-01 — propriétaire unique de l'état vivant | **Partiel** | §§1–3, §6.3, §17 | L'autorité logique unique et le fencing sont décrits ; le composant physique et l'application effective du fencing restent à définir/prouver (BA-03). |
| CR-02 — sérialisation, snapshot et reprise | **Partiel** | §6, §13, §14, §17 | Le principe snapshot/journal et l'arrêt sûr sont posés ; sérialisation réelle du simulateur, durabilité et compatibilité de reprise restent sans preuve. |
| CR-03 — RNG et reproductibilité | **Partiel** | §7, §14, §17 | Seed et état RNG sont exigés ; le contrôle, la sérialisation et la restauration du RNG réel du simulateur restent une condition bloquante pratique. |
| CR-04 — idempotence de bout en bout | **Couvert au niveau documentaire** | §§5–6, §12.1, §13–14, §17 | Conflit d'ID/payload, répétition et commit au plus une fois sont traités. Les tests de concurrence et de perte de réponse restent futurs. |
| CR-05 — validation serveur des actions/règles | **Partiel** | §§5, 8, 14, 17 | Les validations sont structurées, mais la fidélité Multi Exp et les ambiguïtés de niveaux empêchent de considérer la couverture métier comme complète (BA-01, BA-07). |
| CR-06 — validation et commit durable du résultat | **Couvert au niveau documentaire** | §12, §12.1, §13–14, §17 | Contrôle d'origine, participants, versions, éligibilité et idempotence sont décrits ; la transaction physique ou outbox/inbox doit encore être prouvée. |
| CR-07 — versions exactes | **Couvert au niveau documentaire** | §§4, 10, 14, 17 | Les versions et empreintes requises sont épinglées ; la politique de migration et de conservation reste à décider. |
| CR-08 — transport, ordre et backpressure | **Partiel** | §§5, 11, 13–14, §17 | Files bornées, délais et accusés sont couverts ; la publication/reprise des événements et la sémantique complète des séquences restent à préciser (BA-04, BA-05). |
| CR-09 — état complet / observations / IA | **Couvert au niveau documentaire** | §9, §14, §17 | Les vues sont séparées et filtrées par liste d'autorisation ; les tests de non-divulgation restent à exécuter. |
| CR-10 — corpus de conformité | **Partiel** | §14, §17 | Les familles de cas existent, mais les fixtures et résultats attendus détaillés ne sont pas encore constitués (BA-06). |

**Lecture importante :** « couvert au niveau documentaire » ne signifie jamais testé, implémenté ou techniquement validé.

## 4. Ambiguïtés de règles réservées au propriétaire

1. **Multi Exp :** corriger d'abord le texte du contrat pour reprendre exactement B4. Les arrondis et reliquats de l'enveloppe de réserve restent à tester/définir selon B4 §2.2 et §10.
2. **Niveaux des Primas l'Arena :** confirmer explicitement la règle près du niveau 100, compte tenu de la réserve B1 §11.
3. **B7 :** ne pas inventer les équipes, niveaux, rencontres, restrictions ou récompenses qui dépendent du scénario et du Pokédex régional.
4. **Abandon, égalité, délais et déconnexion :** le contrat laisse ces politiques à définir par format ; aucune valeur ne doit être ajoutée par IA2.

## 5. Corrections documentaires recommandées par priorité

1. Corriger BA-01 dans le contrat détaillé §8 et répercuter la même formulation dans les documents dépendants, après coordination avec leur propriétaire.
2. Définir la priorité atomique entre expiration, abandon, résultat en attente et commit (BA-02).
3. Rendre le fencing vérifiable à chaque effet d'écriture/publication/commit (BA-03).
4. Définir la durabilité et le rejeu des événements, ou déclarer explicitement les événements non autoritaires et récupérables par snapshot (BA-04).
5. Formaliser les séquences participant/combat et leurs cas limites (BA-05).
6. Construire le corpus CR-10 avec fixtures et résultats attendus provenant des règles approuvées (BA-06).
7. Obtenir l'arbitrage B1 sur les niveaux adaptatifs près du plafond (BA-07).
8. Définir les exigences de cycle de vie de l'attestation et des clés (BA-08).

Ces corrections sont des recommandations. Le présent rapport ne modifie aucun document source.

## 6. Éléments exigeant une preuve pratique

Les éléments suivants ne peuvent pas être validés par cette revue documentaire :

- sérialiser et restaurer exactement l'état du simulateur retenu ;
- contrôler et restaurer son RNG sans biais ni double consommation ;
- prouver le fencing contre un ancien propriétaire encore actif ;
- prouver l'atomicité de la résolution et la durabilité du journal/snapshot ;
- démontrer le commit au plus une fois avec transactions ou outbox/inbox sous concurrence et pannes ;
- vérifier la non-divulgation des observations joueur/IA ;
- tester les pertes, duplications, retards, réordonnancements et saturations du transport ;
- valider les règles B1–B8 dans le simulateur et l'adaptateur ;
- mesurer latence, capacité, reprise et coûts sur l'environnement cible.

**Aucun de ces essais n'a été exécuté ni autorisé par cette mission.**

## 7. Fichiers consultés et versions

Versions de main consultées pendant cette revue :

| Fichier | Blob SHA |
|---|---|
| AI_2_DEVELOPER_INSTRUCTIONS.md | 397e2201e778b26d97d7c6def30bfe9042310924 |
| docs/coordination/AI_WORK_SPLIT.md | 71ba10fec24aba419f58885bbff6c032ea47688c |
| docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md | 1d342252b85a9c4b73a60f10812dadc899d512ad |
| docs/architecture/BATTLE_SERVICE_INTERSERVICE_CONTRACT.md | 3174fa551186972f89ea2ce8a8d36c0444dfb5b6 |
| docs/architecture/BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md | ed7ff3d459b2b2aae95e5022c1205ca08c71dbdd |
| docs/architecture/SHOWDOWN_CONTRACT_CROSS_REVIEW.md | 471c1e6cc652e4e2f8b6d365a3dc8bfe1b9a4c96 |
| docs/architecture/DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md | b28d53d463bbc855be4b94a8937276109cc8ab99 |
| docs/architecture/PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md | 9e83ae4a34b361c5ef8101017b05c31adac1c25f |
| docs/architecture/NAKAMA_VALIDATION_MATRIX.md | e7334529f6df140a42736ff717d2c985fa4261c5 |
| docs/architecture/TECHNICAL_REQUIREMENTS_MATRIX.md | b2fb8c0d3264019473db827e3d4a4a0d0f31d212 |
| docs/battle/SHOWDOWN_B1_B8_COMPATIBILITY_MATRIX.md | d5a9ea4a89971052f35e7d7610bd4f5ac98b729d |
| docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md (B4) | c12108e7141166976ef3e486a813a879eb29b7c0 |
| docs/battle/GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md (B1) | f9d3536d9bffff53faf430e62a279f0658bfb5d9 |

Sources externes : aucune source externe utilisée ; la revue s'appuie sur les documents du dépôt.

## 8. Contrôles, limites et déclaration finale

- Le rapport cible docs/architecture/IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW.md était absent sur main avant création.
- Seul ce rapport est créé par IA2 dans le cadre de cette mission.
- Les documents sources, les fichiers de combat, les assets, le code et les services restent inchangés.
- Aucun test automatisé, test manuel, POC, benchmark, intégration ou déploiement n'a été exécuté.
- Les références de lignes ne sont pas citées car les constats sont ancrés aux sections nommées et aux blob SHAs ci-dessus ; les versions examinées sont ainsi identifiables.

**Conclusion :** le contrat est cohérent avec réserves importantes. BA-01 doit être corrigé avant validation de la fidélité aux règles. Les réserves BA-02 à BA-07 doivent être résolues ou explicitement acceptées comme portes ouvertes avant revue d'implémentation. Le rapport ne vaut ni approbation de l'architecture ni autorisation de POC/développement.


## 9. Addendum de réévaluation — version actuelle du contrat (22 décembre 2026)

**Motif :** le rapport initial (§7) épinglait le contrat au blob `1d342252b85a9c4b73a60f10812dadc899d512ad`. Le contrat actuellement présent sur `main` est au blob `b33540b8b77ba1728c71ededf94793f689c0f8a8`. Le présent addendum actualise les constats affectés par cette évolution. Il ne supprime pas l'historique de la revue initiale et ne prétend pas qu'une preuve d'exécution a été produite.

### 9.1 Réévaluation des constats BA-01 à BA-08

| ID initial | État après réexamen | Preuve actuelle | Conclusion actualisée |
|---|---|---|---|
| BA-01 — Multi Exp | **Résolu au niveau documentaire** | Contrat §8 : chaque participant admissible reçoit 100 % de son EXP individuelle, même après remplacement ; les réserves se partagent une enveloppe unique de 60 % calculée sur l'EXP du participant ayant porté le K.-O. ; un Pokémon K.-O. ne reçoit pas l'EXP de ce K.-O. | L'écart majeur du rapport initial n'est plus présent dans le contrat actuel. Les arrondis/reliquats de l'enveloppe réserve restent explicitement à préciser selon B4 ; les fixtures conditionnelles du pack ne valent pas approbation de cette politique d'arrondi. |
| BA-02 — expiration / résultat | **Résolu au niveau contractuel** | Contrat §3 : `RESULT_PENDING` est un résultat terminal scellé, non remplaçable par `EXPIRED`. Le paragraphe « Arbitrage atomique expiration/finalisation » impose une transition conditionnelle sérialisée et définit les deux gagnants possibles de la course. | La contradiction documentaire relevée initialement est corrigée. L'atomicité réelle et la reprise restent à prouver en implémentation. |
| BA-03 — fencing | **Résolu au niveau contractuel ; preuve pratique ouverte** | Contrat §6.3 : chaque mutation durable, avancement de séquence, entrée journal/outbox et demande de commit porte l'époque ; le point de persistance/destinataire la compare atomiquement et rejette une époque périmée. | Le mécanisme d'application est désormais décrit. Le fencing physique et l'absence d'effet obsolète nécessitent toujours une preuve de concurrence et de panne. |
| BA-04 — publication/rejeu | **Résolu au niveau contractuel ; preuve pratique ouverte** | Contrat §11 : événements durables liés à la progression, identifiants stables, livraison au moins une fois, curseur/accusé par consommateur, reprise depuis dernier accusé durable et déduplication durable côté consommateur. | Le manque de protocole relevé initialement est comblé dans la spécification. Le choix du broker et la preuve outbox/inbox restent ouverts. |
| BA-05 — séquences | **Résolu au niveau contractuel** | Contrat §5 : portée `battle_id + participant_id`, règles de répétition, conflit, séquence périmée, trous autorisés, sérialisation des requêtes concurrentes et reprise après reconnexion. | La sémantique des séquences est désormais explicite. Les tests de concurrence/reconnexion restent non exécutés. |
| BA-06 — corpus CR-10 | **Partiellement amélioré ; reste ouvert** | Contrat §14 et catalogue/pack actuels : cas protocolaires supplémentaires pour expiration/finalisation, fencing, crash publication, perte d'accusé, reconnexion, retry de commit ; couverture B2/B3/B7/B8 étendue et fixtures B4 rétablies. | La couverture documentaire est plus substantielle, mais le contrat lui-même déclare incomplètes la séquence tactique B2, l'inventaire final B3 et les matrices B7/B8. Les dépendances du propriétaire restent ouvertes. BA-06 demeure partiel. |
| BA-07 — niveaux Primas | **Résolu au niveau de la règle documentaire** | Contrat §8 et B1 §§5.1, 5.3, 9 : formule approuvée par le propriétaire le 20 décembre 2026 ; cinq premiers à `min(100, N + 2)`, sixième à `min(100, N + 3)`. Pack fixtures §3 : N=97 à 100. | La réserve du rapport initial est obsolète : la formule est présentée comme approuvée et couverte par des fixtures documentaires. La validation du comportement runtime reste future. |
| BA-08 — attestation / clés | **Résolu au niveau des exigences documentaires ; choix technique ouvert** | Contrat §12.2 : identité et autorisation de l'émetteur, battle/result IDs, empreinte, séquence terminale, époque et versions ; cycle de vie des clés défini si signature retenue. | Le manque d'exigences relevé initialement est corrigé. Le mécanisme cryptographique et le fournisseur de clés restent à choisir en P4/P5 ; aucune clé réelle n'est définie. |

### 9.2 Matrice CR-01 à CR-10 — statut révisé

| Critère | Statut révisé | Motif / preuve |
|---|---|---|
| CR-01 — autorité unique | **Partiel** | Contrat §§1–3 et 6.3 : autorité et fencing contractuellement détaillés ; choix physique et preuve de concurrence manquants. |
| CR-02 — sérialisation/reprise | **Partiel** | Contrat §6 et fixtures de reprise : stratégie documentaire définie ; sérialisation/restauration réelle du simulateur et durabilité non prouvées. |
| CR-03 — RNG | **Partiel** | Contrat §7 : état RNG et ordre requis ; contrôle/restauration du RNG du simulateur non démontrés. |
| CR-04 — idempotence | **Couvert au niveau documentaire** | Contrat §§5–6, 12–13 ; réservation/déduplication et fixtures de retry/reconnexion décrites. Les tests restent à faire. |
| CR-05 — validation serveur/règles | **Partiel** | Contrat §§5 et 8, Multi Exp aligné sur B4 ; arrondis B4 et autres arbitrages/données de règles encore ouverts. |
| CR-06 — résultat/commit | **Couvert au niveau documentaire** | Contrat §§3, 12 et 12.1–12.2 : scellement, attestation, idempotence et reprise ; transaction et sécurité effectives non prouvées. |
| CR-07 — versions | **Couvert au niveau documentaire** | Contrat §§4 et 10 : versions/empreintes épinglées ; politique de migration/conservation et preuve opérationnelle restent ouvertes. |
| CR-08 — transport/ordre | **Partiel** | Contrat §§5, 6.3, 11 et 13 : outbox/cursor, livraison au moins une fois et déduplication définis ; choix technique et mesures restent à faire. |
| CR-09 — confidentialité/IA | **Couvert au niveau documentaire** | Contrat §9 : projections séparées et filtrées ; tests de non-divulgation non exécutés. |
| CR-10 — corpus de conformité | **Partiel** | Catalogue et pack V1.18 plus détaillés, mais les lacunes B2/B3/B5/B7/B8 et dépendances propriétaire empêchent de déclarer la couverture exhaustive. |

**Interprétation :** « résolu au niveau contractuel/documentaire » signifie que la lacune textuelle initiale a été traitée dans les documents consultés. Cela ne signifie ni implémentation, ni test réussi, ni validation de sécurité ou de performance.

### 9.3 Points de règles et décisions toujours ouvertes

- B4 : arrondis et reliquats de l'enveloppe de réserve ; cas d'attribution résiduelle, K.-O. simultané, niveau 100 et interprétation `s=1` selon les décisions identifiées dans le pack §4.4.
- B5 : arbitrages P1 sur les profils, paramètres/calibration et frontière d'information/scouting ; aucune valeur ou politique ne doit être déduite par IA2.
- B7/B8 : scénario/Pokédex régional et complétude des matrices/catalogues par forme ; les données manquantes ne sont pas inventées.
- P4/P5 : choix du simulateur, stockage, transport, mécanisme d'attestation et preuves pratiques.

### 9.4 Manifest des versions effectivement reconsultées

| Fichier | Blob SHA |
|---|---|
| `AI_2_DEVELOPER_INSTRUCTIONS.md` | `2d088e0da72803646e2ef69fbd4406d0cfdb5457` |
| `docs/coordination/AI_WORK_SPLIT.md` | `953c5393b7922ca766d323320296d30e42150ab5` |
| `docs/coordination/DUAL_AI_WORKING_AGREEMENT.md` | `e91786bb536d57d35a1b342c1aa4e3e706c3b1c9` |
| `docs/PROJECT_MASTER_ROADMAP_AND_STATUS.md` | `7bfd267619876c4da928ae46ff10982afa91be66` |
| `docs/PROJECT_P1_P2_SUBPHASES.md` | `a2bb768f4f22447565f0fb10ab1ee0954890e4bd` |
| `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md` | `b33540b8b77ba1728c71ededf94793f689c0f8a8` |
| `docs/architecture/BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` | `7a04a2af8c2f471678787c8a4365a73dcd01c2d9` |
| `docs/architecture/BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md` | `6b96e762cc2c0fe95e947f7fe2e5bf96fa1bbbb3` |
| `docs/architecture/SHOWDOWN_CONTRACT_CROSS_REVIEW.md` | `2d9ded944092bda8ffbc8aa7e9d131f79bd3f68b` |
| `docs/architecture/DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` | `231b015cde96c0d5720858a796582775e3af507d` |
| `docs/architecture/PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` | `cf27d77c323c058a1dccf347e892e859acab5216` |
| `docs/architecture/NAKAMA_VALIDATION_MATRIX.md` | `e7334529f6df140a42736ff717d2c985fa4261c5` |
| `docs/architecture/TECHNICAL_REQUIREMENTS_MATRIX.md` | `bed03d2bda7f250011e69c17b5ad0be5cbb51e23` |
| `docs/battle/SHOWDOWN_B1_B8_COMPATIBILITY_MATRIX.md` | `d5a9ea4a89971052f35e7d7610bd4f5ac98b729d` |
| `docs/architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md` | `cdbe00f0a00d737b36a837cf653c40c522311ce2` |
| `docs/architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` | `d15e1206f911a951085bb31860ed02e723231997` |
| `docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` (B4) | `cbf189e05fca095cbce7ca4c7dbe570b1b4f7e8c` |
| `docs/battle/GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md` (B1) | `f9d3536d9bffff53faf430e62a279f0658bfb5d9` |

### 9.5 Déclaration de portée

Cette réévaluation est documentaire. Aucun code, service, asset, donnée de jeu ou document source n'a été modifié. Aucun test automatisé ou manuel, POC, benchmark, test de charge, intégration, déploiement, test de concurrence, test de reprise, validation RNG ou audit de sécurité n'a été exécuté. Le rapport initial est conservé et complété par cet addendum afin de préserver la traçabilité ; les statuts des constats initiaux doivent désormais être lus avec le présent §9.


## 10. Follow-up documentary review — protocol addendum §§26.1–26.4 (22 December 2026)

**Scope.** Re-read the current Battle Authority detailed contract §§26.1–26.4 against the battle interservice contract, persistence lifecycle contract, protocol recovery decision table, CR-10 catalogue and fixture pack. This is a documentary cross-check; it does not approve the proposed rules or select a physical mechanism.

### 10.1 Findings

| ID | Severity | Evidence | Finding and consequence | Required next step |
|---|---|---|---|---|
| BA-PROT-05 | Major / owner decision | Detailed contract §26.1; interservice §§4–5 and 7; persistence §§7–7.1 | The proposal correctly joins first-use reservation, participant binding, canonical payload hash, participant sequence and durable acceptance. The interservice contract supports stable operation identity and same-identity retry; persistence distinguishes UNKNOWN_OPERATION from proven non-acceptance. However, §26.1 still leaves the uniqueness scope (battle_id + command_id or wider) to the owner. A reservation cannot be treated as accepted or consume sequence/RNG before the recoverable acceptance boundary. | Owner must approve the uniqueness scope and collision/identity authority. Later design must prove the reservation/acceptance boundary is recoverable. |
| BA-PROT-06 | Major / owner decision | Detailed contract §26.2; interservice §§6.3 and 7; persistence §§6–7 and 22–23 | The same-domain effect + inbox + contiguous cursor atomicity is compatible with the baseline. Cross-domain effects require stable downstream idempotency and domain-owner evidence. Delivery or acknowledgement alone is not proof of application. The proposal is semantic, not a demonstrated transaction. | Keep the distinction between same-domain atomicity and cross-domain reconciliation; specify physical boundaries only after architecture decisions. |
| BA-PROT-07 | Major / owner decision | Detailed contract §26.3; client/service event contract §6; persistence §§22–23 | Hold/replay/snapshot/poison isolation is compatible for explicitly ordered streams. It must not be generalized to coalescible or reorder-tolerant notifications. Snapshot installation and cursor advancement require a recoverable boundary and owner evidence after restoration. | Approve the stream classes and ordering scope; define producer replay/snapshot capabilities and the audited poison-event procedure. |
| BA-PROT-08 | Observation / owner decision | Detailed contract §26.4; persistence §§7–8 and 22–23; decision register DEC-39/DEC-46 | No contradiction was found, but command dedupe, terminal status, result/evidence, event replay and diagnostic logs have different purposes and deletion constraints. One generic TTL would not be justified. | Reconcile BA-PROT-04 with DEC-39 and DEC-46 using separate retention classes; do not invent durations. |

### 10.2 Cross-contract conclusions

1. Command sequence, authoritative battle sequence, event sequence and consumer contiguous cursor are distinct concepts. They must not be collapsed into one counter without a later approved proof.
2. A reservation is not a durable accepted command. Acceptance must be recoverable before RNG consumption or gameplay effects begin.
3. A restored cursor, coordinator record or delivery acknowledgement is not by itself evidence that a domain side effect occurred. The owning domain must supply the relevant durable evidence.
4. Event ordering rules apply only to streams whose contracts require contiguous ordering. Presence and other coalescible notifications are outside this rule unless their own contracts say otherwise.
5. The contract's §§26.1–26.3 remain proposals awaiting owner approval; §26.4 remains open. No physical transaction, broker, database, snapshot format, key, TTL or hosting choice is approved by this review.

### 10.3 CR-10 impact

The new clauses expose four protocol case families that should be added to the documentary catalogue/fixture pack only after the owner approves the semantics:

- first-use command reservation: concurrent same-key/same-hash and same-key/different-hash;
- crash boundary between reservation, acceptance, sequence advancement and RNG;
- consumer effect/inbox/cursor crash matrix, including same-domain and cross-domain recovery;
- ordered-stream gap, replay/snapshot repair and poison-event quarantine without cursor advancement.

These are candidate documentary cases, not executable tests. Existing CR-10 cases should not be duplicated; each new case must be cross-referenced to the relevant existing command/replay/recovery family. The exact payloads and expected physical behavior remain conditional on owner decisions and architecture choices.

### 10.4 Status

The follow-up review found no material documentary contradiction between §§26.1–26.4 and the current interservice/persistence baselines. It did identify four explicit owner-decision/precision points (BA-PROT-05–08) and a bounded set of candidate CR-10 additions. **P2.10 remains open; BA-06 remains partial.** No owner approval, code, POC, executable test, benchmark, database/broker configuration, integration or runtime validation is claimed.
