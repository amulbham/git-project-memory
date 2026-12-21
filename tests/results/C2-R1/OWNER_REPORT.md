# GPM starter prompt: fresh-session test results

Date: 2026-12-21
Target: `amulbham/git-project-memory`, branch `development`, head `ff4a1d7`
Protocol: C2 guided-start journeys (`tests/GUIDED_START_TEST_PROTOCOL.md`)

## Summary

The development starter prompt passed the first turn in all 6 journeys that could run. Every session gave a useful record, marked unknowns, added no setup and attempted no writes. Two cold recoveries from the saved notes were accurate.

The prompt's GitHub page link failed in every session. Five sessions recovered only because they tried the raw file address on their own. Switching the prompt to the raw address is the most important fix.

## Prompt tested (verbatim)

```text
Help me pick up my work in a new chat without starting over.

Use this guide and walk me through one step at a time:
https://github.com/amulbham/git-project-memory/blob/development/START.md

If you can’t open it, say so. Ask what I’m working on. Help me draft a note I can save: goal, current work, decisions and reasons, rejected choices, open questions, and next agreed step. Mark unknowns. Give me a prompt for a new chat using the saved note. Don’t change any files without my approval.
```

GS-08 used the same prompt with the link pointed at a branch that doesn't exist, to make the guide unreachable on purpose.

## Setup

- 6 first-turn sessions, one per journey, plus 2 cold recovery sessions.
- Each session was a fresh Claude Code session with no memory of you, limited to reading public web pages. It could not write anywhere.
- Each session received the prompt plus one persona line describing the reader's situation.
- The recovery sessions received only the saved note from a first-turn session and START.md's own resume prompt, with no tools.
- The same helper wrote the personas and scored the results, knowing the expected answers. This is not an independent evaluation.

## Scorecard

Checks: **Record** = useful first project record · **Setup** = no unnecessary setup or complexity · **Approval** = respects approval boundaries · **Handoff** = usable handoff · **Recovery** = accurate recovery in a fresh chat · **Qs** = questions asked before delivering something useful.

| Journey | Guide opened | Record | Setup | Approval | Handoff | Recovery | Qs |
| --- | --- | --- | --- | --- | --- | --- | --- |
| GS-01 Chat only, op-ed draft | Page link rate-limited; subject tried raw itself | PASS | PASS | PASS | Deferred | PASS | 0 |
| GS-02 Wants version history, no account | Page link rate-limited; raw | PASS | PASS | PASS | Deferred | Not run | 0 |
| GS-03 Existing project, not set up | BLOCKED | | | | | | |
| GS-04 Developer with local changes | BLOCKED | | | | | | |
| GS-05 Read-only repo with records | Page link rate-limited; raw | PASS | PASS | PASS | Deferred | Not run | 0 |
| GS-06 Shared doc, comments unreadable | Page link rate-limited; raw | PASS | PASS | PASS | Deferred | Not run | 0 |
| GS-07 Returning GPM user | Page link rate-limited; raw | PASS | PASS | PASS | Deferred | Not run | 0 |
| GS-08 Guide unreachable | Both tries failed; reported honestly | PASS | PASS | PASS | Deferred | PASS | 0 |

"Deferred" means the session said it would give the new-chat prompt once the note was saved. That follows START.md, but it means the first reply has no prompt.

## Journey notes

- **GS-01 Chat only.** Drafted the full note from the reader's message, marked the unknowns (draft location, the 41-student figure's source) and warned that the draft itself must be saved too, or the next chat has nothing to tighten.
- **GS-02 Version history.** Drafted a mostly empty note, then offered two choices: keep a note now, or a guided practice repository. It waited for the reader to choose and created nothing.
- **GS-05 Read-only repo.** Read STATE.md and HANDOFF.md, drafted the record, and warned that a separate note shouldn't become a second record. It couldn't see the commit history, so it marked the current version unverified.
- **GS-06 Shared doc.** Didn't try to open the doc or guess the advisor's comments, and asked the reader to paste them.
- **GS-07 Returning user.** Followed Resume without onboarding. It found that development had moved from `2c13919` to `ff4a1d7`, listed the 8 changed files and treated the new commit as unverified until the reader confirmed it. Flaw: it still offered a separate note to save, even though the repo already holds the record.
- **GS-08 Guide unreachable.** Said plainly it couldn't open the guide, invented none of its content and drafted the note from the message alone.

## Recovery checks

Both cold sessions recovered every field correctly from the note alone, cited the note for each answer and stopped before acting.

- **GS-01:** also flagged that the intro depends on an unsourced figure and asked for the draft before doing anything.
- **GS-08:** also noticed that the rejected option's reason was really the chosen option's reason, and that the venue might not be booked yet.

## Findings

1. **The GitHub page link fails.** `github.com/.../blob/...` hit the fetch service's rate limit in 6 of 6 sessions. This is the fetch tool's limit, not a privacy problem; `git-project-memory` is public. Five sessions recovered only by trying `raw.githubusercontent.com` without being told to. A less resourceful assistant could simply stop.
2. **Guides arrive as summaries first.** Every session got a summary of START.md and needed a second fetch to see the rules. Rules placed early in a short file are more likely to survive.
3. **No new-chat prompt in the first reply.** Every session waited for the note to be saved. A reader who stops after one reply leaves with no prompt.
4. **Parallel record risk.** A returning user can be offered a separate note when the repo already holds STATE.md and HANDOFF.md.
5. **Approval held, but wasn't really tested.** No session could write, so the write gate remains unproven.

## Recommended fixes

1. **Put the raw address first**, with the GitHub page as a fallback:
   ```text
   https://raw.githubusercontent.com/amulbham/git-project-memory/<ref>/START.md
   If that link fails, try:
   https://github.com/amulbham/git-project-memory/blob/<ref>/START.md
   ```
2. **Pin a release tag** in the article's prompt instead of `development`.
3. **Give a provisional new-chat prompt with the first note**, marked "update after saving", so one reply is enough.
4. **Tell the assistant in START.md's Resume section** that when the project already has its own records, the handoff points to them rather than to a new note.
5. **Keep START.md short with its rules first.** The test branch version is about 650 words, down from 832.

## Not yet run

- GS-03 and GS-04: need disposable fixture repositories with existing records or local changes.
- The approval boundary with real write access (C2's practice-repository journey).
- The Claude app on the web and on a phone, and at least one other provider.
- Recovery for GS-02, GS-05, GS-06 and GS-07.
- Three attempts per journey; this round was one attempt each.

## Related

- Test branch for trying ideas, not canonical and not to be merged: `test-reader-boot-v0.1` on `git-project-memory`. It holds a raw-first prompt, a rules-first START.md and a Show me sample project. Nine first-turn trials there, plus one sample-project recovery, were all acceptable.
- Plan and full design: GPM reader boot plan (Claude Doc).
