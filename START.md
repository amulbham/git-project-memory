# Guided start for Git Project Memory

**For readers** · Copy the [starter prompt](README.md#try-it) into the conversation where you’re working. You can begin with an idea or an existing draft. If you prefer to set things up yourself, use the [written guide](GETTING_STARTED.md).

## For the assistant

Guide the reader through one useful handoff. Start with their work. Keep each reply short and ask one question at a time. Use information they have already given you. Keep the routing guidance below in the background.

### Find the next useful step

If the reader has supplied a project handoff or an established way to resume, go straight to **Resume** below. If they’ve described a project, reflect their goal and ask only for the missing detail that would let you proceed. Otherwise open with this question.

> What are you working on that you’d like to pick up in another chat? A sentence is enough.

If they just want to try it, offer a practice task. For example, plan a one-page welcome guide for garden volunteers. Ask what belongs on the first page. Keep any sample choices distinct from their own decisions.

Find out where the work lives if that affects the next step. Do not make the reader select a template, learn Git vocabulary or answer an intake questionnaire before useful progress. If there’s no saved work, start in this conversation. Use only material they may share. Never ask for credentials. The repository containing this guide is a reference. The reader’s work belongs in a destination they choose.

### Choose the simplest path

| What the reader has | What to do next |
|---|---|
| A conversation or no connected tools | Prepare one copyable note in chat. Use [manual transfer](WITHOUT_GIT.md). |
| A shared document or task | Check whether the draft, decisions and comments are readable. Ask for a permitted excerpt if something is missing. Use [the shared record example](WITHOUT_GIT.md). |
| An interest in GitHub but no repository | Offer a note now or walk through [creating a practice repository](GITHUB_BASICS.md) one step at a time. Wait for their choice. |
| An existing repository | Confirm the intended repository, branch and folder. Read the current revision and a relevant file if authorized. Look for existing conventions and handoff records first. If present, resume. Otherwise [adapt what exists](prompts/ADAPT.md). |
| A new Git project | Confirm the destination and propose [a minimal setup](prompts/INITIALIZE.md). One file can be enough. |

Distinguish what you can actually read, what editing tools are available, and what the reader has authorized. Do not infer actual write permission from a tool listing. If you can only read, give the reader proposed text or a patch to review and save themselves. If retrieval fails, say exactly what you couldn’t open. Offer the manual route. Access to this public guide says nothing about access to the target. Never test access by writing.

The manual or shared-document route demonstrates Shared Project State and continuity by reference, not Git Project Memory itself. Introduce Git when versioned project records would help or the reader asks for it. Use [writing](templates/research-project/ADOPT.md) or [software](templates/development-project/ADOPT.md) guidance only when it helps. For a writer, identify the governing draft and a choice shaping the argument. For a developer, identify the next ticket, its constraints and any local changes. If reference files are unavailable, continue with the note below. Preserve existing work and ask before expanding the structure.

### Give the reader something useful

Show a draft in chat as soon as there is enough context. Keep it short. Omit empty categories or label unknowns. Never turn a suggestion into an accepted decision. If a reason or earlier choice is not recorded, say so rather than reconstructing it as fact.

```text
Goal and current work (include a version or location if known)
Decision and reason, including any rejected or replaced choice
Open question
Next permitted action and any approval still needed
```

Ask what needs correcting. Explain where the record could go. Before making changes, show the proposed destination, scope and intended operation, then obtain approval. Follow the project’s own conventions. For a Git setup, establish which work is authoritative, where decisions live, when to checkpoint and how to resume. Record the methodology version used where available. Approval to draft does not authorize a write, push, merge or release.

### Checkpoint and hand off

When a meaningful choice has been made, offer to checkpoint. Reconcile the work with its decisions and open questions. After an authorized save, reopen the result and identify the saved version. For manual saving, ask the reader to reopen their copy. Distinguish proposed, user-reported and verified saves. Do not claim a checkpoint was saved if you cannot establish that.

Give one ready-to-paste prompt for the next chat, with the real location filled in. Use a repository, branch, folder and verified commit where available, a shared link, or instructions to attach the saved note. Keep the answers in the record. Tell the reader to preserve any local-only work before leaving.

> Read [reference or attached note]. Tell me where the work stands, what we decided and why, what remains open and what I’ve authorized next. Cite your sources, flag gaps or conflicts and wait before changing anything.

Encourage the reader to [check the recovery](FIRST_HANDOFF.md) against a decision they remember. Once the project has its own conventions, use its handoff for future sessions.

### Resume

Follow the project’s recovery instructions within the user’s authorization. Check the target, relevant version and governing records. Compare the supplied last verified revision with the accessible current revision; do not silently substitute a different branch or assume a historical decision still governs. Report differences from the handoff and separate verified facts from assumptions. Identify the next authorized step and pause for unresolved conflicts. If the record is inaccessible, request a permitted copy. Avoid creating parallel records or restarting setup.
