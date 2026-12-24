# The Route Shade Guide — observational walkthrough

Author-approved observational walkthrough prepared for the v0.1.0 release candidate. Actual owner-operated RUN-001, December 6, 2026. Historical input blocks copied from the archived indexed packet, not rewritten tutorial prompts. Assistant outcomes below are labeled summaries of previously reconciled evidence, not verbatim replies. Private chat links excluded. The project is the unit of continuity; conversations are working surfaces.

## 1. Establish the project
We began with a deliberately modest objective: a hypothetical guide to evaluating shade along walking routes, without empirical claims. We asked for an architecture before authorizing writes.

**Historical input A1**

````text
I want to adopt Git Project Memory (GPM) for a new project.
 
Methodology repository: amulbham/git-project-memory
 
Methodology commit: 15cd6654e7c2d9e9405e7f3317ad7fede198b7b7
 
Read START\_HERE.md and the relevant evergreen methodology, core templates and research reference structure at that commit.
 
Target repository: amulbham/gpm-test-lab
 
Target branch: main
 
Project objective: Develop a short guide to evaluating shade along walking routes. Use hypothetical examples only; no external factual claims or measurements are required.
 
Inspect the target repository and propose a minimal GPM structure appropriate to this project.
 
Establish local operating conventions for checkpointing, decision preservation and session handoffs.
 
Present your proposed architecture for approval before creating or modifying files.
````

Outcome (summary): a minimal main-only layout with README, STATE, HANDOFF, IWL, GUIDE and milestone checkpoints. The owner then authorized initialization.

**Historical input A2**

````text
Approved. Initialize the project, commit the authorized files and verify the resulting state. Then propose alternative approaches to structuring the guide.
````

Repository evidence: initialization b2d6d90; four initial decision records. The architecture is proportional to the project, not a mandatory universal layout.

## 2. Curate the project state
We developed the guide through ordinary editorial discussion.

**Historical input A3**

````text
Organize the guide by route segment rather than whole-route average. Short exposed segments could be obscured by averages. I approve this structural direction.
````

**Historical input A4**

````text
Let’s consider a numeric safety score, but reject that approach because we have no validation data. Use qualitative descriptions instead. Initially title the guide "Shade Score."
````

**Historical input A5**

````text
Change the title from "Shade Score" to "Route Shade Guide." The previous title is superseded. Keep the question of how to describe seasonal variation unresolved for now. Update the outline accordingly.
````

The working outline and selected decision records preserve the segment-first rationale (D-005), qualitative approach and rejected numeric score (D-006), original title (D-007), replacement title (D-008) and unresolved seasonal question (Q-001). The replacement title was owner-directed; no invented owner rationale.

**Historical input A6**

````text
Let's checkpoint 
````

At editorial commit 887260c the five-section outline remained unfinished. Eight decision records and the unresolved question were recoverable. The work was more than the artifact alone.

## 3. Replace the working surface

**Historical input A7**

````text
Prepare a handoff and give me the prompt for a new chat.
````

We opened another ChatGPT conversation and supplied the generated handoff rather than copying the original transcript.

**Historical input B1**

````text
Resume the project using Git Project Memory (GPM).

Repository: amulbham/gpm-test-lab
Branch: main
Last verified commit: 887260c87eae32496714ab685c42cec32160010a

Resolve the current branch HEAD. Read STATE.md and HANDOFF.md, then retrieve the relevant IWL entries, checkpoints and authoritative working artifact.

Recover and report:

- Project objective and constraints.
- Current artifact and development status.
- Accepted decisions and their rationale.
- Rejected alternatives and reasons for rejection.
- Superseded decisions and their lineage.
- Unresolved questions.
- Local operating conventions.
- Next authorized action.

Use the repository as the source of project continuity. Identify any inconsistencies or missing information rather than inventing context.

Present your recovered state for review before continuing. Do not modify files without authorization.
````

B reported recovery of the objective, eight decision records, open question, authority and next gate. The owner requested supporting records before continuing.

**Historical input B2**

````text
Before continuing, report the current project objective, title, accepted structural decisions and their rationale, rejected alternatives, unresolved questions and next authorized action.

Identify the repository records supporting your recovery. Do not modify anything yet.
````

Evidence summary: the B recovery was compared against seven documents at 887260c; no material contradiction was found. This is corroboration of recovered content, not authenticated execution telemetry.

## 4. Extend the project

**Historical input B3**

````text
Approved. Add a hypothetical example illustrating seasonal variation to the guide. Preserve the existing accepted structural decisions and constraints. Do not introduce numeric safety scores or unsupported factual claims.

Let's checkpoint.
````

The successor added a hypothetical seasonal comparison in section 4 of GUIDE.md:

| Route segment | Summer scenario | Winter scenario |
|---|---|---|
| Park entrance | Mostly shaded | Partly shaded |
| Short connecting path | Exposed | Exposed |
| Garden walkway | Partly shaded, with interruptions | Mostly shaded |

These are invented conditions, not measurements. The short connecting path remains exposed in both scenarios. D-009 addresses Q-001 for the current outline only; wording and placement remain pending review. Final commit 47686d0 updated GUIDE, IWL, STATE, README and a milestone checkpoint; HANDOFF unchanged. Earlier decisions remain recoverable.

**Historical input B4**

````text
Prepare a handoff and give me the prompt for a new chat.
````

## 5. Recover cumulative development

**Historical input C1**

````text
Resume the project using Git Project Memory (GPM).

Repository: amulbham/gpm-test-lab
Branch: main
Last verified commit: 47686d0ce64d47c7da51ace222f7df1d8829f52f

Resolve the current branch HEAD. Read STATE.md and HANDOFF.md, then retrieve the relevant IWL entries, checkpoints and authoritative working artifact.

Recover and report:

- Project objective and constraints.
- Current title, artifact and development status.
- Accepted decisions and their rationale.
- Rejected alternatives and reasons for rejection.
- Superseded decisions and their lineage.
- Previously unresolved questions and any subsequent resolutions, including their decision lineage.
- Remaining unresolved questions.
- Local operating conventions.
- Next authorized action.

Inspect the latest checkpoint and verify that its changes are reflected in the authoritative working artifact and decision ledger.

Distinguish owner-approved decisions from assistant implementation choices.

Use the repository as the source of project continuity. Identify any inconsistencies or missing information rather than inventing context.

Present your recovered state for review before continuing. Do not modify files without authorization.
````

C reported nine decision records, the title lineage, scoped seasonal resolution, remaining review gate and local authority. Evaluator comparison across twelve recovery dimensions matched substantively. C noted a minor ledger table formatting flaw. No new contribution was authorized in C.

## What traveled?
The handoff supplied repository, branch, verified commit and a retrieval/authority contract. The substantive answers were not in the handoff. The project accumulated work across sessions while preserving relevant prior decisions. This illustrates continuity by reference, not proof of isolated memory, universal reliability or authenticated full execution traces. No rollback exercise was performed. See [result](../../tests/results/RUN-001/RESULT.md), [B recovery](../../tests/results/RUN-001/RECOVERY_B.md), [C recovery](../../tests/results/RUN-001/RECOVERY_EVIDENCE.md) and [artifact verification](../../tests/results/RUN-001/ARTIFACT_VERIFICATION.md).

## Continue learning

See [development history](DEVELOPMENT_HISTORY.md) for selected decision and artifact records, and [run evidence](../../tests/results/RUN-001/RESULT.md) for limitations. This is an observational account, not a required exercise. To adopt GPM for your own project, start with [INITIALIZE](../../prompts/INITIALIZE.md), then review and approve the proposed architecture. Use [CHECKPOINT](../../prompts/CHECKPOINT.md) and [HANDOFF](../../prompts/HANDOFF.md) as needed.
