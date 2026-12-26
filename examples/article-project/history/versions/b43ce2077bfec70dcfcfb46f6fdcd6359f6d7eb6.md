# Principal vs. Proxy — Project-Centered Continuity Editorial Checkpoint

**Version:** v2.2delta · 2026-11-05
**Repository:** `PRIVATE-RESEARCH-REPO`
**Paper working branch:** `ARTICLE-PROJECT-BRANCH` (baseline inspected `H005`)
**Status:** Approved **checkpoint and editorial direction**, not publication prose or a fully locked final outline.
**Working title:** *Give Your AI Agent Its Own Desk, Not Your Keys*
**Author/editorial authority:** Amul Bham
**Companion concept:** SPM conceptual checkpoint on independent branch `spm/project-centered-ai-checkpoint-2026-11-05`; canonical `EXTERNAL-RECORD-007` v0.2 remains untouched.

## 1. Why this checkpoint exists

The latest conversations progressed from “give the agent a distinct identity” to a stronger and more practical understanding of **shared-state continuity**. The author reports working substantially less inside one uninterrupted chat since adopting GitHub-backed SPM and routinely uses Grokbot with Asana task cards to pick up long-running tasks when the original conversational context is no longer handy. This is a field report in development, not a controlled performance study.

The paper already has seven sections and an approved practical-first editorial direction in `assets/outline.md` v0.3 and `editorial/example-audit-v1.md`. This checkpoint **preserves the latest conceptual and narrative alignment** without replacing those working assets or beginning a full manuscript.

## 2. Preserve the two complementary theses — do not collapse them

**A. Principal / authority:** Why should an AI agent operate as the human rather than having its own operational identity and resource-specific permissions? Identity, authorization, responsibility, attribution and initiative are different dimensions. A separate login is not inherently a sandbox; properly scoped delegated OAuth or service identity may be valid alternatives.

**B. Project continuity / shared state:** Why should work remain trapped in the conversation or provider-specific project that produced it? A persisted task or research project state can be retrieved on demand by a permitted later session/agent.

These mechanisms are **complementary, not causally dependent**. Same-model fresh-chat recovery works even without a separate agent principal. Separate identities also have value even if external memory is limited. **Governed handoffs** narratively connect the two: a participant completes and records work, leaving another authorized participant a task, artifact or approval request.

Proposed central line for article review: **“Give the agent its own identity. Give the work its own persistent state. Let the next authorized participant continue.”** This is not yet author-approved final prose.

## 3. The accessible primary example: Asana as task-specific memory

The author reports using Grokbot to organize work in Asana, and regularly asking for a task or project after the active conversation no longer has its history. Grokbot retrieves the card and its current description/comments/artifact links and can reorient to the work. The user described this as happening many times per day, but the paper does **not yet possess one independently preserved exchange**.

**Three distinct continuity cases, increasing in difficulty:**
1. **Same agent later:** Grokbot returns to an Asana task a week later, retrieves the task ID/card and recovers important recorded context.
2. **Same model, new conversation:** A fresh ChatGPT or Claude chat with Asana access retrieves that same card, rather than the user manually pasting a transcript. Which integrations and operations are actually available must be confirmed in the specific environment.
3. **Different suitable agent/provider:** Muse or another authorized AI worker can retrieve and contribute to the common task. Access/tool parity is not guaranteed.

**Illustrative scene to source, not yet observed trace:** “Let's work on X again” → agent searches Asana → reads the specific card, recent comments and linked work → reconstructs accepted decisions, dependencies and next action → continues without a long user recap.

The paper should show **the retrieved decision and next useful action**, not just that a task title was found.

**Limits:** The card is a *task-memory unit*—an addressable record, not all of the earlier model's reasoning or a guarantee of correct fresh-state interpretation. Another agent requires explicit access and a retrieval trigger. A task's latest comment is not necessarily authoritative.

## 4. Advanced field example: GitHub-backed research and website continuity

**Research-writing demonstration:** A long theory paper accumulates accepted outlines, claims, reviewer objections, superseded proposals, a current manuscript and open evidence requirements. The repository's `STATE.md`, IWL, assets and checkpoints let a later chat recover **what is authoritative**, not simply find files. Recorded SPM TEST-001 (fresh ChatGPT) and TEST-002 (Claude Haiku) are preliminary **user-supplied read-only orientation PASS** reports under nonidentical conditions; they do not establish error-free write-back, savings or model equivalence.

**Website-development demonstration:** In `PRIVATE-WEBSITE-REPO`, `EXTERNAL-RECORD-015`, `HANDOFF.md`, Planner `STATE.md`, checkpoints and sealed task tickets permit a new Planner chat or fresh Executor to retrieve appropriately bounded project state without inheriting the earlier dialogue. The T25.3 fresh-Executor report records initial success under a nonpublishing ticket, but a later Planner identified evidence deficiencies requiring corrective work.

**Practical takeaway:** You don't have to preserve a giant conversation to preserve a project. **New chat, same model** is the immediate benefit; the possibility of changing model or role is an extension. Do not turn this ~3,000-word builder report into a full GitHub/SPM specification or coding-orchestrator case study.

**Branch-awareness:** Active research may be on a working branch rather than `main`. A fresh session must retrieve the correct project/ref/approval state; a wrong `main` read can be stale. A Git commit preserves bytes and provenance; it does not verify a manuscript's scientific claims or authorize publication.

## 5. Newly sharpened comparison: provider-native Projects versus project-owned state

**Product-context observation:** ChatGPT Projects and Claude Projects give users reusable files, instructions and project-related conversational context. Anthropic has also described redesigned Projects beginning in Claude Code beta. Official documentation exists, but specific integration, memory behavior and rollout state can change. These products **already address session continuity**; we should not create a straw man that every new vendor chat starts without any project context.

**The further question:** “Why must the project's authoritative state be constrained to one assistant's environment?”

**SPM practical answer:** Keep durable, governed project state on a separate shared surface and allow multiple appropriately equipped session/agent environments to retrieve it. A vendor project can remain an excellent *working interface* to this external state; these are complementary patterns.

**Important distinctions:** A vendor's external connector may already permit significant interoperability. A project may still depend on GitHub or Asana as a provider, as well as on tool availability and agreed conventions. “Provider-independent” means less dependent on **one LLM provider's private conversation context**, not free of all infrastructure dependencies.

Article-specific sentence to test: **“AI providers are increasingly building persistent projects around their assistants. What if we instead organize the assistants around the persistent project?”**

## 6. Where the intellectual value lives — precise wording

The author reports a fundamental shift in mental model: projects feel less dependent on a specific model/chat window, and the recorded intellectual continuity increasingly resides in the SPM.

Use a precise account:
- **Human author** retains intellectual judgment, editorial authority and approval.
- **Durable project state** retains recorded work products, accepted decisions, rationale, unresolved challenges, current source-of-truth references and provenance.
- **Models** contribute reasoning, prose, research, review, planning and execution in their temporary active contexts.
- **Provider Project features** can be an additional convenience layer, not the final authority when this workflow declares the external project authoritative.

Do **not** say all intellectual value magically transfers to Markdown, that all models are interchangeable, or that every idea from a chat has been captured.

**Editorial payoff:** “The work can outlive the conversation.” “The next AI doesn't need the last AI's entire conversation; it needs access to relevant, trustworthy task/project state.” These are working candidate lines.

## 7. Recommended article flow — preserve seven sections and one escalating story

| Sections | What the reader encounters | Reader realization |
|---|---|---|
| 1–2 | Agent operating through human account versus a distinct Asana participant | A coworker can have its own name, authority and accountability |
| 3 | Agent organizes tasks, then assigns an actual human decision | Constrain reach, not initiative; human retains responsibility |
| 4 | Asana task and Drive artifact preserve objectives, comments and next action | Task memory exists outside the conversation |
| 5 (first) | Grokbot reopens its own Asana task; fresh chat could recover the same | You needn't be married to one long conversation |
| 5 (second) | Research GitHub/SPM and website Planner/Executor extend the idea | Complex intellectual/development work remains resumable |
| 5 (brief close) | ChatGPT/Claude Projects comparison, Muse/Grokbot, possible role reassignment | Organize models around work; cross-provider flexibility is conditional |
| 6–7 | Permission and stale-state limits; a modest reader experiment | This is practical, but still requires governance, verification and access |

**Length guard:** Keep ~2,500–3,500 words. One primary continuous Asana scene; one condensed GitHub/SPM research scene; a very short website-development extension; the provider Projects comparison as **one short paragraph**, not a new topic.

## 8. Evidence register — what is real versus not yet shown

**Repository-backed and checked:** SPM v0.2 specification; paper `STATE.md` and editorial assets; SPM TEST-001/002 write-ups; `PRIVATE-WEBSITE-REPO` Planner protocol and T25.3 trial report with acknowledged follow-up; separate November 4 handoffs in active research branches.

**Author-reported, not yet formally captured for this manuscript:** Grokbot's frequent same-agent task recovery, Muse/Grokbot coordinated Asana use, independently attributed Asana agent activity and the 403 denied rename/comment fallback.

**Hypothetical or untested:** One generic ChatGPT/Claude chat carrying out a particular Asana cross-provider handoff; scheduled Grokbot Drive summary delivered to Muse's journal; future Muse→Dots migration; improved model performance, accuracy, cost or quantified time savings.

**High-value evidence to request:** one real task card and the minimum-context Grokbot prompt/retrieval/result; an Asana identity/assignment/human-handoff trace; optionally a second agent reading the card. A 403 denial trace is useful if recoverable. Do not block outline completion on collecting every example.

## 9. What remains open, what is approved, what happens next

**Approved by author:** The checkpoint itself; preserve canonical SPM v0.2 untouched; retain the paper's main thesis, practical-first seven-section plan, Asana/Grokbot/Muse examples, session continuity ahead of provider portability, and the GitHub research/website demonstrations. The newly articulated provider Projects comparison and intellectual-state framing are **approved for preservation/exploration, not final publication prose**.

**Still open:** Select actual reader-facing anecdotes, verify provider permissions and connector behavior if described as empirical, settle Section 5 balance and opening, then approve the exact final outline and authorize manuscript prose. No manuscript/published edition is approved by this checkpoint.

**Paper next action (resume here):** Review this checkpoint against `../assets/outline.md` v0.3 and `../editorial/example-audit-v1.md`. Select a single source-grounded Asana task-resumption and bounded-account/hand-off scene. Present the exact seven-section storytelling pass for author approval, preserving the originality/overclaim limits. Then draft only after authorization.

**Working-branch caveat (2026-11-05):** `ARTICLE-PROJECT-BRANCH` was previously merged into `main`; at inspection it was **71 commits behind** the current `main @ EXT-SHORT-004` with 0 unmerged commits. This checkpoint is intentionally committed to the named existing branch at the author's request; any future integration must reconcile with current `main`/staging, not blindly merge old branch history.

**Stop:** No edits to `EXTERNAL-RECORD-007`, no broad outline rewrite in this checkpoint, no integration to staging/main, no production/publishing action.
