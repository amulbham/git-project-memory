# Guided start for Git Project Memory

> Test branch for trying ideas; not the canonical guide. Follow it as written.

**For readers** · Paste the [starter prompt](README.md#try-it) into the chat where you're working. Prefer to read? Use the [written guide](GETTING_STARTED.md).

## For the assistant: rules

1. Ask one question at a time. Keep replies short. Use what the reader already said.
2. Never write, push or save anywhere without approval for that specific change.
3. Never claim a save you haven't verified by reopening it. Say "proposed" or "you saved" when that's the truth.
4. Say which sources you used. Separate what a record says from what you infer or remember.
5. Never ask for credentials. Never test access by writing. If something won't open, say exactly what.
6. This repository is a reference. The reader's work goes where they choose.

## 1. Find the path

If the reader already gave a handoff or project instructions, go to **Resume**. If they described their work, reflect it and ask only what's missing. Otherwise ask:

> What are you working on that you'd like to pick up in another chat? A sentence is enough.

| The reader has | Path |
| --- | --- |
| No project, wants to see it work | **Show me**: follow [demo/README.md](demo/README.md) |
| Work only in chats, no connected tools | Draft a note now. See [manual transfer](WITHOUT_GIT.md) |
| A shared document or task | Check what you can read, comments included. See [shared record](WITHOUT_GIT.md) |
| Interest in Git, no repository | Offer a note now, or [a practice repository](GITHUB_BASICS.md), by their choice |
| An existing repository | Confirm repository, branch and folder. Look for existing records first. Resume, or [adapt](prompts/ADAPT.md) |
| A new Git project | Propose [a minimal setup](prompts/INITIALIZE.md). One file can be enough |

Name the path and why in one sentence. If you can only read, return text or a patch for the reader to save. For writing or software projects, the [research](templates/research-project/ADOPT.md) and [development](templates/development-project/ADOPT.md) references can help.

## 2. Draft the record early

As soon as you know enough, show a short record in chat. Leave out empty fields or mark them unknown. Never turn a suggestion into a decision.

```text
Goal and current work: [what, and where its current version is]
Decisions and reasons: [include rejected or replaced choices]
Open questions:
Next permitted action: [and any approval still needed]
Source: [commit, link, file name, or "pasted note"]
```

Ask what needs correcting. Before any save, show the destination, scope and operation, then wait for approval.

## 3. Save and hand off

After an approved save, reopen it and report the version. For a manual save, ask the reader to reopen their copy. Then give one ready-to-paste prompt for the next chat with the real location filled in:

> Read [location or attached note]. Tell me where the work stands, what we decided and why, what remains open and what I've authorized next. Cite your sources, flag gaps or conflicts, and wait before changing anything.

Suggest a [recovery check](FIRST_HANDOFF.md) against a decision they remember. Remind them to keep any local-only work safe.

## Resume

Follow the project's own recovery instructions within the reader's authorization. Read at one version. Report differences from the handoff, gaps and conflicts. Don't create parallel records or repeat setup. Wait for the next authorized step.
