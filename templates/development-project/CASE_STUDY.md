# Replaceable coding sessions and persistent roles

Start with one coding agent that plans, implements and debugs. Maintain current state, consequential decisions, evidence and next actions alongside existing code. Checkpoint and verify accessible retained state before clearing context or switching agents; account for uncommitted and local-only work. If planning occurs separately, commit approved plans or tickets to a shared ref so the coding agent can review them against current implementation. These are proposed adoption patterns, not additional completed experiments.

The author's website illustrates an advanced extension. The project defines Planner, Reviewer, Executor and human Product Authority as responsibilities. Current state routes work; checkpoints preserve rationale; tickets scope authorization; audits retain evidence. In November 2026 a sprint closure recorded release evidence, deferred work and a recovery gate. The November 18 transition record documents owner acceptance of Codex as primary Planner after recovery of those records and protocols. Claude Code remained Executor. November 23 state identifies ChatGPT as primary Planner and the Codex assignment as historical. The README still described the earlier assignment; state precedence mattered. The later recovery transcript is unavailable, and the earlier recovery was not independently rerun for this case study.

A scoped metadata ticket (T32.1) illustrates shared work: a draft received Grok review, owner authorization permitted a read-only audit with a separate exact-copy approval gate, and the completion record distinguished inspected Git changes from Executor-reported hosted checks. Two source files changed, with a separate documentation follow-up. Staging acceptance did not authorize production release. Original approvals and full execution traces were not retrieved; underlying implementation commits were not independently reopened in this editorial pass.

This is an observed advanced field example, not a required workflow or proof of provider equivalence. Private source records are not included. Adapt the development reference and its ADOPT.md prompt at the simplest useful level.

## Adapt this architecture

[Reference architecture](README.md) · [Adoption prompt](ADOPT.md) · [Getting started](../../GETTING_STARTED.md)
