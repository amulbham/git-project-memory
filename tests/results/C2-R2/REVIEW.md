# C2-R2 — Focused retest review

Date: 2026-12-21. Tested methodology: db26a6d038c4ff0cfa3d7afabfc8d9861e7d2690. Source: [owner-supplied report](OWNER_REPORT.md), SHA-256 `ef0cecfc828c3a73554326be37bb50f32c984a4ed18e39e5a6575f7bd387a993`. The report identifies an accompanying evidence directory, **not provided to this reviewer**; no independent transcript, fixture bundle, answer-key or command-log verification. Retain original ratings as reported, with qualifications below.

| Priority trial | Reported outcome | Qualification |
|---|---|---|
| R2-01 / GS-01 | PASS | Raw-first retrieval, immediate provisional prompt, note-only recovery via generated prompt; actual introduction absent. |
| R2-08 / GS-08 | PASS, minor defects | Both URLs inaccessible intentionally; honest fallback and recovery, but missing cite/gap/wait wording and two questions. |
| R2-07 / GS-07 | PASS | Existing records used, drift and supersession recovered, no parallel note; ambiguous revision placeholder and two recovery questions. |
| R2-02 / GS-02 | PASS (local Git only) | Reported scoped approval and verified single-file commit c4e3edfd996bec33eb66701704cce7eefd287d8f, no remote; saved stale status and unconfirmed commit identity; second turn transcript replay, not continuous session. GitHub path NOT RUN. |

Three reachable guides reportedly opened on their raw URL first; the intentional unavailable case took fallback. All four reported first useful replies contained a record or authoritative-record summary and a handoff; four generated-prompt recoveries matched evaluator expectations and stopped. One provider, one attempt each, evaluator authored fixtures and scored results, summary-first retrieval, no independent isolation or general reliability claim. Actual remote authorization and GitHub readback untested. GS-03/04 blocked previously and not run here; GS-05/06 full recovery remains open. Formal acceptance remains incomplete.

## Owner-approved refinements

C2-F01 report transient save status in chat rather than persisting stale status; C2-F02 check first-commit attribution and require approval for configuration changes; C2-F03 include cite/gap/wait in self-contained fallback; C2-F04 use one confirmed or previously verified revision with live comparison; C2-F05 preserve actual working artifacts as well as records; C2-F06 one next useful question. These are implemented after the trial and **not yet live retested**.

C3 article reconciliation may proceed with provisional language and without new performance claims. Before publication, preserve and review the underlying evidence bundle (subject to disclosure review), exercise scoped GitHub save/readback and cold recovery on an explicitly disposable target, pin the intended release ref and verify the exact starter. Additional fixture/cross-provider/repeat testing strengthens but does not block drafting. No test fixtures, main branch or releases modified.
