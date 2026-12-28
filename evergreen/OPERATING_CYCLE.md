# GPM operating cycle
Status: v0.4 reference for the v0.1.0 release candidate; event-driven cadence and IWL responsibility approved. Formal behavioral validation incomplete.

## Resume
Resolve project address, intended branch and current ref. Compare the live HEAD with any supplied anchor; report divergence and reconcile before proceeding. Pin retrieval to the resolved commit wherever tooling permits; disclose if a consistent snapshot cannot be established. Read STATE, relevant IWL entries and selected checkpoints/artifacts. Report objective, accepted decisions, gaps and next authorized action. Reconcile the relevant decisions and checkpoint claims against the actual authoritative artifact and relevant diff, not just against other memory records. Identify current controlling instructions and distinguish superseded history. Do not replay all history by default. Resolve the purpose-specific asset map and authoritative versions; retrieve only the work and memory records relevant to the task.

## Work
Develop proposals and evaluate evidence in active context. Capture consequential decision candidates. Distinguish approval of direction, artifact acceptance, verification and execution permission. Avoid writes for ordinary discussion.

## Event-driven cadence
- Routine work: no mandatory repository update each turn.
- Consequential accepted decision: record IWL entry at next authorized coherent write; update affected artifacts and STATE if needed. Do not wait for session end if loss would matter.
- Meaningful milestone: create a checkpoint with context, constraints, decisions/reasons, alternatives, aligned outputs, open issues and resume point; reference ledger IDs.
- Session handoff or context transition: checkpoint if relevant work or unresolved state is not already recoverable. Otherwise reuse existing records and confirm STATE is current.
- Periodic review (optional): reconcile stale links, open decisions, supersession, evidence and next gates. Frequency depends on project activity.

## Checkpoint and commit
Recheck live HEAD against the inspected snapshot and confirm permission. Prepare affected purpose-specific assets, ledger entries and milestone checkpoint where warranted. Link decision IDs to affected assets and their retained versions where useful; preserve external references with freshness and access limits. Update STATE last in the prepared bundle. Verify consistency and freshness, then commit the coherent bundle where tooling supports it; otherwise disclose partial writes and reconcile before handoff. Narrate what changed and why. Push only with authorization. Read back exact committed state. If concurrent changes or conflicting authority appear, stop and reconcile rather than overwrite.

A checkpoint is written for someone who was not present. It is not a transcript. An IWL entry is a compact decision record; a checkpoint captures the broader milestone. Link rather than duplicate. Do not fabricate missing rationale or evidence.

## Reconcile accumulated state

At an authorized checkpoint, keep STATE current by replacing outdated entries. Preserve consequential decisions and their reasons in IWL or an equivalent record, milestone context in checkpoints when warranted, and exact prior versions in retained Git history. Retain any binding constraint, unresolved obligation, current artifact reference and next approval gate. Update optional HANDOFF only when navigation or operating conventions change.

If STATE or HANDOFF has become a historical log, propose a scoped reconciliation before writing:

1. Identify the actual governing ref and retain the exact prior record at a reachable version. If history is not safely retained or Git is absent, preserve an authorized dated snapshot or equivalent before replacing anything.
2. Classify content: current authority and obligations, consequential decision lineage, milestone context, obsolete instructions, and unresolved conflicts. Reconcile against the actual work; never assume the latest dated entry is authorized.
3. Propose a concise current record using the [core STATE template](../templates/core/STATE.md) or equivalent, with references to the retained reasons and evidence. In a combined note, separate the current-state section from decision/history sections. Keep historical records intact and avoid duplicate copies where the existing retained version suffices.
4. Obtain approval for the exact changes. Verify that active constraints, unresolved issues, authoritative work and next permitted action remain recoverable; reopen the saved record and its governing references at the intended revision. Check before/after size as a diagnostic, not a pass criterion. If gaps or conflicts remain, flag them and stop affected work rather than silently removing them.
5. For a material consolidation, recommend a read-only fresh-session recovery check against the old governing state and actual work. Record what was actually verified; static readback is not behavioral acceptance.

This is maintenance of the same project, not new scaffolding, history rewriting, or permission to prune evidence. No automatic migration.

## Checkpoint initiation and context drift
The human may request a checkpoint at any time. The assistant should proactively recommend one after consequential decisions accumulate, at a meaningful milestone, or when continuity is at risk. Preserve accepted decisions promptly in the IWL at an authorized write boundary; checkpoint broader context before it becomes difficult to recover. Context length is a secondary signal, not a fixed threshold. Re-read relevant authoritative records during the same session when needed, not only at handoff. This is intended to mitigate lost-in-the-middle and decision drift, not a demonstrated guarantee or measured improvement. Recommendation does not confer write permission.

## Asset revision convention
For ordinary revisions update the authoritative living asset and rely on retained Git history. Create a separate versioned asset only when independent use, release, comparison or retention warrants it. Record consequential lifecycle decisions in IWL and update STATE references when authority changes. Do not duplicate working files merely to preserve a revision.

## Local operating commands and session handoff
Once onboarded, project-local conventions define 'Let's checkpoint' as the broad preservation operation, not mandatory creation of a checkpoint file. 'Prepare a handoff and give me the prompt for a new chat' invokes checkpoint reconciliation, creates or updates HANDOFF when needed and generates a concise project-specific resume prompt with verified repository/ref, paths, task and authority boundary. Subsequent sessions read local records; evergreen guidance is needed only for onboarding, missing conventions or deliberate methodology changes. See ../prompts/README.md.

## Cross-project work
Reference: inspect authorized source artifacts at the relevant ref, with their local state and evidence boundaries. Adoption: evaluate applicability in the receiving project, preserve provenance and record consequential accepted decisions locally. Integration: reconcile selected workstreams under separately authorized scope and verify resulting state. Reading does not require merging; adoption does not import source authority; merging does not validate claims. Checkpoint relevant relationships and unresolved dependencies when consequential.
