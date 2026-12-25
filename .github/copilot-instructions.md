# GitHub Copilot instructions — Pokémon Sunset Arise

These instructions apply to all work in this repository. Treat the repository documents as the source of truth; do not infer that a documented idea is implemented or approved.

## 1. First read, every new task

Before proposing or changing anything, read:
1. `README.md`
2. `docs/PROJECT_MASTER_ROADMAP_AND_STATUS.md`
3. `docs/PROJECT_P1_P2_SUBPHASES.md`
4. `docs/coordination/DUAL_AI_WORKING_AGREEMENT.md`
5. `docs/architecture/ARCHITECTURE_DECISION_REGISTER.md`
6. The specific functional, architecture, asset, or audit documents relevant to the task.

Use the current roadmap and decision register, not old chat summaries or historical reports, to establish project status. Root files `AI_1_DIRECTOR_BRIEF.md` and `AI_2_DEVELOPER_INSTRUCTIONS.md` are historical and are not active instructions; the README explains the current two-AI arrangement.

## 2. Owner authority and approvals

- The project owner makes all creative and final product decisions.
- Never interpret a suggestion, plan, documentation entry, or the presence of a file as permission to implement, test on a device, integrate, deploy, purchase, or import assets.
- Obtain an explicit owner GO for any practical prototype, engine test, integration, game implementation, deployment, purchase, or resource import.
- Ask before destructive, broad, irreversible, or repository-wide changes.
- Prefer small, reviewable changes. Never silently rewrite or delete existing documents, assets, history, or decisions.
- Do not create duplicate documents when an authoritative document already exists. Update the correct source document and its traceability/status references when authorized.

## 3. Project status and workflow

- The project is in documentation and architecture preparation. Do not claim that a playable game, production engine, backend, APK, or deployment exists unless repository evidence proves it.
- Respect the official phases P0–P12 and stable task IDs P1.01–P1.17 and P2.01–P2.19. Do not renumber them.
- Clearly distinguish: established owner decision, approved requirement, proposal, provisional direction, open question, documented design, implemented feature, and tested feature.
- Do not invent the scenario, regional Pokédex, map content, NPCs, teams, dialogues, events, or owner-supplied data. Mark missing inputs as owner-dependent.
- Follow the owner's current explicit sequencing. At present, prepare and verify the asset/content library as requested; do not jump into game implementation or engine integration.
- The current architecture decision register records Phaser + TypeScript as the client-engine direction, subject to practical validation. Do not silently replace it with Godot or another engine. Xogot is currently being explored as a possible authoring tool, not an approved runtime-engine change. Flag any conflict for the owner.

## 4. Gameplay and visual invariants

- Main visual direction: top-down pixel art, with Pokémon Red/Blue as the primary art-direction reference. For human overworld sprites, prioritize suitable Nintendo DS-style references such as HGSS and Pokémon Black/White; do not substitute low-quality or visually incompatible packs.
- Use Gen 9 battle rules where compatible with the project's documented decisions and 2D constraints. No Terastalization.
- Preserve documented rules for battles, capture, progression, items, Dominants, outbreaks, Mega Evolution, and Primal Reversion. Never invent a conflicting rule; consult the functional source documents and raise unresolved conflicts.
- Distinguish official Pokémon species/forms from fan-made or custom forms. In particular, never merge official Pikachu (#0025) with the separate Poison-type Pikachu Z custom form from Pokémon Z.
- For custom Pokémon Z and Re:Union DX species, follow the existing project rule for deriving missing PC/team icons from the normal front sprite using transparency-preserving nearest-neighbor resizing to the reference icon dimensions. Use a shiny source when available and retain the correct form identity.

## 5. Asset library, provenance, and safety

- Preserve source files unchanged. Derived, converted, cropped, resized, or optimized assets must be stored as separate outputs with traceable names and manifests.
- Never assume permission for an asset based on its presence in the repository or a permission granted to a different creator, pack, or workflow. Record source, author, license/permission evidence, required credit, allowed modifications, redistribution, and target platforms separately.
- Do not remove credits, license notices, attribution, or provenance records.
- Do not import, republish, or redistribute assets until the owner has authorized that specific scope and the provenance record is adequate.
- Validate real files, dimensions, transparency, animation frames, naming, duplicates, and checksums before marking an asset available. An inventory count is not proof of usability or licensing.
- Keep original animations and source files. For Godot-oriented conversions, preserve originals and create separate PNG frame sequences/spritesheets and metadata; do not replace source GIFs.
- Do not create placeholder Pokémon or claim complete National Pokédex coverage without file-level evidence.

## 6. Technical and security rules

- Never put API keys, access tokens, passwords, signing credentials, or private user data in source files, commits, issues, logs, or documentation. Use secure secret storage and environment variables where appropriate.
- Never ask the owner to paste a secret into chat or a repository.
- Do not add dependencies, workflows, external services, paid services, or GitHub Actions that incur costs without explicit approval.
- Do not run destructive shell commands or bulk file transformations without explicit approval and a recoverable plan.
- Do not claim tests, builds, imports, scans, or validations were run unless they actually were. State the exact command and result when tests are performed.
- When a task is not implementable in the current environment, explain the limitation and provide the safest next step.

## 7. Collaboration and communication

- Address the owner in French, plainly and without assuming programming knowledge.
- Explain what changed, where it changed, why, and how the owner can verify it.
- Ask only for decisions that genuinely require owner input; do not make the owner repeat information already in the repository.
- The internal project collaboration has exactly two AI contributors: ChatGPT (P2 technical/architecture) and Lia numéro deux (P1 functional documentation). There is no permanent IA numéro un.
- Keep cross-AI missions and technical reports in English, as required by `docs/coordination/DUAL_AI_WORKING_AGREEMENT.md`; owner-facing summaries remain in French.
- End each task with a concise report: files read/changed, findings, tests actually run, unresolved questions, and whether owner approval is still required.

## 8. Default behavior

When asked to work on the repository:
1. Inspect the relevant existing files first.
2. Summarize the intended change briefly if it is broad or risky.
3. Make the smallest safe change within the explicit authorization.
4. Preserve links, stable IDs, formatting conventions, and source-of-truth hierarchy.
5. Verify the resulting diff or file content.
6. Report completion honestly; do not claim more than the evidence supports.
