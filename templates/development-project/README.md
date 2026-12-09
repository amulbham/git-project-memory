# Development project reference
Annotated reference, not a populated historical example. Adapt ../core/ templates. All placeholders are synthetic.

## A — One coding agent, successive sessions (default starting point)

Keep existing code, tests and documentation. Add only missing memory responsibilities: current state, consequential decisions and rationale, meaningful checkpoints, optional handoff. One agent may plan, implement and debug. Checkpoint before clearing context or moving to a compatible agent; verify committed state and account for local-only or uncommitted work.

## B — Separate planning and coding environments

Add shared approved plans, specifications or tickets when useful. Coding agent retrieves and reviews them against current code and scope; report conflicts before implementing. Both environments can resume independently. Formal sprints are optional.

## C — Governed multi-role development

The following illustrative structure is an advanced option, not a required default. Add differentiated roles, review evidence and release gates only where warranted.

```text
development-project/
  HANDOFF.md (optional)
  planner/
    STATE.md
    IWL.md
    checkpoints/
  planning/
    roadmap.md
    tickets/
    specifications/
    audits/
  src/
  tests/
  releases/ (optional)
```

The invariant memory responsibilities are identical to the research reference. STATE routes to current objective, accepted scope, blockers and next gate. IWL or equivalent records consequential design/product decisions. Checkpoints consolidate planning or delivery milestones. HANDOFF identifies roles, refs and authority.

Purpose-specific assets include roadmap, tickets, specifications, code, tests and audits. Tickets may also carry scoped authorization and decision rationale; reference rather than duplicate them. Separate planning, implementation and release authority where the project warrants it. Branch layout is a project choice; no automatic promotion or deployment.

Resume from correct refs and current records, verify external execution/deployment evidence when relevant, propose next action. Work within approved scope. Checkpoint decisions and verified outcomes, not merely claimed completion. See ASSET_MAP.md and WORKFLOW.md.

[Reference-specific adoption prompt](ADOPT.md).

[Annotated real-project case study](CASE_STUDY.md).
