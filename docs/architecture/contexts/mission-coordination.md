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
> proposal gives no wording, the field says so. The bounded contexts together
> form one of the three architectural views of the proposal, which calls them
> "perspectives"; a bounded context is not the same thing as a logical responsibility (rulings C-01 and C-07 in
> the Architect's [response](../../context/architect-response-2026-11-29-strategic-design.md)).
> Lifecycle state: its current value belongs semantically to coordination; this
> establishes no physical data ownership (C-25). Which kind of ownership a
> canvas's "owned concepts" denotes stays open
> ([C-09](../../plans/strategic-design-conflicts.md#c-09-what-the-canvas-owns-against-the-mission-engine-row)).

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
| Lifecycle state | Named, not defined. Sense: the current state of a running Mission (ruling C-25). |
| Transition | [Glossary](../../context/glossary.md#coordination) |
| Pending transition | Named, not defined |
| Progression | [Glossary](../../context/glossary.md#coordination) (see [C-09](../../plans/strategic-design-conflicts.md#c-09-what-the-canvas-owns-against-the-mission-engine-row)) |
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
- [Domain decomposition](../domain-decomposition.md), the candidate subdomains this canvas is read against.
- [Architect's response](../../context/architect-response-2026-11-29-strategic-design.md), section 3, ruling C-25: declared lifecycle states and their meanings belong to work definition; the current state of a running Mission belongs semantically to coordination; this does not establish physical data ownership or persistence arrangements. It is consistent with the glossary and the Mission Engine row, which place state names with the Mission definition; this page does not equate the work definition subdomain with the Mission definition.
- [Remaining uncertainties](../../plans/strategic-design-conflicts.md), in particular [C-09](../../plans/strategic-design-conflicts.md#c-09-what-the-canvas-owns-against-the-mission-engine-row), not from the proposal: whether Mission Coordination owns fulfilment, and how its "progression" relates to the authoritative record that INV-03 places in the event model.
- [Open decisions](../../plans/open-decisions.md), in particular [D-06](../../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment), [D-07](../../plans/open-decisions.md#d-07-definition-revision-binding) and [D-08](../../plans/open-decisions.md#d-08-transition-request-and-outcome-contract), which overlap the open design questions above (recursive delegation, definition versioning, pending execution semantics and recovery).
- [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md), the approval model that keeps this canvas a candidate.
