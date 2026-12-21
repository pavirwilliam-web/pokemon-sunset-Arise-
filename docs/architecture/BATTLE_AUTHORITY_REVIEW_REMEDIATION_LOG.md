# Journal de réconciliation — revue IA2 Battle Authority

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Sous-étape :** P2.10 — Autorité et architecture des combats en ligne  
**Rapport source :** [IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW.md](IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW.md)  
**Contrat corrigé :** [BATTLE_AUTHORITY_DETAILED_CONTRACT.md](BATTLE_AUTHORITY_DETAILED_CONTRACT.md)  
**Nature :** corrections documentaires uniquement ; aucun code, POC, test, benchmark, intégration ou déploiement.

## 1. Résultat de la réconciliation

La revue IA2 avait conclu à un contrat cohérent avec réserves importantes. Le constat bloquant BA-01 et plusieurs réserves majeures ont été traités dans une nouvelle version documentaire du contrat détaillé.

La correction ne vaut pas validation technique. P2.10 reste ouverte jusqu'à la constitution du catalogue CR-10, à la résolution ou à l'arbitrage des réserves restantes, et à la revue de cohérence des documents dépendants.

## 2. Suivi des constats IA2

| ID | Constat initial | Traitement documentaire actuel | Statut |
|---|---|---|---|
| BA-01 | Le contrat attribuait l'EXP au seul Pokémon actif et contredisait B4. | §8 corrigé et revu contre B4 §2.2 : chaque participant admissible reçoit 100 % de son EXP individuelle ; les réservistes se partagent une enveloppe unique de 60 % calculée sur l'EXP du participant ayant mis K.-O. ; les Pokémon K.-O. ne reçoivent pas l'EXP du K.-O. concerné. Les propositions B4 d'arrondi et cas limites restent conditionnelles. | **Réconcilié documentairement ; arbitrages B4 distincts encore ouverts** |
| BA-02 | Course entre expiration, RESULT_PENDING et commit. | §3 et §12.1 précisent la transition sérialisée : avant scellement, l'expiration peut gagner ; après scellement en RESULT_PENDING, le commit reste récupérable et l'expiration ne peut plus invalider le résultat. | **Traité documentairement — preuve pratique future** |
| BA-03 | Fencing exigé mais pas imposé au point d'effet. | §6.3 exige l'époque de fencing sur mutations, séquences, journal/outbox et commits ; contrôle atomique au point de persistance/effet ; invalidation des anciens propriétaires. | **Traité documentairement — preuve pratique future** |
| BA-04 | Publication/rejeu des événements et déduplication insuffisamment spécifiés. | §11 définit journal/outbox durable, identifiants stables, curseurs/accusés, livraison au moins une fois, déduplication consommateur et récupération par état versionné. | **Traité documentairement — technologie ouverte** |
| BA-05 | Sémantique des séquences client incomplète. | §5 définit portée par combat/participant, compteur strictement croissant, gaps permis, conflits de séquence, sérialisation des requêtes concurrentes et reprise après reconnexion. | **Traité documentairement — preuve pratique future** |
| BA-06 | Corpus CR-10 trop générique, sans fixtures et résultats détaillés. | Catalogue CR-10 et pack de fixtures V1.9 publiés ; cas source-dérivés B1–B8 représentatifs et fixtures protocolaires synthétiques CR-01 à CR-10 reliés par IDs stables, préconditions, actions, résultats attendus et manifeste SHA. La couverture exhaustive B2/B3/B5/B7/B8 et les données dépendant du propriétaire restent incomplètes. | **Partiellement traité — toujours ouvert, couverture documentaire à compléter** |
| BA-07 | Règle des niveaux des champions Primas près du plafond de niveau. | Réconciliation effectuée : B1 §§5.1, 5.3 et 9 indique explicitement que la politique a été approuvée par le propriétaire le 20 décembre 2026 : cinq Pokémon à `min(100, N + 2)`, sixième à `min(100, N + 3)`. Fixtures de frontière N=97–100 publiées dans `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md`. | **Résolu documentairement par la décision B1 déjà approuvée ; conformité pratique future** |
| BA-08 | Cycle de vie de l'attestation et des clés insuffisamment détaillé. | §12.2 fixe les exigences d'identité de service, autorisation, rotation, chevauchement, révocation et vérification des attestations historiques ; mécanisme/fournisseur restent ouverts. | **Traité documentairement — technologie ouverte** |

## 3. Référentiel EXP à préserver

La règle source est B4 §2.2. Le contrat ne doit pas la simplifier en « Pokémon actif » ou en « Pokémon ayant porté le K.-O. seulement ».

- Chaque Pokémon ayant participé au combat reçoit sa propre EXP individuelle normale pour chaque K.-O. auquel il est admissible, même s'il a été remplacé avant le K.-O.
- Un Pokémon K.-O. ne reçoit pas l'EXP du K.-O. concerné.
- Les Pokémon jamais envoyés sur le terrain se partagent une enveloppe de 60 % de l'EXP attribuée au participant qui a porté le K.-O.
- Les 60 % constituent une enveloppe unique répartie entre les réservistes admissibles, pas 60 % par réserviste.
- Les EV sont attribués selon la règle distincte de participation B4.
- Les arrondis et reliquats de l'enveloppe de réserve restent à préciser selon B4 ; aucun test ne doit changer le plafond global de l'enveloppe.

## 4. Travaux encore requis pour P2.10

1. Compléter les fixtures B2 (flux complet d'un tour, changements, K.-O. et fin) et B3 (couverture élargie des familles d'objets et cibles).
2. Compléter la couverture des matrices B7/B8 et traiter les décisions propriétaire restantes B4 et B5 sans les convertir en règles par défaut.
3. Maintenir les cas dépendants du scénario/Pokédex régional explicitement bloqués jusqu'à réception des fichiers du propriétaire.
4. Conserver la revue croisée publiée dans `P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md` comme référence de cohérence ; toute modification ultérieure de B1–B8 doit entraîner la mise à jour des SHA et fixtures affectés.
5. Préparer les critères de preuve P5 (RNG, fencing, atomicité, outbox, commit, projections), sans les exécuter avant un GO pratique distinct.

## 5. Portes de validation non franchies

Les éléments suivants restent non prouvés : sérialisation/restauration réelle du simulateur, contrôle et restauration du RNG, fencing effectif, atomicité/durabilité du journal, livraison/rejeu des événements, commit au plus une fois sous concurrence, non-divulgation des vues, conformité réelle B1–B8, latence, capacité et coût.

Aucun test pratique n'a été effectué. Le présent journal n'autorise aucun développement ni POC.

## 6. Historique

- **2026-12-21 :** première réconciliation documentaire après réception du rapport IA2 ; corrections BA-01 à BA-05 et BA-08 intégrées au contrat détaillé ; BA-06 reste ouvert ; BA-07 est désormais résolu documentairement par la décision B1 approuvée.


### Avancement complémentaire BA-06

- **2026-12-21 :** catalogue initial CR-10 publié. Le catalogue structure les cas et leurs attentes, mais ne clôt pas BA-06 : les fixtures versionnées et les données dépendant du propriétaire restent à finaliser.


### Sources B1–B8 épinglées

Le catalogue CR-10 inclut maintenant le manifeste des SHA blob des documents B1 à B8 utilisés pour ses cas initiaux. Cela améliore la reproductibilité documentaire ; les fixtures versionnées et les données dépendant du propriétaire restent à finaliser, donc BA-06 demeure ouvert.


### Réconciliation BA-07 — 21 décembre 2026

La relecture du document B1 a confirmé que son en-tête porte le statut « approuvé par l'utilisateur le 20 décembre 2026 » et que §9 réaffirme expressément la formule des Primas et son plafond. Le registre DEC-40 et le contrat Battle Authority conservaient pourtant une mention obsolète « arbitrage requis ». Cette contradiction documentaire a été corrigée : BA-07 est résolu au niveau documentaire, sans nouvelle question au propriétaire. Les fixtures `BA-FX-B1-PRIMA-097` à `BA-FX-B1-PRIMA-100` sont publiées dans `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md`. Aucun test n'a été exécuté.

### Fixtures B4 — approfondissement BA-06

Le pack `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` formalise les exemples numériques B4 et les cas de participation, de réservistes et d'EV. Il distingue strictement les invariants B4 des propositions de floor/reliquat, de `s = 1`, d'admissibilité niveau 100 et des K.-O. sans auteur identifiable, qui restent à valider par le propriétaire. BA-06 reste ouvert pour les autres domaines B1–B8 et les fixtures génériques.


### Extension du pack de fixtures V1.1 — 21 décembre 2026

Le pack `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` comprend désormais des cas source-dérivés B2 (issue K.-O. simultané, équipe complète K.-O., dresseur déjà battu, sauvegarde sur état stable), B3 (Potion/action, absence d'effet, double et restriction Dominant) et B6 (vecteurs numériques de capture en combat sans capture critique et exemples de capture directe). Le catalogue CR-10 référence les nouveaux IDs.

BA-06 reste ouvert : les cas B1 de formats et restrictions, la couverture élargie B2/B3, B5, B7/B8 et les cas génériques d'autorité/résultat doivent encore être complétés. Les données scénaristiques restent dépendantes du propriétaire. Aucun test n'a été exécuté.


### Rafraîchissement du manifeste source CR-10 — 21 décembre 2026

La vérification du manifeste initial a détecté des SHA obsolètes pour B2, B4, B5 et B7. Le tableau du catalogue CR-10 §6 a été actualisé avec les SHA des fichiers actuels du dépôt. Les fixtures V1.1 conservent leur propre manifeste exact dans le pack. Toute nouvelle modification d'une source B1–B8 impose une revue de ses cas dépendants.


### Fixtures B5 — mise à jour V1.2

Le pack V1.2 ajoute `BA-FX-B5-OBSERVATION-DEFAULT-01` pour la frontière d'information de l'IA par défaut, ainsi qu'un cas explicitement bloqué pour le scouting avancé non approuvé. Le catalogue CR-10 est raccordé. La force tactique et les benchmarks restent hors de cette fixture ; l'arbitrage B5 §8.2 reste au propriétaire.


### Fixtures B7/B8 — mise à jour V1.3

Le pack ajoute des cas représentatifs de Méga-Évolution, de Primo-Résurgence, de leur coexistence et de compatibilité par forme (Rayquaza, Kyogre, Groudon, Floette Éternelle, Floette ordinaire, Zygarde Forme Parfaite et variantes X/Y). BA-GAME-11/12 du catalogue CR-10 y renvoient. La couverture complète des formes, la disponibilité dans le Pokédex régional et les assets restent des sujets distincts ; aucune validation pratique n'a été faite.


### Fixtures protocolaires génériques — mise à jour V1.4

Les cas génériques CR-01/02/04/06/07/08/09/10 ont maintenant des fixtures synthétiques stables dans le pack V1.4 et sont reliés au catalogue CR-10. Les digests symboliques sont des étiquettes de scénario, pas des valeurs cryptographiques. Les cas restent documentaires ; aucun crash, test concurrent, test RNG, test de sécurité ou commit réel n'a été exécuté.


### Fixtures CR-03/CR-05 — mise à jour V1.5

Le pack V1.5 ajoute des fixtures synthétiques pour la restauration RNG (CR-03) et la validation/rejet d'action côté serveur (CR-05). Le catalogue CR-10 les référence. Les capacités de sérialisation/restauration RNG du simulateur restent à prouver en P5 ; les fixtures concrètes d'actions doivent être extraites des sources approuvées B1–B8. Aucun test n'a été exécuté.


### Fixtures B1 — formats et restrictions Dominant, mise à jour V1.6

Le pack ajoute des fixtures pour le combat simple par défaut, le double déclaré, la sélection Prima 3v3, les restrictions de capture/soins/statuts des Dominants et le déclenchement unique du renforcement à 50 % PV. Aucun roster concret ni statistique de renforcement n'a été inventé. Le choix technique de l'entrée différée ou simultanée de l'allié reste ouvert.


### Fixtures B2/B3 — mise à jour V1.7

Le pack V1.7 et le catalogue CR-10 étendent BA-GAME-03/04 avec les frontières de cycle de vie/sauvegarde B2 et des familles d'objets B3. Les effets d'objets sont des valeurs de référence B3, non une décision de disponibilité dans le contenu. La planification exacte des tours, les transactions de sauvegarde et la validation runtime restent hors preuve documentaire. Aucun test exécuté.


### Fixtures B8 — mise à jour V1.8

Le pack V1.8 étend BA-GAME-12 avec des cas de timing/état de transformation, notamment post-Méga, Primo, statuts, pièges d'entrée, K.-O., Morphing et séparation des changements de forme ordinaires. Le catalogue CR-10 est raccordé. Cela ne remplace pas la vérification exhaustive de la matrice de formes ni la preuve de compatibilité Showdown ; aucun test exécuté.


### Extension V1.7/V1.8 — B2/B3 et B8

Le pack V1.7 élargit les cas B2 (priorité d'événement, fuite interdite, capture terminale, retour victoire/défaite, sauvegarde manuelle/autosauvegarde et conservation de campagne) et B3 (restauration PV, rappels, PP, statuts, boosts, protection d'équipe, fuite et Cendre Sacrée). Le pack V1.8 étend B8 aux événements post-Méga/Primo, statuts, pièges d'entrée, K.-O., Morphing, changements de forme et exclusion des règles de jauge Z-A. Les cas sont reliés au catalogue CR-10. Les séquences tactiques complètes, la couverture exhaustive des objets/formes et les preuves runtime restent ouvertes ; aucun test exécuté.


### Fixtures B4/B5 — actualisation source V1.9

Les SHA B4/B5 du manifeste ont été actualisés aux blobs courants. B5 §8.2 clarifie que le scouting avancé est le seul moyen éventuel d'accéder à l'équipe complète, uniquement s'il est approuvé et déclaré dans la rencontre ; la fixture IA par défaut reste alignée. B4 clarifie la chronologie par K.-O. ; le pack ajoute les cas de participation tardive, de participant remplacé qui porte le K.-O., de distribution Multi Exp activée/désactivée et de montée de niveau entre K.-O. Les éléments identifiés comme propositions restent soumis au propriétaire. Aucun test exécuté.


## 8. Addendum P2.10 — extension documentaire B2/B3 (pack V1.10)

BA-06 a été renforcé par des fixtures B2 couvrant les quatre modes de déclenchement documentés, l'échec et l'interdiction de capture, le cas sans Ball, l'égalité, les restrictions boss/gardiens et la persistance au retour. B3 couvre désormais davantage d'effets nommés et de limites : restauration maximale, PP, rappels, confusion, taux critique, précision, plafonds sans effet, cibles de réserve, ordre de résolution et exclusions. Les sources B2/B3 ont été relues et leurs SHA n'ont pas changé.

**Statut BA-06 :** toujours partiel. Le séquencement tactique complet ne peut pas être spécifié à partir de B2 seul ; il faut une définition fonctionnelle/technique sans inventer l'ordre. La liste finale d'objets de Sunset Arise, le système d'amitié et les matrices exhaustives B7/B8 restent ouverts. Aucun code, test, POC ou validation pratique n'a été réalisé.


## 9. Addendum P2.10 — extension documentaire B7/B8 (pack V1.11)

Les fixtures B7/Primo/B8 ont été étendues aux préconditions et refus d'activation, à l'ordre d'action et aux statistiques après Méga, à la conservation de l'instance, à la protection des objets, aux conditions de disponibilité, à l'ordre des pièges et des météos spéciales, à l'événement post-Méga, aux couches d'état, aux changements de forme ordinaires, au cumul, à Relais et aux attaques en deux tours. Les trois SHA sources B7 Méga, B7 Primo et B8 ont été recontrôlés sans changement.

**Statut BA-06 :** toujours partiel. Les fixtures représentent les interactions mécaniques documentées ; elles ne remplacent pas la table exhaustive de 93 entrées de référence Méga ni le contrôle de disponibilité de chaque forme dans le Pokédex Sunset Arise. Les assets/droits, les données exactes par forme et la compatibilité du simulateur restent ouverts. Aucun test, POC ou validation pratique n'a été réalisé.


## 10. Addendum P2.10 — correction de traçabilité B4 (pack V1.12)

Le contrôle des IDs CR-10 a révélé cinq fixtures B4 référencées par BA-GAME-05/07 mais absentes du pack : `BA-FX-B4-LATE-ENTRY-NO-RETROACTIVE-01`, `BA-FX-B4-SWITCHED-KO-AUTHOR-01`, `BA-FX-B4-MULTIEXP-OFF-GENV-01`, `BA-FX-B4-MULTIEXP-ON-S1-01` et `BA-FX-B4-SEQUENTIAL-KO-LEVEL-UP-01`. Elles sont désormais définies au §18 du pack V1.12, avec distinction entre règles explicites et propositions conditionnelles. Le SHA B4 est inchangé.

**Statut BA-06 :** la traçabilité de ces cinq IDs est corrigée ; les arbitrages B4 ne sont pas clos et le catalogue global reste partiel. Aucun test n'a été exécuté.


## 11. Addendum P2.10 — raccordement des catalogues Méga existants (pack V1.13)

La vérification du dépôt a retrouvé `MEGA_EVOLUTION_OFFICIAL_FORMS_CATALOG.md` et `MEGA_STONES_AND_PRIMAL_ORBS_CATALOG.md`. Le pack §19 épingle les SHAs et relie leurs données à BA-GAME-11 : 93 entrées officielles/87 espèces, 97 lignes techniques, 92 gemmes, correspondances X/Y/Z et gemmes partagées, exceptions Rayquaza/Primo, 5 talents Z-A non confirmés, ligne Mistigrix femelle non distincte, profil Méga-Staross classique vs Z-A, et 45 icônes Z-A absentes.

**Correction du diagnostic :** les catalogues ne sont pas absents ; ils existent et contiennent déjà des mappings et statistiques. La validation individuelle des données Z-A, les talents manquants, le roster P3, les droits/assets et la compatibilité runtime restent ouverts. Aucun test n'a été exécuté.


## 12. Réconciliation du manifeste de sources BA-01/BA-06 — pack V1.14

Une relecture directe du contrat détaillé et de B4 §2.2 confirme que BA-01 avait déjà été corrigé : chaque participant admissible conserve son calcul individuel, les réservistes se partagent une enveloppe unique de 60 % fondée sur l'EXP du participant auteur du K.-O., les Pokémon K.-O. ne reçoivent pas l'EXP de ce K.-O. et les EV restent traités séparément. Les arrondis/reliquats, `s = 1`, l'admissibilité niveau 100 et les K.-O. sans auteur identifiable ou simultanés restent des propositions/arbitrages propriétaire.

Le contrôle des SHA a détecté un seul manifeste obsolète dans le pack : l'empreinte du contrat Battle Authority. Le pack V1.14 épingle maintenant le blob courant `53554272f03110c7a9bc5fb9406f7a4f52dee8eb`. Les huit documents fonctionnels B1–B8 listés dans le manifeste ont été relus par empreinte ; leurs SHA restent inchangés. Cette correction améliore la reproductibilité et ne modifie aucune règle de jeu.

**Statut :** BA-01 réconcilié documentairement ; BA-06 demeure partiel pour les lacunes décrites dans le catalogue CR-10. P2.10 reste ouverte. Aucun test, POC, développement ou validation pratique n'a été effectué.


## 13. Addendum P2.10 — frontière d'information IA B5 (pack V1.15)

Le pack V1.15 et `B5_AI_INFORMATION_ACCESS_MATRIX.md` détaillent la frontière d'observation : données propres à l'IA, état public/révélé, attaques/talents/objets révélés, stats cachées, réserves non vues, inventaire privé, commandes non résolues, RNG et scouting non autorisé. Douze fixtures sont reliées à BA-GAME-08.

**Résultat documentaire :** le cas conservateur est explicite — informations courantes, révélées ou explicitement autorisées seulement ; pas de connaissance complète préalable ni de scouting implicite. **Réserves non closes :** arbitrages P1-11-A/B, durée de rétention des révélations, poids tactiques et calibration. L'allowlist et l'isolation de commande non résolue sont des garanties d'architecture proposées, non des décisions propriétaires. Aucun test ou benchmark n'a été exécuté.


## 13. Addendum P2.10 — décision tactique B5 (pack V1.16)

La matrice `B5_AI_TACTICAL_DECISION_MATRIX.md` documente le pipeline de sélection et 14 fixtures supplémentaires raccordées à BA-GAME-13. Le filtre de légalité précède le scoring ; le moteur revalide toujours la commande. Les familles couvertes incluent attaques, statuts, boosts, soins, changements, objets, doubles, Méga, profils sauvages, départage RNG et équité.

**Réserves non closes :** pondérations et seuils, probabilités de changement, politique d'objets, sélection tactique des Pokémon sauvages, horizon d'anticipation, profils concrets, scouting et rétention des révélations. La cible Run & Bun est un objectif de validation future, pas une performance démontrée. Aucun test/benchmark/POC n'a été exécuté.


## 14. Addendum P2.10 — extension des fixtures protocolaires BA-02 à BA-05/CR-06 (pack V1.17)

La revue du contrat détaillé et du corpus CR-10 a montré que les clauses BA-02 à BA-05 existaient, mais que plusieurs interleavings critiques méritaient des fixtures distinctes : les deux gagnants possibles de la course expiration/finalisation, les points d'effet fencing, le crash avant publication, l'accusé consommateur perdu après application durable, la reprise de séquence après reconnexion et le commit d'un résultat scellé après expiration du bail d'exécution.

Le pack V1.17 ajoute ces cas au §23. Le catalogue CR-10 ajoute BA-CR02-02/03, BA-CR01-03, BA-CR08-02/03, BA-CR04-03 et BA-CR06-02. Les attentes restent alignées sur les clauses existantes du contrat (§§3, 5, 6.3, 11 et 12.1) ; aucune règle métier nouvelle, technologie ou politique de délai n'est introduite.

**Statut :** couverture documentaire des races et reprises renforcée ; BA-06 demeure partiel, P2.10 reste ouverte. Les preuves physiques de concurrence, fencing, stockage, outbox/inbox et transaction sont P5-only. Aucun test, POC, implémentation ou validation pratique n'a été effectué.


## 14. B1–B8 cross-domain integration — V1.18 — 21 December 2026

**Finding addressed:** the existing fixtures covered many individual domains and protocol cases, but their end-to-end hand-offs were not collected in one ownership matrix.

**Documentary remediation:** published `BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md`; added eight cross-domain fixtures to pack V1.18 §24; linked them through catalogue BA-GAME-14; and added the Authority ownership boundary to the detailed contract §25.

**Remaining limitations:** B2 full turn scheduler/event ordering, B4 owner-dependent Multi Exp cases, B5 scouting and tactical calibration, B7/B8 final roster/assets/runtime, and scenario/Pokédex content remain open. The matrix does not resolve these issues or create missing content.

**Status:** traceability improvement only. BA-06 remains partial; P2.10 remains open. No tests, POC, benchmark, integration or practical validation executed.


## 15. Audit de traçabilité protocolaire — 21 décembre 2026

Le document [BATTLE_AUTHORITY_PROTOCOL_TRACEABILITY_AUDIT.md](BATTLE_AUTHORITY_PROTOCOL_TRACEABILITY_AUDIT.md) a comparé les clauses du contrat détaillé §§5–6, 11–13 aux fixtures V1.17/V1.18 et au catalogue CR-10.

**Déjà spécifié et couvert sans duplication :** identifiant/hash de commande, séquence participant et reconnexion, fencing aux frontières d'effet, crash publisher avant envoi, rejeu après accusé perdu, course expiration/finalisation et commit terminal après expiration du bail.

**Lacunes documentaires précises :**
1. atomicité de la réservation initiale d'un même `command_id sous soumissions simultanées ;
2. atomicité ou garantie idempotente entre effet métier consommateur et avancement inbox ;
3. réaction à un trou de séquence ou à un événement hors ordre (attente, replay/snapshot, réparation et événement poison).

**Décision encore ouverte :** rétention post-combat du registre de déduplication des commandes. La durée ne doit pas être inventée avant arbitrage opérationnel.

Les trois lacunes ont des critères de fermeture et des fixtures candidates décrits dans l'audit ; elles ne sont pas déclarées corrigées ni ajoutées au pack tant que le protocole n'est pas approuvé. Les garanties physiques restent P5-only.

**Statut :** amélioration de traçabilité uniquement ; BA-06 reste partiel, P2.10 reste ouverte. Aucun code, test, POC, benchmark ou validation pratique n'a été effectué.


## 16. Proposition d'addendum protocolaire — 21 décembre 2026

Le contrat détaillé Battle Authority §26 consigne des formulations candidates pour les trois lacunes isolées dans l'audit de traçabilité :
1. réservation atomique de première utilisation de `battle_id + command_id` (portée candidate à confirmer) ;
2. transaction commune effet métier + inbox/cursor, ou idempotence/réconciliation durable si l'effet est externe ;
3. curseur d'événements contigu, attente des séquences manquantes, rejeu ou snapshot autoritaire de réparation, quarantaine des événements poison.

**Gouvernance :** §26 est explicitement non approuvé. Il s'agit d'une proposition documentaire, pas d'une décision propriétaire ni d'une garantie implémentée. Aucun nouveau fixture n'a été ajouté avant arbitrage. La durée de rétention post-combat demeure ouverte.

**Statut :** P2.10 reste ouverte ; BA-06 reste partiel. Aucun code, test, POC, benchmark ou validation pratique n'a été réalisé.

## 17. Actualisation des références CR-10 et confirmation BA-01 — 21 décembre 2026

Une nouvelle lecture des sources courantes confirme que BA-01 n'est pas une lacune active : le contrat §8 reprend les invariants B4 §2.2 (EXP individuelle complète pour les participants admissibles, enveloppe de réserve unique de 60 % calculée sur l'EXP du participant auteur du K.-O., aucun gain pour le Pokémon K.-O. sur ce K.-O., EV séparés). Les propositions B4 d'arrondi/reliquat, `s = 1`, admissibilité niveau 100 et K.-O. sans auteur identifiable/simultanés restent conditionnelles et ne sont pas promues en règles.

**Correction de traçabilité effectuée :**
- Le contrat détaillé référençait encore le pack V1.12 en §14, V1.10 en §16 et V1.10 dans la table CR-10 §17, alors que le pack courant est V1.18. Ces trois références de statut ont été actualisées à V1.18.
- Le manifeste du pack V1.18 référençait un ancien blob du contrat. La ligne source §2 est maintenant épinglée sur le blob courant du contrat après correction.
- Le pack conserve le SHA B4 courant `cbf189e05fca095cbce7ca4c7dbe570b1b4f7e8c`.

**Limites inchangées :** BA-06 reste partiel. Les trois lacunes protocolaires GAP-01 à GAP-03 du rapport `BATTLE_AUTHORITY_PROTOCOL_TRACEABILITY_AUDIT.md` ont des propositions de fermeture non approuvées ; aucun fixture candidat n'a été ajouté avant arbitrage. La rétention post-combat reste ouverte. Les validations pratiques restent interdites sans GO distinct.

Aucun changement de règle B4, aucun test, POC, code ou validation pratique n'a été réalisé.

