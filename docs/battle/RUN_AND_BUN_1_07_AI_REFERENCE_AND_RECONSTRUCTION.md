# Run & Bun 1.07 — AI reference, source map and reverse-engineering dossier

**Project:** Pokémon Sunset Arise  
**Functional owner:** P1 / Lia numéro deux  
**Related specification:** `docs/battle/GEN9_ADVENTURE_OPPONENT_AI.md` (B5)  
**Related decisions:** P1-11-A and P1-11-B  
**Research date:** 21 December 2026  
**Status:** documentary reverse-engineering baseline; not an implementation, benchmark, or claim of access to the original ROM's internal source.

## 1. Purpose and authority of sources

This dossier preserves the global references needed to reconstruct the observable tactical behaviour of Pokémon Run & Bun 1.07 without confusing three different evidence levels:

1. **Behaviour document by Croven:** the primary written description of the Run & Bun 1.07 trainer AI. It describes scores and trigger conditions, but explicitly says it is not completely exhaustive and may omit cases.
2. **Community calculator/reimplementation:** `SynchEleven/rnb-calc-ultimate`, especially `calc/src/ai.ts`. This is useful executable reference material, but it is not the official game source and its README openly lists known bugs, omissions and TODOs.
3. **Sunset Arise rules:** B5 and the approved owner decisions remain authoritative for our game's rules. Run & Bun is a behavioural reference, not permission to import its Generation 8 mechanics, hidden-information policy, bugs, or undocumented assumptions unchanged.

Do not cite the community calculator as proof of the original game's exact implementation. Where the guide and the community implementation disagree, record the discrepancy and seek another primary observation before deciding.

## 2. Original source locations and retained reference map

### 2.1 Primary written AI document

- **Title:** *AI Document for RnB (1.07)* / *Pokemon Run and Bun (1.07) AI document*
- **Author:** Croven; written for Dekzeh's Pokémon Run & Bun.
- **Original location:** Google Docs, document ID `1wLCj8IeMRzZhb9db1klvD1Y3hMKa_Pb4f2siD83GnKc`.
- **Canonical URL:** https://docs.google.com/document/d/1wLCj8IeMRzZhb9db1klvD1Y3hMKa_Pb4f2siD83GnKc/edit
- **Community PDF mirror:** https://www.scribd.com/document/704690038/AI-Document-for-RnB-1-07 (18-page listing; mirror, not the original publisher location).
- **Independent source index linking to the original Google Doc:** https://nuzlockeatlas.com/run-and-bun/ (Run & Bun 1.07 page; source list identifies Croven's AI document and the post-KO switch-in sheet).
- **Important limitation:** the guide itself says it is not fully exhaustive. Preserve the original document link as the canonical reference; do not replace it with a copied summary.

### 2.2 Post-KO switch-in scoring reference

- **Title:** *Post-KO Switch-in AI*
- **Original location:** Google Sheets, document ID `12lf3HKbiAaMdpIK6caS2n3mA0CE4RJtOfMtpy7zpHgc`.
- **Canonical URL:** https://docs.google.com/spreadsheets/d/12lf3HKbiAaMdpIK6caS2n3mA0CE4RJtOfMtpy7zpHgc/edit
- This is a separate reference from the main AI guide and must remain linked separately.

### 2.3 Community implementation / code reference

- **Repository:** https://github.com/SynchEleven/rnb-calc-ultimate
- **File:** https://github.com/SynchEleven/rnb-calc-ultimate/blob/main/calc/src/ai.ts
- **Exact inspected blob SHA:** `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28`
- **Inspected file length:** 2,621 lines (the repository README rounds this to approximately 2,600 lines).
- **README:** https://github.com/SynchEleven/rnb-calc-ultimate#readme
- **README-reported calculator version:** 2.4.3 at the time of inspection.
- **Nature of source:** community calculator and AI move-prediction reimplementation, not the original Run & Bun game source.
- **README caveat:** the project lists known calculation bugs, AI scoring gaps, and roughly 15 separate doubles TODOs. Its own roadmap explicitly names unimplemented or uncertain AI cases.

### 2.4 Local PDF inventory check

A search of the Sunset Arise repository tree found no PDF file. A search of the currently accessible Library found the scenario bible PDF, but no Run & Bun AI PDF and no PDF described as containing the approximately 2,000/2,600 lines of AI source code.

Therefore:
- the original written AI reference is currently preserved by its Google Docs URL above;
- the 18-page Scribd item is a community PDF mirror of the guide;
- the 2,621-line `ai.ts` file is source code in GitHub, **not a PDF**;
- do not claim that a separate owner-supplied “2,000-line PDF” has been found or archived until its exact filename or file is supplied.

If the project owner means a different PDF containing a long source listing, add it as an additional source only after identifying the exact file and provenance. Do not overwrite or silently substitute the references above.

## 3. Core decision model described by the guide

The written guide describes a score-selection AI:

1. Evaluate every usable move.
2. Give each move a score based on its move-specific rules and the current battle situation.
3. In doubles, evaluate each move against each legal target.
4. Select the highest-scoring move (and target in doubles).
5. Randomly choose among equal-scoring candidates.

The guide describes Run & Bun as knowing the player's complete team statistics, moves and Abilities at the start of battle. This is a property of that reference game, not an approved Sunset Arise information-access rule.

The guide also describes a general default score of +6 for non-damaging moves, while damaging moves are scored in relation to the best damage roll and kill opportunities. Special move rules can add to or replace the generic score.

### 3.1 Common damaging-move score values

| Situation described by the guide | Score distribution |
|---|---:|
| Highest-damage move | +6 (80%), +8 (20%) |
| AI gets a KO but is slower than target (“slow kill”) | +9 (80%), +11 (20%) |
| AI gets a KO and is faster (“fast kill”) | +12 (80%), +14 (20%) |

Additional additive bonuses described in the guide include:
- +1 for Moxie, Beast Boost, Chilling Neigh or Grim Neigh when the damaging move gets a KO;
- a 50% chance of +1 for a high-critical-hit-ratio move that is super effective;
- if several moves can KO, all qualifying moves can be treated as highest-damage choices;
- speed ties are treated as the AI being faster for the guide's fast-kill check.

These are reference values for Run & Bun 1.07, not yet approved constants for Sunset Arise. The Gen 9 damage engine, move data and battle order must be respected in Sunset Arise.

## 4. Post-KO switch-in scoring

The separate Google Sheet says the AI scores each of its own eligible reserve Pokémon against the player's currently active Pokémon, then chooses the highest score. A tie goes to the first Pokémon in party order.

| Score | Condition |
|---:|---|
| +5 | AI Pokémon is faster and can OHKO the player's Pokémon |
| +4 | AI Pokémon is slower, can OHKO the player, and is not itself OHKO'd |
| +3 | AI Pokémon is faster and deals more damage than it takes (percentage-based comparison) |
| +2 | AI Pokémon is slower and deals more damage than it takes (percentage-based comparison) |
| +1 | AI Pokémon is faster |
| 0 | Default |
| -1 | AI Pokémon is slower and is OHKO'd |
| +2 | Ditto special case |
| +2 | Wynaut/Wobbuffet if not slower than the player's Pokémon and not OHKO'd |

Do not collapse this post-KO selection sheet into the voluntary-switch rules. They are distinct decision paths.

## 5. Voluntary switching — documented restrictions

The guide says voluntary hard switching is uncommon and restricted:
- the described conditions apply to single battles;
- the active AI Pokémon must have only ineffective moves (score <= -5);
- at least one reserve must meet the guide's speed/survival condition;
- the active AI Pokémon must not already be below 50% HP;
- when all conditions are met, the guide reports a 50% chance to switch;
- the replacement is selected using the post-KO switch-in logic, with an additional eligibility restriction.

The guide also calls out a bug in the implementation of the reserve speed condition: after one faster reserve is found, subsequent reserves may be treated as faster incorrectly. This is a documented reference-game defect, not behaviour to reproduce in Sunset Arise.

The community `ai.ts` should be inspected alongside the guide before assigning exact line-level behaviour to every branch.

## 6. Reverse-engineered code map — `calc/src/ai.ts`

The inspected file contains 2,621 lines. Its major structure is:

| Lines | Function / area | Observed responsibility |
|---:|---|---|
| 1–70 | Types, interfaces, AI options | Input structures and feature switches |
| 72–226 | Move and moveset helpers | Move-name classification, trapping, critical ratio, multi-hit, Shell Smash survivability helpers |
| 227–369 | Probability utilities | Distributions, Cartesian combinations, encoded move-score states, probability updates |
| 370–517 | KO / survival / recovery helpers | Whether the AI sees a KO, secondary damage, recovery decision probability |
| 518–595 | Type effectiveness and score updates | Super-effective checks and additive move-score distribution updates |
| 596–792 | `calculateHighestDamage` | Compares damage distributions, highest-damage choices, kill detection, variance and critical-hit adjustments |
| 793–923 | `generateMoveDist` setup | Main entry point, move inputs, damage distributions, initial score states and AI options |
| 925–1163 | Damaging move rules | Priority, trapping, speed reduction, stat reduction, Future Sight, Relic Song, Sucker Punch, Pursuit, Fell Stinger and Rollout cases |
| 1164–1475 | Field and utility moves | Entry hazards, Protect family, Imprison, Baton Pass, Tailwind, Trick Room, Fake Out, Helping Hand/Follow Me and Final Gambit |
| 1476–1842 | Field, status and disruption | Terrain, screens, Substitute, Explosion, Memento, paralysis, burn, sleep and poison move logic |
| 1843–2173 | Setup and special tactical moves | General/offensive/defensive setup, speed boosts, Tail Glow/Nasty Plot, Shell Smash, Belly Drum, critical setup, Coaching, Meteor Beam and Destiny Bond |
| 2174–2440 | Recovery and reactive moves | Weather recovery, recovery moves, Rest, Taunt, Encore, Counter/Mirror Coat, Magnet Rise and other ad-hoc rules |
| 2441–2529 | Special cases / fallbacks | Sleep Talk, Flame Charge, Powder, status prevention, Leech Seed, First Impression, grounding and weather reuse |
| 2530–2621 | Distribution finalization | Default scores, apply score updates, consolidate the final move probabilities |

### 6.1 Probability representation

The implementation represents a state as an encoded combination of move scores (comments show examples such as `Move1:0/Move2:6/Move3:0/Move4:0`) with an associated probability. Score changes are applied to those states at specified rates, and the final distribution is used to derive each move's selection probability.

This means the implementation is not simply assigning one fixed integer to every move. It models multiple possible score outcomes and their probabilities, including random score variance and conditional branches.

### 6.2 Damage comparison and KO detection

The code's `calculateHighestDamage` builds and compares damage distributions for moves. It considers combinations of possible damage rolls and determines which move(s) can be the highest damaging option. It then updates probability mass for those outcomes and applies KO-related bonuses.

Important code comments explicitly mark incomplete or exceptional handling for:
- multi-hit moves such as Pin Missile;
- Explosion, Final Gambit and Rollout kill detection;
- critical-hit treatment;
- damaging trapping moves;
- certain move-specific score interactions.

The code contains a helper for checking whether the AI sees a KO and another for secondary damage. These are separate from the underlying damage calculator and can diverge if their assumptions or input data are incomplete.

### 6.3 Move-family coverage observed in code

The code contains explicit or special-case logic for the following families. The list is a map for further auditing, not proof that every move in each family is correctly implemented:

- damaging moves and highest-damage comparison;
- priority attacks and emergency priority when the AI expects to be KO'd;
- damaging trapping moves and damaging stat-reduction moves;
- Future Sight, Relic Song, Sucker Punch, Pursuit, Fell Stinger and Rollout;
- Stealth Rock, Spikes, Toxic Spikes and Sticky Web;
- Protect, King's Shield, Spiky Shield and Baneful Bunker;
- Imprison, Baton Pass, Tailwind, Trick Room, Fake Out, Helping Hand and Follow Me;
- terrain, Light Screen, Reflect and Substitute;
- Explosion, Self-Destruct, Misty Explosion and Memento;
- Thunder Wave, Stun Spore, Glare, Nuzzle, Will-O-Wisp, Yawn, Dark Void, Grass Whistle, Sing and poison moves;
- setup moves including Coil, Bulk Up, Calm Mind, Quiver Dance, Agility, Rock Polish, Autotomize, Tail Glow, Nasty Plot, Work Up, Shell Smash, Belly Drum and critical-hit setup;
- Meteor Beam, Destiny Bond, weather-dependent recovery, recovery, Rest, Taunt, Encore, Counter, Mirror Coat, Magnet Rise;
- Sleep Talk, Flame Charge, Powder, Leech Seed, First Impression, Smack Down/Thousand Arrows and weather re-use checks.

## 7. Explicit reliability warnings in the community implementation

The repository README identifies the following AI limitations or unresolved items at the time of inspection:

### 7.1 AI scoring gaps / TODOs
- multi-hit moves need damage calculation updates;
- Explosion / Final Gambit / Rollout KO checking needs rework;
- Tail Glow requires testing;
- Flame Charge has no settled documentation/consensus and is unhandled or assumed incompletely;
- Sleep Talk has no settled documentation/consensus;
- Shore Up is not implemented in AI scoring;
- critical-hit handling is incomplete/under consideration;
- thaw moves are not accounted for;
- Truant is not handled;
- the `statusApplyingMoves` list is explicitly incomplete.

### 7.2 Doubles gaps
The README lists approximately 15 separate doubles TODOs, including:
- spread damage for Icy Wind / Electroweb;
- spread-move targeting and damage reduction;
- Protect in doubles;
- Tailwind in doubles;
- Helping Hand;
- Trick Room;
- sleep moves combined with Hex;
- Coaching;
- general doubles move selection.

### 7.3 README-reported bugs relevant to AI
- status-applying moves may still receive a +6 score when the target already has a status condition;
- damaging speed/Attack reduction moves with score 0 may incorrectly receive KO bonuses.

The README also records broader calculation defects that can indirectly corrupt AI predictions, including type-checking, Triage healing detection, paralysis speed, multi-hit calculations and other battle-planner omissions.

**Rule for Sunset Arise:** reproduce documented tactical intent, not these known defects. Any discrepancy between guide, code and actual game behaviour must be tracked in a source-evidence table.

## 8. What Run & Bun does not prove

Do not claim that the reference AI performs full multi-turn minimax or exhaustive opponent-response tree search. The inspected source shows probability distributions over move scores and the companion calculator has a separate tree-based multi-turn battle planner. The existence of that planner does not establish that the original in-game AI runs the planner when choosing a move.

The current evidence supports a score-based move-selection system with conditional scoring, random score distributions, KO/speed checks and specialized move rules. Deeper multi-turn search remains unproven.

## 9. Translation into Sunset Arise — approved constraints

The project owner has approved the following design decisions:

1. Exactly **two** difficulty levels.
2. Both levels share one tactical architecture and one strategic philosophy.
3. **Level 1:** same decision pipeline and rule families, with reduced search/analysis depth and lower computational effort.
4. **Level 2:** reproduce Run & Bun 1.07 as faithfully as evidence permits, including score mechanics, probability distributions, conditional move rules, switch selection and special cases.
5. Both levels seek to win without cheating.
6. Neither level receives extra PP, extra items, altered stats, hidden future commands, hidden random outcomes or any information not legitimately available.
7. The player's unrevealed full team is not known by default. No scouting is assumed unless the owner explicitly approves a scenario-defined information grant.

### 9.1 Shared pipeline proposal

1. Read the current battle state and only permitted information.
2. Generate all candidate actions.
3. Filter illegal/unavailable actions.
4. Calculate damage ranges and relevant probabilities using Sunset Arise's Gen 9 battle rules.
5. Apply move-family scoring and contextual bonuses/penalties.
6. Evaluate legal switches, items and target choices.
7. Apply profile-controlled analysis depth and tie-breaking.
8. Submit the selected legal action to the battle engine, which remains authoritative.

### 9.2 Difference between the two levels

Do not implement two unrelated personalities or alter move rules between difficulties. Configure analysis effort through parameters such as:
- number of candidate branches evaluated;
- horizon/depth of optional look-ahead;
- amount of uncertainty sampling;
- number of tactical interactions evaluated;
- whether deeper synergy and opponent-response analysis is enabled.

These are design parameters to be specified and calibrated later. They are not current numeric commitments. Level 2 should first match the documented Run & Bun decision rules; additional deeper look-ahead must be labelled as a Sunset Arise enhancement rather than falsely attributed to Run & Bun.

## 10. Source discrepancy and confidence register

| Topic | Written guide | Community code / README | Confidence for reconstruction |
|---|---|---|---|
| Highest damage and KO score bands | Explicit common values | Probability-distribution implementation | High for documented 1.07 rule |
| Equal-score selection | Random | Distribution-based selection | High |
| Doubles move+target evaluation | Explicit | General doubles logic has TODOs | Medium; guide is clearer than reimplementation |
| Post-KO switch-in | Separate scoring sheet | Calculator README says deterministic display | High for sheet values; implementation display may be incomplete |
| Voluntary switching | Restrictive conditions and 50% chance; guide notes a bug | Must be checked against code and current game | Medium |
| Full player-team knowledge | Explicitly granted by Run & Bun | Inputs may assume known sets | High for reference game; not transferable to Sunset Arise |
| Exact coverage of every move | Guide says not exhaustive | README lists missing/uncertain cases | Low for unlisted moves |
| Full multi-turn search | Not established by guide | Separate battle planner exists | Not established |

## 11. Required next research tasks

1. Build a move-by-move source matrix: guide section/page, `ai.ts` line range, condition, score delta, probability, dependencies and confidence.
2. Compare the guide's complete move list against every special-case branch in `generateMoveDist`.
3. Audit every TODO and README-known bug against the current code blob, marking whether it remains present.
4. Inspect the full post-KO spreadsheet and distinguish score rules from voluntary switching.
5. Validate Gen 8 Run & Bun reference mechanics against Sunset Arise Gen 9 B1/B5 rules; translate intent without copying incompatible mechanics.
6. Build documentary fixtures for each move family and tie/KO/speed edge case. Practical benchmark execution remains separately gated.
7. Keep P1-11-A and P1-11-B as owner decisions unless the owner has explicitly approved a policy change.

## 12. Change control and provenance

- Keep the canonical Google Docs and Google Sheets links above intact.
- Record the exact GitHub source blob SHA whenever `ai.ts` is re-inspected; line numbers can change between revisions.
- A new mirror is not the original source. Record publisher, author, version, URL, retrieval date and mirror status.
- Do not store a full third-party guide or source-code copy in Sunset Arise unless redistribution rights are established. A reference map, short factual summaries and links are sufficient for traceability.
- This dossier is documentary only. It does not authorize code implementation, benchmarking, POC, integration or deployment.
