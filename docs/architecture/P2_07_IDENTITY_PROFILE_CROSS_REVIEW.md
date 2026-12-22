# P2.07 Identity / Profile Cross-Review

**Date:** 21 December 2026  
**Owner:** ChatGPT — P2  
**Scope:** Documentary cross-review only. No implementation, provider configuration, runtime test, security test, or POC.

## 1. Sources reviewed

- `IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md` — §§2–5.2, 7, 9.
- `ACCOUNT_RECOVERY_AND_IDENTITY_LINKING_FLOW.md` — §§1–6.
- `CLIENT_SERVICE_CONTRACTS.md` — §§15.1–15.2, 26.1–26.6.
- `ACCOUNT_PROFILE_AND_CLOUD_SAVE_MODEL.md` — §§2–4.
- `PERSISTENCE_DATA_LIFECYCLE_AND_CONSISTENCY.md` — §§3.1–3.2, 4.2–4.4, 6.
- `REQUIREMENTS_CONTRACTS_PERSISTENCE_TRACEABILITY.md` — NET-01, NET-02, NET-13, NET-15, SAVE-01.
- `IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md` — identity/profile/save/operator threat families.
- `IDENTITY_PROFILE_REVIEW_REMEDIATION_LOG.md` and `IA2_IDENTITY_PROFILE_AUTHORIZATION_REVIEW.md`.

## 2. Cross-document findings

| Area | Cross-document result | Remaining gap |
|---|---|---|
| Account / profile / installation / session separation | Consistent across identity contract, client/service context, and account/profile model. Opaque identifiers are selectors, never proof of authorization. | Concrete authentication provider and credential/session model remain undecided. |
| Profile ownership and three-profile quota | Consistent: service-side ownership check; atomic quota check with creation; no implicit slot release for archived/deleting/recovery states. | Owner decision DEC-38 must define which lifecycle states consume a slot and when release occurs. |
| Identity linking / new installation | Contract §§4.5 and 26.2 align with recovery flow §§3–5: recent proof, independent confirmation where available, notification, PENDING until confirmation, cancellation/revocation. | Factors, verified channels, exceptions and timing remain owner decisions DEC-32/33. |
| Recovery | Recovery state machine is server-authoritative, idempotent and does not itself grant profile access; completion effects align with identity/session boundaries. | Approved recovery factors, delays, notification channels and session-revocation scope remain open. |
| Revocation race | Identity contract §5.1 and client/service §26.3 express the same durable linearization rule: uncommitted protected effects recheck authorization; earlier durable commits remain committed; saga steps recheck. | Physical propagation/fencing and acceptable timing are not selected; DEC-35 remains open. |
| Anti-enumeration / abuse | Contract §§4.1/6 and client/service §26.4/26.6 align with recovery flow §3: non-enumerating public behavior, rate limits and no attacker-triggerable permanent lockout. | Numeric thresholds, windows, challenges and recovery policy require DEC-34 and later measurement. |
| Support / break-glass | Identity contract §7 and recovery flow §6 align on scoped, temporary, justified, approved and audited access. | Support scope, approval, emergency procedure and access to private campaign data require DEC-36. |
| Client compatibility | Identity contract §9 and client/service §26.6 require per-sensitive-operation minimum versions and safe upgrade/recovery paths. | Version floors, grace periods and exceptions require DEC-37. |
| Idempotency | Identity contract §5.2 enumerates profile, identity-link, installation, session and save operations; recovery flow defines stable operation IDs and rejects conflicting payload reuse. | The cross-document corpus does not yet define one complete retention/status contract for every operation family. Retention is DEC-39; status-query semantics and payload fingerprint rules should be consolidated before closure. |
| Audit / retention | Identity contract §7 and client/service §26.4 agree on minimized, pseudonymized, access-controlled audit events and no secrets in ordinary logs. | Retention periods and export/deletion policy require DEC-39. |

## 3. Traceability result

The reviewed identity requirements map consistently to:
- NET-01 — cross-platform account and identity;
- NET-02 / SAVE-01 — profile ownership and quota;
- NET-13 — authorization and security controls;
- NET-15 — privacy, support access and data lifecycle.

No material normative contradiction was found in the reviewed identity, recovery, client/service, profile-model and persistence invariants. This is a documentary consistency finding, not evidence that a runtime enforces them.

## 4. Required follow-up

1. Keep DEC-32 through DEC-39 open until the owner supplies the relevant decisions.
2. Consolidate the operation matrix into a single cross-document schedule: operation, stable idempotency key, canonical payload identity, authorization/version precondition, durable status lookup, conflict behavior and retention.
3. Define the physical revocation propagation/fencing design only after the relevant P2/P4 architecture choices; do not invent a timing target.
4. Re-run this cross-review after owner decisions and the idempotency/status-retention schedule are incorporated.
5. Keep SEC-ID-01 through SEC-ID-10 as future validation cases. They require a separate explicit owner GO.

## 5. Status

**Documentary cross-review completed with open decisions and one remaining specification task (idempotency/status/retention consolidation). P2.07 is not closed.** No provider, protocol, database, token format, numeric threshold or retention duration was selected. No code, configuration, POC or practical test was performed.


## 6. Follow-up review after operation-matrix consolidation — 22 December 2026

The previously identified specification task is now complete in identity contract §5.2. This follow-up rechecked that matrix against the current client/service contract and recovery flow.

| Operation family | Identity contract §5.2 | Cross-contract evidence | Remaining limitation |
|---|---|---|---|
| Profile create / rename / delete | Stable operation key, canonical target/payload, ownership or state precondition, durable status, replay/conflict rule | Client/service §§15.2, 26.1–26.3 and 27; deletion status in §27.3 | Exact public status representation and retention remain open |
| Identity link / unlink and installation | Stable key, target identity/installation, recent proof, confirmation and expected state | Client/service §§15.1 and 26.2–26.3; recovery/linking flow §§3–6 | Owner-selected proof classes, channels and session policy remain open |
| Session renewal / revocation | Stable operation identity, current credential/epoch precondition, replay rejection | Client/service §§15.1 and 26.1–26.3 | Credential lifecycle and physical propagation remain architecture decisions |
| Save promotion / restoration | Stable key, profile/lineage/revision identity, expected parent and durable result | Client/service §§15.3–15.4, 26.1–26.3 and cloud-sync/persistence contracts | DEC-46 retention and physical status-query design remain open |
| Account recovery | Stable recovery operation and challenge binding; terminal status and replay rejection | Recovery flow §§2–4 and 7–9 | Approved factors, expiry, notification and retention remain owner decisions |

### Reconciliation result

1. The operation matrix now covers the previously missing fields: stable idempotency key, canonical payload identity, authorization/state or version precondition, durable status, same-payload replay, conflicting-payload rejection and retention category.
2. Client/service contracts independently support the core semantics: operation identity remains stable during retries; a timeout does not prove success or failure; the client consults the existing status rather than creating a second operation.
3. Recovery uses a single-purpose, single-use challenge bound to the account and operation; a reused or mismatched challenge is rejected.
4. Deletion has a dedicated durable status contract and keeps profile lifecycle states distinct from public operation statuses.
5. No conflicting normative rule was found in this focused documentary recheck.

### Residual gaps — not silently resolved

- Exact response/status payload schemas and the common status-query interface are not specified; no API shape is invented here.
- DEC-32–DEC-39 remain owner decisions. DEC-46 must be reconciled with DEC-39 for save-operation retention.
- Physical revocation fencing/propagation, credential rotation, transaction boundaries and storage behavior remain later architecture work.
- SEC-ID-01–SEC-ID-20 and ID-DEL-01–ID-DEL-09 remain future validation cases; none was executed.

**P2.07 milestone:** the operation-matrix consolidation and this documentary recheck are complete. P2.07 remains open pending owner decisions, physical architecture design where applicable, and future validation under a separate GO. This is not implementation or runtime security proof.
