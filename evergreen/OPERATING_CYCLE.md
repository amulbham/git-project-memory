# GPM operating cycle
Status: v0.1 review draft; cadence and IWL proposal pending approval.

## Resume
Resolve project address, intended branch and current ref. Check freshness. Read STATE, relevant IWL entries and selected checkpoints/artifacts. Report objective, accepted decisions, gaps and next authorized action. Do not replay all history by default.

## Work
Develop proposals and evaluate evidence in active context. Capture consequential decision candidates. Distinguish approval of direction, artifact acceptance, verification and execution permission. Avoid writes for ordinary discussion.

## Proposed event-driven cadence
- Routine work: no mandatory repository update each turn.
- Consequential accepted decision: record IWL entry at next authorized coherent write; update affected artifacts and STATE if needed. Do not wait for session end if loss would matter.
- Meaningful milestone: create a checkpoint with context, constraints, decisions/reasons, alternatives, aligned outputs, open issues and resume point; reference ledger IDs.
- Session handoff or context transition: checkpoint if relevant work or unresolved state is not already recoverable. Otherwise reuse existing records and confirm STATE is current.
- Periodic review (optional): reconcile stale links, open decisions, supersession, evidence and next gates. Frequency depends on project activity.

## Checkpoint and commit
Check current ref and permission. Prepare affected artifacts, ledger entries and milestone checkpoint where warranted. Update STATE last in the prepared bundle. Verify consistency and freshness, then commit the coherent bundle where tooling supports it; otherwise disclose partial writes and reconcile before handoff. Narrate what changed and why. Push only with authorization. Read back exact committed state. If concurrent changes or conflicting authority appear, stop and reconcile rather than overwrite.

A checkpoint is written for someone who was not present. It is not a transcript. An IWL entry is a compact decision record; a checkpoint captures the broader milestone. Link rather than duplicate. Do not fabricate missing rationale or evidence.
