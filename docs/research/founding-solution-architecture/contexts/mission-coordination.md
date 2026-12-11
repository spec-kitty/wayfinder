---
title: Mission Coordination (candidate canvas)
description: A worked candidate bounded context canvas for Mission Coordination, transcribed from the Architect's proposal, with every field the proposal leaves empty marked as such.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Reference
tags: [research, historical-record, bounded-context-canvas, mission-coordination]
related:
  - research
  - research/founding-solution-architecture/contexts
  - handbook/bounded-context-canvas-template
  - research/founding-solution-architecture/domain-decomposition
  - context/strategic-domain-proposal
  - plans/strategic-design-conflicts
  - plans/open-decisions
  - adr/0001-architectural-authority-and-knowledge-lifecycle
---

# Mission Coordination (candidate canvas)

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [architecture
> overview](../../../architecture/README.md); what replaced this page: the
> [boundary of the candidate
> realisation](../../../architecture/candidate-realisations.md#its-boundary).
> Only this note, the frontmatter and link targets have changed, and the pages
> it links to have been rewritten since.

*View: bounded contexts.*

> [!NOTE]
> Mission Coordination is the candidate bounded context for coordinating work:
> the boundary inside which a Mission's current state, its transitions and its
> progression have one meaning. It is the only canvas drafted so far.
>
> *View: bounded contexts.*
>
> The canvas follows the [canvas template](../../../handbook/bounded-context-canvas-template.md) and is transcribed
> from section 5 of the Architect and their adviser's
> [proposal of 2026-11-29](../../../context/strategic-domain-proposal.md). Where the
> proposal gives no wording, the field says so. Three points to read it with:
>
> - Mission Coordination is the candidate bounded context that covers the
>   [Mission Engine](../../../architecture/logical-architecture.md#the-responsibilities),
>   which is the logical responsibility. A bounded context and a logical
>   responsibility are not the same thing (ruling C-07 in the Architect's
>   [response](../../../context/architect-response-2026-11-29-strategic-design.md)).
> - The canvas lists progression among its owned concepts, while the Mission
>   Engine does not own the authoritative record of progression. Which kind of
>   ownership "owned concepts" denotes is open
>   ([C-09](../../../plans/strategic-design-conflicts.md#c-09-what-the-canvas-owns-against-the-mission-engine-row)).
> - The current value of a lifecycle state belongs semantically to
>   coordination. This establishes no physical data ownership (ruling C-25).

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
| Transition | [Glossary](../../../context/glossary.md#coordination) |
| Pending transition | Named, not defined |
| Progression | [Glossary](../../../context/glossary.md#coordination) (see [C-09](../../../plans/strategic-design-conflicts.md#c-09-what-the-canvas-owns-against-the-mission-engine-row)) |
| Child mission | [Glossary](../../../context/glossary.md#coordination) (entry "Child Mission") |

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

- [Strategic domain proposal](../../../context/strategic-domain-proposal.md), section 5 (source record).
- [Domain decomposition](../domain-decomposition.md), the candidate subdomains this canvas is read against.
- [Architect's response](../../../context/architect-response-2026-11-29-strategic-design.md), section 3, ruling C-25: declared lifecycle states and their meanings belong to work definition; the current state of a running Mission belongs semantically to coordination; this does not establish physical data ownership or persistence arrangements. It is consistent with the glossary and the Mission Engine row, which place state names with the Mission definition; this page does not equate the work definition subdomain with the Mission definition.
- [Remaining uncertainties](../../../plans/strategic-design-conflicts.md), in particular [C-09](../../../plans/strategic-design-conflicts.md#c-09-what-the-canvas-owns-against-the-mission-engine-row), not from the proposal: whether Mission Coordination owns fulfilment, and how its "progression" relates to the authoritative record that INV-03 places in the event model.
- [Open decisions](../../../plans/open-decisions.md), in particular [D-06](../../../plans/open-decisions.md#left-to-solution-design), [D-07](../../../plans/open-decisions.md#recipes-and-binding-governance-in-charter) and [D-08](../../../plans/open-decisions.md#left-to-solution-design), which overlap the open design questions above (recursive delegation, definition versioning, pending execution semantics and recovery).
- [ADR-0001](../../../adr/0001-architectural-authority-and-knowledge-lifecycle.md), the approval model.
