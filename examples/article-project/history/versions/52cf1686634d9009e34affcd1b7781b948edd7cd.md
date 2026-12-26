# Introducing Git Project Memory for Sustained AI Collaboration

*Maintain the project, not the conversation.*

<!-- Author-approved consolidated final editorial, related-work and onboarding revision, with accepted Pass D3 artwork unchanged. Companion development 8fe269036aaffedd65c31883513151d2d719beb8; focused regression, public access and publication verification pending. -->

## Key Points

- **Your project can outlive any individual AI conversation.** A new session can recover the work from project records maintained independently of the chat.
- **How you arrived at a decision matters.** Preserving earlier choices, rejected alternatives and their reasons helps future assistants understand how to continue.
- **Git already provides much of the infrastructure.** Version history and a small collection of project records can support long-running collaboration.
- **Assistants can help maintain project memory.** Once conventions are established, checkpointing progress and preparing handoffs can become part of ordinary work.
- **You retain direction over the project.** Conversations, assistants and providers can change while your decisions, direction and responsibilities persist.

## 1. I Stopped Keeping the Chat Alive

The most useful change I made to working with AI wasn't switching models. It was realizing I didn't have to keep the same conversation alive to keep a project going.

If you have worked with an AI assistant on a research paper, a website or another substantial project, you may recognize the problem. A single conversation accumulates decisions, constraints, revisions and unresolved questions. Staying in it can mean contending with context limits, slower interactions or drift. Starting a new one can mean reconstructing the context needed to continue. Either can interrupt the work itself.

> **Key idea.** {#context-capacity-and-project-continuity} Context capacity and project continuity are different problems.

Project workspaces such as [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) and [Claude Projects](https://support.claude.com/en/articles/9517075-what-are-projects), project instruction files such as [CLAUDE.md](https://support.claude.com/en/articles/14553240-give-claude-context-claude-md-and-better-prompts), and handoff documents already help externalize context. My question was whether I could maintain the project independently of the conversation.

By mid-2026 I was generating Markdown files to carry context between sessions. But I still had to track and transfer them. Why not keep those records in GitHub and have an assistant with appropriate access update them alongside the work?

That changed how I organized my research papers and website. Rather than preserving a conversation, I maintained a project: the current work, the decisions that shaped it and the questions still open. A new session could retrieve those records without my having to reconstruct the preceding conversation.

> **Key idea.** {#project-unit-of-continuity} The project is the unit of continuity; the conversation is a working surface.

<!-- PVP-F00 -->

![Two panels compare conversation-centered continuity, where three sessions transfer or reconstruct context in sequence, with project-centered continuity, where each session retrieves relevant state and preserves aligned work through a common persistent project containing current work and selected developmental records.](../figures/assets/the-project-outlives-the-chat-v2.png)

*Figure 1. Two ways of organizing continuity across AI sessions. Conversation-centered work depends on transferring or recovering relevant conversational context. Project-centered work maintains current artifacts and selected developmental records in a persistent, addressable project. Sessions retrieve relevant state and preserve aligned work.*

I still check what an assistant understands. But sustained work can continue across conversations: a research paper with an evolving argument, a website with code and tickets, or a personal project with goals and milestones. A one-off chat rarely needs this structure.

Starting or continuing such a project? [Try the guided start in Section 7](#71-start-with-one-prompt). You don't need a repository to try the first handoff.

What, then, needs to live in the project itself?

## 2. What the Project Needs to Remember

A conversation is where I work with an assistant. A project is what we're working on: for example, a draft article, a choice about its argument, the reason for that choice and an unresolved editorial question.

> **Definition.** {#shared-project-state} **Shared Project State (SPS).** A maintained, addressable representation of the current work, relevant developmental records and governing decisions, accessible to authorized participants across sessions.

An addressable record can be retrieved through a project reference and relevant version. For a small task it might be a description, a decision in a comment and a next step; for a research paper, several documents and their revisions.

The mechanism I rely on is **continuity by reference**. Instead of recounting everything, I tell a new assistant where the work is and what I want to do. It retrieves the relevant records, establishes what is current and proposes or performs the next authorized step. Another provider may participate if it has compatible tools and access.

Current state includes the work, objectives, governing decisions and next steps. Developmental records preserve selected reasons, alternatives and changes of direction. These are complementary responsibilities, not necessarily separate files.

> **Key idea.** {#current-state-and-developmental-records} Project memory preserves where the work stands and relevant records of how it arrived there.

Two drafts could contain the same paragraph, yet the records surrounding them could differ substantially. In one project, an alternative framing might already have been considered and rejected for a documented reason. In another, the same alternative might never have been examined. The paragraph alone does not reveal that difference. A successor with access to the relevant decision record can examine the earlier rationale rather than unknowingly repeat the same exploration. Identical artifacts can therefore warrant different continuations.

Preserving the reasons for choices has roots in [design rationale research](https://doi.org/10.1080/07370024.1991.9667168) and [Architecture Decision Records](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions). I use the broader concept of Construction History in my manuscript *The Cybernetics of Mathematical Discovery*:

> **Definition.** {#construction-history} **Construction History (CH).** The sequence of choices, representations, constraints, adaptations, and prior states through which a system or traversal acquired its current form.

The records I maintain preserve only selected parts of that history, not the history in its entirety.

<!-- PVP-F04 -->

![Two identical documents are shown above contrasting containers. One contains unanswered questions about the document's development; the other contains retained decisions, rejected alternatives, revisions and reasons.](../figures/assets/same-artifact-different-records-v1.png)

*Figure 2. Identical working artifacts can be accompanied by different records of their development. Retaining selected decisions, rejected alternatives, revisions and reasons makes additional aspects of the project's development recoverable.*

> **Key idea.** {#artifact-and-developmental-knowledge} A snapshot of an artifact and a snapshot accompanied by records of its Construction History answer different kinds of questions.

[Git](https://git-scm.com/book/en/v2/Getting-Started-What-is-Git) provides identifiable committed versions of the work and accompanying records, plus earlier versions and differences between them. A shared GitHub repository, branch and commit reference can help an authorized successor locate the relevant state.

A version history may tell me what changed; a decision record may explain why. Git cannot preserve reasons or rejected alternatives I never recorded.

In practice, the retained history changes the kinds of questions I can ask. The comparison below assumes the current artifact does not itself contain a developmental record.

| Question | Current artifact alone | Git history + maintained project records |
|---|---|---|
| What does the work look like now? | Current version | Current version |
| What did it look like before? | Generally unavailable | Earlier committed versions |
| What changed? | Not directly observable | Differences between versions |
| When was a change introduced? | Generally unavailable | Commit history |
| Why was this direction chosen? | May be inferred | Recorded rationale |
| What alternatives were considered? | May be invisible | Retained proposals and decisions |
| Has this decision been superseded? | May be unclear | Decision lineage and governing status |
| What remains unresolved? | May be unclear | Recorded questions and next steps |

These answers depend on the records actually preserved; other systems can retain developmental knowledge too.

A provider's project workspace can itself be a working surface through which an authorized assistant accesses the independently maintained, versioned project record. The distinction is not whether an assistant has memory, but where continuity resides and what knowledge is preserved.

<!-- Related-work and current provider-practice audit: editorial/v0.1_Related_Work_and_Claim_Audit.md. Recheck links and current behavior near publication. -->

## 3. Building and Maintaining Git Project Memory

> **Definition.** {#git-project-memory} **Git Project Memory (GPM).** A Git-backed methodology for maintaining and recovering shared project state, including current artifacts, consequential decisions and selected developmental records.

Closely related approaches already exist: [Cline's Memory Bank](https://docs.cline.bot/best-practices/memory-bank) maintains Markdown project records, [Anthropic's long-running agent harness](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents) uses progress files and Git across fresh coding sessions, and [Beads](https://github.com/gastownhall/beads) provides versioned work records and coordination for agents, including [the rationale behind changes](https://yegge.ai/essays/gas-town-from-clown-show-to-v10/). These approaches can complement one another.

GPM is not a new memory engine. It is the workflow I use to preserve the project’s artifacts, selected developmental records and governing decisions in a form authorized assistants can recover. Git provides much of the infrastructure.

### 3.1 Establishing the project architecture

For a small Git-backed project, the record may fit in a single Markdown file. Link to or include the actual working artifact, rather than treating a note about the work as the work itself.

```markdown
# My Project

## Objective and current work
## Decisions and reasons
## Rejected alternatives and reasons
## Open questions
## Next agreed step
```

You can also keep a record like this outside Git to try continuity by reference. Git becomes useful when you want identifiable versions and shared access to the project history.

For a larger project, retain existing assets and add only the missing records.

| Project component | Responsibility | Question it answers |
|---|---|---|
| Working artifacts | Preserve the work itself | What have we produced? |
| STATE.md | Maintain current project state | Where do we stand? |
| IWL.md | Record consequential decisions and rationale | What did we decide and why? |
| Checkpoints | Preserve meaningful milestones | How did the project develop? |
| Git history | Preserve committed versions | What changed and when? |
| HANDOFF.md (optional) | Maintain recovery guidance | How does another session resume? |

One way to separate these responsibilities as a project grows is:

```text
project/
|-- STATE.md
|-- IWL.md
|-- checkpoints/
|-- working assets
`-- HANDOFF.md  (optional)
```

An Intellectual Work Ledger (IWL), or equivalent record, distinguishes consequential decisions and reasons from proposals and superseded positions. Git already supplies version history. Add specialized records where the work merits them; STATE need not become a transcript.

> **Key idea.** {#proportional-memory-responsibilities} Standardize the memory responsibilities, not the complexity of the project.

### 3.2 The everyday workflow

Once a project is established, I work with an assistant much as I normally would. Two requests have become particularly useful.

```text
Let's checkpoint.
```

```text
Prepare a handoff and give me the prompt for a new chat.
```

The underlying records can become quite sophisticated. My everyday interaction with them remains simple.

<!-- PVP-F01 -->

![A persistent project container holds current state, working assets, decision records and checkpoints. A downward Resume arrow connects it to a temporary working session, where work and human alignment occur. An upward Checkpoint arrow returns meaningful progress to the project.](../figures/assets/continuity-cycle-v1.png)

*Figure 3. Git Project Memory operates through a recurring cycle of resuming from relevant project records, performing work within a temporary session and checkpointing meaningful, aligned progress. The four record categories represent responsibilities, not a required file structure.*

The recurring Resume, Work and Checkpoint cycle describes everyday collaboration. Four operations describe how I establish and maintain the project, with an assistant that has appropriate access and permission.

**1. Establish Project State.** The assistant inspects any existing work and proposes the smallest useful structure and recovery conventions. I review and authorize the setup.

**2. Update Project State.** At a meaningful milestone, I ask for a checkpoint. The assistant reconciles the assets, consequential decisions, open questions and next actions. I review what was preserved and check the saved version.

**3. Handoff Project State.** When changing sessions, I ask for a handoff identifying the project, relevant branch or version and recovery instructions. Before leaving, I preserve the actual working artifacts and any uncommitted or local-only work. A handoff or checkpoint is not blanket authorization to push, merge or deploy.

**4. Resume Project State.** I give the generated prompt to a compatible new session. The successor retrieves the relevant project records, checks the reference, reports gaps and waits for the next authorized task. Routine resume uses the project's own records, not the entire GPM methodology again.

Work can continue through several checkpoints in one session; a handoff is needed when changing working surfaces, not after every checkpoint.

### 3.3 Maintenance and benefits

> **Counterpoint.** {#memory-maintenance-tax} An external memory system can preserve valuable information while still being impractical to use. If maintaining the memory becomes a separate and burdensome activity, its costs can outweigh its benefits.

I think of this as a maintenance tax. Initial setup requires some Git familiarity, compatible assistant access and agreed conventions. After that, in my own use, maintaining the records feels more like part of doing the work than running a separate project. The assistant reconciles artifacts, decisions and state at meaningful milestones while context is available. My responsibility is to review whether the saved records accurately represent the work.

> **Key idea.** {#integrated-memory-maintenance} Maintaining project memory becomes part of maintaining the project itself.

A paper might need an evidence register; software might need sprint plans. Add records for a purpose, not by default. Consider an illustrative manuscript checkpoint:

| Progress during a session | What the checkpoint preserves | Memory dimension |
|---|---|---|
| Manuscript revised | Updated manuscript | Current state |
| New direction approved | Decision and rationale | Both |
| Earlier approach replaced | Supersession record | Both |
| Editorial question remains open | Unresolved question | Current state |
| Meaningful milestone reached | Checkpoint summary | Records of Construction History |
| Next action agreed | Recovery-ready next step | Current state |

This workflow illustrates the records that develop alongside the work; it is not measured time savings or a recovery guarantee.

You don't need to design this structure yourself. An assistant can help you [start with one prompt](#71-start-with-one-prompt) and introduce additional records when they become useful. The companion includes optional research and development references.

To see what the workflow looks like in practice, consider a small project that develops across three separate conversations.

## 4. Continuity of Intellectual Work

Suppose I told a new assistant I was working on a guide to shade along walking routes. Would it know how to organize the guide, what I had rejected and why, or what remained open?

### 4.1 The Route Shade Guide

I set up a small project across three separate ChatGPT conversations so I could check the answers. All the examples were hypothetical.

#### Conversation 1 — Establishing the project

I approved a minimal repository structure and started working on the outline. One choice mattered to everything that followed. A walk might be shaded for most of its length and still have a short stretch with no shade at all. I wanted that stretch to be visible in the guide.

We agreed on a title and description approach, rejected a numeric score, and left seasonal variation unresolved. At the first checkpoint, the repository held an outline, eight decision records and that open question. I asked for a handoff.

#### Conversation 2 — Recovering and extending the project

I opened a new chat with the following instructions. This is the historical reference to my private demonstration repository, not a starter prompt for your own project.

**Resume prompt (historical excerpt)**

```text
Resume the project using Git Project Memory (GPM).

Repository: PRIVATE-TEST-LAB

Branch: main

Last verified commit: EXT-REF-015
```

The rest of the prompt specified recovery, verification and when to stop—not the answers. I asked the assistant to identify supporting records and checked its account against the first checkpoint.

| Project knowledge | What the assistant recovered | Status |
|---|---|---|
| Current title | *Route Shade Guide* | Current |
| Earlier title | *Shade Score* | Superseded |
| Organization | Describe each route segment individually | Accepted |
| Reason for that choice | A whole-route average could hide a short exposed stretch | Recorded rationale |
| Description | Use qualitative descriptions of shade and exposure | Accepted |
| Numeric safety score | We had no data to validate a score | Rejected |
| Seasonal variation | How should the guide describe changes across seasons? | Unresolved |

I authorized a hypothetical comparison of three segments in summer and winter. A short connecting path remained exposed in both, illustrating the segment-first decision. This ninth decision addressed seasonal variation for the outline; wording and placement still needed review. I checkpointed and handed off.

#### Conversation 3 — Recovering the accumulated work

Using the updated reference, the third assistant recovered all nine decision records. It could tell me both why we had ruled out a numeric score in the first conversation and how we had addressed seasonal variation in the second. It identified the pending review and stopped without making changes.

By the third chat, the second conversation’s seasonal example was as much a part of the project as the first conversation’s decisions.

<!-- PVP-F05 -->

![Three conversations connect through one persistent project, not directly to one another. The first establishes eight decision records, the second recovers and extends them to nine, and the third recovers the same checkpoint without an authorized new contribution. Human direction continues across all three.](../figures/assets/continuity-across-sessions-v2.png)

*Figure 4. In the Route Shade Guide demonstration, a second conversation recovered eight existing decision records and extended the project with a hypothetical seasonal example. A third conversation recovered the same checkpoint and its nine-record decision lineage without an authorized new contribution.*

> **Evidence.** {#route-shade-recovery} The retained project records corroborated recovery of the accepted direction, rejected alternatives and subsequent seasonal decision. The exercise did not establish isolation from other memory sources or universal recovery reliability.

[Follow the three conversations and inspect the retained project records](https://github.com/amulbham/git-project-memory/blob/development/examples/acceptance-demonstration/WALKTHROUGH.md) in the companion walkthrough, which includes the historical inputs and evidence limitations.

### 4.2 The Construction History of This Article

The guide was a deliberately structured exercise. For a retrospective example, consider the article you’re reading.

I began it in October under the title *Principal vs. Proxy*. I wanted to explore whose identity an assistant acts under and what it has permission to do. As the draft developed, another question took on more weight. How could I keep the work going when I left a conversation?

A November checkpoint preserved both concerns. In December I reorganized the article around project continuity as *The Project Outlives the Chat*. The original question didn't disappear: Section 6 considers the difference between an assistant acting under my credentials and one acting under its own identity. What changed was its role in the argument.

There was also a change in how I wanted to develop the prose. At one point, the project records authorized drafting only the opening and first section. Later, I approved developing a complete working draft before refining individual sections. The current state and handoff explicitly superseded the earlier restriction, which remained visible in historical records.

The manuscript tells you my argument today. The decision log and checkpoints explain how it changed and which drafting instructions govern. They preserve only selected parts of the original conversations.

> **Implication.** {#recoverable-decision-lineage} A new conversation can inherit the work, contribute to it and leave that contribution available to subsequent conversations.

For me, that means I can leave a conversation behind without leaving behind the progress I made in it.

## 5. Collaboration Across Assistants

If a project can continue across conversations with the same provider, can it also continue across providers?

### 5.1 The Community Garden Coordinator's Guide

#### ChatGPT — Establishing the project

I began in ChatGPT with the hypothetical *Community Garden Coordinator's Guide*. I rejected scenarios as the main structure: a planting-day story might cover who brings the tools but omit who stores them. I approved a six-section outline organized by function. At the checkpoint we had twelve decision records and two open questions: how to assign shared maintenance, and what would count as completing the guide.

#### Claude — Recovering and contributing

I gave Claude the handoff. It recovered the approved direction, alternatives and both open questions. It compressed some decisions, including title history, but its account had no material contradiction with the records. I asked whether responsibilities should rotate or remain with one person. Claude proposed leaving the choice to the coordinator for each task. I approved that discretion and authorized a hypothetical example: members rotate watering monthly; one member handles tool storage for the growing season.

#### Grok — Recovering the accumulated work

I gave Grok the next handoff. It recovered the maintenance decision and recognized that the guide's completion criteria were still unresolved.

| Project record | ChatGPT | Claude | Grok |
|---|---|---|---|
| Six-section outline organized by function | Approved | Recovered | Recovered |
| Scenarios as the primary structure | Rejected | Recovered as rejected | Recovered as rejected |
| Maintenance assignments | Open | Coordinator discretion approved | Recovered |
| Completion criteria | Open | Left open | Recovered as open |
| Decision records | 12 | 13 | 13 |
| Open questions | 2 | 1 | 1 |

<!-- PVP-F06 -->

![ChatGPT establishes a persistent project with twelve decision records and two open questions; Claude recovers and extends it to thirteen decisions and one open question; Grok recovers the same checkpoint. Human direction remains continuous across all three assistants.](../figures/assets/continuity-across-providers-v1.png)

*Figure 5. In the Community Garden Coordinator's Guide demonstration, ChatGPT established twelve decision records, Claude recovered and extended the project with an approved thirteenth decision, and Grok recovered the resulting project state without an authorized new contribution. One of two unresolved questions was addressed.*

The repository corroborated the substance of Grok’s account. Grok listed the four files that changed but missed that the checkpoint claimed five. It also missed a formatting flaw in the decision log. Recovering the direction of a project and verifying every detail of its records are different tasks.

> **Evidence.** {#cross-provider-participation} Two providers contributed to the project and three participated. This was a bounded demonstration of continuity through a common reference, not a comparison of model reliability or proof of isolated memory. The full traces and some original instructions were unavailable. I couldn’t independently verify how Grok accessed the records.

[Follow the cross-provider handoffs and inspect the evidence](https://github.com/amulbham/git-project-memory/blob/development/examples/cross-provider-demonstration/WALKTHROUGH.md) in the companion walkthrough.

### 5.2 From one coding session to shared development

Even with one coding assistant, yesterday’s conversation may contain the reasoning behind today’s implementation.

Suppose you use Claude Code to add search to a website. During planning you decide that only published articles should appear in search results. Here’s how that decision could travel through three sessions.

| Session | Work | What the next session can inspect |
|---|---|---|
| Planning | Agree on which articles belong in search results. | An approved ticket that excludes unpublished drafts and explains why. |
| Implementation | Filter the search index by publication status. | The code change and a pending test for draft visibility. |
| Review | Search for a phrase unique to a draft, then publish it in a test environment and search again. | Results from both searches, any defects and the ticket’s acceptance status. |

The same decision starts as a requirement, shapes the code and gives the reviewer a concrete test.

Three requests can connect planning and implementation:

**After planning**

> Let’s checkpoint the approved implementation plan, constraints and outstanding tickets.

**Before changing sessions**

> Prepare a handoff for the next coding session.

**In the new session**

> Recover the project, identify the next approved ticket and summarize its implementation constraints before making changes.

Before clearing context, verify that the next session can reach the saved version. Account for uncommitted changes and anything stored only on your machine.

<!-- PVP-F07 -->

![An illustrative workflow shows three Claude Code sessions planning, implementing and continuing development. Each retrieves and preserves relevant work through a persistent development project containing plans, tickets, source code, technical decisions, current state and handoff records, under continuous human direction.](../figures/assets/one-agent-multiple-sessions-v2.png)

*Figure 6. Illustrative workflow: planning and implementation can continue across successive sessions of a single coding assistant. Maintaining sprint plans, tickets, source code, technical decisions and recovery records within a shared project allows new sessions to resume relevant work without depending on the previous conversation.*

For separate planning and implementation environments, make the approved ticket accessible to both assistants and reconcile it with the current code before changes.

### 5.3 When the assistant responsible for the work changes

On my website, I separated planning, review and execution while retaining product authority. On November 18, 2026, I accepted Codex as primary Planner. By November 23, the project’s current state named ChatGPT as primary Planner; Claude Code remained Executor. The state preserved the Codex assignment as history. The sprint record tracked shipped, deferred and pending work; tickets scoped authorization.

The search example illustrates a possible workflow. The website [case study](https://github.com/amulbham/git-project-memory/blob/development/templates/development-project/CASE_STUDY.md) draws on selected records from an actual project. Those records document the change in assignment. The later recovery transcript was unavailable, so I can’t reconstruct exactly how ChatGPT took up the role.

What surprised me was how little my routine changed. A short writing project might need one document. A research paper benefits from preserving how its argument developed. My website also needs tickets and assigned responsibilities. Across all three, I still reach a milestone and say, “Let’s checkpoint.”

> **Key idea.** {#continuity-as-projects-grow} As a project grows more complex, the basic steps for continuing it can stay much the same.

The README still named the previous Planner. A returning assistant relying on it alone could send the next ticket to the wrong Planner. The current state governed the assignment; earlier records explained the change.

> **Implication.** {#persistent-governing-responsibilities} Assistants can change while the work and its governing responsibilities persist.

## 6. Verification and Authority

The garden checkpoint gave me a claim to verify. The website gave me two records to reconcile. In both cases, I still needed to decide what the assistant could do next.

Before an assistant continues the work, I want answers to three questions. What can we verify? Which decisions govern the work now? What have I authorized the assistant to do?

In my research repository, the latest draft of a paper often lives on a working branch. An assistant reading the main branch could give me an accurate account of an earlier draft. That’s why my handoff identifies the branch and last verified commit. Even there, a checkpoint may describe a decision I’ve since replaced.

| Distinction | What to check | Example |
|---|---|---|
| Recorded ≠ verified | Compare the claim with the evidence. | The checkpoint reported five changed files. The commit showed four. |
| Available ≠ governing | Check which record takes precedence. | The website’s current state superseded the Planner assignment in the README. |
| Accepted ≠ authorized | Check which action the approval covers. | Accepting a change on staging leaves production release subject to approval. |
| Committed ≠ deployed | Look for release evidence. | A Git commit shows a change to the website’s source. What’s live still needs checking. |
| Capable ≠ authorized | Compare account permissions with the task. | A reviewer may have write access but a read-only assignment. |

A project can preserve a mistaken assumption as faithfully as a useful insight. That’s one reason I want to keep the reasoning behind decisions. In the Route Shade Guide, I rejected a numerical safety score because we lacked validation data. Suppose suitable data became available. A record that said only “score rejected” might lead the next assistant to drop the subject. The recorded rationale tells us exactly what to reconsider.

Switching providers alone doesn't make a review independent; a second assistant can inherit the same assumption.

Borrowing another project's ticket structure isn't authorization to import its actual tickets.

An assistant using my account might be able to edit, merge or publish when I asked only for comments. Giving it a separate identity may change permissions and attribution, but doesn't remove the need to specify scope.

> **Key idea.** {#capability-and-delegated-authority} An assistant’s technical capabilities can exceed the authority delegated to it.

One [website metadata ticket](https://github.com/amulbham/git-project-memory/blob/development/templates/development-project/CASE_STUDY.md) illustrates how specific that delegation can be. I authorized a read-only audit and reserved approval of the exact wording. The completion record distinguished changes inspected in Git from checks the Executor reported running on the hosted site. Accepting the change on the staging site still left the production release for me to authorize. This account draws on the ticket records. The case study did not retrieve the original approvals or full execution history.

I match the checks to the consequences of an error. For most writing projects, this means checking that the assistant found the right draft, understood the current decisions and knows what I want it to do next. Before publishing, I want to see the exact version going out and confirm who can release it.

> **Counterpoint.** {#continuity-not-truth-or-authority} Continuity preserves the ability to inspect and develop work; it does not confer truth or authority.

These checks help me retain responsibility for the project as the assistants working with me change.

## 7. Try It Yourself

The simplest way to explore this approach is to take one piece of ongoing, non-sensitive work and see whether it can survive a change of conversation. Choose something you already have a reason to continue. A draft article, a research outline or a small website feature will do.

### 7.1 Start with one prompt

Paste this into the chat with your work, or start fresh if it spans several chats or already has its own records. Add a sentence about your project below the prompt and share the latest available notes or drafts. You can begin without Git, even if your assistant cannot open the guide.

```text
Help me start, resume or hand off my project.

Open this guide and walk me through one step at a time:
https://raw.githubusercontent.com/amulbham/git-project-memory/development/START.md
If that fails, try:
https://github.com/amulbham/git-project-memory/blob/development/START.md

If neither opens, say so and continue below. Ask one necessary question at a time. Get my approval before saving or changing records or working files.

Read existing project records first. Check what is current; preserve decisions and approval limits; flag gaps. For Git, check the branch, commit and uncommitted work.

If no useful record exists, draft a note: goal, current work, decisions and reasons, rejected choices, open questions and next agreed step. Remove answered questions from the open list, record consequential resolutions and mark unknowns.

If resuming, report the current state and next permitted step without duplicating records. If setting up, propose where to save the record. When switching, draft a new-chat prompt; help save and reopen the record and any existing work. Finalize the prompt with a reachable version (a dated document or Git commit) or exact attach/paste instructions. Ask the next chat to cite records, flag gaps and wait before changing anything. Help me check recovery.
```

You don't need to set up new records or prepare a handoff just to resume. Recover existing authoritative records and confirm the next permitted action. Review any proposed setup before authorizing changes.

**Without Git:** save a reviewed document, for example `PROJECT-2026-12-22.md` or a named document version. Share an authorized, reachable link; otherwise attach or paste the reviewed copy. This demonstrates shared project state and continuity by reference; the Git-backed path adds committed versions and history.

**You're ready to switch when:**

- The governing record and any existing working assets are saved, reopened and accessible to the next conversation. Reuse existing records when they are already current.
- The finalized new-chat prompt is saved somewhere you can find it and points to that exact version or tells you what to attach or paste.

A local Git commit is not on GitHub unless pushed. If you're only resuming, the readiness checklist is not a new setup requirement.

### 7.2 Try one change of conversation

I didn't fully trust this approach until I had recovered the same project across several fresh conversations. Try it with your own work. The first successful recovery is a useful milestone, whether or not you have adopted Git.

1. Make one decision affecting the work and record why.
2. Reject an alternative for a reason and leave one question open.
3. Ask for a checkpoint and a handoff. Reopen the saved record and any working artifact.
4. Open a fresh conversation using the finalized prompt and the saved reference or attachment. Leave the substantive answers out of the prompt.

[Check the recovery yourself](https://github.com/amulbham/git-project-memory/blob/development/FIRST_HANDOFF.md): the right version, accepted and rejected choices and their reasons, remaining questions, and next authorized action. Check the cited records and resolve gaps before relying on recovery.

Repeat at your next milestone. A successful recovery demonstrates practical continuity—not recall of every chat detail or proof that the record was the assistant's only source of context.

### 7.3 Choose how far you want to take it

If you want more guidance, the companion provides optional paths. You don't need to read them before trying the prompt.

| I want to… | Start here |
|---|---|
| Create my first repository or check assistant access | [GitHub basics](https://github.com/amulbham/git-project-memory/blob/development/GITHUB_BASICS.md) |
| Start a new project | Use the starter prompt; begin with one note and add working assets as they develop. |
| Try this without Git | Save a document using the note above; optional [document or Asana guide](https://github.com/amulbham/git-project-memory/blob/development/WITHOUT_GIT.md). |
| Take over from someone else | Link their authorized record; if inaccessible, use a labeled dated copy. Preserve approval limits; newer governing records take precedence. |
| Continue a paper | [Research and writing](https://github.com/amulbham/git-project-memory/blob/development/templates/research-project/ADOPT.md) |
| Plan and implement a feature | [Software development](https://github.com/amulbham/git-project-memory/blob/development/templates/development-project/ADOPT.md) |
| Follow a project across three chats | [Route Shade Guide](https://github.com/amulbham/git-project-memory/blob/development/examples/acceptance-demonstration/WALKTHROUGH.md) |
| Explore the full methodology | [Git Project Memory](https://github.com/amulbham/git-project-memory/blob/development/START_HERE.md) |

Git tracks file versions; GitHub is one place to host them. With read-only access, ask for proposed edits; with authorized write access, ask the assistant to save them. Share only permitted work.

I've used the same principle in Asana: current work and open questions in a task, decision rationale in dated comments.

When I first began working extensively with AI, leaving a productive conversation often meant reconstructing much of what had made it productive. These days, when I reach a point where I want to preserve the work, I can often say, “Let’s checkpoint.”

I still have to decide what matters, review what has been preserved and determine where the project should go next. Those responsibilities have stayed with me. The conversations through which I exercise them can change.

Instead of organizing my work around an AI assistant, I can organize my AI assistants around the work.

<!-- Publication gate: replace all development refs, including both starter URLs, with the approved stable release reference; retest guide links, public reader access, scoped remote GitHub save/readback and actual generated-prompt recovery. Review underlying evidence before empirical onboarding claims. R10 source/terminology and provider-practice checks are recorded in the related-work audit; recheck evidence qualifications, links and current product behavior before release. Refresh desktop/mobile/print render; no publication approval or new empirical claims. -->
