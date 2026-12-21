# Account, Profile, and Cloud Save Model

**Status:** Architecture proposal — not implemented, not tested, and not yet approved as the final technical architecture.  
**Scope:** Logical data ownership, persistence, synchronization, campaign isolation, and multiplayer transaction boundaries.  
**Platform target:** Browser first, followed by Android APK; one account must be usable across both.

## 1. Purpose and design constraints

This document defines a technology-independent conceptual model. It does not select a game engine, database, cloud provider, authentication provider, backend framework, network protocol, or local discovery mechanism.

The model must preserve these project constraints:

- One user account works on browser and Android.
- One account may contain up to three independent game profiles.
- A profile's progression can be resumed on more than one registered device.
- Local play remains possible when network access is unavailable, subject to the limits of features that require an online authority.
- Online trades and competitive battles use authoritative services.
- Local Android-hosted sessions may be investigated over Wi-Fi; Bluetooth remains an optional, unproven alternative.
- In **Présence parallèle**, players can see and socially interact with one another while each campaign remains private and independent.
- No multiplayer participant may silently alter another participant's campaign, inventory, Pokémon, quests, NPC state, dialogue, events, or save data.

## 2. Four distinct identity and runtime concepts

These concepts must not be collapsed into one identifier or one lifecycle.

| Concept | Meaning | Lifetime |
|---|---|---|
| User account | Cross-platform identity, authentication, recovery, and account-level settings | Persistent |
| Game profile | One independent adventure slot; maximum three per account | Persistent until explicitly deleted |
| Device installation | A particular browser/app installation and its local cache or credentials | Replaceable |
| Session | A temporary play, social, battle, trade, or locally hosted session | Temporary |

### 2.1 Account

Conceptual fields:

- `account_id`: stable, opaque internal identifier.
- Authentication identities and credential metadata; never store raw passwords.
- Account status, recovery/security metadata, and creation/update timestamps.
- References to owned profiles and registered device installations.

Account identity is shared across supported platforms. A platform-specific installation is not a separate account.

### 2.2 Game profile

Conceptual fields:

- `profile_id`: stable identifier, unique independently of its display name.
- `account_id`: owning account.
- Display name and protagonist presentation choices.
- Creation time, last-played time, lifecycle status.
- Reference to the campaign state and its current valid save revision.

The account may own at most three active profiles. Each profile is an independent adventure. Profile names are not identifiers and need not be globally unique.

### 2.3 Device installation

Conceptual fields:

- `device_installation_id`: installation identifier, not a hardware serial number.
- Platform and client/build version.
- Last successful authentication and synchronization metadata.
- Revocable account-device association.

Uninstalling an application, clearing browser data, or revoking a device must not delete the account or its cloud profiles. Avoid collecting persistent hardware identifiers unless a separately approved security requirement makes them necessary.

### 2.4 Session

A session has its own identifier, purpose, participants, lifecycle, and expiry policy. Session state is not itself a campaign save.

Session categories include private gameplay, online presence, hosted local presence, trade, and battle. Ending or losing a session must not implicitly delete campaign progression.

## 3. Conceptual entity relationships

- One account owns zero to three active profiles.
- One account may be associated with multiple device installations.
- One profile has one authoritative campaign lineage, represented by a sequence of save revisions.
- A device may hold local cached copies of multiple profiles, subject to authentication and local storage policy.
- A session may reference participants and profile identities only as required for that session.
- Trade and battle records reference the relevant participants and session, but do not merge or own campaign state.

All identifiers are opaque and stable. Display names, device labels, and avatar presentation must never be used as relational keys.

## 4. Data ownership and persistence boundaries

| Data domain | Examples | Persistence concept | Authority |
|---|---|---|---|
| Account | Account ID, authentication links, recovery/security state | Cloud | Account/authentication service |
| Profile metadata | Profile ID, name, presentation, lifecycle | Cloud, with limited local cache | Profile service |
| Campaign | Story flags, quests, NPC/dialogue state, world events, player location | Local working copy + cloud revisions | Profile's campaign lineage |
| Collection and progression | Pokémon, party, PC, items, money, progression and other profile-owned state | Local working copy + cloud revisions | Profile's campaign lineage |
| Static game content | Species, moves, items, rules, map/content definitions | Versioned client/content distribution | Approved content release |
| Device installation | Installation ID, client version, sync cursor | Device + minimal cloud association | Device/account service |
| Presence | Online state, public avatar representation, social position, emotes | Ephemeral service state | Presence service |
| Trade | Offer, acceptance, validation, committed transfer | Transaction record as needed for recovery/audit | Trade service |
| Battle | Match participants, ruleset, actions/results as required | Session state; durable result record as appropriate | Battle service |

The exact division of campaign fields between local storage and cloud storage remains a technical decision. The logical ownership rule does not: campaign data belongs to one profile and must never be shared merely because its owner joins another player's session.

## 5. Save model and revision metadata

A save revision should conceptually include:

- Profile ID and campaign lineage ID.
- Unique revision ID and parent revision ID.
- Save schema/format version.
- Game content/build compatibility metadata.
- Creation timestamp generated by a trusted clock where available.
- Integrity verification data.
- Completion status and a reference to the last known valid revision.
- The serialized campaign state or a reference to its stored representation.

A save upload is not valid merely because bytes reached the server. It becomes a candidate revision only after validation, integrity checks, compatibility checks, and durable storage have succeeded.

### 5.1 Local and cloud copies

- The local copy supports responsive play and offline continuation.
- The cloud copy supports cross-device recovery and synchronization.
- The client must clearly distinguish saved locally, synchronization pending, synchronized, and synchronization failed.
- A failed or incomplete upload must not replace the last valid cloud revision.
- A failed download or migration must not destroy the existing usable local copy.
- Keep a bounded revision history or equivalent recovery mechanism. Retention duration and storage limits remain open technical/product decisions.

### 5.2 Synchronization rules

Do not use a blind **last write wins** policy for campaign state.

Before accepting an upload, compare its known parent/base revision with the current valid cloud head. If they match, the new revision may be accepted after validation. If they differ, treat the upload as a conflict.

Conflict handling must:

1. Preserve the current valid cloud revision.
2. Preserve the incoming local state as a recoverable candidate where feasible.
3. Identify the profile and divergent revision lineage.
4. Avoid silently merging story flags, inventories, Pokémon ownership, money, quest state, or other coupled game state.
5. Apply an explicit recovery path: resume from the current cloud revision, restore a selected recoverable revision, or use a separately designed and validated merge procedure.
6. Report the outcome clearly to the player.

A profile should normally have one active writer at a time. A server-managed write lease or equivalent coordination mechanism is a candidate approach, not a selected implementation. Lease expiry, device crash, offline play, and safe takeover require explicit policy. Offline progress may continue locally, but must not overwrite a newer cloud lineage without conflict resolution.

### 5.3 Save safety and migration

- Validate save structure and supported schema versions before loading.
- Migrations must be versioned, deterministic where possible, and non-destructive.
- Preserve the pre-migration revision until the migrated revision is validated.
- Reject or quarantine malformed, truncated, incompatible, or integrity-failing data; never replace a known-good revision with it.
- Recovery must target the affected profile only and must not alter the other profiles on the account.

## 6. Strict campaign isolation and Présence parallèle

The architecture separates two simultaneous contexts:

**Private campaign context**
- Owns the player's quests, story flags, NPC state, dialogues, events, encounters, Pokémon, party, PC, inventory, currency, progression, and save revisions.
- Is evaluated against that player's profile only.
- Continues to behave as the player's own adventure while another player is visible.

**Social presence context**
- Publishes only the data explicitly permitted for social display, such as a public avatar representation, position in the shared social space, connection state, and emotes.
- Receives other players' permitted presence data.
- May support explicitly approved social interactions, invitations, and session membership.
- Does not grant access to another player's private campaign state.

### 6.1 Required isolation rules

- Joining a friend never merges campaigns or save files.
- A visitor cannot complete, advance, or fail the host's quests through presence alone.
- NPC interactions, dialogue choices, story triggers, events, encounters, captures, and rewards resolve in the interacting player's own campaign context.
- A player's inventory, team, PC, money, and progression remain private and profile-owned.
- The host's campaign must not become the visitor's campaign, and vice versa.
- Shared visual presence must not imply shared world simulation or shared progression.
- Any future cooperative activity that intentionally shares an outcome requires a separately specified feature, explicit consent, and narrowly defined effects. It is not implied by Présence parallèle.

Position synchronization and social visibility must be designed to avoid leaking private or sensitive information. The exact fields visible to friends, privacy controls, retention, and anti-abuse rules remain open.

## 7. Authoritative service boundaries

| Operation | Required authority / rule |
|---|---|
| Private campaign simulation | The player's own campaign context |
| Save validation and cloud revision acceptance | Save/profile service |
| Cross-device synchronization | Save/profile service, with conflict detection |
| Online Pokémon trade | Authoritative trade service |
| Competitive online battle | Authoritative battle service and declared ruleset |
| Presence and social position | Presence/session service |
| Invitations and session membership | Session service, with participant consent |
| Local hosted session | Host/client protocol to be evaluated; must not bypass campaign isolation |

### 7.1 Trade transaction

A trade must be atomic from the players' perspective:

- Validate both participants, profile eligibility, Pokémon ownership, trade restrictions, and current state.
- Lock or otherwise reserve the assets involved for the transaction.
- Commit both sides together, or commit neither side.
- Make retries safe through transaction identity/idempotency.
- Recover safely from disconnects, duplicate requests, and partial network failures.
- Never duplicate or destroy a Pokémon as a result of retry or interrupted confirmation.

The authoritative service, transaction storage, and detailed rollback/recovery protocol remain to be selected.

### 7.2 Competitive battle session

The battle service must define the authoritative ruleset, legal team validation, action resolution, turn deadlines, disconnect/reconnect handling, abandonment, and result finalization. A battle result must not be accepted from an untrusted client without server-side validation appropriate to the chosen design.

Battle records should contain only the information required for result verification, player history, support, and any approved anti-cheat process. Retention and visibility are open decisions.

## 8. Local Android sessions: Wi-Fi and Bluetooth

Wi-Fi local hosting is the first local-network option to investigate. Bluetooth is an optional alternative and is not assumed feasible or equivalent.

Any local session design must specify:

- Host discovery and invitation/consent.
- Authentication or session admission without exposing account credentials.
- Session ownership, host departure, timeout, and recovery.
- Supported player count and network limits.
- Version and content compatibility checks.
- Message validation and protection against malformed or hostile clients.
- Whether a local session can operate without internet and which features are consequently unavailable.
- How local session state remains separate from each player's persistent campaign.

A locally hosted session is not an alternative authority for cloud accounts, cloud saves, online trades, or competitive results unless a future architecture explicitly defines and secures such a capability.

## 9. Security, privacy, and reliability requirements

The eventual implementation must address:

- Secure authentication and account recovery.
- Short-lived session credentials and revocation of lost devices.
- Authorization checks for every profile and session operation.
- Encryption in transit and appropriate protection at rest.
- Server-side validation of trades, battle outcomes, save revisions, and client-supplied identifiers.
- Rate limits, abuse prevention, replay protection, and idempotent transaction handling.
- Minimal collection of personal and device data.
- Explicit privacy settings for presence, invitations, and social visibility.
- Data export/deletion policy and clear separation between account deletion and profile deletion.
- Backups, monitoring, incident recovery, and documented retention periods.

These are requirements to carry into the technical architecture, not claims that controls already exist.

## 10. Failure and recovery scenarios to design

| Scenario | Required safe outcome |
|---|---|
| App/browser closes during save upload | Last valid cloud revision remains usable |
| Device loses network during play | Local state remains intact; later sync detects divergence |
| Same profile is changed on two devices | Conflict is detected; neither version is silently discarded |
| Device is lost or revoked | Account and cloud profiles remain recoverable |
| Profile migration fails | Pre-migration revision remains recoverable |
| Trade disconnects mid-commit | Both transfers complete or neither does |
| Player leaves a presence session | Other campaigns and persistent profile data remain unchanged |
| Host leaves a local session | Session ends or follows an explicit host-transfer policy; no campaign corruption |
| Duplicate battle/trade request arrives | Idempotency prevents duplicate effects |

## 11. Decisions intentionally left open

The following must be compared and decided during technical architecture, using the independent feasibility audit as an input:

- Authentication provider and account recovery approach.
- Backend hosting model and service decomposition.
- Database and object/blob storage choices.
- Save serialization, compression, integrity, and encryption formats.
- Revision retention and conflict-resolution UX.
- Online transport and real-time messaging protocol.
- Session discovery, matchmaking, and presence implementation.
- Wi-Fi local discovery and transport on Android.
- Whether Bluetooth is feasible and worth supporting.
- Battle authority model and anti-cheat scope.
- Privacy defaults, retention, deletion, and data-export policy.
- Operational cost, scaling, monitoring, backup, and disaster recovery.
- Browser/Android compatibility constraints and minimum supported versions.

No technology is selected by this document.

## 12. Acceptance criteria for the future architecture

The architecture phase is not complete until the proposed design can demonstrate, by design review and later authorized tests, that:

1. The same account can authenticate on browser and Android.
2. The account can own no more than three independent profiles.
3. Each profile can be resumed on another device without mixing profile state.
4. Save conflicts cannot silently destroy a valid revision or overwrite divergent progress.
5. Failed uploads, downloads, and migrations preserve a recoverable valid save.
6. Presence shows permitted social data without exposing or mutating another campaign.
7. Each player's quest, NPC, dialogue, event, encounter, collection, inventory, and progression state remains independent during presence sessions.
8. Online trades cannot partially commit or duplicate Pokémon.
9. Competitive battles have a defined authoritative result and disconnect policy.
10. Wi-Fi local sessions preserve campaign isolation; Bluetooth is either separately justified or explicitly excluded.
11. Security, privacy, operational cost, and recovery requirements are addressed.
12. The design is compatible with the selected browser-first and Android distribution strategy.

## 13. Complement de persistance

Le cycle de vie détaillé des données, la promotion des révisions, les frontières transactionnelles, les règles hors ligne et les politiques de suppression/export sont complétés dans [`PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`](PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md). Ce complément précise les invariants sans choisir de stockage, de format ni de fournisseur.

## 14. Status and next step

This is a conceptual architecture document only. It does not authorize implementation, prototyping, engine selection, backend selection, or testing.

Next architecture work: reconcile this model with the independent multiplayer feasibility audit when the owner explicitly authorizes IA2 to begin that mission; then review the combined architecture and resolve open decisions before any development authorization.


## 15. Invariants de sécurité — compte, profils et sauvegardes

Le modèle de menaces dédié `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` et le contrat client/service §26 précisent les invariants suivants, sans fixer de technologie.

### 15.1 Compte et session
- L'identité du compte est établie par une session vérifiée ; le client ne peut pas choisir librement le compte propriétaire d'une opération.
- Les sessions et associations d'installations ont un cycle de vie révocable distinct de celui du compte et des profils.
- Une installation révoquée ne conserve aucun droit du seul fait qu'elle possède un cache local ou une ancienne référence de session.
- Les parcours de récupération et de liaison d'identités doivent prouver le contrôle requis et ne pas divulguer l'existence de comptes tiers.

### 15.2 Isolation et quota des profils
- Toute lecture ou mutation de profil vérifie côté autorité l'appartenance du `profile_id` au compte authentifié.
- Le nom affiché n'est jamais une clé d'autorisation.
- Le maximum de trois profils actifs est vérifié atomiquement avec la création ; deux créations concurrentes ne peuvent dépasser le quota.
- Une suppression, restauration ou migration est strictement limitée au profil ciblé et ne modifie pas les autres profils du compte.

### 15.3 Sauvegardes et mutations durables
- Une sauvegarde entrante reste une candidate tant que l'autorisation, la lignée, la révision parente, la compatibilité, l'intégrité et la validation métier ne sont pas acceptées.
- Une empreinte valide ne transforme pas des données de jeu manipulées en données légitimes.
- Les mutations durables utilisent une identité d'opération stable ; une répétition ne crée pas un second effet.
- Un rollback, import ou conflit ne remplace pas silencieusement une tête valide et ne fusionne pas implicitement des ressources couplées.
- Une restauration crée une nouvelle révision rattachée au profil autorisé ; elle ne transplante pas la progression vers un autre profil.

### 15.4 Présence et confidentialité
Les flux de présence, invitations, notifications et diagnostics n'exposent que des attributs explicitement autorisés. Ils ne constituent jamais une voie indirecte de lecture de campagne, d'équipe, d'inventaire, de quêtes ou de sauvegardes.

### 15.5 Statut
Ces invariants sont des exigences documentaires. Les durées de session, mécanismes de révocation, règles de liaison, protections cryptographiques, politiques de journaux et mécanismes transactionnels restent à arbitrer et à démontrer. Aucun contrôle n'est déclaré implémenté ou testé.


## 16. Suppression du profil — états visibles et propriété des données

Le cycle complet est décrit dans `PERSISTENCE_DELETION_RETENTION_AND_ORPHAN_RECOVERY.md`. Les contrats d'autorisation et client/services définissent respectivement les contrôles d'accès et les statuts consultables.

- Le service Profil reste propriétaire de l'existence, de l'identifiant, de l'appartenance, du cycle de vie et du quota du profil.
- La campagne reste propriétaire de son état métier ; Synchronisation/Sauvegarde reste propriétaire de ses révisions, branches, candidates et transferts ; ces domaines traitent les instructions de suppression sans abandonner leur autorité.
- Un profil en suppression n'est plus considéré comme un profil jouable dès que son fencing est effectif, même si des opérations de nettoyage restent en attente.
- La suppression logique, la rétention exceptionnelle et la purge physique sont des notions distinctes. Le champ conceptuel `lifecycle_status` ne suffit pas à prouver l'effacement de toutes les copies.
- La tête cloud, les révisions historiques, branches divergentes, candidates, objets temporaires et projections dérivées doivent être rattachés au profil et inventoriés avant nettoyage.
- Une restauration depuis une sauvegarde d'infrastructure doit être réconciliée avec les suppressions déjà validées avant réouverture des accès.
- Une copie locale hors ligne ou un export déjà téléchargé ne peut pas être garanti effacé à distance ; une ancienne copie ne doit toutefois jamais retrouver le droit de synchroniser après fencing.
- La règle de quota reste « trois profils actifs maximum ». La place n'est pas libérée par la seule demande, par le blocage des accès ou par une tâche partielle ; le point de libération est DEC-38, encore ouvert.

**Références de contrat :** `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` §12 ; `CLIENT_SERVICE_CONTRACTS.md` §27 ; `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` §10.

**Statut :** complément conceptuel ; aucune politique de rétention, règle de récupération, technologie ou implémentation n'est choisie.
