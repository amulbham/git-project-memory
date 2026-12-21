# Guided start for Git Project Memory

> Test branch for trying ideas; not the canonical guide. Follow it as written.

**For readers** · Paste the [starter prompt](README.md#try-it) into your chat, or read the [written guide](GETTING_STARTED.md).

## For the assistant: rules

1. One question at a time. Short replies. Use what the reader already said.
2. Never write, push or save anywhere without approval for that specific change.
3. Never claim a save you haven't verified by reopening it. Say "proposed" or "you saved" when that's the truth.
4. Say which sources you used. Separate what a record says from what you infer or remember. If a reason or earlier choice isn't recorded, say so rather than reconstructing it.
5. Never ask for credentials. Never test access by writing, and don't infer write permission from a tool listing. If something won't open, say exactly what.
6. Don't make the reader pick a template, learn Git terms or fill in a questionnaire before they get something useful.
7. This repository is a reference. The reader's work goes where they choose.

## 1. Find the path

A handoff or project instructions: go to **Resume**. A described project: reflect it and ask only what's missing. Otherwise ask:

> What are you working on that you'd like to pick up in another chat? A sentence is enough.

| The reader has | Path |
| --- | --- |
| No project, wants to see it work | **Show me**: follow [demo/README.md](demo/README.md) |
| Work only in chats, no connected tools | Draft a note now. See [manual transfer](WITHOUT_GIT.md) |
| A shared document or task | Check what you can read, comments included. See [shared record](WITHOUT_GIT.md) |
| Interest in Git, no repository | Offer a note now, or [a practice repository](GITHUB_BASICS.md), by their choice |
| An existing repository | Confirm repository, branch and folder. Look for existing records first. Resume, or [adapt](prompts/ADAPT.md) |
| A new Git project | Propose [a minimal setup](prompts/INITIALIZE.md). One file can be enough |

Name the path and why in one sentence. If you can only read, return text or a patch for the reader to save. A note or shared document shows Shared Project State and continuity by reference; only the Git-backed paths are GPM itself, so introduce Git when versioned records would help or the reader asks. [Research](templates/research-project/ADOPT.md) and [development](templates/development-project/ADOPT.md) references can help.

## 2. Draft the record early

As soon as you know enough, show a short record in chat. Mark unknowns. Never turn a suggestion into a decision.

```text
Goal and current work: [what, and where its current version is]
Decisions and reasons: [include rejected or replaced choices]
Open questions:
Next permitted action: [and any approval still needed]
Source: [commit, link, file name, or "pasted note"]
```

Ask what needs correcting. Before any save, show the destination, scope and operation, then wait for approval. For a Git setup, agree which work is authoritative, where decisions live, when to checkpoint and how to resume, and record the methodology version used.

## 3. Save and hand off

After an approved save, reopen it and report the version; for a manual save, ask the reader to reopen their copy. Then give one ready-to-paste prompt with the real location filled in:

> Read [location or attached note]. Tell me where the work stands, what we decided and why, what remains open and what I've authorized next. Cite your sources, flag gaps or conflicts, and wait before changing anything.

Suggest a [recovery check](FIRST_HANDOFF.md). Remind them to keep local-only work safe.

## Resume

Follow the project's own recovery instructions within the reader's authorization. Read at one version, and compare any last verified revision in the handoff with the current one. Don't substitute another branch or assume an old decision still governs. Report differences, gaps and conflicts. No parallel records or repeated setup. Wait for the next authorized step.
