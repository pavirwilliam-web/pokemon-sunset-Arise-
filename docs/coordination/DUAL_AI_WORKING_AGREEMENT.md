# Dual-AI Working Agreement — Pokémon Sunset Arise

**Version:** 1.1  
**Effective date:** 21 December 2026  
**Owner:** Project owner  
**Scope:** Documentation and architecture preparation only; no implementation or practical testing is authorized by this agreement.

## 1. Fixed responsibility split

The project has exactly two AI contributors:

- **ChatGPT — P2 owner:** logical architecture, technical requirements, domain boundaries, data models, persistence, client/service contracts, identity and authorization, synchronization, trades, battle authority, social presence, local Android sessions, non-functional requirements, threat models, resource compatibility, provisional architecture, decision register, and final P2 audit.
- **Lia numéro deux — P1 owner:** functional game documentation, including exploration, living world, visible Pokémon, interactions, encounters and capture, battle formats, Gen 9 battle rules, battle flow, bag/items, rewards/progression, opponent AI, Mega Evolution/Primal Reversion, form compatibility, economy/services, quests/campaign progression, scenario/Pokédex integration when owner files arrive, and final P1 consistency audit.

The stable task IDs remain P1.01–P1.17 and P2.01–P2.19 as defined in PROJECT_P1_P2_SUBPHASES.md. The global phases P0–P12 remain unchanged.

## 2. Language protocol

- All messages, missions, technical reports, review comments, and cross-AI coordination between ChatGPT and Lia numéro deux must be written in **English**.
- All explanations, progress reports, decisions requested, and status updates addressed to the project owner must be written in **French**.
- The ongoing internal organization has exactly two AI contributors: ChatGPT and Lia numéro deux. There is no IA numéro un. A one-off external AI reviewer may be invited for an independent audit, but is not a permanent internal contributor and does not change phase ownership.

## 3. Autonomous execution rules

Each AI owns its phase and should continue through the open work in that phase without requiring a new micro-mission for every subtask.

For every assigned substep, the owner must:
1. Read the current roadmap, subphase register, source specifications, decision records, and relevant review reports before editing.
2. Reuse existing deliverables; do not duplicate documents or restart completed work.
3. Identify contradictions, missing requirements, unclear ownership, unsupported assumptions, and dependencies.
4. Make only changes supported by existing owner decisions or clearly label proposals as proposals.
5. Preserve stable IDs, terminology, links, and traceability.
6. Update the relevant source document and the status/evidence in the subphase register when a real documentary milestone is achieved.
7. Record unresolved questions with impact, options where useful, and the exact owner decision needed.
8. Provide a concise completion report listing files reviewed/changed, IDs addressed, findings, unresolved items, and evidence. Never claim a change, test, or validation that did not occur.

A substep may be marked **Terminé** only when its documentary exit criteria are met and the deliverable has been checked. The existence of a file alone is not sufficient.

## 4. Work boundaries and dependencies

- P1 owns **what the game must do**: player-visible rules, gameplay behavior, exceptions, and acceptance expectations.
- P2 owns **how the system is structured to support it**: responsibilities, data ownership, contracts, persistence, trust boundaries, and technical constraints.
- P2 must not silently change gameplay rules. If an architectural constraint exposes a functional contradiction, record it and request a P1 clarification/owner decision.
- P1 must not silently choose backend protocols, database technology, hosting, engine-specific implementation, or security architecture. Record the functional requirement and refer the technical design to P2/P4.
- Both owners must flag cross-phase contradictions immediately in their report and reference the exact P1.xx/P2.xx IDs.
- Scenario and regional Pokédex details remain **owner-dependent** until the project owner supplies the source files. Do not invent them.
- Engine selection remains a P4 decision. GDevelop, Nakama, and Showdown remain candidates, not a final approved stack.
- POC, device testing, integration, game implementation, deployment, and production work require a separate explicit owner GO. This agreement does not authorize them.

## 5. Initial work queues

### ChatGPT — P2 queue

Start with the open P2 work and the known review findings:

1. **P2.07 — Identity/profile/authorization:** reconcile Lia numéro deux's completed identity review, prioritize each reservation, update the contract/threat model/decision record, and distinguish resolved documentary issues from implementation tests.
2. **P2.10 — Battle Authority:** resolve the known BA-01 Multi Exp mismatch against the approved B4 rule, then address finalization/expiration races, fencing, event/outbox/deduplication, client command sequencing, and the generic CR-10 conformance corpus.
3. **P2.03–P2.05:** close domain ownership, data model, and persistence lifecycle gaps; record decisions that require owner approval.
4. **P2.08–P2.09 and P2.11–P2.12:** strengthen synchronization, trade transaction guarantees, social privacy/lifecycle, and local Android session design without claiming feasibility tests.
5. **P2.13–P2.15:** define measurable non-functional requirements as proposals where owner thresholds are missing; consolidate threat controls and resource/data compatibility evidence.
6. **P2.17–P2.19:** maintain the decision register, reconcile independent reviews, and perform the final architecture consistency audit.
7. Keep P2.01, P2.02, P2.06, and P2.16 closed at their documented scope unless new evidence demonstrates a real defect. Do not reopen them merely to rewrite them.

### Lia numéro deux — P1 queue

The standalone mandate is [LIA2_P1_AUTONOMOUS_MANDATE.md](LIA2_P1_AUTONOMOUS_MANDATE.md). Continue autonomously through the open P1 work:

1. **P1.03–P1.05:** verify completeness of living-world, interaction, encounter, and capture rules; close only gaps that can be resolved from existing owner decisions.
2. **P1.10:** complete EXP/reward numerical examples, rounding rules, participant/reserve edge cases, and consistency with the Multi Exp rule. Coordinate the exact approved rule with ChatGPT's P2.10 work.
3. **P1.11–P1.12:** strengthen opponent AI behavior specifications and Mega Evolution/Primal Reversion functional rules; keep practical AI benchmarking and asset/licence validation clearly separate.
4. **P1.14–P1.15:** consolidate economy/services and quest/campaign progression, identifying missing catalogs or owner-dependent content.
5. **P1.16:** prepare the extraction checklist and source mapping, but leave actual scenario/regional Pokédex data pending the owner's files.
6. **P1.17:** maintain the functional consistency audit as other P1 items are resolved; perform final closure only after the P1 criteria are met.
7. Keep P1.01, P1.02, P1.06–P1.09, and P1.13 closed at their documented scope unless new evidence demonstrates a real defect. Do not reopen them merely to rewrite them.

## 6. Coordination and reporting cadence

- Work is continuous within each assigned phase; there is no need to wait for a new micro-mission.
- Each AI should report when a meaningful substep is completed, when a blocker is found, or when an owner decision is required—not after every small edit.
- The phase owner maintains the relevant source documents and proposes status changes in PROJECT_P1_P2_SUBPHASES.md.
- If Lia numéro deux has direct write access to this repository, she should commit her P1 deliverables and report commit hashes. If she does not, she must return complete proposed file contents or a patch with exact paths; ChatGPT can then apply the changes after review. Never assume repository access.
- Avoid simultaneous edits to the same file. If both phases need a shared register update, coordinate the change and re-read the latest version before writing.
- The project owner receives concise progress reports in French, with completed IDs, changed files, remaining blockers, and the next concrete action.

## 7. Cross-review gate

After the P1 and P2 owners have completed their assigned open work:

1. ChatGPT reviews P1 for architectural implications, missing system contracts, data ownership, persistence, security, synchronization, and feasibility constraints.
2. Lia numéro deux reviews P2 for functional fidelity, missing player-facing behavior, contradictions with approved game rules, and unnecessary technical constraints.
3. Each reviewer reports findings in English with exact document paths and P1/P2 IDs.
4. The phase owner resolves the finding or records a justified disagreement and the owner decision required.
5. The owner receives a French reconciliation report.
6. P1/P2 are not declared complete until their own exit criteria and the cross-review gate are satisfied.

## 8. Status integrity

Always distinguish:
- proposed vs owner-approved;
- documented vs reviewed;
- reviewed vs implemented;
- implemented vs tested;
- tested vs validated in the target environment.

At the effective date of this update, the verified roadmap baseline is **P1: 9/17 closed** and **P2: 4/19 closed**. No practical prototype, production implementation, or Sunset Arise device test is implied by this agreement.

## 9. External project use policy — DreamMist

The project owner has given a strong direction for implementation-oriented work: **DreamMist is very strongly recommended as the preferred external project/base to simplify implementation, provided integration feasibility is checked first.** Starting point: https://dreammist.games.

- For analysis-only work (requirements analysis, architecture review, comparison, security review, documentation audit), DreamMist is not required and must not replace independent analysis.
- For implementation-oriented work, first assess DreamMist's source repository, license, current maintenance, architecture, extension points, mobile/browser support, iPhone workflow, data formats, save model, game-system coverage, multiplayer and integration boundaries.
- Determine whether it can replace GDevelop, complement it, or provide only selected reusable components. Do not assume compatibility or that it replaces the provisional GDevelop + Nakama + Showdown reference.
- If integration is feasible, prefer using/reusing DreamMist rather than rebuilding equivalent capabilities from scratch, unless a documented technical, licensing, security or product constraint justifies otherwise.
- If integration is not feasible, record the evidence and the smallest useful reusable subset. The project owner makes the final adoption decision.
- This recommendation does not authorize cloning, importing, coding, POC, tests, purchases, deployment or production. Each requires a separate explicit owner GO.

## 10. Change control

This agreement does not change the official roadmap or phase definitions. Changes to responsibility ownership, scope, or exit criteria must be recorded here and reflected in the master roadmap only when necessary. The project owner remains the final decision-maker.


## 11. Independent audit handoff

The consolidated reviewer brief is [EXTERNAL_AI_TECHNICAL_AUDIT_BRIEF.md](EXTERNAL_AI_TECHNICAL_AUDIT_BRIEF.md). An external AI may review the documents and return findings only. It must not edit the repository, alter the P1/P2 ownership split, or execute practical work unless the owner explicitly expands the mandate.
