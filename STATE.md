# Project state

> **Controlling terminology decision — 2026-12-05 (author approved):** SPS is the substrate-independent architectural concept. Git Project Memory (GPM) is the forward-looking name for the Git-backed methodology previously developed as Shared Project Memory (SPM). Historical Git-backed SPM references remain valid aliases; not all shared memory is GPM. Preserve historical records and canonical SPM v0.2. New documentation uses GPM, with evergreen/SPS.md, GPM.md, ARCHITECTURE.md, OPERATING_CYCLE.md and INITIALIZATION.md. Git preserves committed transitions, not complete Construction History or rationale. Planned owner-managed repository rename to git-project-memory; verify URL before updating links. This supersedes earlier prospective SPM naming. No release or private import authorized.


> **Approved direction — 2026-12-05:** Shared Project State (SPS) is the general architectural object: a persistent, addressable representation of current work, relevant developmental records and governing decisions, accessible to authorized participants across sessions. Shared Project Memory (SPM) is an architecture and operating methodology for constructing, maintaining and recovering SPS. The Git-backed reference is one realization. Add `evergreen/SPS.md` as the concise conceptual foundation before `evergreen/SPM.md`; five evergreen documents total. Blueprint approved; draft documentation next. No release or private-source import authorized.


Status: development; not a released reference implementation.
Objective: build an accessible reference for Shared Project Memory, with methodology, adaptable templates, curated worked examples and reusable prompts.
Current gate: review architecture and methodology before publishing examples.
Accepted direction: minimal, research and development templates; reference-guided initialization; Resume / Work / Checkpoint; human approval before consequential changes.
Next: propose document responsibilities and draft methodology for review.
Limits: no private source material, credentials or unreviewed history; no reliability claims before testing. Both branches are public.

## Documentation blueprint
See `docs/v0.1_SPM_Documentation_Blueprint.md`. Four evergreen documents, two annotated reference structures, one curated article example and prompt library. Next: review blueprint, then draft evergreen documents. No private material imported; release pending.
