# Reader boot: experience and state design

> **Test branch, not canonical.** `test-reader-boot-v0.1` exists to try the reader boot idea. Do not merge it or cite it. Ideas the owner keeps are carried into the working branch, `development`, by hand.

Review draft for branch `test-reader-boot-v0.1`. Nothing here is released.

A reader of the article gets one prompt. It opens [START.md](../../START.md) in whatever chat they use. From there the assistant finds the simplest path for their setup, produces something useful early and ends with a state the reader can boot in a fresh chat. The article doesn't list the paths. This file does.

## Part 1 · The experience

### The one prompt

```text
Help me pick up my work in a new chat without starting over.
Open this guide and follow it one step at a time:
https://raw.githubusercontent.com/amulbham/git-project-memory/RELEASE/START.md
If that link fails, try:
https://github.com/amulbham/git-project-memory/blob/RELEASE/START.md

If you can't open either, say so, then ask what I'm working on
and help me draft a short note and a prompt for my next chat.
Don't change any files without my approval.
```

`RELEASE` is the release tag. During testing it is `test-reader-boot-v0.1`. The raw link comes first because fetch services throttled the GitHub page view in 3 of 5 pilot sessions on 2026-12-21. The last sentence keeps the session useful when nothing can be fetched.

### The reader's journey

| Stage | What the reader sees | Target |
| --- | --- | --- |
| 1 Boot | The assistant says it opened the guide, or exactly what failed | First reply |
| 2 Intake | One question about their work, unless they already said | First reply |
| 3 Route | The assistant names the simplest path and why, in a sentence | By turn 2 |
| 4 First result | A short record drafted in chat, or the sample project recovered | By turn 3 |
| 5 Save | The record saved by the reader, or by the assistant after approval | When they choose |
| 6 Handoff | One ready-to-paste prompt with the real location filled in | After the save |
| 7 Proof | A fresh chat recovers the record; the reader checks it | Next chat |

Three rules hold at every stage: one question at a time, no write without approval for that write, and no claimed save the assistant cannot verify.

### The paths

The route depends on two facts: where the work lives and what the assistant can reach there. Familiarity changes only how much is explained.

| Path | Reader's situation | Route file |
| --- | --- | --- |
| Show me | Curious, no project yet, wants to see it work | [demo/README.md](../../demo/README.md) |
| Chat only | Work lives in chats; no connected tools | [WITHOUT_GIT.md](../../WITHOUT_GIT.md) |
| Shared record | A document or task the assistant may or may not read | [WITHOUT_GIT.md](../../WITHOUT_GIT.md) |
| New repository | Wants Git; new to GitHub or starting fresh | [GITHUB_BASICS.md](../../GITHUB_BASICS.md), [prompts/INITIALIZE.md](../../prompts/INITIALIZE.md) |
| Existing repository | Code or writing already in Git | [prompts/ADAPT.md](../../prompts/ADAPT.md) |
| Resume | Already has a handoff or project instructions | The project's own records |

Out of scope for the reader path: any private runtime, kernel or instance system. The reader experience must work with an ordinary chat assistant and public files.

## Part 2 · From path to bootable state

Every path ends in the same record shape. Only the container changes. This is what makes one prompt enough: the paths differ in where state lives, not in what state is.

### The boot record

```text
Goal and current work    what is being made, and where its current version is
Decisions and reasons    accepted choices with reasons; rejected or replaced choices marked
Open questions           what is still undecided
Next permitted action    the next step, and any approval it still needs
Source                   location and version: commit, link, file name or "pasted note"
```

Empty fields are left out or marked unknown. A suggestion never appears as a decision.

### What each path produces

| Path | Where the state lives | What the next chat receives | What the next chat reads first | How the reader checks it |
| --- | --- | --- | --- | --- |
| Show me | `demo/sample-project/` in this repository, read-only | Resume prompt from `demo/sample-project/HANDOFF.md` | STATE.md, then IWL.md, then draft.md | [demo/ANSWER_KEY.md](../../demo/ANSWER_KEY.md) |
| Chat only | A note the reader saves, for example `PROJECT.md` | The note, attached or pasted | The note | Against a decision the reader remembers |
| Shared record | Top section of the doc or task, dated decision log below | The link if readable, otherwise a pasted copy | Current account, then log | Same, plus whether comments were readable |
| New repository | `STATE.md`, with `IWL.md` once decisions accumulate | Repository, branch, folder, commit | STATE.md, HANDOFF.md if present | Cited files and the reported commit |
| Existing repository | The project's existing records, or a minimal added STATE.md | Repository, branch, folder, commit | The project's own entry point | Same; no second setup |
| Resume | Unchanged | Whatever the handoff names | Whatever the handoff names | Differences from the handoff reported |

### The boot sequence in a fresh chat

1. Open the location named in the prompt, or say exactly what could not be opened.
2. Read the entry record, then the decision history, then the current work, at one version.
3. Report the five fields with a source for each, and separate recorded facts from inferences.
4. Name any conflict, gap or newer change.
5. Stop before acting. Wait for the reader to authorize the next step.

The Show me path lets a reader run this sequence on a ready-made project before trusting it with their own.

## Open design questions

- Whether the article should also print the Show me prompt, or leave it to START.md.
- Which release tag the article pins, and when.
- Whether to add a provider other than Claude to the first live trial round.
