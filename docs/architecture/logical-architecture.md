---
title: Logical architecture
description: The seven logical responsibilities of the Spec Kitty ecosystem, what each owns and does not own, and how they relate.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Explanation
tags: [boundaries, responsibilities, intended-architecture]
related:
  - architecture/coordination-semantics
  - architecture/invariants
  - adr/0002-founding-logical-architecture
sidebar:
  order: 3
---

# Logical architecture

> [!NOTE]
> **Perspective: intended architecture, proposed.** Elaborates the
> [founding sources](../context/founding-sources.md): the brief's
> [logical responsibilities](../context/inception-brief.md#logical-responsibilities)
> and the dossier's
> [section 03](../context/inception-dossier.md#03-logical-architecture). The page is `draft`. It
> becomes approved only by its own approval marker
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §2).
> Accepting [ADR-0002](../adr/0002-founding-logical-architecture.md) would
> accept that decision, not approve this page.

These are **logical** boundaries. They are not packages, repositories, processes
or deployment units. Several responsibilities may ship together, and one may be
split across deliverables: distribution unity does not require implementation
unity. Packaging and deployment are an open decision
([D-11](../plans/open-decisions.md#d-11-packaging-and-deployment)).

## The seven responsibilities

| Responsibility | Purpose | Does not own |
|---|---|---|
| **Mission Engine** | Coordinates work, interprets configured lifecycles, and evaluates progression and fulfilment. | Application-domain knowledge: mission types, state names, phases or a fixed hierarchy. The authoritative record of progression. |
| **Charter** | Defines the applicable governance, doctrine, mission types, lifecycle definitions, guards and executable assets. Determines *what applies*. | Interpretation of lifecycles at run time; execution. |
| **Events** | Provides the authoritative event history, communication contracts, projections and state readouts. | Deciding whether progression is allowed. |
| **Workspace Infrastructure** | Supplies configurable persistence, isolation, versioning and integration mechanics. Git is the reference provider. | Coordination semantics. Git is not an intrinsic domain requirement. |
| **Harness Adaptation** | Translates applicable instructions and capabilities into supported, harness-native forms. Determines *how to express it*. | Deciding what applies; executing it. |
| **Execution Providers** | Perform delegated work and report outcomes within their capabilities and authorisation. | Authority to advance state: an outcome is evidence. |
| **Presentation** | Exposes context, intent, progress, decisions and interaction. Chooses terminology and visible hierarchy. | A competing domain model or authoritative state. |

## How they relate

Presentation submits intent to the Mission Engine and reads readouts from
Events. Charter supplies the applicable definitions, and the engine interprets
them. Events records authoritative progression and mediates execution requests
and outcomes. Execution Providers perform the work, using instructions that
Harness Adaptation has put into their native form. Workspace Infrastructure
provides persistence and integration to the participants that need them.
Wayfinder supplies design-time expectations to every responsibility and makes no
runtime calls.

```mermaid
flowchart TB
    WF["Wayfinder<br/>(design time only)"]
    subgraph SK["Spec Kitty: seven logical responsibilities"]
        P["Presentation"]
        ME["Mission Engine"]
        CH["Charter"]
        EV["Events"]
        HA["Harness Adaptation"]
        EP["Execution Providers"]
        WI["Workspace Infrastructure"]
    end

    WF -. "expectations to every responsibility,<br/>no runtime calls" .-> SK
    P -- "submits intent" --> ME
    EV -- "readouts" --> P
    CH -- "applicable definitions" --> ME
    ME -- "records progression,<br/>issues requests" --> EV
    EV -- "correlated outcomes" --> ME
    EV -- "execution requests" --> EP
    EP -- "outcomes" --> EV
    CH -- "applicable guidance" --> HA
    HA -- "harness-native instructions" --> EP
    WI -. "persistence, isolation, versioning, integration<br/>(which participant uses which: open)" .- EV
    WI -.- EP
```

The diagram shows logical flows. It prescribes no transport, broker, process
boundary or call direction at the level of code. The founding direction does not
say which participants use which workspace capability; the dotted edges to
Workspace Infrastructure mark that open point, including where the event record
is stored ([D-09](../plans/open-decisions.md#d-09-ledger-and-artefact-storage)).

## Separations the boundaries protect

- **What applies, how it is expressed, who executes.** Charter determines what
  guidance applies; Harness Adaptation determines how to express it; the harness
  or provider executes it.
- **Four questions about execution.** What a contract can express, what a
  provider supports, what a deployment permits and what governance authorises
  are answered separately ([INV-07](./invariants.md#inv-07-four-separate-questions-about-execution)).
  The four-way split is the
  [inception brief](../context/inception-brief.md#coordination-semantics)'s;
  the dossier also separates four, with slightly different names (see INV-07).
- **Record and view.** Events holds the authoritative record; readouts and
  projections are derived ([INV-03](./invariants.md#inv-03-progression-is-authoritative-in-the-event-model)).
- **Artefact, persistence, workspace.** What an artefact means, where it is
  stored and how the workspace isolates and integrates it are separate concerns.
  Mission planning artefacts are not operational state.

## Authority over contracts

Each responsibility's contracts belong to the component that implements it, in
that component's repository. Wayfinder records ecosystem-level expectations and
their allocation; it does not own or restate component contracts. Which
repository implements which responsibility today is historical implementation
evidence, held outside Wayfinder and not part of this design
([historical implementation evidence](./observed-implementation.md)).
