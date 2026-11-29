---
title: Architectural elaboration
description: The order of architectural elaboration, from mission definition and coordination semantics to allocation and assurance, as design dependencies, not phase gates.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Plan
kind: Planning
tags: [elaboration, priorities]
related:
  - ref: context/architect-rulings-2026-11-29
    note: Section 4 gives this model and its priorities.
  - plans/open-decisions
  - plans/elaboration-inputs
  - architecture/coordination-semantics
  - architecture/quality-attributes
  - architecture/invariants
  - ref: adr/0003-coordination-model
    note: The proposed coordination model for the first two steps.
---

# Architectural elaboration

> [!NOTE]
> **Perspective: intended architecture, proposed.** A plan for the order in
> which it is elaborated. The model is the Architect's: the diagram is the extended one
> given at the end of the
> [rulings of 2026-11-29](../context/architect-rulings-2026-11-29.md), and the
> prose summarises section 4 and the README text given there.
> The page is `draft` until it is approved under
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).

Wayfinder develops the intended architecture through progressive elaboration of
its semantics, responsibilities, contracts and guarantees. Architectural
development begins with understanding the problem and establishing the meaning
of coordination. Responsibility allocation and implementation decisions follow
from that understanding and do not define it.

```mermaid
flowchart TD
    Q["Architectural principles<br/>Quality attributes<br/>Established invariants"]

    subgraph EL["Progressive architectural elaboration"]
        direction TB
        MD["Mission definition<br/>Configurable lifecycles and contracts"]
        CS["Coordination semantics<br/>Transitions, guards, actions and evidence"]
        EO["Execution and outcomes<br/>Delegation, events and recovery"]
        RA["Responsibility allocation<br/>Ownership and boundary contracts"]
        AA["Architectural assurance<br/>Invariants and observable acceptance"]

        MD --> CS
        CS --> EO
        EO --> RA
        RA --> AA

        AA -. "Refine" .-> MD
    end

    Q -.-> MD
    Q -.-> CS
    Q -.-> EO
    Q -.-> RA
    Q -.-> AA
```

Solid arrows are primary design dependencies. Dashed arrows are architectural
guidance and feedback.

## How to read it

- **Design dependencies and priorities, not phase gates.** Work may proceed
  iteratively, and a discovery in one area may inform another.
- **Guidance runs throughout.** The [principles](../context/principles.md),
  the candidate [quality attributes](../architecture/quality-attributes.md) and
  the [invariants](../architecture/invariants.md) inform every step.
- **Incompleteness is permissible. False claims of completeness are not.**
  Draft knowledge is expected to change as understanding develops.

## Where each step lives today

| Step | Pages | Open decisions |
|---|---|---|
| Mission definition | [coordination semantics](../architecture/coordination-semantics.md), sections 1 and 6 | [D-07](./open-decisions.md#d-07-definition-revision-binding) |
| Coordination semantics | [coordination semantics](../architecture/coordination-semantics.md), sections 2 and 3 | [D-06](./open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment) |
| Execution and outcomes | [coordination semantics](../architecture/coordination-semantics.md), sections 4 and 5, as far as the model needs them | [D-08](./open-decisions.md#d-08-transition-request-and-outcome-contract), [D-09](./open-decisions.md#d-09-ledger-and-artefact-storage), [D-10](./open-decisions.md#d-10-neutral-state-readout) |
| Responsibility allocation | [logical architecture](../architecture/logical-architecture.md) | [D-05](./open-decisions.md#d-05-allocation-and-verification-bindings), [D-11](./open-decisions.md#d-11-packaging-and-deployment) |
| Architectural assurance | [invariants](../architecture/invariants.md), [acceptance scenarios](../architecture/acceptance-scenarios.md) | [D-04](./open-decisions.md#d-04-ratification-of-expectations) |

The first two steps now have a proposed model, and the third is reached as far
as coherence needs.
[ADR-0003](../adr/0003-coordination-model.md) proposes that model and, within
it, answers to D-06, D-07 and D-08 as three sub-decisions. It is *Proposed*:
the three decisions stay open until the Architect decides. The model lists
[what it does not cover](../architecture/coordination-semantics.md#what-the-model-does-not-cover),
and ADR-0003 lists its
[questions for the Architect](../adr/0003-coordination-model.md#questions-for-the-architect).

The next step in the order is responsibility allocation. The allocation
questions the model raises are kept in
[elaboration inputs](./elaboration-inputs.md#4-responsibility-allocation).

## Inputs from the inception review

The inception review made observations about design that is not done yet. They
are not defects. [Elaboration inputs](./elaboration-inputs.md) keeps them, grouped
by the five steps above, for whoever works on a step.
