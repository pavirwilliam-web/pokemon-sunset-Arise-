# Battle Authority Conformance Case Catalogue — CR-10

**Project:** Pokémon Sunset Arise  
**Owner:** P2 / ChatGPT  
**Date:** 21 December 2026  
**Status:** Documentary catalogue draft; not executable, not run, and not a practical-test authorization.  
**Contract:** [BATTLE_AUTHORITY_DETAILED_CONTRACT.md](BATTLE_AUTHORITY_DETAILED_CONTRACT.md)  
**Review remediation:** [BATTLE_AUTHORITY_REVIEW_REMEDIATION_LOG.md](BATTLE_AUTHORITY_REVIEW_REMEDIATION_LOG.md)  
**Versioned fixtures:** [BATTLE_AUTHORITY_FIXTURE_PACK_V1.md](BATTLE_AUTHORITY_FIXTURE_PACK_V1.md)

## 1. Purpose and rules

This catalogue turns the CR-10 families into traceable conformance cases. It is a documentation artifact for later implementation review and authorized P5 testing.

Rules:
- Each case has a stable ID, source rule, preconditions, action, expected outcome, and evidence requirement.
- Fixtures must be versioned and derived from the cited source documents. Do not invent species, moves, teams, story encounters, or regional data.
- A case marked **Owner data pending** cannot be considered fully instantiated until the owner supplies the missing input.
- A documentary expected result is not proof that an implementation passes.
- No test in this catalogue has been executed.

## 2. Core authority, recovery, and protocol cases

| Case ID | CR criterion | Source | Preconditions / fixture | Action / fault injection | Expected result | Documentary readiness |
|---|---|---|---|---|---|---|
| BA-CR01-01 | CR-01 / admission | `BA-FX-CR01-CROSS-PROFILE-01`; identity/profile contract; Battle Authority §§2–4. | Session A is bound to account/profile A; profile B belongs to another account. | Attempt admission using profile B. | Admission rejected; no snapshot or team data created/disclosed. | Synthetic protocol fixture documented; identity integration proof P5-only. |
| BA-CR01-02 | CR-01 / fencing | `BA-FX-CR01-FENCING-01`; Battle Authority §6.3. | `battle-fixture-001` current owner epoch 42; old owner holds epoch 41. | Old owner attempts state write, sequence advance, outbox publication and result commit. | All stale effects rejected at point of effect; epoch 42 remains sole writer. | Synthetic fixture documented; concurrency/fencing proof P5-only. |
| BA-CR02-01 | CR-02 / crash recovery | `BA-FX-CR02-RECOVERY-ACK-LOST-01`; Battle Authority §6. | Snapshot/journal prove `command-001` resolved at sequence 12 with RNG state `rng-state-12`. | Lose acknowledgement, restart owner and retry same command. | Restore exact sequence/RNG; return prior status; no second resolution or RNG draw. | Synthetic fixture documented; simulator serialization proof P5-only. |
| BA-CR03-01 | CR-03 / RNG restore | `BA-FX-CR03-RNG-RESTORE-01`; Battle Authority §7. | Snapshot pins opaque RNG version/state; journal identifies whether the command draw is durably committed. | Resolve command, lose acknowledgement, restore and retry. | Exact pinned RNG state is restored and command resolved once; if simulator cannot prove serialization/restore, do not resume as deterministic. | Synthetic protocol fixture documented; simulator-specific RNG proof P5-only. |
| BA-CR04-01 | CR-04 / idempotent command | `BA-FX-CR04-IDEMPOTENT-COMMAND-01`; Battle Authority §5. | `command-001` and symbolic digest-A already recorded. | Submit same ID/digest-A twice, then same ID/digest-B. | Exact retry returns existing status; conflicting digest rejected; no second mutation. | Synthetic fixture documented; implementation proof P5-only. |
| BA-CR04-02 | CR-04 / conflicting command ID | Battle Authority §5 | Registry already contains command_id X with hash H1. | Submit command_id X with a different canonical payload hash H2. | Reject as idempotency conflict; do not mutate battle state or RNG; record a security/consistency event. | Contract case defined; implementation proof P5-only. |
| BA-CR05-01 | CR-05 / stale or illegal action | `BA-FX-CR05-ILLEGAL-ACTION-01`; Battle Authority §§5, 8. | ACTIVE battle with closed decision window; separate fixture has a move/target illegal under the pinned ruleset. | Submit out-of-window and illegal move/target commands. | Both rejected with typed errors; no state, sequence, PP, inventory, RNG or reward mutation. | Synthetic protocol fixture documented; concrete move/target must be drawn from approved B1–B8 data. |
| BA-CR06-01 | CR-06 / duplicate result commit | `BA-FX-CR06-RESULT-COMMIT-01`; Battle Authority §12; persistence §15. | Sealed result-001 for battle-fixture-004, digest-A, target profile-A, no prior commit. | Submit concurrent identical commits, then same result ID with digest-B. | One durable reward application at most; exact retry returns existing commit; conflicting digest rejected. | Synthetic fixture documented; transaction/outbox proof P5-only. |
| BA-CR07-01 | CR-07 / pinned versions | `BA-FX-CR07-PINNED-VERSION-01`; Battle Authority §§4, 10. | Battle admitted with version-set-V1; version-set-V2 is newly deployed. | Attempt to resume the V1 battle after V2 deployment. | Resume only with compatible V1 components or explicit safe-abort; never mix versions silently. | Synthetic fixture documented; compatibility matrix and P5 proof remain required. |
| BA-CR08-01 | CR-08 / event replay | `BA-FX-CR08-OUTBOX-REPLAY-01`; Battle Authority §§6, 11. | Durable events event-001..003; consumer acknowledged event-001. | Lose event-002 acknowledgement, restart publisher and redeliver event-002/003 including duplicate. | Publisher resumes from durable cursor; consumer applies each stable event once and in order; snapshot remains authoritative. | Synthetic fixture documented; broker/storage implementation P5-only. |
| BA-CR09-01 | CR-09 / hidden information | `BA-FX-CR09-OBSERVATION-PROJECTION-01` and `BA-FX-B5-OBSERVATION-DEFAULT-01`; Battle Authority §9; B5 §§1.4, 8.2, 10. | Internal state contains public, hidden, RNG and internal metadata categories. | Generate participant and default AI projections. | Only allow-listed fields appear; hidden choices/team data, RNG seed/state and internal metadata are absent. | Synthetic protocol fixture and source-derived default AI boundary documented; field-level allow-list extraction remains. |
| BA-CR10-01 | CR-10 / owner handoff and fencing | `BA-FX-CR01-FENCING-01` + `BA-FX-CR08-OUTBOX-REPLAY-01`; Battle Authority §§6.3, 11, 14. | Old owner epoch 41 is stale; durable event-002 awaits acknowledgement. | Old owner attempts publication while recovery worker replays the persisted event under current epoch 42. | Old owner cannot publish; recovery may republish same event ID under current authority; consumer applies it once. | Synthetic protocol fixtures documented; P5 concurrency/recovery proof only. |
| BA-CR10-02 | CR-10 / expiration vs finalization | `BA-FX-CR10-EXPIRY-RESULT-RACE-01`; Battle Authority §3 and §12.1. | Battle state version 20; competing conditional transitions request EXPIRED and RESULT_PENDING. | Execute both transitions concurrently. | Exactly one transition wins; expiry winner prevents reward commit; RESULT_PENDING winner remains recoverable after lease expiry. | Synthetic fixture documented; concurrency proof P5-only. |
| BA-CR10-03 | CR-10 / participant sequence | `BA-FX-CR04-SEQUENCE-01`; Battle Authority §5. | Participant-A accepted sequence 5 with command-005. | Submit exact retry, sequence 5 with another ID, sequence 4, then two concurrent sequence-6 commands. | Exact retry returns prior result; conflicting and stale submissions rejected; only one concurrent progression to 6 accepted. | Synthetic protocol fixture documented; P5 concurrency proof only. |
| BA-CR02-02 | CR-02 / expiry wins finalization race | `BA-FX-CR02-EXPIRY-WINS-01`; Battle Authority §3. | ACTIVE battle version 20; no terminal result sealed. | EXPIRED transition commits before competing RESULT_PENDING seal. | Expiry remains terminal; stale seal fails version/state precondition; no reward commit. | Documentary race fixture; atomic transition proof P5-only. |
| BA-CR02-03 | CR-02 / result seal wins expiry race | `BA-FX-CR02-RESULT-WINS-01`; Battle Authority §§3, 12.1. | RESOLVING battle version 20 with valid terminal result ready. | RESULT_PENDING commits before lease expiry/EXPIRED request. | Sealed result remains recoverable; later lease expiry cannot replace it; same result may be committed idempotently. | Documentary race fixture; commit recovery proof P5-only. |
| BA-CR01-03 | CR-01 / stale owner at every effect boundary | `BA-FX-CR01-FENCING-SINKS-02`; Battle Authority §6.3. | Current owner epoch 42; stale worker remains active at epoch 41. | Attempt snapshot/state write, sequence advance, journal append, outbox insertion/publication and result commit. | Every effect boundary rejects epoch 41 atomically; no stale side effect escapes. | Documentary sink matrix; physical fencing proof P5-only. |
| BA-CR08-02 | CR-08 / publisher crash before send | `BA-FX-CR08-PUBLISH-CRASH-01`; Battle Authority §§6, 11. | State/event/outbox record durably committed; event not yet published. | Publisher crashes before send and restarts. | Same durable event ID/sequence is published; no state re-resolution or new event identity. | Documentary recovery fixture; outbox proof P5-only. |
| BA-CR08-03 | CR-08 / consumer acknowledgement lost | `BA-FX-CR08-CONSUMER-ACK-LOST-01`; Battle Authority §11. | Consumer durably applied event and advanced inbox/cursor; publisher lacks acknowledgement. | Publisher redelivers same event ID. | Consumer recognizes duplicate and does not repeat domain effect or sequence advancement. | Documentary idempotence fixture; inbox proof P5-only. |
| BA-CR04-03 | CR-04 / reconnect sequence recovery | `BA-FX-CR04-RECONNECT-SEQUENCE-02`; Battle Authority §5. | Participant last accepted sequence 5; command-005 status durable. | Reconnect, query operation/last sequence, retry exact command, then submit two concurrent sequence-6 commands. | Exact retry returns stored status; sequence is not reset; at most one distinct sequence-6 command is accepted. | Documentary reconnect fixture; concurrency proof P5-only. |
| BA-CR06-02 | CR-06 / commit retry after lease expiry | `BA-FX-CR06-COMMIT-LEASE-EXPIRED-02`; Battle Authority §§3, 12.1. | Valid RESULT_PENDING result_id R/digest D; execution lease expires before acknowledgement. | Recovery retries same result and target under current authorized context. | One commit at most; exact retry returns existing commit; changed digest/target rejected; lease expiry cannot erase sealed result. | Documentary recovery fixture; transaction/outbox proof P5-only. |

## 3. Game-rule conformance cases

| Case ID | Source | Preconditions / fixture | Action | Expected result | Documentary readiness |
|---|---|---|---|---|---|
| BA-GAME-01 | B1 — battle formats and encounter rules | `BA-FX-B1-SINGLE-DEFAULT-01`, `BA-FX-B1-DOUBLE-EXPLICIT-01`, `BA-FX-B1-PRIMA-3V3-SELECT-01`, plus Prima level fixtures `BA-FX-B1-PRIMA-097` through `BA-FX-B1-PRIMA-100`. | Admit single/double/Prima 3v3 encounters and check adaptive levels at N=97–100. | Single/double active slots match declared format; special 3v3 selects exactly three of six and no unselected replacements; Prima levels use `min(100,N+2)` for first five and `min(100,N+3)` for sixth. | Core format/level fixtures documented; concrete trainer rosters and scenario data remain P3. |
| BA-GAME-02 | B1 — Dominant restrictions | `BA-FX-B1-DOMINANT-RESTRICTIONS-01`, `BA-FX-B1-DOMINANT-THRESHOLD-01`, `BA-FX-B1-DOMINANT-ALLY-ENTRY-BLOCKED`. | Attempt capture, healing and major statuses on Dominant and ally; cross the 50% HP threshold more than once; inspect ally-entry mode. | Dominant capture/healing blocked and major statuses rejected; ally does not inherit status immunity; boost fires once at first threshold crossing; delayed ally entry is not asserted before technical choice. | Core restrictions source-derived; boost stat list is owner content; ally-entry mode remains a technical decision. |
| BA-GAME-03 | B2 — adventure battle flow | Existing lifecycle fixtures plus `BA-FX-B2-GRASS-TRIGGER-01`, `BA-FX-B2-VISIBLE-CONTACT-01`, `BA-FX-B2-TRAINER-DETECTION-01`, `BA-FX-B2-DOMINANT-INTERACTION-01`, `BA-FX-B2-CAPTURE-FAIL-CONSUME-01`, `BA-FX-B2-NO-BALL-ESCAPE-01`, `BA-FX-B2-CAPTURE-FORBIDDEN-01`, `BA-FX-B2-TIE-LOSE-01`, `BA-FX-B2-BOSS-GUARDIAN-RESTRICTIONS-01`, `BA-FX-B2-WILD-REMOVAL-AND-PERSISTENCE-01`. | Resolve encounter triggers, capture failure and restrictions, equality, special boss/guardian rules and return-to-exploration state. | Grass/visible/trainer/Dominant triggers follow their distinct B2 conditions; failed capture consumes a Ball; no-Ball does not force a KO; forbidden capture is rejected; equality is a player loss; boss/guardian level and status restrictions apply; persistent campaign state survives return. | B2 encounter and lifecycle boundaries now have broader source-derived fixtures in pack §§13 and 16. Tactical turn scheduler, exact event sequencing and storage serialization remain technical/implementation work. |
| BA-GAME-04 | B3 — bag item consumes action | Existing cases plus `BA-FX-B3-MAX-RESTORE-01`, `BA-FX-B3-FULL-RESTORE-01`, `BA-FX-B3-MAX-PP-ONE-MOVE-01`, `BA-FX-B3-ELIXIR-ALL-MOVES-01`, `BA-FX-B3-MAX-ELIXIR-01`, `BA-FX-B3-MAX-REVIVE-01`, `BA-FX-B3-HERB-REVIVE-01`, `BA-FX-B3-CONFUSION-REMEDY-01`, `BA-FX-B3-CRITICAL-BOOST-01`, `BA-FX-B3-ACCURACY-BOOST-01`, `BA-FX-B3-STAT-BOOST-CAP-NO-EFFECT-01`, `BA-FX-B3-BENCH-TARGET-01`, `BA-FX-B3-ITEM-BEFORE-ATTACKS-01`, `BA-FX-B3-ITEM-FAMILY-EXCLUSIONS-01`. | Exercise exact HP/PP/revive/status effects, critical/accuracy stages, no-effect caps, reserve targeting, action timing and exclusions. | Reference effects are capped correctly; valid item use consumes one item and the acting Pokémon's action; invalid/no-effect use consumes neither; double-battle actions remain per active Pokémon; excluded items are not offered. | Expanded source-derived B3 family/effect fixtures documented in pack §§13 and 16; final Sunset Arise item availability and any remaining individual catalogue rows remain separate. |
| BA-GAME-05 | B4 — participant EXP | `BA-FX-B4-PARTICIPANT-SWITCHED-01`, `BA-FX-B4-PARTICIPANT-FAINTED-01`, `BA-FX-B4-ALL-SIX-PARTICIPATED-01`, `BA-FX-B4-LATE-ENTRY-NO-RETROACTIVE-01`, `BA-FX-B4-SWITCHED-KO-AUTHOR-01`. | Award EXP per knockout and vary participation chronology/KO author. | Switched-out participants remain eligible; fainted participants receive none for that KO; late entrants receive no retroactive EXP; a switched-out KO author remains the reserve EXP reference if not fainted. | B4 source refreshed to current SHA; proposal-dependent late-entry/chronology cases remain conditional where indicated in the pack. |
| BA-GAME-06 | B4 — reserve Multi Exp envelope | `BA-FX-B4-RESERVE-1000-5` and `BA-FX-B4-RESERVE-1000-2`. | Distribute the source-example reserve envelope. | X=1,000 gives a single 600 EXP envelope; five reserves receive 120 each, or two reserves receive 300 each; no reserve EVs. | Explicit B4 examples captured as versioned fixtures; arithmetic is source-derived. |
| BA-GAME-07 | B4 — Multi Exp edge cases | `BA-FX-B4-RESERVE-4339-3`, `BA-FX-B4-FLOOR-1003-4`, `BA-FX-B4-FLOOR-4339-2`, `BA-FX-B4-FLOOR-4339-5`, `BA-FX-B4-MULTIEXP-OFF-GENV-01`, `BA-FX-B4-MULTIEXP-ON-S1-01`, `BA-FX-B4-SEQUENTIAL-KO-LEVEL-UP-01`. | Apply source example, Multi Exp off/on calculations and sequential KO boundary. | Explicit example yields a 2,603 EXP envelope and 867 per reserve for n=3; Multi Exp-off Gen V vector yields 1,446 per each of three participants; Multi Exp-on `s=1` and sequential-level-up outputs remain conditional proposals pending owner approval. | Current B4 source SHA pinned; conditional arithmetic/chronology proposals are not normative until approved. |
| BA-GAME-08 | B5 — opponent AI information boundary | `BA-FX-B5-OBSERVATION-DEFAULT-01`; `BA-FX-B5-OBSERVATION-ADVANCED-SCOUTING-BLOCKED`; `BA-FX-B5-OWN-ENCOUNTER-DATA-01`; `BA-FX-B5-ACTIVE-POKEMON-REVEALED-01`; `BA-FX-B5-MOVE-REVEAL-ONLY-01`; `BA-FX-B5-ABILITY-REVEAL-ONLY-01`; `BA-FX-B5-ITEM-REVEAL-ONLY-01`; `BA-FX-B5-HIDDEN-STATS-PRIVATE-01`; `BA-FX-B5-UNSEEN-BENCH-HIDDEN-01`; `BA-FX-B5-UNRESOLVED-COMMAND-HIDDEN-01`; `BA-FX-B5-RNG-FUTURE-ISOLATION-01`; `BA-FX-B5-SCOUTING-UNAPPROVED-BLOCK-01`; `BA-FX-B5-DOUBLE-VISIBLE-STATE-01`; `BA-FX-B5-REVEAL-RETENTION-UNRESOLVED-01`. | Build observations from AI-owned encounter data, current visible/revealed battle state, hidden player data, unresolved commands/RNG and an unapproved scouting profile; include doubles and reveal retention. | AI may access its own declared encounter data and only current/revealed/explicitly authorized player information; hidden stats, unseen reserves, bag contents, unresolved commands, RNG seed/future draws and unapproved scouting are withheld. Reveal retention remains an explicit open detail. | Source-derived B5 boundary plus conservative architecture safeguards in pack §21 and [B5 access matrix](B5_AI_INFORMATION_ACCESS_MATRIX.md); owner decisions P1-11-A/B remain open; no tactical benchmark or tests. |
| BA-GAME-09 | B6 — direct overworld capture | `BA-FX-B6-DIRECT-01` through `BA-FX-B6-DIRECT-05`. | Calculate direct capture using generic B6 source examples and attempt capture without starting battle. | Expected probabilities 52.9%, 69.3%, 16.8%, 42.0%, 7.4%; HP/status are not inputs; Master Ball guarantee remains separate. | Formula vectors source-derived; species-specific and zone fixtures remain P3 data. |
| BA-GAME-10 | B6 — battle capture separation | `BA-FX-B6-BATTLE-A` through `BA-FX-B6-BATTLE-GUARANTEED` and `BA-FX-B6-DIRECT-01` through `BA-FX-B6-DIRECT-05`. | Compare the battle capture calculation with the direct-capture calculation. | Battle path uses Gen V 1/4096 intermediate precision, three shake checks and no critical capture; direct path uses `min(95,C×B×L×F)` and never reads HP/status. | Selected numeric fixtures source-derived; runtime RNG and resource integration remain P5-only. |
| BA-GAME-11 | B7 — Mega Evolution / Primal Reversion | Existing activation/Primal cases plus §17 fixtures and catalogue/data fixtures `BA-FX-B7-CATALOGUE-COUNTS-01`, `BA-FX-B7-TECHNICAL-FORM-COUNT-01`, `BA-FX-B7-MEOWSTIC-FEMALE-EXCLUDE-01`, `BA-FX-B7-ZA-TALENT-GAPS-01`, `BA-FX-B7-STARMIE-DATA-PROFILE-01`, `BA-FX-B7-HISTORIC-SHOWDOWN-CROSSCHECK-01`, `BA-FX-B7-STONE-COUNT-MAPPING-01`, `BA-FX-B7-XY-Z-STONE-SELECT-01`, `BA-FX-B7-SHARED-STONE-VARIANTS-01`, `BA-FX-B7-FLOETTE-ZYGARDE-STONE-GATE-01`, `BA-FX-B7-RAYQUAZA-NO-STONE-01`, `BA-FX-B7-PRIMAL-ORB-DATA-IDENTITY-01`, `BA-FX-B7-ROSTER-SEPARATION-01`, `BA-FX-B7-MEGA-ICON-GAP-01`. | Validate activation, Primal identity, official-vs-technical counts, exact stone mapping, known form-data exceptions, roster separation and asset-readiness reporting. | Preserve 93 official reference entries / 87 species / 97 technical rows as distinct metrics; exclude Meowstic-female as a separate official form; keep five talents unresolved; use Mega Starmie classic 100 + Huge Power; enforce exact X/Y/Z and shared-stone mappings; keep roster, missing icons, rights and runtime as separate gates. | Source-derived B7/catalogue fixtures in pack §§17 and 19; final roster, five talent resolutions, assets/rights and simulator support remain open. |
| BA-GAME-12 | B8 — form compatibility and transformation state | Existing Floette/Zygarde/X-Y/state fixtures plus `BA-FX-B8-PRIMAL-WEATHER-REPLACE-01`, `BA-FX-B8-WEATHER-ORDER-01`, `BA-FX-B8-ORDINARY-WEATHER-NO-OVERRIDE-01`, `BA-FX-B8-POST-MEGA-REACTION-ONCE-01`, `BA-FX-B8-STATE-LAYERS-PERSIST-01`, `BA-FX-B8-ORDINARY-FORM-ISOLATION-01`, `BA-FX-B8-FORM-STACK-REJECT-01`, `BA-FX-B8-RELAY-NO-FORM-TRANSFER-01`, `BA-FX-B8-TWO-TURN-STATE-PRESERVE-01`, `BA-FX-B8-MEGAZ-CLASSIC-01`. | Validate special-weather priority/order, event isolation, state-layer persistence, ordinary form changes, safe transformation compatibility, Baton Pass, two-turn moves and Mega Z boundaries. | Last eligible special-weather activation controls the special weather; ordinary weather cannot override it; only Mega emits post-Mega event; state layers persist; unsupported stacking is rejected; non-transferable forms stay with their Pokémon; Z-A gauge/duration rules are excluded. | Expanded source-derived B8 interaction fixtures in pack §§14 and 17; complete per-form catalogue and runtime simulator support remain open. |
| BA-GAME-13 | B5 — tactical decision pipeline and action evaluation | `BA-FX-B5-LEGAL-ACTION-FILTER-01`; `BA-FX-B5-KO-VS-DAMAGE-01`; `BA-FX-B5-ACCURACY-RISK-01`; `BA-FX-B5-STATUS-IMMUNITY-01`; `BA-FX-B5-SETUP-SURVIVAL-01`; `BA-FX-B5-HEAL-VS-ATTACK-01`; `BA-FX-B5-VOLUNTARY-SWITCH-COST-01`; `BA-FX-B5-SWITCH-LOOP-GUARD-01`; `BA-FX-B5-ITEM-STOCK-AND-ACTION-01`; `BA-FX-B5-DOUBLE-JOINT-OPTIMIZATION-01`; `BA-FX-B5-MEGA-OPTION-COMPARE-01`; `BA-FX-B5-WILD-PROFILE-SCOPE-01`; `BA-FX-B5-TIEBREAK-RNG-ISOLATION-01`; `BA-FX-B5-SCORE-NO-CHEAT-01`. | Filter illegal candidates before scoring; compare attack, status, setup, recovery, switches, items, doubles, Mega options, wild profiles and ties. | Evaluator ranks only legal actions using declared profile criteria; no fixed weights or thresholds are assumed; engine revalidates commands; doubles compare joint combinations; RNG tie-break remains authoritative; no hidden rule bonuses. | Source-derived B5 §§3–10 and companion [B5 tactical decision matrix](B5_AI_TACTICAL_DECISION_MATRIX.md); calibration and benchmarks remain open; no tests. |

## 4. Owner-dependent and unresolved inputs

The following are deliberately not fabricated:

- Concrete regional species, encounter locations, trainer teams, dialogue, quest triggers, and scenario-specific Dominant data: pending owner scenario/Pokédex files (P1.16/P3).
- Final Primas level behavior near level 100: resolved by owner-approved B1 §§5.1, 5.3 and 9; fixtures N=97–100 are in the fixture pack. No further owner arbitration is pending for this formula.
- Final rounding/remainder allocation for the Multi Exp reserve envelope: B4 states that the total must not exceed 60%; exact remainder policy remains to be defined.
- Exact AI tactical quality threshold and benchmark opponent set: later functional/QA work; this catalogue checks information boundaries and action legality only.
- Physical storage, broker, simulator, transport, and cryptographic provider: P4/P5 decisions, not assumed here.

## 5. Exit condition for BA-06

The B1 Prima level boundary and the explicit B4 reserve examples now have source-derived fixture IDs in `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md`. This is partial fixture completion only; the catalogue is not yet complete.

BA-06 can be marked documentary-complete only after:
1. every case above has a fixture ID and source version/hash;
2. cases that depend on P3 or owner arbitration are explicitly marked blocked rather than silently omitted;
3. each case maps to at least one CR requirement and one B1–B8 source section where applicable;
4. expected outcomes have been reviewed against the cited source;
5. a later implementation/test owner can reproduce the fixture without inventing missing data.

Even then, passing the documentary gate does not mean any test has run or any implementation is validated.


## 6. Source manifest for the initial catalogue

The following exact source versions were read when this catalogue was prepared. The SHA values identify the Git blobs used as documentary references; they are not proof of implementation behavior.

| Source | Repository path | Blob SHA |
|---|---|---|
| B1 — Formats and encounter rules | docs/battle/GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md | f9d3536d9bffff53faf430e62a279f0658bfb5d9 |
| B2 — Adventure battle flow/save state | docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md | e73608854120bb250fa1eb7d7e9fafe0c6858382 |
| B3 — Bag and battle item use | docs/battle/GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md | c48e1d7e97348afeae7d41b91fe0f948b6f6d727 |
| B4 — Rewards and progression | docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md | cbf189e05fca095cbce7ca4c7dbe570b1b4f7e8c |
| B5 — Opponent AI | docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md | 9a4405f87b0b355f175fcf847d5c68b57ac16870 |
| B6 — Pokémon capture | docs/battle/GEN9_ADVENTURE_POKEMON_CAPTURE_SYSTEM.md | d54dc07b8e8b6b903c548b763074b2e74676d287 |
| B7 — Mega Evolution | docs/battle/GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md | e7df55c3abb15b5d6c986fa44e86500538db9639 |
| B7 — Primal Reversion | docs/battle/PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md | bdee3e41fe5301b422c02ed749dba92ac9cef5dd |
| B8 — Form/transformation compatibility | docs/battle/FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md | d84530d52a5b47e14930fe326d447d34a4223eaa |

If any source blob changes, re-read the relevant case and update its fixture/source manifest before relying on it. Scenario and regional Pokédex inputs remain intentionally absent until supplied by the owner.


### Fixture pack V1.1 update

The catalogue's selected B2/B3/B6 cases now reference source-derived fixture IDs in `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` §§7.1–7.4. This is partial coverage only; it does not close BA-06. The fixture pack's B1/B4 entries remain in §§3–4.


### 7. Manifest refresh — V1.1

The initial catalogue manifest has been refreshed against the current default-branch source blobs on 21 December 2026. In particular, B2, B4, B5 and the Mega Evolution B7 source had changed since the initial catalogue snapshot. The table in §6 now records the current SHA values used for this V1.1 fixture set. The fixture pack V1.1 separately records the exact B1/B2/B3/B4/B6 source blobs used for its selected cases. If any source changes again, the affected fixture and case must be re-reviewed before reuse.


### Fixture pack V1.2 update

`BA-GAME-08` now references the source-derived default AI observation fixture in `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` §8. The optional advanced scouting profile remains explicitly blocked by the owner decision in B5 §8.2.


### Fixture pack V1.3 update

`BA-GAME-11` and `BA-GAME-12` now reference selected B7/B8 transformation fixtures in `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` §9. These cover only representative rules and do not certify the full compatibility catalogue, content availability, animation assets or runtime behavior.


### Fixture pack V1.4 update

The core CR-01/02/04/06/07/08/09/10 catalogue cases now reference synthetic protocol fixture IDs in `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` §10. These IDs and symbolic digest labels are documentary fixtures only, not executable tests or real credentials/hashes.


### Fixture pack V1.5 update

CR-03 (RNG restore) and CR-05 (server-side action validation) now reference synthetic protocol fixtures in `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` §11. Actual simulator RNG serialization and concrete ruleset legality remain unproven/uninstantiated and are not claimed as tests.


### Fixture pack V1.6 update

`BA-GAME-01` and `BA-GAME-02` now reference B1 format and Dominant fixtures in `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` §12. The exact Dominant boost stats and ally-entry mode remain explicit dependencies; no encounter rosters were invented.


### Fixture pack V1.7 update

`BA-GAME-03` and `BA-GAME-04` now reference the expanded B2 lifecycle/persistence and B3 item-family fixture IDs in `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` §13. The fixtures remain documentary and do not establish turn-scheduler or persistence implementation behavior.


### Fixture pack V1.8 update

`BA-GAME-12` now references B8 transformation-state and timing fixtures in `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` §14. This expands representative coverage but does not certify the complete form catalogue or simulator behavior.


### Fixture pack V1.9 update — B4/B5 source refresh

The B4 and B5 source SHA values in §6 were refreshed to the current repository blobs on 21 December 2026. `BA-GAME-05` and `BA-GAME-07` now reference the new B4 chronology and individual-knockout fixtures in pack §15. The B5 default observation fixture was rechecked against the updated §8.2; its expected default boundary is unchanged, while the scouting permission condition is now stated more explicitly.


### Fixture pack V1.10 update — B2/B3 expansion

`BA-GAME-03` now references B2 encounter-trigger, capture-failure/prohibition, equality, boss/guardian and return-persistence fixtures in pack §16. `BA-GAME-04` now references expanded B3 exact-effect, target, action-order and exclusion fixtures in §16. The source B2/B3 blob SHAs were rechecked and remain unchanged. Tactical turn scheduling, final project item availability and all practical behavior remain unvalidated.


### Fixture pack V1.11 update — B7/B8 interaction expansion

`BA-GAME-11` and `BA-GAME-12` now reference the additional B7/Primal/B8 interaction fixtures in pack §17. The B7 Mega, Primal and B8 source blobs were rechecked and match the existing source manifest. This is representative interaction coverage only; the full official per-form catalogue, Sunset Arise roster availability, asset rights and runtime compatibility remain open.


### Fixture pack V1.12 update — B4 chronology and EXP vectors

The five B4 fixture IDs previously referenced by `BA-GAME-05` and `BA-GAME-07` are now explicitly defined in pack §18: late entry, switched-out knockout author, Multi Exp disabled Gen V vector, conditional Multi Exp enabled `s=1` vector and sequential knockout/level-up chronology. The B4 source SHA was rechecked and remains unchanged. The `s=1`, late-entry and floor/remainder interpretations remain conditional where B4 marks them as proposals.


### Fixture pack V1.13 update — official Mega/stone catalogue traceability

`BA-GAME-11` now references pack §19 for the existing 93-entry/87-species official Mega reference catalogue, 97 technical form rows, 92 Mega Stone mappings, exact X/Y/Z selection, shared-stone variants, Rayquaza/Primal exceptions, known Z-A data gaps and asset-readiness gap. The catalogue and stone-catalogue SHA values are pinned in §19. The fixture set does not make all reference forms available in Sunset Arise.


### Fixture pack V1.15 update — B5 information access

`BA-GAME-08` now references pack §21 and `B5_AI_INFORMATION_ACCESS_MATRIX.md`. The 12 additional fixtures separate AI-owned encounter data, revealed player facts, hidden stats/reserves, unresolved commands, RNG, double-battle visible state and scouting without owner authorization. P1-11-A/B remain unresolved; this update does not enable scouting or certify tactical strength.


### Fixture pack V1.16 update — B5 tactical decision pipeline

`BA-GAME-13` references pack §22 and `B5_AI_TACTICAL_DECISION_MATRIX.md`. Fourteen fixtures cover candidate legality, attack trade-offs, status, setup, recovery, switching, item stock/action cost, joint doubles, Mega comparison, wild profiles, RNG tie-break and no-cheating invariants. Exact weights and thresholds remain unset; this is not a tactical benchmark or test report.


### Fixture pack V1.17 update — protocol race and replay hardening

The V1.17 pack adds explicit paired outcomes for BA-02 (EXPIRED wins versus RESULT_PENDING wins), a stale-owner sink matrix for BA-03, publisher crash-before-send and consumer apply-before-ack-loss cases for BA-04, reconnect sequence recovery for BA-05, and result-commit retry after execution-lease expiry for CR-06. New catalogue IDs are BA-CR02-02/03, BA-CR01-03, BA-CR08-02/03, BA-CR04-03 and BA-CR06-02. All are documentary fixtures; physical concurrency, fencing, storage, broker, inbox/outbox and transaction proofs remain P5-only.


## 7. BA-GAME-14 — B1–B8 cross-domain integration

**Companion:** `BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md`  
**Fixture pack:** `BATTLE_AUTHORITY_FIXTURE_PACK_V1.md` §24 (V1.18).

| Case | Fixture | Combined domains | Expected invariant |
|---|---|---|---|
| Admission snapshot | `BA-FX-XDOMAIN-ADMISSION-SNAPSHOT-01` | B1/B2/Authority | Approved adaptive values are calculated once from the admitted snapshot and are not silently recalculated mid-battle. |
| Dominant gates | `BA-FX-XDOMAIN-DOMINANT-GATES-01` | B1/B2/B3/B6 | Prohibited healing, capture and major-status paths are rejected without side effects. |
| Double item/action | `BA-FX-XDOMAIN-ITEM-ACTION-DOUBLE-01` | B2/B3/Authority | Valid item use consumes only its acting Pokémon's action; the partner action remains independent. |
| AI command revalidation | `BA-FX-XDOMAIN-AI-LEGALITY-REVALIDATE-01` | B5/Authority | A stale or newly illegal AI command is rejected against current authoritative state without partial mutation. |
| Mega/Primal state | `BA-FX-XDOMAIN-MEGA-PRIMAL-STATE-01` | B7/B8/Authority | Mega and Primal remain distinct; state transitions and presentation side effects apply once. |
| Switch/form persistence | `BA-FX-XDOMAIN-SWITCH-FORM-PERSIST-01` | B2/B8/Authority | Form/state remains attached to the correct Pokémon through switch and return; source-defined entry/restore rules govern. |
| KO/reward chronology | `BA-FX-XDOMAIN-KO-REWARD-CHRONOLOGY-01` | B2/B4/Authority | Each KO uses its own participation chronology; conditional Multi Exp arithmetic is not promoted to a rule. |
| Terminal reward commit | `BA-FX-XDOMAIN-TERMINAL-REWARD-COMMIT-01` | B2/B4/Authority | One terminal result and one idempotent reward commit survive retry; stable save boundaries are respected. |

**Coverage note:** BA-GAME-14 adds integration traceability, not new gameplay decisions. It does not close BA-06 or P2.10. Scenario-dependent inputs and owner-dependent arithmetic remain blocked/conditional, and no tests have run.


## 8. Fixture-to-case crosswalk — supplemental V1.18 inventory

A set comparison of the complete catalogue and fixture pack found 209 distinct fixture IDs in the pack: 129 were already named in the catalogue and 80 were defined in the pack but had no explicit catalogue cross-reference. This section closes that documentary navigation gap by assigning each supplemental fixture to its existing BA-GAME case. It does **not** create 80 new independent conformance cases, expand the normative scope, or claim execution.

| Existing case | Supplemental fixture IDs in the pack | Treatment / limitation |
|---|---|---|
| BA-GAME-01 (B1) | `BA-FX-B1-PRIMA-098`, `BA-FX-B1-PRIMA-099`, `BA-FX-B1-PRIMA-SNAPSHOT-01` | Boundary and admitted-snapshot variants; source-derived, documentary. |
| BA-GAME-03 (B2) | `BA-FX-B2-SIMULTANEOUS-KO-01`, `BA-FX-B2-PARTY-WIPE-01`, `BA-FX-B2-TRAINER-REPEAT-01`, `BA-FX-B2-SAVE-STABLE-STATE-01`, `BA-FX-B2-ENCOUNTER-PRIORITY-01`, `BA-FX-B2-ESCAPE-RESTRICTION-01`, `BA-FX-B2-CAPTURE-TERMINAL-01`, `BA-FX-B2-WIN-RETURN-01`, `BA-FX-B2-DEFEAT-RETURN-01`, `BA-FX-B2-MANUAL-SAVE-BLOCK-01`, `BA-FX-B2-AUTOSAVE-STABLE-ONLY-01`, `BA-FX-B2-CAMPAIGN-PERSISTENCE-SET-01` | Existing lifecycle, terminal-outcome, save and persistence coverage; tactical scheduler and storage behavior remain unvalidated. |
| BA-GAME-04 (B3) | `BA-FX-B3-POTION-ACTION-01`, `BA-FX-B3-NO-EFFECT-01`, `BA-FX-B3-DOUBLE-ACTION-01`, `BA-FX-B3-DOMINANT-HEAL-BLOCK-01`, `BA-FX-B3-HP-RESTORE-50-01`, `BA-FX-B3-HP-RESTORE-CAP-01`, `BA-FX-B3-REVIVE-01`, `BA-FX-B3-REVIVE-INVALID-01`, `BA-FX-B3-PP-RESTORE-01`, `BA-FX-B3-PP-NO-EFFECT-01`, `BA-FX-B3-STATUS-REMEDY-01`, `BA-FX-B3-STAT-BOOST-01`, `BA-FX-B3-TEAM-GUARD-01`, `BA-FX-B3-WILD-ESCAPE-ITEM-01`, `BA-FX-B3-RESTRICTED-ESCAPE-ITEM-01`, `BA-FX-B3-SACRED-ASH-BLOCK-01` | Existing item-effect/action family coverage; final project item availability remains separate. |
| BA-GAME-07 (B4) | `BA-FX-B4-FLOOR-1-5`, `BA-FX-B4-FLOOR-0-5`, `BA-FX-B4-FLOOR-4339-0`, `BA-FX-B4-RESERVES-NO-EV-01`, `BA-FX-B4-MULTIEXP-OFF-01`, `BA-FX-B4-LEVEL100-RESERVE`, `BA-FX-B4-RESIDUAL-KO`, `BA-FX-B4-SIMULTANEOUS-KO`, `BA-FX-B4-ROUNDING-REMAINDER`, `BA-FX-B4-MULTIEXP-S1` | First five are edge/principle fixtures; last five are explicitly owner-dependent and remain blocked/conditional, not approved rules. |
| BA-GAME-10 (B6) | `BA-FX-B6-BATTLE-B`, `BA-FX-B6-BATTLE-C`, `BA-FX-B6-BATTLE-D`, `BA-FX-B6-BATTLE-E`, `BA-FX-B6-DIRECT-02`, `BA-FX-B6-DIRECT-03`, `BA-FX-B6-DIRECT-04` | Additional numeric vectors for the already separated battle/direct paths; formula fixtures are not runtime RNG proof. |
| BA-GAME-11 (B7) | `BA-FX-B7-RAYQUAZA-MEGA-01`, `BA-FX-B7-RAYQUAZA-MEGA-REJECT-01`, `BA-FX-B7-MEGA-ONCE-01`, `BA-FX-B7-PRIMAL-KYOGRE-01`, `BA-FX-B7-PRIMAL-GROUDON-01`, `BA-FX-B7-MEGA-PRIMAL-COEXIST-01`, `BA-FX-B7-MEGA-DEVICE-MISSING-01`, `BA-FX-B7-MEGA-GEM-WRONG-01`, `BA-FX-B7-MEGA-ENCOUNTER-DISABLED-01`, `BA-FX-B7-MEGA-SPEED-ORDER-01`, `BA-FX-B7-MEGA-INSTANCE-PRESERVE-01`, `BA-FX-B7-MEGA-GEM-PROTECT-01`, `BA-FX-B7-MEGA-STATUS-ACTION-01`, `BA-FX-B7-MEGA-FREEFALL-BLOCK-01`, `BA-FX-B7-MEGA-ANIMATION-ONCE-01`, `BA-FX-B7-PRIMAL-ORB-MISMATCH-01`, `BA-FX-B7-PRIMAL-ENTRY-HAZARD-01`, `BA-FX-B7-PRIMAL-NO-MEGA-COUNTER-01` | Activation, rejection, state, ordering and Primal independence variants; roster/assets and unresolved data remain separate gates. |
| BA-GAME-12 (B8) | `BA-FX-B8-FLOETTE-ETERNAL-01`, `BA-FX-B8-FLOETTE-ORDINARY-REJECT-01`, `BA-FX-B8-ZYGARDE-COMPLETE-01`, `BA-FX-B8-CHARIZARD-X-Y-DATA-01`, `BA-FX-B8-MEGA-POST-EVENT-ONCE-01`, `BA-FX-B8-PRIMAL-NO-POST-MEGA-01`, `BA-FX-B8-MEGA-KEEP-STATUS-01`, `BA-FX-B8-MEGA-ENTRY-HAZARD-01`, `BA-FX-B8-PRIMAL-ENTRY-HAZARD-ORDER-01`, `BA-FX-B8-MEGA-KO-RESET-01`, `BA-FX-B8-PRIMAL-KO-PERSIST-01`, `BA-FX-B8-TRANSFORMED-MEGA-BLOCK-01`, `BA-FX-B8-ORDINARY-FORM-NO-MEGA-COUNTER-01`, `BA-FX-B8-ZA-MEGA-RULE-EXCLUDED-01` | Form compatibility and transformation-state variants; complete source/form catalogue and runtime compatibility remain open. |

**Inventory result:** all 209 distinct fixture IDs defined in V1.18 are now discoverable through an explicit catalogue reference: 129 original references plus 80 supplemental references. The 80 supplemental IDs map to existing BA-GAME-01/03/04/07/10/11/12 cases; no new independent test case is implied. The five owner-dependent B4 fixtures remain blocked/conditional as stated in pack §4.4. This is a documentary cross-reference only; no fixture was executed and BA-06/P2.10 remain open.


## 9. Source-section conformance audit — B1–B8

**Audit basis:** the nine functional source documents pinned in §6 were fetched from `main` and their current blob SHAs were compared with the manifest. All nine match the pinned values. The mapping below checks whether the catalogue points to the relevant source rule families and whether its current documentary fixtures can legitimately claim full coverage. It does not certify implementation or exhaustively validate every arithmetic vector.

| Domain / case | Source sections checked | Catalogue/fixture correspondence | Audit result and remaining boundary |
|---|---|---|---|
| B1 — BA-GAME-01 | B1 §§2–6.1, 8–9 | Single/double defaults, Prima 3v3 selection and Prima adaptive level boundary fixtures. | **Source-aligned for stated cases.** N=97–100 boundary coverage exists. Concrete encounter rosters remain content data; no unsupported format is inferred. |
| B1 — BA-GAME-02 | B1 §§5.2–5.5, 8–9 | Dominant level, restrictions, one-time 50% threshold and ally-entry fixtures. | **Partial by design.** The exact stat stages for each Dominant and delayed-ally implementation mode are not source-complete; catalogue correctly leaves them owner/technical dependent. |
| B2 — BA-GAME-03 | B2 §§1–4, 7–12 | Trigger, capture, escape, terminal outcome, defeat, return and save-boundary fixtures. | **Documentary coverage of listed lifecycle rules.** B2 §12.4 and exact tactical turn/event scheduler remain unresolved; fixtures do not prove persistence serialization or crash recovery. |
| B3 — BA-GAME-04 | B3 §§1–10 and §11 inventory | HP/PP restoration, revive, status, stat-stage, escape, capture restriction and action-consumption fixture families. | **Representative family coverage, not a complete item catalogue.** Individual item availability in Sunset Arise and any unlisted item-specific effects remain separate content/functional checks. |
| B4 — BA-GAME-05/06/07 | B4 §§2.1–2.5, 3–6, 10 | Participant eligibility, reserve envelope, EV separation, Gen V formula vectors, level-up chronology and conditional rounding cases. | **Mixed status.** Participant/EV principles and explicit examples are documented. B4 §2.2.1–§2.2.2 decisions (rounding/remainder, level-100 reserve, residual/simultaneous KO and s=1 interpretation) remain conditional; do not mark those fixtures as approved expected behavior. |
| B5 — BA-GAME-08/13 | B5 §§1–3.5, 4–10, 11–13 | Information projection, legal-action filtering, tactical candidate families, doubles, switching, items, Mega comparison and RNG tie-break. | **Boundary and pipeline documented; calibration incomplete.** B5 §§3.3, 8, 12–13 leave weights, thresholds, profiles, reveal/scouting decisions and benchmark quality unresolved. No claim of tactical strength or Run & Bun parity is made. |
| B6 — BA-GAME-09/10 | B6 §§2.1–2.4, 3.1–3.4, 5–7 | Battle capture and direct overworld capture are represented as separate formula paths, with numeric vectors and exclusions. | **Formula-level documentary coverage.** Species/zone-specific content and runtime RNG/shake-resolution behavior remain separate; direct capture must not read HP/status. |
| B7 — BA-GAME-11 | Mega §§1–9.3; Primal §§1–8.1 | Mega activation, once-per-battle limit, stone/device gates, Primal identity, catalogue counts and known data gaps. | **Representative reference coverage.** Official reference counts and technical form rows are not equivalent to Sunset Arise availability. Final roster, unresolved data, rights/assets and simulator compatibility remain open. |
| B8 — BA-GAME-12 | Form compatibility §§1–7; Mega §8; Primal §§4–8.1 | State layers, weather priority, form persistence, stacking rejection, non-transfer and transformation event timing. | **Representative interaction coverage.** Complete per-species/form data and runtime simulator compatibility remain open. |

### 9.1 Cross-source consistency checks

The following joins were checked against the current source wording:

1. **B1 → B2 → Authority admission:** encounter format and adaptive levels are fixed from the encounter-start snapshot; the Authority must not recalculate them from later player-team changes. This is represented by the admission snapshot cross-domain fixture.
2. **B2 → B3 → Authority action resolution:** B3 item use consumes the acting Pokémon's action only when the use is valid under the item rules; the double-battle cross-domain fixture preserves the partner's independent action. Exact global turn ordering remains unresolved and is not inferred.
3. **B2 → B4 → persistence:** each KO is a reward/progression event; participation is evaluated for that KO and stable return/save boundaries remain B2-owned. The conditional Multi Exp arithmetic is not promoted to a normative result.
4. **B5 → Authority:** AI output is a proposed command, not authority; observation permissions and legal-action filtering precede scoring, and the Authority revalidates against current state. The tactical score is not treated as a command authorization.
5. **B6 → B2:** battle capture and direct overworld capture are distinct paths; B2 encounter restrictions take precedence over a generic capture calculation.
6. **B7 → B8 → Authority:** Mega and Primal remain distinct transformations; entity-bound form/state and one-time side effects are preserved without inventing unsupported stacking or transfer.

No direct contradiction was identified in these six joins from the reviewed source sections. This is a bounded documentary review, not a claim that every clause or all source documents outside the listed sections have been exhaustively proved consistent.

### 9.2 Documentary exit assessment

- **Mapped:** all nine functional source documents are pinned to the current source SHAs listed in §6.
- **Mapped:** BA-GAME-01 through BA-GAME-13 have source-domain associations and fixture references.
- **Conditionally mapped:** owner-dependent B1/B4/B5/content inputs remain explicit and blocked where required.
- **Not closed:** full B3 item-by-item catalogue completeness, B5 numerical calibration/benchmark, B7/B8 final roster and form-data completeness, B2 scheduler and persistence implementation, and the protocol approval/physical proof gaps GAP-01–03.
- **Execution status:** no executable tests, POC, benchmark, simulator run, concurrency proof or practical validation were performed by this audit.

**Conclusion:** the source-to-case documentary mapping is improved and the six reviewed cross-domain joins show no direct contradiction. BA-06 remains partial and P2.10 remains open; this section does not satisfy the full documentary exit condition in §5.


## 10. B3 item-by-item reference inventory crosswalk — documentary audit

**Sources compared:** B3 §11.1 (blob `c48e1d7e97348afeae7d41b91fe0f948b6f6d727`) against the B3 fixture definitions in pack §§13.2 and 16.2, and the BA-GAME-04 references above. The inventory contains **42 named battle-bag items** across six groups (14 HP, 10 status, 3 revive, 4 PP, 8 manual battle items, 3 escape items). Poké Balls are deliberately outside this count and remain B6-owned; held berries/automatic activations are outside the B3 bag-action inventory.

| B3 inventory item | Existing documentary fixture / rule family | Coverage judgement |
|---|---|---|
| Potion | `BA-FX-B3-POTION-ACTION-01` | Exact +20 PV example and action consumption. |
| Super Potion | `BA-FX-B3-HP-RESTORE-50-01` | Same HP-restoration family; +50 value is exercised by Eau Fraîche, not this item name. |
| Hyper Potion | `BA-FX-B3-MAX-RESTORE-01` | HP restoration family only; +200 PV item-specific numeric vector is not separately exercised. |
| Potion Max | `BA-FX-B3-MAX-RESTORE-01` | Exact full-HP effect. |
| Eau Fraîche | `BA-FX-B3-HP-RESTORE-50-01` | Exact +50 PV effect. |
| Soda Cool | HP restoration family; `BA-FX-B3-HP-RESTORE-CAP-01` | +60 PV value has no dedicated numeric vector; cap behavior is covered. |
| Limonade | `BA-FX-B3-HP-RESTORE-CAP-01` | Exact +80 PV input with maximum-HP cap. |
| Lait Meumeu | HP restoration family | +100 PV item-specific numeric vector not separately exercised. |
| Poudrénergie | HP restoration family; conditional friendship rule below | +50 PV is not separately named in a fixture; friendship penalty is conditional on the project retaining friendship. |
| Racinénergie | HP restoration family; conditional friendship rule below | +200 PV is not separately named in a fixture; friendship penalty is conditional on the project retaining friendship. |
| Jus de Baie | HP restoration family | +20 PV effect-equivalent to Potion; item-specific identity not separately exercised. |
| Chococoeur | HP restoration family | +20 PV effect-equivalent to Potion; item-specific identity not separately exercised. |
| Bonbon Rage | HP restoration family | +20 PV Gen V effect-equivalent to Potion; item-specific identity not separately exercised. |
| Guérison | `BA-FX-B3-FULL-RESTORE-01` | Exact full HP plus major-status cure. |
| Antidote | `BA-FX-B3-STATUS-REMEDY-01` | Exact poison-removal representative. |
| Anti-Brûle | Status-remedy family | Burn-specific target condition is not separately exercised. |
| Antigel | Status-remedy family | Freeze-specific target condition is not separately exercised. |
| Réveil | Status-remedy family | Sleep-specific target condition is not separately exercised. |
| Anti-Para | Status-remedy family | Paralysis-specific target condition is not separately exercised. |
| Total Soin | `BA-FX-B3-CONFUSION-REMEDY-01` | Confusion plus covered status-remedy behavior represented. |
| Poudre Soin | `BA-FX-B3-CONFUSION-REMEDY-01` | Confusion/status effect represented; friendship penalty conditional and not separately asserted. |
| Lava Cookie | `BA-FX-B3-CONFUSION-REMEDY-01` | Confusion/status effect represented; named-item vector not separate. |
| Vieux Gâteau | `BA-FX-B3-CONFUSION-REMEDY-01` | Confusion/status effect represented; named-item vector not separate. |
| Glace Volute | `BA-FX-B3-CONFUSION-REMEDY-01` | Confusion/status effect represented; named-item vector not separate. |
| Rappel | `BA-FX-B3-REVIVE-01` | Exact half-maximum-HP revive. |
| Rappel Max | `BA-FX-B3-MAX-REVIVE-01` | Exact full-HP revive. |
| Herbe Rappel | `BA-FX-B3-HERB-REVIVE-01` | Exact full-HP revive; friendship penalty conditional. |
| Huile | `BA-FX-B3-PP-RESTORE-01` | Exact up-to-10 PP representative. |
| Huile Max | `BA-FX-B3-MAX-PP-ONE-MOVE-01` | Exact selected-move PP maximum. |
| Élixir | `BA-FX-B3-ELIXIR-ALL-MOVES-01` | Exact up-to-10 PP per move, independently capped. |
| Élixir Max | `BA-FX-B3-MAX-ELIXIR-01` | Exact all-moves PP maximum. |
| Attaque + | `BA-FX-B3-STAT-BOOST-01` | Exact +1 stage representative. |
| Défense + | `BA-FX-B3-STAT-BOOST-01` | Same +1 stage rule family; stat-specific vector not separate. |
| Vitesse + | `BA-FX-B3-STAT-BOOST-01` | Same +1 stage rule family; stat-specific vector not separate. |
| Précision + | `BA-FX-B3-ACCURACY-BOOST-01` | Exact accuracy-stage family. |
| Spécial + | `BA-FX-B3-STAT-BOOST-01` | Same +1 stage rule family; special-attack vector not separate. |
| Déf. Spé. + | `BA-FX-B3-STAT-BOOST-01` | Same +1 stage rule family; special-defense vector not separate. |
| Muscle + | `BA-FX-B3-CRITICAL-BOOST-01` | Exact critical-hit stage family. |
| Défense Spéc. | `BA-FX-B3-TEAM-GUARD-01` | Exact five-turn team protection. |
| Poké Poupée | `BA-FX-B3-WILD-ESCAPE-ITEM-01` | Exact guaranteed wild-escape representative. |
| Queue Skitty | `BA-FX-B3-WILD-ESCAPE-ITEM-01` | Same guaranteed wild-escape rule; item-specific vector not separate. |
| Poképlumet | `BA-FX-B3-WILD-ESCAPE-ITEM-01` | Same guaranteed wild-escape rule; item-specific vector not separate. |

### 10.1 Coverage gaps and non-duplication decision

1. **No new case is needed for every synonymous item.** Items sharing the same documented effect and validation path can use one representative fixture, provided the implementation's item data table is independently checked for the correct item-to-effect mapping.
2. **Numeric HP values not individually exercised:** Hyper Potion (+200), Soda Cool (+60), Lait Meumeu (+100), Poudrénergie (+50), and Racinénergie (+200). Their shared HP-restoration mechanics are covered, but the exact per-item values are not all asserted by a named fixture. The +20 family members share Potion's numeric effect.
3. **Status-target coverage is representative, not exhaustive:** Antidote is explicit; burn, freeze, sleep and paralysis do not each have a dedicated target fixture. Confusion-specific fixtures cover the six B3-listed confusion remedies as an effect family, not every possible unrelated volatile condition.
4. **Conditional friendship side effects:** Poudrénergie, Racinénergie, Poudre Soin and Herbe Rappel have Gen V friendship penalties. B3 makes their retention conditional on whether Sunset Arise keeps an friendship system. No fixture may assert a mandatory friendship decrement before that project decision is resolved.
5. **Data integrity remains a separate requirement:** a future approved item catalogue must map each retained item ID to its effect, magnitude, target predicate, consumption rule and availability. This crosswalk does not approve the 42 reference items for distribution in Sunset Arise.
6. **Excluded/other systems:** Cendre Sacrée is explicitly blocked by `BA-FX-B3-SACRED-ASH-BLOCK-01`; Poké Balls remain B6-owned; held berries and automatic held-item effects remain outside B3's manual bag action set.

**Audit conclusion:** all 42 named B3 reference items are now individually traceable to an existing representative fixture or an explicit shared rule family. This is not equivalent to 42 item-specific executable assertions: five HP magnitudes and four status-target variants remain without dedicated numeric/target fixtures, and item-to-effect data integrity is not proven. No fixture was executed. BA-GAME-04 is improved at the documentary inventory-traceability level but remains partial; P2.10 remains open.


## 11. B5 — couverture comparative Run & Bun 1.07

Le crosswalk documentaire des mécanismes Run & Bun 1.07 vers les fixtures B5 V1.15/V1.16 est publié dans [B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md](B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md). Il confirme que les fixtures existantes couvrent les invariants structurels, mais pas les scores chiffrés Run & Bun, le barème Post-KO -1 à +5, ni les conditions spécifiques de soins/protections. Il évite de dupliquer les fixtures génériques et réserve les attentes numériques à l'arbitrage P1. Aucune fixture n'a été exécutée.

## 12. B5 — extension candidate, non normative

Le crosswalk [B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md](B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md) §6 et l'addendum V1.21 du pack [BATTLE_AUTHORITY_FIXTURE_PACK_V1.md](BATTLE_AUTHORITY_FIXTURE_PACK_V1.md) §25 réservent douze familles de cas candidats : attaque/K.-O., précision, priorité, pièges, protection répétée, contrôle de vitesse, récupération, contre/contrôle, classement Post-KO, égalité Post-KO, bonus d'espèce et filtre de switch volontaire.

**Ces identifiants ne sont pas encore des cas CR-10 normatifs.** Ils restent conditionnés aux arbitrages P1.11, aux données approuvées de roster/rencontre et à une source exploitable pour chaque attente. Ils ne changent pas le périmètre BA-GAME-13 et ne prétendent pas que les fixtures tactiques sont exécutées.

La validation future devra distinguer les deux profils demandés (profil inspiré et profil de fidélité Run & Bun 1.07), versionner séparément leurs paramètres, et documenter les branches non applicables ou non vérifiables. Aucun coefficient, seuil, score ou taux n'est approuvé par cette extension.


## 13. Protocol addendum crosswalk — non-duplication and conditional cases (22 December 2026)

This section reconciles the BA-PROT-05–08 findings in the IA2 follow-up review with the existing CR-10 catalogue and the recovery decision table. It is a traceability update only. It does not approve §26, create normative fixtures, or authorize execution.

| New review point | Existing catalogue coverage | Exact uncovered boundary | Candidate case after owner decision | Gate / status |
|---|---|---|---|---|
| BA-PROT-05 — first-use command reservation | BA-CR04-01/02 cover retry/conflicting payload after a command identity is already recorded; BA-CR04-03 covers reconnect and competing next sequence; BA-CR10-03 covers participant sequence progression. | No existing case starts with an absent command claim and two simultaneous first submissions. The catalogue does not yet prove convergence on one durable claim before either request can resolve or consume RNG. | `BA-CR04-FIRST-CLAIM-RACE-01` — same key/hash concurrent convergence plus same key/different hash conflict, with no duplicate acceptance, sequence advancement or RNG draw. | Conditional on owner decision BA-PROT-01 and later physical proof. Not a normative case today. |
| BA-PROT-06 — effect/inbox/cursor boundary | BA-CR08-03 covers redelivery after effect and inbox/cursor are already durable; BA-CR08-02 covers publisher crash before send. | No case covers crash after domain effect but before inbox/cursor durability, or an external effect with an unknown outcome and subsequent reconciliation. | `BA-CR08-CONSUMER-EFFECT-WINDOW-01` — pre-effect, unknown external outcome, effect-before-inbox, commit-before-ACK branches; assert one observable effect after recovery. | Conditional on owner decision BA-PROT-02 and domain-specific idempotency evidence. Not a normative case today. |
| BA-PROT-07 — ordered-stream gap and poison isolation | BA-CR08-01 covers ordered replay/redelivery of already durable events; BA-CR08-02 covers publisher crash recovery. | No consumer-side N, N+2, N+1 gap case proves hold-and-drain. Poison-event quarantine/cursor blocking is also absent and remains a separate owner policy. | `BA-CR08-CONSUMER-GAP-REPAIR-01` — receive N then N+2, hold N+2, recover N+1 and drain in order. A separate `BA-CR08-POISON-CURSOR-BLOCK-01` is conditional only if poison quarantine/block semantics are approved. | Gap case conditional on BA-PROT-03; poison case separately conditional. Restrict to streams declared contiguous/ordered; exclude coalescible presence. |
| BA-PROT-08 — differentiated retention | Existing cases exercise deduplication/recovery semantics but no catalogue case establishes a retention duration. | No retention duration or deletion behavior can be asserted while DEC-39/DEC-46 and operational obligations remain open. | No fixture ID reserved. Add retention cases only after an approved class-specific schedule and deletion/hold policy exist. | Owner decision required; no TTL or deletion expectation inferred. |

### 13.1 Required separation of evidence

- A documentary fixture can express an expected state transition; it cannot prove transaction atomicity, concurrent uniqueness, broker delivery, downstream exactly-once effect, snapshot restoration or physical fencing.
- BA-CR04-01/02 must not be described as proof of first-use concurrency. BA-CR08-03 must not be described as proof of the effect-before-inbox crash window. BA-CR08-01/02 must not be described as proof of consumer gap repair.
- Candidate cases above are deliberately not inserted into the normative case table until their owner gates are satisfied. Their candidate IDs are traceability labels only.
- The authoritative event sequence, participant command sequence and consumer contiguous cursor remain separate. A gap-repair case must declare its stream class and cursor scope; it cannot generalize to notifications that allow reordering.
- Retention must remain class-specific. No duration, TTL, archival tier or deletion exception is specified in this catalogue.

**Result:** the catalogue now distinguishes existing adjacent coverage from the precise unproven protocol boundaries. BA-06 is improved at traceability precision only; P2.10 remains open. No fixture was executed and no implementation or practical validation is claimed.
