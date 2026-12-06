# Run GPM acceptance tests — single entry point
Protocol v0.1 approved by owner 2026-12-06. First demonstration: results/RUN-001/RESULT.md (limitations documented).
1. Read TEST_PROTOCOL.md. Select case(s) and record intended methodology commit.
2. Create or designate an isolated disposable test repository with explicit write permission. Do not use this methodology repository as the mutable test target. Use fixtures/RESEARCH_SCENARIO.md for the first chain.
3. Evaluator retains expected outcomes separately from participant prompts. Start a fresh chat with the onboarding prompt and fixture task; approve only the intended changes. Record exact prompts and observed tool actions.
4. Run checkpoint and generated handoff in Chat A; use only generated prompt and repository access in fresh Chat B; authorize scoped revision; verify in fresh Chat C. See fixture for stages.
5. Complete results/RESULT_TEMPLATE.md as a new run record, with unique run ID, exact refs, evidence and limitations. Preserve failures and blocked cases. Do not mark PASS from self-report alone.
6. Commit reviewed, non-sensitive results to tests/results/<run-id>.md or tests/results/<run-id>/RESULT.md with linked evidence files on development with owner authorization. Link actual fixture repository and commits. Optionally curate an annotated worked example under examples/acceptance-demonstration/ after review. Distinguish owner-supplied reports, direct repository observations, evaluator assessments and illustrative teaching material. Never copy private transcripts or secrets. No main promotion.

Teaching companion for the first run: [Route Shade Guide worked example](../examples/acceptance-demonstration/README.md). It is not a substitute for the result record or evaluator fixture.
