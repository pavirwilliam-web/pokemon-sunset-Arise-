# Battle Authority Fixture Pack — V1.18 (documentary)

**Project:** Pokémon Sunset Arise  
**Owner:** P2 / ChatGPT  
**Date:** 21 December 2026  
**Status:** Latest documentary revision V1.18. Versioned fixtures only; not executable, not tested, and not authorization for P5.  
**Purpose:** Provide reproducible, source-derived and synthetic protocol inputs with expected outputs for the Battle Authority conformance catalogue (CR-10), without inventing regional Pokémon, trainer teams, moves, or story encounters.

## 1. Fixture rules

- Every fixture is identified by a stable ID and tied to exact source blob SHAs.
- Numeric fixtures below are derived only from explicit source examples or approved formulae.
- B1's Prima level formula is treated as owner-approved because B1 explicitly records user approval on 20 December 2026. Its previous open arbitration entry was stale and is reconciled by this pack.
- B4's Multi Exp reserve rounding remains a proposal pending owner approval. The arithmetic fixtures that use `floor` are therefore **conditional proposal fixtures**, not an approved functional rule.
- No species, regional encounter, trainer roster, scenario, or unprovided battle data is fabricated.
- A fixture being documented does not mean code or a test has been run.

## 2. Source manifest

| Source | Repository path | Blob SHA used |
|---|---|---|
| B1 — formats and encounter rules | `docs/battle/GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md` | `f9d3536d9bffff53faf430e62a279f0658bfb5d9` |
| B4 — rewards and progression | `docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` | `cbf189e05fca095cbce7ca4c7dbe570b1b4f7e8c` |
| Battle Authority contract | `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md` | `b33540b8b77ba1728c71ededf94793f689c0f8a8` |
| CR-10 catalogue at pack creation | `docs/architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md` | `5aef679a05a3cfd556f32413baa69a97d17fb8ee` |

If a source blob changes, these fixtures must be reviewed and re-versioned before reuse.

## 3. B1 — Prima Arena level boundary fixtures

**Normative source:** B1 §§5.1, 5.3 and 9. B1 states that the user approved the first-version rule on 20 December 2026.

For the highest player-team level `N` at battle admission:
- champion slots 1–5: `min(100, N + 2)`;
- champion slot 6: `min(100, N + 3)`;
- the value of `N` is frozen from the player's team when the encounter starts;
- ordinary encounters are not normalized by this rule.

| Fixture ID | Player highest level N | Champion slots 1–5 | Champion slot 6 | Purpose |
|---|---:|---:|---:|---|
| `BA-FX-B1-PRIMA-097` | 97 | 99 | 100 | Last slot reaches cap first. |
| `BA-FX-B1-PRIMA-098` | 98 | 100 | 100 | First five reach cap; final slot also capped. |
| `BA-FX-B1-PRIMA-099` | 99 | 100 | 100 | Both formula outputs capped. |
| `BA-FX-B1-PRIMA-100` | 100 | 100 | 100 | Maximum-level boundary. |

Additional admission fixture:
- `BA-FX-B1-PRIMA-SNAPSHOT-01`: player highest level is 97 when the battle snapshot is created; a later team change outside the admitted snapshot must not silently recalculate champion levels within that battle. A new admission would calculate from the new team state.

**Expected checks:** all six champion slots are populated; five use the first expression and one uses the second; no level exceeds 100; no mid-battle recalculation occurs.

**Status:** source-derived and owner-approved at the documentary level. The Battle Authority implementation has not been tested.

## 4. B4 — Multi Exp reserve fixtures

**Normative principles:** B4 §2.2.  
**Conditional arithmetic proposal:** B4 §§2.2.1–2.2.2. The floor/remainder policy, `s = 1` interpretation, level-100 reserve eligibility, and unidentified/simultaneous knockout cases remain owner decisions.

### 4.1 Source-example fixtures

| Fixture ID | Multi Exp | Participant EXP X | Eligible reserves n | Expected reserve envelope | Expected per reserve | Source status |
|---|---|---:|---:|---:|---:|---|
| `BA-FX-B4-RESERVE-1000-5` | On | 1,000 | 5 | 600 | 120 | Explicit B4 example; arithmetic exact. |
| `BA-FX-B4-RESERVE-1000-2` | On | 1,000 | 2 | 600 | 300 | Explicit B4 example; arithmetic exact. |
| `BA-FX-B4-RESERVE-4339-3` | On | 4,339 | 3 | 2,603 | 867 | B4 numerical example; 2 EXP remainder under proposed floor policy. |

### 4.2 Conditional floor/remainder boundary fixtures

These fixtures exercise the proposal `E = floor(0.60 × X)`, `share = floor(E / n)`, `remainder = E mod n`. They must not be treated as approved gameplay until the owner confirms the proposal.

| Fixture ID | X | n | Proposed E | Proposed share | Proposed remainder |
|---|---:|---:|---:|---:|---:|
| `BA-FX-B4-FLOOR-1003-4` | 1,003 | 4 | 601 | 150 | 1 |
| `BA-FX-B4-FLOOR-4339-2` | 4,339 | 2 | 2,603 | 1,301 | 1 |
| `BA-FX-B4-FLOOR-4339-5` | 4,339 | 5 | 2,603 | 520 | 3 |
| `BA-FX-B4-FLOOR-1-5` | 1 | 5 | 0 | 0 | 0 |
| `BA-FX-B4-FLOOR-0-5` | 0 | 5 | 0 | 0 | 0 |
| `BA-FX-B4-FLOOR-4339-0` | 4,339 | 0 | 2,603 | no distribution | 2,603 undistributed |

### 4.3 Participation and EV fixtures

| Fixture ID | Preconditions | Expected result | Source status |
|---|---|---|---|
| `BA-FX-B4-PARTICIPANT-SWITCHED-01` | Pokémon A entered the field, was switched out, remains eligible at knockout; Pokémon B delivers the knockout. | A and B each receive their own full individual EXP under Multi Exp; reserve envelope base is B's final EXP if applicable. | Principle in B4 §2.2. |
| `BA-FX-B4-PARTICIPANT-FAINTED-01` | Pokémon A participated but is fainted at the EXP award for this knockout. | A receives no EXP for this knockout and does not become a reserve. | Explicit B4 rule. |
| `BA-FX-B4-ALL-SIX-PARTICIPATED-01` | All six party Pokémon have entered the field. | All eligible participants receive their individual EXP; no reserve envelope exists. | Explicit B4 example. |
| `BA-FX-B4-RESERVES-NO-EV-01` | One or more Pokémon have never entered the field. | Reserve EXP may apply; reserves receive no EV. EVs go only to participants according to B4. | Explicit B4 rule. |
| `BA-FX-B4-MULTIEXP-OFF-01` | Multi Exp disabled. | No reserve envelope is created; participant EXP follows the B4 Gen V distribution rule. | Explicit B4 rule. |

### 4.4 Owner-dependent B4 cases — blocked, not fabricated

| Fixture ID | Missing decision/input | Status |
|---|---|---|
| `BA-FX-B4-LEVEL100-RESERVE` | Whether a level-100 never-participant is excluded from reserve count `n` or counted but receives zero. | Owner decision pending. |
| `BA-FX-B4-RESIDUAL-KO` | Attribution of reserve envelope when knockout comes from residual/environmental damage or self-KO. | Owner decision pending. |
| `BA-FX-B4-SIMULTANEOUS-KO` | Reserve base when the participant who would otherwise be the reference is fainted by a simultaneous outcome. | Owner decision pending. |
| `BA-FX-B4-ROUNDING-REMAINDER` | Approval of floor allocation and undistributed remainder. | Owner decision pending. |
| `BA-FX-B4-MULTIEXP-S1` | Approval that Multi Exp active gives each participant a full individual calculation with `s = 1`, without parallel Gen V Exp. Share distribution. | Owner decision pending. |

## 5. Link to CR-10 cases

| CR-10 case | Fixture(s) |
|---|---|
| `BA-GAME-01` | `BA-FX-B1-PRIMA-097` through `BA-FX-B1-PRIMA-100`, plus encounter-format source fixtures still needed. |
| `BA-GAME-05` | `BA-FX-B4-PARTICIPANT-SWITCHED-01`, `BA-FX-B4-PARTICIPANT-FAINTED-01`, `BA-FX-B4-ALL-SIX-PARTICIPATED-01`. |
| `BA-GAME-06` | `BA-FX-B4-RESERVE-1000-5`, `BA-FX-B4-RESERVE-1000-2`, `BA-FX-B4-RESERVE-4339-3`. |
| `BA-GAME-07` | Conditional floor fixtures in §4.2; owner approval still required. |

## 6. Remaining CR-10 fixture work

This pack makes the B1 Prima level boundary and the B4 numerical examples reproducible on paper. It does not complete the full catalogue.

Still required:
- B1 scenario-specific teams and Dominants remain owner data.
- B2 full tactical turn scheduling, exact command ordering and engine event/animation sequencing; B2 encounter/lifecycle boundaries are now more broadly represented in §16.
- B3 final project item availability and any remaining per-entry coverage from the eventual approved inventory; the documented action families and additional named effects are expanded in §16.
- B5 a field-level AI observation allow-list and a source-derived decision fixture.
- B6 exact direct-capture and battle-capture numerical fixtures from its approved formula.
- B7/B8 full per-form catalogue reconciliation and any additional species-specific cases; representative interaction fixtures are expanded in §17, but the complete official Mega reference dataset is not embedded in the current functional sources.
- Generic identity, command, fencing, recovery, result, event, and version fixtures with explicit schema/record IDs; practical concurrency and crash injection remain P5-only.
- Owner decisions listed in §4.4 and DEC-40 must remain visible; no missing source data is to be invented.

**No tests have been executed.** This pack is documentary only and grants no permission for implementation, POC, benchmark, deployment, or practical validation.


## 7. Addendum V1.1 — fixtures B2/B3/B6

**Sources added to the manifest:**

| Source | Repository path | Blob SHA used |
|---|---|---|
| B2 — adventure battle flow/save state | `docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` | `e73608854120bb250fa1eb7d7e9fafe0c6858382` |
| B3 — bag and battle item use | `docs/battle/GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md` | `c48e1d7e97348afeae7d41b91fe0f948b6f6d727` |
| B6 — capture system | `docs/battle/GEN9_ADVENTURE_POKEMON_CAPTURE_SYSTEM.md` | `d54dc07b8e8b6b903c548b763074b2e74676d287` |

### 7.1 B2 — battle outcome and persistence fixtures

| Fixture ID | Preconditions | Action / outcome | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B2-SIMULTANEOUS-KO-01` | A battle reaches a simultaneous knockout outcome. | Resolve the terminal event. | The protagonist is treated as the loser, per B2 §9; no client-supplied winner may override the result. | Explicit B2 rule. Exact tactical event fixture depends on B1/B2 battle-state data. |
| `BA-FX-B2-PARTY-WIPE-01` | All Pokémon in the player's team are knocked out. | Finalize the defeat and return from battle. | The protagonist respawns in the city near a person able to heal the team; healing is paid if the player has enough Poképièces, otherwise free. | Explicit B2 §8. City/NPC placement remains scenario data. |
| `BA-FX-B2-TRAINER-REPEAT-01` | A trainer encounter has been won and its persistent state committed. | Re-enter the same trainer interaction. | The defeated trainer remains marked as beaten and does not immediately start the same battle again. | Explicit B2 §11. |
| `BA-FX-B2-SAVE-STABLE-STATE-01` | Battle has ended and the game has returned to a stable exploration state. | Request the documented automatic safety-save boundary. | The saved campaign state must not contain a partially initialized encounter or an in-progress event. | Explicit B2 §12; persistence implementation remains future work. |

### 7.2 B3 — battle item action fixture

| Fixture ID | Preconditions | Action | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B3-POTION-ACTION-01` | Single battle; active Pokémon has 10/50 HP; a Potion exists in the bag; target is a living team Pokémon at 10/50 HP. | Use one Potion on the target. | Target reaches 30/50 HP; one Potion is consumed; the active Pokémon's action is consumed; the item effect resolves before attacks. | Directly derived from B3 §§2–3 and its +20 PV Potion value. |
| `BA-FX-B3-NO-EFFECT-01` | The selected item cannot produce an applicable effect on the chosen target. | Attempt to use it. | Item is not consumed and the action is not lost. | Explicit B3 §2. |
| `BA-FX-B3-DOUBLE-ACTION-01` | Double battle with two active Pokémon on the player's side. | One active Pokémon uses an item while the other selects a legal action. | Item use replaces only the action of the Pokémon that selected it; the other active Pokémon retains its own action. | Explicit B3 §2. |
| `BA-FX-B3-DOMINANT-HEAL-BLOCK-01` | Battle against a Dominant. | Attempt to use a healing item. | Healing item use is rejected under B1/B3; no item consumption or effect. | Explicit B1/B3 restriction. |

### 7.3 B6 — battle capture numeric fixtures

These vectors use the synthetic target explicitly defined by B6 §2.2.1: maximum HP 100, current HP 1, species capture rate 45, `G=1`, `E=100`. They are calculation fixtures, not real species data.

| Fixture ID | Ball | Status | X (1/4096 precision) | Shake threshold Y | Approx. success probability |
|---|---|---|---:|---:|---:|
| `BA-FX-B6-BATTLE-A` | Poké Ball ×1 | None | 44.699951 | 42,406 | 27.09% |
| `BA-FX-B6-BATTLE-B` | Super Ball ×1.5 | None | 67.049805 | 46,929 | 36.72% |
| `BA-FX-B6-BATTLE-C` | Ultra Ball ×2 | None | 89.399902 | 50,429 | 45.56% |
| `BA-FX-B6-BATTLE-D` | Ultra Ball ×2 | Paralysis/burn/poison ×1.5 | 134.099854 | 55,807 | 61.75% |
| `BA-FX-B6-BATTLE-E` | Ultra Ball ×2 | Sleep/freeze ×2.5 | 223.499756 | 63,414 | 90.60% |
| `BA-FX-B6-BATTLE-GUARANTEED` | Ultra Ball ×2; capture rate 255 | None | 506.599853515625 | Not applicable | Guaranteed because X ≥ 255 |

For `BA-FX-B6-BATTLE-C`, three independent uniform integer draws are each in [0, 65,535]; each succeeds iff the draw is strictly less than 50,429. All three must succeed. No critical-capture draw is performed. The fixture fixes the formula's intermediate rounding and threshold; actual RNG integration/replay remains a separate P5 proof.

### 7.4 B6 — direct overworld capture numeric fixtures

These use the B6 §3.2.1 formula `P = min(95, C × B × L × F)` and the explicit examples from that source. HP and status are intentionally absent from the fixture input.

| Fixture ID | Source example | Expected probability |
|---|---|---:|
| `BA-FX-B6-DIRECT-01` | Common species C=55%, level 5, Poké Ball ×1, no Parfum | 52.9% |
| `BA-FX-B6-DIRECT-02` | Common species C=55%, level 20, Super Ball ×1.5, no Parfum | 69.3% |
| `BA-FX-B6-DIRECT-03` | Rare species C=25%, level 50, Poké Ball ×1, no Parfum | 16.8% |
| `BA-FX-B6-DIRECT-04` | Rare species C=25%, level 50, Ultra Ball ×2, Parfum ×1.25 | 42.0% |
| `BA-FX-B6-DIRECT-05` | Exceptional species C=5%, level 70, Ultra Ball ×2, Parfum ×1.25 | 7.4% |

These are formula fixtures only. Species class examples are generic categories from B6, not assertions about regional Pokédex content. A test must prove that the direct-capture path never reads target HP or status and does not enter the battle system.

**V1.1 status:** B2/B3/B6 now have source-derived fixture IDs and expected outcomes for selected cases. B2 story encounter data, B3 complete item coverage, B5 AI observation fields, B7/B8 compatibility combinations, and generic authority/storage fixtures remain open. No tests were executed.


## 8. Addendum V1.2 — B5 AI observation boundary

**Source:** B5 `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md`, blob SHA `9a4405f87b0b355f175fcf847d5c68b57ac16870` (current source at fixture creation). Related authority rule: `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` §9.

| Fixture ID | Preconditions | Action | Expected result | Status |
|---|---|---|---|---|
| `BA-FX-B5-OBSERVATION-DEFAULT-01` | Default/ordinary opponent AI profile; no scouting or explicit scenario intelligence has been granted. The battle state contains a mix of currently visible/revealed information and hidden opponent/player information. | Build the AI decision observation from the authoritative battle state. | The AI receives the current battle state and only information actually revealed, visible or explicitly accessible under the encounter rules. It does not receive unrevealed commands, future events, RNG draws/seed, hidden inventory contents, or hidden team details. | Source-derived default rule from B5 §§1.4, 8.2, 9–10; no full-team prior knowledge. |
| `BA-FX-B5-OBSERVATION-ADVANCED-SCOUTING-BLOCKED` | An advanced AI profile is proposed, but no owner-approved scouting permission/data scope is present in the encounter. | Attempt to populate a complete pre-known player-team view. | Full-team species/stats/moves/abilities remain unavailable. Do not activate the optional advanced knowledge model by default. | Explicit owner decision pending in B5 §8.2; blocked until scope is approved. |

This fixture defines the default information boundary only. It does not set tactical weights, switching thresholds, benchmark strength, or the optional scouting policy. The AI must still select only legal actions, and its random tie-breaking must use the game's authoritative RNG path. No tactical-strength test is implied.

**V1.2 status:** a source-derived default AI information-boundary fixture is documented. The optional advanced scouting profile remains blocked by owner decision. No test was executed.


## 9. Addendum V1.3 — B7/B8 transformation fixtures

**Sources:**

| Source | Repository path | Blob SHA used |
|---|---|---|
| B7 — Mega Evolution | `docs/battle/GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md` | `e7df55c3abb15b5d6c986fa44e86500538db9639` |
| B7 — Primal Reversion | `docs/battle/PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md` | `bdee3e41fe5301b422c02ed749dba92ac9cef5dd` |
| B8 — form/transformation compatibility | `docs/battle/FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md` | `d84530d52a5b47e14930fe326d447d34a4223eaa` |

### 9.1 B7 — Mega Evolution and Primal Reversion

| Fixture ID | Preconditions | Action | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B7-RAYQUAZA-MEGA-01` | Trainer has the required active Key Stone device; Rayquaza knows Draco-Ascension normally; no Mega Evolution has yet been used by that trainer this battle. | Request Mega Evolution for Rayquaza. | Accept without requiring a held Mega Stone; apply the Mega form once; Draco-Ascension copied temporarily by Mimic is insufficient. | Explicit B7 exception. |
| `BA-FX-B7-RAYQUAZA-MEGA-REJECT-01` | Same conditions except Rayquaza does not know Draco-Ascension, or only has a temporary copied version. | Request Mega Evolution. | Reject; no form/stat/ability/event mutation and no Mega use consumed. | Explicit B7 exception. |
| `BA-FX-B7-MEGA-ONCE-01` | Trainer has an eligible device and a compatible Mega-capable Pokémon with its corresponding held Mega Stone. | Mega Evolve once, then request a second Mega Evolution in the same battle. | First activation may be accepted; second is rejected for that trainer. Mega Stone is not consumed. | Explicit B7 rule. |
| `BA-FX-B7-PRIMAL-KYOGRE-01` | Kyogre holds Blue Orb. | Kyogre enters battle. | Primal Reversion triggers automatically; no manual button, Key Stone or Mega Stone required; Blue Orb is not consumed. | Explicit Primal Reversion rule. |
| `BA-FX-B7-PRIMAL-GROUDON-01` | Groudon holds Red Orb. | Groudon enters battle. | Primal Reversion triggers automatically; no manual button, Key Stone or Mega Stone required; Red Orb is not consumed. | Explicit Primal Reversion rule. |
| `BA-FX-B7-MEGA-PRIMAL-COEXIST-01` | Same trainer has a valid Mega-capable Rayquaza (with Draco-Ascension and Key Stone device), Kyogre with Blue Orb, and Groudon with Red Orb; all are admitted to the same battle team/format. | Enter Kyogre and Groudon, then Mega Evolve Rayquaza. | Both Primal transformations occur automatically and do not consume the trainer's one Mega activation; Rayquaza can Mega Evolve once. No shared counter/button merges the systems. | Explicit B7, Primal and B8 coexistence rule; requires a compatible encounter format/fixture. |

### 9.2 B8 — species/form compatibility

| Fixture ID | Preconditions | Action | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B8-FLOETTE-ETERNAL-01` | Floette Eternal form is present and the corresponding Mega compatibility entry is enabled by content. | Request Mega Floette with the required Key Stone/device condition. | Form-specific eligibility is accepted; validation is against Floette Eternal, not species ID alone. | Explicit B8 §6.1; content availability remains separate. |
| `BA-FX-B8-FLOETTE-ORDINARY-REJECT-01` | Ordinary Floette form, not Eternal. | Request Mega Floette. | Reject even if a generic species-level lookup would otherwise suggest eligibility. | Explicit B8 §6.1. |
| `BA-FX-B8-ZYGARDE-COMPLETE-01` | Zygarde Complete form is active and the Mega-Zygarde compatibility entry is enabled by content. | Request the form-specific Mega transformation. | Eligibility check recognizes the required Complete form. | Explicit B8 §6.1; content availability remains separate. |
| `BA-FX-B8-CHARIZARD-X-Y-DATA-01` | A Charizard has either the X or Y Mega Stone equipped and all required trainer conditions. | Resolve the selected Mega form. | The precise held stone selects the corresponding X or Y form; the engine must not choose arbitrarily. | Explicit B8 §6.1; exact stone/form rows must remain linked to the current Mega Stone catalogue. |

These fixtures check the transformation eligibility and authority boundary only. They do not validate sprites, animations, rights, asset availability, scenario unlocks, or the complete species catalogue. A form being represented by an asset does not make it available in the regional Pokédex.

**V1.3 status:** selected B7/B8 transformation fixtures are documented. Full compatibility table coverage and the current complete Mega Stone catalogue still require cross-checking; no tests were executed.


## 10. Addendum V1.4 — protocol fixtures for CR-01/02/04/06/07/08/10

These fixtures use synthetic protocol identifiers only. They do not represent player accounts, story encounters, Pokémon species, secrets, or real cryptographic digests. Symbolic values such as `digest-A` are labels for distinct canonical payload fingerprints, not valid hashes.

| Fixture ID | Synthetic preconditions | Action / fault | Expected result | Contract source |
|---|---|---|---|---|
| `BA-FX-CR01-CROSS-PROFILE-01` | Authenticated session `session-A` is bound to `account-A` and authorized profile `profile-A`; `profile-B` belongs to another account. | Request admission using `profile-B`. | Reject admission; no battle snapshot, team data, or profile existence details are disclosed. | Battle Authority §§2, 4; identity/profile authorization contract. |
| `BA-FX-CR01-FENCING-01` | `battle-fixture-001` current owner epoch is 42; former owner holds epoch 41. | Epoch 41 attempts state write, sequence advance, outbox publication and result commit. | All stale effects rejected at point of effect; epoch 42 remains sole writer. | Battle Authority §6.3; threat model TH-BAT-07. |
| `BA-FX-CR02-RECOVERY-ACK-LOST-01` | `battle-fixture-002` has durable snapshot/journal proving `command-001` resolved at battle sequence 12 with RNG state `rng-state-12`. | Simulate lost client acknowledgement, restart owner, retry `command-001`. | Restore sequence 12 and exact RNG state; return recorded command result; do not resolve or consume RNG again. | Battle Authority §6; CR-02. |
| `BA-FX-CR04-IDEMPOTENT-COMMAND-01` | `battle-fixture-003`, command `command-001`, canonical payload label `digest-A` already recorded. | Submit same command ID with same payload, then same ID with `digest-B`. | Same ID/digest-A returns existing status; same ID/digest-B rejected as idempotency conflict; no second mutation. | Battle Authority §5; CR-04. |
| `BA-FX-CR04-SEQUENCE-01` | Participant `participant-A` has accepted client sequence 5 and command `command-005`. | Submit exact retry (5/same ID/same digest), 5/different ID, 4/older ID, and concurrent 6 submissions. | Exact retry returns prior result; conflicting sequence and stale sequence rejected; only one concurrent advancement to 6 accepted. | Battle Authority §5 BA-05; CR-04. |
| `BA-FX-CR06-RESULT-COMMIT-01` | Sealed eligible result `result-001`, `battle-fixture-004`, digest `result-digest-A`, profile target `profile-A`; no prior commit. | Submit two concurrent identical commits, then same result ID with digest B. | One durable reward application at most; identical retry returns existing commit; conflicting digest rejected. | Battle Authority §12; persistence §15; CR-06. |
| `BA-FX-CR07-PINNED-VERSION-01` | Battle admitted with simulator/adaptor/rules/data bundle `version-set-V1`; a new deployment offers `version-set-V2`. | Resume the V1 battle after V2 deployment. | Resume only with compatible pinned V1 components or explicit safe-abort policy; never mix versions silently. | Battle Authority §§4, 10; CR-07. |
| `BA-FX-CR08-OUTBOX-REPLAY-01` | Durable ordered events `event-001` through `event-003`; consumer cursor acknowledges `event-001`. | Drop acknowledgement for `event-002`, restart publisher, redeliver `event-002` and `event-003`, including duplicate `event-002`. | Publisher resumes from durable cursor; consumer applies each stable event ID once and advances in order; battle snapshot remains authoritative. | Battle Authority §§6, 11; CR-08. |
| `BA-FX-CR10-EXPIRY-RESULT-RACE-01` | Battle state version 20; competing conditional operations request `EXPIRED` and `RESULT_PENDING`. | Execute both transitions concurrently. | Exactly one transition wins. If EXPIRED wins, no reward commit; if RESULT_PENDING wins, the sealed result remains recoverable and cannot be invalidated by later lease expiry. | Battle Authority §3 and §12.1; CR-10. |
| `BA-FX-CR09-OBSERVATION-PROJECTION-01` | Internal state includes public fields, hidden opponent choice, hidden team member, RNG state and internal metadata. | Build participant-A and default opponent-AI projections. | Each projection contains only its explicitly allowed fields; hidden choices, hidden team data, RNG seed/state and internal metadata are absent. | Battle Authority §9; B5 §§1.4, 8.2, 10. |

**Protocol fixture limitations:** the records above define stable synthetic preconditions and expected outcomes, not executable test code. Actual payload schemas, canonical serialization, digest algorithms, storage transaction boundaries, fencing primitive, outbox transport and recovery worker remain technology decisions. Concurrency, crash, RNG and security fault injection remain P5-only and require separate GO.

**V1.4 status:** core protocol fixture identifiers now cover the main CR-01/02/04/06/07/08/09/10 case families. This improves documentary reproducibility but does not prove any implementation behavior. No tests were executed.


## 11. Addendum V1.5 — RNG restore and server-side action validation

| Fixture ID | Synthetic preconditions | Action / fault | Expected result | Contract source |
|---|---|---|---|---|
| `BA-FX-CR03-RNG-RESTORE-01` | `battle-fixture-005` snapshot contains opaque RNG algorithm/version `rng-version-1` and state token `rng-state-A`; the journal proves no draw for `command-001` has yet been committed. | Resolve `command-001`, persist the resulting RNG state, simulate loss before acknowledgement, restore the prior durable snapshot/journal boundary and retry the same command. | The restored execution uses the pinned RNG version and exact state; the accepted command is resolved once; no extra draw is consumed on retry. If the selected simulator cannot serialize/restore the RNG state exactly, the session must not be resumed as if deterministic recovery were proven. | Battle Authority §7; CR-03. RNG algorithm and actual state serialization remain simulator-specific P5 proof. |
| `BA-FX-CR05-ILLEGAL-ACTION-01` | `battle-fixture-006` is ACTIVE but the participant's decision window is closed; a second fixture state contains a move/target combination explicitly illegal under its pinned ruleset. | Submit an out-of-window command and an illegal move/target command. | Both are rejected with typed errors; battle state, sequence, PP, inventory, RNG and rewards remain unchanged. | Battle Authority §§5, 8; CR-05. Concrete move/target fixture must be drawn from approved B1–B8 data, not invented. |

**V1.5 status:** CR-03 and CR-05 now have synthetic protocol fixture IDs. This does not prove the candidate simulator's RNG capabilities or complete rule legality. No tests were executed.


## 12. Addendum V1.6 — B1 encounter formats and Dominant restrictions

**Source:** B1 `docs/battle/GEN9_ADVENTURE_BATTLE_FORMATS_AND_ENCOUNTER_RULES_PROPOSAL.md`, blob SHA `f9d3536d9bffff53faf430e62a279f0658bfb5d9`.

| Fixture ID | Preconditions | Action | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B1-SINGLE-DEFAULT-01` | Encounter declares ordinary single battle; both sides have valid teams. | Admit battle and initialize active slots. | One active Pokémon per side; no automatic team preview or competitive selection rules. | B1 §§2, 3, 6. |
| `BA-FX-B1-DOUBLE-EXPLICIT-01` | Encounter explicitly declares double battle; both sides have valid teams. | Admit and initialize active slots. | Two active Pokémon per side; double rules are not enabled merely because multiple trainers/participants exist. | B1 §§2–3. |
| `BA-FX-B1-PRIMA-3V3-SELECT-01` | Prima Arena special 3v3 encounter; player party has six available members; champion encounter data supplies six members. | Player selects exactly three of six; champion selection routine selects three of its six. | Only selected three on each side can battle; player's three unselected Pokémon cannot be called as replacements; triple is not enabled as a general adventure format. | B1 §6.1. Champion roster values remain content data. |
| `BA-FX-B1-DOMINANT-RESTRICTIONS-01` | Dominant encounter with a Dominant and optional ally. | Attempt capture, healing item and each major status on Dominant; attempt status on ally. | Capture and healing blocked; Dominant immune to paralysis, burn, freeze, sleep and poison/toxic; ally does not inherit this immunity. | B1 §5.5. |
| `BA-FX-B1-DOMINANT-THRESHOLD-01` | Dominant starts above 50% HP; its encounter data defines one or more stat stages to raise. | Reduce HP to exactly 50% or below; heal above 50%; cross threshold again. | Stat boost fires once on first crossing to 50% or below and never repeats in the same battle. Exact stat list is supplied by encounter data, not invented in this fixture. | B1 §5.5; exact stat list is owner scenario/content data. |
| `BA-FX-B1-DOMINANT-ALLY-ENTRY-BLOCKED` | Dominant has an allied wild Pokémon; technical entry mode not yet selected. | Attempt to assert a delayed-entry event. | No expected timing is asserted until the architecture decision selects delayed entry or both-at-start fallback. | B1 §5.4; implementation-mode decision pending technical feasibility. |

**V1.6 status:** core B1 format and Dominant restriction fixtures are documented. The 3v3 selection fixture uses only party-slot positions, not fabricated species or trainer teams. Dominant boost target stats and ally-entry timing remain explicit data/technical dependencies. No tests were executed.


## 13. Addendum V1.7 — B2 lifecycle boundaries and B3 item-family fixtures

**Source versions:** B2 `docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md` blob `e73608854120bb250fa1eb7d7e9fafe0c6858382`; B3 `docs/battle/GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md` blob `c48e1d7e97348afeae7d41b91fe0f948b6f6d727`.

### 13.1 B2 — encounter lifecycle and campaign-state boundaries

These cases deliberately test the documented lifecycle boundaries, not an invented tactical turn order. The exact turn scheduler and animation/event sequencing remain engine-independent contracts to be specified separately.

| Fixture ID | Preconditions | Action / transition | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B2-ENCOUNTER-PRIORITY-01` | A battle encounter is being prepared; a higher-priority event interrupts before battle begins. | Dispatch the higher-priority event. | Pending battle preparation is cancelled; the priority event starts; no partially initialized battle is persisted. | Explicit B2 §2. |
| `BA-FX-B2-ESCAPE-RESTRICTION-01` | Prepare one ordinary wild encounter and one trainer/Dominant/boss/temple-guardian encounter. | Request ordinary flee in each encounter. | Flee may be evaluated only in the ordinary wild encounter; it is rejected for the restricted encounter categories and any scenario-locked encounter. | Explicit B2 §3 and §9. |
| `BA-FX-B2-CAPTURE-TERMINAL-01` | Capture is allowed in a wild battle and the target capture succeeds. | Commit successful capture. | Battle ends immediately; captured Pokémon goes to party if a slot exists, otherwise PC; player may choose a party replacement and the replaced Pokémon goes to PC. | Explicit B2 §4.2–4.3. |
| `BA-FX-B2-WIN-RETURN-01` | A wild or trainer battle is won. | Finalize victory and return to exploration. | Protagonist returns to the battle-start location; persistent Pokémon HP/PP/status values remain as specified; battle-only effects end. | Explicit B2 §§7.1, 11. |
| `BA-FX-B2-DEFEAT-RETURN-01` | Player's entire party is knocked out. | Finalize defeat. | Protagonist returns to the city near a healer; healing costs Poképièces if sufficient funds exist, otherwise is free. | Explicit B2 §8. |
| `BA-FX-B2-MANUAL-SAVE-BLOCK-01` | Battle active, or important event active. | Request manual save. | Manual save is unavailable; no partial campaign write is accepted. | Explicit B2 §12.1. |
| `BA-FX-B2-AUTOSAVE-STABLE-ONLY-01` | Game is outside battle and outside important event at a stable point; separately, an encounter is half-initialized or an event is in progress. | Trigger automatic safety-save policy. | Stable exploration state may be saved; in-progress encounter/event state must not be committed as a stable save. Exact trigger frequency remains technical. | Explicit B2 §12.2. |
| `BA-FX-B2-CAMPAIGN-PERSISTENCE-SET-01` | Stable campaign state contains story flags, party/PC, HP/PP/status, inventory/currency, trainer level/XP, location, quests and defeated-trainer flags. | Save and restore the campaign. | All listed persistent fields are preserved; no battle-only temporary effect is restored as a campaign effect. | Explicit B2 §11–12.3. Serialization format/recovery remain technical. |

### 13.2 B3 — item-family action and target fixtures

| Fixture ID | Preconditions | Action | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B3-HP-RESTORE-50-01` | Target has 10/100 HP; Eau Fraîche is in bag. | Use Eau Fraîche on target. | Target reaches 60/100 HP; item consumed; acting Pokémon's action consumed. | B3 §11.1; +50 HP reference value. |
| `BA-FX-B3-HP-RESTORE-CAP-01` | Target has 90/100 HP; Limonade is in bag. | Use Limonade (+80 HP). | Target reaches 100/100 HP, not 170; item consumed; action consumed. | B3 §3 and §11.1. |
| `BA-FX-B3-REVIVE-01` | Target Pokémon is K.-O.; Rappel is in bag. | Use Rappel. | Target is revived with half its maximum HP; item and acting action consumed. | B3 §5 / §11.1. |
| `BA-FX-B3-REVIVE-INVALID-01` | Target is not K.-O.; Rappel is in bag. | Attempt to use Rappel. | No effect; item not consumed and acting action not lost. | B3 §2 and §5. |
| `BA-FX-B3-PP-RESTORE-01` | Target move has 0/10 PP; Huile is in bag. | Use Huile on that move. | Move reaches 10/10 PP; item and acting action consumed. | B3 §4 / §11.1. |
| `BA-FX-B3-PP-NO-EFFECT-01` | All target moves are already at maximum PP. | Attempt a PP-restoration item. | No effect; item not consumed and acting action not lost. | B3 §2 and §4. |
| `BA-FX-B3-STATUS-REMEDY-01` | Target is poisoned; Antidote is in bag. | Use Antidote. | Poison is removed; item and acting action consumed. | B3 §6 / §11.1. |
| `BA-FX-B3-STAT-BOOST-01` | Target is below the relevant battle-stage cap; Attaque + is in bag. | Use Attaque +. | Target's Attack rises by one stage; item and acting action consumed; normal stage limits apply. | B3 §7 / §11.1. |
| `BA-FX-B3-TEAM-GUARD-01` | Team is eligible for stat-drop protection; Défense Spéc. is in bag. | Use the item. | Team receives protection against stat reductions for five turns; item and acting action consumed. | B3 §7 / §11.1. |
| `BA-FX-B3-WILD-ESCAPE-ITEM-01` | Ordinary wild encounter; Poké Poupée is in bag. | Use the escape item. | Wild battle ends by guaranteed escape under Gen V reference; item consumed. | B3 §8 and §11.1. |
| `BA-FX-B3-RESTRICTED-ESCAPE-ITEM-01` | Trainer, Dominant, boss, temple guardian or scenario-locked encounter. | Use Poké Poupée / Queue Skitty / Poképlumet. | Escape is rejected; item not consumed; encounter restrictions cannot be bypassed by an item. | B2 §3/§9; B3 §8/§11.1. |
| `BA-FX-B3-SACRED-ASH-BLOCK-01` | Cendre Sacrée is in bag during battle. | Open item action list and attempt to select it. | It is not offered as a battle item; its reference use is outside combat. | B3 §5 and §11.1. |

All these B3 cases are reference-effect fixtures. The final Sunset Arise item availability, friendship penalties, prices and content placement remain separate inventory decisions. The exact multi-action resolution schedule in a double battle follows B3 §2 and the battle-format contract; this pack does not invent a new initiative order.

**V1.7 status:** B2 now has a broader set of lifecycle/persistence boundary fixtures; B3 has representative numeric fixtures across HP, revive, PP, status, stat boost, team guard, escape and excluded items. This is not exhaustive coverage of every catalogued item or every turn sequence. No tests were executed.


## 14. Addendum V1.8 — B8 transformation-state and timing fixtures

**Source:** `docs/battle/FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md`, blob SHA `d84530d52a5b47e14930fe326d447d34a4223eaa`.

| Fixture ID | Preconditions | Action | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B8-MEGA-POST-EVENT-ONCE-01` | A valid Mega Evolution changes the active Pokémon's form and ability; a post-Mega listener is registered. | Resolve Mega activation and process transformation events. | New ability activation follows its own timing; global `onAnyAfterMega` is emitted exactly once; neither animation frames nor ordinary form changes emit it. | Explicit B8 §§3.1, 3.5. |
| `BA-FX-B8-PRIMAL-NO-POST-MEGA-01` | Kyogre or Groudon enters with the corresponding Orb. | Apply Primal Reversion. | Primal ability activates under its entry timing; `onAnyAfterMega` is not emitted; no Mega-use counter is consumed. | Explicit B8 §§3.1, 3.5. |
| `BA-FX-B8-MEGA-KEEP-STATUS-01` | Active Pokémon has a major status, volatile status and toxic counter before Mega Evolution. | Mega Evolve without leaving the field. | Existing status, volatile state and toxic progression are not reset merely by transformation; no artificial switch-out cleanup occurs. | Explicit B8 §3.3. |
| `BA-FX-B8-MEGA-ENTRY-HAZARD-01` | Active Pokémon is already on field and eligible to Mega Evolve; entry hazards are present. | Mega Evolve. | Entry hazards are not applied again because Mega Evolution is not a new switch-in. | Explicit B8 §3.3. |
| `BA-FX-B8-PRIMAL-ENTRY-HAZARD-ORDER-01` | Kyogre/Groudon with Orb is about to enter while entry hazards are present. | Resolve entry. | Entry hazards resolve before automatic Primal Reversion and its weather ability, following the documented Gen VI timing. | Explicit B8 §3.3. |
| `BA-FX-B8-MEGA-KO-RESET-01` | A Pokémon has Mega Evolved and is later knocked out. | Revive and return it to the field during the same battle. | It returns in its ordinary form; the Mega form ended on knockout. | Explicit B8 §3.5. |
| `BA-FX-B8-PRIMAL-KO-PERSIST-01` | Kyogre/Groudon has undergone Primal Reversion and is later knocked out. | Revive and return it to the field during the same battle. | It retains its Primal form and associated ability for the remainder of the battle. | Explicit B8 §3.5. |
| `BA-FX-B8-TRANSFORMED-MEGA-BLOCK-01` | Pokémon is currently under Transform/Imposter, even if its copied target is Mega-compatible and appears to hold the corresponding stone. | Request Mega Evolution. | Reject; a transformed copy cannot Mega Evolve as its own species. | Explicit B8 §3.4. |
| `BA-FX-B8-ORDINARY-FORM-NO-MEGA-COUNTER-01` | An eligible species performs an ordinary form change via its ability, move or weather condition. | Resolve the ordinary form change. | Apply only the species-specific form update; do not play Mega animation, emit post-Mega event or consume the trainer's Mega activation. | Explicit B8 §§4–5. |
| `BA-FX-B8-ZA-MEGA-RULE-EXCLUDED-01` | Content references a Mega Z form introduced in Legends: Z-A, but no separate owner-approved ruleset has replaced the classic rules. | Resolve its activation. | If the form is included by content, it still follows Sunset Arise's classic single-Mega-per-trainer rule; do not import Z-A gauge, duration, repeated activations or action cadence. | Explicit B8 §3.5 and B7. |

These fixtures cover state/timing boundaries, not the complete species-form catalogue, move-specific mechanics, every ability interaction or actual Showdown compatibility. They must be expanded if the final Pokédex includes additional forms with bespoke conditions. No tests were executed.

**V1.8 status:** B8 now has representative transformation-state, event, entry-hazard, fainting, Transform and Z-A-rule-boundary fixtures. Full species/form matrix coverage and simulator compatibility remain open.



## 16. Addendum V1.10 — B2 encounter/capture boundaries and B3 expanded item coverage

**Source versions rechecked:** B2 `docs/battle/GEN9_ADVENTURE_BATTLE_FLOW_AND_SAVE_STATE.md`, blob SHA `e73608854120bb250fa1eb7d7e9fafe0c6858382`; B3 `docs/battle/GEN9_ADVENTURE_BAG_AND_BATTLE_ITEM_USE.md`, blob SHA `c48e1d7e97348afeae7d41b91fe0f948b6f6d727`. Both source blobs match the manifest already recorded in §7.

### 16.1 B2 — encounter triggers, capture failure and special outcomes

| Fixture ID | Preconditions | Action / transition | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B2-GRASS-TRIGGER-01` | Protagonist enters a configured tall-grass encounter zone; its encounter table is distinct from the visible-overworld species set. | Resolve the grass contact encounter. | A grass encounter may begin from the grass encounter table; species reserved for visible map encounters are not silently duplicated into that zone's grass table. | B2 §1.1; concrete species/table values remain P3 content. |
| `BA-FX-B2-VISIBLE-CONTACT-01` | A configured visible wild Pokémon is moving on the map and its encounter collider is active. | Protagonist contacts that Pokémon. | A battle begins from the visible encounter assignment; merely sharing the map does not replace the documented contact trigger. Direct capture remains a separate non-battle action. | B2 §§1.2 and 5; map/collider implementation remains technical. |
| `BA-FX-B2-TRAINER-DETECTION-01` | A placed trainer has a configured detection/vision zone. | Protagonist enters that zone. | Trainer detects and approaches the protagonist, then starts the trainer battle. Exact detection distance, movement and animation timing remain map/encounter data. | B2 §1.3; numerical zone values are not specified. |
| `BA-FX-B2-DOMINANT-INTERACTION-01` | A Dominant is present on the map; no interaction has yet been accepted. | Protagonist approaches without interacting, then performs the direct interaction. | Contact/vision alone does not start the Dominant battle; the battle begins only after direct player interaction. | B2 §1.4. |
| `BA-FX-B2-CAPTURE-FAIL-CONSUME-01` | A wild target is capturable; at least one Poké Ball is in inventory. | Capture attempt fails. | Exactly one Poké Ball is consumed; the battle continues and a later attempt may be made when the turn flow permits. | B2 §4.2; capture probability details remain B6. |
| `BA-FX-B2-NO-BALL-ESCAPE-01` | Wild target is capturable, but inventory contains no Poké Balls; ordinary flee is allowed. | Open capture action, then choose flee. | No capture attempt is possible without a Ball; the player is not forced to defeat the target and may flee when the encounter permits it. | B2 §4.2. |
| `BA-FX-B2-CAPTURE-FORBIDDEN-01` | Encounter target belongs to a trainer, or is a Dominant, boss or temple guardian. | Attempt a Poké Ball capture. | Reject capture; no Ball is consumed for an invalid prohibited target. | B2 §4.4 and B3 §9–10; Dominant restrictions also B1. |
| `BA-FX-B2-TIE-LOSE-01` | Battle resolves to an equality, including a simultaneous knockout. | Finalize the terminal result. | The protagonist is recorded as the loser; client input cannot override the authoritative outcome. | B2 §9. |
| `BA-FX-B2-BOSS-GUARDIAN-RESTRICTIONS-01` | Boss/temple-guardian encounter is configured; highest player-team level is N. | Admit encounter and attempt capture, flee and each major status. | Opponent Pokémon level is `min(100,N+20)`; capture and flee are rejected; paralysis, burn, freeze, sleep, poison and toxic are ineffective against these opponents. | B2 §§3, 4.4, 10; encounter-specific teams/parameters remain content data. |
| `BA-FX-B2-WILD-REMOVAL-AND-PERSISTENCE-01` | A wild Pokémon is defeated or captured; party members have modified HP/PP and persistent status. | Return to exploration and inspect campaign state. | Defeated/captured wild target is removed from the current encounter; Pokémon HP, PP and persistent statuses remain; battle-only effects end. | B2 §11. |

These fixtures intentionally do not invent exact grass encounter tables, vision-zone dimensions, trainer approach timing, map collision details, or a full tactical turn scheduler. Those values are absent from B2 or belong to P3/engine design.

### 16.2 B3 — expanded exact item-effect and action fixtures

| Fixture ID | Preconditions | Action | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B3-MAX-RESTORE-01` | Target has missing HP; Potion Max is in the bag. | Use Potion Max. | Target reaches maximum HP; item and acting Pokémon's action are consumed. | B3 §§3 and 11.1. |
| `BA-FX-B3-FULL-RESTORE-01` | Target has missing HP and a major status; Guérison is in the bag. | Use Guérison. | Target reaches maximum HP and its major status is cured; item and action are consumed. | B3 §§3, 6 and 11.1. |
| `BA-FX-B3-MAX-PP-ONE-MOVE-01` | One selected move has missing PP; Huile Max is in the bag. | Use Huile Max on that move. | Selected move reaches its PP maximum and does not exceed it; item and action are consumed. | B3 §§4 and 11.1. |
| `BA-FX-B3-ELIXIR-ALL-MOVES-01` | Multiple moves on the target have missing PP; Élixir is in the bag. | Use Élixir. | Each move recovers up to 10 PP, independently capped at its maximum; item and action are consumed. | B3 §§4 and 11.1. |
| `BA-FX-B3-MAX-ELIXIR-01` | One or more moves have missing PP; Élixir Max is in the bag. | Use Élixir Max. | All moves on the target reach their PP maxima; item and action are consumed. | B3 §§4 and 11.1. |
| `BA-FX-B3-MAX-REVIVE-01` | Target is K.-O.; Rappel Max is in the bag. | Use Rappel Max. | Target is revived at maximum HP; item and action are consumed. | B3 §§5 and 11.1. |
| `BA-FX-B3-HERB-REVIVE-01` | Target is K.-O.; Herbe Rappel is in the bag. | Use Herbe Rappel. | Target is revived at maximum HP; item and action are consumed. Any friendship penalty applies only if the project retains the friendship system. | B3 §§5 and 11.1; friendship system remains conditional. |
| `BA-FX-B3-CONFUSION-REMEDY-01` | Target is confused; Total Soin (or another explicitly listed confusion-curing item) is in the bag. | Use the remedy. | Confusion and any other conditions covered by that item's stated effect are cured; unrelated volatile effects are not implicitly removed. | B3 §6. |
| `BA-FX-B3-CRITICAL-BOOST-01` | Target is below the applicable critical-hit stage cap; Muscle + is in the bag. | Use Muscle +. | Critical-hit ratio rises by one stage subject to normal battle-stage limits; item and action are consumed. | B3 §§7 and 11.1. |
| `BA-FX-B3-ACCURACY-BOOST-01` | Target is below the accuracy stage cap; Précision + is in the bag. | Use Précision +. | Accuracy rises by one stage subject to normal stage limits; item and action are consumed. | B3 §§7 and 11.1. |
| `BA-FX-B3-STAT-BOOST-CAP-NO-EFFECT-01` | Target's selected stat or critical-hit stage is already at its applicable maximum. | Attempt the corresponding X item. | If the item cannot produce any applicable effect, it is not consumed and the acting Pokémon does not lose its action. | B3 §§2 and 7. |
| `BA-FX-B3-BENCH-TARGET-01` | A living reserve Pokémon is not currently active; an applicable item is in the bag. | Select that reserve Pokémon as the target. | A compatible team member may be targeted even when it is not currently on the field; the target's state must still satisfy the item's conditions. | B3 §2. |
| `BA-FX-B3-ITEM-BEFORE-ATTACKS-01` | A legal item action and one or more attacks are queued for the same turn. | Resolve the turn. | Item effect resolves before attacks; the acting Pokémon's item action replaces its own attack for that turn. No new initiative order between other actions is inferred. | B3 §2. |
| `BA-FX-B3-ITEM-FAMILY-EXCLUSIONS-01` | Bag includes an item that is outside the battle-use catalogue (for example a key item, flute, Miracle Shooter item or Cendre Sacrée). | Build the battle action list. | Excluded items are not offered as battle actions; opening the bag does not make them usable. Poké Balls and held berries remain governed by their separate specifications. | B3 §§1, 5, 11.1. |

The B3 fixtures now cover each documented action family and additional named effects, but do not claim that every individual inventory entry is approved for distribution in Sunset Arise. The final item availability, quantities, prices, friendship-system decision and any project-specific value changes remain outside this fixture pack.

**V1.10 status:** B2 encounter triggers, capture failure/prohibition, tie result, boss/guardian restrictions and post-battle persistence have source-derived documentary fixtures. B3 has expanded exact-item and family fixtures for HP, PP, revive, status/confusion, battle-stage boosts, targeting, action timing and exclusions. This remains partial CR-10 documentary coverage; no tests were executed.



## 17. Addendum V1.11 — B7/B8 transformation interaction fixtures

**Sources rechecked against the source manifest:**

| Source | Repository path | Blob SHA |
|---|---|---|
| B7 — Mega Evolution | `docs/battle/GEN9_MEGA_EVOLUTION_FUNCTIONAL_SPECIFICATION.md` | `e7df55c3abb15b5d6c986fa44e86500538db9639` |
| B7 — Primal Reversion | `docs/battle/PRIMAL_REVERSION_FUNCTIONAL_SPECIFICATION.md` | `bdee3e41fe5301b422c02ed749dba92ac9cef5dd` |
| B8 — Form/transformation compatibility | `docs/battle/FORME_TRANSFORMATION_COMPATIBILITY_MATRIX.md` | `d84530d52a5b47e14930fe326d447d34a4223eaa` |

The three source blobs match the SHAs already recorded in §9. No new species or regional availability is inferred.

### 17.1 B7 — Mega Evolution activation and state boundaries

| Fixture ID | Preconditions | Action | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B7-MEGA-DEVICE-MISSING-01` | Pokémon and held Mega Stone are compatible, but trainer has no active Key Stone device. | Request Mega Evolution. | Reject; no form mutation, animation or Mega-use consumption. | B7 §§2.3–2.4. |
| `BA-FX-B7-MEGA-GEM-WRONG-01` | Trainer has an active device; active Pokémon holds a Mega Stone for a different form/species. | Request Mega Evolution. | Reject; eligibility is checked against the exact species/form-to-stone mapping, not a generic “has a Mega Stone” flag. | B7 §§2–2.1 and B8 §6.1. |
| `BA-FX-B7-MEGA-ENCOUNTER-DISABLED-01` | Trainer and Pokémon otherwise satisfy all Mega conditions; encounter data explicitly disables Mega Evolution. | Request Mega Evolution. | Reject for the encounter; no state or use counter changes. | B7 §2.3 and §3. |
| `BA-FX-B7-MEGA-SPEED-ORDER-01` | Mega-capable active Pokémon has a selected legal attack; the Mega form has a different Speed stat from its base form. | Resolve Mega activation and the same-turn action order. | Mega transformation resolves before attacks; the Pokémon still executes its selected attack; the Mega form's Speed is used for the turn's action order under the adopted Gen VII reference. | B7 §§3 and 4.1; B8 §3.4. |
| `BA-FX-B7-MEGA-INSTANCE-PRESERVE-01` | Pokémon has non-default current HP, PP, level, IVs, EVs, nature and in-battle stat stages. | Mega Evolve. | Preserve individual attributes, current/max HP, PP and existing stat stages; recalculate derived stats from the exact Mega base-stat record; do not apply a generic +100-stat formula. | B7 §§4 and 4.1. |
| `BA-FX-B7-MEGA-GEM-PROTECT-01` | A compatible Mega Stone is held by its eligible Pokémon. | Apply ordinary item-removal, transfer or consumption effects. | The compatible Mega Stone remains protected and is not removed, transferred, exchanged or consumed by ordinary item-manipulation effects. | B7 §4.2 and B8 §3.2. |
| `BA-FX-B7-MEGA-STATUS-ACTION-01` | Eligible active Pokémon has a major status or volatile status but has a legal action selected. | Request Mega Evolution. | Status/volatile condition alone does not block Mega Evolution; the condition may still prevent the subsequent attack. Transformation does not cure or reset that condition. | B7 §7.1 and B8 §3.3–3.5. |
| `BA-FX-B7-MEGA-FREEFALL-BLOCK-01` | Eligible Pokémon is in the airborne phase of Sky Drop / Chute Libre. | Request Mega Evolution. | Reject while the Pokémon is in that state; no Mega-use consumption. | B7 §7.1 and B8 §3.5. |
| `BA-FX-B7-MEGA-ANIMATION-ONCE-01` | A valid Mega request is accepted; animation may be played, skipped or accelerated. | Process the transformation and visual sequence. | Mechanical form/stat/type/ability changes and post-Mega event are committed once only; skipping frames or replaying presentation cannot reapply mechanics. | B7 §§5.2 and 7; B8 §§3.1 and 3.5. |

### 17.2 B7 — Primal Reversion entry and independence

| Fixture ID | Preconditions | Action | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B7-PRIMAL-ORB-MISMATCH-01` | Kyogre holds Red Orb, or Groudon holds Blue Orb. | Pokémon enters battle. | No Primal Reversion occurs; only the exact species/orb pair is valid. | Primal §2. |
| `BA-FX-B7-PRIMAL-ENTRY-HAZARD-01` | Kyogre with Blue Orb or Groudon with Red Orb is about to enter while entry hazards are active. | Resolve the entry sequence. | Entry hazards resolve before automatic Primal Reversion; the Primal weather ability follows the documented entry timing. | Primal §3 and B8 §3.3. |
| `BA-FX-B7-PRIMAL-NO-MEGA-COUNTER-01` | Trainer has already used its one Mega activation; Kyogre/Groudon with its correct Orb enters later. | Resolve the Primal trigger. | Primal Reversion still occurs automatically and does not consume or depend on the Mega activation counter. | Primal §§3–4 and B8 §§2–3. |

### 17.3 B8 — weather, events and state-layer compatibility

| Fixture ID | Preconditions | Action | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B8-PRIMAL-WEATHER-REPLACE-01` | Two or more of Primordial Sea, Desolate Land and Delta Stream are eligible to activate during the same battle. | Resolve their ability activations in the actual battle order. | The later eligible special-weather activation replaces the previous special weather; the active weather is not fixed by team-slot order. | B8 §§3 and 3.1. |
| `BA-FX-B8-WEATHER-ORDER-01` | Multiple weather-setting abilities activate on a simultaneous entry; Speed values and Trick Room state are known. | Resolve ability activation order. | Use the documented ability order (normally faster first, slower first under Trick Room); the last eligible special-weather activation determines the active special weather. | B8 §3.1. |
| `BA-FX-B8-ORDINARY-WEATHER-NO-OVERRIDE-01` | Primordial Sea, Desolate Land or Delta Stream is active. | An ordinary weather move/ability attempts to replace it. | Ordinary weather does not replace the active special weather; only the documented competing special-weather effects can replace one another. | B8 §3 and §3.1. |
| `BA-FX-B8-POST-MEGA-REACTION-ONCE-01` | A Mega transformation occurs while one or more eligible post-Mega reactions are pending. | Resolve the accepted Mega transformation and event dispatch. | `onAnyAfterMega` is emitted exactly once; eligible reactions resolve according to their own conditions; visual animation steps do not emit additional events. | B8 §§3.1–3.2. |
| `BA-FX-B8-STATE-LAYERS-PERSIST-01` | Pokémon has a major status, volatile state, side condition, position condition, weather or terrain with remaining duration. | Mega Evolve or undergo Primal Reversion without switching out. | Existing Pokémon-, position-, side- and field-level states remain; their timers/normal triggers continue; transformation alone does not clean, renew or replay them. | B8 §3.3. |
| `BA-FX-B8-ORDINARY-FORM-ISOLATION-01` | A species with an ordinary form-changing ability/move/weather condition is included in the roster. | Resolve its ordinary form change. | Apply only its canonical form change; do not emit `onAnyAfterMega`, play the Mega animation or consume the trainer's Mega activation. | B8 §§3.1, 4 and 5. |
| `BA-FX-B8-FORM-STACK-REJECT-01` | A Pokémon already has one major temporary transformation; another transformation is requested but no explicit species-specific compatibility rule permits stacking. | Attempt to apply the second transformation. | Reject the unsupported combination rather than stacking incompatible form data or overwriting the active form arbitrarily. | B8 §5. |
| `BA-FX-B8-RELAY-NO-FORM-TRANSFER-01` | A Mega- or Primal-transformed Pokémon uses Baton Pass / Relais. | Resolve the replacement. | Transfer only the stat stages and volatile states defined by Baton Pass; do not transfer the Mega/Primal form, its transformation identity or non-transferable type/ability changes. | B8 §3.4. |
| `BA-FX-B8-TWO-TURN-STATE-PRESERVE-01` | Pokémon has a valid charge/preparation phase for a two-turn move and may legally Mega Evolve. | Mega Evolve, then resolve the move's next phase. | Transformation does not erase or restart the charge state; the next phase uses the active form's data at its own resolution point. | B8 §3.4. |
| `BA-FX-B8-MEGAZ-CLASSIC-01` | A Mega Z form is explicitly included by content and all classic Mega conditions are satisfied. | Activate it under Sunset Arise's rules. | Use the classic one-Mega-per-trainer rule; do not import Z-A Mega Force gauge, limited duration, repeated activation or Z-A action cadence. | B8 §3.5 and B7 §2.1. |

These fixtures extend the interaction matrix. The repository already contains a 97-row technical Mega-form catalogue and a 92-item Mega Stone catalogue with explicit form mappings. Those are reference datasets, not an approved Sunset Arise roster. Their known unresolved points (five unconfirmed Z-A talents, the Meowstic-female technical duplicate, the Mega Starmie source-profile split, official French names, 45 missing Z-A icon pairs and asset/legal/runtime checks) are covered by pack §19 and must remain visible.

**V1.11 status:** representative B7/B8 interaction coverage now includes activation prerequisites, same-turn action order, state preservation, object protection, weather priority, post-Mega event isolation, Primal independence, ordinary form changes, transformation stacking, Baton Pass, two-turn moves and Mega Z exclusions. Validation of the existing per-form catalogues, roster availability, 5 talent gaps, 45 missing icon pairs, asset rights and runtime simulator compatibility remain open. No tests were executed.



## 18. Addendum V1.12 — B4 EXP chronology and Multi Exp reference vectors

**Source:** B4 `docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md`, blob SHA `cbf189e05fca095cbce7ca4c7dbe570b1b4f7e8c` (rechecked; unchanged).

| Fixture ID | Preconditions | Action / sequence | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B4-LATE-ENTRY-NO-RETROACTIVE-01` | Pokémon C has never entered the field before knockout K1; it enters only after K1 has been resolved. | Award K1 EXP, then send C into battle before K2. | C receives no retroactive EXP for K1; C is a participant for later knockouts where it remains eligible. | B4 §2.2.1 proposal and §2.2.2; retain as conditional until owner confirms the chronology interpretation. |
| `BA-FX-B4-SWITCHED-KO-AUTHOR-01` | Pokémon A participated, was switched out, and remains non-fainted when it is credited as the Pokémon that caused the opponent's knockout; other party members remain reserves. | Resolve the EXP award for that knockout. | A remains an eligible participant; its final individual EXP is the reference X for the single 60% reserve envelope. The reserve envelope is not based on the currently active Pokémon merely because it is on the field. | B4 §2.2 example and §2.2.1; principle source-derived, arithmetic allocation remains conditional. |
| `BA-FX-B4-MULTIEXP-OFF-GENV-01` | Zekrom level 62 is defeated; three admissible participants are level 55; Multi Exp is disabled; no personal multipliers apply. | Calculate the Gen V reference distribution. | Each of the three participants receives 1,446 EXP; no reserve envelope is created. | B4 §§2.2.1, 2.2.2 and 2.4; source numeric vector. |
| `BA-FX-B4-MULTIEXP-ON-S1-01` | Same Zekrom level-62 / level-55 vector; Multi Exp enabled; three admissible participants and three eligible reserves. | Calculate each participant individually with proposed `s=1`, then calculate the reserve envelope. | Conditional proposal: each participant receives 4,339 EXP; the reserve envelope is 2,603 EXP and each of three reserves receives 867 EXP, with 2 EXP left undistributed. | B4 §2.2.1; explicitly conditional on owner approval of `s=1`, floor allocation and remainder handling. |
| `BA-FX-B4-SEQUENTIAL-KO-LEVEL-UP-01` | One action causes multiple opposing knockouts; the EXP from the first resolved knockout is sufficient to raise a participant's level. | Resolve the knockouts sequentially and calculate the next award after the level-up. | The participant's newly reached level is used for the next knockout's EXP calculation; awards are not calculated from one frozen pre-sequence level. | B4 §2.1; exact numeric output depends on the selected species/level/experience thresholds and is intentionally not fabricated. |

**Conditionality guard:** the Multi Exp-off Gen V vector and the sequential-KO chronology follow explicit B4 text. The late-entry case is identified as a proposal in B4 §2.2.1. The switched-out knockout author is explicitly described as the reserve-envelope reference, but the proposed rounding/remainder policy remains owner-dependent. The Multi Exp-on `s=1` vector is not normative until the owner approves it.

**V1.12 status:** all five B4 fixture IDs referenced by BA-GAME-05/07 are now present in the pack. This corrects a catalogue-to-pack traceability gap; it does not close B4 arbitration or BA-06. No tests were executed.



## 19. Addendum V1.13 — official Mega catalogue and Mega Stone data conformance

**New sources rechecked:**

| Source | Repository path | Blob SHA |
|---|---|---|
| Official Mega forms catalogue | `docs/battle/MEGA_EVOLUTION_OFFICIAL_FORMS_CATALOG.md` | `124162cad5c7a16f169b171ef4244bd907a39930` |
| Mega Stones and Primal Orbs catalogue | `docs/battle/MEGA_STONES_AND_PRIMAL_ORBS_CATALOG.md` | `4545b74a8b9f6615057aa1cb4af4c42b5a0d2e6b` |
| Mega sprite audit | `docs/battle/MEGA_BATTLE_SPRITES_ASSET_AUDIT.md` | `f800e0d3e3daf0bd03435b1e16a838a96099c8a6` |

These files already provide the structured reference inventory. The fixtures below test its documented counts, joins and known exceptions; they do not assert that all entries are available in the Sunset Arise regional Pokédex.

### 19.1 Official catalogue counts and row identity

| Fixture ID | Preconditions / source values | Check | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B7-CATALOGUE-COUNTS-01` | Official Mega Pokédex reference after Mega Dimension: 93 entries and 87 unique species; 81 direct-access entries and 12 event/ranked-reward entries. | Reconcile the catalogue's official Pokédex counts. | Preserve all four counts as separate metrics; do not treat 93 entries as 93 species or as the Sunset Arise roster size. | Official forms catalogue §§1–2. |
| `BA-FX-B7-TECHNICAL-FORM-COUNT-01` | PokeAPI snapshot: 97 technical `is_mega` rows; the reference catalogue identifies 48 historical XY/ROSA forms and 49 technical Z-A rows, of which 48 are official profiles plus one Meowstic-female technical duplicate. | Compare official entries with technical rows. | Retain technical variants for traceability but do not inflate official-form counts; the 97 technical rows, 93 Pokédex entries and 87 species are different units. | Official forms catalogue §§1, 5.2–5.3. |
| `BA-FX-B7-MEOWSTIC-FEMALE-EXCLUDE-01` | Data contains `meowstic-male-mega` and `meowstic-female-mega`; the official Mega Pokédex lists one Mega Meowstic. | Build the official form/stone count and the runtime eligibility index. | The female row remains a technical compatibility record, not a second official Mega form or extra stone. It must not create a separate official species/form entitlement without new evidence. | Official forms catalogue §§1, 5.2, 5.4; stone catalogue §3. |
| `BA-FX-B7-ZA-TALENT-GAPS-01` | Five Z-A profiles have no confirmed talent in the reviewed Champions reference: Zygarde, Darkrai, Magearna, Magearna Original Colour and Zeraora. | Prepare their combat-form records. | Preserve the talent field as unresolved; do not infer or fabricate a talent from type, stats, appearance or strategy. A final combat profile needs an authoritative compatible source or explicit owner decision. | Official forms catalogue §§5.1 and 5.4(C). |
| `BA-FX-B7-STARMIE-DATA-PROFILE-01` | Two Mega Starmie profiles exist: classic talent-enabled profile (Attack 100 + Huge Power) and Z-A profile (Attack 140, no ability system). | Select the profile for Sunset Arise's classic battle rules with abilities. | Use the compatible classic profile 100 + Huge Power; never combine 140 Attack with Huge Power. Keep source-game provenance on the record. | Official forms catalogue §§5.2 and 5.4(B). |
| `BA-FX-B7-HISTORIC-SHOWDOWN-CROSSCHECK-01` | The 48 historical XY/ROSA Mega forms were compared against the pinned Showdown `data/pokedex.ts` commit `bbd68c4f94134dda37434b8be0590e90b29db18a`. | Compare type, six base stats and Mega ability. | The catalogue records zero divergences in those three fields for this historical group. This is a technical cross-check, not official-source certification or runtime validation. | Official forms catalogue §5.3. |

### 19.2 Mega Stone mapping and Primal Orbs

| Fixture ID | Preconditions / source values | Check | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B7-STONE-COUNT-MAPPING-01` | Item export has 92 Mega Stones across 86 species; 47 historical Mega Stones plus 45 Z-A/Mega Dimension stones. | Reconcile item IDs with the form catalogue. | Preserve 92 item records and their exact form mappings; do not infer a one-stone-per-form or one-stone-per-species relationship. | Stone catalogue §§1–3. |
| `BA-FX-B7-XY-Z-STONE-SELECT-01` | Charizard, Mewtwo and Raichu have X/Y stones; Absol, Garchomp and Lucario have dedicated Z stones. | Resolve the held stone against the active species/form. | The exact stone selects its exact form; X/Y/Z stones are not interchangeable or selected arbitrarily. | Stone catalogue §§3 and Z-A mapping; B8 §6.1. |
| `BA-FX-B7-SHARED-STONE-VARIANTS-01` | Magearna colours share Magearnite; three Tatsugiri variants share Tatsugirinite. | Resolve each variant's stone mapping and official count. | Keep the variant identity in form data while reusing the shared stone ID; do not create extra Mega Stone inventory entries for those shared mappings. | Stone catalogue §3. |
| `BA-FX-B7-FLOETTE-ZYGARDE-STONE-GATE-01` | Floettite is mapped to Floette Eternal only; Zygardite maps to the Zygarde Mega record with Complete Forme condition in Z-A. | Attempt eligibility with ordinary Floette or non-Complete Zygarde. | Reject unless the exact required form condition is met; species ID or held stone alone is insufficient. | Stone catalogue §3; B8 §6.1. |
| `BA-FX-B7-RAYQUAZA-NO-STONE-01` | Rayquaza knows Draco-Ascension normally and has an ordinary held item; no Mega Stone exists for it. | Evaluate Mega eligibility. | Apply the documented Rayquaza exception; require normally learned Draco-Ascension and do not require or invent a held Mega Stone. | B7 §§2, 7.1; stone catalogue §§1 and 3. |
| `BA-FX-B7-PRIMAL-ORB-DATA-IDENTITY-01` | PokeAPI item IDs: Red Orb 467; Blue Orb 468. | Resolve held item and entrant species. | Red Orb maps only to Groudon/Primal Groudon; Blue Orb maps only to Kyogre/Primal Kyogre. They are not Mega Stones and are not consumed. | Stone catalogue §4; Primal §2. |
| `BA-FX-B7-ROSTER-SEPARATION-01` | A form appears in the official reference catalogue, but its base species has not been approved in the Sunset Arise Pokédex. | Build the playable encounter/party eligibility list. | Do not make the form playable or capturable solely because it exists in the reference catalogue; require an explicit roster/content decision. | Official forms catalogue §§1 and 5; stone catalogue §6. |

### 19.3 Asset inventory is not runtime or rights validation

| Fixture ID | Preconditions / source values | Check | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-B7-MEGA-ICON-GAP-01` | Stone asset audit: 47/47 historical Mega Stone icons have normal/outline paths; 0/45 Z-A/Mega Dimension icons are present in those two PokeSprite directories; both Primal Orbs have normal/outline paths. | Build an asset-readiness report for the 92-item catalogue. | Report the 45 missing icon pairs explicitly; do not mark them integrated or replace them with fabricated paths. The presence of Orb icons does not prove transformation animation or runtime integration. | Stone catalogue §6.1 and IA2 P1.12 review §8–9. |

**Important catalogue correction to earlier pack wording:** the project repository already contains a 97-row official/technical Mega form catalogue and a 92-item Mega Stone catalogue with form mappings. The open work is validation and reconciliation, not creating those catalogues from scratch. The known gaps are the five unconfirmed Z-A talents, the Meowstic-female technical duplicate, the Mega Starmie source-profile split, official French-name verification, roster availability, and the 45 missing Z-A icon pairs. Rights, animation and runtime checks remain separate.

**V1.13 status:** the conformance catalogue now has source-derived fixtures for the existing Mega/stone datasets and their known exceptions. This does not close B7/B8 or BA-06: no final Sunset Arise roster is approved, five talent records remain unresolved, 45 icon pairs are absent from the audited directories, and no assets, licences or runtime behavior have been validated. No tests were executed.


## 20. Addendum V1.14 — Battle Authority source-manifest reconciliation

A fresh repository read confirmed that the current `BATTLE_AUTHORITY_DETAILED_CONTRACT.md` blob is `53554272f03110c7a9bc5fb9406f7a4f52dee8eb`. The source manifest in §2 previously retained the older contract blob `1284083d70b56e84f3c47245bcb7b1b0b0f65e17`; it now pins the current blob. The B1–B8 functional source SHAs in the manifest were independently re-fetched and remain unchanged. The B4 rule in contract §8 was checked against B4 §2.2: participant eligibility, the single 60% reserve envelope, no EXP for a fainted Pokémon on that knockout, and separate EV treatment remain aligned. Conditional floor/remainder, `s = 1`, level-100 reserve eligibility, and unattributed/simultaneous-KO cases remain owner-dependent. BA-01 is therefore already reconciled at the documentary level; this addendum corrects provenance, not gameplay rules.

No tests, POC, implementation, or runtime validation were performed.


## 21. Addendum V1.15 — B5 opponent AI information-access matrix

**Source:** B5 `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md`, blob SHA `9a4405f87b0b355f175fcf847d5c68b57ac16870` (rechecked; unchanged).  
**P2 companion:** `docs/architecture/B5_AI_INFORMATION_ACCESS_MATRIX.md`.

The matrix separates the AI's own encounter data, current visible/revealed battle state, previously revealed facts, hidden player data, unresolved commands/RNG, and optional scenario scouting. It uses an allowlist principle: access to an authoritative server object does not itself grant logical permission for the AI profile to inspect every field.

| Fixture ID | Preconditions | Action | Expected result | Status |
|---|---|---|---|---|
| `BA-FX-B5-OWN-ENCOUNTER-DATA-01` | AI encounter declares its own team, moves, held items/stocks, profile, format and restrictions. | Build the AI's private encounter context. | The AI can access its own declared encounter data; this does not grant access to the player's private profile/save. | B5 §§1, 6, 11. |
| `BA-FX-B5-ACTIVE-POKEMON-REVEALED-01` | A player Pokémon enters the field and its identity is revealed. | Build the AI observation. | The revealed identity and currently public state may be used; unseen reserves remain hidden. | B5 §§1.4, 8.2, 10. |
| `BA-FX-B5-MOVE-REVEAL-ONLY-01` | The player uses a move and its identity is revealed. | Update the observation/history. | Only the revealed move identity becomes available; other unrevealed moves and private exact PP do not. | B5 §§1.4, 8.2, 10; PP detail is a conservative boundary proposal. |
| `BA-FX-B5-ABILITY-REVEAL-ONLY-01` | A player's ability activates and is announced/revealed. | Update the observation/history. | The revealed ability may be used; unrevealed abilities elsewhere remain hidden. | B5 §§1.4, 8.2, 10. |
| `BA-FX-B5-ITEM-REVEAL-ONLY-01` | A held item activates, is consumed or is otherwise revealed. | Update the observation/history. | The revealed held item may be used; unrevealed held items and bag contents remain hidden. | B5 §§1.4, 8.2, 10. |
| `BA-FX-B5-HIDDEN-STATS-PRIVATE-01` | Save data contains exact EVs, IVs, nature and stats not exposed to the opponent. | Build the AI observation. | Hidden exact values are omitted; tactical estimates from observed outcomes are not represented as canonical private values. | B5 §§1.4, 8.2, 10; allowlist contract proposal. |
| `BA-FX-B5-UNSEEN-BENCH-HIDDEN-01` | Player has unseen reserve Pokémon and no authorized team preview/scouting. | Build the AI observation. | Unseen species/forms, levels, moves, abilities and items remain absent. | B5 §§1.4, 8.2, 10. |
| `BA-FX-B5-UNRESOLVED-COMMAND-HIDDEN-01` | Player command has been submitted but is not yet revealed/resolved. | Evaluate the opponent's action. | The pending command, target and parameters are unavailable to the AI decision. | B5 §§8.2, 9, 10; protocol-level fairness invariant proposal. |
| `BA-FX-B5-RNG-FUTURE-ISOLATION-01` | Engine holds RNG seed and future unresolved random outcomes. | Build the AI observation. | Neither the seed nor future draws/outcomes are exposed; only already resolved and observable outcomes may enter the state. | B5 §§8.2, 9, 10. |
| `BA-FX-B5-SCOUTING-UNAPPROVED-BLOCK-01` | Advanced profile exists, but P1-11-A/B is unresolved and encounter has no explicit scouting grant. | Attempt to add prior knowledge fields. | No extra fields are granted; the profile remains limited to current/revealed/explicitly accessible information. | Owner arbitration P1-11-A/B; B5 §8.2. |
| `BA-FX-B5-DOUBLE-VISIBLE-STATE-01` | Double battle exposes both active positions, legal targets and visible field effects. | Evaluate coordinated actions. | The AI may coordinate using visible double-battle state, without accessing hidden reserves or the player's unresolved command. | B5 §§7–7.1, 8.2, 10. |
| `BA-FX-B5-REVEAL-RETENTION-UNRESOLVED-01` | A move/ability/item was revealed and its Pokémon leaves the field. | Rebuild the observation later in the battle. | Previously revealed facts may be reused only if an authoritative observation/event history retains them; retention duration and cross-battle memory remain unresolved. | B5 §8.2; unresolved persistence detail, not owner-approved. |

**Conditionality guard:** the default boundary (current, revealed or explicitly accessible information; no hidden future/RNG/full-team knowledge by default) is source-derived from B5. The allowlist implementation pattern, exact treatment of pending commands and exact reveal-retention lifetime are architecture safeguards proposed for later contract/implementation review; they do not decide P1-11-A/B. Scouting remains disabled until owner arbitration and explicit encounter data exist.

**V1.15 status:** the B5 observation boundary now has a field-family matrix and 12 conformance fixtures. This is not a tactical-strength benchmark and does not resolve P1-11-A/B, memory retention, profile weights or AI calibration. No tests were executed.


## 22. Addendum V1.16 — B5 tactical decision pipeline and action-family fixtures

**Source:** B5 `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md`, blob SHA `9a4405f87b0b355f175fcf847d5c68b57ac16870` (rechecked; unchanged).  
**P2 companion:** `B5_AI_TACTICAL_DECISION_MATRIX.md`.  
**Information boundary:** `B5_AI_INFORMATION_ACCESS_MATRIX.md`.

The companion matrix defines the sequence observation → candidate generation → authoritative legality filtering → tactical evaluation → declared profile/encounter constraints → controlled tie-break → command submission → engine revalidation and resolution. The evaluator ranks legal actions only; it does not override the battle engine, RNG authority, or encounter restrictions.

| Fixture ID | Preconditions | Action | Expected result | Status |
|---|---|---|---|---|
| `BA-FX-B5-LEGAL-ACTION-FILTER-01` | Candidate has 0 PP, is blocked or has an incompatible target. | Build the legal candidate set. | Candidate is removed before scoring and cannot be selected. | B5 §3.1; engine remains final legality authority. |
| `BA-FX-B5-KO-VS-DAMAGE-01` | One attack may KO before the opponent acts; another deals more damage but allows a response. | Compare legal attacks. | Damage, order and risk are compared; no fixed priority is invented without calibrated scoring. | B5 §§3.2–3.3. |
| `BA-FX-B5-ACCURACY-RISK-01` | A powerful inaccurate attack competes with a more reliable option. | Score both legal attacks. | Accuracy/failure risk contributes to evaluation; weight remains uncalibrated. | B5 §§3.2–3.3. |
| `BA-FX-B5-STATUS-IMMUNITY-01` | Status move targets an immune or incompatibly statused target. | Evaluate the move. | Impossible effect is not credited; authoritative rules determine legality/effect. | B5 §§3.1–3.2 and Gen9 battle rules. |
| `BA-FX-B5-SETUP-SURVIVAL-01` | Setup move is available but user may be KO'd before benefiting. | Compare setup with immediate alternatives. | Evaluation includes survival risk and delayed gain; no numeric threshold assumed. | B5 §§3.2–3.3. |
| `BA-FX-B5-HEAL-VS-ATTACK-01` | Declared healing item is available and consumes the action. | Compare item and attack. | Healing value, KO risk and action cost are compared; encounter restrictions apply. | B5 §6; B3 action-consumption contract. |
| `BA-FX-B5-VOLUNTARY-SWITCH-COST-01` | A replacement offers better coverage but cedes a turn and faces entry hazards. | Compare staying and switching. | Evaluation includes turn cost, entry risks and replacement value. | B5 §5.2. |
| `BA-FX-B5-SWITCH-LOOP-GUARD-01` | Two Pokémon repeatedly switch without tactical gain. | Run successive decision evaluations. | Policy must not sustain a sterile switch cycle; exact threshold remains uncalibrated. | B5 §5.2. |
| `BA-FX-B5-ITEM-STOCK-AND-ACTION-01` | Item is absent from stock or valid but consumes an action. | Generate and resolve item candidate. | Absent item is excluded; valid item decrements finite stock and consumes action under B3. | B5 §6; B3. |
| `BA-FX-B5-DOUBLE-JOINT-OPTIMIZATION-01` | Two active Pokémon have multiple action-target pairs, synergies and ally-hit risks. | Evaluate joint action combinations. | Combinations are compared jointly and against actual resolution order; no incoherent independent choice. | B5 §§7–7.1. |
| `BA-FX-B5-MEGA-OPTION-COMPARE-01` | Eligible Pokémon may Mega Evolve and attack this turn. | Compare Mega+attack with alternatives. | B7 owns legality, order and one-use limit; Mega does not replace the attack. | B5 §8.1; B7. |
| `BA-FX-B5-WILD-PROFILE-SCOPE-01` | Wild Pokémon uses a simple profile, then a declared encounter uses a tactical profile. | Evaluate available attacks. | Analysis depth follows declared profile; no undeclared trainer items/behaviors are added. | B5 §4. |
| `BA-FX-B5-TIEBREAK-RNG-ISOLATION-01` | Multiple legal actions have equivalent scores. | Apply tie-break. | Reproducible authoritative RNG path is used; seed/future draws remain absent from observation. | B5 §3.4, §9; Battle Authority RNG contract. |
| `BA-FX-B5-SCORE-NO-CHEAT-01` | AI and player actions use the same battle rules. | Inspect AI scoring/execution boundary. | No hidden damage, accuracy, PP, stat or information bonus is injected by the AI score. | B5 §10; fairness invariant. |

**V1.16 conditionality guard:** fixtures define expected invariants, not exact action rankings or numeric scores. Weights, thresholds, switch probabilities, item-use policy, wild profile selection, horizon depth and actual character profiles remain unapproved/unset. No tactical benchmark, POC or tests were executed.


## 23. Addendum V1.17 — protocol race and replay boundary fixtures

These fixtures deepen the existing CR-01/02/04/06/08 cases. They define documentary race outcomes only; no concurrency, crash injection, storage, broker, or consumer test has been run.

### 23.1 BA-02 — expiration/finalization serialization

| Fixture ID | Preconditions | Action / interleaving | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-CR02-EXPIRY-WINS-01` | Battle is ACTIVE at version 20; no terminal result is sealed. | Conditional transition to EXPIRED commits first; a competing terminal-result seal retries against version 20. | EXPIRED remains terminal; the stale seal fails its state/version precondition; no RESULT_PENDING result or reward commit is created. | Battle Authority §3 BA-02; policy cause/eligibility remains owner-defined. |
| `BA-FX-CR02-RESULT-WINS-01` | Battle is RESOLVING at version 20; a valid terminal result is ready to seal. | Conditional transition to RESULT_PENDING commits first; lease expiry and an EXPIRED request arrive afterward. | RESULT_PENDING remains the sealed terminal outcome; lease expiry cannot replace it; the same validated result remains eligible for idempotent commit recovery. | Battle Authority §§3, 12.1 BA-02; commit proof P5-only. |

### 23.2 BA-03 — stale owner rejected at every durable/effect boundary

| Fixture ID | Preconditions | Action / interleaving | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-CR01-FENCING-SINKS-02` | Current epoch is 42; old worker still runs with epoch 41. | Old worker independently attempts snapshot/state mutation, sequence advancement, journal append, outbox insertion/publication and result commit after epoch 42 is acquired. | Every sink checks the current epoch atomically and rejects epoch 41; no stale side effect escapes; epoch 42 remains sole writer. | Battle Authority §6.3 BA-03; physical enforcement proof P5-only. |

### 23.3 BA-04 — outbox crash windows and consumer idempotence

| Fixture ID | Preconditions | Action / interleaving | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-CR08-PUBLISH-CRASH-01` | State transition and event E are durably committed with a stable event ID; publisher has not sent E. | Publisher crashes before network publication, then restarts. | Recovery discovers E in the durable outbox and publishes the same event ID and sequence; it does not reconstruct a new event or advance battle state again. | Battle Authority §§6, 11 BA-04; durable outbox proof P5-only. |
| `BA-FX-CR08-CONSUMER-ACK-LOST-01` | Consumer has durably applied event E and advanced its inbox/cursor, but acknowledgement to publisher is lost. | Publisher redelivers E after timeout/restart. | Consumer detects the stable event ID as already applied, returns/records duplicate acknowledgement, and does not repeat the domain effect or sequence advancement. | Battle Authority §11 BA-04; inbox/consumer proof P5-only. |

### 23.4 BA-05 — reconnect and concurrent command sequencing

| Fixture ID | Preconditions | Action / interleaving | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-CR04-RECONNECT-SEQUENCE-02` | Participant A's last accepted client sequence is 5; command-005 and its durable status exist. | Client reconnects, requests operation status and last accepted sequence, retries command-005 exactly, then submits sequence 6; a concurrent second sequence-6 command is also submitted. | Exact retry returns the stored status; client resumes from 5; at most one distinct sequence-6 command is accepted; the other conflicts; reconnect does not reset sequence. | Battle Authority §5 BA-05; concurrent serialization proof P5-only. |

### 23.5 BA-06 — result commit retry after execution lease expiry

| Fixture ID | Preconditions | Action / interleaving | Expected result | Source status |
|---|---|---|---|---|
| `BA-FX-CR06-COMMIT-LEASE-EXPIRED-02` | A validated result is sealed as RESULT_PENDING with result_id R and digest D; execution lease later expires before commit acknowledgement. | Recovery worker retries commit with the same result_id R, digest D, target profile and fencing-authorized context. | Commit may complete once from the sealed result; exact retry returns the existing commit; changed digest/target is rejected; lease expiry alone cannot erase or replace the sealed result. | Battle Authority §§3, 12.1 BA-02/CR-06; transaction/outbox proof P5-only. |

**V1.17 status:** the documentary corpus now distinguishes both winners of the expiry/finalization race, stale writes at each effect boundary, publisher crash-before-send, consumer apply-before-ack loss, reconnect sequence recovery, and result retry after lease expiry. These are not executed tests and do not prove physical storage, fencing, broker or simulator behavior.


## 24. Cross-domain integration fixtures B1–B8 — V1.18 — 21 December 2026

**Companion matrix:** `docs/architecture/BATTLE_AUTHORITY_B1_B8_INTEGRATION_MATRIX.md`.

The V1.18 documentary extension connects previously separate domain fixtures at their Authority hand-offs. Eight integration fixtures are defined:
- `BA-FX-XDOMAIN-ADMISSION-SNAPSHOT-01` — B1/B2 encounter admission and frozen Prima level snapshot;
- `BA-FX-XDOMAIN-DOMINANT-GATES-01` — B1/B2/B3/B6 capture, healing and major-status restrictions;
- `BA-FX-XDOMAIN-ITEM-ACTION-DOUBLE-01` — B2/B3 item action consumption and independent double-battle actor;
- `BA-FX-XDOMAIN-AI-LEGALITY-REVALIDATE-01` — B5 observation boundary and Authority revalidation of stale AI commands;
- `BA-FX-XDOMAIN-MEGA-PRIMAL-STATE-01` — B7/B8 distinct Mega/Primal state transitions and one-time application;
- `BA-FX-XDOMAIN-SWITCH-FORM-PERSIST-01` — B2/B8 entity-bound form state across switching and entry effects;
- `BA-FX-XDOMAIN-KO-REWARD-CHRONOLOGY-01` — B2/B4 per-KO participation chronology and conditional EXP rules;
- `BA-FX-XDOMAIN-TERMINAL-REWARD-COMMIT-01` — B2/B4 terminal outcome and idempotent reward commit.

These cases test cross-domain traceability on paper only. They do not settle B2's full turn scheduler, B4 owner-dependent rounding, B5 tactical calibration, B7/B8 roster/assets/runtime, or P1.16 scenario content. No scenario species, trainer teams, item/reward catalogues or map data are introduced.

**Status:** BA-06 remains partial; P2.10 remains open. No executable test, POC, benchmark, simulator integration, concurrency proof or practical validation has been performed.


### Manifest refresh — V1.19 — 21 December 2026

The Battle Authority contract source hash in §2 was refreshed after the documentary references to the current V1.18 corpus were corrected. The pinned contract blob is now `b33540b8b77ba1728c71ededf94793f689c0f8a8`. The B4 source blob remains `cbf189e05fca095cbce7ca4c7dbe570b1b4f7e8c`; the Multi Exp contract wording was rechecked against B4 §2.2. BA-01 remains reconciled at the documentary level. This refresh updates provenance only; it does not change gameplay rules or turn conditional B4 proposals into approved rules.

No tests, POC, implementation, or runtime validation were performed.


### V1.20 — Crosswalk Run & Bun 1.07

Le document [B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md](B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md) relie les fixtures tactiques B5 V1.16 aux mécanismes publiés de Run & Bun 1.07 et identifie les assertions non couvertes. Il ne crée pas de score Sunset Arise normatif et ne modifie pas les attentes des fixtures existantes. Des fixtures chiffrées ne seront ajoutées qu'après arbitrage P1. Aucune fixture n'a été exécutée.

## 25. Addendum V1.21 — candidats de fixtures de calibration B5 (non normatifs)

**Compagnon :** B5_RUN_AND_BUN_FIXTURE_CROSSWALK.md, §6.  
**Statut :** propositions de couverture uniquement. Aucun résultat numérique, coefficient, seuil, profil ou comportement fonctionnel n'est approuvé par cet addendum. Aucune exécution n'a eu lieu.

Les identifiants ci-dessous réservent des cas de test à compléter après arbitrage P1. Ils ne sont pas des fixtures normatives et ne doivent pas être interprétés comme des attentes de production.

| ID candidat | Domaine | Entrées à figer | Assertions communes aux profils | Dépendance |
|---|---|---|---|---|
| B5-CAND-OFF-DAMAGE-VS-SLOW-KO | Attaque/K.-O. | dégâts projetés, vitesse, priorité, PV, ordre | distinguer K.-O. avant/après réponse et dégâts sans K.-O. | P1-11 scoring offensif |
| B5-CAND-OFF-ACCURACY-EXPECTED-VALUE | Précision | puissance, précision, immunité, échec | séparer résultat conditionnel et risque d'échec | P1-11 pondération précision |
| B5-CAND-OFF-PRIORITY-REVERSAL | Priorité | priorité, vitesse effective, terrain/statut | suivre l'ordre Gen 9 autoritatif | P1-11 catégorie fast/slow |
| B5-CAND-SETUP-HAZARD-LAYERS | Pièges | couches, côté, immunités, réserves accessibles | mesurer la valeur marginale, ne pas créditer une couche redondante | P1-11 barèmes non offensifs |
| B5-CAND-PROTECT-REPEAT | Protection | historique, menace, état de protection | distinguer première utilisation et répétition | P1-11 Protect/King's Shield |
| B5-CAND-SPEED-CONTROL | Vitesse | vitesses, Vent Arrière, Distorsion, durée | vérifier l'effet sur l'ordre réel | P1-11 contrôle de vitesse |
| B5-CAND-RECOVERY-PREDICATE | Soin | PV, soin, dégâts entrants, météo, poison, sommeil | distinguer utilité, survie et coût d'action | P1-11 soin/Rest |
| B5-CAND-COUNTER-CONTROL | Contre/contrôle | type et dégâts entrants, immunités, conditions | ne créditer que les conditions réalisables | P1-11 branches spécifiques |
| B5-CAND-POSTKO-ALL-CATEGORIES | Remplacement | vitesse, K.-O., dégâts en pourcentage | isoler le classement Post-KO du score d'action | P1-11 barème de remplacement |
| B5-CAND-POSTKO-TIE-PARTY-ORDER | Égalité Post-KO | scores égaux, ordre de party | appliquer uniquement le départage approuvé | P1-11 départage |
| B5-CAND-POSTKO-SPECIAL-SPECIES | Bonus espèce | espèce et roster approuvés | aucun bonus pour une espèce non confirmée | P1-11 + roster |
| B5-CAND-VOLUNTARY-SWITCH-GATES | Switch volontaire | scores légaux, PV actif, réserves, hazards, format | séparer filtre, tirage éventuel, classement et revalidation | P1-11 switch/doubles |

### 25.1 Protocole de comparaison des deux profils

Une fois les décisions P1 prises, chaque cas retenu devra être instancié séparément pour :
1. le profil inspiré, avec son propre jeu de paramètres versionné ;
2. le profil de fidélité Run & Bun 1.07, limité aux règles documentées et applicables à Sunset Arise.

Les résultats doivent conserver les scores intermédiaires et les motifs de décision, et pas seulement le choix final. Toute divergence entre les deux profils doit être attribuable à un paramètre ou à une branche documentée. Les branches non documentées, non applicables, incompatibles Gen 9 ou connues seulement par source secondaire doivent être signalées comme telles.

### 25.2 Conditions d'activation

Avant de transformer un candidat en fixture normative :
- P1 approuve la règle fonctionnelle et les paramètres concernés ;
- les données de scénario/roster nécessaires sont disponibles et autorisées ;
- le calcul attendu est dérivé d'une source identifiée ;
- la frontière d'information de B5 est respectée ;
- les assertions sont reliées à la version des paramètres ;
- l'équipe de validation définit l'exécution et rapporte les résultats séparément de la documentation.

**Garde-fou :** cet addendum ne complète pas les données manquantes par des Pokémon, équipes, statistiques, probabilités ou scores synthétiques. Il ne constitue ni un benchmark, ni une preuve de parité, ni une autorisation d'implémentation.
