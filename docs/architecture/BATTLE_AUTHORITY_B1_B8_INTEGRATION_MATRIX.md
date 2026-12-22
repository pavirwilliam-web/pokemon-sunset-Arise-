# P2.10 — Battle Authority cross-domain integration matrix (B1–B8)

**Project:** Pokémon Sunset Arise  
**Owner:** P2 / ChatGPT  
**Date:** 21 December 2026  
**Status:** Documentary integration contract; no code, test, POC, benchmark or implementation validation.  
**Scope:** Trace the hand-offs between encounter rules, battle flow, items, AI, rewards, capture and transformations. This document does not define scenario content, species availability, trainer rosters, map locations or missing numerical rules.

## 1. Governing principle

The Battle Authority is the single authority for admitted battle state, command legality, state transitions, RNG progression, terminal outcome and durable result. Functional documents B1–B8 own gameplay rules within their domains. The Authority must enforce those rules; it must not silently replace them with engine defaults or invent missing content.

A client, AI evaluator, animation layer or presentation event may request or display an action, but cannot authoritatively mutate battle state or decide a result.

## 2. Source manifest

| Domain | Source | Blob SHA |
|---|---|---|
| B1 | `docs/battle/GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md` | `f9d3536d9bffff53faf430e62a279f0658bfb5d9` |
| B2 | `docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` | `e73608854120bb250fa1eb7d7e9fafe0c6858382` |
| B3 | `docs/battle/GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md` | `c48e1d7e97348afeae7d41b91fe0f948b6f6d727` |
| B4 | `docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` | `cbf189e05fca095cbce7ca4c7dbe570b1b4f7e8c` |
| B5 | `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md` | `9a4405f87b0b355f175fcf847d5c68b57ac16870` |
| B6 | `docs/battle/GEN9_ADVENTURE_POKEMON_CAPTURE_SYSTEM.md` | `d54dc07b8e8b6b903c548b763074b2e74676d287` |
| B7 Mega | `docs/battle/GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md` | `e7df55c3abb15b5d6c986fa44e86500538db9639` |
| B7 Primal | `docs/battle/PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md` | `bdee3e41fe5301b422c02ed749dba92ac9cef5dd` |
| B8 | `docs/battle/FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md` | `d84530d52a5b47e14930fe326d447d34a4223eaa` |
| Authority | `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md` | Current contract blob is pinned in the fixture pack source manifest. |

If any functional source changes, the affected row and fixtures must be re-reviewed against the new blob before reuse.

## 3. Domain ownership and integration hand-offs

| Lifecycle point | Functional owner | Authority responsibility | Required invariant / boundary |
|---|---|---|---|
| Encounter declaration and admission | B1 + encounter data; B2 trigger/lifecycle | Validate declared format, sides, participants, active slots, roster references and encounter constraints; freeze the admitted snapshot | Simple is default; double or 3v3 only when declared. Ordinary trainer teams and Dominant identities are supplied by content data, never generated from player level. |
| Adaptive encounter values | B1 | Calculate approved Prima/Dominant level formulas from the admission snapshot and cap at 100 | Prima slots 1–5 use min(100,N+2), slot 6 min(100,N+3). Dominant uses min(100,N+10+rank). No mid-battle recalculation. |
| Turn/action requests | B2 + battle mechanics reference | Validate actor, phase, action window, target, PP, status, inventory and current state before accepting a command | No client or AI request bypasses server-side legality. Full tactical scheduling/event ordering remains an explicit unresolved design item where B2 does not specify it. |
| Battle item use | B3 | Check item eligibility, target, stock and encounter restrictions; apply effect and consume the acting Pokémon's action only for a valid effective use | No-effect/invalid use consumes neither item nor action. In doubles, only the acting Pokémon's action is replaced. Dominant healing prohibition is enforced. |
| AI observation and decision | B5 | Construct the permitted observation, validate proposed command and revalidate at execution | AI sees its own encounter data plus current/revealed/explicitly authorized player facts. Hidden inventory, unrevealed reserves/stats, pending commands and future RNG are not exposed by default. |
| Capture | B6 + B2 encounter restrictions | Select the correct capture path and validate target eligibility, formula inputs, Ball stock and terminal outcome | Direct overworld capture is not a battle and does not read target HP/status. Battle capture uses B6; no critical-capture roll. B1 Dominants cannot be captured. |
| Switches and entry effects | B2 + battle mechanics reference + B8 | Validate replacement slot, faint state, entry hazards, form state and event ordering | Do not infer a complete turn scheduler from isolated functional rules. Keep Pokémon identity and its persistent state attached through switches. |
| Mega / Primal / form changes | B7 + B8 | Validate eligibility, per-trainer use limits, held item/device, automatic triggers, weather/form layers and state transitions | Mega and Primal are distinct systems. Presentation/animation cannot apply a second mutation. Unsupported form stacking is rejected. |
| Knockout and rewards | B2 + B4 | Emit one authoritative knockout/outcome event; calculate reward eligibility against the correct event chronology; commit once | Participation and EV eligibility follow B4. Reserve EXP rounding, remainder and unresolved KO attribution stay conditional until owner approval. No retroactive reward is inferred. |
| Terminal outcome and persistence | B2 + Battle Authority contract | Resolve win/loss/capture/escape/defeat, persist campaign flags and commit rewards idempotently | Client claims cannot override outcome. Save only at documented stable boundaries. A battle cannot be finalized twice. |

## 4. End-to-end lifecycle (documentary)

1. **Declare:** content supplies an encounter definition and references the applicable B1 format and special rules.
2. **Admit:** Authority validates the encounter and freezes the relevant player/encounter snapshot. Adaptive levels are calculated once from that snapshot.
3. **Observe:** the player client and opponent AI receive separate projections; B5's information boundary applies to the AI projection.
4. **Submit:** each action is submitted as a command associated with the current battle, actor, command sequence and expected state/version.
5. **Validate:** Authority rechecks legality against the current authoritative state and the pinned ruleset. Invalid commands produce no gameplay mutation.
6. **Resolve:** the selected battle engine/rules adapter resolves the accepted action. B2/B3/B7/B8 event semantics are applied by their owners; exact scheduler ordering remains open where not stated by source.
7. **Record:** authoritative state changes, RNG advancement and emitted events are recorded in the battle's durable sequence.
8. **Repeat or terminate:** continue while the battle remains active; otherwise determine one terminal result.
9. **Reward and persist:** B4 reward logic runs against the resolved chronology; the terminal result and campaign updates are committed idempotently before return to a stable exploration state.

This sequence defines ownership and trust boundaries. It does not select a physical database, broker, simulator, transaction technology or event scheduler.

## 5. Cross-domain integration fixtures (documentary only)

| Fixture ID | Combined sources | Preconditions / action | Expected invariant |
|---|---|---|---|
| `BA-FX-XDOMAIN-ADMISSION-SNAPSHOT-01` | B1 + B2 + Authority | Admit a declared Prima encounter at player maximum level N=97; mutate the external party after admission | The six champion levels are frozen at 99/100 according to B1; the admitted encounter does not silently recalculate after admission. |
| `BA-FX-XDOMAIN-DOMINANT-GATES-01` | B1 + B2 + B3 + B6 | In a Dominant encounter, submit healing, Poké Ball and major-status attempts against the Dominant | All three prohibited paths are rejected without item consumption, capture RNG or prohibited status mutation; the ally remains governed by its own documented eligibility. |
| `BA-FX-XDOMAIN-ITEM-ACTION-DOUBLE-01` | B2 + B3 + Authority | In a declared double, one active Pokémon submits a valid healing item and the partner submits a legal move | The valid item resolves under B3 and consumes only its actor's action; the partner's action remains independently eligible. No full turn-order assumption is added. |
| `BA-FX-XDOMAIN-AI-LEGALITY-REVALIDATE-01` | B5 + Authority | AI proposes a move legal in its observation, but the authoritative state changes before command execution | Authority revalidates against current state; stale/now-illegal command is rejected without PP, RNG, item or battle-state mutation. |
| `BA-FX-XDOMAIN-MEGA-PRIMAL-STATE-01` | B7 + B8 + Authority | A battle state contains an eligible Primal entry trigger and a separate eligible Mega request | Each transformation follows its own B7 conditions/counter; B8 state layers and weather transitions apply once; animation cannot duplicate the mutation. |
| `BA-FX-XDOMAIN-SWITCH-FORM-PERSIST-01` | B2 + B8 + Authority | A transformed Pokémon is switched out and later returns while entry effects and a temporary form/state are present | The Pokémon's state remains attached to the correct entity; entry effects and form restoration follow the source-defined order. No unsupported transfer or stacking is introduced. |
| `BA-FX-XDOMAIN-KO-REWARD-CHRONOLOGY-01` | B2 + B4 + Authority | Resolve sequential KOs with a late entrant, a switched-out participant and a reserve group | Each KO is evaluated using its own participation chronology; no retroactive participation; unresolved rounding and owner-dependent cases remain marked conditional. |
| `BA-FX-XDOMAIN-TERMINAL-REWARD-COMMIT-01` | B2 + B4 + Authority | A terminal capture or win/loss is followed by a retry after acknowledgement loss | Exactly one terminal outcome and one reward commit are durable; retry is idempotent; return/save occurs only at the documented stable boundary. |

These fixtures combine already documented source invariants. They do not supply missing scenario teams, Pokémon, moves, item catalogues, reward amounts or owner-dependent arithmetic.

## 6. Explicit unresolved items (not silently resolved)

- B2's complete tactical turn scheduler, exact ordering of all simultaneous events and animation/event boundaries.
- The exact technical strategy for a Dominant ally joining after battle start versus both combatants starting together.
- B4's owner-dependent Multi Exp rounding/remainder, level-100 reserve eligibility and ambiguous KO attribution.
- B5's approved scouting scope, reveal retention period, tactical weights, thresholds and profile calibration.
- B7/B8 final Sunset Arise roster, unresolved reference data, asset rights, missing icons and simulator support.
- P1.16 content inputs: encounter identities, trainer teams, species/areas, rewards, item/resource availability and map data. This matrix intentionally does not inspect or fabricate them.

## 7. Exit checks for documentary integration

- Every hand-off has one functional owner and one Authority enforcement point.
- No client, AI, animation or external event can directly mutate authoritative battle state.
- Invalid/stale commands do not partially consume resources or advance the battle.
- Each KO and terminal outcome has a single authoritative event identity and idempotent reward path.
- Form, item, capture and encounter restrictions remain source-owned and version-pinned.
- Every unresolved source/owner dependency remains explicit.
- Later practical conformance is separately authorized and executed in P5; this document is not evidence of a passing test.

**Status:** integration traceability added; BA-06 remains partial and P2.10 remains open. No code, test, POC, benchmark, simulator integration or practical validation was performed.


## 8. BA-06 gap register — integration coverage versus exit readiness (22 December 2026)

This register is a documentary audit of the current BA-GAME-01–14 mapping and the B1–B8 hand-offs above. It distinguishes an existing representative fixture from complete domain coverage. A mapped case does not imply that every rule, data row, concurrency boundary or runtime path is tested.

| Domain / case | Existing documentary coverage | Remaining gap that prevents an exit claim | Evidence / owner dependency | IA2 disposition |
|---|---|---|---|---|
| B1 — encounter formats / BA-GAME-01, 02, 14 | Admission snapshot and representative encounter restrictions; approved Prima level vectors. | Scenario-specific trainer/Dominant/roster data and all encounter-format combinations are not supplied in this matrix. | P1.16/P3 approved scenario and Pokédex data; B1 owner confirmation for any uncovered special case. | Keep data-dependent cases blocked; do not synthesize teams or locations. |
| B2 — battle lifecycle / BA-GAME-03, 05, 14 | Command legality, representative item/double interaction, KO chronology and terminal hand-off. | Full tactical scheduler, simultaneous action order, event/animation boundaries, entry effects and complete battle-end sequencing are not specified by the current source set. | B2 functional owner must publish/approve a total ordering or explicit partial-order rules and tie cases. | Do not invent scheduler order. A future fixture should be derived from the approved ordering, not from an engine default. |
| B3 — item effects / BA-GAME-04, 14 | Shared-effect families and the 42-item reference inventory crosswalk; representative action-consumption rules. | Five named HP magnitudes and four status-target variants lack dedicated assertions; item-to-effect data integrity and final Sunset Arise availability are not proven. | Approved final item catalogue, item IDs/effects/targets/consumption rules; any friendship side effects require the project decision. | Existing crosswalk is traceability only. Do not claim item-by-item executable coverage. |
| B4 — rewards / BA-GAME-06, 14 | Per-KO chronology and terminal idempotent commit; source-derived examples. | Multi Exp reserve rounding/remainder, level-100 eligibility and ambiguous KO attribution remain owner-dependent; conditional arithmetic cannot be promoted to a rule. | B4 owner decision and approved reward/party inputs. | Keep conditional fixtures explicitly conditional; no rounding policy selected. |
| B5 — opponent AI / BA-GAME-08, 13, 14 | Observation allowlist, legal-action pipeline, representative tactical categories, doubles and RNG tie-break isolation. | Numeric scoring, weights/thresholds, Run & Bun 1.07 fidelity, scouting/reveal-retention policy and benchmark evidence remain incomplete. | P1.11 owner decisions; source-backed rule mapping and approved roster/encounter data; later authorized benchmark. | Keep the two requested profiles separate and versioned; no coefficient, threshold or parity claim. |
| B6 — capture / BA-GAME-09, 10, 14 | Formula-level direct and battle capture vectors and separation of calculation paths. | Species/zone-specific inputs, resource integration, authoritative RNG/shake execution and full encounter eligibility coverage are not established by the formula fixtures. | Approved species/zone/encounter data and later P5 execution evidence. | Treat current coverage as formula-level documentary coverage only. |
| B7 — Mega / Primal / BA-GAME-11, 14 | Representative activation, stone mapping, Primal identity and data-gap inventory. | Final Sunset Arise roster, five unresolved talents, missing icons, asset rights and simulator compatibility remain open. | Owner-approved roster/data, rights evidence and technical runtime proof. | Keep reference catalogue counts separate from in-game availability; no missing values inferred. |
| B8 — forms / state / BA-GAME-12, 14 | Representative weather order, form persistence, stacking rejection and non-transfer rules. | Complete per-species/form compatibility catalogue and runtime state-transition support remain unproven. | Approved per-form data and simulator compatibility evidence. | Do not generalize representative fixtures to every form or species. |
| Protocol — CR-10 | Existing replay, idempotency, fencing, result-commit and cross-domain cases, plus §13 candidate gap crosswalk. | First-use concurrent claim, effect-before-inbox crash, consumer gap repair and differentiated retention are still owner-gated or operationally unresolved. | BA-PROT-01–04 / 05–08 owner decisions, physical transaction/broker/consumer evidence and retention schedule. | Candidate cases stay non-normative; no fixture execution claimed. |

### 8.1 Minimum evidence package before BA-06 can be considered complete

1. **Source closure:** every B1–B8 rule referenced by the Battle Authority has a current source, owner, version and explicit disposition (approved, conditional, excluded or unresolved).
2. **Data closure:** all scenario, roster, item, reward, species/form, asset and encounter inputs required by the accepted cases are supplied and version-pinned; no reference-only entry is treated as available game content.
3. **Case closure:** every accepted invariant maps to at least one non-duplicative CR-10 case with preconditions, action/fault point, expected state and evidence requirement. Conditional cases remain visibly conditional.
4. **Protocol closure:** owner decisions on command claim, consumer effect/inbox/cursor, ordered-stream recovery and retention are recorded; accepted wording is reconciled across the contract, recovery table, catalogue and fixture pack.
5. **Execution separation:** documentary cases and fixtures are not marked passed until the authorized validation team executes them against the selected simulator/services and publishes reproducible results. Concurrency, RNG restore, fencing, transaction, broker and runtime claims require the corresponding physical evidence.
6. **Change control:** refresh source blob SHAs and the cross-review after any source/owner decision changes; record which cases were added, changed, blocked or retired.

**Conclusion:** BA-GAME-01–14 provide a useful documentary map, not full B1–B8 closure. The principal remaining blockers are B2 scheduler semantics, B3 final item/data assertions, B4 owner-dependent arithmetic, B5 calibration and Run & Bun fidelity, B6 runtime/content evidence, B7/B8 data/assets/runtime, plus CR-10 protocol decisions and physical proof. BA-06 remains partial and P2.10 remains open. No code, tests, POC, benchmark, simulator integration or practical validation was performed by this addendum.


## 9. B2 scheduler audit — partial order, unresolved precedence and fixture gates (22 December 2026)

### 9.1 What the current sources actually establish

The current Battle Authority contract establishes an **authority/lifecycle order**, not a complete Pokémon battle turn scheduler. The following relations are explicit across the detailed contract §§5, 7, 11–12, the interservice contract §§4–6, and this matrix §§3–5:

| Relation | Established constraint | What it does not establish |
|---|---|---|
| Admission → observation | The admitted participant/rules/data snapshot is frozen before projections are produced. | Any turn/action priority. |
| Intent → validation → durable acceptance/order | Actor, phase/window, legality and freshness are checked; accepted order is recorded durably before acceptance is exposed. | Which legal battle action resolves first within a turn. |
| Accepted command → resolution | A queued/accepted command is resolved by the authoritative engine/adapter; stale or invalid intent cannot mutate battle state. | Priority brackets, speed order, tie resolution, or simultaneous-action semantics. |
| Resolution → authoritative record | State changes, RNG advancement and emitted events belong to the authoritative sequence. | The internal ordering of every simulator sub-event or animation callback. |
| KO chronology → B4 reward evaluation | Reward eligibility is evaluated against the relevant KO chronology; terminal reward commit is idempotent. | Unresolved B4 arithmetic, simultaneous-KO attribution or a complete event order not specified by B2/B4. |
| Terminal outcome → durable result/reward commit → stable return | One terminal outcome and one durable reward path are required before stable return. | The exact precedence of a terminal trigger against every concurrently pending command/event. |

### 9.2 Explicitly unresolved scheduler dimensions

The sources and prior cross-review leave the following dimensions open. These are separate questions; they must not be collapsed into a guessed global sort key:

1. **Action class precedence:** move, switch, item, capture, escape, transformation and other commands — only source-defined ordering may be asserted.
2. **Within-class order:** priority brackets, effective speed, speed ties, tie RNG and any format-specific exception.
3. **Simultaneous choices:** collection/lock of each actor's choice, visibility of the opponent's pending choice, and the point at which both choices become resolvable.
4. **Doubles scheduling:** per-actor action windows, partner independence, replacement/forced-switch windows and joint resolution boundaries.
5. **Switch and entry chain:** switch execution, outgoing effects, incoming placement, hazards/abilities/form effects and nested reactions. The exact chain must come from the B2/mechanics source.
6. **Mid-resolution reactions:** KO, recoil, status, weather, form, ability/item reactions, multi-hit and chained effects; event identity and ordering for each applicable mechanic.
7. **Terminal races:** last action versus capture/escape/defeat, simultaneous terminal triggers, pending commands and result publication.
8. **Presentation isolation:** animations and UI callbacks must consume authoritative events; they cannot insert, reorder or repeat gameplay mutations.

### 9.3 Candidate fixture plan — no invented expected order

The following are **coverage requests**, not normative fixtures. The expected outcome field intentionally points back to the future approved B2 rule instead of asserting an order that the current source does not define.

| Candidate ID | Scenario / fault boundary | Required assertion once B2 is approved | Gate |
|---|---|---|---|
| `BA-FX-B2-SCHED-LOCKED-CHOICES-01` | Two actors submit choices in one declared simultaneous window; retry and delayed delivery are introduced. | Both choices are bound to the same declared window; hidden choice privacy is preserved; resolution order follows the approved B2 scheduler exactly once. | B2 decision on choice-lock boundary and simultaneous semantics. |
| `BA-FX-B2-SCHED-CLASS-PRECEDENCE-01` | Valid move, switch and item actions compete in one turn. | The engine applies the approved action-class precedence and consumes only resources/actions prescribed by B2/B3. | B2 precedence table plus B3 item interaction rules. |
| `BA-FX-B2-SCHED-SPEED-TIE-01` | Same-priority actions have equal effective speed; repeat under a controlled RNG state. | Tie behavior matches the approved source rule and consumes only the declared RNG draw(s). | B2 speed/tie rule and RNG draw contract. |
| `BA-FX-B2-SCHED-DOUBLE-ACTOR-WINDOW-01` | One actor uses an item while its partner submits a move; include a forced replacement branch. | Independent actor windows and replacement semantics match approved B2/B3 rules; no global turn-order assumption leaks in. | B2 doubles/replacement semantics; B3 item action semantics. |
| `BA-FX-B2-SCHED-SWITCH-ENTRY-CHAIN-01` | A switch causes entry effects and a form/weather/ability reaction. | Every event is emitted once in the exact B2/B8 source-defined order; persistent state remains attached to the correct Pokémon. | B2 entry chain plus B8 event-order references. |
| `BA-FX-B2-SCHED-KO-REACTION-CHRONOLOGY-01` | A resolution produces KO, recoil/status/ability reactions and a subsequent KO. | Each reaction and KO receives an authoritative sequence; B4 eligibility uses the approved per-KO chronology. | B2 reaction order and B4 owner-dependent KO attribution. |
| `BA-FX-B2-SCHED-TERMINAL-PENDING-COMMAND-01` | Terminal condition races with a delayed/retried command. | One terminal outcome wins under approved terminal precedence; late command cannot mutate the terminal state or duplicate rewards. | B2 terminal precedence plus Authority lifecycle decision. |
| `BA-FX-B2-SCHED-ANIMATION-REPLAY-ISOLATION-01` | Duplicate/reordered presentation callbacks follow one authoritative gameplay event. | Presentation may replay visually but cannot repeat state mutation, RNG, item consumption or event publication. | Existing Authority one-mutation invariant; runtime proof later. |

### 9.4 Required B2 owner decision artifact

Before these candidates can become normative, the B2 owner should provide one versioned scheduler artifact with, at minimum:

- the supported action classes and legal windows per battle format;
- the precedence relation between action classes (a partial order is acceptable where total order is not required);
- the per-actor/per-side choice-lock and simultaneous-resolution boundary;
- priority/speed/tie rules and exact RNG consumption points;
- switch, forced replacement, entry-effect and nested-reaction order;
- doubles and multi-actor semantics;
- KO/reaction chronology and terminal-condition precedence;
- a statement of any deliberately unspecified or simulator-owned behavior, with an explicit compatibility test requirement.

The artifact must cite the functional B2/mechanics source for every rule. If a rule is not present or approved, it remains an owner question; IA2 must not fill it with a conventional Pokémon simulator assumption.

**Conclusion:** the current contract defines a reliable authority lifecycle and several cross-domain invariants, but not a complete tactical scheduler. This audit makes the missing precedence dimensions and the future evidence requests explicit without selecting an action order, priority value, speed rule or RNG behavior. B2 remains open; BA-06 and P2.10 remain partial. No executable fixture, simulator test, code, POC or runtime validation was performed.


## 10. B3 item-effect audit — catalogue integrity, assertions and owner gates (22 December 2026)

### 10.1 Source and inventory status

The current functional source is `docs/battle/GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md`, blob `c48e1d7e97348afeae7d41b91fe0f948b6f6d727`. It is explicitly a Gen V Black 2/White 2 reference with Sunset Arise exceptions where approved; it is not an engine implementation. §§1–10 define the functional rules, §11.1 enumerates the reference battle-bag inventory, and §11.2 (where present in later revisions) must not be assumed without refreshing the source SHA.

The reference inventory is grouped by effect, not a final game-content list:

| Family | Source-defined reference behavior | Current integration/fixture evidence | Remaining proof/data |
|---|---|---|---|
| HP restoration | Potion +20; Super Potion +50; Hyper Potion +200; Max Potion full missing HP; Fresh Water +50; Soda Pop +60; Lemonade +80; Moomoo Milk +100; EnergyPowder +50; Energy Root +200; Berry Juice +20; Sweet Heart +20; RageCandyBar +20; Full Restore full HP plus status cure. HP is capped at max. | One +50 case and one +80 overheal-cap case. | No item-by-item assertions for the full list; final project availability and any custom values are not established. |
| PP restoration | Ether up to +10 to one move; Max Ether fills one move; Elixir up to +10 per move; Max Elixir fills all moves; never exceed each move's PP max. | One Ether full-restoration example and one all-at-cap no-effect example. | No per-item/per-move assertions, partial-restoration vector or multi-move assertion. |
| Revives | Revive restores half max HP; Max Revive and Revival Herb restore all max HP; Revival Herb has conditional friendship penalty. | Revive success and invalid-target cases. | No dedicated Max Revive/Revival Herb assertion; friendship system/penalty remains conditional. |
| Status remedies | Antidote→poison; Burn Heal→burn; Ice Heal→freeze; Awakening→sleep; Parlyz Heal→paralysis; Full Heal treats major status and confusion; bitter medicines/cakes and Casteliacone treat status plus confusion as listed. | One Antidote/poison example. | No dedicated assertion for each remedy, confusion inclusion/exclusion, or already-absent condition. |
| Battle-stage / team guard | Six X items raise their named stat by one stage; Dire Hit raises critical-hit ratio by one stage; Guard Spec. protects the team against stat drops for five turns. Stage caps apply; volatile-on-switch and team-duration behavior differ. | One Attack + and one team guard example. | No per-boost family, stage-cap no-effect, switch reset, duration boundary or critical-ratio assertion. |
| Escape items | Poké Doll, Fluffy Tail and Poké Toy guarantee escape from ordinary wild encounters in the Gen V reference; restrictions cannot be bypassed. | One allowed wild escape and one restricted encounter rejection. | No per-item assertion; encounter-specific exceptions remain B2/content-owned. |
| Poké Balls | Capture actions are delegated to B6; failed attempts still consume the Ball. | Cross-domain/ B6 fixtures, not B3 effect fixtures. | B6 remains source owner; do not duplicate capture formula here. |
| Exclusions | Sacred Ash is outside battle use; key/out-of-battle items and Wonder Launcher items are excluded. Held berries/automatic triggers are separate systems. | Sacred Ash exclusion example. | UI catalogue filtering and final inventory mapping are not runtime-proven. |

### 10.2 Numeric HP and status-target gap — precise interpretation

The earlier §8 gap label "five named HP magnitudes" is not a complete, unambiguous list of five unique numerical values in B3. The source actually contains the following named fixed restoration amounts: **+20, +50, +60, +80, +100, +200 PV** (with +50 and +200 each appearing on multiple items); in addition, Max Potion/Full Restore are missing-HP/full-restore operations rather than fixed magnitudes. Therefore the audit does not invent a five-value subset. The existing pack currently asserts only +50 and +80 capped at max; the remaining fixed magnitudes and item mappings need explicit item-level cases.

Likewise, the "four status-target variants" wording in §8 is not sufficiently defined as a canonical four-case list. B3 explicitly names five major status targets (poison, burn, freeze, sleep, paralysis), plus confusion as a separate volatile condition and combinations of major status plus confusion for selected broad remedies. The missing assertions are therefore tracked by **condition/item mapping**, not by an invented four-variant taxonomy.

### 10.3 Candidate documentary fixtures — not normative until source/data review

The following IDs are proposed to make the missing assertions traceable. They are not executable tests, do not assert unapproved game availability, and must be reconciled with the final item catalogue before acceptance.

| Candidate ID | Coverage target | Required input / expected invariant from B3 | Gate |
|---|---|---|---|
| `BA-FX-B3-HP-20-ITEM-MAP-01` | +20 family members | Assert each selected +20 item mapping separately; restore no more than missing HP. | Pin exact item IDs and final availability. |
| `BA-FX-B3-HP-50-ITEM-MAP-01` | +50 family members | Distinguish Potion-family/reference mapping from Fresh Water/EnergyPowder; apply cap. | Item catalogue and friendship policy. |
| `BA-FX-B3-HP-60-01` | Soda Pop | +60 reference effect, capped at max HP. | Confirm item retained and exact identifier. |
| `BA-FX-B3-HP-80-01` | Lemonade | +80 reference effect, capped at max HP. | Existing representative fixture is not a full item-by-item proof. |
| `BA-FX-B3-HP-100-01` | Moomoo Milk | +100 reference effect, capped at max HP. | Confirm item retained and exact identifier. |
| `BA-FX-B3-HP-200-ITEM-MAP-01` | Hyper Potion / Energy Root | Assert +200 mapping separately for each retained item; cap at max HP. | Friendship penalty for bitter medicine remains conditional. |
| `BA-FX-B3-HP-FULL-RESTORE-01` | Max Potion / Full Restore | Fill missing HP; Full Restore additionally removes only B3-listed conditions. | Pin target state and exact item. |
| `BA-FX-B3-REVIVE-FULL-01` | Max Revive / Revival Herb | Only a KO target is eligible; restore to full HP. | Friendship side effect conditional for Revival Herb. |
| `BA-FX-B3-STATUS-MAJOR-MAP-01` | Five major statuses | Verify each targeted remedy against poison, burn, paralysis, freeze and sleep; wrong/absent status has no effect. | Confirm per-item catalogue and simulator status representation. |
| `BA-FX-B3-STATUS-CONFUSION-MAP-01` | Confusion | Verify Full Heal, Full Restore, Heal Powder, Lava Cookie, Old Gateau and Casteliacone clear confusion; targeted single-status remedies do not gain an unstated confusion effect. | Confirm exact Gen V adapter behavior and selected items. |
| `BA-FX-B3-STATUS-COMBINED-01` | Major status + confusion | Test combined state only for broad remedies explicitly listed by B3; preserve unrelated volatile effects. | Source-defined item mapping; no blanket volatile cleanse. |
| `BA-FX-B3-PP-PARTIAL-AND-MULTI-01` | Ether/Elixir variants | Check +10 ceilings, partial restoration, each move's independent PP cap and all-move targeting. | Confirm exact item IDs and PP fixture values. |
| `BA-FX-B3-BOOST-STAGE-CAP-01` | Six X items and Dire Hit | One-stage effect below cap; no-effect boundary at cap follows B3 no-consumption rule. | Confirm engine's stage/critical-stage adapter. |
| `BA-FX-B3-BOOST-SWITCH-RESET-01` | Pokémon-attached temporary boosts | Validate documented reset on switch; do not reset team guard as if it were Pokémon-attached. | B2 scheduler/engine event ordering. |
| `BA-FX-B3-GUARD-DURATION-BOUNDARY-01` | Guard Spec. | Team-wide stat-drop protection for the source-defined five-turn duration. | B2 turn-boundary semantics and simulator proof. |
| `BA-FX-B3-ESCAPE-ITEM-MAP-01` | Three escape items | Each retained item succeeds only in an eligible wild encounter; blocked encounters preserve stock/action. | B2 encounter restrictions and final content list. |
| `BA-FX-B3-DOUBLE-ACTOR-ACTION-ISOLATION-01` | Item use in doubles | Valid item action replaces only the acting active Pokémon's action; partner action remains independently eligible. | B2 approved scheduler; no resolution precedence inferred. |
| `BA-FX-B3-QUANTITY-CONSUME-RETRY-01` | Stock and one-time consumption | Valid effective use consumes one unit once; invalid/no-effect use consumes none; retry/replay must not double-apply. | Inventory transaction/idempotency contract and owner-approved item operation identity. |
| `BA-FX-B3-DOMINANT-HEALING-BLOCK-01` | Dominant restrictions | Healing attempt against Dominant is rejected with no item/action consumption; do not generalize to allies. | B1/B3 source and encounter target identity. |

### 10.4 Rule/data/engine/owner separation

**Already specified by B3:** bag categories and combat-only eligibility; target may be any team Pokémon if compatible; valid effective use consumes actor action and item; invalid/no-effect use consumes neither; item effect precedes attacks at the B3 rule level; double item use replaces only that actor's action; HP/PP caps; revive eligibility; named status mapping and confusion exceptions; stage boosts/team guard; wild escape restrictions; Dominants cannot be healed; Poké Balls belong to B6.

**Data still missing:** final Sunset Arise item IDs/catalogue and availability; which reference items are actually retained; exact bag stock values and acquisition/economy data; any customized effect values; whether the friendship system is retained and therefore whether bitter-item penalties apply; encounter-specific restrictions where content config is required.

**Engine/runtime still unproven:** exact item-to-simulator identifier mapping; atomic inventory decrement with battle-state mutation; persistence/replay and no-double-consumption; simulator implementation of PP, status, confusion, stages, switch cleanup and team-duration boundaries; UI filtering; multi-target behavior where no B3 rule defines it. No runtime behavior is claimed.

**Owner decisions / source gates:** approve final item catalogue and stable IDs; decide friendship-system adoption/penalties; decide any custom values or exceptions; supply item availability/quantity/pricing through content/economy; confirm simulator support and B2 action-window ordering. IA2 does not select any of these.

**Conclusion:** B3's reference rules are sufficiently explicit to expand documentary assertions, but the current fixtures are representative rather than exhaustive. BA-06 remains partial and P2.10 remains open. No code, executable fixture, test, POC, benchmark, simulator integration or practical validation was performed by this audit.


## 11. B4 reward and progression audit — EXP arithmetic, Multi Exp, EV and KO attribution (22 December 2026)

### 11.1 Source pin and existing coverage

Functional source: `docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md`, blob `cbf189e05fca095cbce7ca4c7dbe570b1b4f7e8c`. The fixture pack source manifest pins the same B4 blob. B4 explicitly adopts a Gen V / Black 2–White 2 reference for Pokémon EXP, while Sunset Arise's custom Multi Exp distribution and reward rules take precedence. This is a documentary source, not an executable specification.

Existing CR-10 mapping already covers:
- **BA-GAME-05:** participation chronology, switched-out participant, fainted participant, all-six participation, late entry and switched-out KO author.
- **BA-GAME-06:** the explicit 1,000 EXP / 600 EXP envelope examples with five or two reserves.
- **BA-GAME-07:** the 4,339 EXP / 2,603 envelope example, floor/remainder vectors, Multi Exp off/on reference, and sequential KO/level-up case.
- Fixture pack B4 cases include the source-derived Zekrom level-62 / beneficiary level-55 vector (4,339 EXP), Gen V participant divisions, trainer bonus, Lucky Egg, traded Pokémon, language-traded Pokémon, and conditional Multi Exp variants.

This is useful representative coverage, but it does not establish owner approval of every proposed arithmetic/admissibility rule or prove engine conformance.

### 11.2 Rule ledger: established principles versus conditional interpretations

| Topic | What B4 says | Status / gap |
|---|---|---|
| Attribution cadence | EXP is awarded per opposing KO, not only at battle end; multiple KOs from one action are processed successively; a level gained on one KO affects the next KO calculation. | Source rule. Exact simulator event integration remains unproven. |
| Participant eligibility | A participant need only have entered the field; it need not deal damage or land the final hit. A switched-out participant remains eligible. A Pokémon fainted at the relevant KO receives no EXP for that KO. | Source rule; the precise frozen roster/party snapshot and simultaneous faint boundary require owner/source reconciliation. |
| Multi Exp off | Only eligible participants receive EXP, using the Gen V participant-sharing calculation. No reserve envelope. | Source rule. |
| Multi Exp on | Each eligible participant receives 100% of its individual normal EXP; never-participating team members share one additional 60% envelope based on the KO-author's awarded EXP; reserves receive no EVs. | 60% single-envelope and participant/reserve distinction are source principles. |
| Reserve arithmetic | `floor(0.60 × X)`, then `floor(E / n)`, with `E mod n` discarded. | Explicit proposal only; owner must approve/revise both floors and remainder policy. |
| Multi Exp individual divisor | `s = 1` per participant, with no parallel Gen V Exp. Share distribution. | Explicit interpretation proposal; owner approval required. |
| Reserve eligibility | Current team only; never-entered Pokémon; level-100 Pokémon excluded from admissible count; no retroactive EXP for late entrants. | Some are clarified proposals in B4 §2.2.1, not all are established principles; owner gate remains. |
| KO author / reserve base | Reserve envelope is based on the participant who delivered the KO and that participant's final EXP after personal multipliers and B2W2 cap. | Ordinary identified-author case is documented; residual/environmental/self-KO and simultaneous KO cases remain owner-gated. |
| EXP formula | Gen V scaled formula, trainer bonus, provenance, Lucky Egg and EXP-power factors where those systems are present; 100,000 EXP cap per KO. | Reference formula documented; exact per-stage integer/precision parity must be proved against the chosen implementation. |
| EV | Participants receive species EV yields even if later switched out; never-participants receive none; level 100 can still receive EV; per-stat 252 and total 510 caps. | Source rules; complete yield/held-item/Pokérus content data and engine proof remain separate. |
| Trainer progression / other rewards | Protagonist EXP and trainer level are separate from Pokémon EXP; battle money and other reward categories are governed by B2/B4 and content. | Must not conflate protagonist EXP, Pokémon EXP, EV, currency or item grants into one EXP fixture. Exact content amounts and grant integration remain separate dependencies. |

### 11.3 Arithmetic cross-check and boundary interpretation

The B4 examples are internally consistent for the reserve proposal:
- `X=1,000`: `E=floor(600)=600`; for `n=5`, share 120 and remainder 0; for `n=2`, share 300 and remainder 0.
- `X=1,003`: `E=floor(601.8)=601`; for `n=4`, share 150 and remainder 1.
- `X=4,339`: `E=floor(2,603.4)=2,603`; for `n=2,3,4,5`, proposed shares are respectively 1,301 / 867 / 650 / 520, with remainders 1 / 2 / 3 / 3.
- `n=0` means no reserve distribution; it does not authorize division by zero or redistribution to participants.
- `X=0` yields a zero envelope under the proposal.

The Gen V reference vector in B4 §2.5 is also arithmetically recorded as 4,339 EXP for the Zekrom level-62 / beneficiary level-55 one-participant case. The three-participant reference case is 1,446 each. These are source vectors, not evidence that an engine's floating-point/integer pipeline matches Gen V at all boundaries.

Important distinction: the reserve envelope uses the KO-author's final awarded EXP as its base, not the raw species base yield, not the total party EXP, and not 60% per reserve. Personal multipliers are not reapplied to each reserve share under the current proposal. That ordering is owner-gated together with the proposed reserve formula.

### 11.4 Non-normative fixture candidates for remaining gaps

These identifiers are candidates for future CR-10/BA-GAME expansion. Existing IDs remain authoritative for their current coverage; these candidates are not yet normative and no fixture has been executed.

| Candidate ID | Target | Assertion / required evidence | Gate |
|---|---|---|---|
| `BA-FX-B4-EXP-GENV-ROUNDING-BOUNDARIES-01` | Gen V intermediate precision and rounding | Exercise values immediately below/at/above integer and half boundaries for the documented formula, including square-root precision, integer divisions and multiplier rounding. | Pin an independently verified Gen V oracle/source vectors; simulator adapter proof. |
| `BA-FX-B4-EXP-TRAINER-MULTIPLIER-ORDER-01` | Trainer bonus order | Verify the 1.5 trainer factor at the exact documented formula stage, separately from provenance and Lucky Egg. | Confirm formula order and exact rounding at each stage; no inferred regrouping. |
| `BA-FX-B4-EXP-PERSONAL-MULTIPLIER-COMPOSITION-01` | Provenance / Lucky Egg / EXP power | Test each multiplier alone and permitted combinations, including the language-trade replacement of the ordinary trade factor. | Confirm which systems/items/powers exist in Sunset Arise content. |
| `BA-FX-B4-EXP-PER-KO-CAP-100000-01` | Per-KO cap | Confirm final individual EXP never exceeds 100,000 after applicable multipliers and that the reserve base uses the documented capped award. | Exact cap stage and arithmetic oracle. |
| `BA-FX-B4-RESERVE-LEVEL100-ELIGIBILITY-01` | Level-100 reserve | Compare reserve count and distribution when one or more never-participating members are level 100. | Owner decision: exclude from n or count then award zero. |
| `BA-FX-B4-RESERVE-REMAINDER-POLICY-01` | Non-divisible envelope | For `E mod n != 0`, assert the owner's selected policy; current floor/discard proposal must not be treated as approved. | Owner approval of floor and remainder handling. |
| `BA-FX-B4-MULTIEXP-ON-S1-01` | Individual participant divisor | Compare each participant's individual EXP with `s=1`; assert no simultaneous Gen V Exp. Share split if owner confirms replacement. | Owner approval; existing case remains conditional. |
| `BA-FX-B4-RESERVE-MULTI-KO-STATE-01` | Participation snapshot per KO | Sequence KOs with a new entrant, switched-out participant, fainted member and reserve pool; verify only source-approved chronology applies to each KO. | B2 event order and owner approval of late-entry/faint timing. |
| `BA-FX-B4-RESERVE-KO-AUTHOR-RESIDUAL-01` | Residual/environment/self-KO | Resolve a KO without a direct identifiable participant author; assert only after an owner-defined reserve-base rule exists. | Owner decision; currently unresolved. |
| `BA-FX-B4-RESERVE-AUTHOR-SIMULTANEOUS-FAINT-01` | KO author faints simultaneously | Resolve the KO and author faint boundary; avoid inventing an EXP base or reserve envelope. | Owner decision plus B2 event chronology. |
| `BA-FX-B4-EXP-LEVEL-UP-CHAIN-01` | Sequential KOs and level-up | A level gained on KO-A changes beneficiary level input for KO-B; verify KO order and recalculation. | Source-derived expected vector for a pinned species/level scenario; current fixture remains representative. |
| `BA-FX-B4-EV-PARTICIPATION-LEVEL100-01` | EV independent of EXP eligibility | Verify level-100 participant can gain EV, while never-participants gain none; apply 252/stat and 510/total caps independently. | Approved species yield, held-item/Pokérus content and exact cap vectors. |
| `BA-FX-B4-EV-OVERFLOW-NO-REDISTRIBUTION-01` | EV cap overflow | Confirm excess is truncated at each cap and not transferred to another stat. | Exact yield vector and engine proof. |
| `BA-FX-B4-REWARD-DOMAIN-SEPARATION-01` | Reward domain isolation | Verify Pokémon EXP, EV, trainer EXP/level, currency and item/resource grants remain distinct fields/operations and are not double-applied on result retry. | B2 reward catalogue, P2 reward ownership/idempotency and content amounts. |

### 11.5 Exit gates and IA2 disposition

**Documented sufficiently for traceability:** per-KO cadence; participant versus reserve concept; switched-out participation; no EXP for a fainted participant on that KO; one 60% reserve envelope; no reserve EV; Gen V formula/reference vectors; trainer/provenance/Lucky Egg factors; per-KO 100,000 cap; EV participation and caps.

**Owner decisions still required:** reserve floor and remainder; `s=1` while Multi Exp is active; level-100 reserve eligibility; residual/environment/self-KO attribution; simultaneous KO/author faint; exact interpretation of participation snapshots at edge boundaries.

**Data/content still required:** final species base EXP and EV yields; level/party scenario inputs; adoption of provenance, Lucky Egg, EXP powers, Pokérus and held power items; protagonist reward amounts, currency and item grant tables.

**Runtime/implementation still unproven:** Gen V intermediate precision/rounding parity; formula order; per-KO cap placement; KO chronology integration; atomic/idempotent application of EXP/EV/currency/items; level-up side effects and result retry; no simulator or persistence execution has been performed by IA2.

**Conclusion:** B4 is more complete arithmetically than a simple placeholder, but its reserve policy still contains explicit owner proposals. BA-GAME-05–07 are representative documentary coverage, not exhaustive conformance. BA-06 remains partial and P2.10 remains open. No code, executable test, POC, benchmark, simulator integration or practical validation was performed.


## 12. B5 adversary AI audit — Run & Bun 1.07, calculation trace and profile separation (22 December 2026)

### 12.1 Source baseline and scope

B5 source pinned for this audit: `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md`, blob `9a4405f87b0b355f175fcf847d5c68b57ac16870`. Supporting P2 documents reviewed: tactical decision matrix, Run & Bun comparative calibration, fixture crosswalk, information-access matrix, scoring/calculation trace and the P1.11 owner decision brief.

The Run & Bun guide is explicitly non-exhaustive and may contain errors or omissions. It is documentary evidence of published behavior, not source code, runtime observation or a benchmark. Its documented knowledge of the player's complete team is not transferable to Sunset Arise by default. Sunset Arise remains Gen 9 and must only reproduce branches whose move, ability, item, form and battle conditions actually exist in its approved content.

### 12.2 Reconstructed decision pipeline and score arithmetic

The source documents a layered evaluator, not one universal weight:
1. construct legal/usable action candidates and remove inapplicable actions;
2. calculate damage rolls for ordinary offensive candidates and evaluate each move-target pair in doubles;
3. identify the maximum-damage move(s);
4. apply the reported best-damage branch (+6 at about 80% / +8 at about 20%);
5. evaluate KO separately and add the reported KO layer (+3 for a slower KO; +6 for a faster KO, including the guide's priority exception);
6. apply eligible move-, ability-, item-, target- and format-specific modifiers/penalties;
7. select a maximum-scoring candidate; documented action-score ties are randomized.

The resulting generic arithmetic is:
| Case | Layer composition reported | Total |
|---|---:|---:|
| Best damage, no KO | +6 / +8 | +6 / +8 |
| Slower KO | (+6 / +8) + 3 | +9 / +11 |
| Faster KO | (+6 / +8) + 6 | +12 / +14 |
| Eligible KO-triggered ability | prior total +1 | conditional |

These totals must not be re-added as if the KO component were still separate. The guide also reports special branches that bypass the ordinary damage roll or add their own score, and probabilistic non-offensive branches. A faithful documentary trace must therefore retain branch identity, conditions, probability, order and additive-versus-total semantics; replacing these with expected-value averages would erase behavior the guide describes.

The recovery routine is a distinct decision sub-algorithm, not merely a heal score: the published guide reports poison-toxic rejection, projected damage-versus-heal checks, speed-dependent HP bands and probabilistic outcomes, followed by separate action scoring. Exact boundary inclusivity, rounding, RNG independence/reuse and some evaluation order are not established by the guide and must remain explicitly unknown.

### 12.3 Three distinct decision mechanisms

The comparative documents establish that these must not be collapsed:
- **Action scoring:** rank legal move/action-target candidates using layered tactical scores.
- **Post-KO replacement:** separate discrete switch-in ranking (documented range -1 to +5) with its own tie/order behavior.
- **Voluntary switch:** a separate pre-filter/eligibility policy followed by replacement evaluation; the guide reports thresholds/probabilities, but these are not approved Sunset Arise rules.

Doubles additionally require joint consideration of actor/target combinations and partner effects. The battle engine remains authoritative for legality, action order, damage and resolution; AI scoring cannot override it.

### 12.4 Two requested profiles — separation contract

| Dimension | Less difficult, Run & Bun-inspired | Run & Bun 1.07 faithful target |
|---|---|---|
| Shared foundation | Same legal-candidate pipeline, information boundary and battle authority. | Same legal-candidate pipeline, information boundary and battle authority. |
| Tactical breadth | A deliberately reduced set of documented decision families; exact subset is a P1 choice. | All documented and applicable branches that can be supported by Sunset Arise's approved Gen 9 content. |
| Scoring | Simplified scoring policy; no numerical weights selected by IA2. | Reproduce published score layers, conditions and probabilities where evidence is sufficient; no unsupported branch is guessed. |
| Post-KO / voluntary switch | May be simplified only by explicit P1 decision. | Separate Run & Bun-style routines, if approved and applicable; not merged into action score. |
| Information | Visible/revealed/explicitly authorized data only. | Same default privacy boundary; full-team knowledge requires explicit owner-approved scouting authorization and scoped fields. |
| Fidelity claim | “Inspired” only; not a runtime clone. | “Faithful to the published 1.07 documentation for supported branches” until runtime evidence exists; never claim exact runtime equivalence from the guide alone. |

The existing P1.11 brief's nine B5 decisions remain open: inspired-profile definition; fidelity scope; offensive values; non-offensive values; Post-KO routine; species bonuses; voluntary switch policy; doubles switch policy; tie-breaking/reproducibility. P1-11-A/B (team knowledge and scouting scope) remain separate owner gates. IA2 does not choose weights, thresholds, probabilities, species bonuses, branch subsets or scouting policy.

### 12.5 Information boundary and privacy audit

The current allow-list design is coherent with the intended two-profile split:
- own encounter data and currently visible/revealed battle state may be used;
- player moves, abilities and held items may be remembered only after actual reveal;
- exact hidden stats, EV/IV/nature, unseen bench, bag inventory, unrevealed moves/abilities/items, unresolved player commands, RNG seed and future events remain unavailable by default;
- historical revealed facts may be reused only when present in an authorized event history; retention duration and scope are not yet decided;
- scouting requires encounter-scoped authorization with field list, provenance, activation time, validity and target profile.

**Audit finding:** the more faithful profile cannot silently inherit Run & Bun's omniscience. Fidelity is subordinate to Sunset Arise's approved information policy and game rules. A profile that uses only authorized information must be described as adapted where the external guide assumes hidden information.

### 12.6 Coverage gaps and candidate conformance cases

The reviewed crosswalk and fixture pack already identify representative B5 coverage, but do not yet provide an executable or complete branch-by-branch oracle. The following candidate families should remain non-normative until P1 approves their expected behavior and the source/content gates are met:

| Candidate family | Minimum assertion | Blocking evidence / decision |
|---|---|---|
| Offensive layer composition | Distinguish best-damage +6/+8, slower/faster KO layers, eligible ability bonus and avoid double addition. | P1-11 scoring approval; exact RNG trace. |
| Multiple max-damage moves | All qualifying tied maximum-damage moves receive only the source-defined treatment. | Source wording and reproducible random branch. |
| Damage-roll / KO boundary | Preserve the selected damage roll, target HP, speed and priority conditions. | Gen 9 calculator/runtime adapter and source-derived vectors. |
| Special-move branches | Distinguish fixed score, total special score, additive modifier and exclusion from ordinary damage scoring. | Approved move/ability/form roster and source branch mapping. |
| Probabilistic status / support | Record branch probability and each condition without averaging away outcomes. | P1 branch subset and deterministic test RNG contract. |
| Recovery decision tree | Exercise toxic, projected heal, speed, HP boundaries and subsequent score separately. | Exact boundary interpretation, rounding and RNG sequence. |
| Post-KO replacement | Validate each legal reserve against the separate discrete score and tie behavior. | P1-11-DEC-05 and complete post-KO source/crosswalk. |
| Voluntary switch | Validate eligibility pre-filter independently from replacement ranking. | P1-11-DEC-07; thresholds/probabilities not approved. |
| Doubles joint action | Evaluate legal action-target pairs and partner interactions without reading hidden commands. | B2 scheduler and P1-11-DEC-08. |
| Revealed-information retention | Previously revealed move/ability/item remains usable only within approved history scope. | P1-11-A/B and retention policy. |
| Profile differential | Same input and information projection, distinct versioned profile parameters, explainable choice delta. | P1 definition of “inspired” and approved faithful scope. |
| Replay / tie reproducibility | Reproduce score components and selected tie branch without exposing seed to AI. | Authoritative RNG ownership and trace schema. |

Existing IDs and fixtures remain authoritative for their current assertions; this table does not silently promote candidate IDs or create normative expected results.

### 12.7 Exit assessment

**Documentary baseline present:** legal-action pipeline; broad tactical families; layered offensive scoring trace; representative special-move and non-offensive branches; separate recovery, Post-KO and voluntary-switch treatments; doubles action-target evaluation; conservative information allow-list; two-profile owner brief.

**Still owner-dependent:** all nine B5 profile/scoring/switch decisions and P1-11-A/B scouting decisions; exact inspired subset; faithful scope; branch applicability to final roster/content; tie policy.

**Still source-dependent:** ambiguities in the non-exhaustive guide, secondary-copy divergences, exact probability/RNG order, boundary inclusivity, rounding and any undocumented runtime branches.

**Still data/engine-dependent:** approved move/ability/item/form roster; Gen 9 damage calculator adapter; authoritative RNG and replay contract; B2 scheduler; reveal-event history and retention; executable fixtures and benchmark methodology.

**Disposition:** B5 is documentarily decomposed but not calibrated or validated. P2.10 remains engaged; BA-06 remains partial. No weights, thresholds or behaviors were approved by IA2. No code, test execution, POC, benchmark, simulator integration or runtime fidelity claim was made.

## 13. B5 — audit arithmétique et reproductibilité des traces (22 décembre 2026)

Le document [trace de calcul B5 §§13.1–13.5](B5_RUN_AND_BUN_SCORING_CALCULATION_TRACE.md) ajoute des vecteurs offensifs/spéciaux et une taxonomie anti-double-addition : BASE, ADDITIVE, TOTAL_OVERRIDE, EXCLUSION et CONDITIONAL_UNKNOWN. Les additions publiées sont recalculées pour les couches +6/+8, K.-O. +3/+6, bonus conditionnel +1, Pursuit, Fell Stinger, Relic Song, Rollout et Future Sight. Il est explicitement démontré que l'espérance 6,4 d'une branche 80/20 n'est pas le score documenté et ne doit pas remplacer la distribution. Les frontières PV, vitesse, Post-KO et RNG restent non résolues. Vecteurs documentaires candidats, non exécutés ; aucune calibration ou approbation P1 n'en découle.