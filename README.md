# Git Project Memory (GPM)

Maintain the project, not the conversation. GPM is a Git-backed architecture and operating methodology for constructing and maintaining Shared Project State across AI sessions.

**v0.1.0 release candidate — not yet released.** This is a practical research reference, with observational demonstrations and incomplete formal validation. See [release readiness](RELEASE.md).

## Try it

Paste this into the chat with your work, or use a fresh chat if it spans several conversations or already has its own records. Add a sentence about your project below the prompt and share any permitted notes or drafts. You can begin without Git. If your assistant cannot retrieve the guide text, the prompt still works as a starting point.

```text
Help me start, resume or hand off my project.

Open this guide and walk me through one step at a time:
https://raw.githubusercontent.com/amulbham/git-project-memory/development/START.md
If you were given a specific GPM reference tag or commit, use that same ref in both URLs. If the first route fails or returns only a summary, try:
https://github.com/amulbham/git-project-memory/blob/development/START.md

If neither provides the guide text, say so and continue below. Ask one necessary question at a time. Get my approval before saving or changing records or working files, including handoff exports.

Read existing project records first. Check what is current; preserve decisions and approval limits; flag gaps. For Git, check the branch, commit and uncommitted work.

If no useful record exists, draft a note: goal, current work, decisions and reasons, rejected choices, open questions and next agreed step. Remove answered questions from the open list, record consequential resolutions and mark unknowns.

If resuming, report the current state and next permitted step without duplicating records. If setting up, propose where to save the record. When switching, draft a new-chat prompt. If the next chat cannot reach the work, propose what to export and where. Reconcile any answers received during approval before saving within the approved scope; reopen the record and any existing work. Finalize the prompt with a reachable version (a dated document or Git commit) or exact attach/paste instructions. Ask the next chat to cite records, flag gaps and wait before changing anything. Help me check recovery.
```

The [guided start](START.md) adapts to the tools you have. If the assistant can’t open the guide, it can still draft a note for you to save. Already have a handoff? Use it directly in a fresh chat. Resuming existing work requires no duplicate note or new setup. When switching, reopen the saved record and any existing work, and keep the finalized prompt with a reachable link, dated copy or exact version. [Check your first recovery](FIRST_HANDOFF.md) ([development plain text](https://raw.githubusercontent.com/amulbham/git-project-memory/development/FIRST_HANDOFF.md); if reading a pinned copy, substitute that ref before fetching).

## Explore on your own

If a GitHub page won't load, use the plain-text link or replace `https://github.com/amulbham/git-project-memory/blob/REF/` with `https://raw.githubusercontent.com/amulbham/git-project-memory/REF/`, keeping the same branch, tag or full commit and file path. The clickable development plain-text links below track the moving development branch. When recovering a specific tag or commit, do not follow those moving links as-is; substitute that exact ref before fetching. Relative links on GitHub already retain the page's ref.

- [Written setup guide](GETTING_STARTED.md) · [GitHub basics](GITHUB_BASICS.md) · [Without Git](WITHOUT_GIT.md) · [Test a handoff](FIRST_HANDOFF.md)

- [Understand the methodology](START_HERE.md)
- **Explore a real research project:** [Examine the project records and retained Construction History of the article introducing GPM](examples/article-project/README.md) ([development plain text](https://raw.githubusercontent.com/amulbham/git-project-memory/development/examples/article-project/README.md); substitute the exact ref for a pinned copy). You can ask questions without starting a project.
- [See it working: Route Shade Guide](examples/acceptance-demonstration/WALKTHROUGH.md) and [Community Garden Guide](examples/cross-provider-demonstration/WALKTHROUGH.md)
- Explore [research and writing](templates/research-project/README.md) or [software development](templates/development-project/README.md) references, each with a case study and adoption prompt.

Previously developed as Shared Project Memory (SPM); historical Git-backed references retain their meaning. Observed demonstrations are not universal reliability guarantees.
