# Contrat technique détaillé — Battle Authority

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Statut :** spécification documentaire détaillée proposée ; non approuvée définitivement, non implémentée et non testée.  
**Portée :** combats en ligne Web/Android ; frontière entre admission/orchestration, autorité de combat, simulateur/adaptateur et domaine de profil/résultat.  
**Références :** `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md`, `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md`, `SHOWDOWN_CONTRACT_CROSS_REVIEW.md`, `SHOWDOWN_B1_B8_COMPATIBILITY_MATRIX.md`, `NAKAMA_VALIDATION_MATRIX.md`, `TECHNICAL_REQUIREMENTS_MATRIX.md`.

> Ce contrat ferme les exigences logiques CR-01 à CR-10. Il ne choisit pas à la place du propriétaire le fournisseur, l'hébergement, le transport, le simulateur final, les délais de jeu ou les politiques de récompenses. Les structures ci-dessous sont des contrats conceptuels normatifs, pas encore des schémas API ou JSON définitifs.

## 1. Invariants non négociables

1. **Une autorité logique par combat.** Pour un `battle_id`, un seul Battle Authority accepte l'ordre des commandes, détient l'état tactique courant, l'état RNG faisant autorité et décide de l'issue.
2. **Le client exprime une intention.** Il ne transmet jamais de PV, dégâts, vitesse, résultat aléatoire, vainqueur, récompense ou état tactique comme vérité.
3. **Admission gelée.** Les participants, profils, équipes, format, règles et données de départ sont contrôlés côté serveur puis figés pour la session.
4. **Ordre monotone.** Toute commande acceptée et tout événement publié sont rattachés à une séquence autoritaire ; une commande ancienne ou concurrente ne peut pas réécrire le passé.
5. **Reprise sans invention.** Après panne, le système restaure un état prouvé ou arrête la session selon une issue explicitement définie. Il ne reconstruit jamais le combat depuis un état client.
6. **Idempotence de bout en bout.** Une répétition ne produit ni seconde action, ni second résultat, ni seconde récompense.
7. **Versionnement strict.** Une session conserve les versions exactes de contrat, simulateur, adaptateur, ruleset et données ; aucun remplacement silencieux en cours de combat.
8. **Confidentialité des observations.** L'état complet n'est jamais diffusé tel quel à un participant ou à une IA qui n'a pas le droit de le connaître.
9. **Séparation simulation/progression.** Le simulateur résout le combat ; le domaine de profil vérifie et applique les conséquences persistantes.
10. **Échec fermé.** Toute incohérence d'autorité, de version, de séquence, de reprise ou de résultat bloque l'effet durable au lieu de produire un résultat approximatif.

## 2. Responsabilités et propriété

| Domaine | Responsable logique | Autorité permise | Interdiction |
|---|---|---|---|
| Authentification | Backend d'identité (Nakama candidat) | Authentifier compte et session | Déduire l'identité d'un identifiant client |
| Admission | Orchestration + domaine profil | Vérifier propriété, disponibilité, équipe, format et restrictions ; créer le snapshot d'entrée | Laisser le client choisir l'équipe réellement admise après gel |
| Session sociale/matchmaking | Orchestration | Associer participants et relayer présence/état | Détenir un second état tactique |
| État de combat | Battle Authority unique | Séquencer, valider, résoudre, stocker et finaliser | Accepter une autorité concurrente |
| Simulation | Simulateur derrière l'adaptateur | Calculer les transitions de combat à partir d'entrées validées | Écrire profils, inventaires, monnaies ou classement |
| Adaptation métier | Battle Engine Adapter / règles Sunset Arise | Traduire et valider règles/formats/événements ; filtrer les options interdites | Accepter silencieusement un comportement standard incompatible |
| Résultat/progression | Domaine de profil et service de résultat | Vérifier l'attestation, calculer et appliquer les conséquences au plus une fois | Accepter un résultat fourni par le client |
| Présentation | Client Web/Android | Afficher les observations autorisées et envoyer des intentions | Arbitrer ou persister le résultat |

**Modèle physique non arrêté :** la recommandation actuelle place logiquement le Battle Authority dans un service dédié, et dans un service Node.js séparé si Showdown est finalement retenu. Nakama peut rester plan de contrôle/admission/relais, mais ne doit pas devenir un second maître de match. L'emplacement réel et le mécanisme de coordination doivent être décidés et prouvés avant implémentation.

## 3. Cycle de vie du combat

États logiques proposés :

- `CREATED` : identifiant créé, aucun participant définitivement admis.
- `ADMITTING` : authentification, profils, équipes et règles vérifiés.
- `READY` : snapshot d'entrée gelé, participants et versions attachés.
- `INITIALIZING` : état du simulateur et RNG initialisés ; non encore ouvert aux choix.
- `ACTIVE` : commandes de combat acceptées selon les fenêtres de décision.
- `RESOLVING` : une fenêtre/tour est scellée et résolue une seule fois.
- `RESULT_PENDING` : issue tactique terminale produite ; commit profil non confirmé.
- `COMMITTED` : résultat et conséquences durables confirmés.
- `ABORTED` : session interrompue sans résultat récompensable, selon politique autorisée.
- `EXPIRED` : session arrivée à expiration ; aucun nouveau choix accepté.

Transitions autorisées (résumé) :
- `CREATED → ADMITTING → READY → INITIALIZING → ACTIVE`
- `ACTIVE → RESOLVING → ACTIVE` pour chaque fenêtre non terminale.
- `RESOLVING → RESULT_PENDING → COMMITTED` pour une fin normale ou arbitrée.
- `CREATED/ADMITTING/READY/INITIALIZING/ACTIVE/RESOLVING → ABORTED` uniquement via une cause et une politique explicites.
- Tout état non terminal peut devenir `EXPIRED` seulement si la politique de durée/abandon l'autorise.
- `COMMITTED`, `ABORTED` et `EXPIRED` sont terminaux. Aucun retour à `ACTIVE`.

Chaque transition est persistée avec `battle_id`, ancien/nouvel état, séquence, cause, horodatage serveur et identifiant d'opération. Un résultat tardif ne peut pas rouvrir un combat terminal.

**À arbitrer :** durée des états, délais par format, gestion des égalités, abandon, déconnexion, reconnexion et sort des sessions irrécupérables.

## 4. Snapshot d'admission et contexte immuable

Avant `READY`, le backend constitue un snapshot signé ou authentifié côté service contenant au minimum :

- `battle_id`, `participant_id`, références internes de comptes/profils et rôles ;
- équipe admise et données nécessaires à la simulation, sans accès libre ultérieur aux sauvegardes ;
- format, règles particulières de rencontre et restrictions ;
- identifiants et empreintes des données Pokémon, objets, capacités et espèces utilisées ;
- versions de contrat, simulateur, adaptateur, ruleset Sunset Arise et bundle de données ;
- politique de match (amical, classé, campagne/récompensé) et politique de fin associée.

Le snapshot est immuable après initialisation. Une correction d'équipe ou de format impose une nouvelle admission/session, pas une mutation discrète de la session active. Les références de profil sont internes et ne sont pas considérées fiables lorsqu'elles proviennent directement du client.

## 5. Contrat conceptuel des commandes

Chaque intention doit porter les éléments suivants :

| Champ | Règle |
|---|---|
| `contract_version` | Version exacte du contrat accepté |
| `battle_id` | Combat cible |
| `participant_id` | Identité temporaire attribuée à l'admission |
| `command_id` | Identifiant unique stable généré par le client ou le service émetteur |
| `client_command_seq` | Compteur monotone par participant, utile à la détection de rejeu |
| `expected_battle_seq` | Séquence serveur connue par le client ; indication de fraîcheur, jamais autorité |
| `decision_window_id` | Tour/fenêtre de choix auquel l'intention appartient |
| `payload` | Type d'intention et paramètres autorisés uniquement |
| `payload_hash` | Empreinte calculée côté serveur sur le contenu canonique reçu |
| `correlation_id` | Diagnostic ; ne confère aucun droit |

Règles de traitement :
1. Authentifier l'appel et vérifier l'appartenance du participant à la session.
2. Chercher `command_id` dans le registre de déduplication avant toute résolution.
3. Si l'identifiant existe avec le même hash, retourner le statut/résultat déjà enregistré.
4. Si l'identifiant existe avec un hash différent, rejeter comme conflit d'idempotence et journaliser l'incident.
5. Vérifier état du combat, fenêtre, séquence, délai, taille et schéma.
6. Valider la légalité métier de l'intention selon le snapshot et le ruleset épinglé.
7. Enregistrer durablement l'acceptation et son ordre avant de l'exposer comme acceptée.
8. Une intention rejetée ne modifie ni l'état tactique, ni le RNG, ni l'inventaire.

Une répétition avec un nouvel identifiant mais une ancienne séquence ne devient pas une nouvelle action. La déduplication doit être conservée au moins pendant toute la durée de vie du combat et de ses reprises ; la durée de rétention post-combat est à définir avec la politique d'audit.

## 6. Résolution, journal et reprise (CR-01 / CR-02)

### 6.1 Unité atomique logique

La résolution d'une fenêtre de décision doit associer, comme une seule progression logique :
- commandes validées et ordre final ;
- état antérieur et séquence d'origine ;
- état RNG antérieur ;
- version exacte du simulateur/adaptateur/ruleset ;
- événements produits ;
- nouvel état tactique et nouvel état RNG ;
- nouvelle séquence ;
- résultat terminal éventuel.

L'état et le journal doivent être rendus durables selon une stratégie offrant une récupération non ambiguë. Le contrat exige une atomicité logique ; le choix technique (transaction, journal append-only, snapshot + journal, stockage dédié ou combinaison) reste ouvert. Il est interdit d'annoncer une commande résolue avant que les éléments nécessaires à sa reprise soient durables.

### 6.2 Snapshot et journal

Le format de snapshot doit être versionné et inclure l'état tactique sérialisé, la séquence, le contexte de versions, l'état RNG et les références de commandes déjà consommées. Le journal doit permettre de savoir quelles commandes ont été reçues, validées, résolues, rejetées ou déjà commitées.

La fréquence des snapshots peut être périodique ou déclenchée par événements ; elle doit être définie par mesure et non supposée ici. Le journal reste la source de récupération entre snapshots. Une migration d'état ne peut être utilisée qu'avec une procédure explicite, versionnée et testée ; sinon, l'ancienne version compatible doit être relancée ou le match déclaré irrécupérable.

### 6.3 Reprise après panne

Au redémarrage :
1. acquérir l'autorité de la session avec un mécanisme de fencing (époque/jeton de propriétaire monotone ou équivalent) ;
2. empêcher l'ancien processus ou propriétaire expiré de publier ou commiter ;
3. charger le dernier snapshot compatible ;
4. rejouer uniquement les opérations dont le journal prouve qu'elles n'ont pas déjà été appliquées ;
5. vérifier séquence, empreintes, versions et état RNG ;
6. reprendre ou basculer vers `ABORTED` selon une politique approuvée.

Si la restauration ne peut être prouvée, ne pas recalculer à partir du client, ne pas tirer un nouvel aléatoire et ne pas octroyer de récompense. Le traitement d'un combat interrompu doit être défini par format avant lancement.

## 7. RNG et reproductibilité (CR-03)

- La source de seed est générée côté serveur avec une source aléatoire cryptographiquement sûre ; le client ne choisit ni ne propose la seed faisant autorité.
- La seed initiale, l'algorithme/version RNG et l'état courant nécessaire à la reprise sont associés au snapshot de session et protégés comme données internes.
- Chaque consommation aléatoire intervient dans l'ordre de résolution autoritaire et est incluse dans la progression journalisée.
- Une commande déjà résolue ne peut pas consommer une seconde valeur aléatoire lors d'une répétition ou d'un redémarrage.
- La reprise restaure l'état RNG exact ; elle ne réinitialise pas la seed.
- Les traces de diagnostic ne révèlent pas la seed ou les prochains résultats pendant un match. Les données d'audit sont accessibles seulement aux services autorisés selon une politique à définir.

**Condition préalable spécifique au simulateur :** prouver que le RNG réellement utilisé par le simulateur peut être contrôlé, identifié, sérialisé et restauré sans biais ni double consommation. Si cette propriété n'est pas démontrée pour la version retenue, la reprise déterministe n'est pas considérée acquise ; l'architecture doit prévoir une alternative ou interrompre proprement les matchs concernés.

## 8. Validation serveur et règles Sunset Arise (CR-05)

Le client soumet des intentions ; le Battle Authority et l'adaptateur vérifient au minimum :
- rôle et appartenance du participant ;
- fenêtre de choix ouverte et séquence attendue ;
- Pokémon encore disponible, cible existante, capacité connue et PP/ressources valides ;
- compatibilité du format, du terrain et des règles de rencontre ;
- objets autorisés, quantités, consommation de l'action et restrictions ;
- changement volontaire/forcé et conditions de remplacement ;
- options de transformation autorisées et limites par dresseur ;
- légalité de l'action au regard de l'état réel, non d'un état client ;
- tailles et domaines numériques des données reçues.

Les règles personnalisées ne doivent pas être déléguées implicitement à un format standard Showdown. Les règles B1–B8 approuvées et leurs versions constituent la source de vérité. Points à protéger explicitement :
- règles simples/doubles et formats spéciaux des Primas l'Arena ;
- règles des Dominants et restrictions de rencontre côté serveur ;
- capture en combat selon la formule Gen V approuvée, distincte de la capture directe hors combat ;
- objets du sac consommant l'action du Pokémon actif selon la règle approuvée ;
- attribution EXP/EV selon la spécification approuvée ;
- Méga-Évolution et Primo-Résurgence selon B8 ;
- Téracristallisation interdite.

**Règles à ne pas inventer :** la matrice Showdown actuellement consultée mentionne pour les champions des Primas l'Arena cinq premiers Pokémon à `min(100, N + 2)` et le sixième à `min(100, N + 3)`. Cette formule doit être réconciliée avec la décision finale du propriétaire avant d'être épinglée dans un ruleset. La règle Multi Exp doit garder l'interprétation documentée : le Pokémon actif reçoit 100 % de l'EXP prévue et une enveloppe de 60 % de ce montant est répartie entre les cinq réservistes lorsque l'objet est actif ; ne pas transformer 60 % en bonus par Pokémon. B7 reste bloqué par le scénario et le Pokédex régional.

## 9. État complet, observations publiques et IA (CR-09)

Trois vues distinctes sont requises :

1. **État complet interne :** état du simulateur, équipes complètes, RNG, choix secrets, informations cachées, journal et métadonnées d'audit. Accessible seulement au Battle Authority et aux services internes explicitement autorisés.
2. **Observation participant :** projection propre à chaque joueur, limitée aux informations que les règles de jeu lui permettent de connaître. Les choix simultanés non révélés, équipes cachées, seed et champs internes sont retirés.
3. **Observation IA :** projection explicitement définie par le profil d'IA. Elle ne peut contenir que les informations accessibles à l'adversaire concerné selon les règles ; pas de lecture opportuniste de l'état complet.

Le filtre de sortie doit fonctionner par liste d'autorisation de champs/événements, pas par simple suppression de quelques champs sensibles. Les journaux techniques et erreurs ne doivent pas exposer les payloads secrets aux clients. Une observation est liée à une séquence et un participant afin d'éviter sa réutilisation dans une autre session.

## 10. Versions et compatibilité (CR-07)

Chaque combat épingle dès `READY` :
- `contract_version` ;
- `simulator_name`, `simulator_version` et révision exacte du code ;
- `adapter_version` ;
- `ruleset_id`, `ruleset_version` et empreinte de configuration ;
- `game_data_version` et empreinte des données ;
- `snapshot_schema_version` ;
- `event_schema_version`.

Un déploiement ne peut pas mélanger silencieusement versions de simulateur ou règles dans une session active. Les nouveaux combats peuvent utiliser une version plus récente ; les combats existants doivent terminer avec la version épinglée ou être interrompus selon la politique de compatibilité. Les anciennes versions nécessaires à la reprise doivent être conservées aussi longtemps que des sessions peuvent les référencer.

Une empreinte identifie le contenu ; elle ne remplace ni la validation de provenance ni le contrôle d'autorisation.

## 11. Transport, ordre, délais et charge (CR-08)

Le transport reste ouvert (HTTP(S), WebSocket, file/message broker ou autre). Quel que soit le choix :
- l'ordre métier est celui du Battle Authority, jamais celui supposé du réseau ;
- messages dupliqués, retardés, réordonnés ou perdus sont prévus ;
- accusés de réception distinguent reçu, validé, en file, résolu et durable ;
- une réponse perdue est récupérée par consultation du même identifiant, pas par nouvelle commande ;
- files bornées, taille maximale, limitation de débit et backpressure empêchent l'accumulation illimitée ;
- délais de transport, délais de décision et délais de résolution sont distincts ;
- une surcharge produit un statut explicite et une politique de reprise, jamais une résolution silencieusement abandonnée ;
- les appels synchrones bloquants sur chaque tick d'une boucle temps réel sont exclus par défaut.

Aucun protocole, nombre de connexions, seuil de latence ou capacité n'est choisi ici : ces paramètres dépendent des appareils, du nombre de participants, du budget et des mesures futures autorisées.

## 12. Résultat, attestation et commit (CR-06)

Le résultat final contient conceptuellement :
- `battle_id`, `result_id`, état terminal et motif de fin ;
- participants/profils autorisés et rôles ;
- vainqueur, égalité ou issue non récompensable ;
- séquence finale et empreinte de l'état/trace finale ;
- versions épinglées du contrat, simulateur, adaptateur, ruleset et données ;
- référence à la trace d'audit nécessaire ;
- attestation d'origine interne (signature ou mécanisme équivalent à choisir).

Le service de résultat vérifie indépendamment :
1. authenticité de l'émetteur et autorisation sur ce `battle_id` ;
2. correspondance entre snapshot d'admission, participants et profils ;
3. versions et empreintes attendues ;
4. séquence terminale et transition d'état autorisée ;
5. absence d'un résultat contradictoire ou déjà consommé ;
6. éligibilité du type de match aux conséquences demandées.

Le domaine de profil applique les conséquences métier à partir du résultat validé et des règles de récompense du serveur. Le résultat et l'identifiant de commit sont enregistrés durablement. Le besoin est un effet métier « au plus une fois » observable, même si le transport fournit seulement des livraisons « au moins une fois ».

### 12.1 Idempotence de commit

Clé d'idempotence durable : `result_id` lié à `battle_id` et à l'empreinte du résultat.
- même `result_id`, même empreinte : retourner le statut déjà enregistré ;
- même `result_id`, empreinte différente : rejeter et signaler une incohérence ;
- nouveau `result_id` pour un `battle_id` déjà finalisé : rejeter, sauf procédure de correction/audit explicitement autorisée ;
- commit effectué mais réponse perdue : consultation/rejeu retourne le commit existant ;
- résultat non validé ou session expirée : aucun effet de profil.

La mise à jour des récompenses, inventaires, statistiques et classement doit être transactionnelle ou récupérable par une outbox/inbox idempotente. Si plusieurs domaines ne peuvent pas partager une transaction, chaque étape doit avoir un identifiant stable, un état durable et une compensation définie ; ne pas prétendre à une transaction atomique qui n'existe pas.

## 13. Erreurs et récupération opérationnelle

Les erreurs doivent être typées et ne pas divulguer d'information privée. Catégories minimales :
- non authentifié / non autorisé ;
- participant inconnu ou non admis ;
- combat terminal ou fenêtre fermée ;
- séquence périmée / commande dupliquée / conflit d'idempotence ;
- payload invalide / action illégale ;
- version ou empreinte incompatible ;
- file pleine / limitation / surcharge ;
- délai de décision expiré ;
- simulateur indisponible / résolution incertaine ;
- état non restaurable ;
- résultat non attesté / non éligible / déjà commité.

Pour un timeout après envoi, l'émetteur consulte l'état de la même opération. Il ne crée pas un nouvel identifiant avant de savoir si la première opération a été acceptée. Les déconnexions clients ne détruisent pas l'état serveur ; leur conséquence de jeu est gouvernée par une politique de format à approuver.

Les métriques opérationnelles peuvent compter latences, erreurs, files, reprises et résultats en attente, sans exposer secrets, équipes cachées ou données personnelles inutiles.

## 14. Corpus de conformité et critères d'acceptation (CR-10)

Avant tout POC, préparer un corpus versionné couvrant au minimum :

| Famille | Cas à couvrir | Résultat attendu |
|---|---|---|
| Admission | profil non propriétaire, équipe modifiée après gel, format interdit | refus, aucun match actif |
| Autorité | deux commandes concurrentes, ancien propriétaire après fencing | une seule séquence acceptée |
| Idempotence commande | répétition identique, même ID payload différent, réponse perdue | pas de double action ; conflit rejeté |
| Ordre | commande tardive, mauvais tour, participant incorrect | rejet typé, état inchangé |
| RNG | panne avant/après consommation, reprise de snapshot | aucune nouvelle consommation pour commande déjà résolue |
| Reprise | panne pendant résolution, journal incomplet, snapshot incompatible | reprise prouvée ou arrêt sûr |
| Confidentialité | équipe/choix/seed cachés, observation IA | aucune fuite dans vues participant/IA |
| Version | changement simulateur/ruleset pendant session | version épinglée conservée ou arrêt explicite |
| Résultat | résultat falsifié, participant non lié, session expirée | aucun commit |
| Commit | répétition, réponse perdue, deux consommateurs concurrents | une seule conséquence durable |
| B1–B8 | simple/double, Dominant, Primas, objets, EXP/EV, capture, Méga/Primo | correspondance aux spécifications approuvées |
| Transport | doublons, perte, réordonnancement, saturation | ordre autoritaire et reprise conservés |

Chaque cas doit préciser : identifiant, préconditions, fixture versionnée, action, observation attendue, preuve enregistrée et règle de réussite/échec. Les valeurs de test de règles doivent provenir des spécifications approuvées, pas d'exemples improvisés.

### Porte d'acceptation documentaire

Le contrat est prêt à être soumis à revue d'implémentation uniquement lorsque :
- CR-01 à CR-10 ont chacun une clause et un cas de conformité ;
- les responsabilités et états terminaux ne se contredisent pas ;
- les règles ambiguës sont marquées comme bloquantes ;
- les versions et erreurs sont traçables ;
- les arbitrages propriétaires sont listés séparément.

La conformité réelle, la sérialisation du simulateur, les garanties de stockage, la latence et la sécurité restent à démontrer par tests autorisés. Ce document seul ne satisfait pas ces preuves.

## 15. Arbitrages réservés au propriétaire et décisions techniques ouvertes

| Sujet | État actuel |
|---|---|
| Serveur autoritaire pour combats en ligne officiels/récompensés | Recommandation documentaire existante ; approbation finale du propriétaire requise |
| Nakama comme plan de contrôle/admission | Référence provisoire, capacités à prouver |
| Battle Authority dédié | Responsabilité logique requise ; emplacement physique à décider |
| Showdown | Candidat uniquement ; conformité pratique B1–B8 non validée |
| Transport et orchestration physique | Ouverts |
| Stockage, journal, snapshots et fencing | Exigences définies ; technologie et garanties à choisir/prouver |
| RNG contrôlable/restaurable dans le simulateur | Condition bloquante à vérifier |
| Délais, abandon, reconnexion et politique d'égalité | À arbitrer par format |
| Récompenses des combats amicaux, classés, campagne et sessions locales | À arbitrer ; session locale non compétitive par défaut dans la recommandation actuelle |
| Conservation des traces, accès et contestation | À arbitrer |
| Règle exacte des niveaux champions Primas l'Arena | Réconciliation propriétaire requise avant ruleset |
| B7 scénario et Pokédex régional | Bloqué en attente des fichiers du propriétaire |
| Seuils de charge, latence et budget | À définir puis mesurer après GO pratique |

## 16. Statut et limites

**Documenté dans cette version :** invariants, responsabilités, cycle de vie, admission gelée, commandes idempotentes, séquences, journal/snapshot, fencing, RNG, validation métier, vues privées, versionnement, transport asynchrone, attestation/résultat, commit idempotent, erreurs et corpus de conformité.

**Non réalisé :** schéma API définitif, code, service Node.js, intégration Nakama/Showdown, choix de stockage/transport, test RNG, test de sérialisation, test de charge, POC, benchmark, déploiement ou validation de sécurité.

**Conclusion :** les dix lacunes CR-01 à CR-10 sont maintenant traitées au niveau des exigences contractuelles. Cela fait passer le dossier de « contrat conceptuel incomplet » à « spécification documentaire détaillée à revoir ». Cela ne signifie ni contrat techniquement validé, ni simulateur sélectionné, ni architecture approuvée définitivement.

Aucun développement, POC ou test pratique n'est autorisé par cette publication.


## 17. Table de fermeture des lacunes CR-01 à CR-10

| Lacune de la revue croisée | Sections de ce contrat | Traitement documentaire | Preuve encore nécessaire |
|---|---|---|---|
| CR-01 — propriétaire unique de l'état vivant | §1, §2, §3, §6.3 | Invariant d'autorité unique, responsabilités, fencing et reprise | Choix du composant physique et test de concurrence/fencing |
| CR-02 — sérialisation, snapshot et reprise | §6 | Snapshot versionné, journal, règle de reprise ou arrêt sûr | Prouver sérialisation/restauration de la version du simulateur et durabilité du stockage |
| CR-03 — RNG et reproductibilité | §7 | Seed serveur, état RNG versionné, consommation ordonnée et non-rejeu | Prouver contrôle et restauration du RNG du simulateur |
| CR-04 — idempotence de bout en bout | §5, §6, §12.1, §13 | Déduplication commande, conflit même ID/payload différent, résultat et commit rejouables | Tests de répétition/perte de réponse et concurrence des consommateurs |
| CR-05 — validation serveur des actions/règles | §5, §8 | Validation d'identité, séquence, fenêtre, payload, action et règles de rencontre | Corpus B1–B8 et validation des règles encore ambiguës |
| CR-06 — validation et commit durable du résultat | §12, §12.1 | Résultat versionné/attesté, contrôles d'éligibilité et effet métier au plus une fois | Prouver transactions ou protocole outbox/inbox et contrôle d'origine |
| CR-07 — versions exactes | §4, §10 | Versions et empreintes épinglées à l'admission | Définir politique de support, migration et conservation des anciennes versions |
| CR-08 — transport, ordre et backpressure | §5, §11, §13 | Ordre serveur, accusés distincts, files bornées, délais et reprise | Choisir transport et mesurer latence/capacité après GO |
| CR-09 — état complet / observations / IA | §9 | Vues séparées par liste d'autorisation et séquence | Tests de non-divulgation et audit des projections |
| CR-10 — corpus de conformité B1–B8 | §8, §14 | Familles de cas, fixtures versionnées et critères de preuve | Écrire les cas détaillés depuis les règles approuvées et les exécuter après autorisation |

Cette table signifie que chaque lacune a désormais une réponse contractuelle explicite ; elle ne signifie pas que les preuves de fonctionnement correspondantes existent.
