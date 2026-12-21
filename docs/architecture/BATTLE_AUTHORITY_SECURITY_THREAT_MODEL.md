# Modèle de menaces — Battle Authority et combats en ligne

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Statut :** analyse documentaire initiale ; proposée, non approuvée définitivement, non implémentée et non testée.  
**Périmètre :** combats Web/Android en ligne, de l'admission au commit du résultat.  
**Hors périmètre :** audit juridique, sécurité générale de l'ensemble du jeu, réseau local Wi-Fi/Bluetooth, sécurité physique des appareils et choix d'un fournisseur.

> Ce document complète le contrat détaillé Battle Authority. Il identifie les actifs, frontières de confiance, menaces et preuves nécessaires. Il ne constitue ni une certification de sécurité, ni une décision de topologie, ni une autorisation de code, POC, test, déploiement ou achat.

## 1. Références et principes

Documents de référence :
- `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` — autorité unique, commandes, séquences, reprise, RNG, observations, versions et commit.
- `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` — frontières et échanges entre services.
- `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md` — propriété de l'état et conséquences du résultat.
- `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` — responsabilités des domaines.
- `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` — données temporaires, journaux, snapshots et progression.
- `NAKAMA_VALIDATION_MATRIX.md` — Nakama candidat provisoire, capacités à vérifier.
- `TECHNICAL_REQUIREMENTS_MATRIX.md` — exigences techniques et réseau.

Principes de sécurité :
1. Le serveur fait autorité ; les clients ne sont jamais une source de vérité pour l'état ou le résultat.
2. Chaque frontière vérifie identité, autorisation, intégrité, fraîcheur et contexte.
3. Les permissions sont minimales et spécifiques à une session, un participant et une opération.
4. L'échec d'une vérification sensible bloque l'action ou le commit ; il ne déclenche pas de mode permissif.
5. Les données cachées sont protégées dès leur production, pas seulement masquées dans l'interface.
6. Une opération sensible doit être traçable sans enregistrer de secrets ou de données cachées dans des journaux accessibles au client.
7. Les contrôles proposés restent indépendants du fournisseur tant qu'aucun choix n'est arrêté.

## 2. Actifs à protéger

| Actif | Impact d'une compromission |
|---|---|
| Identité du compte et sessions | Usurpation, accès non autorisé, prise de contrôle |
| Association compte / profil / participant | Action sur le mauvais profil ou usurpation de participant |
| Équipe et snapshot d'admission | Combat avec équipe, objets ou règles altérés |
| État tactique complet | Triche, altération du résultat, fuite d'informations |
| Seed et état RNG | Prédiction ou manipulation d'événements aléatoires |
| Commandes et séquences | Rejeu, double action, réordonnancement ou suppression |
| Journal, snapshots et état de reprise | Restauration falsifiée, retour en arrière, double résolution |
| Versions simulateur/adaptateur/ruleset/données | Divergence de règles ou reprise avec code incompatible |
| Secrets interservices et clés de signature | Usurpation de service, falsification d'attestation |
| Observations joueur et IA | Révélation d'équipes, choix ou informations cachées |
| Résultat et clé de commit | Faux vainqueur, double récompense, perte de progression |
| Journaux et traces d'audit | Fuite de secrets, effacement des preuves, exposition de données personnelles |

## 3. Acteurs et frontières de confiance

Acteurs considérés :
- joueur légitime utilisant un client Web ou Android ;
- joueur malveillant contrôlant son client, ses requêtes et leur calendrier ;
- client compromis ou appareil partagé ;
- autre participant au même combat ;
- processus d'orchestration ou service d'identité ;
- Battle Authority actif ou ancien propriétaire devenu obsolète ;
- simulateur et adaptateur de règles ;
- service de résultat et domaine Profil ;
- opérateur disposant de privilèges d'exploitation ;
- attaquant externe sans compte valide.

Frontières :
1. client ↔ point d'entrée/API ;
2. identité ↔ admission et association compte/profil ;
3. orchestration ↔ Battle Authority ;
4. Battle Authority ↔ adaptateur/simulateur ;
5. Battle Authority ↔ stockage du journal et des snapshots ;
6. Battle Authority ↔ service de résultat / domaine Profil ;
7. état complet interne ↔ projections participant/IA ;
8. services internes ↔ observabilité, sauvegardes et outils d'administration.

Une frontière réseau interne n'est pas une frontière de confiance suffisante : chaque service doit authentifier l'émetteur et autoriser l'opération demandée.

## 4. Hypothèses et limites

- Le client est considéré comme entièrement contrôlable par son utilisateur : mémoire, horloge, requêtes, ordre, répétition et réponses affichées.
- Un joueur peut tenter d'obtenir des informations qu'il ne devrait pas connaître, y compris par erreurs, métadonnées, logs, différences de temps ou réponses de rejeu.
- Les services et comptes techniques peuvent être compromis ou mal configurés ; la confiance ne doit pas reposer sur le seul réseau privé.
- Les défaillances réseau, redémarrages, messages dupliqués et réponses perdues sont normaux du point de vue du protocole.
- Le fournisseur, le stockage, le transport, l'hébergement et le simulateur définitifs ne sont pas arrêtés.
- Ce modèle ne prétend pas couvrir toutes les vulnérabilités d'une future dépendance. Chaque version retenue devra faire l'objet d'une analyse de dépendances et de configuration.

## 5. Catalogue des menaces et contrôles requis

Les contrôles ci-dessous sont des exigences de conception à démontrer. Leur présence dans ce document ne prouve pas leur implémentation.

| ID | Menace / scénario d'abus | Impact | Contrôles de conception requis | Preuve future attendue |
|---|---|---|---|---|
| TH-BAT-01 | Un client falsifie PV, dégâts, vitesse, RNG, équipe, vainqueur ou récompense | Triche et progression corrompue | N'accepter que des intentions ; recalculer côté autorité ; rejeter les champs d'état/résultat client | Requêtes falsifiées systématiquement rejetées ; état serveur inchangé |
| TH-BAT-02 | Un joueur utilise un identifiant de profil ou participant appartenant à autrui | Usurpation et accès inter-profils | Lier le participant à l'identité authentifiée lors de l'admission ; autoriser chaque opération sur `battle_id` et participant ; ne jamais faire confiance aux IDs fournis seuls par le client | Tests croisés entre comptes/profils et combats refusés |
| TH-BAT-03 | Une commande est rejouée, dupliquée ou renvoyée avec un contenu différent | Double action, consommation multiple, incohérence | Clé d'idempotence durable ; hash canonique côté serveur ; même clé/même hash retourne le statut existant ; même clé/hash différent = conflit | Répétitions concurrentes et après timeout produisent un seul effet |
| TH-BAT-04 | Une ancienne commande ou une commande future est soumise hors séquence/fenêtre | Retour arrière, action hors tour | Vérifier état, fenêtre, séquence monotone et participant ; séquence client indicative seulement ; aucune acceptation rétroactive | Commandes périmées, futures et hors fenêtre rejetées |
| TH-BAT-05 | Un participant tente d'obtenir les choix secrets ou l'équipe cachée adverse | Avantage injuste | Projections distinctes par participant ; listes d'autorisation de champs/événements ; aucun endpoint générique d'état complet ; erreurs et logs expurgés | Inspection des réponses, erreurs, événements et logs sans fuite |
| TH-BAT-06 | Une IA ou un composant de décision lit l'état complet au lieu de sa vue autorisée | IA injustement informée | API/DTO distincts ; accès par capacité minimale ; tests de projection IA ; interdiction d'injecter l'objet interne complet | Corpus de situations cachées démontrant que l'IA ne reçoit que sa vue |
| TH-BAT-07 | Un ancien Battle Authority continue d'écrire après perte de leadership | Split-brain, double résolution/commit | Jeton de fencing ou époque monotone vérifiée au point d'écriture et de publication ; ancien propriétaire rejeté ; propriété unique par `battle_id` | Simulation de bascule : ancien propriétaire incapable d'écrire ou publier |
| TH-BAT-08 | Un attaquant rejoue une ancienne attestation ou falsifie un message interservice | Faux résultat ou action de service | Authentification mutuelle ou mécanisme équivalent ; identité de service ; autorisation par opération et `battle_id` ; signature/MAC ou canal authentifié selon architecture ; rotation et révocation des secrets | Messages forgés, expirés, altérés ou provenant d'un service non autorisé refusés |
| TH-BAT-09 | Un secret privilégié est extrait d'un bundle Web/APK ou d'un dépôt | Compromission de services | Aucun secret serveur dans les clients ; secrets hors dépôt et hors logs ; permissions minimales ; rotation ; séparation secrets publics/privés | Inspection des artefacts clients et dépôts ; exercice de rotation/révocation |
| TH-BAT-10 | Un snapshot ou journal est altéré, tronqué, réordonné ou restauré à un état ancien | Reprise falsifiée et résultat incorrect | Intégrité cryptographique des enregistrements ; séquences et chaînage/empreintes ; stockage avec contrôle d'accès ; détection de rollback ; snapshots liés à versions et époque | Altération, troncature et rollback détectés ; aucune récompense émise |
| TH-BAT-11 | Une panne survient entre résolution, persistance et accusé de réception | Double action ou perte d'action | Transaction logique durable ; états explicites reçu/accepté/résolu/durable ; récupération par même ID ; reprise uniquement depuis état prouvé | Coupures injectées à chaque frontière, sans double résolution ni perte silencieuse |
| TH-BAT-12 | Le RNG est prédit, choisi par le client, réinitialisé ou consommé deux fois | Manipulation du hasard | Seed côté serveur via source cryptographiquement sûre ; état RNG versionné et restaurable ; seed non exposée ; consommation liée à la séquence résolue | Tests de reprise/rejeu et vérification de non-exposition ; limites du simulateur documentées |
| TH-BAT-13 | Une version de simulateur, d'adaptateur ou de ruleset change pendant une session | Divergence de règles ou restauration impossible | Versions et empreintes épinglées à l'admission ; compatibilité explicite ; aucune migration implicite ; anciennes versions conservées tant que nécessaires | Reprise avec versions épinglées ; déploiement mixte refusé ou isolé |
| TH-BAT-14 | Un joueur envoie des payloads volumineux, malformés ou à cadence abusive | Déni de service ou épuisement | Validation de schéma stricte ; limites de taille/profondeur ; limites de débit ; quotas par compte/session/IP selon contexte ; files bornées et backpressure | Tests de charge et fuzzing autorisés ; ressources bornées et erreurs contrôlées |
| TH-BAT-15 | Un joueur tente d'épuiser les fenêtres de décision ou de bloquer le match | Déni de service ciblé | Délais côté serveur ; règles d'expiration/abandon décidées ; limites de commandes par fenêtre ; traitement déterministe des déconnexions | Scénarios d'absence, spam et déconnexion conformes à une politique approuvée |
| TH-BAT-16 | Un résultat valide est envoyé plusieurs fois ou avec une empreinte contradictoire | Double récompense ou fraude | `result_id` lié à `battle_id` et empreinte ; validation indépendante ; contrainte durable d'unicité ; commit profil au plus une fois | Répétition concurrente et conflit d'empreinte sans second effet |
| TH-BAT-17 | Un service de résultat accepte une attestation authentique mais hors contexte | Commit sur mauvais profil ou mauvais combat | Vérifier admission, participants, profils, rôle, séquence terminale, versions, type de match et éligibilité des conséquences | Attestation valide mais liée à un autre combat/profil rejetée |
| TH-BAT-18 | Un opérateur ou compte technique dispose de droits excessifs | Modification ou lecture non autorisée | Moindre privilège ; rôles séparés ; accès temporaire et audité ; approbation pour opérations sensibles ; séparation des environnements | Revue périodique des droits et traces d'accès administrateur |
| TH-BAT-19 | Les logs, métriques, traces ou messages d'erreur exposent seed, choix, jetons ou données privées | Fuite d'information et compromission secondaire | Classification des données ; masquage/redaction ; accès restreint ; rétention définie ; interdiction de secrets dans les logs | Tests de fuite dans logs/traces et revue d'accès |
| TH-BAT-20 | Un attaquant exploite une dépendance compromise ou une chaîne de build altérée | Exécution de code ou modification du simulateur | Versions verrouillées ; provenance et intégrité des artefacts ; revue des dépendances ; builds reproductibles lorsque possible ; séparation des droits de publication | Inventaire SBOM, alertes traitées, provenance des builds et procédure de rollback |
| TH-BAT-21 | Un joueur tente de modifier la politique de match (amical/classé/récompensé) depuis le client | Récompenses ou classement non mérités | Politique déterminée côté serveur à l'admission ; contexte immuable ; éligibilité vérifiée au commit | Toute altération client du type de match est ignorée/rejetée |
| TH-BAT-22 | Un participant quitte/rejoint ou change de compte pour contourner les règles de présence et de session | Prise de contrôle ou état de match incohérent | Liaison stable identité-session-participant ; reconnexion réauthentifiée ; révocation de l'ancienne session ; politique de transfert explicitement définie | Reconnexion et transfert d'appareil testés ; ancien jeton ne reprend pas la main |

## 6. Contrôles transversaux obligatoires

### 6.1 Authentification et autorisation interservices

Chaque appel interne sensible doit être autorisé selon :
- l'identité du service émetteur ;
- l'action demandée ;
- le `battle_id` concerné ;
- le rôle et le participant concernés, le cas échéant ;
- la version de contrat ;
- la fraîcheur du message et son identifiant unique.

L'authentification d'un service ne lui donne pas automatiquement le droit d'appeler toutes les opérations. Le service d'orchestration peut demander l'admission ou relayer une commande ; il ne peut pas se présenter comme l'autorité tactique. Le domaine Profil peut appliquer un résultat validé ; il ne peut pas réécrire l'état tactique.

Les mécanismes précis (mTLS, jetons de service à durée courte, signatures ou combinaison) restent à sélectionner selon l'hébergement et les capacités vérifiées. Aucun secret partagé à longue durée n'est présumé acceptable par défaut.

### 6.2 Gestion des secrets

- Les clés privées, secrets de service et identifiants administrateur ne sont jamais livrés au client.
- Aucun secret ne doit être stocké dans un fichier versionné, une image de conteneur publique, une trace ou un message d'erreur.
- Les secrets sont séparés par environnement et par service, à privilèges minimaux.
- La rotation, révocation et expiration doivent être possibles sans invalider arbitrairement les combats en cours ; le comportement de révocation est défini explicitement.
- Les procédures de sauvegarde et de restauration ne doivent pas rendre des secrets révoqués à nouveau actifs.

### 6.3 Fencing et propriété d'un combat

Le contrôle de leadership doit être vérifié au moment de chaque écriture autoritaire et de chaque publication d'événement, pas seulement lors de l'acquisition initiale. Un jeton d'époque plus ancien doit être refusé même si l'ancien processus reste vivant ou croit être propriétaire.

Le fencing doit également protéger le commit du résultat : un ancien propriétaire ne peut pas émettre une attestation acceptée après qu'un nouveau propriétaire a pris la main. Le choix du mécanisme de consensus/verrouillage n'est pas fait ici.

### 6.4 Protection contre le rejeu

La protection anti-rejeu est distincte de l'authentification :
- identifiants uniques par opération ;
- contexte de session et de combat ;
- séquence ou nonce contrôlé côté serveur ;
- durée de validité lorsque pertinente ;
- registre durable des opérations consommées ;
- réponse idempotente pour une répétition identique ;
- rejet et journalisation d'une répétition contradictoire.

Les horodatages clients ne sont jamais utilisés seuls pour prouver la fraîcheur.

### 6.5 Confidentialité des observations

Les projections publiques sont produites depuis l'état complet par une couche de projection dédiée, avec liste d'autorisation. Les mêmes règles s'appliquent aux événements temps réel, réponses de rejeu, notifications, erreurs, statistiques et exports. Les tests doivent inclure les canaux secondaires, pas seulement le JSON nominal de l'API.

### 6.6 Journaux et audit

Les journaux doivent permettre de reconstituer les transitions d'autorité, décisions d'accès, rejets, opérations de commit et changements de configuration. Ils ne doivent pas contenir les secrets, seed RNG, jetons complets ou choix cachés accessibles à des rôles non autorisés. L'accès, la rétention, l'intégrité et la suppression des journaux restent à définir selon les obligations du projet.

## 7. Priorisation initiale

La priorité ci-dessous est une appréciation de conception, pas un calcul de risque quantifié.

| Priorité | Menaces | Justification |
|---|---|---|
| Critique avant tout combat récompensé | TH-BAT-01 à 13, TH-BAT-16 et 17 | Autorité, confidentialité, reprise, versions et intégrité du résultat |
| Élevée avant ouverture publique | TH-BAT-14, 15, 18, 19, 20, 21 et 22 | Abus de disponibilité, privilèges, fuites et chaîne de livraison |
| À réévaluer avec le périmètre final | Menaces liées aux opérations, à la confidentialité et à l'exploitation | Dépend des fonctions réellement déployées et des données traitées |

Aucun combat classé ou récompensé ne devrait être activé avant que les contrôles critiques aient des critères d'acceptation satisfaits et des preuves conservées. Cette recommandation ne décide pas si les combats amicaux peuvent être lancés plus tôt : ce niveau de service doit être arbitré explicitement.

## 8. Plan de vérification futur — non autorisé et non exécuté

| ID | Vérification envisagée | Critère de réussite |
|---|---|---|
| SEC-01 | Falsification des commandes client | Aucun état, RNG ou résultat imposé par le client |
| SEC-02 | Tests d'autorisation inter-comptes et inter-profils | Aucun accès croisé non autorisé |
| SEC-03 | Rejeu, duplication, réordonnancement et conflit d'ID | Un seul effet logique ; conflits rejetés |
| SEC-04 | Inspection des projections, erreurs, logs et traces | Aucune fuite d'information cachée ou de secret |
| SEC-05 | Bascule d'autorité avec ancien processus encore actif | Fencing empêche tout write/publish/commit obsolète |
| SEC-06 | Messages interservices falsifiés, expirés ou rejoués | Authentification, autorisation et fraîcheur imposées |
| SEC-07 | Altération/rollback de snapshots et journaux | Incohérences détectées ; aucune reprise inventée |
| SEC-08 | Coupures à chaque frontière de résolution et commit | Pas de double action, résultat ou récompense |
| SEC-09 | Restauration RNG et compatibilité des versions | État exact restauré ou session interrompue sans récompense |
| SEC-10 | Fuzzing, limites de débit et surcharge | Service borné, erreurs contrôlées, pas de corruption |
| SEC-11 | Audit des secrets et chaîne de build | Aucun secret client ; provenance et versions vérifiables |
| SEC-12 | Révocation de session et reconnexion | Ancienne session rejetée ; identité et participant cohérents |

Ces vérifications sont des propositions uniquement. Elles exigent une autorisation distincte du propriétaire, un environnement isolé, des données de test, des critères précis et une procédure de nettoyage. Aucun test n'est lancé par la création de ce document.

## 9. Décisions ouvertes au propriétaire

1. Niveau de sécurité exigé pour combats amicaux, compétitifs et récompensés.
2. Politique de conservation des journaux et données d'audit.
3. Politique de déconnexion, abandon, transfert d'appareil et reconnexion.
4. Modèle de gestion des secrets et identité interservices selon l'hébergement retenu.
5. Exigences de disponibilité et comportement en cas d'indisponibilité du service de sécurité ou d'identité.
6. Niveau de transparence/audit attendu pour les sanctions et litiges de combat.

Ces décisions ne sont pas bloquantes pour identifier les menaces, mais elles le sont pour figer les paramètres opérationnels.

## 10. Conditions de clôture

Ce modèle ne pourra être considéré comme suffisamment traité que lorsque :
- chaque menace applicable est reliée à une exigence et à un composant propriétaire ;
- les contrôles sont traduits en contrats précis et non contradictoires ;
- les choix d'architecture et de fournisseur sont documentés sans hypothèse implicite ;
- les tests autorisés couvrent les abus et défaillances pertinents ;
- les preuves sont conservées et les écarts acceptés explicitement par le propriétaire.

**État final :** 22 scénarios de menace documentés ; contrôles et vérifications futures proposés ; aucun fournisseur choisi, aucune décision réservée au propriétaire prise, aucun code/POC/test/intégration/déploiement exécuté.
