# Account Recovery and Identity-Linking Flow — Conceptual Specification

**Project:** Pokémon Sunset Arise  
**Phase:** P2.07 — Identity, profiles, and authorization  
**Status:** Documentary proposal; no provider, credential format, API, or recovery factor selected; not implemented or tested.  
**Related documents:** IDENTITY_PROFILE_AUTHORIZATION_CONTRACT.md; IDENTITY_PROFILE_SAVE_SECURITY_THREAT_MODEL.md; CLIENT_SERVICE_CONTRACTS.md.

## 1. Purpose and security boundary

This document defines minimum behavior for account recovery, identity linking/unlinking, and adding a new installation. It does not select a provider or a specific authentication factor.

Recovery restores control of the account; it must not become an alternate path that bypasses normal authorization. A recovery request does not itself grant access to profiles, saves, Pokémon, inventory, or social sessions.

## 2. Conceptual lifecycle

A recovery operation uses the following logical states:

1. **REQUESTED** — a request is received; the public response does not reveal whether the account exists.
2. **CHALLENGE_PENDING** — the service issues a scoped, one-time challenge through an eligible recovery channel.
3. **PROOF_VERIFIED** — the required proof has been validated; no profile access is granted solely by this state.
4. **RECOVERY_PENDING** — the service applies any required notification, review, or safety delay. Exact conditions and durations require owner approval.
5. **COMPLETED** — the recovery action is committed and its result is recorded idempotently.
6. **EXPIRED / CANCELLED / REJECTED** — terminal outcomes; no credential or access right is granted.

The state transition is server-authoritative, versioned, and idempotent. Repeated requests with the same operation identifier return the existing status. A conflicting payload using the same identifier is rejected.

## 3. Minimum proof and challenge requirements

- Recovery must establish control through an already verified factor or a separately approved recovery method. A profile name, account ID, installation ID, public presence, or knowledge of game progress is not proof of account ownership.
- A challenge is single-purpose, single-use, time-bounded, and bound to the recovery operation and intended account. It cannot be replayed for another account or operation.
- Challenge material must not appear in URLs, analytics, ordinary logs, or client-visible diagnostics.
- The service applies anti-enumeration and rate limiting to request, verification, resend, and cancellation paths. Public responses must not reveal whether an account exists.
- The service must prevent repeated guessing and automated abuse without creating a permanent account lockout that an attacker can trigger against the owner.
- A support operator cannot bypass proof requirements merely by knowing account/profile metadata.

## 4. Completion effects and session safety

- Recovery completion is an explicit durable transition. Before that transition, no new identity or installation becomes an active account credential.
- On completion, the service applies the approved credential update and the approved session/installation revocation policy. The default secure proposal is to invalidate prior recovery-sensitive sessions and require fresh authentication, but the exact scope and exceptions remain an owner decision.
- The service notifies the account holder through previously verified channels where available. Notification content must avoid exposing secrets.
- The holder must have a documented way to report an unrecognized recovery and request containment.
- Recovery must not alter profile ownership, profile count, campaign data, or save lineage.
- If a recovery flow is cancelled or expires, no partial credential link may remain active.

## 5. Identity linking and new installation registration

- Linking/unlinking an external identity or registering a new device is a sensitive operation.
- Require recent proof of account control, with step-up or independent confirmation when available.
- Notify existing verified channels and provide a way to cancel/revoke an unrecognized link.
- Keep the new identity/installation **PENDING** until required confirmations complete; only then transition it to **ACTIVE**.
- If the confirmation cannot be completed, transition to EXPIRED/CANCELLED and leave the prior account access unchanged.
- Unlinking must not leave the account without a usable recovery/authentication route unless the owner explicitly approves that outcome.
- The exact confirmation channels, factors, and recovery exceptions are owner decisions.

## 6. Support and emergency access

- No standing, broad support access to account credentials, profiles, saves, or campaign content is implied.
- Any support access is just-in-time, time-limited, scoped to a case and resource, justified, approved under a defined policy, and audited.
- Access to private campaign content requires explicit owner-approved policy; support staff cannot silently impersonate a player.
- An emergency/break-glass procedure, if approved, must be narrow, alerted, logged, and reviewed after use.
- Support cannot create a new identity link or bypass account recovery proof on its own.

## 7. Audit and privacy

Record the minimum evidence needed to investigate abuse and prove state transitions:
- operation identifier and state transition;
- pseudonymized account reference;
- initiating actor/service and action;
- proof category and verification outcome, not the secret itself;
- timestamp, correlation ID, risk/abuse decision, and notification outcome;
- revocation/credential-update outcome.

Do not log passwords, one-time codes, recovery tokens, refresh tokens, private keys, full profile data, or complete save content. Access to recovery audit records is itself restricted and logged. Retention and deletion periods remain open.

## 8. Owner decisions required

1. Supported recovery factors and whether a verified email, passkey, external identity, or other method is required.
2. Whether recovery requires one or more independent proofs and what constitutes a sufficiently recent proof.
3. Notification channels and whether a safety delay is required for high-risk recovery.
4. Which existing sessions/installations are revoked at recovery completion and how the user is informed.
5. Whether an emergency recovery path exists and who may authorize it.
6. Support-access scope, approval, duration, and audit review.
7. Anti-abuse thresholds, resend limits, and recovery expiration periods.
8. Retention period for recovery/audit evidence.

No numeric threshold, delay, provider, or credential method is selected in this document.

## 9. Validation cases to add to the future security corpus

| ID | Scenario | Expected result |
|---|---|---|
| REC-01 | Request recovery for an existing and a nonexistent account | Public response does not reveal account existence |
| REC-02 | Replay a used, expired, or wrong-account challenge | Reject; no credential change or profile access |
| REC-03 | Guess repeatedly or request excessive resends | Rate/abuse controls apply without permanent attacker-triggerable lockout |
| REC-04 | Complete recovery | Only approved credential changes occur; session policy is applied; notification is emitted |
| REC-05 | Cancel/expire during pending recovery | No partial identity or installation remains active |
| REC-06 | Link a new identity without recent proof/confirmation | Reject or keep PENDING; existing access remains unchanged |
| REC-07 | Revoke a linked identity or installation | New protected operations are denied according to the approved revocation policy |
| REC-08 | Support operator attempts a recovery bypass | Denied; privileged access and attempt are audited |

These are future test requirements. None has been executed.

## 10. Status

The conceptual recovery and linking flow is documented. Owner decisions in section 8 remain open. No authentication provider, factor, API, key, or production policy has been selected. No implementation, test, POC, or deployment is authorized.
