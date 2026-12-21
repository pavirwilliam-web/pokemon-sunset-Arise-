# Business data model catalogue and ownership

**Project:** Pokémon Sunset Arise  
**Owner:** P2 / ChatGPT  
**Date:** 21 December 2026  
**Status:** Technology-independent logical data catalogue; not an approved physical schema, not implemented and not tested.  
**Purpose:** Consolidate the principal business entities, ownership boundaries, relationships, lifecycle and integrity invariants needed by P2.04.  
**Primary references:** `LOGICAL_GAME_ARCHITECTURE.md`, `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md`, `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md`, `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`, `CAMPAIGN_PROGRESSION_AND_STORY_GATE_ARCHITECTURE.md`, `POKEMON_TRADE_TRANSACTION_CONTRACT.md`, `BATTLE_AUTHORITY_DETAILED_CONTRACT.md`, `BATTLE_AUTHORITY_MODEL_AND_RESULT_COMMIT.md`.

## 1. Purpose and modelling rules

This catalogue answers four questions for each major data group:

1. What business concept must be represented?
2. Which logical domain owns its authoritative state?
3. Which other concepts may reference it?
4. Which invariants must survive save, reconnect, retry, migration and cross-device use?

It deliberately does **not** choose SQL/NoSQL, tables, document collections, object storage, serialization formats, ORM models, API payloads, database indexes, or physical service placement.

### 1.1 Modelling conventions

- Every persistent business entity has a stable opaque identifier. Display names, species names, trainer names and UI labels are not identifiers.
- A reference to an entity does not transfer ownership of that entity.
- Static content definitions and mutable player-owned instances are separate concepts.
- Derived values must identify the source facts and definition/version from which they were derived.
- Ephemeral session data must not silently become campaign save data.
- Cross-domain operations must declare the initiator, authoritative owner, idempotency identity, preconditions and durable outcome.
- Client-supplied identifiers select a target; they do not prove authorization.
- Exact field types, constraints, indexes and physical relations remain implementation decisions.

## 2. Domain ownership summary

| Domain | Owns authoritative state for | Does not own |
|---|---|---|
| Account / Identity | Account identity, authentication links, recovery/security state, account sessions | Campaign, Pokémon, inventory or battle state |
| Profile | Profile identity, account ownership, profile lifecycle and profile-level metadata | The rules or content definitions of a campaign |
| Campaign / Profile | One profile's adventure state, world progress, quests, route milestones, NPC/event state, player location and progression | Account credentials, another profile's campaign, online match simulation |
| Pokémon collection | Ownership and organization of individual Pokémon, party and PC/boxes for a profile | Species/form definitions, battle authority or trade transaction lifecycle |
| Content catalogue | Versioned species, forms, moves, abilities, items, rules, maps and other static definitions | Player-specific mutable instances |
| Inventory / Economy | Profile-owned item quantities, currency balances and completed economy operations | Pokémon instance internals, battle simulation, shop content definitions |
| Battle Authority | Live match state, accepted command order, match RNG, battle event sequence and terminal outcome | Persistent profile ownership, save revisions, campaign quest state |
| Trade | Trade offer/terms, confirmations, reservations and transfer transaction outcome | Permanent Pokémon collection ownership outside the atomic commit boundary |
| Save / Synchronization | Save revisions, lineage, validation, promotion, conflict and recovery metadata | Business meaning of campaign state or ownership of its contents |
| Presence / Session | Temporary membership, permitted social representation, connection and session lifecycle | Private campaign, inventory, Pokémon ownership or quest state |

A domain may read another domain's data through an authorized contract. Reading does not make the reader the owner. Likewise, inclusion of multiple profile-scoped domains in one campaign save lineage is an aggregate/persistence boundary, not evidence that Campaign / Profile owns or may directly mutate each domain's facts.

## 3. Identity and profile entities

### 3.1 Account

**Owner:** Account / Identity.

Conceptual attributes:
- `account_id`: stable opaque identifier.
- Authentication identity references and credential metadata.
- Account status and security/recovery metadata.
- Creation and update timestamps.
- References to owned profiles and registered installations.

Invariants:
- Raw passwords are never stored as ordinary account fields.
- Account identity is shared across Web and Android.
- Account deletion and profile deletion are separate lifecycle operations.
- Account identifiers are never exposed as proof of authorization.

### 3.2 GameProfile

**Owner:** Profile.

Conceptual attributes:
- `profile_id`, `account_id`.
- Display name and protagonist presentation choices.
- Lifecycle status, creation time and last-played metadata.
- Campaign lineage reference and current valid save head reference.

Invariants:
- One account may own at most three active profiles.
- A profile belongs to exactly one account at a time under the current model.
- Display name is not a key.
- Profile deletion/archival must coordinate with save retention and recovery policy; those retention choices remain open.

### 3.3 DeviceInstallation

**Owner:** Account / Device association.

Conceptual attributes:
- `device_installation_id`, `account_id`, platform and client/build version.
- Last authentication and synchronization metadata.
- Revocation/status metadata.

Invariants:
- An installation is not an account and not a profile.
- Reinstalling or clearing local data does not delete the cloud profile.
- Avoid persistent hardware identifiers unless separately justified and approved.

### 3.4 AuthenticatedSession

**Owner:** Account / Identity for authentication; Session domain for activity session lifecycle.

Conceptual attributes:
- `session_id`, authenticated account reference, issuance/expiry metadata, revocation state.
- Session purpose and permitted scope where required.

Invariants:
- A session credential is not a profile identifier.
- Authorization for a profile or operation is checked by the domain owning that resource/action.
- A local multiplayer session must not inherit account credentials or profile write authority.

## 4. Campaign and world entities

### 4.1 Campaign

**Owner:** Campaign / Profile.

Conceptual attributes:
- `campaign_id`, `profile_id`, campaign lineage reference.
- Content/progression definition versions used by the campaign.
- Current accepted campaign revision.
- Campaign lifecycle and current world context.

Invariants:
- One profile has one authoritative campaign lineage at a time.
- Campaign state is private to that profile.
- A visitor in Présence parallèle cannot mutate the host's campaign.
- Campaign state is not the same object as a cloud save revision; revisions represent recoverable versions of campaign state.

### 4.2 WorldState

**Owner:** Campaign / Profile; static map definitions belong to Content Catalogue.

Conceptual attributes:
- Current map/area reference and player position/orientation.
- In-game elapsed time and current time-period state.
- Current weather/environment state where persistent.
- World-event state and references to active or completed triggers.
- Local entity/interaction state that must persist.

Invariants:
- Runtime map definitions and player-specific world state are separate.
- The phone's real-world clock is not the authoritative game clock.
- A world transition must not leave the campaign with an invalid map/position pair.
- Spawned entities and temporary events require explicit persistence/expiry semantics; they are not all automatically saved.

### 4.3.1 Encounter, mass-outbreak and spawned-entity lifecycle

**Owner:** Campaign / Profile for campaign-specific active/completed occurrence state; Content Catalogue for eligible species, placement and encounter definitions. Runtime presence may be ephemeral until a gameplay outcome requires a durable campaign fact.

The approved B2 encounter specification distinguishes grass encounters, visible map Pokémon and trainer detection; visible wild Pokémon can be captured directly without entering battle. B2 also defines mass outbreaks at specific island locations: one species per outbreak, a seven-minute duration, at most twelve simultaneous individuals, and a replacement individual fifteen seconds after a capture while the outbreak remains active. Trigger probability and renewal after an outbreak ends remain open.

The current logical model does not yet define:
- a stable identity and uniqueness scope for each outbreak occurrence, distinct from its reusable content/placement definition;
- stable identity and lifecycle linkage for each spawned individual, including the relationship between a visible individual, its battle/capture attempt and its resulting captured Pokémon instance;
- which spawn/position/runtime facts are ephemeral versus which outcomes must be recorded durably in campaign state;
- expiry, interruption, reconnect and save/restore behavior for an outbreak and its pending replenishment, without assuming that a seven-minute runtime is necessarily persisted across offline or reload boundaries;
- idempotent handling of capture and replacement so retries cannot capture the same individual twice or create duplicate replacements.

These are model/persistence gaps, not permission to alter the approved gameplay values. Do not infer a new spawn count, timer policy, respawn rule, persistence duration or physical key. The content catalogue and the campaign-owned occurrence/instance state must remain separate.

### 4.3 WorldContentDefinition

**Owner:** Content Catalogue / release.

Conceptual attributes:
- Stable content key, content package/version.
- Map/area definitions, connections, entrances, collision and trigger data.
- NPC and encounter placement references.
- Compatibility and dependency metadata.

Invariants:
- Content definitions are versioned and immutable within a published content version.
- A campaign references the content version it requires.
- Specific regional maps, routes and placements remain dependent on the owner's scenario/cartography inputs.

### 4.4 NPCState and WorldEventState

**Owner:** Campaign / Profile for player-specific state; Content Catalogue for base definitions.

Conceptual attributes:
- Definition reference and campaign/profile reference.
- State flags, interaction status, event/trigger status.
- Relevant dialogue branch or choice references where the state must persist.
- Completion source/revision metadata.

Invariants:
- The definition of an NPC/event is not the same as the player's state for that NPC/event.
- NPC/event state is campaign-scoped, but the current sources do not define a stable state-record identity or uniqueness scope for a given campaign and content-definition instance; nor do they define whether dialogue-choice history is a separate durable entity or only a field/reference within NPC/event state. Do not infer one row per NPC, per event, per interaction, or a replay policy without approved scenario rules.
- World-event trigger identity, repeatability/expiry, and the relationship between an active trigger instance and its durable completion/reward fact must be explicit before physical modelling. The campaign progression contract establishes idempotent milestone/gate effects, but does not settle the general lifecycle of every world event.
- State is scoped to one campaign.
- An event that grants a reward must be applied idempotently.
- Narrative content and dialogue text are not invented by this architecture catalogue.

## 5. Progression and quest entities

### 5.1 QuestDefinition and ObjectiveDefinition

**Owner:** Content Catalogue.

Conceptual attributes:
- Stable definition keys and content version.
- Prerequisites, objective structure, completion rules and reward references.
- Localization/presentation references where required.

Invariants:
- A definition is static content, not a player's quest progress.
- Exact quest lists, objective text and rewards must come from approved functional/scenario data.

### 5.2 QuestInstance and ObjectiveProgress

**Owner:** Campaign / Profile.

Conceptual attributes:
- `quest_instance_id`, campaign reference and quest-definition/version reference.
- Lifecycle state (not started, active, completed, failed or other approved states).
- Objective progress facts, completion source and timestamps/revision.
- Reward-claim/application state where rewards are separate effects.

Invariants:
- A quest instance belongs to one campaign.
- Repeated delivery of the same completion fact cannot create duplicate rewards.
- A failed or interrupted session must not silently reset a durable quest.
- Exact state vocabulary and failure semantics remain subject to P1 functional rules.



### 5.5 Quest completion, reward claim and reward application

**Logical ownership:** Campaign / Profile owns the quest instance, objective completion facts and the campaign-side eligibility/claim state. Inventory / Economy owns currency and item quantities and the durable economy operations that change them. The protagonist's experience/progression is a campaign-owned fact. Content Catalogue owns the versioned reward definitions and their approved values.

B4 confirms that quests may grant resources, Poképièces and protagonist experience, and explicitly excludes direct Pokémon experience from quest rewards. The actual quantities and reward tables remain content inputs. The current logical model does not yet define:
- the durable identity and uniqueness scope of a reward claim/grant, including whether the claim is per quest instance, objective, reward definition or another approved unit;
- the distinct durable states/evidence for objective completed, quest completed, reward eligible, claim accepted and each reward effect applied; these must not be collapsed into one ambiguous completion flag;
- the canonical link from a campaign-side claim to the corresponding EconomyOperation and its item/currency effects, and to any protagonist-experience effect;
- how a partially applied multi-domain reward is represented and resumed if campaign progress/claim state commits but one or more Economy effects do not, or if an acknowledgement is lost;
- how retries and duplicate completion/claim events return the existing outcome without issuing a second item, currency or protagonist-experience grant.

The general persistence contract already requires stable operation identity/footprint, durable per-domain effects, recoverable coordination and no blind replay. Battle Authority's result_id idempotency applies to battle-result commits; it does not by itself define a quest-reward claim identity. Do not create a second battle reward path or assume a quest reward is a battle result. A physical transaction, outbox/inbox or coordinator is not selected here, and no claim policy, reward cardinality, amount or key is inferred.

### 5.3 ProgressionMilestone and RouteProgress

**Owner:** Campaign / Profile.

Conceptual attributes:
- Stable milestone key and campaign reference.
- Completion status and accepted source reference (battle result, interaction, item placement, etc.).
- Completion revision and progression-definition version.
- Three route aggregates for the confirmed campaign model: Humans, Myths and Wild World.
- Derived percentage/value and the milestone facts used to derive it.

Invariants:
- Milestone facts are the source evidence; displayed route percentages are derived/validated values.
- The Coliseum gate requires each of the three routes to be at least 70% and a subsequent Watson interaction.
- The exact route objective catalogue, weights, rounding and percentage formula remain open; do not infer them from the threshold milestone.
- A battle result is an input to campaign progression, not a direct write to the campaign.

See `CAMPAIGN_PROGRESSION_AND_STORY_GATE_ARCHITECTURE.md`.

### 5.4 StoryGate and CampaignUnlock

**Owner:** Campaign / Profile.

Conceptual attributes:
- Gate key, campaign reference and state (locked/eligible/activated as appropriate).
- Prerequisite evaluation reference.
- Activation command/event identity and resulting quest/unlock reference.

Invariants:
- Eligibility and activation are distinct.
- An eligible gate does not activate without its required interaction.
- Retried activation returns the existing result and cannot create duplicate quest instances or rewards.
- Exact downstream Coliseum content remains scenario-owned.

## 6. Pokémon catalogue and owned instances

### 6.1 SpeciesDefinition and FormDefinition

**Owner:** Content Catalogue.

Conceptual attributes:
- Stable species/form keys and National Dex/content identifiers.
- Types, base stats, ability slots, gender/form metadata and other approved species data.
- Compatibility/version metadata and source/provenance references.

Invariants:
- Species/form definitions are static versioned content.
- A regional Pokédex inclusion is a content selection, not a separate ownership model.
- No regional roster or unsupported species/form data is invented here.

### 6.2 MoveDefinition, AbilityDefinition, ItemDefinition and RuleDefinition

**Owner:** Content Catalogue.

Conceptual attributes:
- Stable definition key and version.
- Functional parameters, compatibility and references to other definitions.
- Provenance and content-release metadata.

Invariants:
- Definition data is distinct from a Pokémon's current moves/ability or an inventory's item quantity.
- Rule definitions used by a battle must be pinned to the match's declared rules/content versions.
- Functional behaviour is governed by approved B1–B8 and other P1 documents, not redefined by this catalogue.

### 6.3 OwnedPokemon

**Owner:** Pokémon collection domain within a profile.

Conceptual attributes:
- Stable `pokemon_instance_id`, owning `profile_id`.
- Species/form definition references and content version compatibility.
- Level, experience, current HP/status where persistent, nature, ability, IVs, EVs, moves, a held-item slot/reference where required by P1, and other individual state required by P1.
- The held-item reference is not, by itself, a second item-ownership record; the authoritative custody/counting relationship between a held item and inventory is not yet specified.
- B3 §11.1 explicitly separates held items and automatically consumed Berries from ordinary bag combat actions, and §11.1's closing notes defer them to a dedicated held-item system. The reviewed B3 rules therefore do not define an inventory-use operation or durable consumption contract for an automatically triggered held Berry.
- The Trade contract §5 explicitly leaves held-item eligibility and exchange effects to approved P1 rules. Its atomic commit currently transfers the two Pokémon collection ownership records; it does not specify whether a held item follows the Pokémon, is detached, or causes an Inventory / Economy mutation. No such behavior may be inferred from Pokémon-only atomicity.
- Acquisition/provenance metadata where needed for legality, trade and support.
- Current collection location/state (party, PC box, temporary transaction reservation or other approved state).

Invariants:
- Each owned Pokémon has one stable instance identity independent of species/form.
- Exactly one profile owns a Pokémon outside a committed trade transfer.
- A trade reservation does not transfer ownership.
- A battle snapshot is not the mutable owned Pokémon instance.
- Battle changes affect persistent Pokémon only through an authorized, validated result/consequence flow.
- Individual fields and legality constraints must be reconciled with the final P1/B6–B8 specifications and content catalogue.

### 6.4 Party and PCStorage

**Owner:** Pokémon collection domain.

Conceptual attributes:
- Profile reference.
- Ordered active-party membership.
- PC box/container definitions and ordered membership.
- Team/box revision metadata.

Invariants:
- A Pokémon cannot occupy two collection positions simultaneously.
- Party size and legal composition follow the approved functional rules.
- Collection mutations are profile-scoped and must respect active trade/battle reservations.
- Exact box capacity and UI organization are not chosen here unless already fixed by functional specifications.
- The catalogue does not yet define stable identities for party/box positions, the uniqueness key for an ordered membership, or the exact cardinality/ownership relation between a PC box and its contained Pokémon references. The existing single-position invariant remains authoritative at the logical level; physical slot keys, ordering constraints and box limits must not be inferred.

### 6.6 CaptureAttempt and PokémonAcquisition

**Logical ownership:** the capture interaction/result is produced by the encounter or battle flow; Pokémon collection owns the resulting OwnedPokemon; Inventory / Economy owns the Poké Ball quantity and its consumption. This is a cross-domain acquisition, not a transfer of ownership from the encounter or battle.

B2/B6 define both in-battle capture and direct capture without creating a battle. A failed attempt consumes the Ball; a successful capture creates an owned Pokémon and places it in the party or PC under the approved capacity rules. The current entity catalogue does not yet define:
- a stable identity and durable outcome record for each capture attempt, including direct captures that have no battle_id / BattleResult;
- the canonical source reference connecting the targeted encounter individual, capture attempt, consumed Ball operation and newly created pokemon_instance_id;
- how a repeated request or a lost response resolves to the same accepted outcome, without consuming another Ball or creating a second Pokémon;
- the recoverable boundary between the Inventory / Economy consumption and Pokémon collection acquisition if the two owners cannot commit together;
- how an in-battle capture outcome is distinguished from ordinary battle victory rewards and how the final capture result is consumed exactly once.

These are model and cross-domain recovery gaps. Do not assume a physical transaction, invent a new gameplay rule, or change B2/B6 capture odds, Ball consumption, party/PC placement or encounter behavior. The source documents define the gameplay outcome, but not the complete durable identity/hand-off contract for capture acquisition.

### 6.5 SavedTeam / TeamPreset

**Owner:** Pokémon collection domain.

Conceptual attributes:
- Stable team preset identity, profile reference, display name and ordered Pokémon references.
- Creation/update revision and availability state.

Invariants:
- A preset is a reference/selection convenience, not a second owner of its Pokémon.
- A preset may become invalid when a Pokémon is transferred or otherwise unavailable; it must not duplicate the instance.
- Whether and how competitive team presets are exposed remains a product/functional detail.

## 7. Inventory and economy entities

### 7.1 InventoryEntry

**Owner:** Inventory / Economy.

Conceptual attributes:
- Profile reference, item-definition key/version and quantity for inventory-held quantities.
- Optional lot/provenance metadata only if required by item rules.
- Revision/update metadata.
- The relationship between inventory-held quantities and items assigned to Pokémon held-item slots must be defined by the item/equipment model; this catalogue does not assume that the same unit is counted in both places.

Invariants:
- Item definition and owned quantity are distinct.
- Quantity cannot be negative.
- Item use, consumption, reward and trade-like transfer must be validated and idempotent where retries can repeat effects.
- Combat item action timing/consumption follows B3; this catalogue does not restate those rules.

### 7.2 CurrencyBalance and EconomyOperation

**Owner:** Inventory / Economy.

Conceptual attributes:
- Profile reference and currency definition (Poképièces under current project terminology).
- Current balance or ledger-derived balance.
- Stable operation identity, operation type, amount, source/reason, result and revision.

Invariants:
- A currency mutation has one authoritative owner and a durable operation identity.
- A repeated reward or purchase command cannot credit/debit twice.
- Balance cannot become negative unless an explicitly approved mechanic permits it.
- The architecture does not invent prices, stocks, recipes, or vendor inventories.


### 7.4 Item definitions, consumables, key/quest items and storage boundary

**Definition ownership:** Content Catalogue owns versioned ItemDefinition records and their static classification/parameters. This is distinct from any profile-owned quantity, campaign fact or Pokémon-held reference.

**Quantity ownership:** Inventory / Economy owns profile-owned quantities represented by InventoryEntry and the durable operations that acquire, consume or otherwise mutate those quantities. B3 defines the combat-use subset and explicitly excludes key items and items exclusively usable outside combat from combat actions; it does not define the complete out-of-combat inventory or its custody model.

**Campaign relationship:** Campaign / Profile owns quest and progression facts. The reviewed sources do not establish whether a key/quest item is represented as an InventoryEntry quantity, a campaign progression flag/reference, both under a defined non-duplicating relationship, or another approved model. No ownership or duplication rule is inferred here. A quest reward that changes campaign progression remains distinct from a resource/item quantity effect owned by Inventory / Economy.

**Storage boundary:** P1.14 explicitly leaves categories, capacity, stacking, key/quest items, transfer to PC or storage, and out-of-combat acquisition/consumption unresolved. The current PCStorage entity describes Pokémon collection storage; it does not establish that item quantities can be placed in Pokémon PC storage. No item-storage container, capacity, transfer path, stacking rule or persistence behavior is assumed.

The model therefore requires an explicit functional source before fixing: (1) which item classes are quantity-bearing inventory entries versus campaign-state facts; (2) whether key/quest items can be consumed, lost, transferred or retained across quest/campaign transitions; (3) whether any item storage exists outside the carried inventory and how its owner relates to Inventory / Economy; and (4) the stable identity/idempotency and recovery contract for acquisition, consumption and transfer operations. These are open dependencies, not proposed gameplay rules.

### 7.3 ShopDefinition and CraftingRecipeDefinition

**Owner:** Content Catalogue.

Conceptual attributes:
- Stable shop/recipe key and content version.
- Item references, availability conditions, cost/ingredient definitions and presentation metadata.

Invariants:
- Shop/recipe definitions are not player inventory.
- A purchase or crafting operation is validated by Inventory / Economy against current campaign eligibility and available quantities.
- Actual catalogues and prices remain content/functional inputs.

## 8. Battle, trade and session entities

### 8.1 BattleAdmissionSnapshot

**Owner:** Admission/profile boundary creates and validates the snapshot; Battle Authority owns the accepted match input once admitted.

Conceptual attributes:
- `battle_id`, participants and authorized profile references.
- Team/owned-Pokémon snapshot references or immutable admitted data.
- Format, ruleset/content/simulator versions and admission validation metadata.

Invariants:
- The snapshot is immutable after match admission.
- The client cannot replace admitted Pokémon or rules after the match begins.
- The snapshot is not the persistent owner of the Pokémon.

### 8.2 BattleSession, BattleCommand and BattleEvent

**Owner:** Battle Authority.

Conceptual attributes:
- Match identity and lifecycle.
- Accepted command identity, participant, turn/sequence, contract version and canonical payload fingerprint.
- Authoritative event sequence, event payload/reference, RNG/recovery metadata and snapshot/journal references where required.
- Terminal status and result identity.

Invariants:
- Exactly one logical Battle Authority owns a given `battle_id`.
- Commands are ordered and validated by that authority.
- Duplicate command identity with identical payload returns the prior status/result; conflicting reuse is rejected.
- Event sequence and recovery policy must prevent silent gaps or replay divergence.
- Physical journal/snapshot mechanism, sequence allocation and retention remain open.

### 8.3 BattleResult and ResultCommit

**Owner:** Battle Authority owns the authoritative match result; Campaign/Profile owns the persistent application of eligible consequences.

Conceptual attributes:
- Stable `result_id`, battle reference, participant/profile references.
- Terminal outcome, reason, final sequence and applicable rules/data versions.
- Attestation/audit reference.
- Profile-side consumption/commit status and resulting campaign revision.

Invariants:
- A client cannot authoritatively submit a competitive result.
- A result may be consumed by the relevant profile consequence flow at most once.
- Battle simulation does not write directly to profile saves.
- Result retention and dispute evidence are policy decisions still open.

### 8.4 TradeTransaction, TradeTerms and PokemonReservation

**Owner:** Trade domain owns transaction lifecycle; Pokémon collection domain remains owner of collection ownership.

Conceptual attributes:
- Stable `trade_id`, participants/profile references and state.
- Versioned terms and selected Pokémon instance references.
- Confirmation identities bound to the same terms version.
- Reservation identities/expiry and final commit result.
- Idempotent operation identity and audit metadata.

Invariants:
- A Pokémon remains owned by its source profile until the atomic transfer commits.
- Both sides transfer or neither side transfers.
- A changed term invalidates earlier confirmations.
- Expiration, cancellation and commit are serialized to avoid conflicting outcomes.
- Eligibility details must come from P1; no unsupported trade restriction is added.

### 8.5 PresenceSession and LocalSession

**Owner:** Presence / Session domain.

Conceptual attributes:
- Session identity, purpose, participants, membership and lifecycle.
- Permitted public avatar/position/emote fields and visibility policy.
- Local host/participant metadata and compatibility version where applicable.

Invariants:
- Session membership is not campaign ownership.
- Social presence publishes only approved fields.
- A local host is not granted authority over another participant's campaign, account or cloud save.
- Wi-Fi local hosting is a candidate to investigate; Bluetooth remains optional/unproven.

## 9. Save and synchronization entities

### 9.1 CampaignSaveRevision

**Owner:** Save / Synchronization domain manages revision lineage and acceptance; Campaign/Profile owns the meaning of the serialized state.

Conceptual attributes:
- Stable revision ID, profile/campaign lineage and parent revision ID.
- Schema version and compatible content/build versions.
- Creation metadata, integrity verification and completion status.
- Reference to serialized state and last known valid revision.

Invariants:
- A partial upload cannot replace the last valid cloud revision.
- A candidate is promoted only after authorization, parent, version, integrity and required business validation.
- Divergent lineages are conflicts, not candidates for blind last-write-wins.
- A failed migration preserves the source revision.

### 9.2 SyncOperation and SyncConflict

**Owner:** Save / Synchronization.

Conceptual attributes:
- Stable operation identity, profile/revision references, operation status and payload fingerprint.
- Base/parent revision, candidate revision, detected conflict and recovery choice/result.

Invariants:
- The parent revision is compared atomically at promotion.
- Same operation identity and payload returns the existing status; conflicting reuse is rejected.
- Local offline progress may continue but cannot overwrite a newer cloud head without conflict handling.
- Conflict recovery must preserve both the current valid cloud revision and a recoverable incoming candidate where feasible.

## 10. Cross-domain relationship map

The following relationships are logical and do not prescribe physical joins:

- Account 1 → 0..3 active GameProfiles.
- Account 1 → many DeviceInstallations and authentication sessions over time.
- GameProfile 1 → 1 Campaign lineage.
- Campaign 1 → many WorldState revisions, QuestInstances, NPC/Event states and ProgressionMilestones.
- Campaign 1 → 1 profile-scoped Pokémon collection, Inventory and Currency state in the campaign/save lineage. This is a scope and persistence relationship, not a transfer of domain ownership: Pokémon collection remains authoritative for Pokémon/party/PC ownership and Inventory / Economy remains authoritative for item quantities and currency.
- Pokémon collection 1 → many OwnedPokemon; each OwnedPokemon belongs to one profile at a time.
- Party and PCStorage organize references to OwnedPokemon; they do not duplicate ownership.
- Content definitions are referenced by campaigns and owned instances at declared versions.
- BattleAdmissionSnapshot references admitted participants and immutable team inputs; BattleSession owns live match state.
- BattleResult references a battle; ResultCommit records at-most-once persistent application per eligible profile.
- TradeTransaction references two profiles and two Pokémon; committed transfer changes collection ownership.
- CampaignSaveRevision represents a version of one campaign lineage; SyncOperation governs its candidate/promote/conflict lifecycle.
- PresenceSession references authorized participants but never owns their Campaign, OwnedPokemon or Inventory.

## 11. Cross-domain invariants requiring explicit enforcement

1. **Single logical owner:** every mutable business fact has one domain owner.
2. **Profile isolation:** campaign, Pokémon, party, PC, inventory, currency and quests are scoped to one profile.
3. **No social campaign mutation:** presence/session membership never grants campaign write authority.
4. **No static/instance conflation:** species/item/map definitions are not player-owned instances.
5. **No duplicate ownership:** each Pokémon instance is in one profile collection and one collection position, except while a clearly defined reservation is active without transfer.
6. **Atomic trade:** both ownership changes commit together or neither does.
7. **Battle/profile boundary:** Battle Authority owns match state; Campaign/Profile owns persistent consequences.
8. **At-most-once effects:** rewards, quest completion, item/currency mutations, result commits and story-gate activation are idempotent.
9. **Version traceability:** campaigns, saves, battles and content references declare the relevant schema/content/rules versions.
10. **Safe promotion:** only a validated save candidate with the expected parent can become the cloud head.
11. **Derived-state traceability:** route percentages and other derived values can be reconstructed from accepted source facts and a pinned definition.
12. **No trust by identifier:** IDs identify resources; domain authorization proves access.

## 12. Open model decisions and owner/content dependencies

The following are intentionally not guessed:

- Exact complete Pokémon instance field catalogue, including all edge cases required by B6–B8 and the final Pokédex/form roster.
- Full quest, NPC, dialogue, world-event and reward definitions from the corrected scenario.
- Exact route objective list, route percentage weights, rounding and progression-definition migration.
- Full item, shop, price, recipe, currency-operation and economy catalogues.
- Exact map/zone/route/encounter definitions and persistence of temporary world entities.
- Exact save schema, serialization format, version migration rules and retention policy.
- Whether battle event payloads are stored inline, in a journal, or through another recoverable mechanism.
- Exact trade eligibility restrictions and any additional profile/collection lock states.
- Held-item custody and quantity semantics across `OwnedPokemon` held-item slots, `InventoryEntry`, item use/removal and Pokémon transfer; the current sources do not yet establish one unambiguous canonical representation or transfer rule.
- Quest objective-progress identity and cardinality: the current catalogue names `QuestInstance`, `ObjectiveProgress`, `QuestDefinition` and `ObjectiveDefinition`, but does not explicitly define how each progress record is scoped to a quest instance and a versioned objective definition, nor the uniqueness key/cardinality. The source material reviewed does not authorize choosing those constraints; they remain a model decision.
- Quest reward claim/application identity and recovery: the catalogue distinguishes quest/objective progress conceptually but does not define the stable claim/grant identity, the separate durable stages (completion, eligibility, claim and effect application), the link to EconomyOperation/protagonist experience, or recovery of partially applied cross-domain rewards. B4 defines reward categories but not amounts/tables; no claim policy or physical protocol is inferred.
- Item classes and storage boundary: Content Catalogue owns item definitions and Inventory / Economy owns quantity-bearing InventoryEntry records, but B3 only defines the combat-use subset. P1.14 leaves out-of-combat consumables, key/quest-item representation, categories, capacity, stacking, PC/storage transfer and acquisition/consumption unresolved. Campaign owns quest/progression facts; the sources do not say whether a key/quest item is an inventory quantity, a campaign fact or a non-duplicating linked representation. PCStorage currently means Pokémon storage, not item storage. No item custody, consumption, transfer or storage rule is inferred.
- Presence privacy fields, retention and local session capacity.
- Physical service boundaries, storage technology, indexes, constraints, API envelopes and deployment topology.

Where a missing input is scenario-owned or Pokédex-owned, P2 records the dependency; it does not manufacture content to complete a schema.

## 13. Traceability to P2

| P2 area | Contribution |
|---|---|
| P2.03 — Domain responsibilities | Explicit ownership and non-ownership catalogue across all major domains |
| P2.04 — Business data models | Entity catalogue, conceptual attributes, relationships, lifecycle and invariants |
| P2.05 — Persistence and lifecycle | Revision, sync operation, conflict, idempotency and recovery entities |
| P2.06 — Client/service contracts | Clarifies which domain owns each operation/result boundary; no final API payloads added |
| P2.07 — Identity and profiles | Account, profile, installation and authenticated-session model |
| P2.09 — Pokémon trades | Trade transaction, versioned terms, reservations and ownership transfer boundary |
| P2.10 — Battle Authority | Admission snapshot, command/event/result and profile result-commit entities |
| P2.11/P2.12 — Presence and local sessions | Session membership separated from persistent campaign and collection state |

## 14. Status and non-claims

**Completed:** technology-independent catalogue of the principal business entities, logical owners, conceptual attributes, relationships and cross-domain invariants.

**Still open:** final detailed field schemas, complete content data, physical storage design, transaction implementation, service topology, version migration policy and owner decisions listed above.

**Not performed:** implementation, database design, migration, integration, executable test, POC, benchmark or practical validation.

This catalogue enriches P2.04 and provides traceable inputs to P2.03/P2.05/P2.06. It does not close any of those subphases by itself.
