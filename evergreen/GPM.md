# Git Project Memory (GPM)
Status: v0.3 reference for the v0.1.0 release candidate; formal behavioral validation incomplete.

## Definition
Git Project Memory is a Git-based architecture and operating methodology for constructing, maintaining and recovering [Shared Project State](SPS.md). Previously developed under the name Shared Project Memory (SPM), GPM names the specific Git-backed methodology. Historical references to that methodology remain valid; other shared-memory architectures are not necessarily GPM.

## Why Git
Git is more than a location for documents. It provides versioned snapshots, inspectable differences, parent relationships and addressable commits. Branches support separate lines of development; merges integrate changes. A shared remote enables authorized participants to exchange retained states. Hosting services may add review, permissions and automation; these are not native Git guarantees.

| Git capability | GPM use |
|---|---|
| Commits and parent relationships | Record selected project transitions |
| Diffs | Inspect changes to artifacts and records |
| Commit identifiers | Reference exact retained states |
| Commit messages | Narrate consequential changes and reasons |
| Branches | Separate development lines and alternatives |
| Merges | Integrate reviewed changes |
| Shared remote | Exchange project state across environments |

Git records committed content, not unrecorded reasoning. History can be rewritten or lost; branches and merges do not automatically establish intellectual agreement.

## Intentional memory structure
GPM complements Git with an invariant memory layer (STATE, IWL or equivalent, milestone checkpoints when warranted) and a purpose-dependent asset layer (actual work products and authoritative references). Handoff instructions are added when useful. STATE identifies current objectives, accepted work and the next gate. Checkpoints preserve context, constraints, reasons, alternatives, aligned outputs and unresolved issues. A checkpoint is written for a successor who was not present, not as a transcript of the conversation.

The repository is a primary reference for project continuity, subject to explicit authority and external verification where needed. Retain relevant developmental records rather than indiscriminately storing all conversation content.

## Operating cycle
Resume: resolve the project and current ref; read STATE, relevant IWL entries and selected records; identify accepted decisions, uncertainty and next authorized action.
Work: develop proposals, evaluate evidence and obtain alignment; distinguish proposals from accepted decisions.
Checkpoint: preserve consequential outcomes and rationale, update current state, check freshness, commit coherent changes and verify readback. Push or publish only when authorized.

## Adaptation
Start with STATE, IWL or equivalent, purpose-specific working artifacts and checkpoints as needed. Preserve common memory responsibilities while adapting the asset layout to the project. Add specialized records only when they serve a responsibility. A monorepo is an optional scaling pattern, not a requirement.

## Limits and provenance
GPM builds on the earlier Git-backed SPM v0.2 methodology, retaining Resume / Work / Checkpoint, selective retrieval and explicit precedence. This public draft is an evolved explanation, not a claim of validated universal performance. Git does not guarantee factual accuracy, complete Construction History, successful recovery, authorization or conflict-free collaboration. Test those properties under stated conditions.

## Decision preservation
IWL.md (or an equivalent existing ledger) is a standard responsibility. Record consequential accepted decisions and rationale with stable identifiers and explicit supersession. Human-requested or assistant-recommended event-driven checkpoints consolidate milestones before context-induced drift threatens continuity. See ARCHITECTURE.md and OPERATING_CYCLE.md. No per-turn writes or fixed context threshold are required.

## Cumulative work and reuse
GPM supports cumulative artifact development, reconsideration of prior states, parallel exploration, selective cross-project reuse and extraction of reusable methodology. Git refs and paths allow authorized readers to inspect actual work before integration. These are supported capabilities, not guarantees of discovery, correct adoption, productivity or comparative superiority.

## Architectural economy
For artifact-centered work, GPM reuses Git and ordinary files rather than requiring a dedicated memory database, embedding pipeline or custom version store. This is a design rationale, not measured superiority. Git literacy, compatible access, explicit authority, retrieval and maintenance remain necessary; specialized memory systems may better serve automatic episodic recall or high-frequency state.
