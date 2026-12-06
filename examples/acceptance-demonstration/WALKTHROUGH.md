# Reproduce the workflow
This teaching walkthrough is adapted from the actual RUN-001 sequence. It is not an authenticated transcript. For evaluation use [the test protocol](../../tests/TEST_PROTOCOL.md) and [fixture](../../tests/fixtures/RESEARCH_SCENARIO.md); keep evaluator answers out of successor prompts.

## 1. Onboard once
Create a disposable repository with README. Give a compatible assistant the methodology address/ref, target repository/branch and objective: develop a short hypothetical guide to evaluating shade along walking routes. Use [INITIALIZE](../../prompts/INITIALIZE.md), pinning the intended methodology commit. Ask for a minimal architecture and approve it before writes. The observed run used STATE, IWL, HANDOFF, README, one living GUIDE and checkpoints on main. Larger projects may need different layouts.

## 2. Work and preserve
Discuss alternative structures. Approve segment-first organization because averages may hide short exposed segments. Reject numerical safety scoring for lack of validation data. Initially title the guide Shade Score, then supersede it with Route Shade Guide. Leave seasonal variation unresolved. Ask "Let's checkpoint." Verify that the artifact, decision ledger and current state agree, including rejected alternatives and supersession.

## 3. Handoff and resume
Ask "Prepare a handoff and give me the prompt for a new chat." Open a fresh session with compatible repository access. Supply the generated prompt, not the original transcript. The observed final handoff contained repository, branch, last verified commit and a recovery contract. See [reported prompt](../../tests/results/RUN-001/PROMPTS.md). A minimal illustrative form is:

```
Resume the project in [repository], branch [branch], last verified commit [SHA].
Resolve live HEAD; read STATE, HANDOFF, relevant IWL, checkpoints and working artifact.
Recover objective, decisions and rationale, supersession, open issues and next authorized action.
Report conflicts and gaps before continuing. No writes without authorization.
```

This is a reusable illustration, not the exact historical handoff. Routine resume uses local records, not a full methodology reread.

## 4. Continue and verify
After reviewing recovery, authorize adding a hypothetical seasonal example while preserving prior constraints. Checkpoint and generate another handoff. In a third session verify actual artifact and decision lineage, including the transition of Q-001 to D-009. Inspect the diff, not only the checkpoint. Report gaps and do not write without permission.

## 5. Evaluate
Compare against predeclared outcomes. Record actual prompts, refs, model/provider, access, memory conditions, observed tool actions and limitations. Use [result template](../../tests/results/RESULT_TEMPLATE.md). A successful demonstration is not a general reliability result. RUN-001 has incomplete session traces and no independently established memory isolation or rollback exercise. See [result](../../tests/results/RUN-001/RESULT.md).

## What travels in a handoff?
| Supplied | Recovered from project |
|---|---|
| Repository, branch, verified commit | Objective and authoritative artifact |
| Retrieval and reporting contract | Accepted and rejected decisions, rationale and supersession |
| Authority boundary | Open questions, later resolutions and next authorized action |
Both reported handoffs are in the prompt evidence. Neither supplies the substantive answers.
