# Matrice de validation du backend Nakama — Pokémon Sunset Arise

**Date :** 21 décembre 2026  
**Statut :** matrice de vérification documentaire et de préparation des preuves ; Nakama reste une référence provisoire, non validée techniquement, non configurée et non testée.  
**Dépendances :** TECHNICAL_REQUIREMENTS_MATRIX.md, ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md, PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md, CLIENT_SERVICE_CONTRACTS.md, IA2_MULTIPLAYER_FEASIBILITY_AUDIT.md, BATTLE_SERVICE_INTERSERVICE_CONTRACT.md.  
**Limite :** aucun compte, serveur, service, SDK, prototype, code, POC, test ou déploiement n'est créé par ce document.

## 1. Objectif et règle de lecture

Cette matrice transforme les exigences NET-01 à NET-16 en contrôles ciblés du candidat Nakama. Elle ne suppose pas que Nakama satisfait automatiquement une exigence parce qu'il expose une primitive portant un nom similaire.

Chaque exigence doit être évaluée selon quatre niveaux distincts :

1. **Capacité native documentée :** fonctionnalité officielle du serveur ou du SDK, avec version et limites identifiées.
2. **Configuration requise :** paramètre, permission, stockage, match handler ou service à activer et sécuriser.
3. **Logique métier spécifique :** code Sunset Arise nécessaire pour appliquer les règles de profil, sauvegarde, échange, combat ou présence.
4. **Preuve pratique :** essai reproductible sur un environnement autorisé, avec résultat et artefacts observables.

Une capacité documentée ne vaut pas preuve de fonctionnement du projet. Tous les statuts de la matrice commencent à **À vérifier** pour les garanties spécifiques à Nakama.

## 2. Invariants non négociables

- Un compte commun fonctionne depuis le navigateur et l'APK Android.
- Un compte possède au maximum trois profils de campagne indépendants.
- Les identifiants de compte, profil, installation et session sont distincts et opaques.
- La progression d'un profil est versionnée ; aucun conflit n'est résolu par écrasement silencieux.
- Une opération persistante rejouée ne crée ni doublon, ni perte, ni double récompense.
- Un échange de Pokémon est une transaction métier tout-ou-rien.
- Un résultat compétitif en ligne est validé par une autorité serveur unique.
- La Présence parallèle ne partage que les données sociales explicitement autorisées ; les campagnes restent isolées.
- Une déconnexion ne détruit pas une sauvegarde valide et ne transforme pas une opération incertaine en échec supposé.
- Les secrets administrateur et les clés privilégiées ne sont jamais embarqués dans les clients Web ou Android.

## 3. Matrice NET-01 à NET-16

| ID | Capacité / garantie à vérifier dans Nakama | Logique Sunset Arise à prévoir | Preuve documentaire à recueillir | Critère d'acceptation futur | Statut initial |
|---|---|---|---|---|---|
| NET-01 | Authentification et sessions compatibles Web/Android ; liaison/récupération d'identité ; renouvellement et révocation | Contrat d'identité commun, récupération, association d'identités sans doublons | Documentation officielle serveur et SDK Web/Android, flux pris en charge, gestion des jetons et limites | Un compte créé sur une plateforme se reconnecte sur l'autre ; révocation et récupération conformes | À vérifier |
| NET-02 | Contrôle serveur atomique d'une limite de trois profils actifs par compte | Création/suppression/renommage, identifiants opaques, vérification compte-profil | Modèle de stockage, permissions, garanties de concurrence et validation serveur | Deux créations concurrentes alors qu'il existe déjà deux profils ne produisent jamais quatre profils actifs | À vérifier |
| NET-03 | Stockage et récupération d'état de profil sur plusieurs appareils | Révisions cloud, métadonnées de version, curseur de synchronisation, comparaison local/cloud | Documentation du stockage, lecture/écriture serveur, limites de taille, pagination et comportement multi-appareil | Un profil retrouve sa dernière révision valide sur un second appareil sans mélange avec un autre profil | À vérifier |
| NET-04 | Contrôle de version/concurrence et préservation de la dernière sauvegarde valide | Promotion atomique d'une révision, contrôle de parent, intégrité, restauration et conflits explicites | Garanties de version conditionnelle, atomicité des écritures, transactions et stockage de gros objets | Un upload tronqué, obsolète ou concurrent ne remplace jamais la tête cloud valide ; les états divergents restent récupérables | À vérifier |
| NET-05 | Exécution serveur fiable d'opérations modifiant les données de deux joueurs | Réservation, validation des offres, confirmations, commit tout-ou-rien, journal et reprise idempotente | Capacités transactionnelles officielles ; atomicité réelle entre deux profils ; limites et stratégie externe éventuelle | À chaque point d'interruption, les deux Pokémon restent inchangés ou l'échange complet est commis une seule fois | À vérifier |
| NET-06 | Sessions/matchs autoritaires, validation des actions, état de session, délais, abandon et reconnexion | Autorité unique, versions des règles/équipes, commandes ordonnées, état de reprise, validation du résultat et commit unique | Documentation match handler/runtime, cycle de vie des matchs, stockage d'état, tick/latence, reconnexion et limites d'exécution | Aucun client n'impose le résultat ; reconnexion sur l'état faisant autorité ; récompenses appliquées au plus une fois | À vérifier |
| NET-07 | Compatibilité avec un hôte Android sur réseau local | Découverte et transport Wi-Fi distincts du backend Internet ; droits locaux limités | Documentation Nakama sur les limites du mode local/offline et séparation avec les services Android natifs | Une session Wi-Fi locale peut être jointe sans dépendance non documentée à Nakama ; identité et campagne restent protégées | À vérifier / capacité Nakama non présumée |
| NET-08 | Aucune compatibilité Bluetooth présumée | Étude Android Bluetooth distincte, permissions et découverte ; compatibilité navigateur séparée | Documentation Android et éventuelles limites Nakama ; preuve distincte pour navigateur | Bluetooth retenu seulement si APK↔APK fonctionne sur appareils cibles ; aucune promesse APK↔navigateur sans preuve | À vérifier / capacité Nakama non présumée |
| NET-09 | Présence temps réel et synchronisation d'un état social minimal | Session sociale, avatar public, zone/position autorisée, emote, heartbeat et expiration | Documentation officielle présence, matchs/groupes, messages temps réel, capacité et nettoyage des sessions | Avatars autorisés visibles ; présence expirée après déconnexion ; aucun état privé exposé | À vérifier |
| NET-10 | Isolation des profils et des données de campagne dans toutes les API/matchs | Autorisation compte-profil à chaque commande ; séparation des contextes | Documentation permissions serveur, stockage, RPC, match state et identité des appelants | Un participant ne peut ni lire ni modifier l'inventaire, les Pokémon, les quêtes ou la sauvegarde d'un autre profil | À vérifier |
| NET-11 | Isolation des interactions narratives malgré la présence partagée | Interactions de campagne résolues dans le profil de l'acteur ; avatar distant purement social | Documentation des données transmises dans les matchs/présences et validation serveur | Visiteur et hôte se voient ; PNJ, dialogues, événements, rencontres et quêtes restent propres à chaque campagne | À vérifier |
| NET-12 | Contrôle d'accès des actions sociales explicitement communes | Liste blanche, consentement pour échange/défi/invitation, révocation et blocage | Documentation groupes, invitations, amis/blocages, messages et contrôles d'accès | Aucune action non autorisée diffusée ou exécutée ; refus et retrait d'accès appliqués côté service | À vérifier |
| NET-13 | Authentification, autorisation, communications protégées et protection anti-rejeu | Contrôle serveur, secrets interservices, validation de schéma, limites de débit, journalisation minimale et clés d'idempotence | Documentation officielle sécurité, runtime, permissions, secrets, RPC, stockage et rate limiting | Aucun secret privilégié dans le client ; requêtes non autorisées/rejouées refusées ; opérations sensibles traçables sans fuite de jetons | À vérifier |
| NET-14 | Reprise après déconnexion, expiration et résultat incertain | Machine d'état des opérations, identifiants idempotents, statut consultable, délais et compensation si nécessaire | Documentation callbacks de déconnexion, cycle de vie des matchs, persistance de session et reprise | Rejouer une requête après timeout renvoie le même résultat logique et ne double pas l'effet métier | À vérifier |
| NET-15 | Contrôles de confidentialité et cycle de vie des données | Visibilité minimale, blocage, révocation, export/suppression, rétention des journaux et présence éphémère | Documentation export/suppression, comptes, stockage, présence, journaux, sauvegardes et régions | Un utilisateur ne voit que les données permises ; révocation effective ; export/suppression réalisables et documentés | À vérifier |
| NET-16 | SDK et contrats communs aux clients Web/Android | Adaptateurs de plateforme, versionnement des contrats, erreurs normalisées et compatibilité de version | Documentation SDK, versions supportées, transports, limites navigateur et Android | Les deux clients exécutent les mêmes opérations métier sans duplication des règles ni différence d'autorité | À vérifier |

## 4. Contrôles transversaux propres au candidat Nakama

### 4.1 Runtime et frontière Showdown

Le runtime TypeScript Nakama n'est pas un runtime Node.js général. Le contrat interservices existant indique que les dépendances Node.js de Pokémon Showdown ne doivent pas être supposées exécutables directement dans le runtime Nakama. Si Showdown reste candidat, il faut vérifier séparément :

- l'environnement d'exécution exact supporté par chaque composant ;
- la séparation entre Nakama, orchestrateur de combat et éventuel service Node.js ;
- l'authentification service-à-service, la validation des messages et la rotation des secrets ;
- la propriété unique de l'état vivant d'un match ;
- le transport asynchrone, les timeouts, la reprise et l'idempotence du commit final.

Référence interne : BATTLE_SERVICE_INTERSERVICE_CONTRACT.md. Cette matrice ne certifie pas la compatibilité de Showdown ni le modèle d'autorité final.

### 4.2 Stockage et transactions

Ne pas assimiler « stockage disponible » à « transaction métier atomique disponible ». Il faut vérifier précisément :

- contrôle de version conditionnel et comportement en écriture concurrente ;
- atomicité mono-enregistrement et multi-enregistrements ;
- transactions entre profils de joueurs différents ;
- limites de taille et stratégie de stockage des gros instantanés ;
- cohérence entre stockage de session, stockage durable et éventuel stockage externe ;
- sauvegarde, restauration, export, suppression et rétention ;
- comportement d'une opération si le serveur tombe avant ou après son commit.

Si les garanties nécessaires ne sont pas natives, la matrice doit identifier le code serveur ou la base/service externe requis. Ne jamais répartir une transaction d'échange en écritures client indépendantes.

### 4.3 Présence et isolation

La présence est un flux social éphémère, pas un miroir du monde privé. Le payload partagé doit être une liste blanche explicite. Les API d'accès aux profils et aux données de campagne doivent vérifier compte, profil, session et autorisation à chaque opération ; l'appartenance à une session sociale ne donne aucun droit sur la campagne d'un autre joueur.

### 4.4 Exploitation et coûts

Avant toute sélection définitive, relever et dater :

- options d'hébergement géré et auto-hébergé ;
- régions disponibles et latence attendue pour les joueurs ciblés ;
- limites de connexions simultanées, messages, stockage et bande passante ;
- sauvegarde/restauration, mise à jour et observabilité ;
- coûts fixes et variables, quotas, dépassements et conditions de sortie ;
- maintenance, mises à niveau, export des données et risque de dépendance fournisseur.

Aucun tarif ou plafond n'est présumé dans cette matrice.

## 5. Comparateurs et règle de décision

Nakama est le backend de référence provisoire approuvé, mais l'audit IA2 multijoueur a également identifié Supabase et Firebase comme candidats de comparaison selon les fonctions. La comparaison ne doit pas opposer des produits sur une simple liste de fonctionnalités : elle doit mesurer les garanties requises.

| Domaine | Nakama (référence provisoire) | Supabase / PostgreSQL | Firebase | Règle de décision |
|---|---|---|---|---|
| Identité Web/Android | À vérifier | Capacités Auth documentées dans l'audit IA2 ; parcours projet non testé | Capacités Auth documentées dans l'audit IA2 ; parcours projet non testé | Parcours commun, récupération, révocation et sécurité |
| Trois profils | Logique métier et atomicité à prouver | Contrainte/transaction à concevoir | Transaction/service serveur à concevoir | Jamais de quatrième profil en concurrence |
| Sauvegardes versionnées | Versionnement et atomicité à vérifier | PostgreSQL et transactions ; synchronisation offline à construire | Firestore offline avec limites de conflit ; transactions RTDB en attente non persistées après redémarrage | Préserver les révisions et traiter les conflits explicitement |
| Échanges atomiques | Transaction multi-profils à vérifier | Transactions PostgreSQL disponibles ; logique métier à construire | Modèle transactionnel serveur à démontrer | Commit tout-ou-rien et idempotence |
| Temps réel / présence | Primitives de présence/match à vérifier | Realtime disponible ; modèle d'autorité à construire | Realtime Database et mécanismes de présence documentés | Liste blanche, expiration et isolation stricte |
| Combat autoritaire | Match/runtime et frontières interservices à vérifier | Service de combat spécifique requis | Service de combat spécifique requis | Résultat validé par une autorité unique ; conformité B1–B8 séparée |
| Offline | À vérifier ; campagne locale reste une responsabilité client | Pas de synchronisation offline complète automatique | Offline documenté, mais conflits last-write-wins/transactions à considérer | Aucune perte de progression ni écrasement aveugle |
| Réseau local Android | Hors présomption ; service local distinct | Hors présomption ; service local distinct | Hors présomption ; service local distinct | Wi-Fi local et Bluetooth évalués indépendamment |

**Aucune comparaison n'est conclue ici.** Les éléments Supabase/Firebase sont repris de l'audit IA2 multijoueur ; les capacités Nakama doivent être vérifiées à partir de la documentation officielle correspondant à une version choisie.

## 6. Dossier de preuves à constituer avant POC

Pour chaque ligne NET, conserver :

1. URL exacte de la documentation officielle et date de consultation ;
2. version du serveur, du SDK et de la documentation ;
3. description de la capacité native et de ses limites ;
4. distinction entre configuration, code spécifique et service externe ;
5. schéma/contrat concerné et politique de sécurité ;
6. coûts, quotas, régions, dépendances et modalités de sortie ;
7. statut normalisé : confirmé documentairement, partiel, non vérifié, absent ou contradictoire ;
8. essai futur correspondant, critère d'acceptation, preuve attendue et GO requis.

### 6.1 Portes documentaires

- **D1 — Identité :** NET-01/02, sécurité des jetons, récupération et limite atomique des profils.
- **D2 — Persistance :** NET-03/04, versionnement, conflits, restauration et intégrité.
- **D3 — Transactions :** NET-05, atomicité entre deux profils, idempotence et reprise.
- **D4 — Temps réel :** NET-06/09/12/14, autorité, présence, session et déconnexion.
- **D5 — Isolation/sécurité :** NET-10/11/13/15, contrôles d'accès, confidentialité et suppression.
- **D6 — Plateformes/exploitation :** NET-07/08/16, SDK, Web/Android, réseau local, hébergement, coûts et maintenance.

Aucune porte documentaire n'est réputée franchie tant que les sources officielles et limites de version ne sont pas consignées.

## 7. POC futurs — non autorisés et non exécutés

| POC | Scénario futur | Réussite attendue |
|---|---|---|
| NAK-POC-01 | Créer un compte Web puis connexion Android, puis inversement ; lier/récupérer/révoquer une session | Même compte, aucune duplication d'identité, récupération et révocation conformes |
| NAK-POC-02 | Créer les profils 1, 2, 3 puis lancer deux créations concurrentes | Trois profils maximum, contrôle atomique côté service |
| NAK-POC-03 | Synchroniser un profil entre deux appareils, interrompre upload/download, reprendre | Dernière révision valide préservée, reprise sans doublon |
| NAK-POC-04 | Provoquer une divergence hors ligne sur deux appareils | Deux états préservés, conflit explicite, aucun écrasement silencieux |
| NAK-POC-05 | Échange entre deux profils avec coupure avant/après chaque étape | Échange tout-ou-rien, au plus une fois, aucune duplication/perte |
| NAK-POC-06 | Lancer un combat, déconnecter un participant et reprendre ; soumettre un faux résultat client | Autorité unique, reconnexion définie, faux résultat refusé, récompense au plus une fois |
| NAK-POC-07 | Rejoindre une présence partagée et tenter de lire/modifier campagne d'autrui | Avatar visible ; données privées inaccessibles ; actions de campagne isolées |
| NAK-POC-08 | Tester invitations, blocage, révocation, expiration et charge de présence | Seules actions consenties ; présence éphémère et contrôlée |
| NAK-POC-09 | Tester sécurité des RPC, permissions stockage, rejeu, secrets et limites de débit | Accès non autorisés refusés ; aucun secret client ; opérations sensibles protégées |
| NAK-POC-10 | Évaluer hôte Android Wi-Fi local et Bluetooth séparément | Interopérabilité démontrée sur appareils définis ; aucune dépendance Internet cachée |

Tous les POC ci-dessus sont **préparés uniquement**. Leur exécution exige une autorisation spécifique du propriétaire, un environnement de test approuvé, des critères mesurables et une politique de suppression des données d'essai.

## 8. Arbitrages réservés au propriétaire

- conserver Nakama ou choisir un comparateur ;
- hébergement géré ou auto-hébergé ;
- budget, région, quotas et nombre de joueurs simultanés ;
- disponibilité hors ligne et politique de conflit ;
- politique de confidentialité, visibilité sociale, rétention, export et suppression ;
- inclusion éventuelle du Bluetooth ;
- modèle final d'autorité des combats et topologie de service.

## 9. Conclusion

Nakama reste une **référence provisoire à instruire**, pas une solution validée. Les exigences NET-01 à NET-16 sont des obligations du projet ; leur satisfaction dépendra d'un mélange éventuel de capacités natives, de configuration, de logique serveur spécifique et de services externes.

Les risques les plus sensibles à démontrer sont :

1. atomicité de la limite de trois profils ;
2. versionnement et promotion atomique des sauvegardes ;
3. transaction d'échange entre deux profils ;
4. autorité de combat et frontière avec le runtime Node.js de Showdown ;
5. isolation de Présence parallèle côté serveur ;
6. reprise idempotente après déconnexion ;
7. coût, hébergement, maintenance et portabilité des données.

**État final de cette matrice :** exigences et preuves futures structurées ; capacités Nakama non encore certifiées ; aucun choix final, code, configuration, test, POC, achat ou déploiement autorisé.
