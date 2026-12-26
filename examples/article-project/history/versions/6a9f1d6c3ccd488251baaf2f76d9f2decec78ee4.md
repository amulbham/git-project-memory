# The Project Outlives the Chat — Manuscript Through-Line v0.4

> **Controlling terminology decision — 2026-12-05 (author approved):** SPS remains the substrate-independent architectural concept. Git Project Memory (GPM) is the forward-looking name for the Git-backed architecture and operating methodology previously developed as Shared Project Memory (SPM). Within this project's historical Git-backed usage, SPM and GPM refer to the same evolving methodology; do not equate all possible shared-memory systems with GPM. Preserve historical names, paths, citations and canonical SPM v0.2 unchanged. New article prose and public documentation use GPM. Git preserves committed state transitions, not complete Construction History or rationale; intentional checkpoints and decision records enrich the retained trace. Public evergreen foundation: SPS.md, GPM.md, ARCHITECTURE.md, OPERATING_CYCLE.md, INITIALIZATION.md. Planned public repo rename to git-project-memory is owner-managed; verify actual URL before changing links. This amendment supersedes earlier forward-looking SPM naming, not historical evidence. No merge or manuscript rewrite authorized.


> **Approved SPS reconciliation — 2026-12-05:** Shared Project State (SPS) names the existing general architectural concept, not a fifth glossary concept: persistent, addressable representation of current work, relevant developmental records and governing decisions, accessible to authorized participants across sessions. SPM is the architecture and operating methodology for constructing, maintaining and recovering SPS; Git-backed SPM is our reference realization. Continuity by reference remains the mechanism; Construction History remains actual development, not its partial records. F00 green box represents SPS. Sections 2–3 refinements approved (continuity of work vs intellectual development; architecture, operations, reference-guided initialization). Public companion blueprint approved with five evergreen documents including SPS.md, two annotated templates and one curated actual article example. Continue mapping before prose; no private transfer, canonical SPM amendment or merge.


> **Controlling editorial reconciliation — 2026-12-05:** Outline v0.5 now opens the flagship green box: §1 lived problem/F00; §2 what to preserve and Construction History; §3 SPM Resume/Work/Checkpoint/F01; §4 research worked example/F02; §5 website Planner/F03; §6 verification and authority; §7 accessible Asana adoption. Asana is not a core evidence blocker. Four-concept glossary unchanged; green box is general architecture, SPM a specific realization. Flagship latest rendering is design reference, asset ingestion/final acceptance pending. Existing second draft remains intact; next structural manuscript reconciliation against outline v0.5, then supporting figures and evidence/editorial review. Earlier section maps/gates superseded where inconsistent. No canonical SPM changes or merge.

> **Controlling v0.4 amendment — 2026-12-05, author approved:** Long-running intellectual work with AI becomes easier to sustain when continuity belongs to the project rather than the conversation. By maintaining both current work and selected records of its development, successive assistants can participate in an ongoing intellectual process without depending exclusively on the private context of a previous session. Shared project state is the architectural object; continuity by reference is the mechanism; Construction History is the explanatory foundation; SPM is a practical implementation. Research SPM and website Planner are primary demonstrations; Asana is a closing accessible adoption illustration, not a core evidence gate. Retain four-concept glossary v0.3 unchanged. No fixed word ceiling. Earlier pre-prose gates and section allocations below are historical where inconsistent; outline and manuscript reconciliation remains pending. Flagship PVP-F00 specification follows separately. Preserve human authority, partial-history distinction and all evidence limitations.

**Prepared:** 2026-12-01 · **Status:** **AUTHOR-APPROVED pre-prose Through-Line v0.3** (approved in conversation 2026-12-01). Approval covers the central framing: sustainable long-term AI intellectual work through durable project state, continuity by reference and selected construction records; a brief fair provider Projects acknowledgment; conditional cross-provider access. Exact manuscript prose, supporting anecdotes, publication/title and final length remain separately gated.
**Working title:** *The Project Outlives the Chat* (supersedes *Give Your AI Agent Its Own Desk, Not Your Keys* as the preferred **article direction**, not a final title or a rewrite of the historical Principal vs. Proxy concept).
**Document home:** `article-project/` retained for research continuity; do not rename or split the project without separate authorization.
**Authority relationships:** `../assets/outline.md` v0.4 owns section design; `IWL.md` retains approved, superseded and open decisions; `Canonical_Glossary.md` v0.3 owns the four earned working concepts; `example-audit-v1.md` holds source readiness; historical checkpoints remain unchanged. SPM `EXTERNAL-RECORD-007` v0.2 remains untouched.
**Length:** Working range ~3,400–4,000 words, not a final word-count approval.

## Governing question and thesis

**Reader hook:** I no longer need to keep one massive AI conversation alive to keep working on the same project. Why does the project have to live inside the conversation?

**Governing question:** How can sustained intellectual work and long-term AI collaboration continue across sessions when **the project, rather than a particular chat, agent or provider, is the durable reference for its work, development records and next authorized actions**?

**Working thesis:** **Long-running intellectual work with AI becomes easier to sustain when its recorded continuity belongs to an accessible, maintained project rather than one conversation.** Shared project state gives a new chat or suitably authorized agent a place to retrieve the current objective, accepted work and next step, while selected records of revisions, decisions, reasons and constraints make the work's development more inspectable. The human retains intellectual judgment, approvals and authority; AI sessions contribute ongoing capabilities. The article's central mechanism is **continuity by reference**. The system may support multiple providers, but usable access, accurate interpretation and safe updates require deliberate connection and governance. Sustainability is a practical aim and user-observed experience, not a measured universal performance claim.

**Reader promise:** Understand the practical freedom from one sprawling chat; see an Asana task as the approachable case, a real SPM-backed research paper as the strongest intellectual-work case, and the website Planner/Executor process as the sustained collaboration case. Learn which parts of history and decision rationale can be saved, how a new assistant resumes, and which authority/access checks remain necessary.

**Candidate closing idea:** “Instead of organizing your work around an AI assistant, organize your AI assistants around the work.” Short editorial formulation, not accepted publication wording.

## Primary narrative sequence — project state is the center of gravity

1. **Pain:** A conversation gets long, loses salience, crosses context limits or becomes difficult to continue. Copying transcripts is an awkward substitute for durable project context.
2. **Shift:** Store the usable *state of the work* in a separate, addressable workspace. Later sessions retrieve relevant records instead of receiving the full history as chat text.
3. **Accessible example:** An Asana card can hold objective, statuses, comments, activity, supporting files and next step. Grokbot already uses the author's Asana task references frequently; an exact specific recovery trace is pending. A different suitably connected chat could retrieve the same record, but integration and permissions are conditional.
4. **History matters:** Current task/project snapshot and recorded construction path answer different questions. Asana activity/comments and Git commits/diffs are partial chronological records; curated rationale, rejected alternatives and approval/supersession need deliberate representation. History helps inspect inherited choices, but can also transmit them.
5. **Advanced implementation A:** In `PRIVATE-RESEARCH-REPO`, current manuscript/outline, `STATE.md`, IWL, checkpoints and working-branch/version history let another chat continue research-paper writing. This is the strongest **intellectual work** demonstration; preliminary TEST-001/002 are read-only orientation reports, not comprehensive benchmarks.
6. **Advanced implementation B:** In `PRIVATE-WEBSITE-REPO`, `EXTERNAL-RECORD-015` and `EXTERNAL-RECORD-013` let a fresh Planner chat retrieve current goals while sealed execution tickets and source-role distinctions govern what an Executor can do. This is the strongest **development work** demonstration. No blind, universally successful handoff claim.
7. **Governance and application:** Human intellectual authority, source-of-truth resolution, separate principal/scoped credentials, role boundaries, stale revisions, and checks before modifying. Cross-provider flexibility is a possible extension, not the initial benefit. A small practical reader experiment closes the essay.

**Two relationships, not synonyms:** Project state is **where recorded work lives**. Principal/authorization is **who may act on it**. Construction records explain **how a present state was reached**. They are complementary, not a necessary causal chain.

## Provider Projects — one brief acknowledgement, not the opponent

ChatGPT Projects and Claude Projects indicate that LLM providers also recognize the difficulty of long-running work confined to individual conversations. Both supply their own project workspaces, retained files/instructions and forms of project-associated context or memory; the exact memory semantics differ, and project features can also connect to external sources (OpenAI: https://help.openai.com/en/articles/10169521-projects-in-chatgpt; Anthropic: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects and https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context).

**Article distinction:** These offerings support important forms of cross-chat continuity. Our approach is not to insist a provider Project cannot keep decisions or history; ChatGPT, for example, can save decision notes and other responses as project sources. Instead, **make an external task or project record the declared, inspectable work reference shared across authorized provider environments**. In a Git-backed SPM, this may include **explicit versioned construction records, rationale and approval precedence**—practices not supplied automatically merely by giving a vendor project its own memory.

**Portability boundary:** This is a **cross-provider-compatible pattern**, not a magical “works out of the box in every AI chat” product. Asana offers integrations with supported ChatGPT and Claude environments; GitHub connectors/code-capable clients can access repository state when enabled. Readers still need compatible integrations, account authorization, the right branch/project address and enough agreed conventions for a successor to interpret and safely update state. Plain task-card continuity is easier to set up than full governed research SPM.

**Prose allocation:** One short bridge paragraph in §2 (or a return sentence in §6), **not** a vendor comparison table or separate feature survey. Reader is not asked to choose between ChatGPT Projects and Claude Projects; the practical lesson is that a *maintained project record* can reduce dependence on either one's private chat history.


## Four information layers — historical clarity without overclaiming

| Layer | Question | Possible representation | What it cannot guarantee |
| --- | --- | --- | --- |
| **Current state** | What exists / what is next? | Asana task fields; `STATE.md`; accepted manuscript/ticket | Completeness, approval or truth merely from being the latest |
| **Recorded chronological history** | What changed and when? | Asana task activity/comments with timestamps; Git commits, diffs and branches | Every intermediate edit, causal explanation, full historical reconstruction |
| **Decision / construction record** | Why did an approach change; which alternatives were considered? | Meaningful task comments, checkpoint rationale, IWL evidence and rejected options, informative commit messages | The entirety of actual construction history or accuracy of a retrospective account |
| **Governed interpretation** | What is approved, superseded, contested or permitted now? | Human-approved IWL/STATE authority routing, sealed website tickets, role/branch rules | Automatic alignment across tools, model competence or safety |

**Asana-specific accuracy boundary:** The task feed documents many changes and comments with timestamps, but it is not a comprehensive immutable audit of every operation or intermediate state. Client/connector access to activity histories may differ. Check a representative real task before claiming a complete trace.

**Git-specific accuracy boundary:** Git preserves versions of **committed and retained** content and diffs, not every private thought, uncommitted iteration, rejected proposal or decision rationale. Checkpoints/IWLs deliberately augment the log, and human review determines current acceptance.

**Construction History cross-paper guardrail:** In *The Cybernetics of Mathematical Discovery* V17.8, CH names the **actual developmental sequence**, not just the records preserved about it. Path-Locking is a conditional proposed effect mediated through present assumptions/tools/representations; mere ancestry does not demonstrate it. The article can state that retaining useful decision records makes some inherited assumptions *inspectable*, but not that such recording automatically defeats Path-Locking or empirically improves performance. The SIM preprint motivates a separate research test, not proof for SPM here.

## Seven-section responsibility map — v0.4

| Section and target | Reader outcome; single explanatory job | Main example/transition | Drift watch |
| --- | --- | --- | --- |
| **1. The Project Outlives the Chat (~360)** | Recognize the frustration of losing usable project continuity and the author's shift away from one permanent chat. Pose the central question immediately. | Research/website lived experience as opening reference, without a Git tutorial. → Need an external project record. | Do not start with agent Gmail, OAuth or full SPM theory. |
| **2. Where Does the Work Live? (~420)** | Define project-centered state and the difference between active chat, provider Project context, and externally maintained task/project state. | A new chat reopens the project pointer. → Accessible example in Asana. | Do not imply vendor Projects cannot access outside systems or that state retrieval is automatic. |
| **3. Asana: A Task That Remembers (~500)** | Demonstrate task address + current facts + comments/activity, same-agent later and then another connected chat. Begin construction-record distinction. | Grokbot minimal-context task lookup, user-reported until actual trace. → Complex projects need richer organization. | Avoid “Asana records everything” or unverified Muse/ChatGPT/Claude connector behavior. |
| **4. Research Papers: SPM and the Path Behind the Work (~650)** | Show the real research repo: STATE, manuscript/outline, IWL, checkpoints, Git lineage and approval state; explain why reasons and alternatives matter beyond the latest snapshot. | This paper and mathematical-discovery manuscript as examples; possible fresh chat with correct branch. → Same mechanism applies to code and product work. | No exhaustive Git mechanics or claim that saved records equal actual cognition/history. |
| **5. Website Development: Planner Without One Window (~620)** | Demonstrate EXTERNAL-RECORD-015, fresh Planner boot, relevant checkpoints, product authority, sealed Executor ticket and role distinction in a real project. | Website `EXTERNAL-RECORD-012`, `EXTERNAL-RECORD-013`, `HANDOFF.md`; conditional executor trial. → Needs permissions/current truth. | Don't make it a coding-agent tutorial or claim all trials independently passed. |
| **6. What Can Be Trusted—and Who Can Act? (~620)** | Explain stale state, wrong branch, contested history, accepted-vs-proposed status, genuine authorization and principal-vs-proxy as a governance extension. | Agent-owned Asana identity/scoped access, human decisions, provider-capability gaps and optional 403 scene. → Test the pattern safely. | Distinct identity ≠ automatic security; history ≠ truth; another model ≠ independent reviewer. |
| **7. Try It Without Rebuilding Your Stack (~380)** | Give reader a modest Asana/other task-manager experiment; optionally scale to GitHub/SPM, with concrete verification. | One task/card → record context and rationale → new chat retrieval → compare approvals/next action. Close on project-centered mental model. | Do not promise universal connectors, automatic background continuity or measured savings. |

**Provisional allocation: ~3,550 words**. Working editorial ceiling ~4,000; adjust only where an example adds new explanatory work. This supersedes prior ~3,000-word *planning allocation* but not historical authorship records; final length remains an author decision.

## Evidence and through-line ownership

**Primary evidence 1 — research paper:** Actual `PRIVATE-RESEARCH-REPO` SPM folders and checkpoints, trace of successful fresh-session orientation from TEST-001/002; progress and repeatability are not experimentally established at general scale. The current article itself is an example of state stored apart from a chat.

**Primary evidence 2 — website development:** `PRIVATE-WEBSITE-REPO` on `EXTERNAL-RECORD-015`: stable `HANDOFF.md`, `EXTERNAL-RECORD-012`, `EXTERNAL-RECORD-013`, dated checkpoints and ticket contracts. Fresh Planner process is documented; T25.3 initial Executor report has documented evidence deficiencies. Cite actual repository state by specific branch/ref when describing it.

**Accessible evidence 3 — Asana:** Author reports frequent Grokbot retrieval of task cards after sparse prompts, plus Muse/shared resource practice. For a narrated case, obtain one actual task reference + prompt + retrieval + recovered prior decision/next step. Asana task activity feed supports partial timestamped history, not every change or reason.

**Supporting identity scene:** Separate agent account, bounded workspace and human-assigned tasks, currently author-reported. Requires provider-specific permissions and attribution details for confident factual claims; identity discussion should sit in §6 as a practical governance concern.

**Reserved:** 403 rename error (trace missing), ordinary specific ChatGPT/Claude Asana handoff (not yet observed), Muse→Dots migration (hypothesis), measured cost/time/accuracy improvements (unmeasured).

## Editorial guardrails

- Open on **not being married to a single chat**, not on creating an agent Gmail account.
- The project is the **center of gravity for recorded work**, not the owner of all intellectual value. Human authority and original cognitive work remain distinct.
- **History ≠ explanation ≠ validity.** Version logs, semantic checkpoint records, and approvals serve different jobs.
- **Same-model fresh chat is enough to demonstrate the initial benefit.** Cross-provider optionality is secondary and requires compatible tools, authorized retrieval and task-specific competence.
- Provider-native Projects may solve analogous continuity problems and can be working UIs for an external project substrate; don't imply the broad problem was invented here.
- A separate AI principal is a *governance extension*, not prerequisite for continuity; scoped delegation can also be appropriately narrow.
- Retain exact source-specific limitations on SPM tests, website handoffs and Asana access; no invented personal anecdotes.
- No new theoretical contribution claimed solely for Construction History, Path-Locking, least privilege, Git or shared-memory design.
- A decision preserved in a checkpoint can keep a project moving, but may also encode assumptions that a successor ought to challenge.
- Keep this a first-person, practical field report; the separate SPM methodology/separate research program evidence streams carry rigorous benchmarking and formal theory.

## Writing sequence and current gate

**Next editorial action:** This v0.3 Through-Line has final **author editorial acceptance**. Map **Section 1** against the approved arc and the four earned glossary concepts, anchored in the author's lived experience of resuming research and website work across chats. Then seek author review of the paragraph plan, followed by separate prose approval. General first-person observation is supported by the author's account; specific dates/prompts/outcomes require exact records or author confirmation.

**Section-by-section procedure:** Section contract → concise paragraph map → author review → prose draft → claim/evidence/definition alignment → author acceptance → next section. Write one living `assets/manuscript.md` only after prose authorization. Do not create conflicting current manuscript files.

**Non-actions:** No canonical `EXTERNAL-RECORD-007` edit, no publication, no change to author approval rules, no branch promotions, no renaming of research repo directories. Reconcile the working branch with main/staging only at a separately authorized integration gate.

**Resume:** Start with `../STATE.md` and `../HANDOFF.md`, then this **approved** Through-Line, `Canonical_Glossary.md` v0.3, `../assets/outline.md` v0.4 and `section-plans/v0.1_Section_01_Project_Outlives_Chat_Paragraph_Map.md`; consult task-relevant IWL/evidence rows and the dated checkpoint `../checkpoints/v0.4delta_Pre_Prose_Handoff_2026-12-01.md`. The old identity-first `example-audit-v1.md` rankings are historical. Next: review Section 1 map, not final prose. Resolve conflicts by explicitly approved supersession, not timestamp alone.
