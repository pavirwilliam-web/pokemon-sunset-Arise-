# Protocole conceptuel de synchronisation et de résolution des conflits

**Projet :** Pokémon Sunset Arise  
**Date :** 21 décembre 2026  
**Statut :** contrat documentaire proposé ; non implémenté, non testé et non approuvé comme protocole technique définitif.  
**Périmètre :** synchronisation d'un profil entre navigateur et APK Android, progression hors ligne, concurrence d'écriture, reprise après coupure et résolution explicite des divergences.  
**Références :** `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md`, `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`, `CLIENT_SERVICE_CONTRACTS.md`, `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md`, `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md`.

## 1. Objet et invariants

Ce document transforme les règles déjà établies en un protocole logique cohérent. Il ne choisit ni base de données, ni API, ni transport, ni format de sauvegarde, ni mécanisme de verrouillage.

Invariants obligatoires :

1. Le compte authentifié est dérivé de la session vérifiée ; le client ne choisit pas le propriétaire.
2. Chaque opération cible un profil dont le service vérifie la propriété.
3. Chaque profil possède une lignée de campagne indépendante.
4. Une révision cloud validée n'est jamais remplacée par une sauvegarde incomplète, corrompue, incompatible ou fondée sur une tête obsolète.
5. Une proposition de sauvegarde déclare explicitement la révision parente qu'elle a lue.
6. La promotion de la nouvelle tête cloud est conditionnelle et atomique par rapport à la tête attendue.
7. Une divergence crée un conflit récupérable ; elle n'est jamais résolue par « dernière écriture gagnante ».
8. Les reprises utilisent le même identifiant d'opération ; une réponse perdue ne justifie pas une nouvelle mutation.
9. Le mode hors ligne peut créer une branche locale, mais ne confère aucun droit d'écraser une tête cloud plus récente.
10. Les événements temps réel sont des notifications ; l'état durable du service reste la référence.
11. Une restauration produit une nouvelle révision traçable ; elle ne réécrit pas l'historique.
12. Les campagnes, inventaires, Pokémon, monnaies, quêtes et événements ne sont jamais fusionnés automatiquement.

## 2. Vocabulaire commun

| Terme | Définition |
|---|---|
| Profil | Emplacement d'aventure indépendant appartenant à un compte. |
| Lignée | Chaîne de révisions d'une campagne de profil. |
| Révision | Instantané cohérent et immuable d'un état de profil. |
| Tête cloud | Révision actuellement reconnue comme version cloud courante de la lignée. |
| Base locale | Révision cloud/local connue comme parent de la copie de travail. |
| Copie de travail | État local en cours d'évolution, pas nécessairement synchronisé. |
| Candidate | Révision reçue et stockée provisoirement, pas encore promue comme tête. |
| Branche divergente | Révision issue d'une base qui n'est plus la tête cloud courante. |
| Promotion | Opération qui rend une candidate nouvelle tête cloud après validation. |
| Conflit | Divergence qui empêche une promotion automatique sûre. |

## 3. Enveloppe conceptuelle d'une opération de synchronisation

Toute proposition durable comporte au minimum :

- `operation_id` : identifiant stable de l'opération, réutilisé lors des reprises ;
- compte authentifié : dérivé du contexte de session, jamais accepté comme preuve depuis un champ client ;
- `profile_id` et `lineage_id` : cible explicite ;
- `base_revision_id` : révision parente connue du client ;
- `candidate_revision_id` : identifiant unique de la candidate proposée ;
- `save_schema_version`, version de contenu/règles et version/build client ;
- taille et preuve d'intégrité du contenu transféré ;
- référence au contenu complet ou aux blocs nécessaires à sa reconstruction ;
- contexte de compatibilité et éventuelles migrations déjà préparées ;
- empreinte canonique de la demande, permettant de détecter la réutilisation d'un identifiant avec une charge différente.

Les horodatages client peuvent aider au diagnostic, mais ne déterminent jamais l'ordre d'autorité ni le droit de promotion. Les identifiants de compte/profil présents dans une archive ne remplacent pas les contrôles d'autorisation côté service.

## 4. Machine d'état logique

| État | Signification | Transition autorisée |
|---|---|---|
| `CLEAN` | Copie locale identique à la révision cloud connue. | Modification locale → `LOCAL_DIRTY`. |
| `LOCAL_DIRTY` | Modifications locales non confirmées dans le cloud. | Réseau disponible → `CHECKING_BASE` ; réseau absent → rester localement modifiable. |
| `CHECKING_BASE` | Le client demande la tête cloud et compare sa base connue. | Base toujours courante → `UPLOAD_PENDING` ; tête différente → `CONFLICT`. |
| `UPLOAD_PENDING` | Le transfert de la candidate peut commencer/reprendre. | Transfert complet → `VERIFYING` ; coupure → `PAUSED_OFFLINE`. |
| `PAUSED_OFFLINE` | Transfert interrompu ou réseau indisponible. | Reprise avec même opération → `CHECKING_BASE` ou `UPLOAD_PENDING` après consultation du statut. |
| `VERIFYING` | Le service vérifie autorisation, taille, intégrité, schéma, contenu et compatibilité. | Valide → `STAGED` ; invalide → `REJECTED`. |
| `STAGED` | Candidate durablement reçue, pas encore tête cloud. | Comparaison/promote conditionnelle réussie → `PROMOTED` ; base devenue obsolète → `CONFLICT`. |
| `PROMOTED` | Candidate promue comme tête cloud et accusé durable disponible. | Client confirme sa base locale → `CLEAN`. |
| `CONFLICT` | La tête cloud et la branche locale divergent. | Choix explicite ou restauration contrôlée → nouveau flux ; aucune promotion automatique de la branche. |
| `REJECTED` | Candidate refusée pour une cause explicite. | Correction ou nouvelle candidate avec nouvel identifiant ; l'opération refusée reste consultable. |

Une implémentation peut regrouper des états internes, mais elle doit préserver leurs distinctions observables : transféré n'est pas vérifié ; vérifié n'est pas promu ; envoyé n'est pas confirmé.

## 5. Règle de promotion conditionnelle

La promotion doit respecter l'ordre logique suivant :

1. Authentifier la session et vérifier l'autorisation sur le profil ciblé.
2. Rechercher `operation_id`. Si la même opération et la même empreinte existent, retourner son statut/résultat existant. Si l'empreinte diffère, rejeter comme conflit d'idempotence.
3. Vérifier que la candidate appartient à la bonne lignée et que son parent est explicitement déclaré.
4. Recevoir et stocker le contenu comme candidate, sans modifier la tête cloud.
5. Valider complétude, intégrité, structure, taille, schéma, versions et compatibilité.
6. Comparer atomiquement `base_revision_id` à la tête cloud courante au moment de la promotion.
7. Si elles correspondent, promouvoir la candidate et enregistrer le résultat durable de l'opération dans la même unité logique.
8. Si elles diffèrent, conserver la candidate comme branche récupérable et déclarer `CONFLICT`. La tête cloud reste inchangée.
9. Renvoyer au client l'identifiant de la tête effective et le statut final.

Le contrôle de parenté effectué seulement avant le transfert est insuffisant : la tête peut changer pendant que le client téléverse. Le contrôle déterminant a lieu au point de promotion.

Deux candidates concurrentes fondées sur la même tête ne peuvent pas toutes deux devenir la nouvelle tête dans la même lignée. Une promotion réussit ; l'autre est mise en conflit et préservée comme branche récupérable.

## 6. Écriture concurrente et bail éventuel

La sécurité ne dépend pas de l'existence d'un bail. Le contrôle de parenté et la promotion conditionnelle restent obligatoires dans tous les cas.

- **Sans bail :** comparaison optimiste de la révision parente, promotion conditionnelle, détection des branches divergentes.
- **Avec bail éventuel :** le bail peut réduire les conflits d'expérience utilisateur, mais ne remplace ni parenté, ni intégrité, ni idempotence, ni contrôle de promotion.
- **Bail expiré ou client disparu :** l'expiration ne prouve pas que la copie locale est synchronisée ; la prochaine écriture relit la tête cloud.
- **Prise de contrôle concurrente :** si un mécanisme de fencing est retenu, chaque mutation doit porter une époque/jeton monotone vérifié au point durable ; un ancien détenteur ne peut plus écrire.
- **Horloge locale :** aucune décision d'autorité ou d'expiration ne repose exclusivement sur l'heure du téléphone.
- **Hors ligne :** un client peut continuer localement sans bail cloud, mais sa branche doit être comparée à la tête courante avant toute promotion.

Le choix entre bail, verrou logique ou comparaison optimiste seule reste ouvert à l'architecture cible et à l'arbitrage propriétaire si l'expérience produit en dépend.

## 7. Résolution d'un conflit

Lorsqu'un conflit est détecté :

1. Geler toute tentative de promotion automatique de la branche conflictuelle.
2. Préserver la tête cloud et la branche locale/candidate avec leurs identifiants, parents et versions.
3. Vérifier que les deux états sont lisibles et compatibles ; sinon les marquer comme nécessitant récupération/migration.
4. Présenter au joueur les informations utiles : profil, appareil/source, révision, date indicative, statut de synchronisation et versions. Ne pas utiliser une date client comme preuve d'ordre.
5. Proposer les issues sûres autorisées :
   - reprendre la tête cloud et archiver/exporter la branche locale ;
   - restaurer la branche locale comme nouvelle révision après confirmation explicite ;
   - restaurer une révision antérieure récupérable comme nouvelle révision ;
   - utiliser une future fusion spécialisée uniquement si elle est conçue, testée et autorisée pour les catégories de données concernées.
6. Enregistrer le choix et l'opération de restauration avec un identifiant stable.
7. Confirmer la nouvelle tête et mettre à jour le curseur local seulement après commit durable.

Aucune fusion générique n'est présumée sûre pour équipe, PC, Pokémon, objets, monnaie, quêtes, événements, drapeaux narratifs, position ou récompenses. Une fusion éventuelle devra avoir des règles par domaine, préserver les invariants métier et disposer de cas de conformité dédiés.

## 8. Reconnexion, curseurs et événements

- À la reconnexion, le client consulte le statut de toute opération dont le résultat est inconnu avant d'en créer une nouvelle.
- Il récupère ensuite la tête cloud courante et compare son identifiant à la base locale.
- Un événement « nouvelle révision disponible » est un signal de rafraîchissement, pas une preuve suffisante de contenu ni de propriété.
- Les événements possèdent un identifiant et une séquence/version ; doublons et désordre sont tolérés.
- En cas de trou de séquence, d'événement ancien ou de reprise après longue absence, le client demande un instantané/état autoritaire.
- Le curseur de synchronisation est avancé seulement après vérification et enregistrement local réussi de l'état correspondant.
- Une réponse perdue après promotion est résolue par consultation du même `operation_id`, jamais par une nouvelle promotion indépendante.

## 9. Matrice des défaillances

| Défaillance | État sûr exigé |
|---|---|
| Fermeture pendant l'écriture locale | La dernière copie locale valide reste récupérable ; l'écriture partielle n'est pas promue. |
| Coupure pendant transfert cloud | La tête cloud reste inchangée ; reprise possible avec le même identifiant d'opération. |
| Coupure après réception, avant réponse | Le client consulte le statut de l'opération ; aucune candidate n'est dupliquée. |
| Tête cloud modifiée pendant transfert | La promotion conditionnelle échoue ; la candidate est conservée en conflit. |
| Deux appareils écrivent depuis la même base | Une seule promotion gagne ; l'autre branche est préservée. |
| Candidate corrompue/incomplète | Refus ou quarantaine ; tête cloud inchangée. |
| Version de contenu non compatible | Promotion bloquée ; dernière révision valide préservée. |
| Client révoqué pendant opération | Les contrôles d'autorisation sont revérifiés avant l'effet durable ; aucun nouvel effet protégé après révocation effective. |
| Stockage local plein/évincé | Pas de confirmation mensongère ; afficher l'état et préserver toute copie valide restante. |
| Événements dupliqués ou désordonnés | Déduplication/contrôle de séquence puis lecture de l'état autoritaire. |
| Import vers un autre profil | Refus par défaut ; duplication éventuelle = opération distincte créant une nouvelle lignée. |

## 10. Contrat de réponse observable

Le service doit distinguer au minimum :

- `ACCEPTED_PENDING` : opération enregistrée, transfert ou validation non terminé ;
- `STAGED` : candidate reçue et vérifiée, non promue ;
- `PROMOTED` : nouvelle tête durablement confirmée ;
- `CONFLICT` : tête cloud différente, branche conservée ;
- `REJECTED` : refus explicite avec catégorie de cause non sensible ;
- `UNKNOWN_OPERATION` : aucun statut trouvé pour l'identifiant consulté, sans conclure automatiquement à l'échec d'un autre identifiant.

Les noms sont conceptuels. Une API future peut choisir d'autres codes, à condition de préserver les distinctions. Les erreurs ne doivent pas divulguer l'existence ou le contenu d'un profil non autorisé.

## 11. Dépendances et décisions non prises

| Sujet | État |
|---|---|
| Parenté de révision et promotion conditionnelle | Invariant requis, indépendant du fournisseur. |
| Politique de conflit sans écrasement | Invariant requis ; parcours conceptuel défini ici. |
| Fusion automatique de campagne | Non approuvée. |
| Bail/verrou/fencing physique | À comparer ; aucun mécanisme sélectionné. |
| Format de sauvegarde, sérialisation et compression | Ouvert ; dépend du modèle de données et de la pile finale. |
| Stockage local navigateur/Android | Ouvert ; compatibilité et quotas à valider ultérieurement. |
| Taille maximale, fréquence, rétention et nombre de révisions | Arbitrages et mesures ultérieurs ; aucun seuil inventé. |
| Transport, API, stockage cloud et transactions physiques | À décider en P4 ; faisabilité à démontrer en P5 après GO. |
| Interface de résolution des conflits | Règles fonctionnelles à finaliser avec les documents produit ; aucune interface implémentée. |

## 12. Cas de conformité documentaires à conserver pour une future validation

Ces cas sont des scénarios à exécuter uniquement après sélection technique et autorisation pratique distincte.

| ID | Scénario | Résultat attendu |
|---|---|---|
| SYNC-01 | Upload fondé sur la tête courante | Candidate vérifiée puis promue une seule fois. |
| SYNC-02 | Upload fondé sur une tête obsolète | Conflit ; tête actuelle inchangée ; branche entrante récupérable. |
| SYNC-03 | Deux uploads concurrents sur la même base | Une promotion au plus ; l'autre est conflictuelle. |
| SYNC-04 | Même identifiant, même empreinte, requête répétée | Statut/résultat initial retourné sans second effet. |
| SYNC-05 | Même identifiant, empreinte différente | Rejet de conflit d'idempotence. |
| SYNC-06 | Coupure après commit avant accusé client | Consultation du même identifiant retrouve la promotion ; pas de double mutation. |
| SYNC-07 | Transfert incomplet ou contenu corrompu | Candidate non promue ; tête valide préservée. |
| SYNC-08 | Révocation avant promotion durable | Refus de l'effet protégé si la révocation a gagné le point de linéarisation. |
| SYNC-09 | Reconnexion avec événements manquants/dupliqués | Instantané autoritaire rétablit un état cohérent. |
| SYNC-10 | Import vers profil non ciblé | Refus sans altération de la cible ou d'un autre profil. |
| SYNC-11 | Migration échouée | Source et tête précédente restent récupérables. |
| SYNC-12 | Branche locale créée hors ligne pendant progression cloud ailleurs | Deux branches préservées ; aucune fusion/écrasement automatique. |

## 13. Critères de complétude documentaire P2.08

P2.08 pourra être proposée à la clôture documentaire lorsque :

1. les contrats client/service, le modèle de sauvegarde et ce protocole emploient les mêmes notions de parent, candidate, tête, promotion, conflit et reprise ;
2. chaque transition observable a un résultat sûr en cas de coupure ou de répétition ;
3. la promotion conditionnelle est explicitement atomique au niveau métier ;
4. les branches hors ligne et concurrentes sont préservées ;
5. la règle de bail éventuel ne contredit pas le protocole sans bail ;
6. les cas de conformité sont reliés aux exigences NET-03/04 et SAVE-03/05 ;
7. les décisions propriétaires/techniques restent visibles et non tranchées par le document ;
8. les limites de cette conception et l'absence de validation pratique sont indiquées.

## 14. État final

Ce protocole approfondit P2.08 sans choisir de technologie. Il doit être relu avec les contrats client/service, le modèle de compte/profil/sauvegarde et la matrice de traçabilité avant clôture de la sous-étape.

**Non réalisé :** code, API, schéma de base, mécanisme de bail/fencing, stockage, migration réelle, export/import exécutable, prototype, test, benchmark ou déploiement.

**Prochaine action documentaire :** intégrer les références et cas SYNC-01 à SYNC-12 dans la matrice de traçabilité, puis effectuer une revue croisée des contrats concernés. Les décisions de stockage, de transport, de seuils et de rétention restent ouvertes.

## 11. Barrière de suppression et prévention de résurrection

Le cycle complet de suppression/rétention est décrit dans `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md`. Cette section ajoute la règle de coordination nécessaire au protocole de synchronisation :

- avant toute promotion, le service vérifie que le profil et sa lignée autorisent toujours les écritures ;
- une demande de suppression ayant franchi le point de fencing bloque toute nouvelle promotion, y compris celle d'une candidate reçue avant la demande mais non encore commise ;
- une opération déjà promue avant le fencing reste consultable avec son résultat initial ; la suppression la traite ensuite dans son périmètre, sans rejouer la mutation ;
- les reprises d'une opération dont le résultat est inconnu consultent son statut durable avant toute nouvelle tentative ;
- les notifications et événements retardés ne peuvent pas contourner l'état de suppression ni réactiver un profil ;
- les candidates, branches, transferts partiels et objets dérivés sont traités par l'inventaire et la politique de rétention, pas par une suppression aveugle de la seule tête cloud.

La vérification au point durable doit utiliser le mécanisme de coordination/fencing qui sera choisi en P4. Aucun compteur d'époque, verrou, transaction physique ou TTL n'est sélectionné ici. Les états de suppression, les opérations en vol et les durées restent soumis aux décisions DEL-01 à DEL-12 et aux arbitrages propriétaire.

**Statut :** invariant documentaire candidat ; non implémenté et non testé.


## 15. Interverrouillage suppression ↔ synchronisation, restauration et migration

Cette section complète la barrière de suppression déjà décrite en section 11 et harmonise le protocole avec :
- `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md` §§3–5 ;
- `CLIENT_SERVICE_CONTRACTS.md` §§27 et 28 ;
- `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` §12 ;
- `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` §16 ;
- `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §10 ;
- `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§4.2–4.4 et 18.

Les états de synchronisation (`STAGED`, `PROMOTED`, `CONFLICT`, etc.) et les états de suppression du profil (`DELETION_FENCED`, `DELETION_PENDING`, `DELETED`, etc.) sont deux axes distincts. Aucun statut de transfert ou de candidate ne prouve que le profil reste autorisé à écrire.

### 15.1 Ordre logique au point de promotion

La promotion d'une candidate doit vérifier dans une même décision durable cohérente :
1. session et installation encore autorisées, si l'opération dépend de cette installation ;
2. propriété et portée du profil ;
3. état courant du cycle de vie du profil ;
4. absence d'un fencing de suppression effectif ;
5. parent/révision attendue toujours égale à la tête cloud ;
6. intégrité, compatibilité et validation métier requises ;
7. idempotence de l'opération et résultat durable déjà connu.

Le point de linéarisation de la promotion et celui du fencing doivent être ordonnés par le mécanisme P4 qui sera choisi. La règle métier est sans ambiguïté :
- si la promotion est durablement commise avant le fencing, son résultat existant reste consultable et la suppression inclut la nouvelle révision dans son inventaire ;
- si le fencing gagne avant le commit de promotion, la candidate ne peut pas devenir tête, même si son transfert ou son staging a commencé auparavant ;
- si le résultat du commit est inconnu du client, celui-ci consulte le même `operation_id` avant toute nouvelle action ; il ne crée pas une nouvelle promotion pour contourner l'incertitude.

Une candidate refusée par suppression peut être conservée temporairement comme preuve ou branche selon la politique approuvée, mais elle n'est ni une sauvegarde active ni une branche récupérable accessible au joueur par défaut.

### 15.2 Matrice de course entre synchronisation et suppression

| Situation | Résultat contractuel exigé | Action interdite |
|---|---|---|
| Upload non commencé, profil déjà fenced | Refuser l'opération protégée | Commencer un transfert en vue d'une promotion |
| Upload en cours, fencing effectif avant promotion | Arrêter ou terminer le transfert sans promotion ; statut consultable | Promouvoir la candidate après fencing |
| Candidate `STAGED`, puis fencing | Bloquer la promotion ; classer la candidate pour inventaire/rétention | Interpréter `STAGED` comme droit acquis |
| Promotion commise avant fencing, réponse perdue | Retourner le résultat initial au même identifiant ; inclure la révision dans le périmètre de suppression | Rejouer comme nouvelle mutation ou nier le commit |
| Deux appareils en concurrence avec suppression | Une seule décision ordonnée entre promotion(s) et fencing ; toute promotion post-fencing est refusée | Laisser une branche hors ligne gagner sur la seule base de son horodatage |
| Événement de sync retardé après fencing | Relecture de l'état autoritaire puis rejet/neutralisation de la mutation obsolète | Appliquer l'événement comme autorité suffisante |
| Révocation d'installation seule | Bloquer les opérations de cette installation selon la politique de révocation ; ne pas supprimer le profil | Étendre la révocation à tous les appareils/profils sans demande distincte |
| Suppression d'un autre profil du compte | Continuer à autoriser le profil frère si son propre état le permet | Propager le fencing au mauvais profil |
| Suppression de compte | Appliquer la portée compte, puis les profils et opérations dépendantes conformément au parcours distinct | Traiter cette demande comme une simple suppression d'un seul profil |

### 15.3 Restauration d'une révision historique

La restauration ordinaire et la récupération après suppression sont deux opérations différentes.

- Pour un profil actif, une restauration autorisée choisit une révision source lisible et compatible, prépare une candidate distincte, revalide la tête courante et produit une nouvelle révision traçable. La révision source n'est pas réécrite.
- Dès que le profil est fenced, toute restauration visant à réactiver sa campagne est refusée, y compris depuis une révision historique, une branche locale ou un export importé.
- Une restauration déjà promue avant fencing reste un fait durable ; la suppression la traite ensuite comme une révision du profil.
- Après suppression logique, une éventuelle récupération ne peut exister que comme une opération métier distincte, explicitement autorisée par une politique approuvée, avec une nouvelle preuve d'autorisation et une nouvelle opération traçable. Elle ne retire pas simplement un marqueur de suppression et ne réutilise pas une ancienne clé de sync.
- Une archive contenant un ancien `profile_id` ne constitue jamais une preuve de propriété ni un droit de réactivation.

### 15.4 Migration de schéma ou de contenu pendant le cycle de suppression

Toute migration préparée doit être liée conceptuellement à :
- la cible profil/lignée ;
- l'opération de migration stable ;
- la révision source et ses versions de schéma/contenu ;
- la version cible ;
- la candidate de migration ;
- l'état d'autorisation et le statut de suppression contrôlés au commit.

Règles :
1. conserver la source valide tant que la candidate migrée n'a pas été validée et promue ;
2. ne jamais changer le contenu d'une révision immuable en place ;
3. si le fencing intervient avant la promotion, empêcher la candidate migrée de devenir tête ;
4. si la migration a été promue avant le fencing, inclure la nouvelle révision dans l'inventaire de suppression ;
5. une reprise réutilise le même identifiant et la même empreinte ; une transformation différente est une nouvelle opération explicitement autorisée ;
6. une migration ne peut pas convertir un état `DELETED` en profil actif ni contourner une révocation.

La conversion locale hors ligne peut rester dans un espace de travail isolé si le produit le permet, mais elle n'acquiert aucun droit de synchronisation ou de restauration vers le cloud.

### 15.5 Reconnexion après une période hors ligne

À la reconnexion, l'ordre de vérification est :
1. réauthentifier l'acteur et vérifier l'installation ;
2. consulter le statut de toute opération de sync dont le résultat était inconnu, avec son identifiant d'origine ;
3. consulter l'état autoritaire du profil et le droit de synchroniser ;
4. seulement si le profil est actif et autorisé, récupérer la tête cloud et comparer la base locale ;
5. sinon, bloquer toute promotion et afficher un message public sûr, sans envoyer le contenu local comme nouvelle candidate.

Une copie locale hors ligne peut rester sur l'appareil selon les capacités et la politique de la plateforme. Le service ne promet pas son effacement distant ; toutefois, elle ne peut pas être automatiquement réautorisée, promue ou fusionnée après suppression. La révocation d'une installation n'autorise pas un appareil réinstallé à réutiliser aveuglément un ancien curseur ou une ancienne session.

### 15.6 Restauration d'infrastructure et rejeu des événements

Avant de rendre à nouveau accessible une sauvegarde d'infrastructure restaurée :
- réconcilier son état de profils avec les suppressions et révocations durables intervenues depuis la sauvegarde ;
- bloquer l'ouverture de session et les mutations sur tout profil dont le statut de suppression n'a pas été résolu ;
- neutraliser les événements/outbox/candidates qui pourraient réappliquer une mutation antérieure au fencing ;
- vérifier que les statuts idempotents et preuves minimales nécessaires à la non-résurrection sont disponibles ou reconstruits par une procédure approuvée ;
- ne jamais considérer la date du snapshot comme une autorité supérieure au registre de suppression.

Le support physique de ces preuves, leur rétention, leur réplication et le mode de réconciliation restent des arbitrages P4/DEC-39. Si l'état de suppression ne peut pas être vérifié, le comportement sûr est de ne pas réouvrir les écritures concernées.

### 15.7 Statuts et erreurs observables

Le statut de sync reste propre à l'opération de sync. Un refus lié au cycle de vie du profil doit être une catégorie de résultat distincte d'un conflit de parent ou d'une corruption. Le client peut présenter le statut public de suppression défini au contrat client/services §27, mais ne doit pas convertir automatiquement :
- `STAGED` en « sauvegarde synchronisée » ;
- `REJECTED` en « profil supprimé » ;
- `UNKNOWN_OPERATION` en « opération échouée » ;
- `DELETION_FENCED` en « toutes les copies effacées ».

Les erreurs restent non révélatrices pour les profils tiers. Les détails de branches conservées, rétention, journaux et restauration d'infrastructure ne sont pas exposés au client ordinaire.

### 15.8 Cas de conformité documentaires futurs

| ID | Scénario | Résultat attendu |
|---|---|---|
| DEL-SYNC-01 | Fencing avant démarrage d'un upload | Aucun transfert destiné à une promotion n'est accepté. |
| DEL-SYNC-02 | Fencing pendant upload, avant staging | La candidate ne peut pas être promue ; résultat idempotent consultable. |
| DEL-SYNC-03 | Fencing après staging, avant promotion | Candidate classée pour inventaire/rétention ; tête inchangée. |
| DEL-SYNC-04 | Promotion commise avant fencing, accusé perdu | Le même identifiant retourne le commit initial ; la suppression inclut cette révision. |
| DEL-SYNC-05 | Restauration d'une révision historique après fencing | Refus ; aucune nouvelle tête ou réactivation. |
| DEL-SYNC-06 | Migration préparée puis fencing | Candidate migrée non promue ; source conservée selon politique. |
| DEL-SYNC-07 | Ancien client hors ligne se reconnecte après suppression | Statut consulté ; aucune promotion de sa copie locale. |
| DEL-SYNC-08 | Snapshot d'infrastructure antérieur restauré | Réconciliation des suppressions avant toute réouverture des profils concernés. |
| DEL-SYNC-09 | Événement/outbox retardé après fencing | Rejet ou neutralisation ; aucune résurrection. |
| DEL-SYNC-10 | Suppression d'un profil frère | Aucune propagation du fencing au profil non ciblé. |

Ces cas complètent SYNC-01 à SYNC-12, DEL-API-01 à DEL-API-08 et ID-DEL-01 à ID-DEL-09. Ils sont documentaires, non exécutés et soumis à un GO pratique distinct.

### 15.9 Questions qui restent ouvertes

- Mécanisme exact d'ordre/linéarisation entre fencing et promotion.
- Traitement physique des uploads déjà en transfert et des candidates partiellement écrites.
- Durée de conservation des statuts idempotents, tombstones/preuves et événements de suppression.
- Stratégie de restauration d'infrastructure et autorité du registre de suppression.
- Politique produit de récupération après suppression et droit de réimport.
- Politique de conservation des branches/candidates et des copies locales.
- Contrat final des erreurs/statuts, sans figer ici un transport ou code réseau.

**Statut :** interverrouillage logique suppression/synchronisation/restauration/migration précisé. Aucun mécanisme physique, endpoint, schéma réseau, TTL, code, test, POC ou validation pratique n'est choisi ou réalisé.


## 16. Résultat inconnu : distinction entre absence de preuve et non-acceptation

UNKNOWN_OPERATION signifie uniquement que la consultation n'a pas obtenu de résultat durable exploitable pour l'identifiant demandé. Il ne prouve ni que la demande n'a jamais atteint le service, ni qu'elle n'a pas été commise, ni qu'elle a échoué. Une indisponibilité, une réplication incomplète, une rétention expirée ou une perte de preuve peuvent produire la même observation ; ces causes ne doivent pas être confondues côté client.

Le contrat distingue donc :

- **NOT_ACCEPTED (preuve positive uniquement)** : le service peut établir de manière autoritaire que cette opération précise n'a jamais été acceptée durablement et qu'aucun effet n'a pu être commis. Seul ce résultat autorise le client à soumettre la même intention comme nouvelle opération après réévaluation de la tête et de l'autorisation. Il ne peut pas être déduit d'une simple absence de ligne ou d'un timeout.
- **UNKNOWN_OPERATION** : aucune conclusion sur l'exécution n'est possible. Le client conserve l'identifiant, l'empreinte, la candidate locale et l'état de l'intention ; il n'émet ni nouvelle clé ni mutation de substitution. Il consulte à nouveau le même identifiant lorsque le service est disponible ou passe en récupération contrôlée si la preuve ne peut être retrouvée.
- **STATUS_UNAVAILABLE** : la source d'état n'est pas consultable. Ce résultat n'est pas UNKNOWN_OPERATION et ne permet aucune conclusion sur l'opération.
- **Résultat terminal connu** (PROMOTED, CONFLICT, REJECTED) : le client applique le parcours propre à ce résultat ; une nouvelle tentative métier est une nouvelle intention explicite avec une nouvelle clé, jamais une réutilisation de la clé avec une empreinte modifiée.

Une répétition de la même demande avec le même identifiant et la même empreinte ne peut être autorisée comme reprise automatique que tant que la garantie de déduplication correspondante est encore valable. Si la durée de conservation de la preuve est dépassée ou inconnue, le client ne suppose pas que le rejeu est sûr : il bloque l'envoi automatique et demande une réconciliation contrôlée. DEC-46 reste ouvert pour définir la durée et les preuves minimales conservées ; aucun TTL n'est fixé ici.

**Invariants :** l'identifiant et l'empreinte sont liés à la cible, à la lignée, à la révision parente et au contenu ; une clé n'est jamais réaffectée à une autre intention. L'état NOT_ACCEPTED ne peut être émis que si l'autorité peut prouver l'absence d'acceptation et d'effet, pas par expiration d'un statut.

### 12.1 Cas documentaires complémentaires

| ID | Scénario | Résultat exigé |
|---|---|---|
| SYNC-13 | Consultation retourne UNKNOWN_OPERATION après timeout d'envoi | Le client ne conclut ni au succès ni à l'échec ; il conserve la même intention et n'émet aucune nouvelle clé. |
| SYNC-14 | Consultation retourne STATUS_UNAVAILABLE | Le client ne traite pas l'indisponibilité comme une opération absente ou échouée ; aucune mutation de substitution. |
| SYNC-15 | Le statut idempotent a expiré ou sa durée de conservation est inconnue | Aucun rejeu automatique susceptible de doubler l'effet ; récupération contrôlée et vérification de la tête/branche. |
| SYNC-16 | Le service retourne NOT_ACCEPTED avec preuve autoritaire | L'absence d'effet est établie ; le client peut reprendre la même intention selon l'autorisation et la tête actuelles, sans réutiliser une clé associée à une empreinte différente. |
| SYNC-17 | Même operation_id réutilisé avec autre cible, parent ou empreinte | Refus d'idempotence ; l'opération initiale et son résultat restent inchangés. |

Ces scénarios sont des critères documentaires futurs, non exécutés. Ils complètent SYNC-01 à SYNC-12 et ne fixent aucune durée de rétention ni technologie.


## 17. Curseurs d'événements, instantanés cohérents et reprise sans perte

La séquence d'événements est interprétée dans un **flux identifié et borné** (au minimum le domaine/flux et le profil ou la session concernés). Un numéro de séquence isolé n'est jamais un curseur portable entre deux flux, profils, lignées ou installations. Le contexte du curseur comprend l'identité du flux, son époque/génération lorsque celle-ci change, la séquence contiguë effectivement appliquée et le contexte de profil/installation auquel il appartient. Les identifiants d'événement permettent la déduplication ; ils ne remplacent pas le contrôle de séquence.

### 17.1 Règles d'application

1. Le client applique les événements dans l'ordre requis par leur flux. Un événement déjà appliqué est sans effet supplémentaire ; un événement reçu en avance reste en attente tant que le trou précédent n'est pas résolu.
2. Le curseur n'avance que sur la dernière séquence contiguë dont les effets utiles ont été validés et enregistrés localement. Recevoir, afficher ou mettre en file un événement ne suffit pas.
3. L'état local résultant et le curseur correspondant doivent être persistés comme un seul point de reprise logique. Si la plateforme ne permet pas une écriture atomique commune, l'ordre sûr est : rendre d'abord l'état résultant récupérable, puis avancer durablement le curseur ; au redémarrage, rejouer les événements déjà appliqués doit rester sans effet supplémentaire. Le curseur ne doit jamais dépasser un état local récupérable.
4. Les événements sont des notifications et des deltas de transport, non une preuve d'autorité métier. Toute mutation durable sensible (sauvegarde, échange, résultat de combat, suppression) exige la lecture de son statut ou de son état autoritaire.

### 17.2 Instantané et frontière de reprise

Un instantané de resynchronisation doit être cohérent avec une frontière de séquence explicite du flux concerné (checkpoint/high-water mark). Le client installe l'instantané et cette frontière comme un point de reprise logique, puis ne consomme que les événements postérieurs à cette frontière. Le service ne doit pas fournir un instantané dont le contenu correspond à un instant indéterminé par rapport à la séquence de reprise.

Si le flux a changé d'époque, si le curseur est invalide/inconnu, si l'historique nécessaire n'est plus disponible, ou si un trou ne peut être comblé, le client abandonne la reprise incrémentale de ce flux et demande un nouvel instantané cohérent. Il ne saute pas le trou et ne fabrique pas de séquence manquante. Un ancien curseur d'une installation révoquée ou réinstallée n'est pas réutilisable sans réauthentification et rattachement explicite au flux courant.

### 17.3 Cas documentaires complémentaires

| ID | Scénario | Résultat exigé |
|---|---|---|
| SYNC-18 | Événement reçu deux fois | L'effet local est appliqué au plus une fois ; le curseur reste cohérent. |
| SYNC-19 | Événement N+1 reçu avant N | N+1 est mis en attente ; le curseur contigu ne saute pas N. |
| SYNC-20 | Arrêt après écriture de l'état mais avant avancement du curseur | Le rejeu de l'événement est sans effet supplémentaire ; la reprise converge. |
| SYNC-21 | Instantané récupéré pendant que le flux continue d'émettre | L'instantané expose une frontière de séquence cohérente ; les événements postérieurs sont rejoués après installation. |
| SYNC-22 | Curseur expiré, inconnu ou d'une autre époque/installation | Reprise incrémentale refusée ; nouvel instantané cohérent requis. |
| SYNC-23 | Trou de séquence sans historique disponible | Le client ne saute pas le trou ; récupération autoritaire par instantané. |
| SYNC-24 | Événement de notification prétend confirmer une mutation métier | Le client consulte le statut durable ou l'état propriétaire ; l'événement seul ne confirme pas le commit. |

Ces critères complètent SYNC-01 à SYNC-17. Ils sont documentaires, non exécutés. L'identité physique des flux, la durée de rétention des événements, le transport, le stockage local et les mécanismes de checkpoint restent à définir en P4.


## 18. Restauration d'une branche conflictuelle sans recul de la tête

Une branche conflictuelle préservée est une **source de récupération immuable**, pas une tête alternative promouvable telle quelle. Choisir « reprendre cette branche » ne déplace jamais le pointeur cloud vers sa révision historique et ne réécrit pas la lignée.

### 18.1 Contrat de résolution

1. Le client identifie explicitement le profil, la lignée, la branche source et la tête cloud observée ; il vérifie que la source reste lisible, autorisée et compatible.
2. La résolution est une nouvelle opération métier avec un `resolution_operation_id` stable et une empreinte liée à la source, à la tête de base attendue, à la cible et au choix de résolution. Les répétitions avec la même identité/empreinte retournent le résultat existant ; une empreinte différente est rejetée.
3. La source conflictuelle est conservée sans modification. Une candidate de restauration distincte est construite à partir de son état sélectionné, avec une référence de provenance vers la branche source.
4. La candidate déclare comme parent la tête cloud courante observée lors de la préparation. Au commit, le service revalide autorisation/fencing, compatibilité et intégrité, puis compare atomiquement cette tête de base à la tête courante.
5. Si la tête correspond, la candidate devient une nouvelle révision enfant de cette tête ; la source conflictuelle et l'historique précédent restent inchangés selon la politique de rétention.
6. Si la tête a changé entre préparation et commit, la résolution devient un conflit de résolution. La candidate et sa provenance restent récupérables ; aucune tête n'est déplacée. Le client doit recharger l'état et obtenir un nouveau choix explicite, sans rebaser silencieusement la décision du joueur.
7. Le client n'annonce la résolution terminée et ne met à jour sa tête/cursor local qu'après confirmation durable de la même opération.

Cette règle s'applique également à la restauration d'une ancienne révision non conflictuelle : l'opération crée une nouvelle révision enfant de la tête courante, jamais un retour arrière du pointeur. Une fusion spécialisée éventuelle doit elle aussi produire une candidate distincte, déclarer ses sources et passer par le même contrôle conditionnel. La résolution ne contourne jamais le fencing de suppression ni les contrôles d'autorisation.

### 18.2 Cas documentaires complémentaires

| ID | Scénario | Résultat exigé |
|---|---|---|
| SYNC-25 | Le joueur choisit une branche conflictuelle ancienne | Nouvelle révision enfant de la tête courante ; source immuable et conservée. |
| SYNC-26 | La tête cloud avance pendant la préparation de la restauration | Commit refusé comme conflit de résolution ; aucune tête déplacée ; choix explicite à refaire. |
| SYNC-27 | Réponse de résolution perdue après commit | Consultation du même `resolution_operation_id` retourne le commit initial, sans deuxième révision. |
| SYNC-28 | Même identifiant de résolution réutilisé avec une autre source, tête ou empreinte | Rejet du conflit d'idempotence ; aucune mutation. |
| SYNC-29 | Fencing de suppression avant le commit de résolution | Aucune promotion de la candidate de restauration ; statut consultable et source traitée selon la politique de suppression. |

Ces critères complètent SYNC-01 à SYNC-24. La durée de conservation des sources/branches, l'UX de choix, les mécanismes physiques d'atomicité et le stockage des preuves restent ouverts. Cas documentaires non exécutés.

## 19. Compatibilité interversions et migration contrôlée des sauvegardes

Cette section précise les contrôles de versions déjà exigés aux §§3, 4, 5 et 9. Elle complète la migration de persistance (§4.4), l'import (§15.4) et la restauration (§18), sans choisir de format, d'outil de migration ni de politique produit finale.

### 19.1 Dimensions de version distinctes

Une révision et toute candidate qui en dérive doivent déclarer séparément, selon les données réellement présentes :
- la version du schéma de sauvegarde et du format d'enveloppe ;
- les versions ou identifiants immuables des paquets de contenu requis (espèces/formes, attaques, capacités, objets, cartes, quêtes, ressources et dépendances concernées) ;
- la version des règles de jeu/progression dont dépend l'interprétation des données ;
- le build/version du client producteur, sa plateforme et les capacités de lecture/écriture qu'il annonce.

Ces dimensions ne sont pas interchangeables. Une version de client plus récente ne prouve pas qu'elle sait interpréter une ancienne définition de contenu ; un schéma lisible ne prouve pas que les règles ou références de contenu sont disponibles. Les numéros de version ne sont pas comparés comme une simple relation « plus grand = compatible ». La compatibilité est déterminée par une relation explicite entre versions source, cible et capacités requises.

### 19.2 Décision de compatibilité avant lecture mutante ou promotion

Avant d'appliquer une révision, une branche, un export ou une candidate migrée, le client et le service propriétaire déterminent si les versions nécessaires sont prises en charge par le lecteur, le validateur métier et la cible envisagée.

Résultats conceptuels :
- **Compatible sans migration :** lecture et opérations autorisées dans les limites déclarées.
- **Migration prise en charge :** une chaîne de transformations explicitement disponible mène de la source à une cible prise en charge ; elle est exécutée sur une candidate distincte.
- **Mise à niveau du client/contenu requise :** l'appareil ne possède pas les définitions ou capacités nécessaires ; aucune écriture incompatible n'est acceptée.
- **Lecture seule sûre, si elle est réellement prise en charge :** consultation limitée sans mutation de campagne, sans migration implicite et sans promotion. Si le client ne peut pas garantir cette séparation, il bloque l'ouverture mutante et demande une mise à niveau ou une récupération assistée.
- **Incompatible/non récupérable automatiquement :** préserver la source et la tête valide ; exposer un motif compréhensible et proposer uniquement un parcours de mise à niveau ou de récupération autorisé.

Le refus de mutation par un ancien navigateur ou APK n'autorise jamais à supprimer, normaliser ou réinitialiser les champs qu'il ne comprend pas.

### 19.3 Données et définitions inconnues

- Un champ, identifiant de ressource, espèce/forme, attaque, capacité, objet, quête ou autre référence inconnue ne doit pas être remplacé silencieusement par une valeur par défaut, supprimé, renommé ou interprété comme absent.
- Si le format et le lecteur peuvent préserver fidèlement une donnée inconnue sans l'interpréter, sa conservation opaque peut être envisagée ; cette capacité doit être démontrée pour la pile choisie.
- Si une donnée inconnue peut affecter l'intégrité, la propriété, l'économie, la progression ou les règles, la candidate est bloquée ou isolée jusqu'à validation par le domaine propriétaire.
- Une migration ne peut pas déclarer une référence invalide simplement parce que le client local ne possède pas le paquet correspondant. Elle doit distinguer « contenu absent localement », « contenu retiré avec remplacement approuvé » et « référence réellement invalide ».
- Aucun domaine ne peut supprimer ou réécrire les données d'un autre domaine sans contrat de transformation approuvé par son propriétaire.

### 19.4 Chaîne de migration et préservation

Toute migration durable doit identifier sa source exacte, ses versions source/cible, les transformations ordonnées et leur version, la cible de compatibilité, l'opération stable et la candidate produite.

1. Vérifier qu'une chaîne complète et autorisée existe avant de commencer une transformation durable.
2. Préserver immuablement la révision source et la dernière tête valide.
3. Exécuter chaque transformation sur un état candidat isolé ; ne jamais modifier la source en place.
4. Valider structure, intégrité, références et invariants métier après chaque frontière pertinente et sur le résultat final.
5. Ne promouvoir qu'après validation complète, autorisation toujours valide, absence de fencing et comparaison atomique de la tête parente attendue.
6. Une interruption reprend la même intention avec la même empreinte et le même résultat de transformation ; une transformation différente exige une nouvelle opération autorisée.
7. Une étape partielle ou un échec conserve la source et ne devient jamais une tête valide.
8. Une migration inverse ou un retour vers une ancienne version n'est pas présumé sûr. Une correction après migration doit créer une nouvelle révision traçable depuis l'état courant, sans déplacer la tête vers une ancienne révision.

La rétention de la source après promotion, la profondeur de la chaîne, les versions supportées, les délais et la stratégie de migration restent soumis à DEC-48 et aux décisions produit/techniques ; aucun chiffre ni format n'est fixé ici.

### 19.5 Appareils de versions différentes et reconnexion

- Un appareil ancien qui revient après qu'un autre appareil a migré et promu une nouvelle révision doit d'abord consulter l'état autoritaire et les versions de la tête cloud.
- Il ne peut pas téléverser une sauvegarde selon son ancienne interprétation si le service ne garantit plus la compatibilité de cette écriture.
- Si une mise à niveau est requise, l'appareil ancien conserve sa copie locale intacte et non promue ; le joueur est informé que ses changements hors ligne ne sont pas encore synchronisés.
- Une migration préparée par deux appareils depuis la même révision source ne peut pas être promue deux fois comme si les transformations étaient équivalentes. La seconde candidate revalide la tête et devient conflit/récupération explicite si la première a déjà avancé la lignée.
- Une différence de build seule n'entraîne pas automatiquement un refus si la matrice de compatibilité déclare l'opération sûre ; inversement, une égalité de build ne remplace pas la validation des versions de schéma, contenu et règles.

### 19.6 Cas de conformité documentaires futurs

| ID | Scénario | Résultat exigé |
|---|---|---|
| SYNC-30 | Ancien APK se reconnecte après migration/promote depuis navigateur | Lecture/écriture évaluée selon la compatibilité déclarée ; aucune promotion avec une interprétation obsolète. |
| SYNC-31 | Schéma plus récent contenant un champ inconnu pour l'ancien client | Champ préservé sans interprétation si capacité démontrée ; sinon écriture bloquée et mise à niveau requise, sans suppression/default. |
| SYNC-32 | Contenu requis absent localement (espèce, objet, quête ou carte) | Distinguer paquet absent de référence invalide ; aucune substitution silencieuse. |
| SYNC-33 | Chaîne de migration source→cible incomplète ou non prise en charge | Migration refusée ; source et tête valide restent récupérables. |
| SYNC-34 | Migration interrompue après une étape intermédiaire | Candidate partielle non promue ; reprise idempotente ou abandon contrôlé sans altérer la source. |
| SYNC-35 | Deux appareils migrent simultanément depuis la même tête | Promotion conditionnelle ; une seule nouvelle tête, l'autre candidate reste conflictuelle/récupérable. |
| SYNC-36 | Migration réussie puis retour d'un appareil trop ancien | Appareil ancien mis à niveau ou limité à une lecture seule réellement sûre ; aucune écriture destructive. |
| SYNC-37 | Migration qui rencontre des données inconnues ou une référence retirée | Données préservées ou migration bloquée ; aucune suppression, valeur par défaut ou réinterprétation non approuvée. |
| SYNC-38 | Correction nécessaire après une migration promue | Nouvelle révision traçable depuis la tête courante ; aucun recul du pointeur vers la source historique. |

Ces scénarios complètent SYNC-01 à SYNC-29 et les cas SAVE-IMPORT existants. Ils sont documentaires, non exécutés et soumis à un GO pratique distinct.

**Décisions ouvertes :** matrice exacte des versions supportées, politique de compatibilité ascendante/descendante, capacité de conservation opaque, chaîne et outillage de migration, durée de support des anciens clients, rétention des sources et UX de mise à niveau. DEC-48 reste non arbitrée. Aucun mécanisme physique, format, calendrier, test ou POC n'est choisi ou réalisé.

## 20. Coordination durable des opérations inter-domaines

Cette section raccorde les contrats spécialisés d'échange et de combat au protocole général de synchronisation. Elle ne choisit pas un coordinateur physique, une transaction distribuée, une saga ou un broker.

### 20.1 Contrat commun

Une opération inter-domaines doit porter un identifiant stable, une empreinte canonique, un initiateur/coordinateur, les domaines propriétaires de chaque effet, les préconditions et versions de base, ainsi qu'un statut consultable. Les domaines participants valident leurs propres autorisations et invariants ; le coordinateur ne modifie pas leurs données directement.

Une étape préparée, réservée ou publiée en outbox n'est pas un résultat terminal. COMMITTED n'est exposé qu'après preuve durable de tous les effets requis. Une panne après une étape durable mais avant le statut global impose une reprise à partir du même identifiant/empreinte et la consultation de l'effet déjà commis ; aucune étape ne doit être appliquée deux fois.

Les événements sont publiés après durabilité de l'effet qu'ils décrivent. Une livraison répétée utilise un identifiant stable et le consommateur déduplique durablement avant tout effet. Les notifications et projections ne sont jamais l'autorité métier.

Si une transaction commune n'est pas disponible, la coordination doit définir des étapes récupérables et des états non terminaux. Une compensation n'est permise que si le propriétaire de l'effet a défini un inverse sûr, autorisé, idempotent et traçable. Sans compensation sûre, l'opération reste isolée en récupération ; elle n'est pas présentée comme réussie ou annulée.

### 20.2 Scénarios de conformité

| ID | Scénario | Résultat exigé |
|---|---|---|
| SYNC-39 | Étape durable, puis panne avant statut global | Reprise par même identité ; aucun double effet et aucun succès prématuré. |
| SYNC-40 | Domaines participants renvoient des résultats divergents ou indisponibles | Opération non confirmée ; consultation/récupération contrôlée. |
| SYNC-41 | Notification avant preuve durable de l'effet | Notification non autoritaire ; aucune confirmation métier. |
| SYNC-42 | Outbox répétée ou consommateur redémarré | Déduplication durable, aucun second effet. |
| SYNC-43 | Effet irréversible sans compensation définie | Récupération contrôlée ; pas de rollback fictif ni succès annoncé. |
| SYNC-44 | Mutation locale valide mais promotion cloud non confirmée | Copie locale signalée non synchronisée ; tête cloud inchangée. |
| SYNC-45 | Fencing/révocation entre deux étapes | Étapes suivantes bloquées si non autorisées ; effets déjà commis réconciliés par leur propriétaire. |

Ces scénarios complètent SYNC-01 à SYNC-38 et les cas TRADE/BA spécialisés. Ils sont documentaires, non exécutés ; mécanismes physiques et rétention restent ouverts.


## 21. Restauration d'infrastructure et réconciliation des preuves métier

### 21.1 Principe : restaurer des données n'annule pas les effets métier

Une restauration d'infrastructure peut remettre en ligne un état de stockage antérieur à des opérations qui avaient déjà produit des effets durables. Elle ne constitue donc pas, à elle seule, un rollback métier.

Avant toute réouverture des écritures après restauration, le périmètre restauré doit être identifié et isolé. Les statuts d'opération, preuves d'effets, événements publiés, inbox/outbox, curseurs et checkpoints doivent être comparés aux preuves indépendantes encore disponibles auprès des domaines propriétaires. Un statut restauré « en attente » ne suffit pas à conclure qu'un effet n'a jamais eu lieu ; un statut restauré « commis » ne suffit pas non plus si les preuves des effets requis manquent.

### 21.2 Identité et génération de restauration

Le processus de reprise doit pouvoir distinguer :
- l'identité stable de l'opération métier et son empreinte ;
- l'identifiant de chaque effet et son domaine propriétaire ;
- la génération ou le contexte de restauration utilisé pour diagnostiquer l'état remis en service ;
- les révisions, séquences, checkpoints et curseurs effectivement restaurés ;
- les preuves d'effets déjà commis et les événements déjà publiés/consommés.

La notion de génération de restauration est un besoin de traçabilité, pas l'approbation d'un compteur global, d'une époque technique ou d'un mécanisme particulier. La portée, l'autorité, la monotonie et la persistance d'un éventuel identifiant de génération restent à décider en P4/DEC-47.

### 21.3 Réconciliation avant reprise

Pour chaque opération dont l'état peut avoir été affecté par le point de restauration :
1. isoler l'opération et empêcher les nouveaux effets ainsi que les rejeux automatiques ;
2. retrouver son identité/empreinte et la liste des effets attendus ;
3. interroger les domaines propriétaires des effets, sans déduire leur état du seul coordinateur restauré ;
4. rapprocher les preuves propriétaires, le statut global, les événements/outbox/inbox, les séquences et les curseurs ;
5. classer l'opération comme entièrement commise, non commise avec preuve suffisante, partielle/récupérable, ou indéterminée/contradictoire ;
6. reconstruire ou corriger le statut global seulement à partir des preuves requises et avec une trace de réconciliation ;
7. ne réautoriser le traitement d'un événement que si son identité, son effet attendu et son absence de consommation durable sont établis ;
8. maintenir en quarantaine/lecture seule toute opération dont les preuves sont manquantes ou contradictoires.

Un événement redélivré après restauration n'est jamais une preuve qu'il n'a pas déjà produit son effet. L'inbox, le curseur ou le statut d'un consommateur restauré peut être en retard sur l'effet métier. Le propriétaire de l'effet doit fournir la preuve déterminante ou déclarer l'incertitude.

### 21.4 Snapshots, checkpoints et restauration partielle

Un point de sauvegarde cohérent doit documenter, selon les capacités réellement retenues, les relations entre données métier et mécanismes de livraison/consommation : opérations, étapes, outbox, inbox, identifiants de messages, séquences, checkpoints et curseurs. La cohérence ne peut pas être présumée si ces éléments proviennent de snapshots indépendants ou de domaines/shards restaurés à des points différents.

Une restauration partielle, par shard, zone ou domaine, doit rester isolée tant que les dépendances inter-domaines ne sont pas réconciliées. Les écarts de séquence ne doivent pas être comblés par rejeu aveugle ni par avancement artificiel d'un curseur. La réparation doit utiliser l'état propriétaire et les contrats spécialisés.

### 21.5 Barrières de sécurité

- Les suppressions, révocations et fences qui ont pris effet après le snapshot doivent rester effectives ; un snapshot ancien ne peut pas les annuler.
- Une opération de campagne restaurée ne peut pas déplacer une tête cloud vers une ancienne révision ; les règles de §18 restent applicables.
- Les opérations de migration restaurées doivent respecter les garanties non destructives de §19.
- Les opérations de trade restent régies par `POKEMON_TRADE_TRANSACTION_CONTRACT.md` ; aucune compensation ou seconde remise de Pokémon ne peut être déduite du seul statut restauré.
- Les combats, résultats scellés et récompenses restent régis par `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` ; une récompense ne doit pas être réappliquée parce que le registre de coordination ou l'inbox a reculé.

### 21.6 Cas de conformité documentaires futurs

| ID | Scénario | Résultat exigé |
|---|---|---|
| SYNC-46 | Le snapshot restauré indique « pending » alors que le domaine propriétaire prouve le commit d'un effet | Reconstituer le statut sans réappliquer l'effet ; conserver la preuve de réconciliation. |
| SYNC-47 | Le snapshot restauré indique « committed » mais une preuve d'effet requise est absente ou contradictoire | Isoler l'opération ; ne pas annoncer de succès global ni inventer un rollback. |
| SYNC-48 | Outbox restaurée en retard alors que le consommateur a déjà appliqué l'événement | Redelivery dédupliquée par preuve durable côté consommateur/propriétaire ; aucun second effet. |
| SYNC-49 | Inbox/cursor restauré en retard alors que l'effet métier a été commis | Ne pas rejouer sur la seule base du curseur ; réconcilier avec le propriétaire de l'effet. |
| SYNC-50 | Snapshot et journal/outbox proviennent de points temporels différents | Maintenir l'isolement jusqu'à preuve de cohérence ou récupération contrôlée. |
| SYNC-51 | Restauration partielle de domaines ou shards interdépendants | Pas de réouverture globale avant réconciliation des dépendances et invariants inter-domaines. |
| SYNC-52 | Un événement ancien est redélivré après restauration | Identité/empreinte et preuve de consommation déterminent le traitement ; aucun double effet. |
| SYNC-53 | Suppression ou révocation postérieure au snapshot | Fencing maintenu ; aucune résurrection ni nouvelle écriture protégée. |
| SYNC-54 | Révision de campagne ancienne présente dans le snapshot | La tête actuelle n'est pas reculée ; toute restauration choisie crée une nouvelle révision selon §18. |
| SYNC-55 | Statuts d'opération ou preuves propriétaires indisponibles | Opération isolée ; service concerné en mode non mutatif jusqu'à résolution. |
| SYNC-56 | Trade ou récompense de combat potentiellement déjà appliqué avant restauration | Application exclusive des contrats spécialisés ; aucune remise ou récompense répétée sur simple rejeu. |

Ces cas sont documentaires, non exécutés. Ils ne choisissent ni stratégie de backup/PITR, ni RPO/RTO, ni technologie, ni ordre universel de restauration, ni format de journal, ni durée de rétention, ni époque globale. Ils exigent une preuve indépendante suffisante ; si elle n'existe pas, l'état reste indéterminé et isolé.

## 22. Contrat minimal de preuve et autorité de réconciliation

### 22.1 Une preuve est liée à un effet précis

Une preuve recevable est rattachée sans ambiguïté à l'opération stable, à son empreinte, à l'effet attendu, à son domaine propriétaire et à la portée de données concernée. Elle distingue l'acceptation d'une demande, la préparation/réservation, le commit métier, la publication d'un événement, sa consommation et la notification au client. Ces faits ne sont pas interchangeables. Un accusé de transport, une notification, une entrée outbox/inbox ou un statut du coordinateur ne prouve pas à lui seul l'application de l'effet métier.

### 22.2 Critères minimaux de recevabilité

La preuve du domaine propriétaire doit permettre de vérifier, selon le type d'effet :
1. **Identité** : opération, empreinte, effet, cible et domaine concernés.
2. **Autorité** : producteur métier habilité ; le coordinateur transversal ne s'attribue pas la propriété.
3. **État** : fait précis attesté et frontière de commit correspondante.
4. **Ordre** : séquence/révision/époque locale et portée explicite ; aucune comparaison inter-domaines n'est présumée.
5. **Intégrité et provenance** : preuve attribuable au producteur autorisé et protégée contre altération/rejeu dans le modèle à concevoir.
6. **Complétude** : liste des effets requis et état de chacun ; une preuve partielle ne certifie pas le commit global.
7. **Contexte de restauration** : périmètre/génération de restauration concerné, ou déclaration explicite d'indépendance.
8. **Fraîcheur/validité** : preuve toujours valable au point de décision, face aux mutations, révocations et fences plus récents.

Une preuve absente, inaccessible, périmée, non attribuable, de portée différente ou contradictoire n'est pas convertie en « aucun effet ». Elle conduit à un état indéterminé et à l'isolement de l'effet concerné.

### 22.3 Matrice des autorités métier

| Effet | Autorité qui atteste l'effet métier | Preuve à rapprocher | Ce qui ne suffit pas |
|---|---|---|---|
| Tête/révisions de campagne | Domaine propriétaire de la campagne/sauvegarde | Révision, parent, empreinte, promotion conditionnelle et tête courante | Snapshot restauré ou curseur client seul |
| Propriété d'un Pokémon | Domaine de profil/campagne propriétaire des collections | Propriété courante et référence à l'opération mutatrice | Offre ou réservation d'échange |
| Échange entre profils | Autorité de transaction d'échange pour le résultat global, avec preuves des deux mutations auprès des domaines de profil | Même identifiant/empreinte, commit, transfert de chacun des Pokémon, résultat terminal | Confirmation, réservation, notification ou seul statut coordinateur |
| Résultat/récompenses de combat | Battle Authority pour le résultat tactique scellé ; domaine profil pour chaque conséquence durable | battle_id, result_id, séquence/empreinte du résultat et preuve de commit profil | Animation, résultat client, outbox ou seul RESULT_PENDING |
| Suppression/révocation/fencing | Autorité de compte/profil/installation propriétaire de l'état | Demande stable, portée, transition de fencing et état courant | Snapshot antérieur, drapeau client ou notification |
| Consommation d'événement | Domaine consommateur pour son effet ; messagerie uniquement pour la livraison | Identifiant/empreinte d'événement, effet appliqué ou déduplication durable, séquence | Accusé transport ou curseur isolé |
| Solde, inventaire, progression, récompense | Domaine métier propriétaire de la donnée | État durable et lien avec l'opération/effet causal | Coordinateur global ou journal non rapproché |

La matrice décrit des responsabilités logiques, pas des services physiques. Pour Trade, l'autorité de transaction ne remplace pas les preuves des deux collections ; pour Battle, la Battle Authority ne remplace pas la preuve que le domaine profil a appliqué les récompenses.

### 22.4 Décision de réconciliation

Le coordinateur collecte les attestations, vérifie leur correspondance et applique les transitions ; il ne fabrique pas une preuve propriétaire et ne transforme pas une absence de réponse en preuve négative.

- **CONFIRMED_COMMITTED** : tous les effets requis sont attestés par leurs propriétaires et liés à la même opération/empreinte.
- **CONFIRMED_NOT_APPLIED** : chaque propriétaire atteste l'absence d'effet et de commit concurrent ; reprise possible uniquement selon le contrat métier et après revalidation.
- **PARTIAL** : au moins un effet est attesté, mais tous les effets requis ne le sont pas ; récupération spécifique au domaine, sans rejouer les effets commis.
- **INDETERMINATE** : preuve manquante, invalide, périmée ou inaccessible ; aucune mutation ni déclaration de succès/échec définitif.
- **CONTRADICTORY** : attestations incompatibles ; quarantaine et résolution explicitement autorisée, sans arbitrage automatique.

Ces libellés sont logiques, pas des états API définitifs.

### 22.5 Cas documentaires supplémentaires

| ID | Scénario | Résultat exigé |
|---|---|---|
| SYNC-57 | Coordinateur fournit une preuve de commit sans attestation propriétaire | Refuser la certification globale ; isoler. |
| SYNC-58 | Preuve sans empreinte ou effet précis | Ne pas associer par approximation ; isoler. |
| SYNC-59 | Preuves valides pour certains effets seulement | PARTIAL ; récupérer seulement les effets manquants selon leur propriétaire. |
| SYNC-60 | Preuve d'absence ancienne suivie d'une mutation concurrente | Revalider au point de décision ; pas de reprise sur preuve périmée. |
| SYNC-61 | Trade déclaré commis mais une seule mutation de collection attestée | Ne pas confirmer globalement ni rejouer un transfert sans procédure propriétaire. |
| SYNC-62 | Résultat de combat scellé mais récompense profil non prouvée | Conserver le résultat terminal ; reprendre le commit profil sans recalculer le résultat. |
| SYNC-63 | Attestations de deux propriétaires contradictoires | Quarantaine ; aucune priorité arbitraire au coordinateur. |
| SYNC-64 | Preuve de suppression/fencing indisponible après restauration | Aucun accès/mutation protégé ne reprend. |

Cas documentaires non exécutés. Formats, signatures, clés, horodatages, stockage, quorum, arbitre de conflit et disponibilité restent à décider.
