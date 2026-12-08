# Development operating examples

Synthetic adoption patterns, not empirical evidence.

## A — Single coding agent

Resume from current ref, state, decisions and relevant code. Plan, implement and test within authorized scope. At a meaningful milestone say `Let's checkpoint.` Reconcile current work, decisions, evidence and next action; verify retained commit and account for uncommitted or local-only state (do not blindly commit secrets or unrelated changes). Request a handoff and generated resume prompt before clearing context or moving to a compatible coding agent. Verify access and recovery before continuing.

## B — Shared planning and coding

Discuss architecture with a planning assistant. Commit approved specifications, plans or tickets to a shared accessible ref. Coding agent retrieves and reviews the approved material against current implementation, reports conflicts, and implements only authorized scope. Checkpoint outcomes and update relevant records; either environment may be replaced independently.

## C — Governed multi-role development

A planner recovers current STATE, IWL, roadmap and relevant ticket. The owner approves a bounded design decision; record it in IWL and update the ticket/specification. An authorized executor implements against the agreed ref and reports actual test evidence. A reviewer or owner evaluates the result. Checkpoint the milestone, update STATE and verify retained records. Release or deployment is a separate gate if required by project policy. A new planner can recover accepted scope, rationale, evidence and next gate without inheriting the original chat.
