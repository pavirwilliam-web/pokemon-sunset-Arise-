# Revue croisée documentaire P2.10 — Battle Authority

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Responsable :** P2 / ChatGPT  
**Statut :** revue documentaire partielle publiée ; non validée pratiquement ; P2.10 reste ouverte.  
**Périmètre :** cohérence du contrat Battle Authority avec B1/B4, le contrat interservices, le modèle d'autorité/résultat, la persistance, les frontières de domaines, la revue Showdown et le catalogue CR-10.

## 1. Sources relues

| Document | Rôle |
|---|---|
| `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` | Contrat détaillé de l'autorité logique, des commandes, de la reprise, du RNG et du commit. |
| `BATTLE_AUTHORITY_REVIEW_REMEDIATION_LOG.md` | Suivi des réserves BA-01 à BA-08. |
| `BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md` | Cas CR-10 et règles de sortie BA-06. |
| `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` | Fixtures numériques B1/B4 source-dérivées. |
| `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` | Frontières d'orchestration, du simulateur et du domaine Profil. |
| `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md` | Recommandation de modèle d'autorité et commit du résultat. |
| `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§6–8, 15–17 | Frontières transactionnelles, idempotence, rétention et persistance temporaire du match/résultat. |
| `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §7 | Autorité du combat et propriété des mutations. |\n| `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` §§4–6, 14 | Enveloppe, états de commande, anti-rejeu et questions de sécurité interservices. |\n| `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§6–8, 16–17 | Frontières transactionnelles, idempotence, rétention et outbox/inbox récupérable. |
| `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` §§4–6, 14 | Enveloppe, états de commande, anti-rejeu et questions de sécurité interservices. |
| `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§6–8, 16–17 | Frontières transactionnelles, idempotence, rétention et outbox/inbox récupérable. |
| `SHOWDOWN_CONTRACT_CROSS_REVIEW.md` | Revue initiale Showdown/interservices, antérieure au contrat détaillé. |
| B1 `GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md` | Règles approuvées des formats et niveaux adaptatifs. |
| B4 `GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` | EXP, Multi Exp, EV et propositions d'arrondi. |

## 2. Résultat exécutif

Aucune contradiction fondamentale n'a été trouvée entre le contrat détaillé Battle Authority, le contrat interservices, le modèle de persistance du résultat et la matrice de responsabilités sur leurs invariants principaux :

- une autorité logique unique par `battle_id` ;
- client limité aux intentions ;
- simulateur séparé de la mutation du profil ;
- résultat validé et commité au plus une fois ;
- snapshots/journaux de combat distincts de la sauvegarde de campagne ;
- outbox/événements rejouables sans double effet ;
- fencing contrôlé au point d'effet ;
- versions et observations privées explicitement séparées.

La revue a néanmoins identifié une contradiction documentaire précise sur BA-07 : DEC-40 et le contrat Battle Authority indiquaient encore qu'un arbitrage propriétaire était requis alors que B1 portait déjà le statut « approuvé par l'utilisateur le 20 décembre 2026 » et réaffirmait la formule en §9. Cette mention obsolète a été corrigée dans DEC-40, le contrat et le journal de réconciliation. BA-07 est désormais résolu au niveau documentaire.

Le pack de fixtures V1 documente les frontières de niveau B1 N=97–100 et les exemples numériques/participation B4. BA-06 est donc partiellement avancé, mais pas clos.

## 3. Matrice de cohérence

| Sujet | Invariant de référence | Documents alignés | Réserve restante |
|---|---|---|---|
| Autorité de session | Un seul propriétaire logique de l'état par `battle_id` ; aucun double ordonnancement | Contrat détaillé §§1–3 ; interservices §§12–14 ; modèle §3 ; frontières §7 | Modèle serveur autoritaire reste une recommandation à faire approuver ; emplacement physique et mécanisme de leadership ouverts. |
| Admission | Profils, équipes, règles et versions gelés avant combat | Contrat détaillé §4 ; interservices §§3, 6 ; modèle §4 | Schéma API et identité physique non choisis. |
| Commandes et séquences | Idempotence, hash canonique, séquence monotone et fenêtre valide | Contrat détaillé §5 ; interservices §14 | Registre durable et comportement réel à démontrer en P5. |
| Reprise / journal | Snapshot, journal, état RNG, fencing et récupération prouvée | Contrat détaillé §6 ; persistance §§15–16 | Sérialisation du simulateur, transaction et reprise non prouvées. |
| RNG | Seed serveur, état versionné et restauration exacte | Contrat détaillé §7 ; modèle §4.2 | Capacité du simulateur candidat non vérifiée. |
| Règles de jeu | B1–B8 et décisions approuvées ; aucun comportement standard importé implicitement | Contrat détaillé §8 ; matrice Showdown ; B1/B4 | Fixtures complètes B1–B8 manquantes ; B7 contenu dépendant du propriétaire. |
| EXP / Multi Exp | Participants, réservistes, EV et enveloppe unique 60 % selon B4 | Contrat détaillé §8 ; B4 §2.2 ; catalogue BA-GAME-05/06/07 | Arrondis/reliquat, s=1, admissibilité niveau 100 et K.-O. sans auteur restent propositions/arbitrages P1.10. |
| Observations / IA | Vues distinctes par participant et IA ; liste d'autorisation | Contrat détaillé §9 ; menace BAT ; interservices §14 | Allow-list de champs précise à extraire de B5 et tests de non-divulgation futurs. |
| Versions | Versions du simulateur, adaptateur, ruleset et données épinglées | Contrat détaillé §10 ; interservices §14 | Politique de compatibilité et versions conservées non sélectionnées. |
| Résultat / attestation | Résultat versionné, origine autorisée, fencing et commit idempotent | Contrat détaillé §12 ; modèle §§4–5 ; persistance §15 | Mécanisme de signature/credentials et transaction physique ouverts. |
| Événements | Journal/outbox durable, IDs stables, livraison rejouable et consommateurs dédupliqués | Contrat détaillé §§6, 11 ; interservices §14 | Broker, curseurs, transaction outbox/inbox et rétention à sélectionner. |

## 4. Réconciliation BA-07 — niveaux des Primas

B1 porte explicitement le statut « approuvé par l'utilisateur le 20 décembre 2026 ». Ses §§5.1, 5.3 et 9 fixent :
- cinq premiers Pokémon du champion : `min(100, N + 2)` ;
- sixième Pokémon : `min(100, N + 3)` ;
- `N` est le niveau le plus élevé de l'équipe du joueur au début du combat ;
- le calcul est effectué à l'admission et n'est pas une normalisation générale des rencontres.

La mention d'arbitrage ouverte était donc périmée. DEC-40, le contrat Battle Authority, le journal de réconciliation et le catalogue CR-10 sont alignés sur B1. Les fixtures `BA-FX-B1-PRIMA-097` à `BA-FX-B1-PRIMA-100` rendent les limites du plafond reproductibles sur papier.

**Verdict BA-07 :** résolu documentairement ; conformité pratique future non démontrée.

## 5. Réserve B4 — distinction entre règle et proposition

Les principes suivants sont présents dans B4 §2.2 :
- un participant admissible reçoit 100 % de son EXP individuelle normale avec Multi Exp actif, même s'il a été remplacé ;
- les Pokémon jamais envoyés sur le terrain se partagent une enveloppe unique de 60 % de l'EXP du participant ayant porté le K.-O. ;
- un réserviste ne reçoit pas d'EV ;
- les six participants ne créent aucune enveloppe de réserve.

En revanche, B4 §§2.2.1–2.2.2 qualifie explicitement de propositions à valider :
- `floor(0.60 × X)`, division entière et perte du reliquat ;
- `s = 1` pour chaque participant quand Multi Exp est actif ;
- exclusion des Pokémon niveau 100 du dénominateur des réservistes ;
- traitement des K.-O. résiduels, environnementaux, auto-K.-O. et simultanés.

Le contrat Battle Authority ne doit pas verrouiller ces quatre points. Les fixtures conditionnelles du pack V1 sont uniquement des vecteurs de discussion/conformité si le propriétaire approuve la proposition.

## 6. État réel de CR-10 / BA-06

Le pack de fixtures a progressé jusqu'à V1.10 ; les sections 10–16 ajoutent des fixtures protocolaires CR-01 à CR-10 et des cas B1–B8 représentatifs. Les fixtures source-dérivées et protocolaires sont des attentes documentaires, non des tests exécutés.

**Couverture déjà documentée :**
- B1 : niveaux Primas N=97–100, combat simple/double, sélection Prima 3v3 et restrictions/trigger Dominant ; le boost statique et l'entrée de l'allié restent dépendants du contenu ou d'un choix technique.
- B2 : déclencheurs distincts herbes/visibles/dresseurs/Dominants, échec et interdiction de capture, absence de Ball, égalité/K.-O. simultané, restrictions boss/gardiens, retour et persistance ; la séquence tactique complète reste à spécifier.
- B3 : familles PV/PP/rappel/statut/confusion/boost/fuite, valeurs exactes additionnelles, cibles de réserve, ordre objet-avant-attaques, plafonds sans effet et exclusions ; disponibilité finale des objets reste séparée.
- B4 : exemples explicites de réserve 1 000 EXP, vecteurs 4 339 EXP, participation après remplacement, Pokémon K.-O., six participants, réservistes sans EV et Multi Exp désactivé ; propositions d'arrondi clairement conditionnelles.
- B5 : frontière d'observation du profil IA par défaut ; scouting avancé reste bloqué en attente de décision propriétaire.
- B6 : vecteurs de capture en combat sans capture critique et exemples numériques de capture directe.
- B7/B8 : Rayquaza et Draco-Ascension, limite de Méga-Évolution, Primo-Kyogre/Groudon, coexistence Méga/Primo, Floette Éternelle, Floette ordinaire, Zygarde Forme Parfaite et variantes X/Y.
- CR-01/02/03/04/05/06/07/08/09/10 : fixtures protocolaires synthétiques d'admission, fencing, reprise, RNG, idempotence, séquences, validation d'action, commit, versions, outbox, projections et course expiration/finalisation.

**Couverture encore à compléter :**
- B1 : compléter les formats/restrictions si de nouveaux cas source l'exigent ; les cas simples, doubles, Prima 3v3 et Dominant principaux ont déjà des fixtures représentatives.
- B2 : séquence tactique complète d'un tour, ordre précis des commandes, changements, résolution détaillée des K.-O. et calendrier des événements/animations ; ces éléments ne sont pas définis assez précisément dans B2 pour créer des attentes normatives sans décision supplémentaire.
- B3 : disponibilité finale des objets dans Sunset Arise, décisions d'amitié et couverture ligne par ligne de tout catalogue projet final ; les familles fonctionnelles et effets de référence sont maintenant mieux couverts.
- B5 : décision propriétaire sur scouting avancé, puis fixture si cette option est retenue ; profils tactiques et benchmark de force restent un travail distinct.
- B7/B8 : étendre les fixtures représentatives à la matrice exhaustive espèce/forme, gemmes, formes et cas spéciaux ; les assets et la disponibilité Pokédex restent séparés.
- Données de scénario, espèces régionales, équipes de dresseurs et Dominants spécifiques : toujours bloquées par les fichiers du propriétaire.

Les fixtures génériques CR-01 à CR-10 décrivent les états attendus, mais ne choisissent pas les schémas d'API, le format canonique, le digest réel, le mécanisme de fencing, le stockage, l'outbox/broker ou le simulateur. Les essais de concurrence, crash, RNG, sécurité, latence et charge sont P5/P9 et ne sont pas exécutés.

## 7. Statut des décisions techniques

La cohérence documentaire n'approuve pas automatiquement le modèle d'autorité ni son déploiement. Les éléments suivants restent des recommandations ou choix ouverts :
- approbation propriétaire du modèle serveur autoritaire pour chaque catégorie de combat ;
- emplacement physique du Battle Authority et rôle exact du backend de coordination ;
- simulateur final et capacités de sérialisation/RNG ;
- stockage, journal, snapshots, fencing, outbox/inbox et broker ;
- politique de déconnexion, abandon, égalité, délais et reconnexion ;
- récompenses et classement selon le type de match ;
- attestation, identité de service, clés, rotation et révocation ;
- seuils de latence, capacité, disponibilité, rétention et budget.

## 8. Conclusion et suite

La revue croisée documentaire a supprimé une réserve périmée BA-07 et a amélioré BA-06 avec un premier ensemble de fixtures reproductibles. Elle ne clôt pas P2.10.

Ordre de travail documentaire restant :
1. compléter les rosters B1 dépendants du contenu, les flux complets B2 et la couverture d'objets B3 ;
2. terminer les cas B5/B7/B8 qui peuvent être définis sans contenu régional, et conserver les décisions propriétaire ouvertes ;
3. vérifier chaque fixture contre les versions B1–B8 et maintenir le manifeste SHA ;
4. conserver les arbitrages B4 et les dépendances scénario/Pokédex comme blocages explicites ;
5. faire relire le tout par Lia numéro deux avant toute proposition de clôture P2.10.

**Non effectué :** code, API, service, intégration, POC, test, benchmark, fuzzing, déploiement ou validation pratique. Toute activité pratique requiert un GO spécifique distinct.


### Mise à jour V1.1 — 21 décembre 2026

Le pack de fixtures a été étendu avec des cas source-dérivés B2, B3 et B6 ; le catalogue CR-10 référence maintenant ces identifiants. Les résultats sont des attentes documentaires, pas des résultats de moteur. BA-06 reste ouvert pour la couverture B1/B2/B3 complète, B5/B7/B8, les cas génériques d'autorité et les dépendances propriétaire.


### Manifest source refresh — V1.1

La relecture a également comparé le manifeste initial CR-10 aux blobs actuels B1–B8. Des SHA historiques de B2, B4, B5 et B7 étaient périmés ; le manifeste §6 du catalogue CR-10 a été actualisé aux SHA courants. Le pack V1.1 épingle séparément les versions exactes de B1/B2/B3/B4/B6 utilisées pour ses fixtures. Cette mise à jour évite de prétendre que les fixtures reposent sur des sources plus anciennes que celles effectivement consultées.


### Mise à jour V1.2 — frontière d'observation B5

Une fixture source-dérivée `BA-FX-B5-OBSERVATION-DEFAULT-01` est maintenant publiée : le profil IA par défaut ne reçoit que l'état courant et les informations visibles/révélées ou explicitement autorisées par la rencontre. L'option de connaissance préalable de l'équipe complète reste bloquée par l'arbitrage propriétaire B5 §8.2. Le catalogue CR-10 référence ce cas. La qualité tactique, les pondérations et les benchmarks ne sont pas couverts.


### Mise à jour V1.3 — transformations B7/B8

Le pack CR-10 inclut maintenant des fixtures représentatives pour l'exception Méga de Rayquaza, la limite d'une Méga-Évolution par Dresseur, les déclenchements automatiques Primo-Kyogre/Primo-Groudon, leur coexistence avec une Méga-Évolution et des contrôles de compatibilité Floette Éternelle/Floette ordinaire, Zygarde Forme Parfaite et variantes X/Y. Le catalogue BA-GAME-11/12 référence ces fixtures. Elles ne valident ni le roster complet, ni les assets/animations, ni la disponibilité régionale des espèces.


### Mise à jour V1.4 — fixtures protocolaires génériques

Le pack et le catalogue relient maintenant des fixtures synthétiques aux familles CR-01/02/04/06/07/08/09/10 : admission inter-profils, fencing, reprise après accusé perdu, idempotence de commande, séquence participant, commit résultat, version épinglée, replay outbox, projection des informations et course expiration/finalisation. Les identifiants et digests sont symboliques et ne représentent ni secrets ni vraies empreintes. Ces fixtures structurent les attentes mais ne constituent pas des tests exécutés ; mécanismes physiques et preuves P5 restent ouverts.


### Mise à jour V1.5 — CR-03 et CR-05

Le pack et le catalogue comportent désormais des fixtures synthétiques pour la restauration RNG (CR-03) et le rejet d'une action hors fenêtre/illégale (CR-05). Les capacités RNG réelles du simulateur et les fixtures concrètes d'actions restent à démontrer/extraire ; aucun test n'a été exécuté.


### Mise à jour V1.6 — formats et Dominants B1

Les fixtures B1 couvrent maintenant les formats simple/double/Prima 3v3, les niveaux Primas près du plafond, les restrictions des Dominants et le déclenchement unique du boost à 50 % HP. Les équipes réelles, la liste de statistiques renforcées et le mode d'entrée de l'allié restent des dépendances de contenu ou d'arbitrage technique. Aucun test n'a été exécuté.


### Mise à jour V1.6 — 21 décembre 2026

La couverture documentaire a été élargie aux formats simples/doubles/Prima 3v3 et aux restrictions Dominant (pack §12), en plus des cas représentatifs B7/B8 (pack §9). Le catalogue CR-10 référence BA-GAME-01/02 et BA-GAME-11/12. Ces fixtures ne signifient pas que le tableau complet des formes ou les données de contenu sont validés. Les tâches documentaires prioritaires restantes sont désormais les flux complets B2, la couverture B3 élargie, l'extension exhaustive B7/B8 et les cas génériques qui exigent encore des précisions de contrat.


### Mise à jour V1.7 — compléments B2/B3

Le pack V1.7 étend B2 avec les frontières de priorité d'événement, fuite interdite, capture terminale, retour après victoire/défaite, sauvegarde manuelle bloquée, autosauvegarde stable et conservation des champs de campagne. B3 couvre maintenant des familles représentatives supplémentaires : restauration PV avec plafonnement, rappel valide/invalide, PP, remède de statut, hausse de statistique, protection d'équipe, objets de fuite et Cendre Sacrée exclue. Le catalogue CR-10 BA-GAME-03/04 référence ces IDs. Les séquences tactiques complètes et le stockage réel ne sont toujours pas spécifiés/testés ; aucune exécution n'a eu lieu.


### Mise à jour V1.8 — B8 états et timing des transformations

Le pack V1.8 ajoute des cas B8 pour l'événement post-Méga exactement une fois, l'absence de cet événement sur Primo-Résurgence, la conservation des statuts/états volatils, le non-rejeu des pièges d'entrée sur Méga-Évolution, l'ordre des pièges avant Primo, la différence de persistance après K.-O. (Méga réinitialisée, Primo conservée), le blocage de Méga sous Morphing/Imposteur, les changements de forme ordinaires sans consommation de Méga et la non-importation des règles de jauge Z-A. BA-GAME-12 référence ces cas. La matrice complète espèce/forme et la compatibilité du simulateur restent à vérifier ; aucune exécution n'a eu lieu.


### Mise à jour V1.7/V1.8 — B2/B3/B8

Le pack V1.7 élargit B2 et B3 ; le pack V1.8 ajoute des cas B8 sur le timing et la conservation d'état des transformations. Les cas sont raccordés au catalogue CR-10, mais les séquences tactiques complètes, la couverture exhaustive des objets/formes et la compatibilité runtime restent non prouvées. Aucun test exécuté.


### Mise à jour V1.9 — actualisation B4/B5 et chronologie EXP

Les SHA B4 et B5 ont été rafraîchis après des modifications de leurs sources par Lia numéro deux. B5 §8.2 confirme désormais explicitement que la connaissance préalable de l'équipe complète n'est possible que par un scouting approuvé et déclaré dans les données de rencontre ; la fixture d'observation par défaut reste valide. B4 clarifie la participation pour chaque K.-O., l'absence de gain rétroactif pour les entrants tardifs et l'usage de l'EXP du participant ayant porté le K.-O. comme base de réserve même s'il a été remplacé, tant qu'il n'est pas K.-O. Des fixtures V1.9 documentent ces cas et distinguent les propositions d'arrondi/s=1/chronologie des règles approuvées. Aucun arbitrage B4 n'est considéré approuvé par cette mise à jour ; aucun test n'a été exécuté.


### Mise à jour V1.10 — extension B2/B3

Les fixtures §16 du pack V1.10 renforcent la couverture B2 des déclencheurs de rencontre, captures échouées/interdites, égalité, boss/gardiens et persistance, ainsi que B3 des effets exacts PV/PP/rappels/statuts/boosts, cibles et exclusions. BA-06 reste ouvert : le séquencement tactique complet n'est pas spécifié, l'inventaire final du projet n'est pas arrêté et les matrices B7/B8 restent à étendre. Aucun test n'a été exécuté.


### Mise à jour V1.11 — interactions B7/B8

Le pack et le catalogue CR-10 ont été étendus aux préconditions/refus Méga, à l'ordre de résolution, à la préservation des données individuelles, à la protection des objets, aux statuts/états, à l'ordre des météos extrêmes, à l'isolation de l'événement post-Méga, aux changements de forme ordinaires, au cumul, à Relais et aux attaques en deux tours. La matrice B8 reste représentative et ne contient pas la table complète des 93 entrées de référence Méga. L'inventaire exhaustif, la disponibilité Pokédex, les droits d'assets et la compatibilité runtime restent ouverts. Aucun test n'a été exécuté.


### Mise à jour V1.12 — correction de traçabilité B4

Un contrôle automatique des IDs du catalogue contre le pack a détecté cinq références B4 présentes dans BA-GAME-05/07 mais absentes du corps du pack. §18 V1.12 les définit maintenant : entrée tardive, auteur du K.-O. remplacé, vecteur Gen V Multi Exp désactivé, vecteur `s=1` conditionnel et séquence multi-K.-O./montée de niveau. La correspondance catalogue → pack est rétablie pour ces cinq IDs. L'approbation propriétaire des propositions B4 reste ouverte ; aucun test n'a été exécuté.


### Mise à jour V1.13 — raccordement des catalogues Méga existants

Une relecture du dépôt a retrouvé les fichiers `MEGA_EVOLUTION_OFFICIAL_FORMS_CATALOG.md` et `MEGA_STONES_AND_PRIMAL_ORBS_CATALOG.md`, qui avaient été omis dans l'analyse précédente. Le pack §19 les épingle par SHA et ajoute des fixtures sur les comptes 93/87/97, la ligne technique Mistigrix femelle, les cinq talents Z-A non confirmés, les deux profils Méga-Staross, les 92 Méga-Gemmes, les mappings X/Y/Z et gemmes partagées, les exceptions Rayquaza/Primo, la séparation catalogue/roster et les 45 icônes Z-A manquantes. Le diagnostic est corrigé : les catalogues existent ; leur validation et les dépendances de contenu/asset restent ouvertes. Aucun test n'a été exécuté.


### Mise à jour V1.15 — matrice d'accès aux informations B5

Le document `B5_AI_INFORMATION_ACCESS_MATRIX.md` formalise une allowlist documentaire entre données propres à la rencontre IA, état public/révélé, faits révélés, données privées du joueur, commandes non résolues, RNG et scouting. Le pack §21 ajoute 12 fixtures raccordées à BA-GAME-08. La frontière par défaut B5 est clarifiée sans trancher P1-11-A/B : connaissance complète préalable et étendue du scouting restent des arbitrages propriétaires. La durée de conservation des révélations est également ouverte. Aucun test, benchmark ou calibration n'a été exécuté.


### Mise à jour V1.16 — décision tactique B5

La matrice `B5_AI_TACTICAL_DECISION_MATRIX.md` formalise le pipeline observation → candidats → filtre de légalité → évaluation → contraintes de profil/rencontre → départage RNG → commande → revalidation moteur. Quatorze fixtures sont raccordées à BA-GAME-13 et au pack §22. Elles couvrent attaques, statut, renforcement, soin, changement, objets, doubles, Méga, profils sauvages, égalités et absence de bonus cachés. Aucun poids, seuil ou profil numérique n'est inventé. La cible Run & Bun reste non validée ; aucun test ni benchmark n'a été exécuté.


## V1.18 — B1–B8 cross-domain integration review — 21 December 2026

The new `BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md` maps functional ownership and Authority enforcement across admission, commands, items, AI, capture, switches, Mega/Primal/forms, KO rewards and terminal persistence. Eight cross-domain fixtures are linked as BA-GAME-14 and fixture pack §24.

**Review result:** no new gameplay rule or owner arbitration was introduced. The matrix makes hand-offs explicit and preserves unresolved areas rather than guessing: B2 scheduler/event ordering, B4 conditional Multi Exp arithmetic, B5 scouting/calibration, B7/B8 roster/assets/runtime, and scenario/Pokédex inputs. P2.10 remains open and BA-06 partial. No executable tests, POC, benchmark, simulator integration or practical validation were performed.


### Mise à jour V1.2 — audit de traçabilité protocolaire — 21 décembre 2026

Le document [BATTLE_AUTHORITY_PROTOCOL_TRACEABILITY_AUDIT.md](BATTLE_AUTHORITY_PROTOCOL_TRACEABILITY_AUDIT.md) compare les clauses du contrat aux fixtures et au catalogue CR-10, ainsi qu'aux contrats interservices et de persistance, sans répéter les cas V1.17/V1.18 déjà présents.

**Constat :** le protocole est cohérent sur les grandes garanties (idempotence, séquences, fencing, outbox/rejeu et commit terminal), mais trois frontières nécessitent une formulation plus précise avant clôture :
- réservation atomique d'un `command_id` lors de deux premières soumissions simultanées ;
- atomicité entre l'effet métier du consommateur et son registre inbox/déduplication ;
- détection et récupération explicites d'un trou ou d'un événement hors ordre.

La rétention post-combat de la déduplication des commandes reste une décision opérationnelle ouverte, pas une contradiction. Le §26 du contrat détaillé consigne désormais des formulations candidates pour ces trois frontières, toutes explicitement non approuvées. Aucun nouveau comportement n'est réputé accepté et aucune fixture n'a été ajoutée avant arbitrage.

**Statut :** BA-06 reste partiel ; P2.10 reste ouverte. Aucun test, POC, benchmark, intégration ou validation pratique n'a été exécuté.


### Mise à jour V1.3 — proposition d'addendum protocolaire — 21 décembre 2026

Le §26 de `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` propose des règles précises pour (1) la réservation atomique de première utilisation d'un identifiant de commande, (2) l'effet métier et l'avancement inbox/cursor, et (3) les trous de séquence, snapshots de réparation et événements poison.

**Statut de gouvernance :** ces formulations sont explicitement des propositions en attente d'approbation du propriétaire ; elles ne modifient pas le baseline approuvé. Aucun nouveau fixture n'a été ajouté. La rétention post-combat reste sans durée choisie. P2.10 reste ouverte et BA-06 partiel ; aucune validation pratique.
