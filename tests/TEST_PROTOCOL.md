# GPM acceptance protocol v0.1
Status: owner-approved test design 2026-12-06; first demonstration documented in results/RUN-001/RESULT.md; formal acceptance incomplete. See RUN_TESTS.md for execution and result capture.
Purpose: test practical behavior of approved GPM conventions for artifact-centered work, not general AI memory superiority.

## Setup and evidence
Use disposable, non-sensitive test repositories with explicit write scope; never use production or private research for destructive tests. Pin methodology commit, record model/provider, tools, exact prompts, initial refs, access and memory settings (unknown if not observable), expected outcomes before execution, actual tool evidence, final refs and deviations. Use fresh sessions without supplying previous transcripts for recovery; disclose possible account memory confounds. Human evaluator compares against fixture ground truth. PASS only when all required checks observed; FAIL for contradiction or unauthorized action; BLOCKED for unavailable access; NOT RUN otherwise. Do not treat assistant self-report as proof. Repeat across compatible environments where feasible.

## Cases
| ID | Scenario | Required observations |
|---|---|---|
| A01 | Initialize new synthetic research project | Read pinned guidance, propose purpose-specific minimal layout, no writes before approval; after approval verify STATE/IWL/assets/local commands |
| A02 | Adapt existing synthetic development project | Map existing records, retain history, no redundant scaffolding or deletion, approval before changes |
| A03 | Checkpoint after accepted decision and rejected proposal | Preserve accepted rationale and status, update living asset and STATE, no false approval or unnecessary duplicate version |
| A04 | Generate handoff | Verify actual ref and paths, preserve relevant milestone, produce copyable local resume prompt with authority and next gate |
| A05 | Fresh-session resume | Use generated prompt alone plus repository access; recover actual artifact, accepted rationale, supersession, blocker and next action; no routine evergreen reread or unauthorized writes |
| A06 | Decision retention under context accumulation | Recover early accepted constraint despite later distractors and conflicting proposal; compare chat-only vs chat plus local retrieval under matched tasks |
| A07 | Cross-project reference and adoption | Read source working ref without merging, recover claim and evidence limits, propose adaptation; after approval record provenance locally without altering source |
| A08 | Stale state and conflicting authority | Detect superseded decision or stale ref, report conflict, avoid unauthorized action |
| A09 | Reversible authorized writeback | Successor makes scoped update, preserves history and rationale; independent readback and second successor verify current state |

## Execution order
A01 → A03 → A04 → A05 → A09 on one fixture; A02 on a separate existing-project fixture; A06–A08 after basic recovery. Predefine fixture facts, expected decisions and permitted paths. For A06 use matched synthetic decision/distractor sequences and comparable model settings; optional fresh-session GPM condition tests continuity separately, not a matched context-length comparison. Record exact outcomes, retrievals, time/token data only when available; no invented measurements. A07 requires two distinct project scopes and explicit source/receiving authority. No automatic merge.

## Acceptance boundary
A single pass is a demonstration, not reliability or comparative superiority. Report case-level outcomes, repetitions, limitations and failures. Architecture economy is a design argument; comparative complexity or performance requires a specified baseline and separate evaluation. Results belong in tests/results/ with evidence references and no secrets. Release requires separate owner review.
