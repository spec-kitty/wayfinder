---
title: Architectural elaboration
description: The order of architectural elaboration, from domain decomposition to assurance, as design dependencies and priorities, not phase gates.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Plan
kind: Planning
tags: [elaboration, priorities]
sidebar:
  order: 1
related:
  - ref: context/strategic-domain-proposal
    note: Section 7 gives this model.
  - ref: context/architect-rulings-2026-11-29
    note: Section 4 gave the earlier five-step model, now superseded.
  - ref: context/architect-response-2026-11-29-strategic-design
    note: Rulings C-02, C-03 and C-18 on this model.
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
> The seven-step model **supersedes** the five-step model of the
> [rulings](../context/architect-rulings-2026-11-29.md) §4, given earlier the
> same day: "The revised seven-step architectural elaboration model supersedes
> the earlier five-step model." (ruling C-02,
> [response](../context/architect-response-2026-11-29-strategic-design.md) section 3).
> The page is `draft` until it is approved under
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).

The design handbook places this model in the wider design method:
[design from the problem](../handbook/design-from-the-problem.md).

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
"Principles, quality attributes, and established invariants remain cross-cutting
guidance, regardless of whether they are explicitly drawn." (ruling C-02). The
diagram does not draw them.

## How to read it

- **Design dependencies and priorities, not phase gates.** "This is a design
  dependency and prioritisation model, not a mandatory phase-gated process."
  Work may proceed iteratively, and a discovery in one area may inform another.
- **Assurance informs earlier design; it is not postponed until the end.** The
  two "Refine" edges return from assurance to domain decomposition and to
  coordination semantics.
- **Guidance runs throughout.** The [principles](../context/principles.md),
  the candidate [quality attributes](../architecture/quality-attributes.md) and
  the [invariants](../architecture/invariants.md) inform every step, drawn or
  not.
- **Context boundaries have three inputs.** They follow from domain
  decomposition directly, and from coordination semantics and from execution and
  outcomes. Which boundaries can be drawn early is a question in the
  [discussion companion](./design-sessions.md#questions-the-proposal-raises).
- **Incompleteness is permissible. False claims of completeness are not.**
  Draft knowledge is expected to change as understanding develops.

## Where each step lives today

| Step | Pages | Open decisions | Companion questions |
|---|---|---|---|
| Domain decomposition | [domain decomposition](../architecture/domain-decomposition.md), [domain language](../architecture/domain-language.md) | None | [1](./design-sessions.md#session-1-what-a-mission-is), [P](./design-sessions.md#questions-the-proposal-raises) |
| Mission definition | [coordination semantics](../architecture/coordination-semantics.md) | [D-06](./open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment), [D-07](./open-decisions.md#d-07-definition-revision-binding) | [2](./design-sessions.md#session-2-lifecycle-definitions) |
| Coordination semantics | [coordination semantics](../architecture/coordination-semantics.md) | D-06, D-07, [D-08](./open-decisions.md#d-08-transition-request-and-outcome-contract) | [3](./design-sessions.md#session-3-coordination-semantics), [5](./design-sessions.md#session-5-authority) |
| Execution and outcomes | [coordination semantics](../architecture/coordination-semantics.md) | D-08, [D-09](./open-decisions.md#d-09-ledger-and-artefact-storage) | [4](./design-sessions.md#session-4-execution-outcomes), [6](./design-sessions.md#session-6-recursion) |
| Context boundaries | [bounded contexts](../architecture/contexts/README.md), with the candidate [Mission Coordination canvas](../architecture/contexts/mission-coordination.md) | None | [7](./design-sessions.md#session-7-context-boundaries) |
| Responsibility allocation | [logical architecture](../architecture/logical-architecture.md), [domain-to-responsibility mapping](../architecture/domain-responsibility-mapping.md) (illustrative) | [D-05](./open-decisions.md#d-05-allocation-and-verification-bindings), [D-11](./open-decisions.md#d-11-packaging-and-deployment) | |
| Architectural assurance | [invariants](../architecture/invariants.md), [acceptance scenarios](../architecture/acceptance-scenarios.md) | [D-04](./open-decisions.md#d-04-ratification-of-expectations) | |

The companion's question groups are listed where their questions mostly bear;
a question often reaches more than one step, and one conceptual decision may
settle several. The domain decomposition and context boundaries have no decision
entries of their own; their open questions stay on their pages and in the
companion.

## Priorities

"Begin with domain decomposition and the meaning of a Mission, leading into
coordination semantics. These are design priorities and dependencies, not
mandatory sequential gates." (ruling C-03, [response](../context/architect-response-2026-11-29-strategic-design.md) section 3). The
first design session asks "What exactly is a Mission, independently of the
system that coordinates it?"
([discussion companion](./design-sessions.md#the-first-session)). The rulings
of the inception review ask to "Address D-06, D-07, and D-08 in the context of
a coherent coordination model rather than as isolated administrative decisions"
([rulings](../context/architect-rulings-2026-11-29.md#4-architectural-elaboration),
section 4).

## Inputs from the inception review

The inception review made observations about design that is not done yet. They
are not defects. [Elaboration inputs](./elaboration-inputs.md) keeps them as
historical review material, grouped by the five steps of the superseded model;
they are not regrouped, so that references to them keep working (ruling C-18:
"Preserve historical review material and avoid unnecessarily breaking existing
references").
