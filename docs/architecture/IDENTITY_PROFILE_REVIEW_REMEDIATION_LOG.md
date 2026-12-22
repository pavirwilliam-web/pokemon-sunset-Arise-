# Journal de réconciliation — revue IA2 Identité / Profils

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Sous-étape :** P2.07 — Identité, comptes, profils et autorisations  
**Rapport source :** [IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW.md](IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW.md)  
**Contrat principal :** [IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md](IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md)  
**Spécification complémentaire :** [ACCOUNT_RECOVERY_AND_IDENTITY_LINKING_FLOW.md](ACCOUNT_RECOVERY_AND_IDENTITY_LINKING_FLOW.md)  
**Nature :** réconciliation documentaire uniquement ; aucun test, code ou configuration d'identité.

## 1. Résultat de la réconciliation

Le rapport IA2 ne relevait pas de contradiction fondamentale, mais identifiait des réserves importantes. Les principales réserves sont maintenant traduites en exigences contractuelles plus précises. Les choix qui relèvent du propriétaire restent ouverts et ne sont pas remplacés par des valeurs inventées.

P2.07 reste ouverte : la revue doit encore être relue après correction, les arbitrages propriétaire doivent être collectés, et les contrats dépendants doivent être réconciliés.

## 2. Suivi des constats

| ID | Réserve IA2 | Traitement actuel | Statut |
|---|---|---|---|
| IDP-REV-01 | Liaison d'identité/nouvel appareil sans preuve renforcée, notification ni révocation claire. | Contrat §4.5 : preuve récente/renforcée, confirmation indépendante lorsque disponible, notification, état PENDING et voie d'annulation/révocation. | **Traité documentairement — facteurs/canaux à arbitrer** |
| IDP-REV-02 | Anti-énumération et limitation de débit insuffisantes. | Contrat §§4.1 et 6 : réponses observables résistantes à l'énumération et contrôles anti-abus/limitation de débit, sans seuil arbitraire. | **Traité documentairement — seuils à arbitrer/mesurer** |
| IDP-REV-03 | Course révocation/opération en vol non tranchée. | Contrat §5.1 : révocation linéarisée au commit durable de l'époque ; opérations non commises revérifient l'autorisation ; commits antérieurs restent consultables ; étapes de saga revérifient l'époque. | **Traité conceptuellement — mécanisme physique à définir** |
| IDP-REV-04 | Accès opérateur/support trop générique. | Contrat §7 : accès just-in-time, temporaire, dossier/ressource limitée, motif, audit, revue et procédure d'urgence à arbitrer. | **Traité documentairement — politique support à arbitrer** |
| IDP-REV-05 | Politique de version minimale/refus des clients obsolètes absente. | Contrat §9 : politique de version minimale par opération sensible et parcours de mise à niveau/récupération ajoutés comme décision ouverte. | **Exigence ajoutée — seuils/calendrier à arbitrer** |
| IDP-REV-06 | États supprimé/archivé/récupération et quota des trois profils ambigus. | Contrat §9 : table de comptabilisation obligatoire ; aucune libération de place implicite ; décision explicite requise. | **En attente du propriétaire** |
| IDP-REV-07 | Protection des journaux et preuves d'audit incomplètes. | Contrat §7 : schéma minimal d'audit, minimisation/pseudonymisation, intégrité, accès journalisés et revue. | **Traité documentairement — rétention à arbitrer** |
| IDP-REV-08 | Récupération de compte et parcours de secours peu explicites. | Spécification dédiée ACCOUNT_RECOVERY_AND_IDENTITY_LINKING_FLOW.md : états, preuves, challenges, anti-rejeu, notifications, révocation, support et cas futurs. | **Documenté conceptuellement — facteurs et délais à arbitrer** |
| IDP-REV-09 | Portée d'idempotence et préconditions par opération à harmoniser. | Contrat §5.2 ajoute une matrice par opération (création/renommage/suppression profil, liaison, installation, session, sauvegarde, récupération), avec clé, précondition, répétition et conflit. Les durées de rétention restent à arbitrer. | **Traité conceptuellement — rétention à arbitrer** |
| IDP-REV-10 | Chaîne de livraison/build hors du contrat identité. | Conservé comme risque transversal P2.14/contrôles de livraison ; pas dupliqué dans le contrat d'identité. | **Hors P2.07 — suivi transversal requis** |
| IDP-REV-11 | Sécurité Wi-Fi/Bluetooth local hors périmètre. | Maintenu dans P2.12/P2.14, avec revue séparée avant validation locale. | **Hors P2.07 — suivi P2.12/P2.14** |

## 3. Arbitrages à demander au propriétaire

1. Facteurs de récupération autorisés et niveau de preuve renforcée pour l'ajout d'un appareil ou la liaison d'identité.
2. Canaux de notification et éventuel délai de sécurité en cas de récupération à risque.
3. Politique de révocation des sessions/installations lors d'une récupération terminée.
4. Périmètre de support, approbation, durée et éventuelle procédure d'urgence.
5. Version minimale client par opération sensible et calendrier de dépréciation.
6. États de profil qui consomment une place parmi les trois et moment exact où une place est libérée.
7. Durée de rétention des statuts d'idempotence, journaux et preuves de récupération.
8. Seuils de limitation de débit/anti-abus, à choisir après définition des parcours et mesure.

Aucune de ces valeurs n'est décidée dans le présent journal.

## 4. Revue croisée encore nécessaire

Avant de clore P2.07 :
- relire le contrat corrigé contre CLIENT_SERVICE_CONTRACTS.md §§15 et 26 ;
- relire contre ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md et PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md ;
- compléter la matrice opération → clé d'idempotence → précondition/version → statut consultable → rétention ;
- mettre à jour le registre de décisions propriétaire avec les arbitrages réellement requis ;
- réexaminer les IDP-REV-01 à IDP-REV-09 après intégration des changements.

## 5. Limites

Les ajouts sont conceptuels. Aucun fournisseur d'identité, facteur, jeton, durée, seuil, base, API ou protocole n'est choisi. Aucun test d'intrusion, test de concurrence, audit dynamique, POC, configuration, code ou déploiement n'a été réalisé. Les contrôles pratiques SEC-ID-01 à SEC-ID-10 nécessitent un GO distinct.


## 6. Revue croisée des contrats dépendants — 21 décembre 2026

La revue [P2_07_IDENTITY_PROFILE_CROSS_REVIEW.md](P2_07_IDENTITY_PROFILE_CROSS_REVIEW.md) a comparé le contrat identité/profils au flux de récupération/liaison, aux contrats client/services §§15.1–15.2 et 26.1–26.6, au modèle compte/profil, à la persistance, à la traçabilité NET/SAVE et au modèle de menaces.

**Résultat :** aucun conflit normatif matériel n'a été détecté sur la séparation compte/profil/installation/session, la propriété des profils, le quota atomique, la liaison en attente, la récupération, la linéarisation de révocation, l'anti-énumération, le support, la compatibilité client et la minimisation des journaux.

**Réserves maintenues :**
- DEC-32 à DEC-39 restent des arbitrages du propriétaire ; aucun facteur, canal, seuil, délai, politique support, version minimale ou durée de rétention n'est choisi.
- La matrice d'idempotence doit encore être consolidée en un contrat commun couvrant pour chaque opération la clé, l'identité canonique de charge, la précondition/version, le statut durable consultable, le comportement de conflit et la rétention.
- La propagation physique/fencing de révocation reste à concevoir après les choix d'architecture pertinents.
- SEC-ID-01 à SEC-ID-10 restent des validations futures, non exécutées et soumises à un GO pratique distinct.

**État P2.07 :** revue croisée documentaire terminée ; sous-étape toujours ouverte. La clôture n'est pas proposée tant que les décisions propriétaire et la consolidation idempotence/statut/rétention ne sont pas traitées.

Aucun code, configuration, test, POC ou validation pratique n'a été effectué.

## 7. Consolidation idempotence/statut/rétention et brief propriétaire — 21 décembre 2026

Le contrat `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` §5.2 a été étendu pour réunir, par famille d'opérations, la clé d'idempotence, l'identité canonique de la charge, la précondition/contrôle de version, le statut durable consultable, le comportement de répétition, le traitement des conflits et la catégorie de rétention. Les familles couvertes sont : création/renommage/suppression de profil, liaison/déliaison d'identité, installation, session, promotion/restauration de sauvegarde et récupération de compte.

Les statuts sont référencés aux contrats de domaine existants lorsqu'ils sont déjà documentés ; les représentations exactes encore absentes sont signalées comme à harmoniser, sans créer de schéma d'API. Les durées restent ouvertes sous DEC-39 (et DEC-46 pour la fenêtre de déduplication/reprise des sauvegardes). Aucune durée ni fenêtre n'a été inventée.

Le brief groupé `IDENTITY_PROFILE_OWNER_DECISION_BRIEF.md` présente DEC-32 à DEC-39 avec leur état documentaire et la décision exacte attendue du propriétaire. Il ne constitue pas une approbation et n'altère pas le registre des décisions.

**État actualisé :** la tâche documentaire de consolidation de la matrice est réalisée. P2.07 reste ouverte en attente des arbitrages DEC-32 à DEC-39, de la conception physique de propagation/fencing de révocation et d'une nouvelle revue croisée après décisions. SEC-ID-01 à SEC-ID-10 et ID-DEL-01 à ID-DEL-09 restent des vérifications futures non exécutées. Aucun code, configuration, POC ou test pratique n'a été effectué.



## 8. Relecture ciblée après consolidation de la matrice — 22 décembre 2026

La matrice du contrat identité/profils §5.2 a été relue contre les contrats client/services §§15.1–15.4, 26.1–26.6 et 27, ainsi que le flux de récupération/liaison §§2–9.

**Avancée vérifiée :** la tâche de consolidation signalée comme restante dans la revue croisée est désormais réalisée et réexaminée. Les familles création/renommage/suppression de profil, liaison/déliaison, installation, session, promotion/restauration de sauvegarde et récupération disposent chacune d'une clé stable, d'une identité canonique de charge, de préconditions, d'un statut durable conceptuel, d'une règle de répétition/conflit et d'une catégorie de rétention.

**Résultat de la relecture :** aucune contradiction normative matérielle n'a été relevée avec les contrats client/services. Le principe de reprise avec le même identifiant, l'absence de conclusion à partir d'un simple timeout, le refus d'une charge différente sous la même clé et le caractère à usage unique/lié à l'opération du challenge de récupération sont cohérents.

**Réserves restantes :**
- les schémas exacts de réponse et l'interface commune de consultation de statut ne sont pas définis ;
- DEC-32 à DEC-39 restent des décisions propriétaire ; DEC-46 doit être coordonnée avec DEC-39 ;
- la propagation/fencing physique des révocations et le modèle concret de credentials restent à concevoir ;
- SEC-ID-01 à SEC-ID-20 et ID-DEL-01 à ID-DEL-09 ne sont pas exécutés.

**État P2.07 :** jalon documentaire supplémentaire réalisé ; sous-étape toujours ouverte. Aucun fournisseur, facteur, seuil, délai, schéma API, stockage, protocole ou mécanisme physique n'a été choisi. Aucun code, test, POC ou validation pratique n'a été effectué.
