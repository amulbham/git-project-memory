# Initialize or adapt GPM
Status: v0.3 reference for the v0.1.0 release candidate; formal behavioral validation incomplete.

1. Inspect the target project read-only: objective, existing files, Git refs, roles, constraints, evidence and approval boundaries.
2. Identify which SPS responsibilities are already satisfied and where continuity gaps exist.
3. Separate invariant memory responsibilities from purpose-dependent assets. Inventory actual work products, their locations, authoritative versions and relationships. Select the smallest useful architecture. Propose STATE, working artifacts, a decision ledger (IWL or equivalent, standard responsibility) and checkpoints as needed. Add HANDOFF and specialized records only when useful. Map existing documents rather than duplicating them. A paper may use manuscript, outline and figures; a development project may use tickets, roadmap, code and tests. Do not impose a generic assets/ directory or research-specific records on an existing project.
4. Propose authority, branch strategy, decision capture and milestone cadence, including how to resolve conflicting records and protect private information.
5. Present exact paths, changes, rationale and unresolved questions for approval. No automatic scaffolding, migration, push or publication.
6. Initialize authorized records, preserving known provenance and explicitly marking unknown historical rationale. Verify readback.
7. Test a fresh session using the project reference: recover current objective, accepted decisions, reasons, unresolved issues and next authorized action. Record exact conditions and gaps. Test reversible writeback separately.

Research and development templates (../templates/research-project/README.md and ../templates/development-project/README.md) are draft reference structures, not mandatory layouts. The public worked example will be curated separately. No requirement for full private history or broad permissions. See ARCHITECTURE.md and OPERATING_CYCLE.md.

During asset mapping, identify living authoritative files, independently retained releases and any necessary parallel alternatives. Prefer native Git history over redundant versioned copies; preserve existing archives where required. Propose migration rather than deleting historical assets automatically.

Establish local shorthand and handoff/resume contracts during onboarding. Record the methodology reference used and local adaptations. Future sessions recover local state rather than loading the evergreen library again by default.

## Connected projects
Determine whether the project is standalone or part of an existing ecosystem. Identify related projects, shared assets, local authority and integration conventions. Reuse existing navigation and relationship maps where useful; propose a program hub only when coordination warrants it. Do not require a monorepo or universal branching policy.
