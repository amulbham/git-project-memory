# The Project Outlives the Chat — Earned Glossary v0.3

> **Current author-approved reconciliation (2026-12-07):** Retain four earned concepts: SPS, continuity by reference, Construction History (actual development distinct from partial retained records), GPM (historical Git-backed SPM). No new terms. Historical material below retained; current STATE and outline govern next action.

> **Controlling terminology decision — 2026-12-05 (author approved):** SPS remains the substrate-independent architectural concept. Git Project Memory (GPM) is the forward-looking name for the Git-backed architecture and operating methodology previously developed as Shared Project Memory (SPM). Within this project's historical Git-backed usage, SPM and GPM refer to the same evolving methodology; do not equate all possible shared-memory systems with GPM. Preserve historical names, paths, citations and canonical SPM v0.2 unchanged. New article prose and public documentation use GPM. Git preserves committed state transitions, not complete Construction History or rationale; intentional checkpoints and decision records enrich the retained trace. Public evergreen foundation: SPS.md, GPM.md, ARCHITECTURE.md, OPERATING_CYCLE.md, INITIALIZATION.md. Planned public repo rename to git-project-memory is owner-managed; verify actual URL before changing links. This amendment supersedes earlier forward-looking SPM naming, not historical evidence. No merge or manuscript rewrite authorized.


> **Approved SPS reconciliation — 2026-12-05:** Shared Project State (SPS) names the existing general architectural concept, not a fifth glossary concept: persistent, addressable representation of current work, relevant developmental records and governing decisions, accessible to authorized participants across sessions. SPM is the architecture and operating methodology for constructing, maintaining and recovering SPS; Git-backed SPM is our reference realization. Continuity by reference remains the mechanism; Construction History remains actual development, not its partial records. F00 green box represents SPS. Sections 2–3 refinements approved (continuity of work vs intellectual development; architecture, operations, reference-guided initialization). Public companion blueprint approved with five evergreen documents including SPS.md, two annotated templates and one curated actual article example. Continue mapping before prose; no private transfer, canonical SPM amendment or merge.


**Date:** 2026-12-01
**Status:** Author-approved **four-concept core** for working editorial consistency. This is a small article, not a new formal conceptual framework; the final article may use ordinary language instead of naming every entry.
**Authority:** Project-centered direction in `Manuscript_Through_Line.md`; section map in `../assets/outline.md` v0.4; actual approvals in `IWL.md`. The prior, fuller v0.2 glossary remains in Git history. **Canonical SPM specification `EXTERNAL-RECORD-007` v0.2 is unaffected.**

## Earned core — four concepts only

| Concept | Minimal working meaning | Why earned / essential boundary |
| --- | --- | --- |
| **Shared project state** | Maintained, addressable records of a project's current objective, accepted work, decisions, unresolved issues, relevant source references and next steps that persist beyond a particular chat. | **Central architectural object:** Asana tasks, research-paper SPM and website Planner state demonstrate different scales. Not the entirety of thought, truth, or an automatic authority. |
| **Continuity by reference** | An appropriately connected later chat or agent retrieves relevant project state using a task/project address rather than inheriting or recreating the previous conversation. | **Central operational mechanism:** same agent later and fresh chat/same model first; other models/providers only when compatible access, instructions and verification are arranged. Retrieval alone is not correct continuation. |
| **Construction History — and its recoverable records** | *Construction History* in *The Cybernetics of Mathematical Discovery* V17.8 is the actual sequence of choices, representations, constraints, adaptations and prior states that produced a system. Git commits/diffs, Asana comments/activity, checkpoints and IWLs preserve **selected, incomplete records** of such development, with varying amounts of rationale. | **Necessary distinction:** current result is not the same as its path; chronological logs do not automatically explain *why*, and retained history need not be complete or causal evidence of better performance. Avoid inventing a separate capitalized term for the records. |
| **Shared Project Memory (SPM)** | The author's operating research repository method for maintaining project STATE, accepted assets, historical checkpoints, decision ledgers where appropriate and Git-versioned provenance for cross-session work. | **Specific existing implementation/case**, not a synonym for all project memory or a claim to invent Git, project workspaces, security controls or proven model interchangeability. Canonical SPM v0.2 unchanged. |

## Essential distinctions — use ordinary prose, not new glossary entries

- **Why this matters:** sustainable long-term AI-assisted intellectual work and collaboration. This is the **practical aim**, not a new named mechanism or a measured empirical outcome. For the author, shared project state has substantially reduced dependence on one long-running chat.
- **Current snapshot / visible change / reason / authority:** The latest state says what exists; Git and Asana can record parts of what changed; deliberative notes can say why; human-approved statuses determine what governs now. These four jobs need not be four formal terms.
- **Human, project, assistant:** The human owns intellectual judgment and approvals; the project retains accepted recorded work and selected history; the assistant/model contributes temporary active capabilities.
- **Provider Projects:** ChatGPT and Claude have their own reusable project contexts. They solve a related cross-chat problem. External Asana/GitHub-based state can also be accessed by multiple **appropriately connected** provider environments, without requiring the same private provider memory. Provider Projects can themselves use external sources; their semantics vary.
- **Cross-provider does not mean “out of the box everywhere”:** A supported ChatGPT/Claude/other integration may be convenient to connect, but availability, permissions, specific read/write operations, branch selection, instruction compatibility and correct state interpretation must be established. Shared external records can make handoff *possible*, not guarantee it.
- **History ≠ validity:** Provenance can explain where choices came from but not prove correctness. Preserved framing can inform reconsideration or propagate inherited assumptions.
- **Permissions:** Human authority, scoped delegated access, an independent agent principal and write approval may matter when multiple actors operate on the same project. These are relevant *established* concepts, not novel pillars for this paper.
- **Reconstruction:** A person can restart work with an imperfect record; the next assistant must sometimes admit what it cannot recover or verify.

## Candidate / supporting vocabulary — **not earned as article glossary**

Potential expressions include *project-centered work*, *session continuity*, *task-memory unit*, *governed handoff*, *workflow portability*, *decision continuity*, *source of truth*, *long-term AI collaboration*, and *sustainable AI-assisted intellectual work*. Use naturally when appropriate; do **not** introduce formal definitions solely for symmetry.

Existing external/technical terms may be explained where encountered (*principal*, *authentication*, *authorization*, *IWL*, *checkpoint*, *Planner*, *Executor*), without elevating them to new theory.

Detailed *Path-Locking*, *Inherited Path-Lock*, *epistemic blindness*, *constitutive dependence*, and related historical concepts retain their definitions in Mathematical Discovery V17.8 and earlier glossary history; they are not required vocabulary for this short practical article.

## Admission rule

Introduce a named concept only if all three are satisfied:
1. **Necessity** — the distinction is important and ordinary phrasing is inadequate;
2. **Demonstration** — there is a real scene, artifact or workflow that makes it visible;
3. **Explanatory responsibility** — the term earns its place across the article, not only in a single decorative sentence.

If prose can explain the mechanism without naming a term, **prefer prose**. A term can be admitted later by an explicit author-reviewed decision and a revised glossary entry; do not retroactively claim it was earned.

**Resume:** This v0.3 glossary intentionally shrinks v0.2. Read the current Through-Line, outline and IWL before drafting, and keep source claims/approvals distinct from conceptual language. No current article manuscript or publication decision is implied.

## Controlling framing refinement — 2026-12-08
Author-approved framing (2026-12-08): the project is the unit of continuity; individual conversations are temporary working surfaces. Curate shared project state (SPS), not a particular conversation as the prerequisite for continuity. SPS is the durable addressable representation, continuity by reference connects working surfaces to it, Construction History is actual development (only selected records retained), and GPM is the Git-backed implementation methodology. Chats may still be valuable and preserved. Finite context motivates the shift but is not its necessary condition. No new glossary term or thesis replacement. §1 lived problem, §2 explicit inversion, §3 operational realization, §4 RUN-001 demonstration, §5 RUN-002 extension. RUN-001 article compression: establish state, curate decisions and rationale, replace working surface, recover cumulative development; 300–400 words candidate. Exact-input private archive checkpoint EXT-REF-003; 12 RUN-001 inputs available, including B's additional read-only evidence request. No authenticated full traces or public private-link disclosure.
