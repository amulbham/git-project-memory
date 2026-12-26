# v2out — Give Your AI Agent Its Own Desk, Not Your Keys

> **Working concept:** *Principal vs. Proxy: Separate Identities, Bounded Autonomy, Shared State, and Continuity*  
> **Version:** v2 outline / concept checkpoint  
> **Date:** 2026-10-08  
> **Supersedes:** `v1out_Principal_vs_Proxy.md` (2026-10-07)  
> **Stage:** Concept development; not a finished draft  
> **Type:** Technical commentary / applied architecture / builder field report  
> **Draft target:** Approximately 2,500–3,500 words  
> **Status:** `OUTLINED / PARKED — EVIDENCE NEXT`  
> **Scope decision:** Keep coding-agent orchestration a compact supporting example here; develop its technical depth in a **separate companion checkpoint** (not part of v2).

## 0. Executive concept

**Core thesis**

Giving an AI agent its own operational identity allows authority to be constrained independently from the human's accounts. Within those limits, the agent can manage its own work and collaborate with other agents through shared resources rather than borrowing a person's credentials. The shared workspace has a further function: it carries durable, addressable task state. An agent can combine its persistent operating foundation with task-specific records retrieved on demand, act in a temporary context window, and commit the next useful state back to the workspace. This may support continuity across sessions and even different models or runtimes without pretending that context limits or model differences disappear.

**Two original principal insights (retained from v1)**

1. **Bounded authority can enable greater practical autonomy.** Narrow the resources an agent can affect while allowing greater initiative inside that scope. Shift from approving every intermediate action to defining permissions, recoverability, and handoff thresholds.
2. **Shared workspaces can enable multi-agent coordination.** Independently running agents can exchange tasks, artifacts, and operational context through familiar collaboration software without acquiring the human's credentials or directly sharing runtime memory.

**New in v2: the continuity mechanism and portability hypothesis**

3. **Shared operational state supports continuity by reference.** Agents retrieve a task's current state, history, and artifacts from a durable shared surface instead of trying to preserve the whole project inside a conversation.
4. **Externalized state may make workers more replaceable.** With stable task contracts and sufficient recoverable context, a fresh session, different model, or different orchestrator may be able to resume; increasing levels of substitution require testing.

**Unifying sentence:** Independent identities make authority separable; shared, addressable work state makes collaboration and continuity possible. **Identity separation and continuity are complementary mechanisms, not a necessary causal sequence.**

**Short formulations worth preserving**

- **Constrain the reach, not the initiative.**
- **Give your agent its own desk, not your keys.**
- **Tasks cross the boundary; identity doesn't.**
- **You move from supervising individual actions to governing the boundaries of the workspace.**
- **The workspace remembers even when the conversation ends.** (Operational state, not complete model memory.)
- **The agent doesn't have to remember the project. The project has to remember itself.**
- **Models execute work. Shared state preserves continuity.**
- **Externalize the state, standardize the handoff, and make the model replaceable.** (An aspiration to validate, not a guarantee.)
- **A good checkpoint is not a transcript. It is a sufficiently complete reconstruction point.**
- **Agents can share work without sharing authority.**
- **The boundary can enforce access rules; it cannot guarantee the agent's judgment.**

**Scope and novelty calibration:** Not a claim to have invented principals, least privilege, service accounts, capability security, or blackboard coordination. The contribution is an accessible synthesis and practical builder implementation using ordinary collaboration tools, with honest attention to tradeoffs and limitations.

---

## 1. What the article is—and is not

**Intended form:** A grounded technical commentary and small architectural field report, suitable for the research site and adaptation for Hacker News or Reddit. Lead with recognizable work patterns, real observed behavior, and modest conclusions. Explain theory in service of the examples.

**Not:** A security manifesto, proof that distinct accounts are inherently secure, a general-purpose scalable-agent platform, or a formal demonstration of system performance.

**Reader promise:** By the end, a technically curious reader should understand why they might give one agent a separate account, how to bound it with ordinary sharing permissions, how shared task state lets multiple agents pick up work after context resets, where the model breaks down, and what simple experiment to try. Model replacement and coding orchestration remain brief implications, not the article's main subject.

**Suggested title:** *Give Your AI Agent Its Own Desk, Not Your Keys*

**Alternate title:** *Principal, Not Proxy: Rethinking How AI Agents Work With Us*

**Possible deck:** *Separate identities give agents room to work within bounded authority. Shared workspaces give that work a durable home—so other sessions and agents can pick it up without borrowing your digital identity.*

**Terminology warning:** In access-control security, a *principal* is an identity with associated permissions. In traditional principal–agent relationships, the human delegator is often called the principal. Explain the intended computing meaning early; do not imply that all OAuth-based agents are untraceable impersonators. Scoped delegation can preserve distinct actors and auditability too.

---

## 2. Proposed article outline

### Section 1 — The default: agents operating through your identity

**Function:** Introduce the usual integration pattern and the alternative.

- Popular workflows ask people to connect their personal inbox, Drive, and task manager to an assistant.
- A common risk is that agent actions are coupled to personal resources and require ongoing user supervision.
- Turn the question around: Why does an agent need to borrow your identity to complete work?
- Human coworker analogy: give a colleague a login, a desk, and bounded access—not your master credentials.

**Potential hook A:** “I gave my AI agent its own Gmail account.” Follow with why that mundane choice changed the rest of the workflow.

**Potential hook B:** “The most reassuring thing my agent did was fail to rename a file.” Use the actual 403 episode to introduce enforced boundaries. The anecdote must be fact-checked against logs before publication.

**Candidate closing line of section:** *What changed wasn't the model. It was whose account the model was allowed to act through.*

### Section 2 — Principal vs. proxy: the architectural distinction

**Function:** Specify the mechanism without caricaturing alternative designs.

- **Proxy-style workflow (in this article):** Agent acts using the human's connected account or delegated user authority; the permission structure may be centered on that human identity.
- **Separate-principal workflow:** Agent has a distinct operational identity and receives explicit permissions to agent-owned or shared resources.
- Ownership, access, and responsibility become independently configurable.
- Example permissions: no access to personal Drive; read-only access to selected research references; edit access to designated working folders; broader freedom over an agent-controlled staging area.
- Authentication, authorization, attribution, and ownership are separate concerns.

**Key observation:** Resource sharing can become an intuitive permission mechanism. The user shares precisely what the agent needs rather than handing it a general-purpose view of their workspace.

**Necessary qualification:** Scoped OAuth, service accounts, and delegated actors can also achieve fine-grained access and reliable attribution. Separate logins are a practical design pattern, not the only secure architecture. Each SaaS product defines its own permission semantics.

**Anchor:** *Tasks cross the boundary; identity doesn't.*

### Section 3 — The autonomy inversion: narrow authority, high initiative

**Function:** Establish Insight A as the intellectual center.

- Distinguish **authority** (what an agent is permitted to change) from **initiative** (how independently it chooses work and methods).
- An agent may have narrow reach but considerable freedom to organize its own workspace.
- Case: the agent manages Asana card structure, tags, subtasks, and organization under its own account, while assigning the human only tasks that genuinely require human action and have a due date.
- The human is not asked to approve every intermediate reorganization.
- Supervision moves from repetitive actions toward permission design, checkpoints, exception handling, and consequential handoffs.
- If actions are reversible and isolated, the operator may reasonably tolerate more experimentation.

**Anchor:** *Constrain the reach, not the initiative.*

**Critical condition:** Separate identity is not the safety ceiling by itself. The actual effective boundary also depends on sharing permissions, reachable APIs, recoverability, external effects, and account policies. A separate account with broad shared-folder edit access can still cause substantial harm.

### Section 4 — Collaboration tools become operational infrastructure

**Function:** Show that the approach is practical with readily available software.

- **Gmail:** A distinct channel for inbound requests and output sent as the agent. Messages requiring the human's voice or authority become drafts/approval requests.
- **Drive:** Agent-owned artifact areas (for example, working / artifacts / archive), shared reference folders, and targeted read vs. edit permissions.
- **Asana:** A shared work surface for task state, ownership, comments, status, deadlines, dependencies, and links to finished artifacts.
- **External operational memory:** Persistent boards and file structures allow a new session to inspect ongoing work; that is not equivalent to full episodic memory or automatically preserved reasoning.
- **Task-centered context retrieval (new in v2):** A task ID is a *reference* into the current objective, recent comments, recorded decisions, linked artifacts, and next action. Muse or Grok can receive a brief human command, inspect that same card, and recover enough context to proceed even after a long gap in the conversation.
- **Continuity is layered (new in v2):** Agent-specific operating foundation + shared task state + temporary active context. Do not replace each agent's own harness or memory with a board; let the layers do different jobs.
- **Human handoff:** Assign the person a task, request a decision, or deliver a draft. Do not silently act under the person's identity.

**Anchor:** *The agent doesn't have to remember the project. The project has to remember itself.*

**Boundary condition:** Products do not automatically run agents, wake them when a task changes, ensure freshness, or prevent inconsistent updates. A triggering/execution mechanism and conventions for authoritative state remain necessary. Task history is not automatically an accurate summary of *current* state.

### Section 5 — The larger implication: multi-agent work on shared surfaces

**Function:** Give Insight B equal conceptual importance—not a throwaway paragraph.

**Illustrative Muse/Grok sequence (verify actual evidence before describing as a completed end-to-end test):**

1. Muse produces research or an artifact under its own operational identity or workspace.
2. The artifact is stored in a folder Grok can read, and an Asana task or message records the relevant location and intent.
3. Grok consumes the artifact and updates the plan or creates a next task.
4. A consequential decision is assigned to the human, not executed under the human's credentials.
5. The next agent/session can recover the current task and artifact state from the collaboration surface.

**Why it matters:**

- Agents may run on different foundation models, providers, or runtime architectures.
- They need not share the human's credentials or have direct access to one another's private conversation context.
- A shared work surface can become a modest, interoperable coordination layer: messages, artifacts, assignments, and state transitions.
- Existing tools carry collaboration affordances originally designed for coworkers; this is related to established blackboard/shared-state coordination ideas.
- The approach suggests composability: additional agents may enter a workflow by acquiring bounded access and understanding its conventions, rather than by integrating tightly with every other agent.
- **New v2 implication — portable handoffs:** The same pattern can appear in coding workflows: an orchestrator distributes a scoped task packet; planner, executor, and reviewer exchange Markdown/Git artifacts; a `handoff.md` plus repository instructions can support fresh context windows or replacement workers. Keep this to a short illustrative sidebar; a **separate companion checkpoint** will cover the actual orchestration design, contracts, and tests.
- **Model versus runtime swap:** Replacing a worker model is not the same as replacing the orchestrator. The latter must reconstruct pending steps, decisions, and current authority from durable state, not hidden chat assumptions.

**Two account models to distinguish:**

- **Shared operational account:** Several agents use one explicitly named bot identity. Lower cost and simpler coordination; SaaS-level action attribution and agent-specific revocation are weaker.
- **Separate identities per agent:** More granular permissioning, attribution, and revocation; increased setup, seat cost, and operational management.

**Do not overclaim:** Shared surfaces *enable* coordination; they do not automatically deliver throughput scaling, reliable scheduling, concurrency handling, conflict resolution, or clear provenance. Whether the system scales is an open, testable question.

**Anchor:** *Agents can share work without sharing their identities or private runtime state.*

### Section 6 — Failure boundaries, reversibility, and where the analogy breaks

**Function:** Keep the piece credible and explain the conditions under which autonomy makes sense.

- **Permission-wall anecdote:** A requested attachment rename yielded a 403; the agent fell back to leaving a comment rather than circumventing access. Verify details, timing, and what was actually enforced.
- **Reversibility:** Archive-not-delete can be a helpful workflow convention, but a prompt-level rule is not the same as a provider-enforced denial of deletion rights. Add backups/version history where consequences justify them.
- **Blast radius:** A bot's access may be narrow or broad depending on what is shared; even access to a single sensitive folder can cause exposure.
- **Read-only limitations:** Viewer access often prevents edits but does not prevent downstream copying, summarizing, or disclosing accessible content.
- **Consequential actions:** External sending, publishing, financial transactions, or authoritative decisions may still require human approval or stronger enforcement.
- **Shared-surface hazards:** Stale tasks, conflicting edits, duplicate execution, malicious content/prompt injection, and misleading comments.
- **Continuity hazards (new in v2):** Incomplete handoff summaries, superseded decisions still present in comments, ambiguous source of truth, and agent-specific memory contradicting shared task state. Reading a card does not guarantee recovering sufficient context.
- **Portability hazards (new in v2):** Models differ in capability, tools, and interpretation of specs. A clean task packet can narrow execution choices and improve testability; it does **not** make an LLM deterministic or equivalent to every other worker.
- **Account lifecycle:** Account recovery, ownership transfer, audit logging, access revocation, provider terms, and paid seats.
- **Alternative architectures:** Purpose-built service identities and scoped delegated OAuth may be more appropriate depending on the service.

**Anchor:** *A separate identity limits what an agent can reach, not how good its judgment is.*

### Section 7 — A modest experiment readers can try

**Function:** End with a practical proposal, not speculative futurism.

1. Create a distinct agent identity using an account type permitted by the provider.
2. Give it one limited workspace or folder; grant only the necessary access to human-owned resources.
3. Set one explicit human-handoff condition (for example, review before sending or publishing).
4. Let the agent independently complete a small, reversible workflow.
5. Review the audit trail: what it changed, what it could not reach, what it handed off, and what context a later session can recover.
6. **Fresh-context check (v2):** Start a new agent session, supply the stable foundation and only the task reference/shared records, and compare what it reconstructs with the actual current task state.
7. **Optional extensions:** Introduce a second agent through the shared surface; or substitute one worker model and assess whether the task continues without a manual retelling. Do not imply a passing test establishes universal portability.

**Closing thought:** *Maybe agents don't need more of our credentials. Maybe they need a place to work.*

---

## 3. Conceptual model to develop

Three variables are useful for explaining the autonomy argument:

| Variable | Meaning | Article question |
|---|---|---|
| **Authority** | Permitted resources and operations | What can the agent affect? |
| **Reversibility** | Ability to undo or recover mistakes | How bad can a mistaken action become? |
| **Initiative / autonomy** | Latitude to decide and execute work | How independently can the agent operate? |

**Working hypothesis:** Carefully bounded authority plus acceptable reversibility can make higher initiative practical without proportional increases in human intervention.

This is a design hypothesis rather than a proven quantitative law. It should be tested in real workflows. Do not imply that risk reaches zero, or that every effect has a clean technical ceiling.

**Two-stage architecture:**

1. **Inside a bounded workspace:** Agent interprets goals, plans tasks, reorganizes resources, and produces artifacts with comparatively little supervision.
2. **Across a responsibility boundary:** The system creates an explicit assignment, artifact, decision request, or approval requirement. The receiving human or agent acts through its *own* identity.

**Multi-agent extension:** Multiple bounded workspaces can interact through a shared task/artifact layer. The shared layer provides a coordination *surface*, not necessarily a complete orchestration engine.

### 3.1 — New in v2: layered continuity, not one giant memory

The continuity design combines **three layers with distinct responsibilities**:

| Layer | Typical location | What it contributes | What it does *not* guarantee |
|---|---|---|---|
| **Agent foundation** | Each agent's harness, persistent instructions/memory, `AGENTS.md` or other project conventions | Role, tool usage, stable preferences, repo conventions, operating rules | Current task state or accurate knowledge of another agent's latest changes |
| **Shared operational state** | Asana cards/comments, Drive artifacts, Git commits, scoped Markdown checkpoints | Addressable, inspectable task history, artifacts, decisions, assignments, and handoffs | Complete recall, authoritative freshness, or automatic execution |
| **Active working context** | A model's current context window | Temporary interpretation and execution of a bounded task | Cross-session durability unless material is committed externally |

**Reconstruction cycle:** `reference/command → retrieve applicable foundation + shared task state → load bounded working context → act → validate → commit the next state/handoff`.

**Continuity by reference:** A task ID, repository path, commit, or checkpoint name serves as an address. An agent can find the current relevant state *on demand* rather than carrying all prior conversations. This is a **proposed descriptive label** for the workflow, not a claim of a novel computer-science primitive.

**Muse/Grok example:** After a long period without discussing an Asana task, a human mentions the task. Muse or Grok follows its own operating foundation, opens the card, reads recent comments, current description and linked work, then determines the next permitted action. Their private harnesses need not be identical; the shared state and work conventions need to be interpretable by both. This is author-reported operating practice, not an independently benchmarked recovery result.

**Source-of-truth convention to test:** Treat the task description/status as the *current authoritative summary*, comments as chronological discussion and evidence, links as artifacts, and an explicit handoff as `what changed / current decision / next action / blocker`. Define precedence when these disagree; don't silently assume the latest comment is authoritative.

**Three portability levels (hypotheses, progressively harder):**

1. **Session continuity:** The same agent in a fresh context recovers work from external state.
2. **Model continuity:** A different model can take over the role using the same instructions, accessible tools, and task contract.
3. **Runtime continuity:** A fresh orchestrator can reconstruct pending work and resume correctly without hidden state from the old runtime.

A successful handoff shows recoverability *for that task and configuration*. The context window still matters during execution; different models are not automatically equivalent. This also works without separate logins, so continuity is best presented as **complementary** to the article's identity/security premise rather than as a logically necessary consequence.

### 3.2 — Lightweight cross-domain example: checkpoints and coding

- **Writing:** This concept itself was stored as `v1out_Principal_vs_Proxy.md`. v2 updates the durable reconstruction point without needing the entire original conversation to remain active. A checkpoint is a curated state summary, **not** a transcript.
- **Coding:** Repo instructions (`AGENTS.md` / `CLAUDE.md` where applicable), a scoped `brief.md`, `handoff.md`, Git history, and independent review artifacts can play analogous roles. A planner sets the contract; an executor receives the bounded task; a reviewer compares the result against criteria; the orchestrator decides whether to accept, revise, or escalate.
- **Scope firewall:** These examples support the continuity thesis. File schema, inter-agent signaling, conflict resolution, worktree isolation, and a detailed planner/executor/reviewer architecture belong in the **separate coding-orchestration companion checkpoint**, not this article's main outline.

---

## 4. Existing observations vs. claims still requiring validation

The following are **author-supplied implementation notes**, not independently audited findings. Before publishing, preserve evidence where available.

| Observation or setup reported | What it can illustrate | Evidence to capture |
|---|---|---|
| Agent has its own Gmail identity | Separate communication and account ownership | Account-role summary; approved non-sensitive screenshot |
| Agent has its own Asana seat/access | Distinct actor and autonomous board management | Attribution in task history; seat/permission details |
| Human tasks assigned selectively when actionable and dated | Explicit handoff and reduction of operational noise | Representative task history and rule description |
| Agent-owned Drive with shared folders and archive convention | Controlled artifact flow and durability | Sanitized folder-permission matrix; archive rule enforcement level |
| Rename operation returned 403 and agent left a comment | Real permission boundary and graceful fallback | Error log, comment, and exact permission in force |
| Muse/Grok use or could use shared surfaces | Cross-agent coordination without human login sharing | End-to-end timestamped handoff, where each agent read/wrote, attributed actions |
| Muse/Grok reportedly retrieve Asana cards and recent comments when a task is mentioned after a long gap | Continuity by reference; shared state combined with different agent foundations | Sanitized fresh-session/task-resumption trace, noting missing or stale context |
| Author uses Markdown checkpoints to persist article-development decisions | Curated reconstruction points inside a writing workflow | v1-to-v2 delta, what the later session needed, what had to be supplied again |
| Author uses `handoff.md` / repo instruction files in coding work | Illustrative correspondence across local-file and SaaS surfaces | Concrete handoff/resumption record; detailed evaluation deferred to companion |

**Important distinction:** If the multi-agent sequence has not yet been executed and logged, present it as an architectural possibility and proposed experiment, not a completed empirical result.

---

## 5. Open research questions (unresolved)

### Priority A — Test the two central theses

**Q1. Authority vs. initiative:** With independent identity and reduced reach, can the agent complete more useful work without requiring a proportional increase in approvals? Compare interrupted steps, completed work, and actual intervention count—not just subjective comfort.

**Q2. Reversibility and blast radius:** Which agent actions are acceptably reversible? Where do deletion rights, external communication, confidentiality, ownership, and durable consequences defeat the apparent safety boundary?

**Q3. Cross-agent coordination:** Can Muse and Grok complete an auditable artifact → task → consumption → next action → human handoff cycle while preserving separate identities and without direct access to the human's accounts?

**Q4. Operational memory:** Can a fresh agent/session reconstruct what matters from Asana tasks, comments, and Drive artifacts alone? What contextual gaps remain?

### Priority B — Determine limits and suitable architecture

**Q5. Identity granularity:** When is one shared bot identity sufficient? When do per-agent identities become necessary for attribution, differential permissions, and revocation?

**Q6. Coordination correctness:** How are new tasks detected? How do we avoid stale state, concurrent conflicting writes, duplicate work, and missing dependencies?

**Q7. Security boundary vs. behavior policy:** Which restrictions are enforced by the platform, and which are only instructions? How does untrusted text in shared resources affect agents?

**Q8. Comparative architecture:** When does a separate consumer account outperform—and when is it worse than—scoped OAuth, dedicated service accounts, enterprise agent identities, or purpose-built orchestration?

**Q9. Cost and scaling:** Where do pricing, API quotas, service terms, account proliferation, onboarding, and operational overhead make this impractical?

**Q10. Recovery and continuity:** What happens if an agent account is suspended, compromised, or removed? Who owns the canonical artifacts, and how is work recovered?

### Priority C — New v2 questions on context and portability

**Q11. Minimum sufficient state:** What information must survive a context reset for the next agent to resume **correctly**? Can we specify a compact sufficiency checklist rather than preserve every message?

**Q12. Reconstruction quality:** When a task reference prompts retrieval, what relevant decisions, dependencies, and constraints are recovered—and what important information is missed?

**Q13. Authority of competing records:** If an Asana description, recent comments, artifact, `handoff.md`, and an agent's local memory disagree, which source wins, and how is the conflict surfaced?

**Q14. Model substitution:** With the same task packet and stable shared state, can a different model complete the next step without the operator rebuilding the context? How different are quality and reliability?

**Q15. Orchestrator replacement:** Could a new orchestrator reconstruct workflow state, pending approvals, active assignments, and verification status from the shared surface alone?

**Q16. Continuity overhead:** At what point does maintaining accurate shared summaries and explicit handoffs cost more than it saves in context recovery, coordination, or model switching?

**Prioritization note:** Q4 (original operational memory) now connects directly to Q11–Q13. Q6 (coordination correctness) connects to Q15–Q16. Keep the original questions for provenance; consolidate repetitions before drafting rather than creating a larger article just because the question list grew.

---

## 6. Small evidence plan for the eventual draft

Keep a lightweight evidence package, not a sprawling benchmark:

1. **Permissions snapshot:** Show who owns which accounts and representative viewer/editor/no-access boundaries (sanitize identifying data).
2. **Autonomous-work trace:** One Asana project-organizing episode with actions performed and human interruptions required.
3. **Denied-action trace:** Reconstruct the 403 fallback sequence precisely.
4. **Two-agent handoff:** Document Muse → shared artifact/task → Grok → human or back to Muse, including timestamps and actor identities where observable.
5. **Fresh-context recovery:** Give a new instance only its appropriate stable foundation plus the task reference/shared work surface; note what it correctly recovers, what it misses, and what requires clarification. Do not secretly feed it the old conversation.
6. **Checkpoint reconstruction trace (new v2):** Show how `v1out` → `v2out` retains a durable explanation of the concept without preserving the full discussion. Clarify that this demonstrates one-session workflow hygiene, not cross-model performance.
7. **Optional model-swap trial (new v2):** Hand the same bounded task to an alternate worker with the same shared records and compatible tools; document discontinuities and quality differences. Keep the full coding orchestration study in the companion.
8. **Cost/limits note:** Confirm current free-tier limits, account type rules, and any relevant provider restrictions at drafting time.

**Suggested evaluation dimensions:** Human interventions, workflow completion, correctly enforced access boundaries, attribution quality, state recoverability, number of coordination errors, and time/setup cost. Treat these as observations, not as conclusive security proofs.

---

## 7. Editorial guardrails

- **Don't claim:** Separate accounts are inherently secure, all proxies are impersonation, any action is completely sandboxed by identity alone, SaaS collaboration tools automatically make a scalable agent platform, model interchangeability is guaranteed, context windows no longer matter, or the design is unprecedented.
- **Do claim, with appropriate evidence:** Independent identities create a useful permission/ownership boundary; enforcing boundaries can support more unsupervised work; shared tasks and artifacts support cross-agent collaboration and persistent operational context.
- **State tradeoffs plainly:** Extra setup, multiple seats, limits on free plans, recovery dependencies, shared-account audit ambiguity, imperfect external memory, and unexpected external effects.
- **Use exact terms:** Distinguish provider-enforced permissions from prompt instructions; operational context from full memory; recoverable references from preserved reasoning; coordination potential from measured scalability; and independent accounts from distinct model instances operating through the same account.
- **Treat source conflicts as real:** Agent-specific memory, stale Asana comments, and current task summaries may disagree. Define and test source-of-truth conventions instead of calling the surface infallible.
- **Keep prose practical:** Colleague/desk analogy, concrete Asana/Drive/Gmail flows, one interesting denied action, then calibrated implications. Coding orchestration is a brief cross-domain example, not a detour into a second technical paper.

---

## 8. Intellectual work ledger — concept evolution

**Checkpoint purpose:** Preserve *how* the idea developed so a later drafting session can reconstruct authorial decisions without relying on chat recall.

| Stage | Initial observation | What changed intellectually |
|---|---|---|
| **1. Identity** | Give the agent its own Gmail and app logins rather than acting as the human. | Recognized separate operational identity as a different starting architecture. |
| **2. Permissions** | Share only selected folders/resources, potentially read-only. | Separated agent capability from the user's broader account reach. |
| **3. Autonomy** | Agent can freely manage its Asana area without constant approval. | Distinguished **authority** from **initiative**; narrower reach may allow greater useful freedom. |
| **4. Handoffs** | Human gets explicitly assigned decisions and real work. | Responsibility crosses defined interfaces, not invisibly through shared credentials. |
| **5. Durable context** | Asana and Drive preserve tasks and artifacts. | Recognized collaboration surfaces as a limited, inspectable form of external operational memory. |
| **6. Multi-agent** | Muse and Grok can share artifacts/tasks without personal account access. | Extended the model from individual agent autonomy to coordination across independent runtimes. |
| **7. Limits** | A 403 denial and permission design reveal the importance of real boundaries. | Added reversibility, blast radius, attribution, shared-resource risks, and honest scalability caveats. |
| **8. Coding orchestration (v2)** | A planner, executor, and independent reviewer can exchange structured files through a desktop folder, Git, and `handoff.md`. | Recognized that a local-file surface can serve a role analogous to Asana/Drive; detailed implementation reserved for a companion. |
| **9. Layered continuity (v2)** | Muse and Grok can retrieve an Asana task after a long gap while retaining their different local harnesses. | Separated stable agent foundation, shared operational state, and temporary working context; introduced **continuity by reference**. |
| **10. Portability hypothesis (v2)** | Models consume task packets and write durable outcomes to a shared surface. | Identified session, model, and runtime replacement as progressively harder continuity tests, not proven interchangeability. |
| **11. Recursive checkpoint (v2)** | The article's own insights were exported to a v1 Markdown checkpoint and revisited for v2. | Recognized the writing workflow as a bounded example of reconstruction through a curated durable artifact, not an unfiltered transcript. |

**Conceptual progression:**

`Separate identity → bounded resource access → wider initiative inside bounds → explicit handoffs → shared operational state → continuity by reference → potential model/runtime portability`

**Logic caution:** This is the historical progression of **this concept**, not a proof that each stage causally requires the one before it. Continuity can exist without separate identity.

**Decisions at v1out**

- Keep this as **one article**; bounded autonomy and multi-agent coordination are related implications of the same architectural choice.
- Give multi-agent collaboration **equal conceptual weight** to the single-agent autonomy argument.
- Use the **builder field-report** form rather than claim novel security theory.
- Preserve the original tangible setup (agent Gmail, Drive, Asana, 403 fallback, Muse/Grok).
- Treat reliability, measured scaling, and formal risk reduction as **open questions** until evidence is collected.
- Do **not** expand the conceptual scope further before capturing concrete implementation traces.

**Decisions at v2out**

- **Preserve the v1 article scope and seven-section order.** Expand the original Sections 4–6 selectively rather than create a manifesto or an oversized paper.
- Elevate **continuity by reference** as a distinct mechanism; document the three-layer model and keep context-window limitations explicit.
- Treat **session/model/runtime portability** as a staged hypothesis with tests; do not claim all models are plug-compatible.
- Keep the **coding-agent orchestration deep dive in a separate companion checkpoint**. This v2 contains only a brief analogous use case and a pointer to that future investigation.
- Preserve author-reported observations as such until concrete logs/traces are gathered.

## 9. Parking note / next action

**Research board status:** `OUTLINED / PARKED — EVIDENCE NEXT`

**When resumed:** Collect the lightweight traces from Section 6, prioritizing one permission-boundary example, one Muse/Grok task-reference recovery, and one cross-agent handoff. Verify product-specific permission and pricing details at drafting time. Then choose the best opening anecdote and produce a 2,500–3,500-word article draft.

**Companion checkpoint:** **Not yet created.** Separate future topic: coding-agent orchestration through shared file conventions, planner/executor/reviewer work packets, `AGENTS.md` / `handoff.md`, Git history, state authority, and model/runtime substitution tests. Do not silently merge it into this article.

**Most important unresolved question:** *Can bounded independent identities plus persistent, addressable shared state allow agents to act with greater initiative and recover task continuity across sessions—while keeping authority, handoffs, and correctness manageable?*

**Why this checkpoint exists:** v2 is a **reconstruction point**, not a chat transcript: a later writer should be able to recover the current thesis, the reasoning behind revisions, evidence status, and next decisions directly from this file.
