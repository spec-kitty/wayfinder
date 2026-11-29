---
title: Mission Coordination (candidate canvas)
description: A worked candidate bounded context canvas for Mission Coordination, transcribed from the Architect's proposal, with every field the proposal leaves empty marked as such.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Reference
tags: [bounded-context-canvas, mission-coordination, intended-architecture]
related:
  - architecture/contexts
  - architecture/contexts/template
  - architecture/domain-decomposition
  - context/strategic-domain-proposal
  - plans/strategic-design-conflicts
  - plans/open-decisions
  - adr/0001-architectural-authority-and-knowledge-lifecycle
sidebar:
  order: 1
---

# Mission Coordination (candidate canvas)

> [!NOTE]
> **Perspective: intended architecture, proposed.** A worked candidate example on
> the [canvas template](./template.md), transcribed from section 5 of the
> Architect and Kira's proposal of 29 November 2026 (draft, not ratified). It is
> not an established bounded context and not an approved allocation. Where the
> proposal gives no wording, the field says so. The proposal's three "perspectives"
> are not the three perspectives of ADR-0001 (conflict C-01 in
> [strategic design conflicts](../../plans/strategic-design-conflicts.md)).

## Purpose

Enable participants to progress towards a shared objective according to a defined lifecycle, without prescribing the nature of their work.

## Strategic classification

Core (candidate).

## Domain role

Coordination and progression.

## Owned concepts and ubiquitous language

| Concept | Meaning |
|---|---|
| Mission instance | Named, not defined |
| Lifecycle state | Named, not defined |
| Transition | [Glossary](../../context/glossary.md#coordination) |
| Pending transition | Named, not defined |
| Progression | [Glossary](../../context/glossary.md#coordination) (see open point C-09) |
| Child mission | [Glossary](../../context/glossary.md#coordination) (entry "Child Mission") |

## Decision authority

Determines whether and how a mission may progress according to its governing definition and available evidence.

## Inbound communication

| Message |
|---|
| Lifecycle definitions |
| Transition requests |
| Execution outcomes |
| Authorised interventions |
| *The proposal names no counterpart for these messages.* |

## Outbound communication

| Message |
|---|
| Execution requests |
| Progression decisions |
| State change events |
| Mission outcomes |
| *The proposal names no counterpart for these messages.* |

## Business rules and candidate guarantees

| Kind | Statement |
|---|---|
| Business rule | Not yet stated in the proposal. |
| Candidate guarantee | Domain-independent progression |
| Candidate guarantee | Governing lifecycle respected |
| Candidate guarantee | Recoverable mission state |
| Candidate guarantee | Consistent transition decisions |
| Candidate guarantee | No competing progression authority |

## Explicit exclusions and non-responsibilities

- Does not define domain-specific lifecycles.
- Does not execute domain tasks.
- Does not prescribe storage mechanisms.
- Does not own presentation.
- Does not interpret harness-specific instructions.

## Assumptions

Not yet stated in the proposal.

## Boundary verification and observable acceptance

Introduce an entirely new mission type without modifying the Mission Engine. Observable acceptance scenarios: not yet stated in the proposal.

## Open design questions

- Transition atomicity.
- Pending execution semantics.
- Guard evaluation boundaries.
- Definition versioning.
- Recursive delegation.
- Recovery.

## Related architectural decisions and source records

- [Strategic domain proposal](../../context/strategic-domain-proposal.md), section 5 (source record, draft, not ratified).
- [Domain decomposition](../domain-decomposition.md), the candidate domains this canvas is read against.
- [Strategic design conflicts](../../plans/strategic-design-conflicts.md), including C-01; [C-09](../../plans/strategic-design-conflicts.md#c-09-what-the-canvas-owns-against-the-mission-engine-row) and [C-25](../../plans/strategic-design-conflicts.md#c-25-lifecycle-state-ownership), not from the proposal: the canvas owns "progression" and "lifecycle state", while the glossary, the Mission Engine row and INV-03 place state names with the definition and the authoritative record of progression in the event model.
- [Open decisions](../../plans/open-decisions.md), in particular [D-06](../../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment), [D-07](../../plans/open-decisions.md#d-07-definition-revision-binding) and [D-08](../../plans/open-decisions.md#d-08-transition-request-and-outcome-contract), which overlap the open design questions above (recursive delegation, definition versioning, pending execution semantics and recovery).
- [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md), the approval model that keeps this canvas a candidate.
