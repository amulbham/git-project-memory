# GPM architecture
Status: v0.1 review draft. IWL responsibility and event-driven cadence approved; wording remains under review.

GPM combines native Git infrastructure, intentional memory structure and operating procedures. See SPS.md and GPM.md.

## Document responsibilities
| Record | Responsibility |
|---|---|
| STATE.md | Current objective, accepted work, authority, blockers and next gate |
| IWL.md | Standard decision ledger: consequential decisions, rationale and lineage |
| assets or existing working files | Actual work products |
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

Optional extensions: open questions, evidence and deferred ideas. Keep ledger entries concise; link longer reasoning to checkpoints. Do not silently reinterpret prior decisions.

## Authority
Resolve current branch/ref and explicit precedence. STATE routes to current artifacts; IWL explains accepted decisions and supersession; checkpoints preserve milestone context; Git establishes retained versions. None alone proves factual truth. Escalate conflicts instead of choosing solely by timestamp.
