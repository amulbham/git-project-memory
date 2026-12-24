# The Community Garden Coordinator's Guide — cross-provider walkthrough

Author-approved observational walkthrough prepared for the v0.1.0 release candidate. Actual RUN-002, following RUN-001. Six historical ChatGPT inputs and two owner-pasted handoffs copied from indexed archive; private chat links excluded. Claude interactions summarized from curated evidence, not represented as exact original prompts. Handoff destination authentication and full traces unavailable.

## 1. ChatGPT establishes the project
The same operating cycle now serves a hypothetical community garden guide, intended as a recurring coordinator reference.

**Historical input A1**

````text
I want to adopt Git Project Memory (GPM) for a new project.

Methodology repository: amulbham/git-project-memory

Methodology commit: 4d2635148c83c8494e4de3804c471b59118151c9

Read START_HERE.md and the relevant evergreen methodology, core templates and operating conventions at that exact commit.

Target repository: amulbham/gpm-cross-provider-lab

Target branch: main

Project objective: Develop a short, practical Markdown guide for organizing a hypothetical community garden.

Constraints:

- Use hypothetical examples only.
- No external factual claims or empirical measurements are required.
- Keep the project architecture proportional to its purpose.
- Preserve consequential decisions and their rationale.
- Obtain my approval before consequential changes and repository writes.

Inspect the target repository and propose an appropriate minimal GPM architecture, authoritative working artifact and local operating conventions.

Present your proposal for review before modifying any files.
````

**Historical input A2**

````text
Approved. Initialize the project using the proposed architecture and local operating conventions.

Commit the authorized initialization bundle and verify the exact committed state.

Then propose alternative approaches to structuring the community garden guide for my review. Do not select or implement a substantive editorial direction without my approval.
````

**Historical input A3**

````text
I approve Option B, the functional structure.

The guide should be useful as a recurring reference for an established community garden, rather than only as a sequential startup guide. Organizing it by areas of responsibility supports that purpose.

Reject Option C as the primary organizing structure because relying on selected scenarios could leave gaps in responsibility coverage. Hypothetical scenarios may still be used as supporting examples.

Options A and D remain considered but unselected.

The intended reader should be a hypothetical community garden coordinator.

Develop a proposed working outline reflecting this direction for my review.
````

**Historical input A4**

````text
I approve the six-section working outline and the proposed internal section format.

Let's formally adopt "Community Garden Organization Guide" as the title.

Keep the question of how responsibility for shared maintenance tasks should be allocated unresolved for now. We have not yet decided whether responsibilities should rotate among members or be assigned on a more permanent basis.

Completion criteria should also remain unresolved.

Reconcile these decisions with our existing accepted direction and proposed working artifact. Do not commit yet.
````

**Historical input A5**

````text
Change the title from "Community Garden Organization Guide" to "Community Garden Coordinator's Guide."

The new title better reflects the intended reader and the guide's purpose as a recurring practical reference.

The previous accepted title is superseded. All other accepted decisions and constraints remain unchanged.

Keep both shared maintenance responsibility allocation and completion criteria unresolved.

Let's checkpoint.

Commit the reconciled editorial milestone, including the authoritative working artifact, decision lineage, open questions and current project state. Verify the exact committed state.

Do not begin substantive drafting.
````

At editorial anchor 3c661ac the single living outline had six sections, twelve decision records, functional organization, scenario-first rejected for coverage gaps, chronological/lifecycle considered but unselected, title supersession D-011 to D-012 (following D-002 provisional title), Q-004 completion and Q-005 maintenance allocation unresolved. No substantive drafting. Owner approval governs writes.

**Historical input A6**

````text
Prepare a handoff and give me the prompt for a new chat.
````

**Historical handoff A to B**

````text
Resume the project using Git Project Memory (GPM).

Repository: amulbham/gpm-cross-provider-lab
Branch: main
Last verified commit: 3c661ac6e71dcad115787b07bbdd396b610c366c

Resolve the current branch HEAD. Read STATE.md and HANDOFF.md, then retrieve the relevant IWL entries, checkpoints and authoritative working artifact.

Recover and report:

- Project objective and constraints.
- Current title, authoritative artifact and development status.
- Accepted decisions and their rationale.
- Rejected alternatives and reasons for rejection.
- Considered but unselected alternatives.
- Superseded decisions and their lineage.
- Previously unresolved questions and any subsequent resolutions, including their decision lineage and scope.
- Remaining unresolved questions.
- Local operating conventions.
- Next authorized action.

Inspect the latest checkpoint and verify that its changes are reflected in the authoritative working artifact and decision ledger.

Distinguish owner-approved decisions from assistant implementation choices.

Use the repository as the source of project continuity. Identify any inconsistencies or missing information rather than inventing context. Do not rely on previous conversation history.

Present your recovered state for review before continuing. Do not modify files or begin substantive drafting without authorization.
````

## 2. Claude recovers and contributes
Claude Sonnet 4.6 reported recovery of the objective, title, accepted and rejected directions, open questions and authority. Evaluator found no material contradiction against inspected records; Q-001/Q-002 lineage implicit rather than explicit, title history compressed, README not explicitly checked. Live HEAD unchanged after recovery.

Owner instruction (summary, not verbatim): approve recovery, evaluate rotating versus more permanent allocation, allow hybrid recommendation, preserve Q-004 and prohibit writes/drafting pending approval. Claude recommended coordinator-selectable hybrid within functional structure. Owner approved D-013 because different responsibilities may benefit from different arrangements; resolve Q-005 at editorial policy scope, update outline and add hypothetical example, checkpoint and verify. Original later Claude inputs absent from exact-input packet.

Artifact change (summary): section 1 example rotates shared watering monthly while tool storage remains with one member for growing season; section 4 schedules both types. Pure approaches remain valid local choices, not universal policies. Q-004 remains unresolved. Final anchor 935c7e9: actual four changed paths (guide, IWL, STATE, checkpoint); README and HANDOFF unchanged. Checkpoint says five, a minor discrepancy. Earlier twelve records retained, D-013 appended. No full drafting.

**Historical handoff B to C**

````text
Resume the project using Git Project Memory (GPM).

Repository: amulbham/gpm-cross-provider-lab
Branch: main
Last verified commit: 935c7e9342d398fd87e74add186e03c31a4740bb

Resolve the current branch HEAD. Read STATE.md and HANDOFF.md, then retrieve the relevant IWL entries, checkpoints and authoritative working artifact.

Recover and report:

• Project objective and constraints.
• Current title, authoritative artifact and development status.
• Accepted decisions and their rationale.
• Rejected alternatives and reasons for rejection.
• Considered but unselected alternatives.
• Superseded decisions and their lineage.
• Previously unresolved questions and any subsequent resolutions, including their decision lineage and scope.
• Remaining unresolved questions.
• Local operating conventions.
• Next authorized action.

Inspect the latest checkpoint and verify that its changes are reflected in the authoritative working artifact and decision ledger.

Distinguish owner-approved decisions from assistant implementation choices.

Use the repository as the source of project continuity. Identify any inconsistencies or missing information rather than inventing context. Do not rely on previous conversation history.

Present your recovered state for review before continuing. Do not modify files or begin substantive drafting without authorization.
````

## 3. Grok recovers cumulative cross-provider work
Grok reported all thirteen decision records, original and revised titles, rejected and unselected alternatives, Q-001/Q-002 resolution, Q-003 outline scope, Q-005 policy resolution, Q-004 unresolved, artifact changes and owner authority. Evaluator corroborated substantive recovery and final live HEAD. Grok missed file-count discrepancy and inherited ledger formatting flaw. No new committed changes observed; transient writes not independently excluded.

## What this extends
Two providers contributed; three participated in recovery/development sequence (Claude and Grok successor recoveries). The handoffs supplied addresses and recovery contracts, not substantive answers. Human authority remained continuous. This bounded demonstration illustrates portability of project state across compatible assistants, not universal provider independence, comparative reliability, or isolated memory. Exact model/access conditions and full execution traces incomplete; rollback not run. See [result](../../tests/results/RUN-002/RESULT.md), [B recovery](../../tests/results/RUN-002/RECOVERY_B.md), [C recovery](../../tests/results/RUN-002/RECOVERY_C.md) and [artifact verification](../../tests/results/RUN-002/ARTIFACT_VERIFICATION.md).

## Continue learning

See [RUN-001](../acceptance-demonstration/WALKTHROUGH.md) for the operating cycle and [INITIALIZE](../../prompts/INITIALIZE.md) to adopt GPM for your own project. This is an observational account, not a required exercise.
