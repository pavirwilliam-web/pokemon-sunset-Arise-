# Revue croisée — matrice Showdown B1–B8 et contrat interservices

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Statut :** revue documentaire uniquement ; aucun test, POC, code, service ou intégration réalisé.  
**Documents confrontés :**
- docs/battle/SHOWDOWN_B1_B8_COMPATIBILITY_MATRIX.md — snapshot Showdown fffbaec21d70695badea6bdf6b6c2d2747c56954
- docs/architecture/BATTLE_SERVICE_INTERSERVICE_CONTRACT.md
- docs/architecture/TECHNICAL_REQUIREMENTS_MATRIX.md
- docs/architecture/NAKAMA_VALIDATION_MATRIX.md
- docs/architecture/GDEVELOP_VALIDATION_MATRIX.md

## 1. Résultat exécutif

Les deux documents sont **cohérents sur la séparation des responsabilités**, mais le contrat interservices n'est pas encore assez précis pour servir de spécification d'implémentation.

La matrice Showdown conclut correctement que le simulateur n'est qu'un candidat pour la résolution tactique et ne fournit pas le jeu d'aventure, les sauvegardes, les échanges, les récompenses, l'IA Run & Bun ou les règles de rencontre spécifiques. Le contrat interservices décrit correctement une frontière entre client, backend candidat, orchestrateur, simulateur Node.js, adaptateur et domaine de profil.

La principale lacune est le passage du modèle conceptuel à des garanties techniques vérifiables : il faut préciser comment l'état vivant du combat est détenu, sauvegardé/repris, versionné, protégé contre les doubles commandes et transformé en résultat durable une seule fois.

**Verdict :** architecture candidate plausible, contrat incomplet pour implémentation, compatibilité B1–B8 non validée pratiquement. Aucun motif documentaire ne justifie de déclarer Showdown définitivement sélectionné.

## 2. Points cohérents entre les documents

| Sujet | Constat croisé | Statut |
|---|---|---|
| Runtime Nakama / Showdown | Le runtime TypeScript Nakama n'est pas un environnement Node.js ; Showdown ne doit pas y être importé directement | Cohérent |
| Service de simulation | Un service Node.js séparé est la voie candidate si Showdown est retenu | Cohérent, non décidé définitivement |
| Adaptateur | Le Battle Engine Adapter doit valider et traduire les contrats métier, et non simplement renommer des champs | Cohérent |
| Client | Le client envoie des intentions et affiche les événements ; il ne déclare pas le résultat officiel | Cohérent |
| Persistance | Le simulateur ne doit pas écrire directement les profils, inventaires ou sauvegardes | Cohérent |
| Résultat | Le domaine de profil vérifie l'éligibilité et applique les conséquences durables de façon atomique/idempotente | Cohérent comme exigence ; garantie technique à prouver |
| Règles d'aventure | Sac, capture directe, Dominants, récompenses, niveaux adaptatifs et IA avancée demandent une couche métier spécifique | Cohérent |
| Contenu | B7 et les rencontres concrètes restent dépendants du scénario et du Pokédex régional fournis par le propriétaire | Cohérent |
| Autorité | Une seule autorité doit ordonner les commandes et détenir l'état faisant autorité d'une session | Cohérent comme invariant ; propriétaire technique encore ouvert |

## 3. Lacunes contractuelles à fermer avant implémentation

### CR-01 — Propriétaire unique de l'état vivant

Le contrat dit que la répartition entre Nakama et le service de combat reste ouverte. Il impose une seule autorité par session, mais ne fixe pas encore le composant propriétaire de :
- l'état courant du simulateur ;
- le numéro de séquence autoritaire ;
- la file de commandes acceptées ;
- l'état RNG nécessaire à une reprise exacte ;
- le résultat final en attente de commit.

**À décider :** une session possède un propriétaire unique identifié, avec un mécanisme de transfert/récupération défini. Il ne faut jamais que Nakama et le service Node.js puissent chacun accepter et résoudre une commande concurrente pour le même battle_id.

### CR-02 — Sérialisation, snapshot et reprise du combat

Le contrat cite mémoire, journal et snapshot comme options ouvertes. Il ne décrit pas encore :
- le format de sérialisation de l'état Showdown ;
- les garanties de compatibilité entre versions du simulateur ;
- la fréquence ou le déclencheur des snapshots ;
- le journal des commandes déjà résolues ;
- le comportement si le processus Node.js redémarre ;
- la procédure de reprise si l'état est illisible ou issu d'une version incompatible.

**À définir :** un format d'état versionné, une politique de snapshots/journal et une règle d'arrêt sûre. Si une session ne peut pas être restaurée sans ambiguïté, elle ne doit pas reprendre sur un état inventé ni produire des récompenses contradictoires.

### CR-03 — RNG et reproductibilité

La matrice traite les dégâts, effets et résultats comme dépendant du simulateur, mais le contrat ne spécifie pas le traitement du générateur aléatoire.

**À définir :**
- source d'aléatoire utilisée par le simulateur ;
- état/seed conservé pour chaque session ;
- moment auquel l'aléatoire est consommé ;
- protection contre une nouvelle résolution qui consommerait une seconde valeur ;
- stratégie de diagnostic/rejeu sans révéler à l'avance des informations cachées aux joueurs.

Un simple identifiant de commande ne suffit pas à garantir une reprise identique si l'état RNG n'est pas restauré.

### CR-04 — Idempotence de bout en bout

Le contrat impose des identifiants stables et une réponse consultable, mais la frontière de déduplication entre client, orchestrateur, simulateur et domaine de profil reste à préciser.

**À définir :**
- portée et durée de conservation des operation_id, command_id et result_id ;
- comportement pour un même ID avec un payload différent ;
- stockage durable de l'accusé de commande avant/après résolution ;
- réponse retournée à une répétition après timeout ;
- déduplication des événements diffusés ;
- commit unique des récompenses et effets de campagne.

Règle obligatoire : même identifiant + même contenu = résultat logique déjà connu ; même identifiant + contenu différent = rejet explicite. Une répétition ne doit jamais faire avancer le combat une seconde fois.

### CR-05 — Validation des commandes et actions légales

Le contrat prévoit une validation stricte, sans définir l'autorité qui décide qu'une action est légale dans le contexte de la rencontre.

**À définir :**
- validation du participant et de son tour ;
- action disponible, PP, statut, cible, remplacement et délai ;
- format et ruleset autorisés pour la rencontre ;
- interdictions particulières (Dominant, sac, fuite, capture, transformations) ;
- rejet des options non prévues, notamment Téracristallisation ;
- version des équipes et données de combat utilisées à l'initialisation.

L'adaptateur ne doit pas accepter une action uniquement parce que le protocole Showdown peut la représenter. Les règles Sunset Arise sont la source d'autorité.

### CR-06 — Validation et scellement du résultat

Le contrat exige un résultat structuré et une validation du domaine de profil, mais il faut préciser les éléments qui rendent un résultat acceptable.

**À définir :**
- association exacte au battle_id, participants et profils autorisés ;
- séquence terminale et état de fin ;
- versions de règles, simulateur, données et adaptateur ;
- identifiant de résultat unique ;
- statut de session non expirée/non annulée ;
- provenance de la réponse du service de combat ;
- calcul serveur des récompenses, EXP, EV, monnaies et conséquences ;
- statut de commit persistant et consultation après perte d'accusé.

Le domaine de profil doit recalculer ou vérifier les conséquences à partir d'un résultat validé ; il ne doit pas faire confiance à un montant de récompense fourni par le client. Le simulateur ne doit pas être autorisé à écrire lui-même les profils.

### CR-07 — Contrat de version et de données

La matrice épingle un SHA de snapshot Showdown, mais le contrat interservices ne décrit pas encore une politique complète de compatibilité.

**À définir :**
- version du simulateur et SHA exact ;
- version du Battle Engine Adapter ;
- version du ruleset Sunset Arise ;
- version du Pokédex/données de combat ;
- version du contrat réseau ;
- règles de compatibilité entre client et serveur ;
- procédure de mise à niveau et traitement des combats en cours.

Une mise à jour du simulateur ou des données ne doit pas modifier le comportement d'une session déjà initialisée. Le build de production doit être reproductible à partir des versions consignées.

### CR-08 — Temps réel, file et délais

Le contrat avertit à juste titre contre un appel HTTP synchrone à chaque tick Nakama. Il ne fixe pas encore le mécanisme de transport/ordonnancement.

**À définir avant choix :**
- modèle commande/réponse asynchrone ;
- ordre strict des commandes par session ;
- limites de file et stratégie de surcharge ;
- délais de décision et de résolution ;
- backpressure et comportement si le service est lent ;
- reprise après perte d'événement ;
- distinction entre événements rejouables et notifications éphémères.

Aucun transport précis (HTTP, WebSocket, file ou autre) n'est choisi par cette revue.

### CR-09 — Données cachées, observations et IA

La matrice IA demande que l'adversaire n'utilise pas d'informations interdites. Le contrat n'explique pas encore comment l'état complet du combat est séparé des observations transmises à chaque participant ou à l'IA.

**À définir :**
- état complet réservé à l'autorité ;
- vue de chaque participant ;
- données masquées (équipe adverse, choix, objets, informations non révélées) ;
- observation autorisée pour l'IA ;
- événements filtrés par destinataire ;
- interdiction d'exposer les seeds RNG, états privés ou informations de l'autre profil.

Cette séparation est aussi importante pour les combats contre IA que pour les combats en ligne.

### CR-10 — Tests de conformité du simulateur

La matrice propose des cas de référence, mais il n'existe pas encore de corpus contractuel exhaustif reliant chaque règle B1–B8 à des entrées et résultats attendus.

**À préparer avant POC :**
- cas de référence simples/doubles ;
- ordre des actions, priorités et changements ;
- calculs de dégâts, arrondis et effets ;
- statuts, météo, terrains, capacités et objets retenus ;
- capture Gen V distincte du système de capture directe ;
- sac consommant l'action ;
- règles Dominants et Primas l'Arena ;
- Méga-Évolution et Primo-Résurgence ;
- refus explicite des mécanismes exclus ;
- tests de rejeu, reprise et commit au plus une fois.

Le corpus devra être dérivé des décisions approuvées et ne doit pas inventer des règles en attente.

## 4. Points de cohérence à revalider dans les spécifications de jeu

1. **Niveaux adaptatifs des Primas l'Arena :** la matrice Showdown écrit les cinq premiers Pokémon à min(100, N + 2) et le sixième à min(100, N + 3). Cette formule doit être recoupée avec la décision finale approuvée par le propriétaire avant toute implémentation. La matrice de compatibilité ne doit pas devenir à elle seule la source de vérité.
2. **Multi Exp :** exprimer sans ambiguïté que le Pokémon actif reçoit 100 % de l'EXP prévue et que 60 % de ce montant est réparti entre les cinq Pokémon non combattants lorsque l'objet est actif, selon les conditions d'attribution décidées. Le terme « enveloppe 60 % » ne doit pas être interprété comme 60 % supplémentaires par Pokémon.
3. **Capture :** maintenir deux chemins isolés : formule de capture en combat inspirée de la Gen V et capture directe hors combat avec sa formule Sunset Arise. Une règle ne doit pas hériter implicitement de l'autre.
4. **Dominants :** les interdictions de capture, fuite et soins, les immunités et le boost à 50 % doivent être des règles de rencontre contrôlées côté autorité, pas seulement des options de format.
5. **Méga/Primo :** valider les formes, restrictions d'usage et ordre d'événements dans le ruleset Sunset Arise ; ne pas présumer qu'un format Showdown standard les active toutes ensemble.
6. **B7 :** garder les compositions et rencontres concrètes bloquées jusqu'au scénario/Pokédex du propriétaire.

Ces points sont des contrôles de cohérence, pas des décisions nouvelles.

## 5. Matrice de responsabilités cible — sans choix physique définitif

| Responsabilité | Autorité logique requise | Limite |
|---|---|---|
| Identité, compte et autorisation de profil | Backend/domaine d'identité | Jamais le client ni le simulateur |
| Admission et règles d'accès au match | Orchestrateur autorisé | Ne duplique pas la simulation |
| État vivant et séquencement du combat | Un Battle Authority unique par session | Un seul propriétaire effectif, emplacement physique encore à décider |
| Résolution tactique | Simulateur derrière l'adaptateur | Ne modifie pas les données persistantes du profil |
| Validation des règles Sunset Arise | Ruleset/adaptateur serveur | Ne dépend pas des options arbitraires du client |
| Affichage et commandes tactiles | Client GDevelop | Aucune autorité sur l'issue |
| Récompenses et persistance | Domaine de profil | Commit idempotent au plus une fois |
| Présence sociale | Service de présence | Aucune permission implicite sur la campagne |
| Sauvegarde et reprise | Domaine de persistance et propriétaire de session | Pas d'écrasement silencieux |

Cette table fixe des responsabilités logiques, pas le choix entre Nakama, service Node.js ou autre service pour les héberger.

## 6. Ordre documentaire recommandé avant toute expérimentation

1. Arbitrer le propriétaire unique de l'état vivant du combat.
2. Définir le cycle de vie de session et la politique de snapshot/journal/reprise.
3. Définir le contrat d'idempotence des commandes, événements et résultats.
4. Définir la gestion RNG et la version exacte du ruleset/données.
5. Définir les schémas d'observation et les informations cachées.
6. Construire le corpus de cas de référence à partir des règles approuvées B1–B8.
7. Vérifier les garanties Nakama et du stockage pour le commit final.
8. Seulement ensuite, proposer au propriétaire un périmètre de POC séparé.

Aucune étape de cette liste n'autorise implicitement l'étape suivante.

## 7. Portes bloquantes et statut

| Porte | Condition pour être franchie | Statut |
|---|---|---|
| G1 — Règles B1–B8 | Sources approuvées, ambiguïtés résolues, B7 alimenté quand disponible | Partiellement documentée ; B7 bloquée |
| G2 — Runtime | Environnement Node.js exact et versions épinglées | Non vérifié en pratique |
| G3 — Autorité | Propriétaire unique de l'état vivant décidé | Ouvert |
| G4 — Reprise/RNG | Sérialisation, RNG, journal et restauration spécifiés | Ouvert |
| G5 — Contrat | Schémas, séquences, idempotence et erreurs versionnés | Conceptuel seulement |
| G6 — Résultat | Validation et commit de profil au plus une fois démontrables | À vérifier via matrice Nakama |
| G7 — Sécurité | Authentification interservices, vues filtrées, anti-rejeu et secrets | À concevoir et vérifier |
| G8 — POC | GO spécifique, environnement isolé, critères et retour arrière | Non autorisé |

## 8. Conclusion

La matrice B1–B8 et le contrat interservices racontent la même architecture logique, mais il manque encore des contrats essentiels pour passer à une implémentation fiable. Les priorités sont l'autorité unique, la récupération exacte de l'état, le RNG, l'idempotence de bout en bout, la validation des actions et le commit des conséquences.

**Statut final :** revue croisée rédigée ; aucune incompatibilité fondamentale démontrée entre la piste Showdown séparée et le contrat conceptuel ; plusieurs garanties critiques restent ouvertes. Showdown n'est pas validé ni définitivement sélectionné. Aucun code, POC, test, intégration ou déploiement n'a été exécuté ou autorisé.


## 9. Addendum de statut — revue P2.10 du 21 décembre 2026

Cette revue Showdown est la revue initiale des lacunes conceptuelles. Depuis sa rédaction, `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` a développé les réponses documentaires CR-01 à CR-10, et `BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md` ainsi que `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` fournissent un premier corpus de cas/fixtures. Pour connaître l'état courant, lire `P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md` et non déduire l'avancement de la seule photographie historique des portes G1–G8 ci-dessus.

Réconciliations importantes :
- BA-07 : la formule des niveaux Primas n'est plus en attente d'arbitrage ; B1 §§5.1, 5.3 et 9 porte déjà l'approbation propriétaire du 20 décembre 2026. Fixtures N=97–100 publiées.
- BA-06 : partiellement avancé ; fixtures B1/B4 source-dérivées publiées, mais B2/B3/B5/B6/B7/B8 et les cas génériques restent à compléter.
- B4 : les principes de Multi Exp sont distincts des propositions d'arrondi, de `s=1`, d'admissibilité niveau 100 et des K.-O. sans auteur identifiable ; ces dernières restent à valider.
- Autorité serveur : le modèle reste une recommandation soumise à l'arbitrage propriétaire ; le contrat exige une autorité logique unique par `battle_id`, mais ne choisit pas le composant physique.

Cet addendum ne signifie pas que Showdown a été sélectionné, que ses capacités de sérialisation/RNG sont prouvées, ou que les portes techniques sont franchies. Aucun POC, test, benchmark ou intégration n'a été effectué.
