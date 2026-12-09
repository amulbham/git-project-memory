# Adopt GPM for your own project

Approved reader guide for the development methodology. Observe RUN-001 and RUN-002 first if useful; reproducing either fixture is not required. Prerequisites: a Git repository you control, an assistant with compatible repository read/write access, and permission to share the relevant project material. Basic Git familiarity helps. For existing repositories preserve existing conventions and files; inspect before adapting. The methodology development ref is a review draft; replace with intended released ref at publication.

## 1. Initialize

```text
I want to adopt Git Project Memory (GPM) for my project.

Methodology:
https://github.com/amulbham/git-project-memory/tree/development

Target repository: [your repository]

Target branch: [your branch]

Project objective: [describe what you want to accomplish]

Project constraints: [any relevant requirements or limitations]

Read START_HERE.md and the relevant methodology and reference templates.

Inspect my project and recommend an appropriate GPM architecture, authoritative working artifacts and local operating conventions.

Keep the architecture proportional to the project's purpose. Establish conventions for preserving consequential decisions, checkpointing and session handoffs.

Present your recommendation for review before creating or modifying files.
```

Review the recommendation: where current work lives, how decisions and rationale are retained, when checkpoints happen, how recovery works, and what authority the assistant has. Ask for changes if necessary. Do not assume repository access or writes are available.

## 2. Approve initialization

```text
Approved. Initialize the project using the agreed architecture and operating conventions. Commit the authorized files and verify the resulting state.
```

Review the resulting files and verification report. For existing projects approve adaptation rather than replacing existing records. Work normally; no need to log every interaction manually.

## 3. Checkpoint meaningful progress

```text
Let's checkpoint.
```

Use at meaningful milestones, before leaving a substantial work session, or when consequential decisions need preservation. The assistant reconciles authorized assets, decisions/rationale and current state under local conventions. Review the report, gaps and committed ref. A checkpoint is not blanket permission to merge, release or perform unrelated work.

## 4. Change conversations

```text
Prepare a handoff and give me the prompt for a new chat.
```

Review the handoff and paste its generated resume prompt into a compatible new conversation. The successor retrieves project records, checks the ref, reports current state and gaps before consequential work. Review recovery and authorize the next task. Routine resume does not require rereading evergreen methodology. If access is missing or state conflicts, resolve that before proceeding.

## What you are maintaining

The project is the unit of continuity. The chat is a working surface. Preserve relevant artifacts, decisions and developmental records, not every conversational turn. Git is one implementation of shared project state; other shared surfaces may serve similar responsibilities. This guide is not a guarantee of assistant reliability or access.

## See the workflow in practice

- [Route Shade Guide](examples/acceptance-demonstration/WALKTHROUGH.md)
- [Community Garden Coordinator's Guide](examples/cross-provider-demonstration/WALKTHROUGH.md)
- [Detailed operating prompts](prompts/README.md)

## Coding projects

Start with [the development reference](templates/development-project/README.md): one coding agent across sessions, optional separate planning and coding environments, or advanced governed roles. Use the same initialization, checkpoint and handoff prompts. Before clearing context, verify retained state and account for uncommitted/local-only work. A checkpoint does not authorize deployment or unrelated changes.

## Reference-guided adoption

Optional tailored initialization prompts: [research and writing](templates/research-project/ADOPT.md), [software development](templates/development-project/ADOPT.md). Use one instead of the general initialization prompt, then follow steps 2–4 unchanged.

## Real-project case studies

- [Research paper development](templates/research-project/CASE_STUDY.md)
- [Coding continuity and website Planner](templates/development-project/CASE_STUDY.md)
