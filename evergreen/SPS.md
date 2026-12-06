# Shared Project State (SPS)
Status: review draft v0.1

## Foundation
Shared Project State is the persistent, addressable representation of a project's current work, relevant developmental records and governing decisions, accessible to authorized participants across sessions.

The project, rather than a particular conversation, becomes the reference for continuation. Session context supports immediate work; maintained project state supports subsequent work. Neither replaces the other.

## What persists
A useful SPS answers four questions:
- Where are we? Current objective, status and next action.
- What has changed? Selected developmental records and current artifacts.
- Why? Relevant rationale, alternatives, evidence and constraints.
- What governs continuation? Accepted decisions, authority and unresolved issues.

These are responsibilities, not mandatory filenames. The amount of retained detail should reflect the project.

## Continuity by reference
A successor receives a project address and retrieves relevant records. It checks freshness, authority and gaps before proposing continuation. Access alone does not establish correct recovery or permission to modify state.

## Construction History
Construction History is the actual developmental process. Its retained records are necessarily selective. Two identical artifacts can provide different grounds for continuation if one retains relevant rationale and the other does not. Preserved reasoning can be examined and challenged; history is not proof of correctness.

## Realizations
Shared boards, documents, databases and repositories can realize SPS to different degrees. SPS is substrate-independent, not a requirement to use Git. [Git Project Memory](GPM.md) is a specific realization that deliberately uses versioned repository infrastructure.

## Boundaries
Persistence depends on retention and access. Shared state does not guarantee truth, complete history, model equivalence, safe concurrent writes or successful continuation. Human or explicitly delegated authority governs consequential changes.
