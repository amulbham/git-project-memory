# GPM architecture
Status: v0.4 reference for the v0.1.0 release candidate. IWL responsibility and event-driven cadence approved; formal behavioral validation incomplete.

GPM combines native Git infrastructure, intentional memory structure and operating procedures. See SPS.md and GPM.md.

## Invariant memory layer and purpose-dependent asset layer
The invariant layer standardizes responsibilities and preservation conventions, not mandatory directory layouts. STATE, IWL or equivalent, and event-driven milestone checkpoints describe and preserve the development of the work. Git supplies the retained version history across both layers. The asset layer contains the actual purpose-specific work and authoritative references; it is not necessarily a directory named assets. Some artifacts (such as a ticket or review record) also carry memory responsibilities. Map them explicitly rather than duplicate them.

| Responsibility | Research example | Development example |
|---|---|---|
| Current state | STATE.md | planner/STATE.md |
| Decision lineage | IWL.md | IWL.md or architecture decision register |
| Milestone context | checkpoints/ | planner/checkpoints/ |
| Purpose-specific assets | manuscript, outline, through-line, glossary, figures | roadmap, tickets, specifications, code, tests, audits |

Examples are illustrative, not required layouts. A project may distribute these responsibilities across scoped workspaces and branches; resolve authority and references explicitly.

## Document responsibilities
| Record | Responsibility |
|---|---|
| STATE.md | Current objective, accepted work, authority, blockers and next gate |
| IWL.md | Standard decision ledger: consequential decisions, rationale and lineage |
| Purpose-specific assets or authoritative references | Actual work products |
| checkpoints/ | Milestone reasoning records and recovery context |
| HANDOFF.md | Stable navigation and operating instructions when needed |
| Git history | Retained committed content and transitions |

Minimal suggested structure: STATE.md, IWL.md, working files and checkpoints/ as needed. An empty ledger may be initialized; existing equivalent decision records can satisfy its responsibility. Do not duplicate existing systems. Developed projects may add through-line, glossary, evidence register and domain-specific records. Coordinated projects may add scoped roles, tickets, branch policies and verification records. These are scaling patterns, not maturity requirements.

## Intellectual Work Ledger (IWL)
Use a Markdown ledger with stable IDs, date, decision, rationale, status and affected artifact references. Include authority, alternatives, evidence and supersession links when material. Record consequential choices, not every turn. Preserve prior decisions and append explicit supersession or correction events. An accepted decision is not necessarily a verified factual claim or permission to execute. Proposed entries remain proposals until approved. Git history preserves edits but the ledger should expose meaningful lineage without requiring exhaustive diff traversal.

Example (synthetic):
| ID | Date | Decision and rationale | Status | References |
|---|---|---|---|---|
| D-001 | YYYY-MM-DD | Use a single manuscript to avoid competing current drafts | Accepted by owner | assets/manuscript.md |
| D-002 | YYYY-MM-DD | Replace D-001 with separate review branch because parallel review is required | Accepted by owner; supersedes D-001 | branch policy |

Preserve consequential intellectual status: proposed, accepted, explicitly rejected, considered but unselected, superseded, unresolved, or addressed within a stated scope. These are distinctions, not a mandatory enumeration. Addressing a question does not imply final artifact acceptance. Attribute rationale to its actual source: owner-stated reasons, assistant interpretations and unknown rationale must remain distinguishable.

Optional extensions: open questions, evidence and deferred ideas. Keep ledger entries concise; link longer reasoning to checkpoints. Do not silently reinterpret prior decisions.

## Authority
Resolve current branch/ref and explicit precedence. STATE routes to current artifacts; IWL explains accepted decisions and supersession; checkpoints preserve milestone context; Git establishes retained versions. None alone proves factual truth. Escalate conflicts instead of choosing solely by timestamp. Keep STATE focused on current governing state and HANDOFF on current navigation and conventions; retain historical instructions in Git and checkpoints. If historical material remains inline, explicitly mark its supersession and make controlling instructions prominent.

## Asset lifecycle and native Git versioning
Prefer one authoritative living asset for ordinary revisions (e.g. outline, manuscript, glossary). Use Git commits, diffs and optionally tags to recover historical states rather than multiplying versioned filenames. Preserve distinct assets when independent use, publication, release, comparison, retention or coexistence warrants it. Branches can support competing development lines. Checkpoints remain intentional milestone records, not duplicate snapshots of every asset; link exact retained versions where useful. Declare the current authoritative asset and preserve release provenance. Git history depends on retention and access; archive separately where those requirements warrant it.

## Optional program-level organization
Multiple projects may retain independent STATE, IWL, assets and checkpoints while a program hub maintains a project map, related-work references and integration conventions. The hub routes discovery, not intellectual authority. Working branches can be read before integration; separate repositories are also valid. Preserve source repository, ref or commit, path, evidence status and relevant constraints when referencing work. A monorepo, staging branch and program hub are optional scaling patterns.
