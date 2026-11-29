---
title: Architectural elaboration
description: The order of architectural elaboration, from domain decomposition to assurance, as design dependencies and priorities, not phase gates.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Plan
kind: Planning
tags: [elaboration, priorities]
sidebar:
  order: 1
related:
  - ref: context/strategic-domain-proposal
    note: Section 7 gives this model.
  - ref: context/architect-rulings-2026-11-29
    note: Section 4 gave the earlier five-step model and its priorities.
  - plans/design-sessions
  - plans/strategic-design-conflicts
  - plans/open-decisions
  - plans/elaboration-inputs
  - architecture/domain-decomposition
  - architecture/coordination-semantics
  - architecture/quality-attributes
  - architecture/invariants
---

# Architectural elaboration

> [!NOTE]
> **Perspective: intended architecture, proposed.** A plan for the order in
> which it is elaborated. The model is the Architect's and Kira's: the diagram is
> the Mermaid source of section 7 of the
> [strategic domain decomposition proposal](../context/strategic-domain-proposal.md),
> used exactly, as the
> [assignment](../context/strategic-domain-design-brief.md) (item 4) instructs.
> Following item 4, this page draws the seven-step model **in place of** the
> five-step model of the [rulings](../context/architect-rulings-2026-11-29.md) §4,
> given earlier the same day. Whether the seven-step model supersedes that ruling
> is for the Architect, as is what the new model leaves unsettled (conflict
> [C-02](./strategic-design-conflicts.md#c-02-the-shape-of-the-elaboration-model)).
> The page is `draft` until it is approved under
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).

Wayfinder develops the intended architecture through progressive elaboration of
its semantics, responsibilities, contracts and guarantees. Architectural
development begins with understanding the problem and establishing the meaning
of coordination. Responsibility allocation and implementation decisions follow
from that understanding and do not define it.

```mermaid
flowchart TD
    DOM["Domain decomposition<br/>Concerns and ubiquitous language"]
    DEF["Mission definition<br/>Configurable lifecycles and contracts"]
    SEM["Coordination semantics<br/>Transitions, guards, actions and evidence"]
    EXE["Execution and outcomes<br/>Delegation, events and recovery"]
    CTX["Context boundaries<br/>Models, authority and collaboration"]
    LOG["Responsibility allocation<br/>Logical architecture and contracts"]
    ASS["Architectural assurance<br/>Invariants and observable acceptance"]
    DOM --> DEF
    DOM --> CTX
    DEF --> SEM
    SEM --> EXE
    SEM --> CTX
    EXE --> CTX
    CTX --> LOG
    LOG --> ASS
    ASS -. Refine .-> DOM
    ASS -. Refine .-> SEM
```

Solid arrows are primary design dependencies. Dashed arrows are feedback.
Principles, quality attributes and established invariants guide all activities;
the diagram does not draw them, because a guidance node would add edges to the
supplied source.

## How to read it

- **Design dependencies and priorities, not phase gates.** "This is a design
  dependency and prioritisation model, not a mandatory phase-gated process."
  Work may proceed iteratively, and a discovery in one area may inform another.
- **Assurance informs earlier design; it is not postponed until the end.** The
  two "Refine" edges return from assurance to domain decomposition and to
  coordination semantics.
- **Guidance runs throughout.** The [principles](../context/principles.md),
  the candidate [quality attributes](../architecture/quality-attributes.md) and
  the [invariants](../architecture/invariants.md) inform every step.
- **Context boundaries have three inputs.** They follow from domain
  decomposition directly, and from coordination semantics and from execution and
  outcomes. Which boundaries can be drawn early is design session question
  [P.7](./design-sessions.md#questions-the-proposal-raises).
- **Incompleteness is permissible. False claims of completeness are not.**
  Draft knowledge is expected to change as understanding develops.

## Where each step lives today

| Step | Pages | Open decisions | Design sessions |
|---|---|---|---|
| Domain decomposition | [domain decomposition](../architecture/domain-decomposition.md), [domain language](../architecture/domain-language.md) | None yet ([C-14](./strategic-design-conflicts.md#c-14-decision-entries-for-the-new-steps)) | [1](./design-sessions.md#session-1-what-a-mission-is), [P](./design-sessions.md#questions-the-proposal-raises) |
| Mission definition | [coordination semantics](../architecture/coordination-semantics.md) | [D-06](./open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment), [D-07](./open-decisions.md#d-07-definition-revision-binding) | [2](./design-sessions.md#session-2-lifecycle-definitions) |
| Coordination semantics | [coordination semantics](../architecture/coordination-semantics.md) | D-06, D-07, [D-08](./open-decisions.md#d-08-transition-request-and-outcome-contract) | [3](./design-sessions.md#session-3-coordination-semantics), [5](./design-sessions.md#session-5-authority) |
| Execution and outcomes | [coordination semantics](../architecture/coordination-semantics.md) | D-08, [D-09](./open-decisions.md#d-09-ledger-and-artefact-storage) | [4](./design-sessions.md#session-4-execution-outcomes), [6](./design-sessions.md#session-6-recursion) |
| Context boundaries | [bounded contexts](../architecture/contexts/README.md), with the candidate [Mission Coordination canvas](../architecture/contexts/mission-coordination.md) | None yet (C-14) | [7](./design-sessions.md#session-7-context-boundaries) |
| Responsibility allocation | [logical architecture](../architecture/logical-architecture.md), [domain-to-responsibility mapping](../architecture/domain-responsibility-mapping.md) (illustrative) | [D-05](./open-decisions.md#d-05-allocation-and-verification-bindings), [D-11](./open-decisions.md#d-11-packaging-and-deployment) (C-14) | |
| Architectural assurance | [invariants](../architecture/invariants.md), [acceptance scenarios](../architecture/acceptance-scenarios.md) | [D-04](./open-decisions.md#d-04-ratification-of-expectations) | |

The design sessions are listed where their questions mostly bear; a session's
questions often reach more than one step. The
[conflicts](./strategic-design-conflicts.md) between the proposal and the earlier
pages are open for the Architect.

The current priority is coordination semantics. D-06, D-07 and D-08 are to be
settled within one coherent coordination model, not one by one. The proposal
begins the design discussion with "What exactly is a Mission, independently of
the system that coordinates it?"; whether the priority stays as stated is
conflict [C-03](./strategic-design-conflicts.md#c-03-what-the-current-priority-is).

## Inputs from the inception review

The inception review made observations about design that is not done yet. They
are not defects. [Elaboration inputs](./elaboration-inputs.md) keeps them,
grouped by the five steps of the earlier model; whether to regroup them by the
seven is conflict
[C-18](./strategic-design-conflicts.md#c-18-elaboration-inputs-are-grouped-by-five-steps).
