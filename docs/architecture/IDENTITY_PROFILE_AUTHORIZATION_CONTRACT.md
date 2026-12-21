# Contrat conceptuel d'identité et d'autorisation des comptes et profils

**Projet :** Pokémon Sunset Arise  
**Statut :** proposition documentaire — non implémentée, non testée et non approuvée comme conception technique définitive.  
**Portée :** règles d'identité, d'autorisation, de propriété des profils, d'installations et de sessions pour les clients Web et Android.  
**Dépendances :** `CLIENT_SERVICE_CONTRACTS.md`, `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`, `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md`.

## 1. Objectif et vocabulaire

Ce contrat fixe les garanties métier minimales qui doivent rester vraies quelle que soit la technologie d'identité ou de stockage retenue.

- **Compte** : identité principale du joueur, commune au navigateur et à Android.
- **Profil** : partie indépendante appartenant à un seul compte ; maximum de trois profils actifs par compte.
- **Installation** : instance cliente enregistrée (navigateur ou installation Android), révocable indépendamment du compte et des profils.
- **Session d'authentification** : contexte temporaire établissant que le client agit au nom d'un compte.
- **Session de jeu/sociale** : contexte de présence, d'échange ou de combat ; elle ne remplace jamais l'authentification du compte.
- **Opération sensible** : action qui crée, supprime, restaure, transfère ou modifie durablement des données, des droits ou des ressources.

Les identifiants sont opaques. Un nom affiché, un identifiant de profil fourni par le client ou une présence sociale ne constitue jamais une preuve de propriété.

## 2. Invariants obligatoires

1. Un compte authentifié ne peut accéder qu'à ses propres profils, sauf accès interne strictement autorisé et audité.
2. Un profil appartient à un seul compte. Son propriétaire ne peut pas être changé par une simple mise à jour de métadonnées.
3. Un compte possède au maximum trois profils actifs ; le quota est contrôlé atomiquement par l'autorité Profil.
4. Les identifiants de compte, profil, installation et session sont distincts et non interchangeables.
5. Une session expirée, révoquée ou invalide ne permet aucune nouvelle opération protégée.
6. La révocation d'une installation ou d'une session ne supprime ni le compte ni ses profils.
7. La suppression d'un profil ne modifie jamais les autres profils du compte.
8. Les opérations sensibles vérifient l'autorisation au moment de leur effet durable, pas seulement à l'ouverture de l'écran ou à la création de la requête.
9. Le client ne choisit jamais lui-même son rôle, son propriétaire, ses permissions ou le résultat d'une vérification d'accès.
10. La présence sociale et les sessions de jeu ne donnent aucun accès implicite aux sauvegardes, équipes, inventaires ou données privées de campagne.

## 3. Matrice d'autorisation conceptuelle

| Acteur | Ressource | Accès autorisé | Interdit |
|---|---|---|---|
| Client non authentifié | Parcours public de création/connexion/récupération | Opérations publiques limitées | Lire ou modifier compte, profil ou sauvegarde |
| Compte authentifié | Ses propres métadonnées de compte | Lire et modifier les champs autorisés | Modifier les identifiants internes ou les preuves de sécurité |
| Compte authentifié | Ses profils | Lister, créer dans la limite, renommer, demander suppression | Accéder aux profils d'un autre compte |
| Session valide liée au compte | Un profil de ce compte sélectionné | Lire/écrire selon les droits et règles du service | Changer le propriétaire ou contourner le quota |
| Installation enregistrée | Son propre état d'association | Consulter ses métadonnées et demander sa révocation | Révoquer arbitrairement une autre installation |
| Session sociale | Données publiques explicitement autorisées | Présence et interactions sociales de la session | Lire campagne, sauvegarde, équipe, PC, inventaire ou monnaie |
| Opérateur interne autorisé | Ressource selon fonction et motif | Accès limité, contrôlé, journalisé et révisable | Accès général non justifié ou invisible |

Cette matrice exprime les permissions métier. Les rôles techniques, scopes et mécanismes de délégation restent à définir.

## 4. Contrôles par opération

### 4.1 Création de compte et ouverture de session

- Vérifier la preuve d'authentification avec le mécanisme retenu.
- Ne jamais révéler si une adresse ou un identifiant est déjà enregistré au-delà des réponses publiques décidées ; les réponses observables des parcours publics doivent être résistantes à l'énumération.
- Appliquer des contrôles anti-abus et de limitation de débit aux parcours de connexion, récupération, vérification et liaison ; les seuils, fenêtres et mécanismes restent à arbitrer et mesurer.
- Créer un contexte de session associé au compte authentifié, à l'installation et au contexte client minimal nécessaire.
- Ne jamais accepter un `account_id` envoyé par le client comme preuve d'identité.
- Ne pas inclure de secret d'authentification dans les journaux, erreurs, URL ou données analytiques.

### 4.2 Sélection et accès à un profil

Chaque lecture ou écriture de profil doit vérifier côté service :
1. la validité de la session ;
2. l'identité du compte portée par cette session ;
3. l'existence du profil ciblé ;
4. l'appartenance du profil à ce compte ;
5. le droit correspondant à l'opération ;
6. l'état du profil (actif, suppression en cours, supprimé ou récupération autorisée).

Un identifiant de profil deviné, copié depuis un autre appareil ou reçu via une invitation sociale ne contourne aucune de ces vérifications.

### 4.3 Création et quota des profils

- La création doit être atomique vis-à-vis du quota de trois profils actifs.
- Deux créations concurrentes ne peuvent pas faire dépasser le quota.
- Une réponse perdue suivie d'une répétition avec le même identifiant d'opération ne crée pas un doublon.
- Les profils supprimés, archivés ou en récupération doivent être comptabilisés selon une politique explicite à définir ; le service ne doit pas interpréter silencieusement leur statut pour libérer une place.
- Le nom de profil n'est ni unique à l'échelle globale ni un identifiant d'autorisation.

### 4.4 Renommage et suppression

- Le renommage exige une session valide et la propriété vérifiée ; il ne change pas l'identifiant du profil.
- La suppression exige une confirmation explicite liée au profil ciblé et à une opération identifiable.
- La suppression doit être idempotente et ne doit jamais cibler plusieurs profils par défaut.
- La période de récupération, la rétention et l'effacement définitif restent à arbitrer.
- Une suppression en cours doit bloquer les écritures ordinaires incompatibles.

### 4.5 Installations et révocation

- Une installation est associée à un compte après authentification réussie et validation explicite de la liaison.
- Toute liaison/déliaison d'identité ou association d'un nouvel appareil exige une preuve récente du contrôle du compte, renforcée par un facteur ou une confirmation indépendante lorsque disponible ; une session persistante seule ne suffit pas pour une opération sensible.
- Le titulaire reçoit une notification de sécurité par un canal déjà vérifié lorsque cela est possible, et dispose d'un parcours pour annuler/révoquer une liaison non reconnue.
- La liaison reste en état en attente tant que les confirmations requises ne sont pas terminées ; aucune nouvelle identité ou installation ne devient un moyen d'accès actif avant cette transition.
- Le compte peut consulter des métadonnées minimales de ses installations et demander la révocation d'une installation autorisée.
- Une révocation doit empêcher l'installation concernée d'ouvrir de nouvelles sessions protégées ; l'invalidation des sessions déjà émises suit la règle de linéarisation de la section 5 et une propagation contrôlée.
- Une installation révoquée ne peut pas supprimer ou réinitialiser les profils.
- L'identifiant d'installation ne constitue pas à lui seul un facteur d'authentification.
- Le niveau de preuve renforcée, les canaux de confirmation et les exceptions de récupération restent à arbitrer par le propriétaire.

### 4.6 Sessions et renouvellement

- Les sessions ont une durée de validité et un état contrôlé par le service.
- Le renouvellement ne peut être accepté qu'à partir d'une preuve de renouvellement valide et non révoquée.
- La rotation, la détection de réutilisation, l'expiration, la révocation et la propagation entre services doivent être spécifiées avant implémentation.
- Une révocation possède une version/époque ou un état d'autorité monotone consulté au point d'effet des opérations sensibles ; un cache client ou un jeton non revérifié ne peut prolonger un droit révoqué.
- Les erreurs d'authentification ne doivent pas divulguer de secrets ni d'informations internes.
- Les délais chiffrés de propagation, les durées de session et les garanties hors ligne restent des décisions ouvertes.

## 5. Concurrence, répétition et changement d'état

Toute commande qui modifie durablement un compte, un profil ou une installation doit inclure conceptuellement :
- une identité d'opération stable pour la déduplication ;
- le compte et la ressource ciblés ;
- la version de contrat ;
- une précondition de version ou d'état lorsque nécessaire ;
- le résultat explicite et corrélable.

Le service doit vérifier les droits et les préconditions au point d'effet. Une répétition ne doit pas exécuter deux fois la même mutation. Une modification concurrente doit être rejetée ou signalée comme conflit ; elle ne doit pas écraser silencieusement un état plus récent.

### 5.1 Point de linéarisation entre révocation et opérations en cours

- La révocation devient effective au point durable où l'autorité de session/installation enregistre le nouvel état ou la nouvelle époque de révocation.
- Toute opération protégée qui n'a pas encore franchi son point de commit durable doit revérifier l'état d'autorisation immédiatement avant son effet irréversible. Si la révocation est déjà effective, l'opération est rejetée ou arrêtée avant cet effet.
- Une opération dont le commit durable a été validé avant la révocation reste commise ; elle ne doit pas être rejouée ni annulée implicitement. Son statut doit rester consultable.
- Pour une opération multi-domaines/saga, chaque étape durable vérifie l'époque d'autorisation ; après révocation, aucune nouvelle étape protégée ne peut être lancée. Une procédure de reprise/compensation documentée traite l'opération partielle sans recréer le droit révoqué.
- Le propriétaire logique de la ressource décide du commit final ; la propagation technique de l'époque et les garanties transactionnelles sont définies en P2/P4, sans seuil de délai inventé.


### 5.2 Matrice d'idempotence et de préconditions par opération

| Opération | Clé d'idempotence | Identité canonique de la charge | Précondition/contrôle de version | Statut durable consultable | Répétition identique | Conflit ou état différent | Rétention |
|---|---|---|---|---|---|---|---|
| Création de profil | Identifiant d'opération stable fourni pour la demande | Compte cible + type d'opération + paramètres de création autorisés | Compte authentifié ; quota atomique ; état de compte autorisé | Résultat de création lié à la clé ; champs publics exacts à harmoniser avec le contrat client/services | Retourner le profil/résultat déjà créé sans créer de doublon | Rejeter si la même clé porte une charge différente ou si le quota n'est plus disponible | DEC-39 ; durée non fixée |
| Renommage de profil | Identifiant d'opération stable | Compte + profil immuable ciblé + nouveau nom normalisé | Propriété du profil et version courante attendue | Résultat de renommage lié à la clé ; représentation exacte à harmoniser | Retourner le résultat déjà enregistré | Rejeter comme conflit si la version a changé ; ne pas écraser un renommage concurrent | DEC-39 ; durée non fixée |
| Suppression de profil | Identifiant d'opération stable | Compte + profil immuable + portée/confirmation + empreinte canonique | Propriété, cible immuable, confirmation et état de profil attendu | Statuts publics de suppression §12.4, sans exposer l'état interne | Retourner l'état de suppression déjà enregistré | Rejeter une demande contradictoire ; ne pas supprimer un autre profil | DEC-39/DEL-04 ; durée non fixée |
| Liaison/déliaison d'identité | Identifiant d'opération stable lié à l'identité cible | Compte + identité externe cible + action + portée de confirmation | Preuve récente, confirmation requise et état de liaison attendu | Statut PENDING/ACTIVE/REVOKED du flux de liaison | Retourner le statut PENDING/ACTIVE/REVOKED déjà enregistré | Rejeter si l'identité cible ou le payload diffère ; ne pas activer une liaison non confirmée | DEC-39 ; durée non fixée |
| Ajout/révocation d'installation | Identifiant d'opération stable lié à l'installation | Compte + installation immuable + action demandée | Session valide, preuve/confirmation requise, époque d'autorisation courante | État d'association/révocation de l'installation | Retourner le statut déjà enregistré | Rejeter une transition incompatible ou un état d'autorisation périmé | DEC-39 ; durée non fixée |
| Renouvellement/révocation de session | Identifiant d'opération stable lié à la session et à la preuve | Compte + session + action + référence de preuve sans journaliser le secret | Session/credential courant non révoqué ; version/époque attendue | Statut de session/renouvellement lié à la clé ; champs de réponse à harmoniser | Retourner le statut de renouvellement/révocation existant | Rejeter la réutilisation d'une preuve consommée ou d'une époque périmée | DEC-39 ; durée non fixée |
| Promotion/restauration de sauvegarde | Identifiant d'opération stable | Compte + profil + lignée cible + révision candidate/empreinte + révision parente attendue | Compte/profil/lignée autorisés ; révision parente égale à la tête courante ; version attendue | Statut de promotion/restauration de Synchronisation/Sauvegarde | Retourner la promotion déjà commise | Rejeter un parent obsolète ou un conflit de lignée ; ne jamais déplacer silencieusement la tête vers le passé | DEC-39/DEC-46 ; durée/fenêtre non fixée |
| Récupération de compte | Identifiant d'opération stable de récupération | Compte ciblé + parcours/action + identifiant de challenge et portée ; aucun secret brut | Challenge valide, non expiré/non consommé, lié au compte et à l'opération | États du flux de récupération, dont COMPLETED/EXPIRED/CANCELLED/REJECTED | Retourner le même état de récupération | Rejeter challenge rejoué, expiré ou lié à une autre opération | DEC-39 ; durée non fixée |

Règles transversales :
- L'identifiant d'opération est associé au type d'opération, au compte/ressource ciblés et à une empreinte canonique du payload ; même identifiant + même empreinte retourne le résultat existant, même identifiant + empreinte différente est un conflit.
- La clé doit rester consultable pendant toute la fenêtre où une répétition/reprise est autorisée. La durée exacte de rétention, distincte selon le risque et le coût de chaque opération, est un arbitrage propriétaire.
- Une réponse perdue ne justifie pas de créer une nouvelle opération : le client consulte le statut de la clé initiale.
- Les opérations multi-domaines conservent un statut durable par étape et une règle de reprise/compensation ; l'idempotence d'une étape ne doit pas être confondue avec l'atomicité de l'ensemble.
- Les préconditions et l'autorisation sont revérifiées au point d'effet durable ; une précondition satisfaite lors de l'ouverture de l'écran ne vaut pas autorisation au moment du commit.

## 6. Erreurs et réponses minimales

Les réponses doivent distinguer, sans fuite d'information :
- authentification absente ou invalide ;
- session expirée ou révoquée ;
- ressource inexistante ou non accessible ;
- opération interdite ;
- conflit de version/état ;
- quota atteint ;
- confirmation requise ;
- opération déjà traitée ;
- indisponibilité temporaire.

Pour les parcours publics, les cas « identifiant inexistant », « identifiant existant mais preuve invalide » et « compte temporairement limité » ne doivent pas permettre une énumération par différence de contenu, de code public ou d'effet secondaire observable. Une limitation de débit/anti-abus doit compléter l'uniformité des réponses. Les mécanismes et seuils restent à définir sans imposer de blocage permanent du compte qui pourrait être détourné en déni de service.

## 7. Journalisation et confidentialité

- Journaliser les événements de sécurité nécessaires : ouverture/fermeture de session, renouvellement, révocation, liaison/déliaison d'identité, ajout/révocation d'installation, refus d'accès, changement de profil et opérations administratives.
- Associer les événements à un identifiant d'acteur/service, des identifiants de compte/profil minimisés ou pseudonymisés selon le besoin, l'opération, la décision, le motif, la corrélation et l'horodatage serveur.
- Ne jamais journaliser mots de passe, jetons, secrets de renouvellement, preuves d'authentification, sauvegardes complètes ou contenus privés de campagne.
- Restreindre l'accès aux journaux, définir leur rétention et protéger leur intégrité contre l'altération/suppression ; les accès aux journaux sont eux-mêmes journalisés et révisables.
- Les accès de support sont just-in-time, temporaires, limités à un dossier et à une ressource, motivés et audités ; aucun accès permanent général aux profils/sauvegardes n'est implicite. Tout accès au contenu privé requiert une politique et un arbitrage explicites du propriétaire ; une procédure d'urgence éventuelle doit être limitée, alertée et revue.
- Éviter de placer des données privées de campagne dans les événements de présence ou les diagnostics clients.

## 8. Cas de contrôle à couvrir avant validation pratique

| ID | Scénario | Résultat exigé |
|---|---|---|
| ID-AUTH-01 | Requête sans session valide vers un profil | Refus sans divulgation de données |
| ID-AUTH-02 | Compte A demande le profil du compte B | Refus équivalent à une ressource non accessible |
| ID-AUTH-03 | Client falsifie le compte ou le propriétaire dans la charge utile | Identité issue de la session, champs falsifiés ignorés ou rejetés |
| ID-PROF-01 | Trois profils actifs puis tentative de quatrième création | Refus atomique |
| ID-PROF-02 | Deux créations concurrentes alors qu'il reste une place | Une seule création acceptée |
| ID-PROF-03 | Même création répétée avec le même identifiant d'opération | Un seul profil créé |
| ID-PROF-04 | Suppression d'un profil | Les autres profils restent inchangés |
| ID-SESS-01 | Utilisation d'une session révoquée | Refus selon la garantie de propagation définie |
| ID-SESS-02 | Installation révoquée tente une nouvelle session | Refus |
| ID-PRIV-01 | Session de présence demande une donnée de campagne | Aucune donnée privée retournée |
| ID-CONC-01 | Deux modifications concurrentes d'un même profil | Conflit explicite ou sérialisation cohérente, jamais écrasement silencieux |

Ces cas sont des exigences de validation futures, pas des tests exécutés.

## 9. Décisions toujours ouvertes

1. Fournisseur et méthode d'identité (mot de passe, fournisseur tiers, passkeys ou combinaison).
2. Politique de récupération de compte, facteurs de récupération, preuves, délais, notifications et révocation des sessions existantes.
3. Niveau exact de preuve renforcée pour liaison/déliaison d'identité et ajout d'appareil, canaux de confirmation et exceptions.
4. Durées de session, renouvellement, rotation, seuils anti-abus et délai maximal de propagation de révocation.
5. Modèle de rôles internes, périmètre de support, approbation, durée d'accès et politique break-glass.
6. Version minimale client/contrat par opération sensible, fenêtre de dépréciation et parcours de mise à niveau ; les opérations de récupération doivent rester explicitement cadrées.
7. Politique de suppression, archivage, récupération et rétention des profils.
8. Table de comptabilisation du quota : quels états consomment une place parmi les trois et à quel état exact une place est libérée ; aucune libération implicite n'est permise.
9. Mécanismes techniques de concurrence, transactions, époque de révocation et durée de conservation des statuts d'idempotence.
10. Politique hors ligne : opérations autorisées localement et revalidation à la reconnexion.
11. Protection des données, export et suppression du compte selon les obligations applicables.

Aucun fournisseur, protocole, stockage, format de jeton ou durée chiffrée n'est sélectionné ici.

## 10. État et limites

Le contrat rend explicites les règles d'autorisation et les cas de validation attendus pour les comptes, profils, installations et sessions. Il complète les contrats clients et persistance sans les remplacer.

**Non réalisé :** implémentation, configuration d'identité, schéma physique, API définitive, POC, test de sécurité, test de concurrence, audit externe ou déploiement.  
**Prérequis restant :** revue de cohérence avec les contrats existants, arbitrage des politiques ouvertes, puis autorisation distincte avant toute validation pratique.


## 11. Complément documentaire après revue IA2 — 21 décembre 2026

La récupération de compte, la liaison/déliaison d'identité et l'ajout d'une installation sont détaillés dans [ACCOUNT_RECOVERY_AND_IDENTITY_LINKING_FLOW.md](ACCOUNT_RECOVERY_AND_IDENTITY_LINKING_FLOW.md).

Les réserves IDP-REV-01 à IDP-REV-07 et IDP-REV-09 ont été traduites en exigences conceptuelles plus explicites dans les sections 4.1, 4.5, 4.6, 5.1, 6, 7 et 9 : preuve récente pour liaison sensible, anti-énumération et limitation de débit, linéarisation révocation/opérations en vol, support temporaire et audité, compatibilité client par opération, politique explicite de quota/cycle de vie, journalisation minimisée et matrice d'idempotence à compléter. IDP-REV-08 reste à traiter dans une spécification dédiée de récupération ; IDP-REV-10 demeure un risque transversal de chaîne de livraison ; IDP-REV-11 relève de la sécurité locale Android, hors de ce contrat.

Ces ajouts n'arbitrent pas les choix réservés au propriétaire : fournisseur d'identité, facteurs exacts, seuils, politique de support, versions minimales, cycle de vie/quota et rétention restent ouverts. Aucun test, audit dynamique ou implémentation n'a été réalisé.


## 12. Contrat de suppression — autorisation, transition d'état et statut durable

Le contrat client/services §27 définit la présentation et la coordination interservices. La présente section précise l'autorité Profil et les contrôles d'autorisation de la suppression. Le cycle détaillé et les limites de rétention restent dans `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md`.

### 12.1 Préconditions d'une demande

Une demande de suppression de profil n'est recevable que si l'autorité confirme :
1. une session authentifiée et valide pour le compte demandeur ;
2. l'appartenance du profil cible à ce compte ;
3. un identifiant de profil opaque unique et immuable, non remplacé par un nom affiché ;
4. une confirmation explicite portant sur cette cible et cette portée ;
5. un identifiant d'opération stable, associé à une empreinte canonique de la demande ;
6. un état de profil compatible avec la transition, ou une demande répétée identique déjà enregistrée.

La suppression de compte exige un parcours distinct, une confirmation de portée compte et l'inventaire des ressources de compte. Elle ne peut pas être déduite d'une suppression de profil ou d'une révocation d'installation.

### 12.2 États d'autorisation du profil

Les états candidats `ACTIVE`, `DELETE_REQUESTED`, `DELETION_FENCED`, `DELETION_PENDING`, `DELETED` et `RETENTION_EXCEPTION` sont définis dans le document de cycle de suppression. Pour l'autorisation, la règle minimale proposée est :

| État logique | Lecture privée | Mutation de campagne | Consultation du statut de suppression |
|---|---|---|---|
| `ACTIVE` | Selon droits habituels | Selon droits habituels | Autorisée au propriétaire |
| `DELETE_REQUESTED` | Selon politique de transition à approuver ; ne pas ouvrir de nouveau droit | Nouvelle mutation ordinaire refusée dès le fencing ; avant fencing, comportement à arbitrer | Autorisée au propriétaire |
| `DELETION_FENCED` | Refusée pour le jeu ordinaire ; statut minimal seulement | Refusée | Autorisée au propriétaire |
| `DELETION_PENDING` | Refusée pour le jeu ordinaire | Refusée | Autorisée au propriétaire |
| `DELETED` | Refusée ; aucun contenu privé retourné | Refusée | Statut minimal conservé selon politique |
| `RETENTION_EXCEPTION` | Refusée pour le jeu ; accès interne restreint selon finalité approuvée | Refusée | Statut minimal autorisé au propriétaire |

La distinction entre `DELETE_REQUESTED` et `DELETION_FENCED` doit être définie sans fenêtre d'écriture ambiguë dans le mécanisme final. Une fois le fencing effectif, aucun client ni service ne peut utiliser une ancienne session ou une ancienne copie locale pour créer une mutation de campagne.

### 12.3 Vérification au point d'effet durable

Toute mutation durable de compte/profil doit vérifier à nouveau :
- état courant et appartenance de la ressource ;
- autorisation/session et éventuelle époque de révocation ;
- absence de fencing de suppression incompatible ;
- identifiant d'opération et empreinte canonique ;
- précondition de version/état attendue ;
- statut du commit déjà enregistré.

Cette vérification est nécessaire pour création/renommage, promotion/restauration, import, migration, récompense de campagne et tout autre effet persistant. Les domaines échange et combat restent propriétaires de leurs transactions ; ils confirment si l'effet a été commis avant fencing et ne réécrivent pas rétroactivement un commit valide.

### 12.4 Statut et idempotence de suppression

La demande doit produire un statut métier durable consultable avec le même identifiant d'opération. Les états publics candidats `RECEIVED`, `ACCESS_BLOCKED`, `PROCESSING`, `LOGICALLY_DELETED`, `RETENTION_PENDING`, `CLEANUP_PENDING`, `COMPLETED`, `REJECTED` et `REQUIRES_REVIEW` sont définis au contrat client/services §27.3 ; ils ne remplacent pas les états internes du profil.

- Même identifiant + même portée/empreinte : retourner le statut enregistré.
- Même identifiant + cible, portée ou empreinte différente : conflit, aucun effet supplémentaire.
- Résultat inconnu après timeout : consulter le statut, ne pas soumettre une nouvelle suppression.
- Une erreur de sous-domaine après fencing ne réactive pas le profil ; elle laisse une opération partielle reprenable.
- La durée de conservation du statut, des clés et des preuves minimales reste à arbitrer avec DEC-39 et DEL-04.

### 12.5 Quota des trois profils

Aucune place de profil ne doit être considérée comme libérée sur la seule réception de la demande, sur `ACCESS_BLOCKED` ou sur une erreur de traitement. Le moment où `DELETED` cesse de consommer une place, et le traitement d'une récupération, d'une exception de rétention ou d'une suppression partielle, restent liés à DEC-38 et doivent être approuvés avant implémentation. La règle de trois profils actifs reste contrôlée atomiquement par l'autorité Profil.

### 12.6 Vérifications documentaires candidates

| ID | Scénario | Résultat exigé |
|---|---|---|
| ID-DEL-01 | Suppression par un compte non propriétaire | Refus sans divulgation de l'existence ou du contenu du profil |
| ID-DEL-02 | Confirmation réutilisée pour un autre profil | Refus ; la confirmation est liée à la cible et à la portée initiales |
| ID-DEL-03 | Mutation concurrente au fencing | Un seul ordre durable cohérent ; aucune mutation ne passe après le fencing |
| ID-DEL-04 | Rejeu d'une ancienne session, commande ou candidate | Aucune réactivation ni promotion |
| ID-DEL-05 | Répétition avec même identifiant et même empreinte | Même statut, aucun double effet |
| ID-DEL-06 | Même identifiant avec empreinte différente | Conflit, aucun effet |
| ID-DEL-07 | Profil en suppression et création concurrente d'un nouveau profil | Quota cohérent selon la règle DEC-38 approuvée, sans libération implicite |
| ID-DEL-08 | Un domaine est temporairement indisponible après fencing | Accès bloqué maintenu ; statut partiel reprenable |
| ID-DEL-09 | Restauration d'une sauvegarde d'infrastructure ancienne | Profil supprimé non réactivé avant réconciliation avec l'état de suppression |

Ces vérifications sont futures et n'ont pas été exécutées.

**Statut :** contrat d'autorisation enrichi ; politique de quota, fenêtre de transition, récupération, rétention et mécanisme de fencing encore à arbitrer. Aucun endpoint, fournisseur, stockage ou mécanisme physique n'est sélectionné.
