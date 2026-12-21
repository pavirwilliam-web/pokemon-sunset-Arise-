# Nouvelle mission IA2 — Revue indépendante du contrat d'autorisation Identité/Profils

**Projet :** Pokémon Sunset Arise  
**Date d'autorisation du propriétaire :** 21 décembre 2026  
**Intervenant :** IA numéro 2 / Lia numéro deux  
**Statut :** AUTORISÉE — nouvelle mission ponctuelle, distincte des missions 17 à 28.  
**Nature :** revue documentaire indépendante uniquement.

## 1. Pourquoi cette mission

Une mission précédente de revue Battle Authority existe déjà et son rapport a été remis :
- Mission : `docs/coordination/IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW_MISSION.md`
- Rapport livré : `docs/architecture/IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW.md`

Cette mission est nouvelle et porte sur l'identité, les comptes, les profils et les sauvegardes. Elle ne remplace pas la mission 16, ne clôt pas les missions 17 à 28 et ne les active pas.

## 2. Objectif

Examiner de façon critique le nouveau contrat `docs/architecture/IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` et vérifier qu'il est cohérent avec les règles déjà établies pour les comptes communs Web/Android, les trois profils maximum, les installations, les sessions et les sauvegardes cloud.

L'objectif est d'identifier les omissions, contradictions, ambiguïtés et garanties impossibles à démontrer au seul niveau documentaire. Ne pas choisir de fournisseur ni inventer de politique qui relève du propriétaire.

## 3. Documents à lire

Lire les versions actuelles de :
- `docs/architecture/IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` (document principal) ;
- `docs/architecture/IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` ;
- `docs/architecture/CLIENT_SERVICE_CONTRACTS.md` ;
- `docs/architecture/PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` ;
- `docs/architecture/DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` ;
- `docs/architecture/REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` ;
- `docs/architecture/ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` ;
- `docs/architecture/ARCHITECTURE_PHASE_WORKPLAN.md`.

Si un chemin n'existe pas sur la branche courante, le signaler sans le remplacer par une supposition. Citer les versions/commits consultés. Les documents sources sont en lecture seule.

## 4. Vérifications attendues

### A. Cohérence des identités et propriétaires
- Vérifier la séparation compte, profil, installation, session d'authentification et session sociale/de jeu.
- Vérifier que le profil ne peut pas être transféré ou ciblé par simple falsification d'identifiant.
- Vérifier que les règles d'autorisation sont cohérentes pour Web et Android.
- Rechercher les chemins d'accès indirects via invitation, présence, reconnexion ou opérations interservices.

### B. Quota et cycle de vie des profils
- Vérifier la limite de trois profils actifs et le traitement des créations concurrentes.
- Examiner les états supprimé, archivé, en récupération et suppression différée.
- Vérifier que renommage, suppression, restauration et changement d'appareil ne touchent pas les profils voisins.
- Signaler les décisions que le contrat laisse correctement ouvertes et celles qui sont dangereusement implicites.

### C. Sessions, installations et révocation
- Examiner expiration, renouvellement, rotation, réutilisation, révocation et propagation entre services.
- Vérifier que la révocation d'une installation ne supprime pas le compte ou les profils.
- Identifier les garanties impossibles à établir sans choix technique ou preuve pratique.
- Examiner les risques de session persistante sur navigateur partagé ou appareil perdu, sans imposer une solution fournisseur.

### D. Sauvegardes et synchronisation
- Vérifier que chaque lecture/écriture de sauvegarde est autorisée au regard du compte et du profil propriétaire.
- Vérifier la cohérence entre autorisation au point d'effet, révision parente, concurrence, idempotence et restauration.
- Rechercher les risques d'écrasement, de rejeu, de confusion de profil et d'accès croisé.
- Contrôler la séparation entre présence sociale et données privées de campagne.

### E. Traçabilité des menaces
- Pour chaque menace ID du modèle de sécurité, identifier la clause du contrat qui la traite, ou signaler l'absence.
- Examiner les cas ID-AUTH-01 à ID-CONC-01 : couverture documentaire, préconditions, résultat attendu et preuve future.
- Proposer les cas supplémentaires nécessaires sans prétendre les avoir exécutés.

## 5. Livrable obligatoire

Créer uniquement :
`docs/architecture/IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW.md`

Le rapport doit contenir :
1. verdict global : cohérent / cohérent avec réserves / insuffisant ;
2. résumé exécutif ;
3. constats classés bloquant / majeur / mineur / observation ;
4. pour chaque constat : ID, fichier/section, preuve précise, conséquence et correction proposée ;
5. tableau de couverture des menaces ID et des cas ID-AUTH-01 à ID-CONC-01 ;
6. contradictions entre contrats, avec références croisées ;
7. décisions qui exigent l'arbitrage du propriétaire ;
8. preuves pratiques qui seront nécessaires ultérieurement ;
9. liste des fichiers et versions/commits examinés ;
10. déclaration claire des éléments non testés.

Chaque constat doit s'appuyer sur une clause ou un extrait précis. Ne pas réécrire les documents sources.

## 6. Fichier autorisé et interdictions

**Seul fichier que Lia numéro deux peut créer/modifier :**
- `docs/architecture/IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW.md`

Tous les documents cités en §3 sont en lecture seule.

Interdictions :
- ne modifier aucun contrat ou document source ;
- ne modifier aucun autre fichier du dépôt ;
- aucun code, script, prototype, service, intégration ou déploiement ;
- aucun POC, test d'exécution, benchmark ou test de charge ;
- ne pas configurer de fournisseur d'identité ou de backend ;
- ne pas inventer les décisions ouvertes et ne pas déclarer l'architecture techniquement validée ;
- ne pas modifier ni clore la mission 16 ;
- ne pas lancer les missions 17 à 28.

## 7. Consigne de démarrage et de fin

1. Ouvrir d'abord ce fichier de mission depuis le dépôt exact : `pavirwilliam-web/pokemon-sunset-Arise-`.
2. Vérifier les chemins des documents source et leurs versions actuelles.
3. Si le rapport cible existe déjà ou si une autre IA le modifie, ne pas l'écraser : signaler le conflit.
4. Produire le rapport uniquement dans le chemin autorisé.
5. À la fin, communiquer le chemin, le commit, le lien GitHub, le verdict et les constats bloquants/majeurs.
6. **Après remise du rapport, arrêter le travail et attendre une nouvelle instruction.**

## 8. Autorisation

Le propriétaire a donné son accord dans la conversation du 21 décembre 2026 pour attribuer à Lia numéro deux une nouvelle mission, parce que la mission précédente n'était pas retrouvée de son côté. Cette note est la référence à ouvrir. L'autorisation porte exclusivement sur la revue documentaire définie ci-dessus.

**Cette mission ne constitue pas un GO pour coder, tester, intégrer, déployer ou lancer les missions 17 à 28.**
