# Adopt GPM for your own project

[Start with one prompt](README.md#try-it) if you’d like the assistant to guide you. Already using GPM? Resume from your project’s governing record or handoff; do not repeat setup or prepare a new handoff just to continue. The steps below are for readers who want to set up their own project.

Choose one small, non-sensitive project. You need an objective, any constraints and permission to share the work. The Git path assumes basic familiarity with repositories, branches and commits.

| Where are you starting? | First action |
|---|---|
| Starting a new project | Begin with one note and save working assets when they exist. |
| Taking over from someone else | Link their governing record if accessible; otherwise use a labeled dated copy, check for newer records and preserve approval limits. |
| New to GitHub or unsure about access | [Create a practice repository and test the connection](GITHUB_BASICS.md) |
| No Git access | [Use Markdown, a shared document or Asana](WITHOUT_GIT.md) |
| Existing repository | Use the proposal below on the correct branch and folder. Preserve current work and conventions. |
| Paper or software project | Substitute the [writing](templates/research-project/ADOPT.md) or [development](templates/development-project/ADOPT.md) prompt for step 1. |
| Already set up | Resume from existing records; [test a handoff](FIRST_HANDOFF.md) when you want to switch. |

Use only the prompts that fit your access. If the assistant cannot open the methodology, use the self-contained starter prompt or save a reviewed note with your objective, current work, decisions and reasons, rejected choices, open questions and next step. If it cannot write, use the manual option in step 2 and save later checkpoints yourself.

Release-candidate guidance. The prompts reference the current development version until the first release is published. Use your own project as the target.

## 1. Initialize

```text
I want to adopt Git Project Memory (GPM) for my project.

Methodology:
https://github.com/amulbham/git-project-memory/tree/development

Target repository: [your repository]

Target branch: [your branch]
Project folder: [path or repository root]

Project objective: [describe what you want to accomplish]

Project constraints: [any relevant requirements or limitations]

Read START_HERE.md and the relevant methodology and reference templates.

Inspect my project and recommend an appropriate GPM architecture, authoritative working artifacts and local operating conventions.

Keep the architecture proportional to the project's purpose. Establish conventions for preserving consequential decisions, checkpointing and session handoffs.

Present your recommendation for review before creating or modifying files.
```

Review the recommendation: where current work lives, how decisions and rationale are retained, when checkpoints happen, how recovery works, and what authority the assistant has. Ask for changes if necessary. Do not assume repository access or writes are available.

## 2. Approve initialization

**Manual option** — “Prepare the proposed file contents for my review. Do not change the repository.” Review and save the agreed files, then copy the commit link. Skip the write prompt below.

**With authorized write access**

```text
Approved. Initialize the project using the agreed architecture and operating conventions. Commit the authorized files and verify the resulting state.
```

Review the resulting files and verification report. For existing projects approve adaptation rather than replacing existing records. Work normally; no need to log every interaction manually.

## 3. Checkpoint meaningful progress

```text
Let's checkpoint. Follow the agreed scope. If you cannot save changes, give me the proposed updates to review and save.
```

Use at meaningful milestones, before leaving a substantial work session, or when consequential decisions need preservation. The assistant reconciles authorized assets, decisions/rationale and current state under local conventions; removes answered questions from the open list and preserves consequential resolutions. Review the report, gaps and committed ref. Keep the current-state record concise: reconcile and replace outdated entries, preserve their relevant history in retained decisions, checkpoints or versions, and keep active constraints and unresolved issues recoverable. See [how to reconcile accumulated state](evergreen/OPERATING_CYCLE.md#reconcile-accumulated-state). A checkpoint is not blanket permission to merge, release or perform unrelated work.

## 4. Change conversations

```text
Prepare a handoff for my review and give me the proposed prompt for a new chat.
```

Review the handoff, explicitly approve any intended saves or exports, and reconcile new answers given during approval before finalizing the handoff and its resume prompt. Do not silently change governing records outside the approved scope. Then use the finalized prompt in a compatible new conversation. The successor retrieves project records, checks the ref, reports current state and gaps before consequential work. Review recovery and authorize the next task. Routine resume does not require rereading evergreen methodology. If access is missing or state conflicts, resolve that before proceeding.

Only when switching, reopen the governing record and any existing working assets, and finalize the handoff with the exact reachable version (a commit or named/dated document) or attachment/paste instructions. Reuse already-current records rather than creating a duplicate. If the next conversation cannot access a local Git commit, have the assistant propose the exact reviewed export contents, destination, and operations before you approve them. Export the governing record and work, or a suitable bundle; include exact attachment instructions rather than assuming a push. [Check the new conversation against your own decisions](FIRST_HANDOFF.md) ([development plain text](https://raw.githubusercontent.com/amulbham/git-project-memory/development/FIRST_HANDOFF.md); for a pinned guide substitute the same tag or commit before fetching) before continuing. If recovery misses a detail or cannot access the work, correct the record or access and check again.

## What you are maintaining

The project is the unit of continuity. The chat is a working surface. Preserve relevant artifacts, decisions and developmental records, not every conversational turn. Git is one implementation of shared project state; other shared surfaces may serve similar responsibilities. This guide is not a guarantee of assistant reliability or access.

## See the workflow in practice

- [Route Shade Guide](examples/acceptance-demonstration/WALKTHROUGH.md)
- [Community Garden Coordinator's Guide](examples/cross-provider-demonstration/WALKTHROUGH.md)
- [Detailed operating prompts](prompts/README.md)

## Coding projects

Start with [the development reference](templates/development-project/README.md): one coding agent across sessions, optional separate planning and coding environments, or advanced governed roles. Use the same initialization, checkpoint and handoff prompts. Before clearing context, verify retained state and account for uncommitted/local-only work. A checkpoint does not authorize deployment or unrelated changes.

## Reference-guided adoption

Optional tailored initialization prompts: [research and writing](templates/research-project/ADOPT.md), [software development](templates/development-project/ADOPT.md). Use one instead of the general initialization prompt, then follow steps 2–4 using the manual option if needed.

## Real-project case studies

- [Research paper development](templates/research-project/CASE_STUDY.md)
- [Coding continuity and website Planner](templates/development-project/CASE_STUDY.md)
