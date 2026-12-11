---
title: Vision
description: Spec Kitty as a domain-agnostic system for coordinating and executing work, and Wayfinder as its design-time compass and living demonstration of OCDD.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Explanation
tags: [vision, scope, intended-architecture]
related:
  - context/principles
  - context/architect-response-2026-11-29-strategic-design
  - adr/0003-wayfinder-scope-authority-and-views
  - architecture/logical-architecture
  - adr/0002-founding-logical-architecture
  - context/methodology
---

# Vision

What Spec Kitty is for, and what Wayfinder does for it. The page draws on
the [founding sources](./founding-sources.md).

## Spec Kitty

Spec Kitty is a domain-agnostic system for effective work coordination and
execution. It lets humans and artificial intelligence work together towards
shared objectives under explicit governance.

Software development is one supported application. It does not define the
domain. Other domains **must** be expressible without changing the fundamental
coordination model. The sources name them differently and with different
strength:

| Source | Wording |
|---|---|
| [README](https://github.com/spec-kitty/wayfinder/blob/main/README.md#vision) | The architecture "should accommodate different domains, organisational structures, execution environments, and ways of working". |
| [Inception dossier](./inception-dossier.md#02-vision-and-design-principles) | "Writing, research, cooking, board games and organisational work should be expressible". |
| [Inception brief](./inception-brief.md#vision) | "research, writing, organisational work, and personal projects, must be expressible". |

The Architect ruled on 2026-11-29 that the brief's strength holds: they **must**
be expressible ([answer Q-09](../plans/open-decisions.md#settled-earlier)).

> **Coordinate through contracts. Collaborate through events. Specialise through
> configuration.**

The three clauses have an architectural reading:

| Clause | Reading | Elaborated in |
|---|---|---|
| Coordinate through contracts | Responsibilities interact through explicit contracts that the owning component controls | [Logical architecture](../architecture/logical-architecture.md) |
| Collaborate through events | Requests, outcomes and progression are communicated and recorded as events. Distributing events, keeping a durable history, holding current state and reconstructing it are different things; how far the record is authoritative and complete is open ([worklist](../plans/open-decisions.md#what-operational-history-is-authoritative-for); candidate [INV-03](../architecture/invariants.md#inv-03-derived-representations-do-not-compete-with-authoritative-information) makes it authoritative for progression) | [Candidate realisation](../architecture/candidate-realisations.md), [operational history, evidence and decisions](../architecture/domain/decisions-and-operational-history.md) |
| Specialise through configuration | Domains, lifecycles, guards and assets are configuration supplied by Charter, not code paths in the engine | [Candidate realisation](../architecture/candidate-realisations.md) |

## Wayfinder

Wayfinder is where the ecosystem keeps its architecture. It holds
architectural intent, quality attributes, invariants, acceptance criteria and the
allocation of expectations to components. It guides decisions without
constraining implementation more than a guarantee requires.

Wayfinder has two purposes. It is the **guiding architectural reference**,
and it is a **living demonstration** of Objective & Collaboration-Driven
Development (OCDD), the approved principal methodology by which the
architecture is developed ([methodology](./methodology.md)). OCDD's guiding
principle, "Be deliberate about intent. Be explicit about expectations. Be
flexible about execution.", sits beside the motto above and does not replace
it. The working reading is that the motto is about the product's
architecture and the guiding principle about how work is conducted; the
Architect has not confirmed it
([UK-43](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#uk-43-the-motto-and-the-guiding-principle)).

Wayfinder describes the architecture as currently understood. Earlier
formulations stay in source records as evidence of what was understood at
the time; they do not keep authority because they were kept.

**Scope.** The Architect ruled on 2026-11-29
([response](./architect-response-2026-11-29-strategic-design.md), section 4,
answering [D-03](../plans/open-decisions.md#settled-earlier)):

> Wayfinder describes the intended architecture, its quality attributes,
> invariants, guarantees, and design direction.
>
> It is not a repository for comprehensive descriptions of existing
> implementations.

Three kinds of knowledge are distinguished:

| Kind | Where it belongs |
|---|---|
| Ratified architectural intent currently in force | Wayfinder |
| Candidate architectural intent under development | Wayfinder |
| Historical observations and implementation evidence | Investigation records or the relevant component repositories. Wayfinder references them where useful for provenance or rationale, and keeps pertinent evidence apart from guidance under [research evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md#how-this-sits-with-adr-0003). |

The accepted [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md)
records this scope.

Wayfinder is a design-time capability:

- It is not a runtime dependency, a code-level dependency or a mandatory build
  dependency of any component.
- Component repositories keep authority over their own contracts and internal
  design.
- Expectations may be distributed to components with an identifier and revision
  provenance. Distribution alone grants no approval.

## Out of scope

The repository [README](https://github.com/spec-kitty/wayfinder/blob/main/README.md#scope) lists what Wayfinder does not aim
to become. The [inception dossier](./inception-dossier.md#02-vision-and-design-principles)
adds one item to that list: an operational ledger.

*A compass, not a railway track.*
