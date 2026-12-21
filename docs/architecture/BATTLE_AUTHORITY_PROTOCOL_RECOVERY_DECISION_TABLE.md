# Battle Authority — protocol recovery and atomic-boundary decision table

**Date:** 21 December 2026  
**Parent:** `BATTLE_AUTHORITY_PROTOCOL_TRACEABILITY_AUDIT.md`  
**Contract proposal:** `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` §26  
**Status:** documentary design aid only; every proposed boundary below remains unapproved, unimplemented and untested.

## 1. Purpose and governance boundary

This document turns the three gaps in audit GAP-01–GAP-03 into explicit crash/retry decision tables. It does not select a database, broker, transaction coordinator, queue, transport or retention duration. It does not upgrade §26 from proposal to approved contract. The owner must approve the semantics and the physical architecture must later demonstrate them.

The terms **MUST**, **MUST NOT** and **SHOULD** in this document describe candidate acceptance criteria only, not currently approved project guarantees.

## 2. GAP-01 — command reservation and retry

### 2.1 Candidate operation record

A command reservation would need a durable record containing at least:

| Field | Purpose |
|---|---|
| `battle_id`, `command_id` | Candidate unique key; scope still requires owner approval |
| `participant_id` | Binds the command to its authenticated participant |
| `client_command_seq` | Participant sequence already defined by contract §5 |
| `canonical_payload_hash` | Detects exact retry versus ID reuse with altered content |
| `operation_status` | Durable lifecycle state |
| `accepted_authority_seq` | Set only once accepted and ordered by the Authority |
| `result_reference` | Reference to the durable resolution/result, when available |

No client-supplied hash is trusted; the Authority computes the canonical hash as already required by §5.

### 2.2 Candidate state model

| State | Meaning | Retry with same key/hash | Retry with same key/different hash |
|---|---|---|---|
| `RESERVED` | Unique key and payload identity claimed; not yet accepted for resolution | Join/read the same reservation | Reject as idempotency conflict |
| `ACCEPTED` | Acceptance and authoritative order durably committed | Return current operation status | Reject |
| `RESOLVING` | One resolution attempt owns the accepted operation | Return pending status; never start a second resolution | Reject |
| `RESOLVED` | Resolution and resulting state are durable | Return the stored result | Reject |
| `REJECTED` | Terminal rejection is durably recorded | Return the same rejection | Reject |
| `RETRYABLE_FAILURE` | No terminal outcome; recovery is permitted under the same operation identity | Resume/reconcile the same operation | Reject |

The exact state names and whether `RESERVED` is externally observable remain design choices. A reservation timeout MUST NOT by itself authorize a second operation with the same key.

### 2.3 Crash/retry acceptance table

| Failure point | Required recoverable outcome (candidate) | Forbidden outcome |
|---|---|---|
| Before unique reservation commits | No accepted operation; retry may attempt the same unique claim | Acknowledging acceptance |
| After reservation, before acceptance/order commit | Same reservation is recovered or safely expired under a defined rule | Creating a second operation |
| After acceptance/order commit, before client acknowledgement | Retry reads the accepted operation and its original order | Re-consuming sequence or RNG |
| During resolution | Recovery resumes/reconciles the same operation identity | Running the same command as a new resolution |
| After resolution commit, before response | Return the stored result | Resolving again or changing the result |

**Important unresolved detail:** the relationship between command reservation, participant sequence advancement and the Authority journal needs one documented recoverable commit boundary. The physical implementation may use one transaction or a proven equivalent, but that choice is not made here.

## 3. GAP-02 — consumer effect and inbox/cursor

### 3.1 Candidate consumer state model

| State | Meaning | Cursor behavior |
|---|---|---|
| `RECEIVED` | Event durably received, not yet applied | Do not advance |
| `PROCESSING` | An attempt is active or recoverable | Do not advance |
| `APPLIED` | Domain effect and dedupe proof are durably committed | Advance only when contiguous |
| `RETRYABLE_FAILURE` | Effect not known to be committed; reconciliation required | Do not advance |
| `QUARANTINED` | Invalid/poison event isolated for authorized handling | Do not advance |

A timeout is an unknown outcome, not proof that an effect failed. A consumer must reconcile by stable event identity before deciding whether to retry an effect.

### 3.2 Candidate crash matrix

| Crash point | Same-store transaction candidate | External/non-transactional effect candidate |
|---|---|---|
| Before domain effect | No effect and no `APPLIED` inbox state; retry | No downstream effect; retry with stable idempotency key |
| During effect, outcome unknown | Transaction rolls back or commit status is queried | Query downstream by stable key before retry |
| After effect, before inbox update | Impossible if both share one atomic transaction | Downstream idempotency/reconciliation proves effect already exists; then record inbox |
| After inbox/effect commit, before ACK | Redelivery sees `APPLIED`; no second effect | Redelivery queries/reads durable proof; no second effect |
| After ACK | Consumer state remains durable and queryable | Same |

**Candidate invariant:** never persist a consumed marker ahead of a recoverable business effect. For a same-store consumer, effect + event dedupe record + contiguous cursor update belong in one transaction. For an external effect, a stable downstream idempotency key or durable consumer outbox/reconciliation is required.

## 4. GAP-03 — sequence gaps and event repair

### 4.1 Candidate contiguous-cursor rule

The consumer tracks the last **contiguously applied** sequence for each explicitly defined stream key. Receiving a higher sequence does not move that cursor across a missing sequence.

Example:

| Arrival | Stored state | Applied? | Contiguous cursor |
|---|---|---|---:|
| Event 40 | 40 | Yes | 40 |
| Event 42 while 41 is absent | 42 buffered; gap 41 raised | No | 40 |
| Event 41 arrives/replays | 41 and then 42 applied in order | Yes | 42 |

The example illustrates ordered streams only. A stream whose contract explicitly permits coalescing or reordering must define that exception and must not be treated as an ordered domain-event stream.

### 4.2 Candidate recovery sequence

1. Detect the first missing sequence and retain later events without applying them.
2. Request targeted replay from the authoritative producer.
3. If replay is unavailable, request an authoritative, versioned snapshot with a declared base sequence.
4. Install snapshot contents and base cursor atomically (or through an equivalent recoverable protocol).
5. Resume only with events strictly after the installed base sequence; reject stale/duplicate events at or below it.
6. If an event is invalid/poison, quarantine it and keep the contiguous cursor blocked until an authorized, audited repair decision exists.

### 4.3 Failure matrix

| Condition | Candidate response | Cursor |
|---|---|---|
| Duplicate event ID already applied | Acknowledge duplicate without repeating effect | Unchanged |
| Sequence lower/equal to contiguous cursor | Reject/acknowledge as stale according to stream contract | Unchanged |
| Sequence greater than cursor + 1 | Buffer, raise gap, request replay | Unchanged |
| Missing event replayed | Apply missing event, then drain contiguous buffered events | Advance through contiguous run |
| Replay unavailable | Install verified versioned snapshot | Set to snapshot base only after atomic install |
| Poison event | Quarantine and alert; no silent skip | Blocked |
| Snapshot version incompatible | Fail closed and escalate | Unchanged |

## 5. Owner decisions still required

| Decision | Candidate default in this design aid | Must not be assumed |
|---|---|---|
| Command unique-key scope | `battle_id + command_id` | Global uniqueness or client-generated collision guarantees |
| Reservation expiry/recovery | Same operation identity is reconciled; no blind replacement | Arbitrary TTL |
| Command state names | Table in §2.2 | API/schema finality |
| External consumer idempotency | Stable event-derived key plus query/reconciliation | Exactly-once network delivery |
| Stream key and ordering | Explicit per-stream contract; battle-scoped candidate | One global order for every event class |
| Snapshot repair | Versioned snapshot + declared base sequence | Snapshot format/provider |
| Poison-event disposition | Quarantine and audited owner-authorized repair | Automatic skip/dead-letter-and-continue |
| Post-battle dedupe retention | Undecided | Any numeric retention duration |

## 6. Minimal documentary fixtures after approval

Do not add fixtures until the owner accepts the corresponding semantics. If approved, add only these distinct cases and link them to CR-10:

- **CMD-ATOMIC-CLAIM:** simultaneous first submissions, exact duplicate convergence, altered-payload conflict, and crash around acceptance commit.
- **CONSUMER-EFFECT-INBOX:** crash before effect, unknown outcome during external effect, after effect/before inbox, and after commit/before ACK.
- **EVENT-GAP-REPAIR:** N then N+2, replay N+1, ordered drain; snapshot fallback when replay is unavailable.
- **EVENT-POISON-BLOCK:** only if the owner accepts quarantine semantics; prove no cursor advance before audited repair.

The existing V1.17/V1.18 fixtures remain authoritative for their current scopes and must not be duplicated.

## 7. Exit criteria

This documentary tranche is complete when:
- each owner decision is explicitly accepted, rejected or left open;
- §26 and this table agree on every accepted rule;
- each accepted rule has one non-duplicative CR-10 fixture with preconditions, fault point, recovery action and expected durable state;
- the source SHA manifest is refreshed.

P2.10 and BA-06 remain open until their broader coverage and later proof requirements are satisfied. This document is not implementation, test evidence, POC, benchmark or practical validation.


## 8. Compact owner arbitration brief — 21 December 2026

The owner can approve or reject each semantic boundary independently. Approval here would authorize contract wording and documentary fixtures only; it would not authorize implementation, technology selection, tests, POC or production guarantees.

| ID | Exact question for owner | Conservative recommendation | Consequence if approved | Still not decided |
|---|---|---|---|---|
| BA-PROT-01 / GAP-01 | Should the first command claim be unique within `battle_id + command_id`, with simultaneous same-hash requests converging on one operation and different-hash reuse rejected? | **Approve this battle-scoped key**, subject to participant binding and the §5 sequence/acceptance commit boundary. | Make §26.1 normative and add CMD-ATOMIC-CLAIM to CR-10. | Physical uniqueness primitive, canonical encoding/digest, reservation state schema and recovery implementation. |
| BA-PROT-02 / GAP-02 | Must a consumer commit domain effect + event dedupe + contiguous cursor atomically when they share a store; otherwise use stable downstream idempotency and durable reconciliation before marking applied? | **Approve the semantic invariant**, without requiring one physical transaction across independent domains. | Make §26.2 normative and add CONSUMER-EFFECT-INBOX to CR-10. | Downstream query API, outbox/inbox technology, transaction coordinator and retry schedule. |
| BA-PROT-03 / GAP-03 | For ordered streams, should a gap hold later events, request targeted replay, then use a versioned authoritative snapshot if replay is unavailable; poison events remain quarantined and block the cursor pending audited repair? | **Approve the no-silent-skip invariant** and quarantine/block behavior. | Make §26.3 normative and add EVENT-GAP-REPAIR; add EVENT-POISON-BLOCK only if quarantine semantics are accepted. | Stream-key taxonomy, snapshot format/provider, replay retention and authorized repair roles. |
| BA-PROT-04 / §26.4 | What post-battle retention applies to command IDs, operation statuses and evidence? | **Do not choose a duration yet.** Require a separate retention schedule by data class, aligned to maximum retry/recovery, support/audit and privacy obligations. | Record an owner-approved schedule when operational requirements are known. | Every numeric duration, archival tier, deletion exception and legal basis. |

### 8.1 Approval vocabulary

For each row, the owner response should be one of:
- **APPROVE** — accept the stated semantic invariant and conservative recommendation.
- **REJECT** — reject it and provide the required alternative behavior.
- **DEFER** — leave it open pending named evidence or an operational requirement.

Silence, review comments and inclusion in this document do not count as approval. Partial approval must identify the exact numbered clause accepted or changed.

### 8.2 Dependency and change-control rules

1. BA-PROT-01 must be reconciled with participant sequence advancement and authoritative ordering in contract §5; a reservation cannot independently consume sequence or RNG.
2. BA-PROT-02 must be specified per consumer/domain boundary; exactly-once transport is neither assumed nor required.
3. BA-PROT-03 applies only to streams whose domain contract requires contiguous ordering. Coalescible notifications need their own explicit policy.
4. BA-PROT-04 is independent of event replay retention and terminal `result_id` uniqueness; do not collapse them into one TTL.
5. After owner response, update §26, this table, the CR-10 catalogue and fixture pack together. Refresh the source SHA manifest. Do not mark P2.10 or BA-06 closed based only on documentary approval.

**Current status:** all four rows remain OPEN. This brief does not record an owner decision.

## 8.3 Cross-contract dependency audit — 21 December 2026

This crosswalk checks the four owner decisions against the currently published interservice and persistence baselines. It records documentary compatibility only; it does not approve the candidate rules or select a physical implementation.

| Owner decision | Interservice dependency | Persistence dependency | Compatibility finding and required guardrail |
|---|---|---|---|
| BA-PROT-01 / GAP-01 — first command reservation | `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` §§4–5 require stable operation/command identity, sequence validation, and same-identity retry; §7 prohibits a second resolution after a lost response. | `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§7–7.1 distinguish unknown outcome from proven non-acceptance and prohibit blind replacement/replay outside a guaranteed dedupe window; DEC-46 remains open. | **Compatible, but boundary is incomplete.** The proposed `battle_id + command_id` claim must be joined to participant binding, canonical payload identity, participant sequence advancement and authoritative acceptance in one recoverable boundary. Reservation alone must not consume sequence, RNG or create an accepted command. Retention cannot be inferred from this key proposal. |
| BA-PROT-02 / GAP-02 — consumer effect/inbox/cursor | `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` §§6.3 and 7 require a recoverable, at-most-once persistent result commit and status lookup after uncertain acknowledgement. | Persistence §6 defines atomic business units; §§7–7.1 require stable operation identity and unknown-outcome reconciliation; §§22–23 require independent domain-owner evidence after restoration. | **Compatible as a semantic invariant, not yet specified end-to-end.** The Battle Authority result commit into the profile domain is distinct from downstream event consumption. If effect, inbox dedupe and cursor share a transactional store, their atomic boundary is a candidate; across domains, stable downstream idempotency and owner evidence are required. Never mark an event applied solely because it was delivered or acknowledged. |
| BA-PROT-03 / GAP-03 — ordered gap recovery | Client/service event contract §6 explicitly expects duplicate, out-of-order and missing-event tolerance, with a fresh snapshot/authoritative state when incomplete; Battle interservice §§6.2 and 7 require authoritative sequence recovery and reject silent replay of stale commands. | Persistence §§22–23 require reconciliation of sequences, checkpoints, cursors, outbox/inbox and domain effects; restored cursors cannot self-certify effects. | **Compatible; baseline is less prescriptive.** The proposed hold/replay/snapshot/poison-block sequence is a candidate refinement for explicitly ordered streams. It must not be applied to coalescible presence notifications or other streams whose contract allows reordering. Snapshot installation and cursor movement need a recoverable atomic boundary plus domain-owner proof. |
| BA-PROT-04 / §26.4 — post-battle retention | Battle interservice §§7, 9 and 14 require status/recovery and secure traceability but leave durations and operational details open. | Persistence §§7–8 and DEC-39/DEC-46 keep idempotency/status, transaction evidence, infrastructure backups and other data classes distinct; durations remain open. | **No contradiction; no duration can be derived.** Define separate schedules for command dedupe, terminal operation status, result/evidence, event replay and diagnostic logs. Align retry/recovery guarantees and deletion obligations before selecting any duration. |

### 8.4 Consolidated gaps and change control

1. **No approved physical transaction primitive exists.** “Atomic” describes the required observable boundary; it does not select a database transaction, distributed transaction, broker, outbox, inbox or coordinator.
2. **The consumer cursor is not a universal battle sequence.** It is scoped to an explicitly ordered stream. Command sequence, authoritative battle sequence, event sequence and consumer contiguous cursor must remain distinct identifiers unless a later approved contract proves they are the same.
3. **A snapshot is not proof of every side effect.** After infrastructure restoration, the domain owner must attest durable effects; a restored cursor or coordinator record alone cannot authorize replay or mark an operation committed.
4. **Retention is a dependency, not a hidden default.** BA-PROT-04 must be reconciled with DEC-39 and DEC-46; do not choose TTLs from transport retry settings or assume one retention period covers all evidence.
5. **No baseline contradiction was identified in the reviewed clauses.** The principal issue is under-specification at the joins between command acceptance, domain effect, event consumption and restoration reconciliation. Owner approval of BA-PROT-01..04 would still leave those physical and operational decisions open.

**Reviewed references:** `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` §§4–7, 12 and 14; `CLIENT_SERVICE_CONTRACTS.md` §§6 and 8; `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` §§6–8 and 22–23; `ARCHITECTURE_DECISION_REGISTER.md` DEC-39 and DEC-46–DEC-47.

**Evidence boundary:** this is a source-document consistency review only. No code, executable tests, POC, benchmark, database/broker configuration or production behavior was exercised.
