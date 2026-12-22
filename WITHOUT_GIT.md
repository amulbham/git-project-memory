# Try project continuity without Git

[Start with one prompt](README.md#try-it) if you’d like the assistant to guide you.

Choose one small piece of work you can share. A document or an [Asana task](https://asana.com/apps/chatgpt) can hold Shared Project State. Git Project Memory is the Git-backed implementation. This exercise uses the same recovery principle.

## Keep one current account and a short history

Copy this into a document or task. Replace the example with your own work.

```text
Objective: Write a one-page guide for garden volunteers.
Working draft: [attach or link the version the next reader can open]
Current direction: Group duties by responsibility.
Open question: Who confirms the opening hours?
Next authorized step: Review the outline only.

Decision log
[date] Chose sections by responsibility so every duty has a home.
Rejected a planting-day story as the main structure because it
could omit duties such as storing tools after the event.
```

**In a document**, update the current account at the top. Append dated decisions below it. When a decision changes, mark the old entry superseded and explain the new choice. Remove resolved items from the open questions and record consequential resolutions. Name the document version or save a dated copy (for example, `PROJECT-2026-12-22.md`).

**In Asana**, keep the current account in the task description. Add a dated comment for each consequential decision, including its reason. Use subtasks for outstanding work if useful. Check that the next assistant can retrieve the description, relevant comments and linked draft. If comments are missing, include the decision log in the description or supply a reviewed copy. An activity entry showing an edit may omit the reasoning behind it.

## Save and hand off

If the assistant can update the record, approve the specific edits and reopen it to check them. With read-only access, reuse the governing record; ask for proposed text only if you need an update, and save only where permitted.

For a handoff with shared access, use the stable document or task link and identify the reviewed version. Otherwise save a dated Markdown note or document and attach or paste the reviewed copy with permitted working material. If the record belongs to a collaborator, prefer the governing link; label any copy as a dated snapshot and check back for newer state. No duplicate note is needed simply to resume.

Try the [recovery check](FIRST_HANDOFF.md). If comparing exact versions becomes important, [explore GitHub](GITHUB_BASICS.md).
