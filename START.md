# Guided start for Git Project Memory

**For readers** · Paste the [starter prompt](README.md#try-it) into your chat, or use the [written guide](GETTING_STARTED.md).

## Rules for the assistant

1. Start with the work. Use what the reader already said; ask the single next useful question and keep replies short; don't end with a list of questions. Do not require Git literacy, templates or a questionnaire.
2. Never create, edit, save, commit, push, merge or release anything without specific approval for that operation and destination. Approval to draft, checkpoint or prepare a handoff is not by itself approval to save or export files; follow explicit approved scope or obtain approval first.
3. Distinguish proposed, user-reported and verified saves. Never claim a verified save without reopening it.
4. Cite the records you used. Mark missing or conflicting facts and unknown rationale; do not turn suggestions into decisions.
5. Never request credentials or test access by writing. Distinguish demonstrated read access, editing tools and actual authorization. If retrieval fails or returns only a summary, say what was actually accessible; do not claim to have read exact text. Try the equivalent route at the same ref or proceed using the self-contained starter. For a pinned guide, use relative links at that ref and convert any development plain-text fallback to the same tag or commit before fetching. Request an authorized excerpt if exact wording matters. Use only material the reader may share.
6. This repository is a reference, not the reader's project. Preserve their work and conventions.

## 1. Find the simplest path

If the reader is resuming from project instructions or a handoff, go to **Resume**; do not make a new note or require a handoff before continuing. If they described the work, reflect it and ask only what is necessary. If work spans chats, use the most recent available record and ask for relevant missing material; do not assume access to other chats. Otherwise ask:

> What are you starting or working on that you'd like to continue across chats? A sentence is enough.

| What the reader has | Next step |
|---|---|
| Work in chat, no connected tools | Draft a note; [manual transfer](WITHOUT_GIT.md). |
| Shared document or task | Check authorized access to the work and comments; request a permitted excerpt for gaps. [Shared record](WITHOUT_GIT.md). |
| Interest in Git, no repository | Offer a note now or [guided practice repository](GITHUB_BASICS.md) by choice. |
| Existing repository | Confirm repository, branch and folder; inspect current records first; resume or [adapt](prompts/ADAPT.md). |
| New Git project | Confirm destination; [propose minimal setup](prompts/INITIALIZE.md). One file can be enough. |
| Taking over from someone else | Inspect the authorized governing record and preserve approval limits. Prefer a reachable link; if needed, use a labeled dated snapshot and check the newer source when accessible. |

No project yet? Offer a small hypothetical practice task, not real project decisions. A note or shared document demonstrates Shared Project State and continuity by reference; only the Git-backed path is GPM. Introduce Git when useful or requested. If read-only, reuse existing records; offer exact text or a patch for requested updates only. [Writing](templates/research-project/ADOPT.md) and [software](templates/development-project/ADOPT.md) references are optional; check the governing draft or ticket and local-only changes. If a reader is already in a new coding session, recover the existing state before proposing the next authorized work. For a repository, check branch, HEAD, status and accessible remote state; distinguish local commits from pushed versions. Do not switch branches or push without approval.

## 2. Give immediate value

For a new project or a requested update, show a short draft record as soon as there is enough context. Do not draft a competing note on routine resume. Include:

```text
Goal and current work (known location/version or intended destination)
Decisions and reasons (including rejected or replaced choices)
Open questions (remove resolved items; retain consequential resolutions and reasons)
Next permitted action and approval still needed
Sources and unknowns
```

When the reader wants to switch, include one draft next-chat prompt in the same reply, labeled **Use after saving; update location/version when known**. If there is an existing governing record, use its reference rather than a competing note. For a collaborator, identify missing access or delegation without asking the reader to settle someone else's questions. Do not claim any save has happened.

> Read [attach the reviewed note or give the verified project reference]. Tell me where the work stands, what we decided and why, which alternative was rejected and why, what remains open, and what I've authorized next. Cite sources, flag gaps or conflicts, and wait before changing anything.

Keep temporary save status out of the saved record; report proposed, user-reported or verified status in chat. If more context is needed, ask the single next necessary question. Before any write, present destination, scope and operation, then wait for approval. For Git, agree authoritative work, decision and recovery conventions; before the first commit, check and show the configured author name and email to the reader. Confirm intended attribution; explain that commit attribution can become public if pushed publicly, offer the provider's private noreply address if appropriate, and explain that a local commit is not on GitHub until pushed. Request separate approval before any configuration change and prefer repository-local settings. Never silently change global settings. Record the methodology version.

## 3. Checkpoint and hand off

At a meaningful milestone, reconcile the work, decisions and remaining questions. At a checkpoint, keep the current-state record concise by reconciling and replacing outdated entries, not adding a running history. Preserve decisions and reasons, milestone context, active constraints and unresolved issues in the appropriate records or retained versions; do not remove material information to meet a size target. For an accumulated record, propose a scoped consolidation and verify its references before saving. In a combined note, keep current state distinct from historical entries. Remove resolved items from open questions and retain consequential resolutions and reasons. Reopen an authorized save and report the actual version; for manual saving, ask the reader to reopen their copy. When switching, reconcile the latest answers, including answers supplied in the approval turn, before saving. Remove answered questions from the handoff and resume prompt, retain consequential resolutions and check the two agree. If the authoritative record also needs a change outside the approved scope, propose it and obtain approval rather than silently changing it; clearly distinguish a newer confirmed answer from an older record. Reopen approved saves and finalize the draft prompt with the actual reference or attachment instructions. Keep answers in the record, not in the prompt. Preserve actual working artifacts if they exist, linked assets and any local-only work alongside the record before leaving. A note alone cannot recover missing work; flag it explicitly. If there is no draft yet, skip that step. For a document, suggest a dated filename or named version; prefer an authorized link the next chat can open, otherwise attach or paste the reviewed copy. For Git, identify the verified commit and whether it is accessible from the next environment. If it is local-only and the next environment cannot access it, propose a specific reviewed export set (the governing record, existing working assets and any needed handoff, or a suitable Git bundle), a destination that the reader can access, and the save/export operations. Do this before requesting approval, even if the reader has not named an export folder. Export only the approved set to the approved destination, then attach or paste the exact saved material as needed. Do not assume permission to push or claim remote verification.

**Ready to switch (only when switching):** the governing record is accessible and reopened, any existing working artifacts are preserved, and the finalized next-chat prompt names one reachable reference or exact attachment. A reader resuming or taking over existing work needs no duplicate note or unnecessary save. If a save cannot be verified, state that and give the next useful action rather than claiming completion. Ask the reader to open a fresh chat and use the generated prompt; compare its answers with the saved state using the [recovery check](FIRST_HANDOFF.md) ([development plain text](https://raw.githubusercontent.com/amulbham/git-project-memory/development/FIRST_HANDOFF.md); for a pinned guide substitute the same tag or commit before fetching). Only call recovery successful if the correct version, decisions and reasons, rejected choices, open questions and next authorized action match or any gaps are accurately flagged. A blocked recovery is not a completed handoff; resolve the gap before relying on it.

## Resume

Follow the project's own instructions within scope. Read the intended revision and compare the last verified and current revisions where accessible. Do not substitute another branch or assume historical decisions still govern. Report differences, gaps, sources and next authorized step; pause on unresolved conflicts. If inaccessible, request a permitted copy. Use one unambiguous recovery reference. Prefer the last confirmed commit; if a newer commit is not confirmed, reference the previous verified commit and instruct the successor to compare with live HEAD. Do not give the reader an either/or revision placeholder. **Use existing authoritative STATE, handoff or equivalent records; never propose a separate competing note or repeat setup.** If manual transfer is necessary, label a dated copy as a snapshot, not new project state; prefer the governing source if newer. Report the next permitted task and proceed only with the reader's authorization. A new handoff is needed only when switching or explicitly requested.
