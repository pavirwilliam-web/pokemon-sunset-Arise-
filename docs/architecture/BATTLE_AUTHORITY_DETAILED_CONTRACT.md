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
- `CREATED/ADMITTING/READY/INITIALIZING/ACTIVE/RESOLVING → EXPIRED` uniquement si aucune issue terminale n'a déjà été scellée et si la politique de durée/abandon l'autorise.
- `RESULT_PENDING` est un résultat terminal scellé dont le commit peut être repris ; il ne peut pas être remplacé par `EXPIRED` ni annulé par une simple expiration de session.
- `COMMITTED`, `ABORTED` et `EXPIRED` sont terminaux. Aucun retour à `ACTIVE`.

Chaque transition est persistée avec `battle_id`, ancien/nouvel état, séquence, cause, horodatage serveur et identifiant d'opération. Un résultat tardif ne peut pas rouvrir un combat terminal.

**Arbitrage atomique expiration/finalisation (BA-02) :** la décision entre expiration et scellement du résultat doit être une transition conditionnelle sérialisée sur l'état courant et sa version. Si l'expiration gagne avant le scellement, le résultat ne peut plus être accepté et aucun commit de récompense n'est permis. Si le scellement vers `RESULT_PENDING` gagne, l'expiration ne peut plus invalider le résultat ; le commit reste récupérable et idempotent même après expiration du bail d'exécution ou déconnexion des clients. Un seul des deux chemins peut gagner. La reprise d'un commit déjà commencé est autorisée uniquement à partir du résultat scellé et validé, avec les mêmes identifiants et empreintes.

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

**Sémantique normative de `client_command_seq` (BA-05) :** sa portée est le couple `battle_id + participant_id` ; il est strictement croissant et ne peut être réinitialisé lors d'une reconnexion. Le serveur conserve le dernier numéro accepté par participant. Après vérification prioritaire de `command_id`, une répétition avec le même numéro, le même identifiant et le même hash retourne le résultat déjà enregistré ; le même numéro avec un autre identifiant ou un autre hash est un conflit et est rejeté ; un numéro inférieur au dernier accepté est rejeté comme périmé. Les trous de numérotation sont permis et ne bloquent pas le participant : la séquence autoritaire du combat, et non le compteur client, détermine l'ordre réel de résolution. Les requêtes concurrentes d'un même participant sont sérialisées par le serveur ; une seule progression du compteur peut être acceptée. Après reconnexion, le client récupère le dernier compteur accepté et l'état de la même opération avant de soumettre une nouvelle intention. `expected_battle_seq` reste un contrôle de fraîcheur : s'il est périmé, le serveur peut rejeter avec l'état courant, mais ne réordonne jamais rétroactivement les commandes.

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

**Application vérifiable du fencing (BA-03) :** chaque mutation durable de l'état de combat, chaque avancement de séquence, chaque entrée de journal/outbox et chaque demande de commit porte l'époque de fencing détenue par le processus. Le point de persistance ou le service destinataire compare atomiquement cette époque à l'époque actuellement enregistrée pour le `battle_id` et rejette toute écriture ou tout effet émis par une époque plus ancienne. L'acquisition d'une nouvelle époque invalide immédiatement les anciens propriétaires, même s'ils restent actifs en mémoire. Les effets externes ne sont pas déclenchés directement avant persistance : ils sont inscrits dans l'outbox avec l'identifiant d'événement et la séquence autoritaire. Après reprise, les événements non publiés sont rediffusés depuis le journal/outbox vérifié sous l'époque courante, en conservant leur identifiant stable ; les consommateurs dédupliquent cet identifiant et vérifient l'époque courante avant tout effet.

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

**Règles à ne pas inventer :** la matrice Showdown actuellement consultée mentionne pour les champions des Primas l'Arena cinq premiers Pokémon à `min(100, N + 2)` et le sixième à `min(100, N + 3)`. B1 étant approuvé par le propriétaire, cette formule est la règle fonctionnelle de référence à épingler dans le ruleset. **Multi Exp (règle B4 faisant autorité) :** lorsque l'objet est actif, chaque Pokémon ayant participé au combat et encore admissible pour le K.-O. concerné reçoit 100 % de son EXP individuelle normale, même s'il a été remplacé avant le K.-O. Les Pokémon n'ayant jamais été envoyés sur le terrain se partagent une enveloppe unique égale à 60 % de l'EXP attribuée au Pokémon participant qui a porté le K.-O. Cette enveloppe est répartie entre les réservistes admissibles ; ce n'est pas un bonus de 60 % par Pokémon. Un Pokémon K.-O. ne reçoit pas l'EXP de ce K.-O. Les EV suivent séparément les règles de participation B4. La formule, les multiplicateurs et les arrondis de l'EXP individuelle restent ceux de B4 ; les arrondis/reliquats de l'enveloppe de réserve restent à préciser selon B4, sans modifier le total plafond de 60 %. B7 reste bloqué par le scénario et le Pokédex régional.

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

**Publication/rejeu des événements (BA-04) :** tout événement autoritaire destiné à un consommateur est enregistré durablement avec la progression qu'il décrit, avant d'être annoncé comme disponible. Lorsque le stockage le permet, l'état résolu, la séquence, l'état RNG, les événements et les entrées d'outbox sont validés dans la même transaction logique ; sinon, le journal append-only doit fournir un enregistrement de commit récupérable qui lie ces éléments. Chaque événement possède un identifiant stable dérivé de `battle_id`, `battle_seq` et de son ordinal dans la séquence. La livraison peut être « au moins une fois » : le producteur conserve un curseur/état d'accusé par consommateur et réessaie les événements non acquittés ; le consommateur applique une déduplication durable par identifiant d'événement et refuse une séquence déjà appliquée. Après un crash, le producteur reprend depuis le dernier accusé durable. Les événements de notification non autoritaires doivent être explicitement distingués des événements de domaine ; une notification perdue se récupère par lecture d'un snapshot/état versionné, qui reste la source de vérité. Le choix du broker et de la technologie outbox reste ouvert.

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
- résultat non validé : aucun effet de profil ;
- session expirée avant le scellement du résultat : aucun effet de profil ;
- résultat scellé en `RESULT_PENDING` avant l'expiration : le commit peut être repris et finalisé à partir du même résultat validé ; une expiration ultérieure du bail d'exécution ne peut pas le supprimer.

La mise à jour des récompenses, inventaires, statistiques et classement doit être transactionnelle ou récupérable par une outbox/inbox idempotente. Si plusieurs domaines ne peuvent pas partager une transaction, chaque étape doit avoir un identifiant stable, un état durable et une compensation définie ; ne pas prétendre à une transaction atomique qui n'existe pas.

### 12.2 Attestation de service et cycle de vie des clés (BA-08)

L'attestation doit identifier le service émetteur, le `battle_id`, le `result_id`, l'empreinte du résultat, la séquence terminale, l'époque de fencing et les versions épinglées. Le service de résultat vérifie l'identité du service émetteur et son autorisation pour le combat concerné ; une empreinte seule ne prouve pas l'origine. Si une signature est retenue, les clés privées restent hors des clients et des journaux, sont stockées dans un mécanisme de gestion de secrets adapté, et suivent un cycle de création, activation, rotation, chevauchement contrôlé, révocation et expiration. Les vérificateurs acceptent les clés publiques historiques nécessaires à la vérification des résultats déjà émis, sauf révocation de sécurité documentée. Une révocation empêche les nouvelles attestations avec la clé concernée ; le traitement des résultats antérieurs est tracé et soumis à une politique d'incident. Le mécanisme cryptographique et le fournisseur de clés restent à choisir en P4/P5 ; aucune clé réelle ni aucun secret n'est défini dans ce contrat.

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

Le catalogue CR-10 est maintenu dans [BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md](BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md) et ses fixtures source-dérivées/protocolaires, avec versions/empreintes, dans [BATTLE_AUTHORITY_FIXTURE_PACK_V1.md](BATTLE_AUTHORITY_FIXTURE_PACK_V1.md) (V1.18). Les cas B2/B3 ont été étendus aux déclencheurs/captures/retours et aux effets nommés d'objets ; les cas B7/B8 couvrent désormais davantage de préconditions, d'interactions météo/états et de transformations ; les cinq IDs B4 de chronologie/EXP du catalogue ont été rétablis dans le pack. La séquence tactique complète B2, l'inventaire final B3, la validation des catalogues par forme B7/B8 et de leurs lacunes et les dépendances du propriétaire restent à compléter avant de considérer BA-06 clos.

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
- les arbitrages propriétaires sont listés séparément ;
- les cas du catalogue CR-10 disposent de fixtures versionnées et de résultats attendus reliés aux règles sources, ou sont explicitement marqués comme dépendants de données du propriétaire.

**État à cette version :** les corrections contractuelles BA-01 à BA-05 et BA-08 sont rédigées ; BA-06 reste partiel malgré le catalogue et le pack initial de fixtures ; BA-07 est résolu par la formule B1 approuvée le 20 décembre 2026.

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
| Règle des niveaux champions Primas l'Arena | Décision propriétaire déjà approuvée dans B1 §§5.1, 5.3 et 9 : cinq Pokémon à `min(100, N + 2)`, sixième à `min(100, N + 3)` ; fixtures de frontière N=97–100 publiées dans `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` |
| B7 scénario et Pokédex régional | Bloqué en attente des fichiers du propriétaire |
| Seuils de charge, latence et budget | À définir puis mesurer après GO pratique |

## 16. Statut et limites

**Documenté dans cette version :** invariants, responsabilités, cycle de vie, admission gelée, commandes idempotentes, sémantique des séquences, journal/outbox et reprise, fencing vérifiable au point d'effet, RNG, validation métier, vues privées, versionnement, transport asynchrone, attestation/résultat, commit idempotent et erreurs.

**Non réalisé :** couverture exhaustive des fixtures CR-10 (pack V1.18 toujours partiel), séquencement tactique B2, inventaire final B3, matrices B7/B8 complètes, décisions propriétaire B4/B5 encore ouvertes, schéma API définitif, code, service Node.js, intégration Nakama/Showdown, choix de stockage/transport, preuve RNG/sérialisation, test de charge, POC, benchmark, déploiement ou validation de sécurité.

**Conclusion :** la spécification documentaire a été corrigée après la revue IA2. BA-01 à BA-05 et BA-08 disposent maintenant de clauses contractuelles plus précises ; BA-06 reste partiel ; BA-07 est résolu par la décision B1 approuvée et ses fixtures documentaires. Le contrat n'est pas techniquement validé, le simulateur n'est pas sélectionné définitivement et l'architecture n'est pas approuvée définitivement.

Aucun développement, POC ou test pratique n'est autorisé par cette publication.


## 17. Table de fermeture des lacunes CR-01 à CR-10

| Lacune de la revue croisée | Sections de ce contrat | Traitement documentaire | Preuve encore nécessaire |
|---|---|---|---|
| CR-01 — propriétaire unique de l'état vivant | §1, §2, §3, §6.3 | Autorité unique, transition d'état sérialisée et fencing au point d'effet | Choix du composant physique et test de concurrence/fencing |
| CR-02 — sérialisation, snapshot et reprise | §6 | Snapshot versionné, journal et reprise ou arrêt sûr | Prouver sérialisation/restauration du simulateur et durabilité |
| CR-03 — RNG et reproductibilité | §7 | Seed serveur, état RNG versionné, consommation ordonnée et non-rejeu | Prouver contrôle et restauration du RNG du simulateur |
| CR-04 — idempotence de bout en bout | §5, §6, §12.1, §13 | Déduplication commande, conflit ID/hash, résultat et commit rejouables | Tests de répétition/perte de réponse et concurrence |
| CR-05 — validation serveur des actions/règles | §5, §8 | Validation participant, séquence, fenêtre, payload, action et règles ; Multi Exp aligné sur B4 | Fixtures B1–B8 et arbitrages de règles encore ouverts |
| CR-06 — validation et commit durable du résultat | §12, §12.1, §12.2 | Résultat versionné/attesté, contrôles d'éligibilité, commit idempotent et reprise après scellement | Prouver transactions/outbox-inbox et contrôle d'origine |
| CR-07 — versions exactes | §4, §10 | Versions et empreintes épinglées à l'admission | Politique de support, migration et conservation des versions |
| CR-08 — transport, ordre et backpressure | §5, §11, §13 | Ordre serveur, accusés distincts, outbox/cursor, livraison au moins une fois et déduplication | Choisir transport et mesurer latence/capacité après GO |
| CR-09 — état complet / observations / IA | §9 | Vues séparées par liste d'autorisation et séquence | Tests de non-divulgation et audit des projections |
| CR-10 — corpus de conformité B1–B8 | §8, §14, BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md et BATTLE_AUTHORITY_FIXTURE_PACK_V1.md | Catalogue et pack V1.18 : fixtures représentatives B1–B8 et protocolaires CR-01 à CR-10 avec IDs, préconditions, actions, résultats attendus et SHA source | Compléter la couverture B2/B3/B5/B7/B8 et les cas dépendants du propriétaire ; exécuter uniquement après autorisation |

Cette table signifie que chaque lacune a désormais une réponse contractuelle explicite ; elle ne signifie pas que les preuves de fonctionnement correspondantes existent.


## 18. Mise à jour documentaire — catalogue CR-10 et pack V1.9

Le catalogue [BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md](BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md) et le [pack de fixtures V1.9](BATTLE_AUTHORITY_FIXTURE_PACK_V1.md) couvrent des cas représentatifs d'autorité, d'idempotence, de reprise, de fencing, de versionnement, de confidentialité et de conformité B1–B8, ainsi que des fixtures protocolaires CR-01 à CR-10. La couverture exhaustive et les dépendances du propriétaire restent à compléter. **BA-06 reste donc ouvert.** Aucun cas n'a été exécuté et aucune autorisation de test n'est créée.


## 19. Mise à jour documentaire — extension B2/B3 et pack V1.10

Le pack [BATTLE_AUTHORITY_FIXTURE_PACK_V1.md](BATTLE_AUTHORITY_FIXTURE_PACK_V1.md) est passé à V1.10. §16 ajoute des cas B2 sur les déclencheurs herbes/visibles/dresseurs/Dominants, les captures échouées ou interdites, le cas sans Ball, l'égalité, les restrictions boss/gardiens et la persistance après retour. Les cas B3 couvrent davantage d'effets exacts PV/PP/rappels/statuts/confusion/boosts, les cibles de réserve, l'ordre de résolution, les plafonds sans effet et les exclusions.

Ces ajouts améliorent la reproductibilité documentaire mais ne ferment pas BA-06. Le détail de l'ordonnancement tactique complet n'est pas défini par B2, l'inventaire final d'objets du projet reste à décider, les matrices B7/B8 doivent encore être étendues et les validations pratiques demeurent interdites sans GO distinct. Aucun test n'a été exécuté.


## 20. Mise à jour documentaire — interactions B7/B8 et pack V1.11

Le pack V1.11 ajoute des fixtures B7 pour les préconditions et refus Méga, l'ordre d'action et la Vitesse après transformation, la conservation des données individuelles, la protection de la Méga-Gemme, les statuts, Chute Libre et l'idempotence de l'animation ; les cas Primo couvrent la correspondance des Orbes, l'ordre après pièges et l'indépendance du compteur Méga. B8 est étendu aux priorités des météos spéciales, à l'événement post-Méga, à la persistance des couches d'état, aux changements de forme ordinaires, au refus de cumul non documenté, à Relais, aux attaques en deux tours et aux règles Mega Z.

Cette extension ne ferme pas BA-06. Le catalogue de référence officiel compte 93 entrées selon B7, mais les sources fonctionnelles présentes ne fournissent pas encore une table normalisée exhaustive de chaque forme, gemme, statistiques, types et talent. La disponibilité dans le Pokédex Sunset Arise, les assets/licences et la compatibilité du simulateur restent à vérifier séparément. Aucun test n'a été exécuté.


## 21. Mise à jour documentaire — traçabilité B4 et pack V1.12

Le contrôle des identifiants BA-GAME-05/07 a révélé cinq références B4 manquantes dans le pack. Le §18 V1.12 ajoute les fixtures d'entrée tardive, d'auteur du K.-O. remplacé, de partage Gen V avec Multi Exp désactivé, de partage `s=1` conditionnel avec Multi Exp activé et de K.-O. séquentiels avec montée de niveau. La correspondance catalogue → pack est rétablie. Les décisions B4 concernant l'entrée tardive, `s=1`, l'arrondi et le reliquat restent conditionnelles selon la source. Aucun test n'a été exécuté.


## 22. Mise à jour documentaire — catalogues Méga existants et pack V1.13

La relecture a retrouvé les deux catalogues déjà présents dans le dépôt : `MEGA_EVOLUTION_OFFICIAL_FORMS_CATALOG.md` (93 entrées officielles de référence, 87 espèces uniques, 97 lignes techniques PokeAPI) et `MEGA_STONES_AND_PRIMAL_ORBS_CATALOG.md` (92 Méga-Gemmes, mappings de formes et Orbes). Le pack §19 ajoute les contrôles de comptage, de mapping, de variants partagés, de la ligne Mistigrix femelle, des cinq talents Z-A non confirmés, de la divergence Méga-Staross et des 45 icônes Z-A absentes.

La réserve n'est donc pas l'absence de catalogue : elle porte sur sa validation, les champs non résolus, le roster réel, les assets/droits et l'intégration. Aucun test n'a été exécuté.


## 24. B5 — frontière d'observation de l'IA adverse

Le contrat Battle Authority renvoie à la matrice `B5_AI_INFORMATION_ACCESS_MATRIX.md` et aux fixtures V1.15 §21. La projection d'observation doit distinguer les données propres à la rencontre IA des informations du joueur effectivement visibles, révélées ou explicitement autorisées. L'accès technique à l'état complet côté serveur ne constitue pas une permission logique de l'exposer au profil IA. Les données cachées du joueur, les réserves non révélées, l'inventaire privé, les commandes non résolues, la graine RNG et les tirages futurs restent exclus par défaut.

Cette règle ne tranche pas les décisions propriétaires P1-11-A/B. Aucun scouting implicite n'est permis ; tout renseignement additionnel doit être déclaré explicitement par rencontre après arbitrage. La durée de rétention des faits révélés reste à définir. Aucun test ni benchmark tactique n'a été exécuté.


## 24. B5 — pipeline de décision tactique

La matrice `B5_AI_TACTICAL_DECISION_MATRIX.md` et les fixtures V1.16 §22 définissent le pipeline documentaire de décision adverse : projection d'observation autorisée, génération de candidats, filtre de légalité, comparaison tactique, contraintes déclarées, départage via RNG autoritatif, soumission puis revalidation par le moteur. L'évaluateur ne peut ni rendre légale une action interdite ni modifier les règles de dégâts, précision, PP, statistiques ou ordre de résolution.

Les actions d'attaque, statut, renforcement, récupération, protection, terrain, changement, objets, double, Méga et Pokémon sauvages sont couvertes au niveau des critères. Les poids, seuils, probabilités, profondeur d'anticipation, sélection sauvage et profils de personnages restent non fixés. Aucun benchmark Run & Bun, test, POC ou calibration n'est revendiqué.


## 25. B1–B8 cross-domain integration ownership

The cross-domain ownership and hand-off rules are defined in `BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md` and its eight documentary fixtures in pack V1.18 §24 / catalogue BA-GAME-14.

The Authority owns admission validation, snapshot freezing, command legality/revalidation, authoritative state and RNG progression, terminal outcome, and idempotent reward/result commit. B1–B8 remain the functional owners for their respective encounter, battle-flow, item, reward, AI, capture and transformation rules. Client UI, AI evaluation and animation are request/presentation layers only and cannot authoritatively mutate the battle.

This integration contract deliberately does not invent the full B2 tactical scheduler, B4 conditional arithmetic, B5 tactical weights/scouting, B7/B8 final roster or P1.16 scenario content. Exact ordering remains source-defined where explicit and unresolved where not. No code, test, POC, benchmark or practical validation is claimed.


## 26. Addendum proposé — frontières atomiques du protocole (en attente d'approbation)

**Statut de cette section : proposition de précision, non approuvée par le propriétaire, non implémentée et non testée.** Elle complète les §§5, 6, 11 et 12 sans sélectionner de base de données, de broker, de fournisseur ou de durée de rétention. Tant que les décisions ci-dessous ne sont pas approuvées, elles ne doivent pas être présentées comme des garanties opérationnelles déjà acquises.

### 26.1 Réservation atomique de première utilisation d'une commande

**Proposition :**
1. Le registre possède une contrainte d'unicité sur la clé de commande retenue. Candidat à confirmer : `battle_id + command_id`.
2. La première soumission effectue une réservation atomique qui lie au minimum la clé, le `participant_id`, le `client_command_seq`, le hash canonique du payload et un état initial durable.
3. Deux premières soumissions simultanées avec la même clé et le même hash convergent vers un seul enregistrement/opération. La perdante relit ou attend le statut de l'opération gagnante ; elle ne lance jamais une deuxième résolution.
4. Deux soumissions simultanées avec la même clé mais des hashes différents produisent un conflit d'idempotence. Aucune des deux ne peut remplacer silencieusement le hash déjà réservé.
5. La progression de séquence participant, l'acceptation de la commande et son ordre de résolution doivent partager une frontière de commit logique récupérable. Un crash avant le commit laisse la commande non acceptée ; un crash après le commit permet de retrouver exactement la même opération.
6. La consommation RNG et les effets de jeu ne commencent qu'après confirmation de la réservation et de l'acceptation durables.

**Décision propriétaire requise :** confirmer la portée d'unicité `battle_id + command_id`, ou choisir explicitement une portée plus large. Le générateur d'identifiants client/service et les règles de collision doivent rester documentés.

### 26.2 Atomicité de l'effet consommateur et du registre inbox

**Proposition :**
1. Pour un consommateur dont l'effet métier et l'inbox résident dans le même domaine transactionnel, l'application de l'effet, l'enregistrement de l'identifiant d'événement consommé et l'avancement du curseur contigu sont validés dans une seule transaction.
2. Si l'effet cible un système externe ou ne peut pas partager la transaction, le consommateur utilise une clé d'idempotence stable dérivée de l'événement et une capacité de consultation/reprise côté destinataire, ou une outbox durable suivie d'une réconciliation. L'inbox ne doit pas marquer l'événement comme appliqué tant que l'effet n'est pas récupérable sans doublon.
3. L'accusé de réception n'est émis qu'après que l'effet et la preuve durable de sa consommation sont récupérables.
4. Les états intermédiaires (reçu, en traitement, appliqué, en échec réessayable, en quarantaine) sont distincts ; un timeout ne transforme pas un état inconnu en échec définitif.

**Critère d'acceptation documentaire :** pour chaque crash entre réception, effet, inbox/cursor et accusé, la reprise produit exactement un effet métier observable, jamais zéro et jamais deux.

### 26.3 Trous de séquence, désordre et événement poison

**Proposition :**
1. Chaque flux consommé définit explicitement sa clé de séquencement (candidat : `battle_id + consumer_stream`) et son numéro d'événement autoritaire. Le curseur représente le dernier numéro **contigu** appliqué, et non le plus grand numéro simplement reçu.
2. Si N+2 arrive alors que N+1 manque, N+2 est conservé en attente et n'est pas appliqué lorsque l'ordre est requis par le contrat du flux. Le consommateur signale le trou et demande le rejeu ciblé à l'autorité productrice.
3. Si le rejeu n'est plus disponible, le consommateur demande un snapshot autoritaire versionné. Il installe ce snapshot avec son numéro de séquence de base de façon atomique, puis reprend uniquement les événements strictement postérieurs à cette base.
4. Un événement invalide ou poison est isolé avec son identifiant, son flux, sa séquence et un motif expurgé. Il déclenche une alerte/quarantaine et ne fait pas avancer le curseur contigu. Toute décision de sauter ou de corriger un événement exige une procédure autorisée et auditée ; aucun saut silencieux n'est permis.
5. Les événements purement informatifs/coalescibles peuvent avoir une politique distincte uniquement si leur contrat indique explicitement qu'ils ne portent aucun effet métier ordonné. Ils ne doivent pas être confondus avec les événements de domaine autoritaires.

**Décision technique ultérieure :** définir les capacités de rétention/rejeu du producteur et le format de snapshot, après choix du stockage et du transport. Le contrat présent ne présume pas d'une livraison réseau strictement ordonnée.

### 26.4 Rétention de la déduplication après combat

**Décision non prise.** La rétention des commandes et des statuts consultables doit couvrir la fenêtre maximale de retry/récupération, les besoins d'audit/support et une éventuelle procédure de correction. La durée ou règle d'archivage doit être arbitrée à partir des exigences opérationnelles, de confidentialité et de coût. L'unicité du `result_id` doit être conservée aussi longtemps qu'une répétition pourrait réappliquer une récompense. Aucune durée chiffrée n'est proposée ici.

### 26.5 Vérifications documentaires à ajouter après approbation

Après approbation des règles 26.1–26.3, ajouter uniquement les cas non couverts :
- deux premières réservations concurrentes avec même clé/hash, puis même clé/hash différent ;
- crash avant/après effet consommateur et commit inbox/cursor ;
- réception N puis N+2 avant N+1, suivi du rejeu ou du snapshot de réparation ;
- événement poison bloquant le curseur jusqu'à une décision auditée, si ce comportement est retenu.

Ces cas restent des fixtures documentaires à définir. Ils ne constituent pas des tests exécutables et ne prouvent aucune propriété physique.

**Statut :** addendum de conception proposé uniquement. Les §§26.1–26.3 attendent l'approbation du propriétaire ; §26.4 reste un arbitrage opérationnel ouvert. P2.10 reste ouverte, BA-06 reste partiel.
