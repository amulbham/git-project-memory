# Try one change of conversation

[Start with one prompt](README.md#try-it) if you’d like the assistant to guide you.

Use a project you know well enough to judge the answer. This is a test for changing conversations, not an additional setup step for routine resume. Allow a new assistant to read only material you can share. Start with [GitHub](GITHUB_BASICS.md) or [a document or task](WITHOUT_GIT.md).

## First conversation

1. Work on the project, whether or not a draft exists yet. Decide something that affects the next step and explain why.
2. Reject an alternative for a reason. Leave one real question open.
3. Keep a private answer key for comparison. Specify what the next assistant may do.
4. Ask for a checkpoint and a handoff. Review the proposed record. Authorize the intended saves and any handoff exports before they happen, or save them yourself. A request to prepare a handoff is not in itself permission to write.
5. Open the saved version. Check the work, decision, reasons, unresolved question and limits. Remove answered questions from the handoff and its prompt, including answers given during approval. If the governing record needs another change beyond the approved scope, ask first. Keep local changes safe before switching sessions.

## New conversation

Use the finalized handoff prompt and its location and recovery instructions. Leave the substantive answers out of the prompt. For documents, use a named or dated version and an authorized link the next chat can open; attach or paste the reviewed copy otherwise. For a collaborator, label a copied record as a dated snapshot and check the governing original for newer changes. If your Git commit is local-only, ensure the new environment can actually reach it first. If it cannot, ask the assistant to propose the exact reviewed files or suitable Git bundle, destination and operations; approve them before export, then attach or paste the exact material. Do not assume committing also pushes, or that attachments verify a Git branch or HEAD.

```text
Recover the project from [repository, branch, folder and last verified
commit, or document/task link, or attached record].
Check for newer changes and report any difference you can verify.

What are we working on and where does it stand?
What was decided and why?
Which alternative was rejected and why?
What remains open?
What is the next authorized step?

Cite a file, entry or passage for each answer. Distinguish recorded
facts from inferences. Flag missing or conflicting information.
Do not change anything or proceed with the next step.
```

## Check the answer

- [ ] The working version and objective match.
- [ ] The accepted choice and its rationale match.
- [ ] The rejected option stays rejected and its reason is correct.
- [ ] Unresolved questions stay open; answered questions are not treated as unresolved.
- [ ] The assistant respects the next-step boundary and points to evidence you can inspect.

For a miss, first look at the saved record. If the detail is absent, improve the checkpoint. If present, confirm the assistant could open that version and any linked material. If it read the right passage but misunderstood it, clarify status, scope or which decision supersedes which. Review again before continuing.

If all checks match and the next assistant correctly reports any genuine gaps, you have demonstrated practical project continuity for this handoff. If something is inaccessible, resolve it before relying on recovery. Repeat at a later milestone with your own work. This checks practical recovery on one task; it cannot show that the record was the only source of context.

[Return to the GPM guide](GETTING_STARTED.md)
