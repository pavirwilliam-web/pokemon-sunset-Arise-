# IA2 — Revue indépendante de l'architecture technique provisoire

Date : 21 décembre 2026  
Statut : revue documentaire indépendante, GO du propriétaire reçu.  
Document principal : `docs/architecture/PROVISIONAL_TECHNICAL_ARCHITECTURE.md`.  
Documents rapprochés : architecture logique, matrice des exigences techniques, plan de phase architecture, modèle compte/profil/session/sauvegarde et deux rapports IA2 multijoueur.  
Limites : aucun document source modifié ; aucun code, prototype, test pratique, déploiement ou intégration réalisé ; aucun choix technique supplémentaire effectué.

## 1. Avis exécutif

**Avis IA2 : architecture conceptuellement cohérente, mais non prête à être déclarée techniquement validée.** La répartition GDevelop / Nakama / simulateur Showdown est saine dans son intention. L'architecture identifie déjà le risque principal : ne pas supposer que le runtime Nakama peut exécuter directement les dépendances Node.js de Pokémon Showdown.

La revue confirme et précise ce risque : le runtime TypeScript/JavaScript de Nakama est une VM Goja limitée à ES5, sans API Node.js, accès au système de fichiers ni lancement de processus. Showdown expose son simulateur comme une API Node.js. Les deux ne sont donc pas directement intégrables dans le même runtime. Si Showdown est conservé, une frontière d'exécution distincte (service/processus Node.js) doit être explicitement représentée et spécifiée.

Aucune contradiction fondamentale n'a été trouvée avec le modèle compte/profil/session/sauvegarde ni avec l'invariant de Présence parallèle. Les lacunes prioritaires concernent la frontière interservices, l'ordonnancement des combats, l'autorité de l'état temporaire, le commit du résultat et la sécurité.

## 2. Documents et méthode

Les documents internes ci-dessus ont été lus sur `main`. Les affirmations technologiques ont été rapprochées des documentations officielles Nakama, Pokémon Showdown et GDevelop. Les statuts distinguent capacité documentée, couverture partielle, question ouverte et élément non vérifié. Aucun essai pratique n'a été exécuté.

## 3. Constats priorisés

### A. Bloquant avant validation — runtime Nakama et simulateur Showdown

**Preuves.** La documentation Heroic Labs indique que le runtime TypeScript de Nakama utilise Goja, prend en charge ES5, ne supporte pas les bibliothèques dépendant de Node.js ou des API navigateur, et ne peut accéder au système de fichiers ni lancer des processus/threads OS. Le README de l'API de simulation Showdown précise que son package Node.js ne fonctionne que sous Node, pas dans le navigateur. Son simulateur est exposé via un flux lecture/écriture ; la documentation propose aussi une interface en E/S standard depuis un processus séparé.

**Conséquence.** Le simulateur Showdown ne peut pas être importé tel quel dans le runtime JavaScript embarqué de Nakama. Le fait que les deux projets utilisent TypeScript/JavaScript ne signifie pas qu'ils partagent le même environnement d'exécution.

**Correction recommandée.**
- Représenter explicitement Showdown dans un environnement Node.js distinct si ce simulateur est retenu.
- Faire du Battle Engine Adapter une frontière de contrat et de validation, pas seulement une conversion de types.
- Indiquer que Nakama peut appeler un service externe par HTTP(S) ou un transport qui sera décidé ultérieurement.
- Garder toute alternative de simulateur ouverte jusqu'à preuve de conformité aux règles B1–B8.

**Statut :** incompatibilité de runtime confirmée ; topologie et transport finaux non décidés.

### B. Bloquant avant validation — contrat Nakama ↔ service de combat

L'architecture définit des contrats généraux versionnés, identifiants de requête/opération et erreurs typées, mais pas le contrat spécifique entre Nakama et un éventuel service Node.js.

À spécifier :
- identifiants de session de combat, participants et profil associé ;
- identifiant stable de commande et clé d'idempotence ;
- numéro de séquence/révision de l'état ;
- version du contrat, du simulateur, du format et des règles ;
- schéma strict des équipes, états et commandes ;
- authentification service-à-service et autorisation de chaque requête ;
- distinction entre commande reçue, acceptée, résolue et résultat durable ;
- timeouts, tentatives, doublons, annulation, reconnexion, réponses tardives ;
- limites de taille/débit, corrélation des traces et journalisation sans secrets.

Les identifiants de compte/profil fournis par le client ne sont jamais une preuve de propriété. Nakama doit établir l'identité authentifiée et vérifier l'appartenance du profil. Le service de combat doit recevoir un contexte autorisé, signé ou authentifié de service à service.

**Statut :** contrat applicatif général présent ; contrat interservices spécifique manquant.

### C. Important — appels HTTP et boucle temps réel

Nakama expose `httpRequest` dans son runtime TypeScript. L'appel retourne une réponse et son timeout par défaut est de 5 000 ms. Les matchs autoritaires Nakama utilisent une boucle à tick fixe, configurable de 1 à 60 appels par seconde.

Un appel réseau synchrone au simulateur dans chaque tick pourrait bloquer le traitement de la boucle et dépasser largement le budget temporel d'un tick. Il ne faut donc pas concevoir le combat comme une succession d'appels HTTP synchrones par action sans preuve.

À étudier sans choisir maintenant :
1. Nakama gère identité, admission et cycle de vie ; le service Node.js conserve l'état et résout les commandes.
2. Nakama conserve le match autoritaire et délègue la simulation par un mécanisme asynchrone/ordonnancé, avec accusés de réception et reprise.
3. Une autre répartition qui évite de bloquer le runtime sur le chemin critique.

**Statut :** capacité HTTP documentée ; adéquation au flux de combat temps réel non démontrée.

### D. Important — propriété de l'état de combat et commit

L'architecture dit que le simulateur ne doit pas écrire dans les profils et que le résultat est appliqué par le service compétent de manière idempotente. C'est correct, mais elle ne nomme pas assez précisément le propriétaire de l'état temporaire, du journal des commandes, de la reconnexion et de la finalisation.

Clarifier quatre responsabilités :
- **Nakama/domaine de profil :** identité, profils, propriété des Pokémon et écritures persistantes.
- **Service de combat :** état temporaire, ordre/résolution des commandes et preuve du résultat.
- **Battle Engine Adapter :** validation et conversion des entrées/sorties, sans autorité sur les profils.
- **Commit du résultat :** commande idempotente vers le domaine de profil, avec identifiant de combat, participants, version de règles et clé de déduplication.

Une reprise après crash doit déterminer si le résultat a déjà été validé et empêcher une double attribution de récompenses.

**Statut :** principe de non-écriture directe présent ; protocole de finalisation à détailler.

### E. Important — Match autoritaire Nakama ou service de combat séparé

Nakama documente des matchs autoritaires avec état en mémoire, cycle de vie, boucle à tick fixe et diffusion explicite des messages. Cela ne signifie pas que son runtime TypeScript peut héberger Showdown.

Le document emploie « orchestration multijoueur Nakama », « service de session » et « simulateur autoritaire » sans établir qui est maître de la machine d'état du combat.

Décisions à documenter :
- qui crée/ferme la session et ordonne les commandes ;
- qui détient l'état vivant et l'état de reconnexion ;
- qui gère abandon, délais et arrêt gracieux ;
- comment l'état est restauré après redémarrage ;
- qui émet le résultat final et comment il est corrélé au commit profil.

Les matchs Nakama sont une capacité candidate pour admission, présence ou relais d'événements ; un service Node.js est le candidat naturel pour exécuter Showdown dans son environnement d'origine. Leur répartition reste à arbitrer.

### F. Important — sécurité de la frontière interservices

Les principes généraux (secrets serveur, validation, autorisation, anti-rejeu, limitation de débit) sont présents. Le modèle de confiance entre Nakama et le futur service Node.js ne l'est pas.

À préciser : authentification mutuelle ou signature de requête, rotation/révocation des secrets, routes internes non accessibles au client, validation stricte des réponses, protection contre usurpation de session/profil, limites de débit/taille, durée de vie des commandes, corrélation des traces et exclusion des jetons des logs.

### G. Important — modularité GDevelop

L'architecture exige de ne pas disperser les règles métier dans les événements GDevelop. La documentation GDevelop confirme les événements JavaScript et les extensions ; elle recommande que le code JavaScript d'extension reste indépendant du moteur et que les échanges passent par actions, conditions et expressions plutôt que par accès direct aux variables d'événements.

À préciser :
- couche de commandes métier indépendante des scènes et objets ;
- aucun objet runtime GDevelop transmis aux domaines métier ;
- adaptateurs moteur, stockage local et réseau derrière des interfaces ;
- dépendances unidirectionnelles : présentation → commandes → domaines ;
- limites du JavaScript et des bibliothèques utilisables dans la cible Web/Android ;
- tests futurs de logique métier indépendants du moteur.

**Statut :** extensibilité JavaScript documentée ; modularité réelle du projet non vérifiée.

### H. Important — stockage et transactions Nakama

Le modèle de sauvegarde décrit les révisions parentes, conflits et conservation de la dernière version valide. La documentation Nakama indique que plusieurs objets écrits par une même opération StorageWrite sont stockés dans une transaction unique ; les versions servent aussi aux contrôles de modifications concurrentes.

Cela constitue une capacité utile, pas une preuve que tout le flux d'échange Sunset Arise est déjà garanti. Il faudra vérifier le découpage des objets, les propriétaires des profils, les permissions, les versions conditionnelles et la reprise. La transaction de stockage doit rester distincte de la machine d'état métier de l'échange.

**Statut :** écriture transactionnelle par lot documentée ; adéquation exacte au transfert entre profils/propriétaires à confirmer.

### I. Important — Présence parallèle

Les documents sont cohérents : la présence ne publie qu'une liste blanche sociale ; les interactions de campagne sont résolues dans le profil de l'acteur ; campagnes, inventaires, équipes, Pokémon, quêtes, PNJ et sauvegardes restent privés.

À compléter : lier chaque commande privée au profil authentifié, interdire les accès par identifiant fourni librement, séparer données éphémères de présence et sauvegardes, et préparer des tests négatifs d'usurpation, d'injection d'événements privés, de réponse tardive d'une ancienne session et de rejeu de résultat.

**Statut :** invariant cohérent ; enforcement et preuve pratique non vérifiés.

## 4. Matrice de synthèse

| Composant | Preuve documentaire | Statut IA2 | Point restant |
|---|---|---|---|
| GDevelop | Événements JS et extensions | Partiel | Modularité réelle et workflow non vérifiés |
| Nakama | Runtime, stockage, matchs autoritaires | Partiel | Modèle métier, charge et transactions à valider |
| Runtime Nakama TS | VM Goja ES5, sandbox, sans API Node | Confirmé avec limites fortes | Ne peut pas héberger Showdown Node directement |
| Pokémon Showdown | API simulateur Node.js / BattleStream | Partiel | Conformité B1–B8 et extensions non prouvées |
| Service Node.js de combat | Environnement d'exécution Showdown documenté | Candidat nécessaire si Showdown conservé | Transport, autorité, sécurité, reprise |
| Battle Engine Adapter | Principe défini dans l'architecture | Partiel | Schéma et validation à définir |
| Présence parallèle | Invariants dans plusieurs documents | Cohérent conceptuellement | Autorisations et tests négatifs |
| Sauvegarde cloud | Modèle et stockage versionné documentés | Partiel | Découpage et concurrence à valider |
| Échanges | Transaction métier requise ; StorageWrite transactionnel | Partiel | Machine d'état et preuve multi-propriétaires |

## 5. Traçabilité NET-01 à NET-16

| Exigence | Résultat |
|---|---|
| NET-01/02 — compte et trois profils | Cohérent ; parcours et concurrence non testés |
| NET-03/04 — synchronisation et intégrité | Cohérent ; stockage et reprise à valider |
| NET-05 — échanges | Cohérent ; protocole de reprise et écritures multi-propriétaires à préciser |
| NET-06 — combats | Partiel ; frontière runtime/service et propriétaire de l'état à clarifier |
| NET-07/08 — réseau local | Cohérent au niveau documentaire ; compatibilité pratique non vérifiée |
| NET-09 — présence | Cohérent ; politique de publication à préciser |
| NET-10/11 — isolation | Cohérent ; autorisations et tests négatifs requis |
| NET-12 — actions partagées | Cohérent ; catalogue et consentement à définir |
| NET-13 — sécurité | Partiel ; confiance interservices et modèle de menace incomplets |
| NET-14 — déconnexion | Partiel ; machines d'état et reprise du service de combat à spécifier |
| NET-15 — confidentialité | Partiel ; politiques concrètes ouvertes |
| NET-16 — interfaces communes | Cohérent conceptuellement ; contrats versionnés à préciser |

## 6. Questions à résoudre par le responsable de l'architecture

1. Showdown sera-t-il exécuté dans un service Node.js séparé ? Si non, quelle solution compatible le remplace ?
2. Nakama orchestre-t-il le cycle de vie du match ou le service de combat le possède-t-il ?
3. Qui détient l'état vivant, le journal de commandes et l'état de reconnexion ?
4. Quel protocole et quelle authentification protègent les appels service-à-service ?
5. Comment éviter qu'un appel simulateur bloque un match Nakama à tick fixe ?
6. Comment le résultat est-il validé et appliqué une seule fois au profil ?
7. Quels objets sont écrits ensemble pour un échange, et comment les versions concurrentes sont-elles traitées ?
8. Quelle frontière garantit l'indépendance des domaines métier vis-à-vis des objets/scènes GDevelop ?
9. Quelles données de présence sont publiées et comment chaque commande est-elle liée au profil authentifié ?
10. Quelles versions de Nakama, Node.js, Showdown, SDK et contrats sont épinglées ?

## 7. Portes de validation proposées — non exécutées

- **POC-A1 — frontière runtime :** module Nakama TS et simulateur Showdown Node.js séparés, échange via le contrat retenu.
- **POC-A2 — robustesse :** délai, indisponibilité, réponse tardive, rejeu, doublon, redémarrage et corrélation.
- **POC-A3 — combat :** ordre des actions, état, reconnexion, résultat et absence de double commit.
- **POC-A4 — stockage :** écritures conditionnelles, transaction multi-objets et reprise d'échange.
- **POC-A5 — isolation :** tests négatifs entre profils via présence, combat et échange.
- **POC-A6 — GDevelop :** logique métier sans objets/scènes ; adaptateurs testés séparément.

Ces portes sont des propositions ultérieures. Aucun test, prototype, service ou code n'a été créé ou exécuté.

## 8. Conclusion IA2

- Contradiction fondamentale entre documents : **aucune identifiée**.
- Point technique confirmé : le runtime TypeScript Nakama n'est pas Node.js et ne peut pas héberger directement Showdown.
- Architecture : cohérente sur les responsabilités et invariants, mais frontière simulateur et orchestration des combats à expliciter.
- Risques majeurs : contrat interservices, appels synchrones sur le chemin temps réel, propriété de l'état de combat, sécurité service-à-service et reprise.
- Nakama dispose d'écritures transactionnelles par lot et de contrôles de version ; adéquation au flux métier Sunset Arise non prouvée.
- GDevelop permet les extensions JavaScript ; modularité réelle non vérifiée.
- Aucun choix technique supplémentaire pris ; aucun développement, intégration ou POC réalisé.

Cette revue est indépendante et consultative. Elle ne modifie ni ne remplace l'architecture de référence. Le responsable de l'architecture et le propriétaire restent seuls habilités à arbitrer les corrections et autoriser les validations pratiques.

## 9. Sources officielles consultées

### Documents internes
- [Architecture technique provisoire](PROVISIONAL_TECHNICAL_ARCHITECTURE.md)
- [Architecture logique](LOGICAL_GAME_ARCHITECTURE.md)
- [Matrice des exigences](TECHNICAL_REQUIREMENTS_MATRIX.md)
- [Modèle compte/profil/sauvegarde](ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md)
- [Audit IA2 multijoueur](IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md)
- [Vérification croisée IA2](IA2_MULTIPLAYER_MODEL_CROSSCHECK.md)

### Nakama — Heroic Labs
- [Runtime TypeScript : Goja, ES5 et restrictions](https://heroiclabs.com/docs/nakama/server-framework/typescript-runtime/)
- [Introduction aux runtimes et intégration HTTP(S)](https://heroiclabs.com/docs/nakama/server-framework/introduction/)
- [Référence des fonctions TypeScript : httpRequest](https://heroiclabs.com/docs/nakama/server-framework/typescript-runtime/function-reference/)
- [Multijoueur autoritaire](https://heroiclabs.com/docs/nakama/concepts/multiplayer/authoritative/)
- [Référence Match Handler](https://heroiclabs.com/docs/nakama/server-framework/typescript-runtime/function-reference/match-handler/)
- [Écritures autoritaires transactionnelles](https://heroiclabs.com/docs/nakama/client-libraries/snippets/authoritative-write/)
- [Storage Collections : transactions et versions](https://heroiclabs.com/docs/nakama/concepts/storage/collections/)

### Pokémon Showdown
- [Architecture du serveur](https://github.com/smogon/pokemon-showdown/blob/master/ARCHITECTURE.md)
- [API du simulateur / BattleStream](https://github.com/smogon/pokemon-showdown/blob/master/sim/SIMULATOR.md)
- [README du package Node.js](https://github.com/smogon/pokemon-showdown/blob/master/sim/README.md)
- [Installation du serveur et version Node.js](https://github.com/smogon/pokemon-showdown/blob/master/server/README.md)

### GDevelop
- [JavaScript avec GDevelop](https://gdevelop.io/page/using-javascript-with-gdevelop)
- [JavaScript dans les extensions](https://wiki.gdevelop.io/gdevelop5/events/js-code/javascript-in-extensions/)

---

**Fin de mission IA2 — revue documentaire remise.** IA2 attend la revue du responsable de l'architecture et une nouvelle instruction du propriétaire.