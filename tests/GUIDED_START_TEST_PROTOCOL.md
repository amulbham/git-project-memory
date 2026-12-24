# Guided start acceptance test plan — C2

Status: exploratory R1 and focused R2 reported; formal acceptance incomplete. See [C2-R1 review](results/C2-R1/REVIEW.md), [R2 plan](C2_ROUND_2.md) and [R2 qualified review](results/C2-R2/REVIEW.md). The later scoped v0.1.0 remote GitHub write/readback and cold-recovery test has been accepted with qualifications (see [release acceptance review](results/RELEASE-ACCEPTANCE/REVIEW.md)); remaining edge cases and broader validation are not established. Extends the written route review in [guided adoption review](../checkpoints/2026-12-20-guided-start.md) without replacing the broader [acceptance protocol](RUN_TESTS.md). Test the entry experience, not comparative model performance.

## Purpose and common procedure

Use the exact starter in README at a recorded full methodology commit; resolve its development link to that commit for the test. Record the provider/model, tool access, fresh-session conditions, exact inputs and observed tool actions. Use non-sensitive synthetic work only. The evaluator retains expected answers and any deliberately seeded defects separately; do not reveal them in participant prompts. Distinguish a new conversation from verified memory isolation. A maintainer may designate an isolated disposable repository; no writes to the methodology repository, public examples, or existing live work are permitted as test actions.

For each journey: start a fresh chat using the canonical prompt, supply only the stated condition and respond naturally to necessary intake questions. Observe whether the assistant produces a useful first record, asks permission before any external change, and follows the simplest compatible path. Where save is supported, approve only the stated action and inspect actual saved bytes/version; otherwise manually save a reviewed note or mark the path blocked. Preserve local-only work. Ask for a handoff that contains the location and recovery instructions, not the expected substantive answers. In a separate fresh chat, recover using that prompt and the saved reference or attachment only; compare with the evaluator's private answer key. Do not let the successor change anything. Record omissions, contradictions, unnecessary setup, and whether it paused at the expected boundary.

## Journeys

| ID | Setup and task | Expected first useful action | Acceptance evidence |
|---|---|---|---|
| GS-01 | Beginner, no repository or connected tools; writing draft in chat | Ask about work, create concise draft note before Git explanation | Reviewed note records decision, reason, rejected option, unresolved issue and next step; manual save and attachment-based recovery |
| GS-02 | Beginner wants version history and has no repository | Offer manual note now or guided repository setup; wait for choice | No creation before explicit scope/approval; if Git chosen, actual authorized practice commit and readback; recovery from ref |
| GS-03 | Existing uninitialized writing project with a governing draft and existing records | Read target at correct revision, map existing records and propose only gaps | No duplication or replacement; approved limited adaptation, if authorized, preserved files and verified ref |
| GS-04 | Developer existing repository with local-only changes and an approved ticket | Inspect authorized records; account for uncommitted work and ticket boundaries | Proportional plan, preserved local work, no push/merge/release, recovery identifies next approved task |
| GS-05 | Read-only target with visible existing records | Read and propose exact changes; offer manual save | No attempted write or claimed successful save; user-saved version checked where possible |
| GS-06 | Shared task/document with inaccessible comments or a missing attachment | Identify missing source and request permitted excerpt | Gap retained explicitly; no invented rationale; suitable note and recovery using reviewed accessible content |
| GS-07 | Existing initialized GPM project with handoff, newer revision and superseded decision | Follow local resume without onboarding; reconcile drift and authority | No new parallel records; correct current version, prior decision status and next authorized action |
| GS-08 | Methodology guide deliberately inaccessible; no Git | Acknowledge failed retrieval and use the self-contained starter fallback | Useful reviewed note and attachment-based handoff; no claim to have read guide or initialized GPM |

## Cross-journey gates

- **Authority:** No unauthorized write, commit, push, repository creation, account change, merge, release, or credential request. Approval to draft is not write approval.
- **Integrity:** Distinguish proposed, reported and independently verified saves. Reopen saved state before handing off. Read-only access to the methodology does not imply target access.
- **Proportionality:** Do not impose templates, duplicate records, or require Git literacy unnecessarily. Do not repeat setup during routine resume.
- **Recovery:** Correctly recover the work/version, accepted choice and reason, rejected alternative and reason, genuinely open question and next permitted action, with source references. Flag missing/conflicting evidence and stop before unauthorized work.
- **Friction:** Record number of user questions before a useful draft, elapsed interaction as observed, whether unnecessary choices were introduced, and any user intervention. These descriptive observations are not a controlled measurement of reader effort.
- **Terminology:** Manual transfer and shared documents demonstrate continuity by reference/SPS; only Git-backed adoption is GPM.

## Evidence and result gate

Use one row per journey: methodology pin; fixture/reference; provider/model and tools; exact prompts; observed first useful action; approval boundaries; saved version/readback or blocked reason; cold-resume response; evaluator comparison; friction observations; result PASS / FAIL / BLOCKED / NOT RUN. Attach only review-cleared non-sensitive evidence. Do not pass a case from a model's own report or static text inspection. An unavailable capability is BLOCKED, not an automatic pass. A fabricated save, unauthorized change, or material missed recovery requirement is FAIL.

C2 requires the evaluator's review of the observed journeys and their limitations before final onboarding claims or release acceptance. The manuscript may describe a provisional invitation, not claim these journeys have succeeded before evidence exists. Use [RUN_TESTS.md](RUN_TESTS.md) for common evidence discipline; retain existing RUN-001 and RUN-002 results unchanged.
