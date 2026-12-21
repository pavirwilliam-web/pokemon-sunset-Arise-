# Battle Authority — protocol-level traceability audit

**Date:** 21 December 2026  
**Scope:** documentary review of command admission, idempotency, sequencing, fencing, event delivery, recovery and terminal commit.  
**Status:** audit and gap classification only; no runtime behavior is asserted, no implementation or practical test is authorized.

## 1. Executive finding

The current contract is directionally coherent and already specifies the main protocol guarantees: command identity and canonical payload hash, participant-scoped monotone sequence, durable acceptance, authoritative battle ordering, fencing at durable/effect boundaries, stable event identities, at-least-once delivery, consumer deduplication, and idempotent terminal result commit.

The V1.17 fixtures already cover the two expiration/finalization race winners, stale-owner sink rejection, publisher crash before send, consumer acknowledgement loss after durable application, reconnect sequence recovery, and commit retry after lease expiry. V1.18 adds cross-domain B1–B8 hand-offs. These cases must not be duplicated.

This audit identifies **three specification gaps** and one **retention decision**. A proposed, explicitly unapproved addendum is now recorded in contract §26; it offers closure wording without changing the approved baseline. The gaps concern exact atomic boundaries around mechanisms already described; they do not invalidate the existing contract.

## 2. Source baseline

The audit re-fetched the following default-branch files before review:

| Source | Blob SHA | Relevant sections |
|---|---|---|
| `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` | `b33540b8b77ba1728c71ededf94793f689c0f8a8` | §§3, 5, 6.1–6.3, 10–13, 26 (proposition) |
| `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` | `ce71b87d4fcdb3c4a7979837327bf11689f1d7b0` | §§23–24 |
| `BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md` | `f8bb7680ee9746a878225aed622a9089949b5b76` | protocol cases BA-CR04-01/02/03, BA-CR08-01/02/03, BA-CR06-01/02 |
| `BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md` | `e13fbe9f45e49aba21d4db1a5ad0a5b6a5eba749` | §§3–5 |
| `BATTLE_AUTHORITY_REVIEW_REMEDIATION_LOG.md` | `06a52794711196efcc8625b72acdd190e2aec9b3` | §§2, 14 |
| `P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md` | `b9a25c491566bc64c2a18d05f912d45d7125e5f2` | §§3–5 |
| `BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` | `7a04a2af8c2f471678787c8a4365a73dcd01c2d9` | §§4–6, 14.3–14.5 |
| `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` | `cf27d77c323c058a1dccf347e892e859acab5216` | §§6–8, 16–17 |

Line references below refer to the fetched contract revision above.

## 3. Protocol traceability matrix

| Protocol stage | Existing contract | Existing fixture evidence | Assessment |
|---|---|---|---|
| Command identity and payload conflict | §5: stable `command_id`, server-computed canonical payload hash, exact retry returns stored status, same ID/different hash rejected | BA-CR04-01 and BA-CR04-02 | Specified; concurrent first-use reservation is not explicit |
| Participant sequence and reconnect | §5: sequence scoped to battle + participant, monotone, reconnect does not reset, same-participant requests serialized | BA-CR10-03 and BA-CR04-03 | Specified; practical concurrency remains unproved |
| Battle ordering and resolution | §§5–6: server-authoritative order; accepted command and resolution data made durable before acknowledgement/resolution | BA-CR05-01; B1–B8 integration cases | Specified at logical level; physical serialization/storage choice open |
| State, journal, RNG and recovery | §§6–7: state/journal/RNG progression linked; restore exact snapshot and replay only unapplied operations | Existing CR-01/02/03 fixtures | Specified at logical level; simulator serialization and durable atomicity unproved |
| Fencing | §6.3: epoch checked atomically at state, sequence, journal/outbox and commit effect boundaries | BA-FX-CR01-FENCING-SINKS-02 | Specified; sink implementation and race proof open |
| Event identity and publication | §§6.3, 11: stable event ID from battle/sequence/ordinal; durable outbox; at-least-once delivery; per-consumer acknowledgement/cursor | BA-FX-CR08-OUTBOX-REPLAY-01 and BA-FX-CR08-PUBLISH-CRASH-01 | Specified; broker and transaction choice open |
| Consumer deduplication | §11: durable event-ID dedupe and refusal of an already-applied sequence | BA-FX-CR08-CONSUMER-ACK-LOST-01 | Partial: duplicate delivery after successful application is covered; atomicity of inbox update with the domain effect is not defined |
| Event sequence gaps/reordering | §§5, 11: Authority order is canonical; catalogue BA-CR08-01 expects ordered application | BA-CR08-01 | Partial: expected order is stated, but gap detection, buffering, repair and poison-event policy are not specified |
| Terminal result and rewards | §§3, 12–13: terminal seal, result attestation, stable result ID, idempotent commit and retry | BA-CR06-01/02; BA-GAME-14 terminal commit | Specified at logical level; cross-domain transaction/outbox proof remains open |
| Deduplication retention | §5: command dedupe lasts through battle lifetime and recovery; post-match retention is left to audit policy | No fixture defines post-terminal expiry behavior | Owner/operations decision open |

## 4. Confirmed gaps and proposed closure criteria

### GAP-01 — Atomic first reservation of a command ID

**Evidence:** Contract §5 (lines 91–109) requires lookup by `command_id`, returning an existing operation for the same hash and rejecting a different hash. It also requires durable acceptance before acknowledgement. The interservice contract §§4–5 also defines stable operation/command IDs and a command state machine, and §14.3 requires an idempotency registry. However, none of these clauses explicitly states that the first lookup-and-reserve operation is atomic under two simultaneous first submissions carrying the same previously unseen ID.

**Risk:** Two workers could both observe no registry row before either records the operation. The existing same-participant sequence serialization reduces some races, but it does not explicitly define the unique claim boundary for the command ID itself or cross-route duplicate delivery.

**Closure criterion to approve:** one atomic unique claim per `battle_id + command_id` (or another explicitly chosen scope); the winning request establishes the canonical payload hash and operation record; concurrent exact duplicates join/read that operation; a concurrent different-payload request is rejected; no duplicate resolution or RNG consumption is possible.

**Candidate documentary fixture only:** simultaneous first submission of the same unseen command ID and same payload, followed by the same ID with a different payload. Do not add until the owner of the protocol accepts the closure wording.

### GAP-02 — Atomic consumer effect and inbox advancement

**Evidence:** Contract §11 (line 221) requires durable consumer deduplication by event ID. The persistence contract §§6 and 16 requires a transaction or recoverable outbox/inbox protocol for cross-domain effects, but does not define the exact atomic boundary between a consumer's inbox record and its domain effect. V1.17 fixture `BA-FX-CR08-CONSUMER-ACK-LOST-01` starts after the consumer has already durably applied the event and advanced its inbox/cursor. The contract does not define what must happen if the process crashes between the domain effect and the inbox/cursor write.

**Risk:** If the effect commits first and inbox advancement does not, redelivery can repeat the effect. If inbox advancement commits first and the effect does not, redelivery can be discarded while the effect is missing.

**Closure criterion to approve:** for effects in one transactional store, the domain effect and inbox/deduplication record commit atomically. For an external/non-transactional effect, require a stable downstream idempotency key or a durable consumer outbox/reconciliation protocol; never mark an event consumed before the effect is recoverably guaranteed.

**Candidate documentary fixture only:** crash immediately before the effect, after the effect but before inbox advancement, and after inbox advancement but before acknowledgement. Each restart must result in one effect, not zero or two.

### GAP-03 — Explicit event-gap and out-of-order recovery

**Evidence:** Contract §11 (line 221) specifies stable event IDs, per-consumer cursors, retry of unacknowledged events, and rejection of already-applied sequences. The interservice contract §14.3 adds sequence/nonce validation and anti-replay. Catalogue BA-CR08-01 expects ordered application. The documents do not state the consumer behavior when sequence N+2 arrives while N+1 is absent, or when an event is permanently invalid/poisoned.

**Risk:** A consumer could silently skip a missing event, apply later state out of order, or block indefinitely without a defined repair/escalation path.

**Closure criterion to approve:** consumers track the last contiguous applied sequence per battle/stream; a gap is held and surfaced, not silently skipped; recovery requests replay or a versioned authoritative snapshot; snapshot installation records its sequence before later events resume. A poison event requires an explicit quarantine/escalation path and must not advance the contiguous cursor.

**Candidate documentary fixture only:** deliver N, then N+2 while N+1 is delayed; recover N+1 and verify ordered application. Add a separate invalid-event case only if the selected transport/consumer design requires it.

## 5. Open decision — post-terminal deduplication retention

Contract §5 explicitly retains command deduplication through the battle and its recovery but leaves post-match retention to audit policy. The persistence contract §7 independently says the retention of idempotency keys and queryable statuses must be defined by risk and cost; the interservice contract §14.5 likewise leaves log retention open. This is not a contradiction; it is an unresolved operational decision.

Before implementation, define a retention window or archival rule that is at least compatible with the maximum retry/recovery window, support investigations, and any result-correction procedure. The duration must be chosen from operational/legal requirements, not invented in this audit. Keep terminal `result_id` uniqueness for as long as duplicate reward application remains a risk.

## 6. Existing coverage that must not be duplicated

- Expiration versus terminal seal: BA-FX-CR02-EXPIRY-WINS-01 and BA-FX-CR02-RESULT-WINS-01.
- Stale owner at durable/effect sinks: BA-FX-CR01-FENCING-SINKS-02.
- Publisher crash before send: BA-FX-CR08-PUBLISH-CRASH-01.
- Consumer acknowledgement lost after durable application: BA-FX-CR08-CONSUMER-ACK-LOST-01.
- Reconnect and competing participant sequence: BA-FX-CR04-RECONNECT-SEQUENCE-02.
- Commit retry after lease expiry: BA-FX-CR06-COMMIT-LEASE-EXPIRED-02.
- Cross-domain terminal result/reward hand-off: BA-FX-XDOMAIN-TERMINAL-REWARD-COMMIT-01.

These remain documentary fixtures; none proves a real database transaction, broker, consumer, fencing mechanism, simulator or concurrency behavior.

## 7. Recommended next action

Resolve GAP-01 through GAP-03 as protocol wording before adding fixtures. Then add only the minimum fixtures that prove the approved boundaries, update the CR-10 catalogue and cross-review, and retain the current no-test/no-POC boundary unless the owner separately authorizes P5 work.

## 8. Proposed contract addendum (not approved)

Contract §26 now records candidate wording for the three gaps: atomic first reservation of a command ID, atomic consumer effect/inbox progression (or an external idempotency/reconciliation equivalent), and contiguous event-sequence recovery with snapshot repair and poison-event quarantine. Each rule is marked as a proposal pending owner approval. The post-match retention duration remains undecided. No fixture was added because the proposed boundaries have not been approved.

## 9. Status

**P2.10 remains open. BA-06 remains partial.** This audit improves protocol traceability and identifies exact specification gaps. It does not close any requirement, choose a storage/broker technology, define retention duration, implement code, or authorize practical validation. No tests, POC, benchmark, simulator integration or concurrency proof have been executed.


## 10. Recovery decision table — 21 December 2026

The companion [BATTLE_AUTHORITY_PROTOCOL_RECOVERY_DECISION_TABLE.md](BATTLE_AUTHORITY_PROTOCOL_RECOVERY_DECISION_TABLE.md) translates GAP-01–GAP-03 into candidate command and consumer state models, crash/retry matrices, contiguous event-cursor recovery and an owner-decision register. It makes explicit the difference between same-store atomic effects and external effects requiring stable downstream idempotency/reconciliation. It also identifies the minimum non-duplicative fixtures to add only after approval.

**Governance:** all state names and recovery rules remain proposals. No storage/broker technology, key scope, TTL, snapshot format or poison-event skip policy has been selected. The document does not approve §26 or close any gap. Existing fixtures are not duplicated. P2.10 remains open; BA-06 remains partial; no code, tests, POC, benchmark or practical validation was performed.


## 11. Non-duplication audit against the current CR-10 catalogue — 21 December 2026

The current catalogue and fixture pack were rechecked before any new fixture was proposed. The following distinctions are required to avoid claiming that an adjacent test already proves a missing crash/concurrency boundary.

| Gap | Existing catalogue/fixture | What it proves | What it does not prove | Minimum distinct candidate after approval |
|---|---|---|---|---|
| GAP-01 — first command-ID reservation | BA-CR04-01/02; BA-FX-CR04-IDEMPOTENT-COMMAND-01; BA-CR04-03 and BA-FX-CR04-RECONNECT-SEQUENCE-02 | Retry after a command identity is already recorded; conflicting payload rejection; participant sequence and reconnect behavior. | Two simultaneous first submissions when no registry row exists; one atomic winner; loser convergence before either can resolve or consume RNG. | One concurrent first-claim case: same key/hash converges; same key/different hash conflicts; no second resolution/RNG draw. |
| GAP-02 — consumer effect/inbox atomicity | BA-CR08-03 and BA-FX-CR08-CONSUMER-ACK-LOST-01 | Redelivery after the consumer has already durably applied the effect and advanced inbox/cursor. | Crash after the business effect but before inbox/cursor persistence, or uncertain outcome at an external downstream service. | One crash-window case covering before effect, unknown external outcome, after effect/before inbox, and after commit/before ACK; prove one observable effect. |
| GAP-03 — sequence gap recovery | BA-CR08-01 and BA-FX-CR08-OUTBOX-REPLAY-01; BA-CR08-02 and BA-FX-CR08-PUBLISH-CRASH-01 | Ordered replay/redelivery of known durable events and publisher recovery after crash-before-send. | Consumer receives N+2 while N+1 is absent; holding later event; targeted repair/snapshot base installation; poison-event cursor behavior. | One gap-repair case N then N+2 then N+1, ordered drain; snapshot fallback only if replay is unavailable and owner accepts the rule. Poison-event case remains conditional on owner approval. |

### 11.1 Cross-contract consistency checks

- **Command reservation:** the proposed unique-claim boundary must be reconciled with the already normative participant sequence semantics in Battle Authority §5. The command key, participant identity, canonical payload hash, sequence advancement and authoritative ordering need one recoverable commit boundary; a separate reservation must not accidentally consume a participant sequence or RNG before acceptance.
- **Consumer effects:** the candidate same-store transaction must include the domain effect, event deduplication record and contiguous cursor update. If the effect is external, the downstream idempotency/reconciliation contract must be explicit; transport retries alone do not establish exactly-once effects.
- **Event ordering:** contiguous cursor semantics apply only to streams whose domain contract requires ordered application. Coalescible/notification streams need an explicitly declared separate policy and must not be silently mixed with authoritative domain events.
- **Retention:** the command/status retention decision is distinct from event replay retention and from terminal result uniqueness. One generic TTL must not be inferred for all three.

### 11.2 Status and governance

This audit is a traceability clarification, not an approval of contract §26.1–§26.3. The candidate fixtures remain unadded pending owner approval. No technology, key scope, stream key, snapshot format, TTL or poison-event disposition is selected here. No code, test, POC, benchmark or practical validation was performed.


## 12. Source manifest refresh after cross-contract review — 21 December 2026

The source baseline in §2 was re-fetched from `main` and refreshed. The current blob SHAs used for this documentary review are:

| Source | Repository path | Current blob SHA | Review scope |
|---|---|---|---|
| Battle Authority detailed contract | `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md` | `b33540b8b77ba1728c71ededf94793f689c0f8a8` | §§3, 5–7, 11–14, 26 (proposal) |
| Protocol recovery decision table | `docs/architecture/BATTLE_AUTHORITY_PROTOCOL_RECOVERY_DECISION_TABLE.md` | `fddddfa27186f59ee25abcc26c92368bbf3ff991` | §§2–8; BA-PROT-01..04 and cross-contract dependency audit |
| Fixture pack V1 | `docs/architecture/BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` | `ce71b87d4fcdb3c4a7979837327bf11689f1d7b0` | §§23–24; V1.17/V1.18 documentary fixtures |
| CR-10 conformance catalogue | `docs/architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md` | `f8bb7680ee9746a878225aed622a9089949b5b76` | protocol cases BA-CR04-01/02/03, BA-CR08-01/02/03, BA-CR06-01/02 and BA-GAME-14 |
| B1–B8 integration matrix | `docs/architecture/BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md` | `e13fbe9f45e49aba21d4db1a5ad0a5b6a5eba749` | §§3–5 |
| Battle review remediation log | `docs/architecture/BATTLE_AUTHORITY_REVIEW_REMEDIATION_LOG.md` | `06a52794711196efcc8625b72acdd190e2aec9b3` | §§2, 14 |
| P2.10 cross-review | `docs/architecture/P2_10_BATTLE_AUTHORITY_CROSS_REVIEW.md` | `b9a25c491566bc64c2a18d05f912d45d7125e5f2` | §§3–5 |
| Battle interservice contract | `docs/architecture/BATTLE_SERVICE_INTERSERVICE_CONTRACT.md` | `7a04a2af8c2f471678787c8a4365a73dcd01c2d9` | §§4–7, 12, 14 |
| Client/service contract | `docs/architecture/CLIENT_SERVICE_CONTRACTS.md` | `576b3e8b29616dfea0ad0125857260c05998950f` | §§6, 8 |
| Persistence lifecycle/consistency | `docs/architecture/PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` | `cf27d77c323c058a1dccf347e892e859acab5216` | §§6–8, 22–23 |

The recovery decision table is included explicitly because it is now a direct source for the cross-contract findings. The §2 baseline above is corrected for the stale contract, fixture-pack, remediation-log, cross-review and persistence hashes. No gameplay source was changed by this manifest refresh.

**Verification boundary:** hashes identify the exact Git blobs fetched from the default branch; they do not prove runtime behavior. No fixture was added, no owner decision was inferred, and no executable test, POC, benchmark or practical validation was performed. P2.10 remains open and BA-06 remains partial.
