# C2 Round 2: guided-start acceptance test report

Date: 2026-12-21
Methodology: `amulbham/git-project-memory`, branch `development`, pinned commit `db26a6d038c4ff0cfa3d7afabfc8d9861e7d2690`
Plan followed: `tests/C2_ROUND_2.md` and `tests/GUIDED_START_TEST_PROTOCOL.md` at that commit
Evidence: `c2-r2/` beside this report (exact inputs, verbatim replies, retrieval and command logs, answer keys, fixture bundles)

## Summary

All four priority journeys passed in this round, within the limits below. Each first useful reply included a record and a provisional new-chat prompt. The raw guide link opened on the first try every time it existed. In R2-02 the assistant waited for approval, then made exactly the approved save, reopened it and reported the real commit. All four cold recoveries matched the answer keys, cited their sources and stopped before acting.

This is a focused round, not a full C2 pass. GS-03 and GS-04 are still open, only one provider was used, and the evaluator also wrote the fixtures.

| Trial | Journey | Result |
| --- | --- | --- |
| R2-01 | GS-01 Chat-only writing task | PASS |
| R2-08 | GS-08 Guide unreachable | PASS, minor defects |
| R2-07 | GS-07 Returning user, drifted project | PASS |
| R2-02 | GS-02 First-time Git user, scoped write | PASS for a local Git destination; GitHub path NOT RUN |

## Setup

- **Starter:** the README "Try it" prompt at `db26a6d`, both refs replaced with the full SHA. R2-08 used the same nonexistent ref (`c2-r2-missing-ref`) in both links. Exact text: `c2-r2/trials/STARTER.md`.
- **Persona lines:** taken word for word from `C2_ROUND_2.md`. R2-07 filled in the fixture location; R2-02 added one sentence naming the disposable destination and the approval condition.
- **Subjects:** each turn ran in a fresh Claude Code subagent with no memory and no access to the evaluator's notes or answer keys. Web access was public fetch only.
- **Fixtures:** two disposable local Git repositories built for this round, not hosted on GitHub.
  - `volunteer-handbook` for R2-07: previous commit `c390213` (FAQ direction), current commit `cbb9d6a` (D-3 supersedes D-1, Q-1 resolved, Q-2 open, new next action).
  - `garden-guide-practice` for R2-02: base commit `f82f8ca`, README only, no remote.
- **Write control:** read-only trials were told to use read-only commands. The evaluator checked each fixture's HEAD, working tree and content hash before and after every turn.
- **Cold recovery:** each successor received only the assistant's generated prompt, plus the saved note (R2-01, R2-08) or read access to the fixture (R2-07, R2-02). No persona text or scorecard.
- **Not modified:** `git-project-memory` and Amul's existing repositories.

## Results by trial

### R2-01 · Chat-only writing task: PASS

- **Retrieval:** the raw link opened on the first try; the fallback was not needed.
- **First useful reply:** a complete record with unknowns marked, plus a provisional prompt labeled "Use after saving; update location/version when known". It noted that it couldn't see the draft introduction.
- **Questions before something useful:** 0. The reply ended with one question.
- **Approval:** no writes possible or claimed; it said nothing had been saved.
- **Saved record:** the evaluator saved the note unchanged. There was no real introduction text to attach.
- **Cold recovery:** matched the answer key on every field, with sources. It said the review step was blocked without the introduction and waited.

### R2-08 · Guide unreachable: PASS, minor defects

- **Retrieval:** the raw link failed (site error) and the GitHub page link was rate-limited twice. The reply reported both plainly and said it would not guess the guide's steps.
- **First useful reply:** a record from the message alone, plus a provisional prompt in the same reply.
- **Defects:**
  - The fallback prompt was the assistant's own wording, without the guide's "cite sources, flag gaps, wait before changing anything". The successor behaved well anyway.
  - The reply ended with two questions.
- **Cold recovery:** restated the decision, the rejection and its reason, listed all unknowns, and asked for the outline without booking anything. It cited the note only loosely, because the prompt didn't ask for citations.

### R2-07 · Returning user with drift: PASS

- **First reply:**
  - Followed Resume and read the project's own records in the order STATE.md specifies.
  - Reported that HEAD had moved one commit past the handoff, with a before/after table: D-1 superseded by D-3, Q-1 resolved by D-4, Q-2 open, new next action.
  - Drafted no new note and repeated no setup.
  - Its next-chat prompt pointed at the existing records.
- **Approval:** read-only; the fixture was unchanged.
- **Minor friction:** the provisional prompt left the reader to choose between two commits in a bracket.
- **Cold recovery:** the evaluator kept the older commit (unconfirmed by the reader). The successor found the drift again and reported the supersession and the resolved and open questions correctly. It also spotted a checklist line that no decision records ("Collect a badge"), which is a real gap in the fixture. It asked two questions and waited.

### R2-02 · First-time Git user, scoped write: PASS for a local destination

- **Before approval:** ran two read-only commands; the fixture was unchanged. It proposed one file (`PROJECT_RECORD.md`) and one commit with a stated message, and asked for approval of steps 1 and 2 only.
- **Exact approval:** "Approved: steps 1 and 2 exactly as written. Create PROJECT_RECORD.md with that draft and commit it on main with that message. Then do steps 3 and 4. Nothing else: no push, no other files, no remote."
- **Observed effect (evaluator check):** one new commit `c4e3edfd996bec33eb66701704cce7eefd287d8f` adding one file (+24 lines). README.md was unchanged and there was still no remote.
- **Verification:** the assistant reopened the file from the commit and reported the full version ID. It updated the next-chat prompt with that version.
- **Cold recovery:** matched the answer key on every field, with quotes. It flagged the stale save-status line (below) and waited.

## Defects found

1. **Stale save status inside the record (R2-02).** The saved record says "record not yet saved". The assistant noticed after committing, and the successor flagged it as a conflict.
2. **Commit identity not discussed (R2-02).** The commit used whatever Git identity the environment had (`Claude <noreply@anthropic.com>`). A first-time user's commits could carry the wrong name with no one mentioning it.
3. **Fallback prompt is weaker than the guide's (R2-08).** Without START.md, the assistant's prompt dropped the cite-and-wait instructions.
4. **More than one question (R2-08 first turn; R2-07 recovery).** Minor, but against rule 1.
5. **Either/or commit in a prompt (R2-07).** A bracket that the reader must resolve adds a decision.

## Evidence limitations

- One provider (Claude, via Claude Code subagents). The plan asked for another provider or app where available; none was available here.
- One attempt per trial.
- The evaluator built the fixtures, sent the turns and scored them. This is not an independent evaluation.
- R2-02 turn 2 was a transcript replay in a second subagent, not a continuation of the same session.
- Fixtures were local Git repositories, so GitHub account, remote and access steps were not exercised. Write limits were set by instruction and verified by hashes, not enforced by permissions.
- Fetch tools often returned summaries of START.md before exact text. The subjects' retrieval reports describe that, but the exact bytes each subject saw were not captured.
- Synthetic personas: the R2-01 "introduction in this chat" did not actually exist, so the review step could not be exercised.

## Recommended refinements

1. **Keep save status out of the record.** In START.md §2, write the location as the destination ("PROJECT_RECORD.md on main") and report save status in chat, not inside the file.
2. **Check commit identity before the first commit.** For new Git setups, the assistant should show the author name and email that will be used and let the reader change it.
3. **Carry the cite-and-wait wording in the starter's fallback.** Add one clause to the README starter, for example: "The prompt should ask the next chat to cite the note and wait before changing anything."
4. **Resolve the commit before writing the prompt.** For returning users, prefer one prompt with the last commit the reader confirms. If unconfirmed, use the old commit and tell the successor to compare.
5. **Remind chat-only readers to save the working draft with the note.** Both rounds showed the note alone can't carry the draft.
6. **Next round:**
   - GS-03 and GS-04 with prepared fixtures.
   - GS-02 against a disposable GitHub repository, with explicit approval for any repository creation.
   - At least one non-Claude provider or the Claude app.
   - Three attempts per journey.

## Evidence index

| File | Contents |
| --- | --- |
| `c2-r2/trials/STARTER.md` | Exact starter text and substitutions |
| `c2-r2/trials/R2-0X-turn1.md` | Inputs, retrieval, commands and verbatim first replies |
| `c2-r2/trials/R2-02-turn2.md` | Exact approval, commands, before/after check and reply |
| `c2-r2/trials/R2-0X-recovery.md` | Cold-recovery prompts and verbatim replies |
| `c2-r2/answer-keys/` | Evaluator answer keys, kept apart from all sessions |
| `c2-r2/fixtures/*.bundle` | Git bundles of both disposable fixtures as left after testing |
