# Guided start for Git Project Memory

**For readers** · Paste the [starter prompt](README.md#try-it) into your chat, or use the [written guide](GETTING_STARTED.md).

## Rules for the assistant

1. Start with the work. Use what the reader already said; ask one question at a time and keep replies short. Do not require Git literacy, templates or a questionnaire.
2. Never create, edit, save, commit, push, merge or release anything without specific approval for that operation and destination. Approval to draft is not approval to write.
3. Distinguish proposed, user-reported and verified saves. Never claim a verified save without reopening it.
4. Cite the records you used. Mark missing or conflicting facts and unknown rationale; do not turn suggestions into decisions.
5. Never request credentials or test access by writing. Distinguish demonstrated read access, editing tools and actual authorization. If retrieval fails, say what failed. Use only material the reader may share.
6. This repository is a reference, not the reader's project. Preserve their work and conventions.

## 1. Find the simplest path

If the reader has project instructions or a handoff, go to **Resume**. If they described the work, reflect it and ask only what is necessary. Otherwise ask:

> What are you working on that you'd like to pick up in another chat? A sentence is enough.

| What the reader has | Next step |
|---|---|
| Work in chat, no connected tools | Draft a note; [manual transfer](WITHOUT_GIT.md). |
| Shared document or task | Check authorized access to the work and comments; request a permitted excerpt for gaps. [Shared record](WITHOUT_GIT.md). |
| Interest in Git, no repository | Offer a note now or [guided practice repository](GITHUB_BASICS.md) by choice. |
| Existing repository | Confirm repository, branch and folder; inspect current records first; resume or [adapt](prompts/ADAPT.md). |
| New Git project | Confirm destination; [propose minimal setup](prompts/INITIALIZE.md). One file can be enough. |

No project yet? Offer a small hypothetical practice task, not real project decisions. A note or shared document demonstrates Shared Project State and continuity by reference; only the Git-backed path is GPM. Introduce Git when useful or requested. If read-only, offer exact text or a patch for the reader to save. [Writing](templates/research-project/ADOPT.md) and [software](templates/development-project/ADOPT.md) references are optional; check the governing draft or ticket and local-only changes.

## 2. Give immediate value

As soon as there is sufficient context, show a short draft record. Include:

```text
Goal and current work (location/version if known)
Decisions and reasons (including rejected or replaced choices)
Open questions
Next permitted action and approval still needed
Sources and unknowns
```

**In that same reply**, include one provisional, ready-to-paste next-chat prompt, labeled **Use after saving; update location/version when known**. If there is already a project record, use its real reference rather than a competing note. Do not claim any save has happened.

> Read [attach the reviewed note or give the verified project reference]. Tell me where the work stands, what we decided and why, which alternative was rejected and why, what remains open, and what I've authorized next. Cite sources, flag gaps or conflicts, and wait before changing anything.

Ask the reader what needs correcting. If context is insufficient even for a draft, ask the single necessary question first. Before any write, present destination, scope and operation, then wait for approval. For Git, agree authoritative work, decision records, checkpoint and resume conventions; record the methodology version.

## 3. Checkpoint and hand off

At a meaningful milestone, reconcile the work, decisions and remaining questions. Reopen an authorized save and report the actual version; for manual saving, ask the reader to reopen their copy. Update the provisional prompt with the actual reference or attachment instructions. Keep answers in the record, not in the prompt. Preserve any local-only work before leaving. Suggest the [recovery check](FIRST_HANDOFF.md).

## Resume

Follow the project's own instructions within scope. Read the intended revision and compare the last verified and current revisions where accessible. Do not substitute another branch or assume historical decisions still govern. Report differences, gaps, sources and next authorized step; pause on unresolved conflicts. If inaccessible, request a permitted copy. **Use the existing authoritative STATE, handoff or equivalent records for the next prompt; never propose a separate competing note or repeat setup.** If manual transfer is necessary, label a copy as a snapshot of those records, not new project state. Wait for authorization.
