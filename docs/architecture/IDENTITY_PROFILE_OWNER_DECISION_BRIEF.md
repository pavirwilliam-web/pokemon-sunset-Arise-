# Identity / Profile — Owner Decision Brief (DEC-32 to DEC-39)

**Project:** Pokémon Sunset Arise  
**Phase:** P2.07 — Identity, accounts, profiles and authorization  
**Status:** For owner decision; no choice is approved by this brief.  
**Basis:** `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md`, `IDENTITY_PROFILE_REVIEW_REMEDIATION_LOG.md`, `P2_07_IDENTITY_PROFILE_CROSS_REVIEW.md`, `ACCOUNT_RECOVERY_AND_IDENTITY_LINKING_FLOW.md`, and `ARCHITECTURE_DECISION_REGISTER.md`.

## Executive summary

The documentary cross-review found no material normative contradiction in the current identity/profile model. P2.07 remains open because eight owner decisions are unresolved and the cross-operation idempotency/status/retention schedule has only now been consolidated in the identity contract §5.2.

This brief requests product/security policy choices only. It does not select an identity provider, token format, database, transaction mechanism, numeric threshold, or implementation design. The owner may answer partially; unanswered decisions remain open.

## DEC-32 — Strong proof for identity linking and new devices

**Current documented requirement:** a sensitive identity link or new-device association requires recent proof of account control, strengthened by an independent factor or confirmation where available. The link remains PENDING until required confirmation is complete; the owner is notified and can cancel/revoke an unrecognized link.

**Owner decision needed:** which proof/factor classes are acceptable, what qualifies as sufficiently recent/strong proof, and which exceptional recovery paths (if any) are permitted?

**Not decided:** provider, exact factor technology, challenge lifetime, or fallback implementation.

## DEC-33 — Account recovery policy

**Current documented flow:** recovery is server-authoritative, stateful, versioned and idempotent; a recovery request alone grants no profile access. Completion effects are recorded; terminal states include EXPIRED, CANCELLED and REJECTED.

**Owner decision needed:** approved recovery proof(s), whether one or multiple independent proofs are required, notification channels, any safety delay for risky recovery, and which existing sessions/installations are revoked after successful recovery.

**Not decided:** exact provider, delivery service, numeric delay, or credential format.

## DEC-34 — Anti-enumeration and rate limiting

**Current documented requirement:** public behavior for login/recovery/linking must resist account enumeration; anti-abuse and rate-limiting controls apply, and attackers must not be able to cause a permanent account lockout merely by submitting requests.

**Owner decision needed:** acceptable user-facing challenge/escalation policy and the risk posture for throttling, temporary blocks and recovery after repeated attempts. Numeric thresholds and windows should follow measurement rather than be invented here.

**Not decided:** numeric request limits, time windows, challenge vendor or scoring algorithm.

## DEC-35 — Revocation and in-flight sessions/operations

**Current documented rule:** revocation takes effect at its durable authorization-state/epoch commit. Protected operations not yet durably committed must re-check authorization immediately before irreversible effect; earlier durable commits remain committed and queryable. Multi-domain steps re-check the epoch.

**Owner decision needed:** acceptable maximum revocation propagation delay, session lifetime expectations, and whether any narrowly defined offline exception is acceptable.

**Not decided:** physical fencing/propagation mechanism, provider, database transaction strategy or timing guarantee.

## DEC-36 — Support access and break-glass

**Current documented requirement:** support access is just-in-time, temporary, justified, restricted to a case/resource, audited and reviewable. General permanent access to private profiles/saves is not implied.

**Owner decision needed:** whether support may ever access private campaign content; which roles may request/approve access; whether emergency access is allowed; and what independent review is required afterward.

**Not decided:** vendor roles, staff identities, tooling or operational implementation.

## DEC-37 — Minimum client version by sensitive operation

**Current documented requirement:** sensitive operations may require a minimum compatible client/contract version and a safe upgrade/recovery path. No version floor is currently selected.

**Owner decision needed:** whether to enforce version floors per operation or globally, acceptable deprecation/grace policy, and which limited actions (if any) remain available to an obsolete client.

**Not decided:** version numbers, release calendar or forced-upgrade mechanism.

## DEC-38 — Profile lifecycle and three-profile quota

**Current documented invariant:** maximum three active profiles per account; quota enforcement is atomic. No slot is released implicitly when a profile is archived, marked for deletion or placed into recovery.

**Owner decision needed:** which lifecycle states consume a slot (including deletion requested/in progress, archived, recovery and retention exception), the exact transition at which a slot is released, and whether a deletion can be retracted/restored during any period.

**Not decided:** recovery duration, retention period, deletion technology or legal policy.

## DEC-39 — Retention of idempotency statuses, audit logs and recovery evidence

**Current documented requirement:** operation status must remain queryable throughout the guaranteed retry/recovery window. Audit records are minimized, pseudonymized where possible, access-controlled and integrity-protected. Secrets and full private campaign contents are excluded from ordinary logs.

**Owner decision needed:** retention periods by category (idempotency/result status, security/audit logs, recovery evidence, and any required transaction/support evidence), who may access/export them, and the deletion/exception policy.

**Not decided:** numeric retention durations, storage provider, legal basis or purge implementation.

## Consolidated P2.07 status

- The independent review's major findings IDP-REV-01 through IDP-REV-09 have been translated into documentary requirements or explicitly retained as owner decisions.
- The cross-review found no material normative contradiction across identity, recovery, client/service, profile model, persistence, traceability and threat model.
- Identity contract §5.2 now consolidates, per operation: idempotency key, canonical payload identity, authorization/version precondition, durable status, retry behavior, conflict behavior and the unresolved retention category.
- Exact status payload schemas and retention durations remain deliberately unselected.
- Physical revocation fencing/propagation remains a later architecture design task.
- SEC-ID-01 through SEC-ID-10 and ID-DEL-01 through ID-DEL-09 are future validation cases; none has been executed.

## Owner response format

The owner can answer any subset by referencing DEC-32 through DEC-39. An unanswered item remains open. No response is interpreted as approval.

## Sources and limits

This is a documentary decision brief based on the repository files listed above. No identity provider, backend, database, token format, rate-limit value, retention duration or operational role has been selected. No code, configuration, POC, security test, concurrency test or practical validation has been performed.
