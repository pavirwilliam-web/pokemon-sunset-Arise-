# Battle Authority Fixture Pack — V1 (documentary)

**Project:** Pokémon Sunset Arise  
**Owner:** P2 / ChatGPT  
**Date:** 21 December 2026  
**Status:** Versioned documentary fixtures only. Not executable, not tested, and not authorization for P5.  
**Purpose:** Provide reproducible, source-derived inputs and expected outputs for the Battle Authority conformance catalogue (CR-10), without inventing regional Pokémon, trainer teams, moves, or story encounters.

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
| B4 — rewards and progression | `docs/battle/GEN9_ADVENTURE_REWARDS_AND_PROGRESSION.md` | `a1199a74e41b2c3a1f776dcc84f15daa22e32e8f` |
| Battle Authority contract | `docs/architecture/BATTLE_AUTHORITY_DETAILED_CONTRACT.md` | `1284083d70b56e84f3c47245bcb7b1b0b0f65e17` |
| CR-10 catalogue at pack creation | `docs/architecture/BATTLE_AUTHORITY_CONFORMANCE_CASE_CATALOGUE.md` | `fbebe144980c37d903166a625510608fd565a38a` |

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
- B1 encounter-format fixtures for single/double/special 3v3 and Dominant restrictions; scenario-specific teams remain owner data.
- B2 turn/knockout/end-of-battle event fixtures.
- B3 an exact item fixture from the approved item catalogue.
- B5 a field-level AI observation allow-list and a source-derived decision fixture.
- B6 exact direct-capture and battle-capture numerical fixtures from its approved formula.
- B7/B8 compatible and incompatible transformation fixtures from the approved compatibility data.
- Generic identity, command, fencing, recovery, result, event, and version fixtures with explicit schema/record IDs; practical concurrency and crash injection remain P5-only.
- Owner decisions listed in §4.4 and DEC-40 must remain visible; no missing source data is to be invented.

**No tests have been executed.** This pack is documentary only and grants no permission for implementation, POC, benchmark, deployment, or practical validation.
