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


## 13. Detailed score catalogue transcribed from Croven's guide

The following catalogue preserves the guide's stated rules at a functional level. Scores are Run & Bun 1.07 reference values; they must not be treated as Sunset Arise constants until the Gen 9 rule compatibility and the corresponding game data are checked.

### 13.1 Damaging attacks and move-specific exceptions

| Move family / move | Guide-described scoring |
|---|---|
| Highest damage | +6 (80%) / +8 (20%) |
| KO by ordinary damaging move | +6 if AI acts first (or priority lets it KO first); +3 if AI is slower |
| KO ability bonus | Additional +1 for Moxie, Beast Boost, Chilling Neigh or Grim Neigh |
| High-critical move, super effective | Additional +1 with 50% probability |
| Damaging priority | If AI is slower and expects to be KO'd by the player, all its attacking priority moves receive +11 |
| Damaging trapping | +6 (80%) / +8 (20%); excluded from ordinary highest-damage comparison |
| Icy Wind / Electroweb / Rock Tomb / Mud Shot / Low Sweep | If not already highest-damage: +6 when target lacks Contrary/Clear Body/White Smoke and AI is slower; otherwise +5. Icy Wind/Electroweb gain +1 in doubles |
| Guaranteed Attack/Sp. Atk reduction (e.g. Trop Kick, Skitter Smack) | If not highest-damage: +6 if target lacks Contrary/Clear Body/White Smoke and has a move of the relevant attacking category; otherwise +5. Spread move in doubles: +1 |
| Future Sight | +8 if AI is faster and is KO'd by the target; otherwise +6. KO bonuses can stack |
| Relic Song | +10 in Meloetta's base form; -20 in Pirouette form. KO bonuses can stack |
| Sucker Punch | If used on the previous turn: -20 with 50% probability; otherwise no score change |
| Pursuit | +10 if it KOs. If it cannot KO: +10 when target <20% HP; +8 with 50% probability when target <40% HP. Additional +3 if AI is faster. Bonuses stack |
| Fell Stinger | If it KOs and AI is not at maximum Attack: total +21/+23 (80%/20%) if faster, +15/+17 if slower; otherwise ordinary damaging-move logic |
| Rollout | Always +7; excluded from ordinary highest-damage comparison |

The guide excludes Explosion, Final Gambit, Relic Song, Rollout, Meteor Beam, damaging trapping moves and Future Sight from the normal highest-damage roll comparison. It separately states that some of these still receive KO bonuses; Explosion, Final Gambit and Rollout are exceptions to that generic KO check.

### 13.2 Entry hazards, protection and field control

| Move family | Guide-described scoring / conditions |
|---|---|
| Stealth Rock | First turn out: +8 (25%) / +9 (75%); later: +6 (25%) / +7 (75%) |
| Spikes / Toxic Spikes | Same first-turn/later distributions as Stealth Rock; reduce score by 1 if at least one corresponding layer is already present |
| Sticky Web | First turn out: +9 (25%) / +12 (75%); later: +6 (25%) / +9 (75%) |
| Protect / King's Shield | Base +6; -2 if AI has listed residual/volatile conditions; +1 if target has one; -1 on AI's first turn out in singles; unusable if residual damage will KO the AI afterwards. If Protect was used last turn, 50% chance of -20; after two consecutive uses, -20 is certain |
| Fling | Special doubles synergy: +12 if the fling effect boosts target speed, partner has Weakness Policy and Fling is super effective; +9 if speed boost applies but the Weakness Policy/super-effective condition is not met |
| Role Play | +9 if partner has Huge Power, Pure Power, Protean or Tough Claws and AI does not; otherwise -20 |
| Shadow Sneak / Aqua Jet / Ice Shard | +12 total in the stated doubles case where partner has Weakness Policy and the move is super effective on that partner |
| Magnitude / Earthquake | In doubles, +2 if partner is not hit (e.g. airborne/not grounded or faster Magnet Rise); if partner is hit and is Fire/Poison/Electric/Rock, -10; otherwise -3. The immunity check can bypass the penalty |
| Imprison | +9 if player shares at least one move with AI; otherwise -20 |
| Baton Pass | +14 if a living reserve exists and AI has Substitute and/or raised stats; 0 if reserve exists but neither condition; -20 if AI is last Pokémon |
| Tailwind | +9 if AI or partner is slower than any player Pokémon on field; otherwise +5 |
| Trick Room | +10 if AI or partner is slower than any player Pokémon; otherwise +5; -20 if Trick Room is already active |
| Fake Out | +9 on AI Pokémon's first turn out, except into Shield Dust / Inner Focus |
| Helping Hand / Follow Me | +6; not used if partner also selects the same move or partner selects a status move |
| Final Gambit | +8 if AI is faster and has strictly more current HP than target; otherwise +7 if faster and expected to die to target; otherwise +6 |
| Terrain | Electric/Psychic/Grassy/Misty Terrain: +9 with Terrain Extender, otherwise +8 |
| Light Screen / Reflect | Base +6; when target has a move matching the screen, Light Clay adds +1 and another +1 occurs with 50% probability |
| Substitute | Base +6; +2 if target is asleep; +2 if target is Leech Seeded and AI is faster; -1 with 50% probability; -8 if target has a sound move; -20 if AI is at or below 50% HP or target has Infiltrator |

### 13.3 Self-sacrifice, status and disruption

| Move family | Guide-described scoring / conditions |
|---|---|
| Explosion / Self-Destruct / Misty Explosion / Memento | Under 10% AI HP: +10; under 33%: +8 (~70%) or 0 (~30%); under 66%: +7 (50%) or 0 (50%); otherwise +7 (~5%) or 0 (~95%). Not used into immunity or when AI is last and player has more than one Pokémon. If both sides have one Pokémon left, -1 |
| Thunder Wave / Stun Spore / Glare / Nuzzle | +8 when paralysis changes the speed order or AI/partner has Hex or flinch synergy, or target is infatuated/confused; otherwise +7; additionally -1 with 50% probability |
| Will-O-Wisp | Base +6; in ~37% of cases, +1 if target has a physical attack and +1 if AI/partner has Hex; remaining ~63% no extra bonus |
| Trick / Switcheroo | Toxic Orb/Flame Orb/Black Sludge: +6 (50%) / +7 (50%); Iron Ball/Lagging Tail/Sticky Barb: +7; otherwise +5 |
| Yawn / Dark Void / Grass Whistle / Sing | Base +6; in 25% of cases, +1 if target can be put to sleep; another +1 for Dream Eater/Nightmare synergy without Snore/Sleep Talk; another +1 if AI/partner has Hex |
| Toxic | Base +6; in ~38% of cases, if AI cannot KO and target can be poisoned above 20% HP, add +1 if target has no damaging move; add +2 if AI has Hex/Venom Drench/Merciless, otherwise +1. Remaining ~62% no extra bonus |
| Taunt | +9 against target's Trick Room when it is not active; also +9 in the described Defog/Aurora Veil/faster-AI case; otherwise +5 |
| Encore | +7 if AI is faster and target's last move is on the encouraged list; if slower +6 (50%) / +5 (50%). Not used if target is already Encored or on its first turn out |
| Counter / Mirror Coat | Base +6; +2 in the documented single-damage-category and KO/Sturdy/Sash case; otherwise +2 with ~80% probability when target cannot KO and only has matching damage-category moves; small 25% penalties for AI being faster or target having status moves |
| Magnet Rise | Code contains special-case logic; exact guide-level score needs line-by-line source reconciliation before being treated as settled |

### 13.4 Setup, boosts and critical-hit preparation

| Move family | Guide-described scoring / conditions |
|---|---|
| General setup (e.g. Dragon Dance, Calm Mind) | -20 if target can KO AI (unless Sturdy/Focus Sash active); -20 against Unaware except listed exceptions such as Power-up Punch, Swords Dance and Howl |
| Dragon Dance / Shift Gear / Swords Dance / Howl / Sharpen / Meditate / Hone Claws | Base +6; +3 if target is incapacitated; +1 if target cannot 3HKO AI; another +1 if AI is faster; -5 if AI is slower and is 2HKO'd; -1 if already at +2 Attack or higher |
| Agility / Rock Polish / Autotomize | +7 if AI is slower than target; otherwise -20 |
| Tail Glow / Nasty Plot / Work Up | Base +6; +3 if target incapacitated; +1 if target cannot 3HKO AI; another +1 if AI is faster; -5 if AI is slower and 2HKO'd; -1 if already at +2 Sp. Atk or higher |
| Shell Smash | Base +6; +3 if target incapacitated; +2 if target cannot KO AI after the setup turn; -2 if target can KO AI after setup; -20 if AI's Attack is already +1 or higher, or either attacking stat is +6. The guide says the AI accounts for the stat drops and White Herb when faster |
| Belly Drum | +9 if target incapacitated; otherwise +8 if target cannot KO AI after Drum (including Sitrus Berry); otherwise +4 |
| Focus Energy / Laser Focus | +7 with Super Luck, Sniper, Scope Lens or high-critical move; otherwise +6; not used against Shell Armor/Battle Armor |
| Coaching | Base +6; in doubles with partner not having Contrary, increases score according to partner's Attack and Defense stages up to the described +2 caps; additional +1 occurs ~80% of the time. -20 outside doubles or with Contrary partner |
| Meteor Beam | +9 with Power Herb; otherwise -20 |
| Destiny Bond | If AI is faster and dies to target: +7 (~81%) / +6 (~19%); if slower: +5 (50%) / +6 (50%) |

### 13.5 Recovery decision subroutine

The guide describes a separate probabilistic helper for deciding whether recovery is worthwhile:

- Standard recovery restores 50%; weather-based recovery is treated as 67%; Rest is 100%.
- If the AI is Toxic'd, recovery decision returns false.
- If the player's damage is equal to or greater than the amount healed, recovery decision returns false.
- If AI is faster:
  - if the player can KO AI now but cannot KO it after the recovery, return true;
  - if player cannot KO AI and AI is between 40% and 66% HP, return true/false at 50% each;
  - if AI is below 40%, return true.
- If AI is slower:
  - below 70% HP, return true 75% / false 25%;
  - below 50% HP, return true.
- Otherwise, return false.
- Recovery moves are -20 at full HP and -6 at 85% HP or higher. If recovery is judged useful, score +7; otherwise +5.
- Weather recovery first checks the 67% heal case when sun is active; otherwise it recalculates using 50%.
- Rest is +8 when the AI has a sleep-curing item, Sleep Talk/Snore, Shed Skin/Early Bird, or Hydration in rain; otherwise +7 when recovery is wanted, and +5 when not.

These rules should be checked against the helper `shouldAIRecover` (approximately lines 479–517) and recovery branch in `generateMoveDist` (approximately lines 2174–2273) at the exact inspected blob SHA.

## 14. Code-to-guide reconciliation priorities

The guide's move rules should be cross-checked against these principal code regions in the inspected `ai.ts` blob:

| Guide topic | Code region to reconcile |
|---|---|
| Highest damage / KO / critical probability | `calculateHighestDamage`, lines 596–792 |
| Base move distribution and generic bonuses | `generateMoveDist`, lines 793–962 and finalization lines 2530–2621 |
| Priority / trapping / speed reduction / stat reduction | lines 963–1053 |
| Future Sight / Relic Song / Sucker Punch / Pursuit / Fell Stinger / Rollout | lines 1053–1173 |
| Hazards / Protect / doubles partner synergies | lines 1174–1330 |
| Imprison / Baton Pass / Tailwind / Trick Room / Fake Out / Helping Hand | lines 1330–1475 |
| Terrain / screens / Substitute / self-sacrifice | lines 1476–1666 |
| Paralysis / burn / sleep / poison | lines 1667–1842 |
| Setup and boosts | lines 1843–2173 |
| Recovery / Rest / Taunt / Encore / Counter / Mirror Coat / Magnet Rise | lines 2174–2440 |
| Special-case fallback moves and status prevention | lines 2441–2529 |

## 15. Evidence limits and no-copy rule

The Scribd listing identifies the mirror as “All Rights Reserved” and names a third-party uploader. It is not the original publisher location and should be treated only as a reading mirror. The canonical Google Docs link in §2.1 remains the primary locator.

The guide itself states that it is not fully exhaustive. The community code is independently incomplete in several places. A missing score in either source must be marked “unknown / needs observation”, not filled by guesswork.

The dossier intentionally stores source locations, concise factual summaries and project-specific analysis, not a full copied PDF or a wholesale copy of the third-party source code.


## 16. Second-pass source-code audit (exact inspected blob)

**Code revision audited:** `SynchEleven/rnb-calc-ultimate/calc/src/ai.ts`, blob SHA `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28`, 2,621 lines. The README at the same inspection reports approximately 2,600 lines of AI logic.

This pass inspected the implementation around the major scoring branches and all AI-specific TODO markers. It is a code audit, not a validation against a running copy of Run & Bun.

### 16.1 Exact mechanics confirmed in the implementation

| Code lines | Implementation detail | Consequence for reconstruction |
|---:|---|---|
| 368–392 | `getAISeesKill` uses recognized kill-score buckets and checks Moxie/Beast Boost/Chilling Neigh/Grim Neigh | Kill recognition is inferred from the score-state encoding; it is not a fresh independent battle simulation |
| 479–517 | `shouldAIRecover` uses current HP percentage, recovery amount, maximum player roll and speed order; Toxic and damage >= heal amount return false | Recovery is a distinct probability helper; its exact thresholds should be ported as explicit tests |
| 596–792 | `calculateHighestDamage` builds damage-roll distributions and compares capped rolls; source contains unresolved multi-hit and critical-hit TODOs | Do not assume its damage-distribution model is complete |
| 830–905 | Player maximum roll, KO / 2HKO / 3HKO estimates, status and field flags are assembled | The predictor uses coarse roll-based tactical indicators for several move rules |
| 920–962 | Base score-state distribution is expanded; per-move score changes are collected | The algorithm retains a distribution of possible score vectors rather than one fixed score per move |
| 958–959 | Code itself flags missing `anyValidDamageRolls` checks and a possible performance refactor | Some special scoring branches may not consistently reject impossible damage outcomes |
| 963–1060 | Priority, Psychic Terrain blocking, trapping, speed reduction, attack reduction, Acid Spray and Future Sight branches | The move-family catalogue must be compared branch-by-branch; the code includes extra cases not necessarily in the short guide summary |
| 1285–1450 | Protect, Imprison, Baton Pass, Tailwind, Trick Room, Fake Out, Helping Hand / Follow Me | Several doubles interactions are explicitly incomplete or disabled |
| 1780–1810 | Sleep scoring adds conditional bonuses for incapacitation and Dream Eater/Nightmare/Hex; doubles TODO remains | Status scoring has move-set and partner-context dependencies |
| 2105–2125 | Coaching receives -20 in this implementation and has a doubles TODO | This community build does not implement the documented positive doubles support behaviour |
| 2165–2335 | Sun recovery is flagged as unfinished; recovery and Rest use `shouldAIRecover`; Encore has an explicitly assumed case | Distinguish documented rule from code author's assumption |
| 2515–2555 | Status moves with no custom rule default to +6; weather moves are penalized if weather is already active | Default scoring is conditional on a status move having no custom rule; it is not a universal +6 for every non-damaging action |
| 2550–2621 | Final probability mass is assigned to all moves tied for the maximum score in each score-state; each tied move gets an equal share | The final output is a probability distribution across move choices, not a single deterministic argmax |

### 16.2 Recovery helper — exact branch conditions

The inspected helper at lines 479–517 behaves as follows (all percentages refer to truncated current-HP percentage):

1. Return false if the AI is Toxic'd.
2. Return false if the player's maximum damage roll is greater than or equal to the amount that the recovery move would heal.
3. If AI acts first:
   - return true if the player can KO before recovery but cannot KO after recovery;
   - when the player cannot currently KO, return 50% if AI HP is strictly between 40% and 66%;
   - return true at 40% HP or below;
   - otherwise return false.
4. If AI acts second:
   - return true below 50% HP;
   - return 75% true / 25% false below 70% HP;
   - otherwise return false.

The helper's recovery amount is calculated with `Math.trunc(maxHP * recoveryPercentage)`. Callers supply the recovery fraction, so caller mistakes can change the result.

**Important correction to avoid:** the helper itself does not return a universal “75% below 70%” rule for all speeds; the faster/slower branches differ. Also, it does not explicitly model every end-of-turn residual, healing block, or all possible recovery modifiers in this function.

### 16.3 Source TODO and known-issue register with line references

The README at the audited revision records these AI issues:

| README lines | Item | Interpretation |
|---:|---|---|
| 63–72 | Multi-hit damage, Tail Glow, Flame Charge, Sleep Talk, Shore Up, critical-hit treatment, thaw/recharge/Truant, incomplete `statusApplyingMoves` | Known AI prediction coverage gaps |
| 74–85 | About 15 doubles TODO markers; README enumerates spread damage/targeting, Protect, Tailwind, Helping Hand, Trick Room, sleep+Hex, Coaching and general doubles selection | Doubles prediction is not complete |
| 112 | Post-KO switch-in AI display is deterministic except critical variance cases | Calculator display should not be mistaken for a complete stochastic switch policy |
| 131 | Move-rate display is a desired feature | UI TODO, not evidence that the AI engine lacks move probabilities |

The inspected `ai.ts` contains these additional explicit comments:

| ai.ts lines | Comment / issue | Risk |
|---:|---|---|
| 368 | Kill checking needs rework for Explosion, Final Gambit and Rollout | KO recognition can miss these special cases |
| 597 | Multi-hit damage calculations need updating | Damage ranking / KO estimates may be wrong |
| 617 | Consider disabling crits except where guaranteed | Critical damage assumptions are unresolved |
| 846 | Player damage check should not apply this correction to guaranteed critical hits | KO-risk estimation can be wrong for guaranteed crits |
| 893–894 | A helper was not created; thaw moves, recharge and Truant need handling | Turn availability / action eligibility gaps |
| 958 | Add `anyValidDamageRolls` to more checks | Some move bonuses may be awarded without valid damage |
| 1017, 1040 | Doubles bonus for spread speed-reduction / spread attacks missing | Doubles scoring incomplete |
| 1307, 1376, 1409, 1444 | Doubles updates needed for Protect, Tailwind, Trick Room and Helping Hand/Follow Me | Context-sensitive support scoring incomplete |
| 1795, 2116 | Doubles updates needed for status / Coaching | Partner-aware move evaluation incomplete |
| 2175, 2194 | Sun-based recovery is deferred and uses an incorrect placeholder recovery fraction of 1 | Recovery choice can overestimate healing in weather |
| 2301–2304 | Encore case is not specified by the guide; implementation author assumes a score | This is an assumption, not a confirmed Run & Bun rule |

### 16.4 Material discrepancies between guide and community code

These differences must remain visible in the evidence ledger; do not silently merge them:

- **Coaching:** the guide describes a positive score in qualifying doubles cases; the inspected code currently applies -20 and marks doubles update as TODO.
- **Sun-based recovery:** the guide describes weather-adjusted healing; the code comment says the current fraction is temporarily set to 1 and needs correction.
- **Encore:** the code explicitly says the guide does not specify the faster-but-not-encouraged case and the author assumes a score. Treat that branch as low-confidence.
- **Multi-hit / critical damage:** the code openly flags unresolved calculations, so any apparent numerical agreement with the guide is not sufficient validation.
- **Doubles:** a guide-described doubles bonus does not establish that this community implementation supports the relevant interaction.

### 16.5 README bug list — keep separate from AI-specific TODOs

The README's general known issues include:
- Collision Drive / Electro Drift type checking reuses the first defender type for both checks;
- Triage healing detection uses `move.drain` rather than `move.flags.heal`;
- status-applying moves can still receive +6 when the target already has a status;
- Sitrus/Figy Berry plus Unburden does not update defender speed;
- Triple Axel / Triple Kick base-power handling is acknowledged as problematic.

These are calculator/mechanics defects, not all direct AI scoring defects. They can nevertheless corrupt AI damage or tactical predictions. Keep them in a separate calculator-reliability bucket.

### 16.6 Test fixtures required by this audit

Before declaring the reproduction complete, create explicit fixtures for:
1. equal-score move tie and probability split;
2. highest-damage distribution with overlapping damage rolls;
3. fast KO, slow KO, and priority KO;
4. guaranteed critical hit versus ordinary critical probability;
5. multi-hit move and each hit-count branch;
6. target immune to a damaging move and invalid damage-roll filtering;
7. recovery at 40%, 50%, 66%, 70%, 85%, and 100% HP for both speed orders;
8. Toxic status and damage >= recovery amount;
9. Sun-based recovery with the actual Gen 9 healing fraction;
10. Coaching, Helping Hand, Follow Me, Protect and spread attacks in doubles;
11. Encore when faster/slower and encouraged/not encouraged;
12. switch-in tie-break and special-case Pokémon;
13. status move against already statused target;
14. Truant, recharge, thaw and sleep move eligibility.

No fixture has been executed in this documentary pass. The list is a proposed validation plan, not test results.


## 17. Exhaustive special-case branch index from `generateMoveDist`

The following index was extracted from the inspected 2,621-line `ai.ts` file by enumerating conditional branches that inspect `moveName`, call `isNamed`, or call move-family helpers. It is a navigation index, not proof that each branch matches the guide or that every move in the game is covered.

| ai.ts line(s) | Special-case branch / move family |
|---:|---|
| 986 | Damaging trapping moves |
| 1023 | Skitter Smack, Trop Kick, Snarl, Mystical Fire, Breaking Swipe |
| 1045 | Acid Spray |
| 1055 | Future Sight |
| 1075 | Relic Song |
| 1093 | Sucker Punch used last turn |
| 1106 | Pursuit |
| 1143 | Fell Stinger |
| 1166 | Rollout |
| 1175 | Stealth Rock |
| 1206–1237 | Spikes / Toxic Spikes |
| 1249 | Sticky Web |
| 1272 | Protect / King's Shield / related shields |
| 1332 | Imprison |
| 1352 | Baton Pass |
| 1375 | Tailwind |
| 1401 | Trick Room |
| 1427 | Fake Out |
| 1445 | Helping Hand / Follow Me |
| 1454 | Final Gambit |
| 1478 | Terrain-setting moves |
| 1506 | Light Screen / Reflect |
| 1541 | Substitute |
| 1571 | Explosion / Self-Destruct / Misty Explosion |
| 1617 | Memento |
| 1668 | Thunder Wave / Stun Spore / Nuzzle / Glare |
| 1707 | Will-O-Wisp |
| 1739 | Trick / Switcheroo |
| 1769 | Yawn / Dark Void / Grass Whistle / Sing / Hypnosis |
| 1809 | Toxic / Poison Gas / Poison Powder |
| 1850 | Power-Up Punch / Swords Dance / Howl and setup exceptions |
| 1869–1979 | Offensive and defensive setup families, including Overheat/Leaf Storm and bulk-up style branches |
| 1980 | Agility / Rock Polish / Autotomize |
| 1997 | Tail Glow / Nasty Plot / Work Up |
| 2025 | Shell Smash |
| 2053 | Belly Drum |
| 2087 | Focus Energy / Laser Focus |
| 2117 | Coaching |
| 2127 | Meteor Beam |
| 2146 | Destiny Bond |
| 2179 | Morning Sun / Synthesis / Moonlight |
| 2211 | Recover / Slack Off / Heal Order / Soft-Boiled / Roost / Strength Sap and recovery overflow |
| 2248 | Rest |
| 2275 | Taunt |
| 2306 | Encore |
| 2338 | Counter / Mirror Coat |
| 2401 | Magnet Rise |
| 2442 | Empty move slot / no move |
| 2451 | Sleep Talk |
| 2461 | Flame Charge |
| 2472 | Powder moves |
| 2484 | Status move when target already has a status condition |
| 2493 | Leech Seed against Grass type |
| 2502 | First Impression outside first turn out |
| 2512 | Smack Down / Thousand Arrows and grounding |
| 2521 | Reusing an already-active weather condition |

### 17.1 Branches requiring special caution

- The index contains explicit TODOs and assumptions; presence of a branch does not mean its rule is complete.
- Some branch conditions are compound and span multiple lines; ranges above identify the principal entry line rather than the full complete condition.
- Generic scoring, damage distribution and final probability conversion are not listed as move-specific branches.
- The `statusApplyingMoves` fallback list is explicitly incomplete in the README; a branch that checks this list must not be mistaken for comprehensive status-move coverage.
- The code includes special cases not necessarily enumerated in the written guide. These must be tagged “community-code-only / needs primary evidence” until corroborated.
- The README and code may evolve. This index is pinned to blob SHA `f60db1264b0a53b10f7e5c9ebec224ffc4bc5c28`; re-run the index when the source blob changes.

## 18. Next pass: evidence ledger, not more paraphrase

The next useful deliverable is a row-per-branch evidence ledger with columns:
`branch`, `guide citation/page`, `code lines`, `condition`, `score delta`, `probability`, `Gen 9 compatibility`, `known defect`, `confidence`, `fixture ID`.

Do not mark the Run & Bun reproduction “complete” based only on the move-family inventory. Completion requires resolving each branch against the primary guide or recorded in-game observation, documenting unknowns, and running deterministic fixtures against Sunset Arise's Gen 9 battle engine.
