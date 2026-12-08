# Development asset map
Illustrative paths; adapt to existing project.
| Asset | Responsibility | Lifecycle |
|---|---|---|
| planning/roadmap.md | Current priorities and deferred work | Living file |
| planning/tickets/ | Bounded work scope, acceptance criteria, authority | Distinct task records |
| planning/specifications/ | Design and implementation contracts | Living or distinct by scope |
| planning/audits/ | Verification evidence and closure records | Distinct milestone records |
| src/ and tests/ | Implementation and executable checks | Native Git revisions |
| releases/ | Independently retained releases | Optional |
A ticket or decision record may satisfy multiple responsibilities. IWL indexes consequential decisions and links existing rationale. Branch state is not proof of deployment. Resolve exact refs and evidence.

Start with existing code/tests/docs and core memory responsibilities. Roadmap, tickets and specifications are optional for A, useful as shared planning artifacts for B, and may be formalized for C. Separate audits, role contracts and release records only where justified; deployment safeguards apply whenever deployment is in scope.
