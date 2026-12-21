# Mission ponctuelle IA2 — Revue indépendante du contrat détaillé Battle Authority

**Projet :** Pokémon Sunset Arise  
**Date d'autorisation du propriétaire :** 21 décembre 2026  
**Intervenant :** IA numéro 2 / Lia numéro deux  
**Statut :** AUTORISÉE — instruction consignée dans GitHub ; démarrage après lecture de cette note.  
**Nature :** audit documentaire indépendant uniquement.

## 1. Objectif

Effectuer une revue critique indépendante du nouveau document `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md`. L'objectif est de vérifier que le contrat est suffisamment cohérent, complet, testable et raccordé aux documents voisins pour être soumis à une revue d'architecture, sans prétendre qu'il est techniquement validé.

Cette mission est ponctuelle et **hors de la séquence des missions 17 à 28**. Elle ne remplace pas la mission 16, ne la déclare pas terminée et ne lève pas son blocage. Les missions 17 à 28 restent inactives jusqu'à la correction et à la validation indépendante de la mission 16, puis à un GO global distinct du propriétaire.

## 2. Documents à lire

Lire les versions actuelles de :
- `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md` ;
- `docs/architecture/BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` ;
- `docs/architecture/BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md` ;
- `docs/architecture/SHOWDOWN_CONTRACT_CROSS_REVIEW.md` ;
- `docs/architecture/DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` ;
- `docs/architecture/PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` ;
- `docs/architecture/NAKAMA_VALIDATION_MATRIX.md` ;
- `docs/architecture/TECHNICAL_REQUIREMENTS_MATRIX.md` ;
- `docs/battle/SHOWDOWN_B1_B8_COMPATIBILITY_MATRIX.md` ;
- les spécifications B1 à B8 uniquement dans la mesure nécessaire pour contrôler la fidélité des règles déjà décidées.

Les documents de ChatGPT sont en lecture seule. Si un fichier a changé depuis le début de la mission, citer la version ou le commit consulté.

## 3. Vérifications attendues

### A. Cohérence interne du contrat
- Repérer les transitions d'état manquantes, impossibles ou contradictoires.
- Vérifier l'unicité de l'autorité, le fencing et le traitement des propriétaires expirés.
- Vérifier que les séquences, commandes idempotentes, journal, snapshots et reprises forment un protocole cohérent.
- Rechercher les fenêtres de course : acceptation/écriture durable, résolution/crash, résultat/commit, double consommateur, reconnexion et expiration.
- Vérifier que le modèle RNG permet réellement une reprise sûre et signaler toute hypothèse non démontrée.
- Vérifier la séparation état complet / observations joueur / observations IA.
- Examiner si les erreurs et accusés de réception permettent de distinguer reçu, accepté, résolu et durable.

### B. Cohérence interdocuments
- Comparer responsabilités et frontières avec le contrat interservices et la matrice de domaines.
- Vérifier la cohérence du commit de résultat avec le cycle de vie des profils et la persistance.
- Identifier les champs ou garanties exigés d'un document mais absents d'un autre.
- Signaler les doubles autorités, responsabilités orphelines ou garanties supposées à tort fournies par Nakama/Showdown.
- Ne pas proposer de nouveau fournisseur ou transport par préférence personnelle.

### C. Fidélité aux règles du jeu
- Vérifier que le contrat ne transforme pas les règles B1–B8.
- Vérifier la séparation capture en combat / capture directe hors combat.
- Contrôler les restrictions Dominants, Primas l'Arena, objets, EXP/EV, Méga-Évolution et Primo-Résurgence, ainsi que l'interdiction de Téracristallisation.
- Relever explicitement les ambiguïtés de niveaux des champions et Multi Exp sans inventer de résolution.
- Respecter le blocage B7 tant que scénario et Pokédex régional ne sont pas remis.

### D. Qualité des critères de conformité
- Pour CR-01 à CR-10, vérifier qu'il existe une clause, un cas de test futur et une preuve attendue.
- Identifier les cas de panne/concurrence qui manquent.
- Distinguer les critères documentaires de ceux qui exigent un POC ou un test réel.
- Vérifier que les cas de test n'impliquent pas de modifier les assets, règles ou services.

## 4. Livrable obligatoire

Créer uniquement le rapport :
`docs/architecture/IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW.md`

Le rapport doit contenir :
1. verdict global : cohérent / cohérent avec réserves / insuffisant ;
2. résumé exécutif des risques ;
3. tableau des constats avec identifiant, gravité (bloquant / majeur / mineur / observation), section/fichier concerné, preuve précise, conséquence et correction proposée ;
4. tableau CR-01 à CR-10 : couvert, partiel ou absent, avec références ;
5. ambiguïtés de règles qui exigent l'arbitrage du propriétaire ;
6. corrections documentaires recommandées par priorité ;
7. éléments qui ne peuvent être tranchés qu'avec une preuve pratique ;
8. fichiers consultés, versions/commits et sources externes éventuellement utilisées ;
9. déclaration explicite de ce qui n'a pas été testé.

Chaque constat doit être démontré par une référence précise à une section ou un extrait. Éviter les remarques générales non reliées à une preuve. Ne pas réécrire le contrat source.

## 5. Fichiers autorisés et interdictions

**Seul fichier que l'IA2 peut créer/modifier :**
- `docs/architecture/IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW.md`

**Lecture seule :** tous les documents sources listés en §2.

Interdictions :
- ne modifier aucun document d'architecture de ChatGPT ;
- ne modifier aucun fichier de `docs/battle/` ;
- ne modifier aucun asset, données de jeu, règles, scénario ou Pokédex ;
- aucun code, script, prototype, service, intégration ou déploiement ;
- aucun POC, test d'exécution, benchmark ou test de charge ;
- ne pas déclarer Showdown, Nakama ou GDevelop techniquement validé ;
- ne pas clore la mission 16 et ne pas lancer les missions 17 à 28.

## 6. Coordination et arrêt

Avant de commencer, vérifier qu'aucune autre IA ne modifie le fichier de rapport cible. Si le fichier existe déjà ou est en cours de modification, s'arrêter et signaler le conflit.

Après remise du rapport, fournir à ChatGPT :
- le chemin du rapport ;
- le commit et son lien ;
- les constats bloquants/majeurs ;
- les limites de la revue ;
- les points qui demandent une décision du propriétaire.

**Après remise, arrêter le travail et attendre une nouvelle instruction.** Ne pas enchaîner spontanément sur une autre mission.

## 7. GO et portée

Le propriétaire a explicitement demandé le 21 décembre 2026 de donner une mission à IA2 pendant que ChatGPT poursuit son propre travail. Cette instruction autorise cette revue documentaire précise, sans second GO pour commencer après lecture de la présente note. Elle ne constitue pas une autorisation de développement, de POC, de test pratique ou d'activation des missions 17 à 28.
