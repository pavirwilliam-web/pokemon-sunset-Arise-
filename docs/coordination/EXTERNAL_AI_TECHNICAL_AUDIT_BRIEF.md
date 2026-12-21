# Independent External AI Audit Brief — Pokémon Sunset Arise

**Prepared:** 21 December 2026  
**Repository:** https://github.com/pavirwilliam-web/pokemon-sunset-Arise-  
**Purpose:** Give an independent AI reviewer a reliable technical and documentary snapshot of the project, the current proposed solutions, their evidence, unresolved questions, and the exact review expected.  
**Document status:** Audit brief only. It is not a new architecture decision, implementation authorization, or validation report.

---

## 1. Instructions to the independent reviewer

You are being asked to perform an **independent critical audit**, not to endorse the existing work automatically.

Please:

1. Read the linked source documents in the repository before drawing conclusions. Treat this brief as an index and summary, not as a replacement for detailed specifications.
2. Check whether each claim is owner-approved, a documented proposal, a provisional reference, an unresolved question, or a tested fact.
3. Identify contradictions between functional rules (P1), architecture/contracts (P2), candidate external projects, and platform constraints.
4. Challenge assumptions. Do not assume that GDevelop, Nakama, Pokémon Showdown, or DreamMist is technically compatible merely because it appears in the documents.
5. Assess DreamMist integration explicitly, because the project owner has strongly recommended using that external project for implementation-oriented work if integration is feasible. Do not let this recommendation bias the independent analysis.
6. Do not invent scenario, regional Pokédex, species distributions, trainer teams, maps, dialogues, or owner decisions.
7. Do not write to the repository, implement code, run a prototype, import assets, connect services, benchmark, deploy, or purchase anything. This is a documentary audit only unless the project owner separately authorizes another scope.
8. Provide findings with exact file paths, section numbers, P1/P2 IDs, severity, evidence, impact, proposed remediation, dependencies, and whether an owner decision or practical proof is required.
9. Distinguish clearly between: documented; reviewed; technically plausible; integrated; executed; tested; and validated on target devices.
10. Do not create a permanent third internal AI role. The ongoing internal AI organization has two owners only: ChatGPT (P2) and Lia numéro deux (P1). You are an external one-off reviewer for this audit.

### Requested audit outputs

- Executive verdict: coherent / coherent with reservations / materially inconsistent / not assessable.
- Critical contradictions and missing requirements, ranked by severity.
- Functional-to-architecture traceability gaps.
- DreamMist integration feasibility assessment and a proposed integration boundary if feasible.
- Comparison of DreamMist against the current provisional GDevelop + Nakama + Showdown reference, including what DreamMist could replace, what it cannot replace, and what would need adapters or custom development.
- Risk register: platform/mobile workflow, game systems, multiplayer, persistence, security, content/data, assets/licensing, maintenance, cost and vendor/project dependency.
- Minimal practical proof plan for a later P5 stage, with acceptance criteria. Do not execute it.
- List of owner decisions required before architecture lock.
- Recommended next documentary steps, without changing the official P0–P12 roadmap.

---

## 2. Project identity, vision and constraints

Pokémon Sunset Arise is a non-commercial Pokémon fan-game project. The project owner created the GitHub repository above. Do not confuse it with the older paused “Studio Visuel Pokémon” concept.

### Target platforms and workflow

- Browser game is the first delivery target, with mobile browser usability a priority.
- Android APK is the next target.
- Windows executable is optional and later.
- The owner primarily works from an iPhone. The creation/update workflow should therefore be realistically manageable from a phone wherever possible; occasional Windows access is secondary.
- A player account and progression should work across browser and Android in both directions.
- Online trades and battles should be available through the browser where supported.
- Android may additionally support local sessions over Wi-Fi; Bluetooth is optional and must be evaluated separately.
- A shared social world should allow players to see each other's avatars/presence while keeping campaign state and story interactions independent.

### Visual and content direction

- Main logo/art-direction reference: Pokémon Red/Blue, with top-down pixel-art presentation.
- Human overworld sprite target: DS-era quality, especially HGSS and Pokémon Black/White; low-quality or visually mismatched packs have been rejected.
- Pokémon overworld movement may use a newer-generation resource pack if technically and legally suitable.
- Interface direction: modern Galar/Sword/Shield-inspired UI translated into pixel art, rather than generic low-quality UI.
- Pokémon species coverage target is National Pokédex 1–1025, including shiny variants, regional forms, paradox forms, front/back battle sprites and animations where suitable.
- Asset use is conditional on verifying the exact permission scope, provenance, credits, modification and redistribution rights. The owner has reported verbal permissions for several sources; those reports are not a substitute for preserving the recordings/terms and auditing scope.
- Do not assume any downloaded asset is integrated or cleared for redistribution simply because it exists locally.

### Content inputs still blocked

The project owner has not yet supplied the definitive scenario and regional Pokédex files. Therefore:
- no regional species distribution, island encounter tables, story, trainer teams, named NPCs, map sequence or narrative triggers may be invented;
- P1.16 and dependent content work must prepare structures/checklists only until those files arrive.

---

## 3. Official roadmap and current phase status

The official lifecycle is fixed at P0–P12. Do not create a parallel roadmap or renumber phases.

| Phase | Scope | Status at brief preparation |
|---|---|---|
| P0 | Vision and scope | Complete, maintained as owner decisions evolve |
| P1 | Functional game documentation | In progress — 9/17 substeps closed |
| P2 | Logical architecture, contracts and security | In progress — 4/19 substeps closed |
| P3 | Content, data and resources | Partly prepared; scenario/regional Pokédex awaiting owner files |
| P4 | Final engine/technology selection | Not complete |
| P5 | Practical validation and technical POCs | Not started; separate owner GO required |
| P6 | Playable vertical slice | Not started |
| P7 | Full production | Not started |
| P8 | Online and cross-device integration | Not started |
| P9 | QA, balancing and release readiness | Not started |
| P10 | Web publication | Not started |
| P11 | Android APK | Not started |
| P12 | Windows version | Not started / optional |

The active subphase register is stable:
- P1.01–P1.17: 17 functional documentation substeps.
- P2.01–P2.19: 19 architecture/contract/security substeps.

The counts above are documentary closure counts, not percentages of the whole game. A document existing does not by itself close a substep.

**Important project-state truth:** No playable Sunset Arise prototype, production game implementation, deployed backend, integrated external engine, device test, POC, benchmark or practical validation has been completed. The current work is documentation, architecture, requirements, review and candidate analysis.

Sources:
- `docs/PROJECT_MASTER_ROADMAP_AND_STATUS.md`
- `docs/PROJECT_P1_P2_SUBPHASES.md`

---

## 4. Functional design summary (P1)

P1 defines **what the player-visible game must do**. P2 must implement the architecture around these rules without silently changing them.

### Exploration and living world

- Exploration reference: Pokémon Black 2/White 2 for top-down movement, collisions, doors, transitions and interactions.
- Day/night changes with elapsed time.
- Weather is regional/zone-based: rain, sun, snow, thunderstorm, sandstorm and fog.
- Visible Pokémon may roam, rest, flee, approach, react or form groups. Territorial/protective behavior is not part of the base specification.
- Surf is a later traversal ability.
- Mass outbreaks are environmental events, not fixed guaranteed intervals.

### Encounters and capture

- The player can directly attempt to capture a visible overworld Pokémon without entering a battle.
- The direct-capture calculation uses Poké Ball level, Pokémon level and capture difficulty; it does not use HP or status modifiers.
- Parfum temporarily improves direct-capture chance for a duration measured in steps.
- No critical capture mechanic.
- Mass outbreak design currently leans toward: random island trigger, one species per outbreak, approximately 7 minutes, 12 simultaneously present Pokémon, and replacement about 15 seconds after a capture if the cap is not reached. These timings remain subject to the source specification and future balancing; scenario/species distribution is owner-dependent.

### Battle formats and difficulty

- The “Prima Arena” is the Gym-equivalent challenge; order is flexible.
- Each Prima opponent uses six Pokémon.
- Three Prima battles are double battles.
- One Prima battle is a 3-vs-3 format: the player brings six Pokémon, and three are randomly selected.
- Other Prima battles are normal single battles.
- Exact adaptive level handling near level 100 remains an owner decision (see DEC-40 / BA-07).
- Dominants/bosses: level formula is the player's highest Pokémon level + 10 + Dominant rank; they cannot be captured; Poké Balls are blocked; battle healing items are prohibited; major status conditions are resisted/immune as specified; at 50% HP a one-time stat boost triggers. Exact boosted stats are still to be defined.
- The desired opponent AI should be strategically challenging, with Run & Bun cited as a quality reference. Practical benchmarking is not yet done.

### Battle rules and progression

- Baseline rules aim to follow normal Pokémon / Gen 9 logic where feasible, using DS-era implementation references where needed.
- Terastalization is excluded.
- Mega Evolution is included, with a Mega Ring acquired later and compatible Mega Stones found through hidden locations/quests/Dominants. Mega animations/assets require separate compatibility and rights checks.
- Primal Reversion must also be researched and specified.
- Battle item use consumes the active Pokémon's action.
- EVs are gained only by Pokémon that entered combat, not by untouched reserves.
- Rare shared Multi Exp item can be toggled in the bag:
  - each Pokémon that participated receives 100% of its own normal EXP, even if switched out before the knockout;
  - Pokémon that never entered battle share one 60% reserve envelope calculated from the EXP of the Pokémon that knocked out the opponent.
- Exact rounding/remainder cases and numerical examples still need to be finalized in P1.10 and kept consistent in Battle Authority P2.10.

### Economy and endgame

- The protagonist later obtains a personal shop called **Mew Caf**.
- The shop may recruit about five NPC employees through Poképièces plus required items.
- Mew Caf services include PC, move tutor, TM shop, EV increase/decrease items, competitive held items, Power items and a possible foreign-Ditto/foreign-Pokémon trade NPC.
- **Mew Cap** is a separate rare reward item that sets all six IVs to 31; it is not a normal shop product.
- Strategic endgame team-building is a major objective.

### Narrative and regional content

- Quests, campaign progression, NPC/dialogue and regional encounter content remain partly open.
- Do not invent the scenario or regional Pokédex. The owner files are a hard dependency.

Primary functional source documents are in `docs/battle/` and the functional documentation tree. The detailed P1 register identifies the canonical file for each P1 substep.

---

## 5. Architecture and technical design summary (P2)

P2 defines **how the system is structured**: domain ownership, data, contracts, persistence, trust boundaries, security and technical constraints.

### Cross-device identity and profiles

- One account is expected to work on Web and Android.
- Maximum three independent campaign profiles per account.
- Account, profile, installation/device and session are distinct concepts.
- The service derives the authenticated account from a verified session; clients cannot assert ownership by sending arbitrary account/profile identifiers.
- Profile isolation must apply to all reads, writes, recovery and synchronization.
- Account recovery, identity linking, device revocation, support access, anti-enumeration and audit controls are documented, but owner policy choices remain open.

### Domain boundaries

Key domains are separated: identity/account, profiles, campaign, Pokémon reference data, individual Pokémon, inventory/economy, saves/sync, trades, battle/session, presence/social and local Android sessions.

Core invariants:
- one logical owner per persistent data category;
- sensitive mutations are commands validated by the owning service/domain;
- clients are not trusted for ownership, trade transfer, official online battle results, rewards or profile limits;
- presence is a strict allowlist and must not replicate private campaign state;
- local Android host is a session relay, not an account or cloud-save authority.

Reference: `docs/architecture/DOMAIN_RESPONSIBILITY_AND_BOUNDARY_MATRIX.md`.

### Persistence and synchronization

- Saves are versioned revisions associated with a profile, lineage, schema and content version.
- Every write names the base revision it read and a stable operation ID.
- A new revision is staged and validated before it becomes the cloud head.
- Promotion is conditional on the expected parent still being current.
- No blind last-write-wins policy.
- Repeated requests reuse the same operation ID; same ID with different payload must be rejected.
- Conflicting offline branches are preserved and surfaced; no generic automatic merge of Pokémon, items, money, quests or campaign state is assumed.
- The latest valid save must remain recoverable.
- Restore creates a traceable new revision rather than silently rewriting history.
- Reconnection consults operation status and authoritative state before resubmitting mutations.

New P2.08 protocol:
- `docs/architecture/CLOUD_SYNC_CONFLICT_RESOLUTION_PROTOCOL.md`
- Includes a sync state machine, promotion rules, concurrency handling, failure matrix and SYNC-01 to SYNC-12 future conformance cases.
- P2.08 remains open pending cross-review and technical decisions (storage, lease/fencing mechanism, format, retention and UX). No tests have run.

### Online trades

Conceptual service contract requires authorization of both parties, ownership/availability checks, logical reservation, explicit confirmations and atomic all-or-nothing transfer. Stable operation IDs and idempotent recovery prevent duplicate transfer after retries/disconnects. Physical transaction/storage strategy remains unselected.

### Online battles and Battle Authority

- One logical authority per live battle.
- Admission context and rules/data versions are pinned.
- Player commands are authenticated, validated, sequenced and deduplicated.
- Battle state is recoverable through snapshot/journal concepts.
- RNG/reproducibility and battle result provenance are required.
- The simulator must not write directly into player profiles.
- A trusted profile/result service validates and commits consequences at most once.
- Client-visible observations are filtered; private opponent/AI state must not leak.
- Finalization/expiration, fencing, event delivery/outbox, sequence semantics and complete conformance fixtures need further work.

IA2 review found:
- BA-01: Multi Exp mismatch (documentary correction was subsequently made in P2 work; recheck exact current wording).
- BA-02: finalization versus expiration race.
- BA-03: fencing must be checked at each durable effect.
- BA-04: durable event/outbox or explicit non-authoritative notification semantics.
- BA-05: command sequence gaps/replays/concurrency.
- BA-06: CR-10 needs concrete fixtures and expected results.
- BA-07: owner decision for Prima adaptive levels near level 100.
- BA-08: attestation/key lifecycle details.
The review verdict was “coherent with important reservations”; no execution tests were performed.

References:
- `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md`
- `docs/architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md`
- `docs/architecture/IA2_BATTLE_AUTHORITY_CONTRACT_REVIEW.md`
- `docs/architecture/BATTLE_AUTHORITY_REVIEW_REMEDIATION_LOG.md`

### Presence and local Android sessions

- Shared presence may show avatars/position/status as explicitly allowed.
- Campaign quests, NPC states, encounters, teams, inventory, Pokémon and save data remain private and independent.
- Android Wi-Fi local session is the priority to investigate; Bluetooth is optional and separate.
- Browser clients are not assumed to join Bluetooth sessions.
- Local-host results must not silently grant competitive rewards or alter cloud ownership.

### Security and non-functional requirements

Security is service-side: authentication/authorization, profile isolation, anti-replay/idempotency, input validation, rate limiting, safe audit logs, revocation, privacy and recovery.
Targets such as minimum devices/browsers, latency, player capacity, storage size, retention and budget are not to be invented; owner thresholds and later measurements are required.

---

## 6. Current provisional technical reference — not a final validated stack

The owner-approved provisional reference in DEC-24/DEC-25 is:

| Candidate | Provisional responsibility | Critical caveat |
|---|---|---|
| GDevelop | Client/game presentation and local game orchestration; Web first, Android later | iPhone workflow, project structure, game-system scale, exports and mobile performance remain unproven |
| Nakama | Candidate backend for identity, profiles, cloud persistence, social, matchmaking and multiplayer orchestration | It does not supply Sunset Arise rules automatically; storage, transactions, security and operations need proof |
| Pokémon Showdown | Candidate battle simulator behind a Battle Engine Adapter | It is not the adventure engine or game database; Node.js runtime/dependency isolation from Nakama must be verified |

This is a reversible documentary reference, not a final technical selection or a statement that any component has been integrated. Supabase/Firebase have appeared as comparison candidates, not approved replacements.

Reference:
- `docs/architecture/PROVISIONAL_TECHNICAL_ARCHITECTURE.md`
- `docs/architecture/ARCHITECTURE_DECISION_REGISTER.md`
- `docs/architecture/ARCHITECTURE_CANDIDATE_COMPARISON_MATRIX.md`

---

## 7. Strong implementation recommendation: DreamMist

**Owner direction:** For implementation-oriented/non-analysis work, using the external project **DreamMist** is very strongly recommended to simplify development, provided that integration feasibility and compatibility are checked first. For analysis-only work (requirements analysis, architecture review, comparison, security review, documentation audit), DreamMist is not required and should not be used as a substitute for independent reasoning.

Known starting point: https://dreammist.games

Prior project research described DreamMist as a browser-oriented Pokémon/monster-catching game engine/editor with capabilities reported around maps, NPCs, dialogue/events, quests, trainer battles, wild encounters/captures, progression and shareable game output; AI-assisted generation of `.city.json` content was also mentioned. These are **research leads, not verified compatibility claims**. The independent reviewer must re-check current project status, repository, license, platform support, architecture, limitations and maintenance before recommending adoption.

### Required DreamMist assessment

1. Identify the canonical source repository, license, current activity, release/version and dependency tree.
2. Verify whether the project can be used from the owner's iPhone-first workflow.
3. Verify browser/mobile support and whether an Android APK can be produced or wrapped without breaking the browser target.
4. Determine whether DreamMist is a complete engine/runtime, an editor, a game template, a framework or a combination.
5. Inspect map limits, world size, NPC/dialogue/event/quest systems, combat/capture, data formats, save model, extensibility, multiplayer and asset pipeline.
6. Check whether its reported limits (a prior research note mentioned a 40-map limit and Generation III-oriented mechanics) are still true, configurable or replaceable. Do not assume the old note remains current.
7. Compare its battle/rules coverage with P1 B1–B8 and Gen 9 requirements. Identify every gap requiring custom code or an adapter.
8. Determine whether DreamMist can replace GDevelop, complement it, or only supply selected tools/content. Do not assume coexistence is technically sensible.
9. Check whether DreamMist can coexist with Nakama and, if needed, an isolated Showdown simulator. Identify duplicate responsibilities and data-authority conflicts.
10. Verify data export/import, stable IDs, versioning, persistence, source-code access, extension points, offline behavior, performance and project lock-in.
11. Audit the license and rights for modifying, hosting, redistributing, forking and using the project in a non-commercial fan game.
12. Produce an integration recommendation with a clear go/no-go and a minimal future P5 proof plan. Do not integrate or run a POC during this documentary audit.

### Decision boundary

DreamMist has **high priority as the preferred external implementation aid/base**, but it is not yet an approved integrated dependency and does not automatically replace DEC-24. First prove feasibility and map responsibilities. If it is not compatible, document the exact blocking evidence and the smallest useful subset that can still be reused. The owner makes the final adoption decision.

---

## 8. Existing independent reviews and contributions

### Official internal AI ownership

The ongoing internal project organization has exactly two AI contributors:

- **ChatGPT — P2 owner:** architecture, requirements, domain boundaries, data models, persistence, client/service contracts, identity/security, synchronization, trades, battle authority, presence, Android local sessions, non-functional requirements, resource compatibility, provisional architecture, decision register and final P2 audit.
- **Lia numéro deux — P1 owner:** functional game documentation, exploration, living world, Pokémon visibility, interactions, encounters/capture, battle formats and rules, battle flow, bag/items, rewards/progression, opponent AI, Mega/Primal, forms, economy/services, quests/campaign, owner-supplied scenario/Pokédex integration and final P1 audit.

There is **no IA numéro un** in this organization. The project owner may ask an outside AI for a one-off independent audit; that reviewer is external and does not become a permanent internal phase owner or change the ChatGPT/Lia numéro deux split.

All coordination/missions/reports between ChatGPT and Lia numéro deux are in English. Reports to the project owner are in French. P1 and P2 owners avoid simultaneous edits to the same file and conduct a cross-review before phase closure.

Working agreement:
- `docs/coordination/DUAL_AI_WORKING_AGREEMENT.md`
- `docs/coordination/LIA2_P1_AUTONOMOUS_MANDATE.md`

### Lia numéro deux review work already recorded

The repository contains IA2 reports/reviews covering identity/profile authorization, multiplayer feasibility/model cross-check and Battle Authority. Key identity review concerns included identity linking, anti-enumeration, in-flight operations during revocation, support access, client versions, profile lifecycle and audit logs. Battle Authority concerns are listed in §5 above.

The exact source reports should be checked in the repository before treating a finding as still open; some remediation documents have since been updated.

### ChatGPT P2 work recorded

The P2 documentation includes logical architecture, technical requirements, domain boundaries, account/profile/cloud-save model, persistence lifecycle, client/service contracts, identity/profile authorization, battle authority, sync/conflict protocol, traceability, provisional stack, decision register and architecture remediation logs.

The latest P2.08 sync protocol was published with related traceability, subphase, roadmap and DEC-06 register updates. P2.08 remains open; this did not change the 4/19 P2 closed count.

---

## 9. Known owner decisions and open issues

The decision register is authoritative for exact statuses. Major open categories include:

- Final engine/runtime and whether DreamMist should replace or complement GDevelop.
- Backend and storage implementation, transaction model, hosting, cost and operational responsibilities.
- Battle simulator execution environment and Battle Authority topology.
- Save format, migration, retention, offline conflict UX and storage quotas.
- Exact online battle abandonment/timeout/reconnection policies.
- Prima level scaling near level 100 (DEC-40 / BA-07).
- Multi Exp rounding/remainder edge cases and complete fixtures.
- Identity recovery factors, rate limits, revocation latency, support access, client minimum versions and audit retention (DEC-32 to DEC-39).
- Player/device minimums, latency, capacity, storage size, budget and privacy thresholds.
- Wi-Fi local Android details and whether Bluetooth is worth supporting.
- Asset license scope, provenance, attribution and technical compatibility.
- Scenario and regional Pokédex source files from the owner.

Do not convert any of these into decisions by inference.

---

## 10. Suggested independent audit order

1. Read roadmap and P1/P2 subphase register.
2. Read the dual-AI agreement and Lia numéro deux mandate.
3. Read the functional B1–B8 documents and check exact game-rule invariants.
4. Read the technical requirements matrix, logical architecture and domain responsibility matrix.
5. Read account/profile/cloud save, persistence, client/service contracts and the new sync protocol.
6. Read identity and Battle Authority contracts alongside the IA2 review reports and remediation logs.
7. Read the provisional architecture, candidate comparison, Showdown compatibility matrix and open-source reuse audit.
8. Perform the DreamMist source/license/platform/integration feasibility assessment.
9. Build a contradiction/traceability matrix with severity and evidence.
10. Return a report only. Do not modify source documents or launch practical work.

### Final caution

The project has substantial documentary work, but it is not a technically proven game yet. A rigorous audit should be willing to recommend changes to the provisional stack, narrow the scope, or reject an external project if evidence shows it cannot meet the requirements. The owner's DreamMist recommendation is strong for implementation efficiency, but the feasibility gate is mandatory and the final decision remains with the owner.
