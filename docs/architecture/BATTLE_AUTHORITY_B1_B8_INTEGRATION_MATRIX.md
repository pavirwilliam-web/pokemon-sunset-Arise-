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
