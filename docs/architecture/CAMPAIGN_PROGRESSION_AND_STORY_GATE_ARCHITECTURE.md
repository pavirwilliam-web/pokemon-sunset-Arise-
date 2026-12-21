# Campaign progression and story-gate architecture

**Project:** Pokémon Sunset Arise  
**Owner:** P2 / ChatGPT  
**Date:** 21 December 2026  
**Status:** Documentary architecture proposal derived from owner-confirmed scenario inputs; not approved as a final physical design, not implemented and not tested.  
**Scope:** Logical ownership, state representation, persistence, idempotency and event flow for campaign progression milestones and the Coliseum story gate.  
**Primary functional source:** `docs/scenario/FAN_GAME_SCENARIO_BIBLE.md` and `docs/scenario/FAN_GAME_SCENARIO_DECISION_REGISTER.md`, especially the owner-confirmed DEC-SC-05.  
**Related architecture:** `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md`, `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md`, `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md`, `LOGICAL_GAME_ARCHITECTURE.md`, `BATTLE_AUTHORITY_DETAILED_CONTRACT.md`.

## 1. Purpose

The scenario now provides enough approved structure to make one important P2 domain more concrete: a player's campaign has three parallel progression routes, each with a progress meter, and a story event becomes available only after all three meters reach the threshold and the player returns to speak to Watson.

This note translates only the already-recorded owner decision into architecture inputs. It does not edit the scenario, reconcile its narrative tables, invent route percentages, define missing quest content, or approve a database/service topology.

## 2. Owner-confirmed functional facts

The current decision register records the following for DEC-SC-05:

- The tournament and its story arc require **each of the three route meters to be at least 70%**.
- The Route of Men has the eight Primal Arena badges as its stated 70% milestone.
- The Route of Myths has all 17 plates gathered and placed on Arceus's pedestal as its stated 70% milestone.
- The Wild World route has all Dominants faced and appeased once as its stated 70% milestone (the decision register also preserves the source wording).
- Reaching the thresholds does not itself launch the tournament. The player must return and speak to Watson; that interaction starts the Coliseum quest/story arc.
- Excellence conditions above 70% are not prerequisites for this trigger.

These facts are treated as functional inputs, not as a complete mathematical definition of the progress meters.

## 3. Logical ownership

| State or operation | Logical owner | Required boundary |
|---|---|---|
| Three route meters and their current values | Campaign / Profile domain | One campaign lineage per profile; never shared through social presence |
| Individual milestone facts (badge earned, plate placed, Dominant milestone completed) | Campaign / Profile domain | Persist as profile-owned facts with stable identities |
| Calculation of each route percentage | Campaign progression rules within Campaign / Profile | Use a versioned, approved progression definition; do not infer weights from the 70% milestone alone |
| Battle resolution and battle result attestation | Battle Authority / Battle service | Battle service reports a verified outcome; it does not write campaign state directly |
| Applying an eligible battle consequence to campaign progression | Campaign / Profile | Validate the result reference, target profile, eligibility and duplicate status before mutation |
| Watson interaction and Coliseum quest activation | Campaign / Profile | The story gate is evaluated against that profile's three route meters and a valid interaction command |
| Local/cloud save revision | Save / Synchronization domain | Persist and promote the resulting campaign revision under the existing parent-revision and integrity rules |

A client may display route meters and request the Watson interaction. It is not authoritative for the meter values, threshold decision, quest activation or persistent event.

## 4. Conceptual campaign state

The following is a logical shape only, not a committed schema or serialization format:

- `campaign_id` / `profile_id`: identifies the private campaign lineage.
- `progression_definition_version`: identifies the version of the approved route objectives and percentage rules used by this campaign.
- `routes.humans`, `routes.myths`, `routes.wild_world`: each stores a derived percentage and the source milestone facts needed to explain it.
- `milestones`: stable milestone keys and their completion state, completion source/reference and campaign revision.
- `story_gates.coliseum`: locked / eligible / activated state, plus the interaction/event reference that activated it.
- `campaign_revision`: the revision in which the latest accepted progression mutation was committed.

Do not store only three opaque percentages. The campaign needs the underlying milestone facts so that a restored save can explain and recompute its derived progress under the exact progression-definition version.

The percentage values should be treated as derived or validated state. The source of truth is the accepted milestone ledger plus the pinned progression definition. Whether percentages are recomputed on load, stored with verification, or both is a later implementation decision.

## 5. Required command and event flow

### 5.1 Completing a milestone

1. A gameplay system emits a candidate fact (for example, a badge result, plate placement or Dominant outcome).
2. The Campaign / Profile domain validates that the fact is eligible for this campaign and has not already been applied.
3. It records the milestone using a stable milestone identity and source reference.
4. It updates or derives the affected route meter using the campaign's pinned progression definition.
5. It commits the campaign mutation as one recoverable operation.
6. Only after the mutation is durable does it publish a progression event for UI refresh, quest evaluation or other authorized consumers.

The same milestone delivered twice must not count twice. A repeated event must resolve to the existing accepted milestone rather than creating a second completion.

### 5.2 Battle-derived milestone

1. Battle Authority resolves and seals the battle result under its own contract.
2. The result is delivered with a stable result identity and the participant/profile references required for verification.
3. Campaign / Profile validates the attestation and whether this result satisfies the relevant campaign objective.
4. Campaign / Profile commits the milestone/progression mutation idempotently.
5. The battle service never writes directly to the campaign save.

This boundary is particularly important for Dominant encounters: a battle outcome and a campaign-level appeasement/progression fact are related, but they are not the same ownership operation.

### 5.3 Coliseum story gate

The gate evaluation is a campaign-domain rule:

`eligible = (humans >= 70%) AND (myths >= 70%) AND (wild_world >= 70%)`

- If any route is below 70%, the Watson interaction must not activate the Coliseum arc.
- If all three routes are at or above 70%, a valid interaction with Watson may activate the quest/story arc.
- The activation must be persisted in the same campaign lineage and be safe under retries, reconnects and repeated interactions.
- Repeating the interaction after activation returns the existing quest/gate state; it must not create duplicate quest instances, duplicate rewards or duplicate story-start events.

The threshold and the requirement to speak to Watson are owner-confirmed. The exact internal command/event names and storage mechanism are not.

## 6. Persistence, idempotency and recovery requirements

| Failure or retry case | Required logical outcome |
|---|---|
| Same milestone event delivered twice | One milestone completion and one progression effect |
| Client repeats the Watson interaction | One Coliseum activation; return the existing state on retry |
| Client disconnects after the server commits activation but before acknowledgement | Reconnect reads the committed activation; no second activation |
| Save upload fails after a campaign mutation | Preserve the last valid cloud revision and retain the local mutation as a recoverable candidate under the existing sync protocol |
| Two devices submit campaign mutations from the same parent revision | Apply the existing conflict policy; do not silently merge or overwrite coupled campaign state |
| Battle result delivery is retried | Campaign validates the stable result reference and applies the consequence at most once |
| Campaign is restored from an older valid revision | Reconstruct route state from the milestone facts and the pinned progression-definition version; do not infer missing facts from the current client display |

The campaign mutation and its durable event publication need a recoverable boundary. A transactional outbox or an equivalent proven mechanism is a candidate, not a selected technology. This note does not choose a database, queue, retention duration or transaction coordinator.

## 7. Campaign isolation

The three route meters, milestone ledger, Watson gate and Coliseum quest belong to one profile's private campaign. They must not be:

- copied from another player through Présence parallèle;
- advanced because another player interacts with their own Watson or completes their own Dominant;
- merged when a visitor joins a social session;
- accepted from a client-side percentage or UI flag without campaign validation.

This follows the existing campaign-isolation invariant: shared social presence does not imply shared story state or shared progression.

## 8. Unresolved inputs — deliberately not invented

The scenario decision establishes the 70% gate and its headline milestones, but it does not provide a complete progression formula. The following remain open inputs for the owner/functional documentation:

1. The complete objective list contributing to each route.
2. The weight/value of every objective and the exact percentage/rounding rule.
3. Whether partial progress exists within a milestone or whether milestones are binary.
4. Whether any objectives can be repeated, reversed, missed or completed in a different order.
5. The complete rules for Dominant encounter versus appeasement completion, using the final approved functional wording.
6. The exact set of effects/rewards launched by the Coliseum quest after Watson's interaction.
7. Whether route definitions can change between content versions and, if so, the migration policy for existing campaigns.

Until those inputs are approved, architecture must preserve source facts and version boundaries without inventing numeric weights or story outcomes.

## 9. Traceability and P2 impact

| P2 area | Contribution of this note |
|---|---|
| P2.03 — Domain responsibility | Clarifies Campaign / Profile ownership versus Battle Authority and Save / Synchronization responsibilities |
| P2.04 — Business data models | Adds a conceptual milestone ledger, route aggregates, progression-definition version and story-gate state |
| P2.05 — Persistence and lifecycle | Defines idempotency, recovery, save lineage and derived-state requirements for progression |
| P2.06 — Client/service contracts | Identifies the conceptual milestone-acceptance and Watson-interaction command boundaries; final envelopes remain elsewhere |
| P2.10 — Battle Authority | Reasserts that battle results are attested inputs to campaign progression, not direct campaign writes |

### Source manifest at review time

| Source | Blob SHA |
|---|---|
| `FAN_GAME_SCENARIO_BIBLE.md` | `617b3747ce7c74cf2bed89ea3a8ba5aad2ae3ed3` |
| `FAN_GAME_SCENARIO_DECISION_REGISTER.md` | `8a8d1dbc5f02d537d45c465ae1075ebacb5bc5b8` |
| `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` | `b91c544d4258f33f52abf470a745d501952ca15a` |
| `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` | `b5da20b45a00d2c82396a11eff6582d11ffb775f` |
| `DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md` | `7f82d36f109504e66a560c31ae4b18be4e387321` |

The scenario files are cited as read-only functional inputs. This architecture note does not modify them.

## 10. Status and non-claims

**Completed:** documentary mapping of the owner-confirmed Coliseum gate into campaign ownership, conceptual state, persistence, idempotency and recovery requirements.

**Not completed:** percentage formula, complete route objectives, final schema/API, technology selection, migration policy, implementation, integration, test, POC, benchmark or practical validation.

This note does not close P2.03, P2.04, P2.05, P2.06 or P2.10. It is an additional traceable input for their remaining work.
