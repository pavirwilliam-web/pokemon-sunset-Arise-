# Contrat interservices — orchestration et simulateur de combat

**Projet :** Pokémon Sunset Arise  
**Statut :** spécification conceptuelle préparatoire, non implémentée et non testée.  
**Origine :** constats A, B, C, D, E, F et H de la revue indépendante IA2 `IA2_INDEPENDENT_ARCHITECTURE_REVIEW.md`.  
**Portée :** frontière entre le backend de jeu candidat (Nakama), un éventuel service d'exécution Node.js pour Pokémon Showdown et le domaine de profil qui applique les conséquences durables.  
**Important :** ce document ne choisit ni transport, ni topologie de match, ni modèle d'autorité final, ni fournisseur. Il ne lance aucun POC.

## 1. Problème à résoudre

Le runtime TypeScript de Nakama utilise Goja/ES5 et ne fournit pas l'environnement Node.js attendu par le simulateur Pokémon Showdown. Le simulateur Showdown ne peut donc pas être importé directement dans le runtime TypeScript Nakama.

Si Showdown est conservé, il doit être exécuté dans un environnement Node.js compatible, séparé du runtime Nakama. Le Battle Engine Adapter devient une frontière de validation et de contrat métier, pas un simple convertisseur de types.

L'architecture doit également éviter un appel réseau synchrone au simulateur sur chaque tick d'un match autoritaire Nakama : le timeout HTTP documenté par défaut et la boucle à tick fixe rendent ce chemin critique risqué sans conception asynchrone et mesure ultérieure.

## 2. Responsabilités logiques

| Composant | Responsabilité | Ne doit pas faire |
|---|---|---|
| Client Web/Android | Afficher le combat, envoyer les intentions du joueur, afficher les événements reçus | Déclarer seul le résultat officiel, modifier directement les profils |
| Nakama candidat | Authentifier, vérifier l'appartenance des profils, admettre les participants, appliquer les règles d'accès, coordonner les services | Exécuter directement les dépendances Node.js Showdown dans son runtime TypeScript |
| Orchestrateur de combat | Créer/fermer une session, ordonner les commandes, gérer les délais et reconnexions selon l'option retenue | Modifier directement les Pokémon ou inventaires sans passer par le domaine de profil |
| Service de combat Node.js candidat | Héberger le simulateur compatible, maintenir ou traiter l'état temporaire selon la topologie retenue, résoudre les commandes | Être l'autorité de compte ou écrire directement les sauvegardes |
| Battle Engine Adapter | Valider les schémas, versions, règles, équipes, actions et réponses ; normaliser les événements | Transformer une réponse invalide en résultat accepté |
| Domaine de profil / persistance | Vérifier l'éligibilité et appliquer les conséquences persistantes de façon atomique/idempotente | Accepter un résultat client ou un résultat de combat déjà consommé |

La répartition entre Nakama et un éventuel orchestrateur/service de combat pour la propriété de l'état vivant reste ouverte. Une seule autorité doit être désignée par session ; deux composants ne doivent pas pouvoir ordonner indépendamment les mêmes actions.

## 3. Identité et autorisation

Chaque opération interservice doit distinguer :
- compte authentifié ;
- profil utilisé, dont la propriété a été vérifiée côté service ;
- installation cliente ;
- identifiant de session de combat ;
- participant et rôle dans cette session ;
- identité de l'opération/commande.

Les identifiants fournis par le client ne constituent pas une preuve d'autorisation. Le service d'orchestration vérifie l'identité et l'appartenance du profil avant d'émettre un contexte autorisé vers le service de combat.

La frontière Nakama ↔ service de combat doit être protégée par un mécanisme d'authentification service-à-service à choisir (par exemple signature de requête ou authentification mutuelle), avec rotation/révocation des secrets. Les routes internes ne doivent pas être accessibles comme API publique sans contrôle. Les secrets, jetons et données privées ne sont jamais écrits dans les journaux.

## 4. Enveloppe conceptuelle des messages

Toute requête de commande contient conceptuellement :

| Champ | Rôle |
|---|---|
| `contract_version` | Version du contrat interservices |
| `operation_id` | Identifiant stable permettant la reprise idempotente |
| `battle_id` | Identifiant opaque de session de combat |
| `command_id` | Identifiant stable de commande |
| `sequence` | Numéro de séquence attendu ou attribué par l'autorité |
| `participant_id` | Identifiant temporaire du participant dans ce combat |
| `profile_ref` | Référence interne autorisée, non acceptée depuis le client sans contrôle |
| `ruleset_version` | Version exacte des règles Sunset Arise |
| `simulator_version` | Version du simulateur |
| `format_id` | Format de combat approuvé |
| `payload` | Action/commande strictement validée |
| `correlation_id` | Corrélation diagnostic sans exposer de secrets |

Toute réponse contient conceptuellement :
- version de contrat ;
- opération et commande auxquelles elle répond ;
- état de traitement ;
- séquence courante ;
- événements normalisés ou erreur typée ;
- version du simulateur et des règles ;
- référence d'état temporaire ou de résultat, si autorisée ;
- indicateur permettant de savoir si le résultat a déjà été durablement commité.

Les noms ci-dessus sont conceptuels et ne constituent pas un schéma JSON final.

## 5. Machine d'état d'une commande

Une commande doit distinguer au minimum les états suivants :

1. **RECEIVED** — commande authentifiée et enregistrée comme reçue.
2. **VALIDATED** — participant, séquence, version, format et charge utile validés.
3. **QUEUED** — commande acceptée dans l'ordre de résolution.
4. **RESOLVED** — simulateur a produit les événements et l'état temporaire suivant.
5. **REJECTED** — commande refusée avec motif typé ; aucun effet de jeu appliqué.
6. **FAILED_RETRYABLE** — échec technique pouvant être repris avec le même identifiant.
7. **COMMITTED** — résultat final validé et conséquences persistantes appliquées.
8. **CANCELLED/EXPIRED** — opération annulée ou expirée selon les règles de session.

Une réponse perdue après traitement ne doit pas conduire à une seconde résolution ou à un second commit. Une répétition de la même `operation_id`/`command_id` retourne l'état déjà connu ou reprend le traitement de façon sûre.

## 6. Séquence conceptuelle

### 6.1 Création et admission
1. Le client demande la création ou l'admission au combat.
2. Nakama authentifie le compte et vérifie le profil, l'équipe, les droits et les versions.
3. L'orchestrateur crée une session et associe les participants.
4. Un contexte autorisé est transmis au service de combat.
5. Le service valide le format et initialise l'état temporaire.
6. Les participants reçoivent un accusé de session et les versions exactes du match.

### 6.2 Action et résolution
1. Le client envoie une intention, jamais un état de combat faisant autorité.
2. L'orchestrateur vérifie identité, rôle, séquence, délai et unicité de commande.
3. La commande est transmise au service de combat selon le mécanisme d'exécution asynchrone qui sera choisi.
4. Le service valide et résout l'action avec le simulateur.
5. L'état suivant et les événements sont renvoyés avec la séquence correspondante.
6. L'orchestrateur publie les événements aux participants autorisés.

Le chemin exact de transport et d'ordonnancement reste à sélectionner. Aucun appel HTTP bloquant à chaque tick Nakama n'est présumé acceptable.

### 6.3 Finalisation et commit
1. Le service de combat produit un résultat final structuré avec `battle_id`, participants, versions et identifiant de résultat.
2. Le domaine de profil vérifie que le combat est actif/éligible, que le résultat correspond à la session et qu'il n'a pas déjà été consommé.
3. Les récompenses et conséquences sont calculées/validées selon les règles du jeu.
4. Les changements persistants sont appliqués par une opération atomique ou un protocole transactionnel récupérable.
5. Le statut durable du résultat est conservé.
6. Les répétitions retournent le résultat déjà commité, sans nouvelle récompense.

Le simulateur n'écrit jamais directement dans les profils, équipes, inventaires, monnaies ou sauvegardes.

## 7. Déconnexion, timeout et reprise

Les cas suivants doivent avoir une règle distincte :
- commande reçue mais accusé perdu ;
- commande en file lorsque le client se déconnecte ;
- simulateur en cours de résolution lors d'un timeout ;
- réponse de résolution perdue ;
- service de combat redémarré pendant une session ;
- résultat produit mais commit profil non confirmé ;
- commit réussi mais accusé final perdu ;
- reconnexion d'un participant avec un ancien numéro de séquence ;
- résultat tardif d'une session expirée ou remplacée.

Principes :
- les commandes utilisent une identité stable ;
- l'état et la séquence faisant autorité sont récupérables ;
- une commande expirée ou périmée n'est pas rejouée silencieusement ;
- le résultat final est commité au plus une fois ;
- le domaine de profil permet de consulter le statut d'un résultat ;
- une session abandonnée ne peut pas attribuer de récompenses contradictoires.

La durée des délais, politique d'abandon, persistance de l'état vivant et durée de reprise restent à définir.

## 8. Sécurité et validation

Contrôles à détailler dans l'architecture technique :
- authentification service-à-service ;
- autorisation de chaque session et participant ;
- vérification de la propriété du profil dans Nakama/domaine de profil ;
- validation stricte des tailles, types, versions et valeurs ;
- contrôle des séquences et anti-rejeu ;
- limitation de débit et de taille ;
- isolation des routes internes ;
- rotation et révocation des secrets ;
- journaux corrélés sans jetons ni données privées inutiles ;
- validation de la réponse du simulateur avant toute diffusion ou commit ;
- rejet des résultats issus d'une session périmée ou non autorisée.

Une signature ou un hash de message ne remplace pas les contrôles d'autorisation ni la validation métier.

## 9. Décisions toujours ouvertes

| Sujet | Options / question |
|---|---|
| Exécution du simulateur | Service Node.js séparé si Showdown est conservé, ou autre simulateur conforme B1–B8 |
| Propriété de l'état vivant | Orchestrateur Nakama ou service de combat dédié ; une seule autorité par session |
| Orchestration | Match Nakama, service Node.js ou modèle hybride |
| Transport interservice | HTTP(S), WebSocket, E/S standard ou autre mécanisme ; aucun choix arrêté |
| Appels sur le chemin critique | Éviter un appel réseau synchrone à chaque tick ; étudier files/commandes asynchrones |
| Persistance de l'état temporaire | Mémoire, journal, snapshot ou combinaison ; stratégie de reprise à décider |
| Modèle d'autorité | Serveur complet, simulation déterministe vérifiable ou hybride |
| Transactions de résultat | Garanties exactes du stockage et du domaine profil à prouver |
| Versions | Versions prises en charge du runtime, Node.js, simulateur, adaptateur, règles et contrat à épingler |
| Coûts et charge | Mesures, quotas et capacité après choix des appareils et objectifs de joueurs |

## 10. Critères de validation documentaire avant POC

Avant de proposer un essai :
1. propriétaire unique de chaque état identifié ;
2. contrat interservice versionné et schémas stricts définis ;
3. authentification et autorisation service-à-service spécifiées ;
4. appels synchrones sur boucle temps réel éliminés ou justifiés ;
5. commandes et résultats idempotents ;
6. état de combat récupérable après redémarrage selon une politique explicite ;
7. commit du résultat au profil au plus une fois ;
8. séparation entre simulateur et données persistantes garantie ;
9. versions de règles B1–B8 et du simulateur déclarées ;
10. alternatives et critères d'arrêt documentés.

## 11. État

**Fait :** frontière conceptuelle et exigences interservices détaillées à partir de la revue IA2.

**Non fait :** schéma d'API définitif, code, service Node.js, connexion Nakama, test de latence, POC, intégration ou déploiement.

**À décider :** architecture de match, propriétaire de l'état vivant, transport, fournisseur, hébergement, versions, délais, politiques de reprise et coûts.

Aucun test pratique ni développement n'est autorisé par ce document.

## 12. Modèle d'autorité recommandé et frontière de résultat

La comparaison des modèles et la recommandation détaillée sont consignées dans `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md`.

La recommandation de conception est un **Battle Authority serveur unique** pour les combats en ligne officiels, compétitifs ou récompensés :
- Nakama candidat conserve les fonctions d'identité, d'admission, de coordination et de relais ;
- si Showdown est retenu, un service Node.js séparé porte l'état vivant et la résolution du match ;
- Nakama ne doit pas ordonner indépendamment les mêmes commandes ni maintenir un deuxième état de simulation faisant autorité ;
- le domaine de profil valide l'éligibilité et applique le résultat au plus une fois ;
- les clients n'envoient que des intentions et n'ont aucune autorité sur les PV, statistiques, RNG, vainqueur ou récompenses.

La responsabilité logique Battle Authority doit être unique par battle_id, quel que soit le découpage physique final. Les combats locaux Android hébergés par un joueur sont un sujet séparé ; un résultat local non vérifiable ne doit pas être assimilé à un résultat compétitif officiel.

**Statut :** recommandation documentaire soumise à l'arbitrage du propriétaire. Aucun modèle n'est déclaré approuvé définitivement ; aucune API, topologie, persistance, implémentation ou validation pratique n'est créée.


## 13. Complément contractuel détaillé — 21 décembre 2026

Le document `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` développe les garanties opérationnelles que le présent contrat interservices ne faisait qu'énoncer : autorité logique unique et fencing, cycle de vie du match, snapshot d'admission, séquences et déduplication, journal/snapshot/reprise, RNG restaurable, vues filtrées, versions épinglées, transport asynchrone, attestation et commit idempotent.

Répartition de lecture :
- le présent document reste la référence de frontière entre Nakama candidat, orchestration, service de simulation/adaptateur et domaine de profil ;
- `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` est la spécification détaillée de l'autorité de match et de ses garanties ;
- `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §15 fixe les invariants de persistance du résultat ;
- `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` fixe les propriétaires logiques par domaine.

Les documents se complètent : le contrat détaillé ne choisit pas l'emplacement physique du Battle Authority, le transport, le stockage, le simulateur final ni les politiques de délai/récompense. Il n'annule pas les arbitrages réservés au propriétaire.

**Statut :** référence croisée documentaire ajoutée ; aucune implémentation ni preuve technique.


## 14. Complément de sécurité interservices — identité, autorisation et anti-rejeu

Cette section transforme les principes de sécurité du §8 en exigences vérifiables de frontière. Elle complète le modèle de menaces `BATTLE_AUTHORITY_SECURITY_THREAT_MODEL.md` et sa traçabilité dans `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md`. Elle ne choisit aucun fournisseur ni protocole.

### 14.1 Enveloppe minimale d'un message interne sensible

Chaque commande, événement ou attestation interservice sensible doit être associée, selon le type d'opération, aux éléments suivants :
- identité authentifiée du service émetteur ;
- service destinataire ou audience attendue ;
- type d'opération explicitement autorisé ;
- `battle_id` et identifiant stable de l'opération ;
- participant/profil ciblé si l'opération les concerne ;
- version du contrat et identifiants/empreintes de versions métier applicables ;
- époque/jeton de fencing pour toute écriture ou publication sous autorité ;
- séquence ou nonce vérifiable côté serveur ;
- contenu canonique dont l'intégrité peut être vérifiée.

L'horodatage fourni par le client n'est pas une preuve d'authenticité ou de fraîcheur. Les champs exacts, leur encodage et leur format restent à spécifier après choix du transport et du mécanisme d'identité.

### 14.2 Autorisation par opération et contexte

L'autorisation est évaluée à chaque frontière, et non héritée implicitement d'un appel précédent :
- l'orchestrateur peut demander une admission et relayer une intention autorisée, mais ne peut pas fabriquer une résolution ;
- le Battle Authority peut ordonner/résoudre le combat et attester son résultat, mais ne peut pas écrire directement dans les profils ;
- l'adaptateur/simulateur ne reçoit que les données nécessaires à la résolution et ne peut pas appeler le domaine Profil ;
- le domaine Profil accepte uniquement les opérations de commit explicitement autorisées et vérifie le contexte complet du résultat ;
- les services d'observabilité n'ont pas accès aux secrets ni à l'état tactique complet par défaut.

Un service authentifié mais non autorisé pour l'opération, le combat, le participant ou l'audience doit être refusé.

### 14.3 Fraîcheur, rejeu et intégrité

L'authentification du canal ou du message ne remplace pas la déduplication. Toute opération sensible doit être protégée par un identifiant stable, une validation de séquence/nonce et un registre d'idempotence adapté à sa durée de vie. Une répétition identique retourne l'état déjà connu ; un identifiant réutilisé avec un contenu différent constitue un conflit et est rejeté.

Les écritures et publications du Battle Authority doivent en outre vérifier le fencing au point d'effet. Une vérification faite uniquement lors de l'ouverture de la connexion ou de l'acquisition initiale de leadership est insuffisante.

### 14.4 Confidentialité et erreurs

Les messages interservices transportent des données minimales. Les projections vers les clients sont construites séparément et selon une liste d'autorisation ; les DTO internes ne sont jamais renvoyés directement. Les erreurs externes ne révèlent ni existence d'un profil privé, ni choix caché, ni seed, ni secret, ni détail d'infrastructure exploitable. Les journaux internes utilisent des identifiants de corrélation et une expurgation cohérente.

### 14.5 Questions techniques à résoudre avant implémentation

- mécanisme d'identité de service et d'authentification mutuelle ;
- autorité d'émission, durée de vie, rotation et révocation des credentials ;
- format canonique et protection d'intégrité des messages ;
- stockage durable des clés d'idempotence et des séquences consommées ;
- autorité qui délivre et vérifie les époques de fencing ;
- segmentation réseau, contrôle d'accès opérationnel et audit des administrateurs ;
- classification, accès et rétention des journaux ;
- limites de taille, débit, files et quotas par opération.

**Statut :** exigences de sécurité interservices détaillées au niveau contractuel. Les mécanismes et formats ne sont pas choisis ; aucune clé, infrastructure, API, implémentation, intégration ou vérification pratique n'a été créée. Les tests SEC-01 à SEC-12 restent non autorisés et non exécutés.


## 15. Références P2.10 — revue croisée et fixtures

La revue croisée documentaire P2.10 est consignée dans `P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md`. Les fixtures source-dérivées B1/B4 sont centralisées dans `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` et reliées au catalogue `BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md`.

Le contrat détaillé et ses fixtures précisent les invariants interservices sans sélectionner la topologie physique, le transport, le stockage, le simulateur ou le fournisseur de clés. Le modèle serveur autoritaire reste une recommandation soumise à l'arbitrage du propriétaire ; une seule autorité logique par `battle_id` demeure l'invariant de conception.
