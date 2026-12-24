# Shared Project State (SPS)
Status: v0.3 reference for the v0.1.0 release candidate; formal behavioral validation incomplete.

## Foundation
Shared Project State is the persistent, addressable representation of a project's current work, relevant developmental records and governing decisions, accessible to authorized participants across sessions.

The project, rather than a particular conversation, becomes the reference for continuation. Session context supports immediate work; maintained project state supports subsequent work. Neither replaces the other.

## What persists
A useful SPS answers four questions:
- Where are we? Current objective, status and next action.
- What has changed? Selected developmental records and current artifacts.
- Why? Relevant rationale, alternatives, evidence and constraints.
- What governs continuation? Accepted decisions, authority and unresolved issues.

These are invariant memory responsibilities, not mandatory filenames. The work itself is purpose-dependent: a manuscript and its editorial artifacts, or a software project and its tickets, specifications and code. SPS includes both the current work (or authoritative references to it) and records that enable its continuation. The amount of retained detail should reflect the project.

## Continuity by reference
A successor receives a project address and retrieves relevant records. It checks freshness, authority and gaps before proposing continuation. Access alone does not establish correct recovery or permission to modify state.

## Construction History
Construction History is the actual developmental process. Its retained records are necessarily selective. Two identical artifacts can provide different grounds for continuation if one retains relevant rationale and the other does not. Preserved reasoning can be examined and challenged; history is not proof of correctness.

## Realizations
Shared boards, documents, databases and repositories can realize SPS to different degrees. SPS is substrate-independent, not a requirement to use Git. [Git Project Memory](GPM.md) is a specific realization that deliberately uses versioned repository infrastructure.

## Boundaries
Persistence depends on retention and access. Shared state does not guarantee truth, complete history, model equivalence, safe concurrent writes or successful continuation. Human or explicitly delegated authority governs consequential changes.

## Work-centered persistence
The persistent object is the evolving work itself: artifacts, selected developmental records, governing decisions and relationships between retained versions. Session recovery serves that work, rather than being the end in itself. Authorized projects can reference and evaluate one another's work without transferring intellectual authority. This capability is substrate-independent.
