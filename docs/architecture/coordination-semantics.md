---
title: Coordination semantics
description: How the Mission Engine interprets Charter-defined lifecycles, mediates execution through Events, and composes Missions recursively.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Explanation
tags: [mission-engine, events, charter, intended-architecture]
related:
  - architecture/logical-architecture
  - architecture/invariants
  - plans/open-decisions
sidebar:
  order: 5
---

# Coordination semantics

> [!NOTE]
> **Perspective: intended architecture, proposed.** Elaborates the
> [founding sources](../context/founding-sources.md): the brief's
> [coordination semantics](../context/inception-brief.md#coordination-semantics)
> and sections 04 to 06 of the
> [dossier](../context/inception-dossier.md#04-generic-coordination-and-recursive-composition).
> Open points link to [open decisions](../plans/open-decisions.md).
> No API, schema or message format is defined here; those belong to the
> component that owns each contract.

## A generic interpreter

The Mission Engine interprets configuration-defined state machines. Mission
lifecycles and work-package lifecycles are both configuration. The engine does
not intrinsically know:

- software-development phases;
- the names of lifecycle states;
- a predetermined hierarchy of projects, epics and tasks.

Charter determines the applicable Mission definition: lifecycle, transition
requirements, guards and assets. The nine-state software work-package lifecycle
is a reference configuration, not engine vocabulary.

The engine still needs stable interpretation and fulfilment semantics. The
dossier (section 04) names a **candidate** semantic floor: an initial state,
terminality, a fulfilled versus unfulfilled outcome, and pending transition
execution kept distinct from lifecycle state. Dependency satisfaction,
cancellation and child fulfilment are open
([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)).

Further distinctions the semantics keep:

- A failed verification is not an infrastructure failure.
- Side effects do not imply automatic rollback.
- Pending work does not require a blocked thread.
- Mission, work package, execution attempt and session are distinct identities.
  Principal and agent attribution are preserved.

## Event-mediated execution

Assets may express prompts, commands or other supported execution definitions.
Prompt templates stay thin: placeholder substitution and section aggregation,
not a second coordination engine.

A transition that needs work runs as follows:

```mermaid
sequenceDiagram
    autonumber
    actor A as Actor (human or agent)
    participant ME as Mission Engine
    participant CH as Charter
    participant EV as Events
    participant EP as Execution Provider

    A->>ME: Request progression
    ME->>CH: Which definition, guards, actions and evidence apply?
    CH-->>ME: Applicable definition
    ME->>EV: Record execution request
    EV-->>EP: Request (when an authorised provider takes it)
    EP->>EV: Correlated outcome, with origin and attribution
    EV-->>ME: Outcome as evidence
    ME->>ME: Evaluate evidence against guards
    alt Guards satisfied
        ME->>EV: Record progression
    else Refused
        ME-->>A: Refuse progression
    end
```

The diagram is logical: it names who decides and who records, not calls,
transports or process boundaries. Harness Adaptation, which puts the request into
the provider's native form, is left out for brevity.

Constraints on this interaction:

- **Event-mediated is not infrastructure.** It prescribes no new broker, queue,
  daemon or scheduler. Participants may work remotely, asynchronously or on
  demand.
- **Outcomes are evidence.** An executor's success does not by itself advance
  state; the engine decides against the definition
  ([INV-09](./invariants.md#inv-09-outcomes-are-evidence-not-authority)).
- **Refusal is explicit.** Semantics a provider or harness cannot support, or
  that governance does not authorise, are refused, not silently weakened
  ([INV-06](./invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly)).

Correlation, duplicate delivery, concurrency, durable requests, recovery,
cancellation, evidence validity, authorisation and definition versioning are
open contract questions
([D-08](../plans/open-decisions.md#d-08-transition-request-and-outcome-contract)).
Closed, software-specific state or topology enumerations are not to be frozen
into contracts in the meantime.

*Example.* A writing Mission may require spell-checking, formatting and delivery
validation before review. A failed check refuses progression rather than
bothering the reviewer. That is a lifecycle definition with guards, not a
writing-specific engine path.

## Recursive composition

A Mission decomposes intent into work packages and tasks. A work package may delegate its
fulfilment to a child Mission. The child's outcome becomes evidence for the
parent; how it does so, and how cycles are prevented, is open
([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)).

```mermaid
flowchart TB
    M1["Mission: product increment"] --> W1["Work package"]
    M1 --> W2["Work package"]
    W2 -- "delegates fulfilment" --> M2["Child Mission"]
    M2 --> W3["Work package"]
    M2 --> W4["Work package"]
    M2 -. "outcome as evidence" .-> W2
```

Campaigns, epics, increments and chapters are expressed by this one mechanism.
The engine introduces no special entity per organisational level. Restrictions
on hierarchy may be policy; terminology and visible depth are presentation
concerns. That policy is held by Charter: the founding sources name no holder,
and the Architect permitted naming Charter on 2026-11-29
([answer Q-13](../plans/open-decisions.md#questions-for-the-operator)). How cycles are prevented is open
([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)).

## Authoritative record

The authoritative record of Mission progression belongs to the event model.
Readouts, projections and documents such as Markdown status files are derived
views and must not become competing authoritative state stores. Presentation
consumes readouts without needing a domain model of its own; what a neutral
readout contains is open
([D-10](../plans/open-decisions.md#d-10-neutral-state-readout)).

## Workspace

Git is the reference workspace provider. It supplies versioning and multi-user
collaboration without building a distributed state-management system, and it
keeps decisions and development documentation near the code, which is
intentional. Committed and pushed artefacts remain a desired property.

Storage arrangements are configurable. Colocated files, separate refs and
separate repositories are candidates, not approved layouts
([D-09](../plans/open-decisions.md#d-09-ledger-and-artefact-storage)).
Integration and landing must preserve work and Mission integrity.
