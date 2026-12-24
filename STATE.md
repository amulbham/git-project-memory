# Project state

Status: v0.1.0 release candidate on development; no released reference. Latest onboarding gate: scoped remote checkpoint/readback and fresh-session recovery accepted with qualifications on 2026-12-24; broader formal validation and release gates remain pending. See the 2026-12-22 checkpoint below.
Repository: amulbham/git-project-memory; branch development. Both branches public.
Objective: public GPM methodology, two annotated templates, a curated acceptance example and planned article example, prompts and tests.
Accepted direction: SPS substrate-independent; GPM Git-backed methodology previously called SPM. Historical Git-backed SPM references remain valid. Canonical internal SPM v0.2 unchanged.
Current work: five evergreen review drafts (ARCHITECTURE and OPERATING_CYCLE v0.4; remaining three v0.3) reconciled around invariant memory responsibilities, purpose-dependent assets, IWL and event-driven cadence. See IWL.md GPM-001 through GPM-018.
Current gate: RUN-001 documented; curated worked example drafted at examples/acceptance-demonstration/; checkpoint checkpoints/2026-12-06-worked-example.md. Example reviewed and refined; both reported transitions reconciled against repository evidence. R01–R06 approved and implemented; RUN-002 design approved and recorded; private fixture created and coordinator access verified. Session A checkpoint and A-to-B recovery corroborated; Claude hybrid policy approved and committed in fixture; scoped contribution independently reconciled. RUN-002 participant sequence complete; final evaluator reconciliation recorded. Next private raw evidence archival, unified RUN-001/002 narrative, flagship visual specification and article reconciliation; manuscript changes subject to editorial review. See tests/results/RUN-002/RESULT.md. See checkpoints/2026-12-06-methodology-refinements.md. See checkpoints/2026-12-06-evidence-amendment.md. Formal acceptance incomplete; other cases pending.
Reference drafts: templates/core/, templates/research-project/, templates/development-project/ (synthetic examples, not validated implementations).
Prompt drafts: prompts/ (INITIALIZE, ADAPT, CHECKPOINT, HANDOFF, RESUME, VERIFY). Evergreen onboarding is not required for routine resumption.
Blueprint: docs/v0.1_SPM_Documentation_Blueprint.md (historical filename; controlling GPM amendment).
Limits: no private source import, credentials, unreviewed history, reliability claims or main promotion. MIT LICENSE present; scoped remote acceptance complete, broader validation and release approval pending.

## 2026-12-08 observational walkthrough
Author approved observational RUN-001 walkthrough for companion development. All 12 historical user inputs included; private chat links excluded; assistant outcomes labeled summaries. Observation precedes optional adoption; project state is curated, chats are working surfaces. No release/main promotion or fixture changes. Next RUN-002 observational draft, then lightweight adoption guide.

## 2026-12-08 RUN-002 observational walkthrough
Author approved RUN-002 observational companion transfer, including historical fixture identifiers in eight prompt blocks. Private chat links excluded; Claude later instructions summarized. RUN-001 and RUN-002 observational walkthroughs now on development. Next lightweight adoption guide. No main promotion or fixture changes.

## Reader adoption — 2026-12-08
Author approved lightweight reader adoption guide; GETTING_STARTED.md available on development. Four reusable prompts and generated resume; compatible access, proportional architecture, review and authority boundaries retained. Release ref reconciliation pending. Next annotated research and website Planner case studies. No main promotion.

## Progressive development adoption — 2026-12-08
Author approved progressive development adoption: A single coding agent across replaceable sessions is primary; B separate planning and coding environments share approved artifacts; C governed multi-role website workflow is advanced optional reference. A/B are proposed patterns, not additional completed experiments. Checkpoint and verify retained state before clearing context or switching; account for uncommitted/local-only work and access. No implied merge, push or release authority.

## Reference adoption — 2026-12-09
Research reference clarified proportional essay/paper/program adoption; development A/B/C retained. Both reference-specific ADOPT.md prompts added; general operating cycle unchanged. START_HERE stale planned demonstration statements reconciled. Actual case studies still pending disclosure approval; no private records transferred.

## Public case studies — 2026-12-09
Owner approved public case-study disclosure boundary and transfer. Both reader-facing case summaries linked to existing reference architectures and adoption prompts. Private source records excluded; actual observations distinguished from proposed adoption patterns. Next navigation and consistency review, article distillation and release preparation. No main promotion.

## Navigation review — 2026-12-09
Reader navigation review: root README and START_HERE simplified, RUN-001 stale next steps removed. Release ref, full link audit and formal acceptance remain pending. No main promotion.

## Reader adoption — 2026-12-18

GPM-A01–A07 add GitHub setup, read-only connection checks, project organization, non-Git alternatives and a shared recovery exercise. README, START_HERE, GETTING_STARTED and the two ADOPT prompts route to these paths. Development remains the review reference. Select and validate the publication reference before release. Formal acceptance and hands-on reader testing remain separate.

## Guided start — Pass C

Use [one starter prompt](README.md#try-it) and [START.md](START.md) for guided onboarding. START_HERE remains the human reference index. Existing projects resume from local records. Preserve a manual path when the reader cannot reach Git or the guide. Specialist prompts remain directly accessible.

The goal is to reduce decisions before a reader sees a useful result. The procedure asks about the work first and adapts to the available records and capabilities. Seven written paths checked for coverage. Live newcomer testing and formal acceptance remain open. Include the starter URL in the release reference sweep.

## C1 reconciliation — 2026-12-21

Reused guided-start implementation at 2c13919363a4494d7fd5a16c5f6c4f5768e58dc7; owner approved strengthened fallback, SPS/GPM distinction, read-versus-write capability and approval boundaries, no unnecessary intake, and version-drift handling. See [C1 checkpoint](checkpoints/2026-12-21-guided-start-reconciliation.md). [C2 acceptance plan](tests/GUIDED_START_TEST_PROTOCOL.md) defines eight fresh-session journeys with observed first useful record, scoped saves/readback, cold recovery and failure criteria. C1 implementation complete; C2 live journeys NOT RUN, formal acceptance and release ref open. Next execute C2 before manuscript reconciliation. No main promotion or real-project test writes.

## C2-R1 exploratory acceptance and refinement — 2026-12-21

Owner supplied first-round results at baseline ff4a1d71746272fd217dbda1e1653f13223b8250; preserved [report](tests/results/C2-R1/OWNER_REPORT.md) and [qualified review](tests/results/C2-R1/REVIEW.md). Six first useful records and two note-only cold recoveries reported; all generated handoffs deferred, GS-03/04 blocked, actual write authorization untested, GS-07 competing-record defect. No formal acceptance or independent verification of participant responses. Owner approved raw-first starter with rendered fallback, rules-first guide, immediate provisional handoff, authoritative local resume and stable release pin at publication. See [checkpoint](checkpoints/2026-12-21-c2-r1-refinement.md) and [R2 plan](tests/C2_ROUND_2.md). R2 NOT RUN; next execute it against the corrected revision, preserve evidence, then reconcile manuscript. No main promotion, fixture writes or release tag.

## C2-R2 focused retest and refinements — 2026-12-21

Owner report [C2-R2](tests/results/C2-R2/OWNER_REPORT.md) at db26a6d038c4ff0cfa3d7afabfc8d9861e7d2690 described four priority trials with generated-prompt cold recovery, raw-first access for three reachable guides and one local Git scoped write. [Qualified review](tests/results/C2-R2/REVIEW.md) retains limits: underlying evidence directory unavailable, one provider/evaluator, one attempt each, local-only fixture write, GS-03/04 and other complete journeys open. Approved C2-F01–06 applied; [checkpoint](checkpoints/2026-12-21-c2-r2-refinement.md). Post-refinement live validation NOT RUN. C3 article reconciliation authorized; before publication preserve/review evidence, test actual GitHub scoped write/readback and generated-prompt cold recovery on a disposable target, then pin and verify release ref. No main promotion, release or fixture changes.

## Guided reader activation refinement — 2026-12-22

Owner approved a targeted onboarding refinement: a single self-contained starter for starting, continuing or inheriting work; one useful question at a time; inspect authoritative records first; check branch, committed and local-only state; preserve collaborator limits; conditionally preserve existing artifacts; propose a concrete save destination and distinguish accessible versions from local saves. The first successful cold recovery is the recommended completion test, not an additional setup requirement. Confirm saved state, finalize the exact new-chat prompt, then test it against the reader's decisions and authority. Repeat at a later milestone if useful. See README.md, START.md, GETTING_STARTED.md and FIRST_HANDOFF.md. The revised guidance is a design refinement, not a new empirical result. Retest full persistence and generated-prompt cold recovery with disposable projects; previous acceptance and publication gates remain open. No fixture changes, main promotion or release.

Checkpoint: [reader activation](checkpoints/2026-12-22-reader-activation.md).

## Final guided onboarding refinement — 2026-12-22

Owner approved targeted wording refinement after reader walkthrough review: distinguish setup, routine resume/takeover and actual handoff; reuse governing records without duplicates, preserve collaborator limits, prefer reachable links or labeled dated snapshots, explain named/dated non-Git versions, reconcile resolved questions and reserve the finish line for switching. Simplify starter formatting and keep the no-link fallback and explicit approval boundaries. README, START, GETTING_STARTED, FIRST_HANDOFF and WITHOUT_GIT now agree. No new empirical result, formal acceptance, release, main promotion or fixture changes. Focused regression and remote disposable save/readback/generated-prompt cold recovery remain pending.

Checkpoint: [final guided onboarding refinement](checkpoints/2026-12-22-final-guided-onboarding-refinement.md).

## Final fallback clarification — 2026-12-22

Owner approved the final reader-facing clarification: “You can begin without Git, even if your assistant cannot open the guide.” README wording at f026eb98add9699afd634b9ac88bee786d7799f5 distinguishes starting the guided exercise from guaranteeing its successful completion. The copyable starter and all other guidance are unchanged. See [checkpoint](checkpoints/2026-12-22-final-fallback-clarification.md). Focused regression, remote save/readback/recovery, release-reference and access verification remain pending; no release or main promotion.

## Article title reconciliation — 2026-12-23

The author approved the article title *Introducing Git Project Memory for Sustained AI Collaboration* and subtitle “Maintain the project, not the conversation.” Former working title *The Project Outlives the Chat* is historical. The public research [case study](templates/research-project/CASE_STUDY.md) uses the official article name; repository name and GPM methodology unchanged. No release, test, fixture or starter changes authorized by naming reconciliation.

## v0.1.0 release-candidate preparation — 2026-12-23

Owner authorized near-final candidate preparation. Reconciled reader-facing draft labels to candidate status, retained validation limitations and historical evidence, and added proposed citation metadata and [release readiness/notes](RELEASE.md). Active development URLs remain live until the verified tag exists; replace only the current reference URLs during finalization, not historical test records. Candidate citation title uses the official article title plus “(Companion Repository)” pending final author approval. No changes to starter instructions, examples' historical inputs, fixtures, license text, main, tag or release. Focused remote GitHub and fresh-session acceptance, public reference/DOI checks and separate promotion approval remain open.

## Scoped release acceptance — 2026-12-24

Owner accepted the reported end-to-end remote checkpoint and fresh-session recovery result for methodology a5237fc45c7084bad48f272fdbf9323ef25b2adb, with independently verified remote commit/file/scope integrity and retained transcript/isolation limitations. See [qualified review](tests/results/RELEASE-ACCEPTANCE/REVIEW.md). The scoped requirement is closed; formal comprehensive validation, earlier evidence gaps, focused edge-case coverage and release gates remain distinct. No starter, guide instruction, private test artifact, main or release change.
