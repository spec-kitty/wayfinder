---
okf_version: "0.2"
title: Architecture
description: The intended architecture of Spec Kitty in three views, the outstanding decisions, the five kinds of statement, the assurance registers and pointers to evidence.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Hub
agent:
  priority: 0.9
---

# Architecture

*View: index of the architectural views.*

These pages propose the intended architecture of Spec Kitty. They describe
the architecture as currently understood, with each statement's standing.
They do not describe the code as built; evidence about existing
implementations is under
[research](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md).
How the understanding developed is kept apart, in source records and
reconciliation records ([reading path](../README.md#current-understanding-and-its-history)).
Which pages are approved is stated once, under [status](../README.md#status).

The architecture is described in three **views**: the domain decomposition
(problem space), bounded contexts (semantic boundaries) and the logical
architecture (solution space). The views can be traced to one another, but
they do not match one to one. Each page names its view in its opening lines.

The list below is a reading order: problem before solution, and current
understanding before the records of how it was reached. The site's sidebar
uses the same groups.

## Problem space

*View: domain decomposition.*

- [Domain architecture](./domain/README.md): the current candidate view of
  the problem space, collaborative work coordination. It covers strategic and
  operational coordination, the organisational and Charter domains, the
  existing domain concerns, and how Undertakings are coordinated and carried
  out: Objectives and Undertakings, coordination arrangements, contextual
  governance, Work Packages and attempts, proportionate traceability, and
  placement and lifetimes. Its own hub lists its pages and gives the current
  direction in brief.
- [Domain language](./domain-language.md): which concept belongs to which
  candidate subdomain, and the words that carry more than one sense. Meanings
  stay in the [glossary](../context/glossary.md).
- [Strategic domain decomposition](./domain-decomposition.md): the ten
  candidate subdomains of 29 November 2026 and their classifications, kept as
  the proposal supplied them. The domain architecture was reconciled from
  them; [reconciliation](./domain/reconciliation.md) says what was kept,
  refined and moved. Neither view is ratified.

The Architect decided on 11 December 2026 what an Undertaking is: the
pursuit of an objective within an established scope, identifiable and
referenceable
([undertakings and coordination](./domain/undertakings-and-coordination.md#the-established-direction)).

**Outstanding decisions.** The decision topics still open are kept as one
[architectural worklist](./domain/untangled-kitty-reconciliation.md#architectural-worklist),
on the Untangled Kitty reconciliation. Today it holds: accountability and
authority; arrangement semantics; shared Work Package properties and
lifecycle; allocation and participation; guarantees and independent
lifetimes; history authority; governance contexts; governance failure and
exceptions; vocabulary; the scope of the methodology; and, left to a
capability assessment, domain placement. The Architect and collaborators
continue to explore them. A topic being open holds nothing up: the same page
says
[which findings of an assessment would depend on which open interpretation](./domain/untangled-kitty-reconciliation.md#findings-that-depend-on-an-unresolved-interpretation).
That page also keeps the record of how the 11 December design was reconciled
with the earlier pages.

## Five kinds of statement

The pages keep five kinds of statement apart. The Architect's
[baseline instruction](../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#3-prepare-pr-26-for-landing)
of 11 December 2026 names them. A statement's mark says which kind it is.

| Kind | How it is marked | Where it lives |
|---|---|---|
| **Established architectural direction** | **Decision (Architect)**, **Direction**, **Approved direction**, **Architect's direction (2026-12-11)**, **Confirmed**, or an accepted decision record; on the register, the standings **Settled, to reconcile** and **Sufficiently resolved**. Direction guides the work; only an accepted record is ratified ([status](../README.md#status)). A statement of the first commission stays open to the challenge its section 17 asks for ([marks](./domain/untangled-kitty-reconciliation.md#marks)). | The accepted [decision records](../adr/README.md). The [direction in brief](./domain/README.md#undertakings-and-their-coordination) on the domain hub and the [current understanding](./domain/untangled-kitty-reconciliation.md#current-understanding) on the register. The [rulings](../plans/strategic-design-conflicts.md). |
| **Candidate design propositions and acceptance criteria** | **Candidate**, **Proposed here**, **Supported consequence**, **Candidate interpretation**, or "agreed design direction and candidate criteria". | The domain, context and logical architecture pages, where so marked. The [acceptance material](../context/untangled-kitty-acceptance-material-2026-12-11.md): desiderata, invariants, journeys and their criteria. The registers under [assurance](#assurance). |
| **Open architectural decisions** | **Open**, with an identifier. **For the assessment** marks an open architectural question that the worklist leaves to a capability assessment to inform, such as [domain placement and boundaries](./domain/untangled-kitty-reconciliation.md#domain-placement-and-boundaries); it stays an architectural decision. | The [architectural worklist](./domain/untangled-kitty-reconciliation.md#architectural-worklist) (`UK-nn`), the [domain questions](./domain/questions.md) (`DA-nn`) and the [open decisions](../plans/open-decisions.md) (`D-nn`). |
| **Historical observations and investigation findings** | **Architect's report (not verified)**, research evidence, or a record. Evidence is cited by path and commit. It is never intended architecture. | [Research evidence](https://github.com/spec-kitty/wayfinder/tree/main/docs/research/), including Operation Switchyard, and [historical implementation evidence](./observed-implementation.md). How the understanding developed: the [source records](../context/founding-sources.md), the [record of the first pass](./domain/untangled-kitty-reconciliation.md#record-of-the-first-pass) and the [critical review](./domain/untangled-kitty-critical-review.md), which keeps the reviewers' challenges. |
| **Implementation questions** | Questions about how something is realised. Left unanswered on purpose, and said to be so. Wayfinder decides no implementation. | Each component's own repository. Here, only where a page meets one: the candidate realisations on [capabilities and realisations](./domain/capabilities-and-realisations.md); Operation Switchyard's [simplification opportunities](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md#simplification-opportunities) and the items [AD-1 to AD-10](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md#decisions-put-to-the-architect-ad-1-to-ad-10) it puts to the Architect; and the parts of [D-05](../plans/open-decisions.md#d-05-allocation-and-verification-bindings) and [D-11](../plans/open-decisions.md#d-11-packaging-and-deployment) that concern binding and packaging. |

A reviewer's challenge does not move a statement from one kind to another.
It is kept beside the statement it challenges.

## Semantic boundaries

*View: bounded contexts.*

- [Bounded contexts](./contexts/README.md): what a canvas is, the context map
  and the canvas template.
- [Mission Coordination](./contexts/mission-coordination.md): the one
  candidate canvas so far. It was drawn on 29 November, before Undertaking
  was named; whether its boundary is one coordination arrangement or all
  operational coordination is open
  ([DA-16](./domain/questions.md#da-16-the-canvas-and-operational-coordination)).

## Solution space

*View: logical architecture.*

- [Logical architecture](./logical-architecture.md): the seven logical
  responsibilities and how they relate, a second picture drawn from the
  Mission Engine's side, and the direction of adaptation between the
  publisher of a contract and its consumers.
- [Charter](./charter.md): one overview of the Charter responsibility: what
  it is for, what it holds, who uses it and what is still open.
- [Domain-to-responsibility mapping](./domain-responsibility-mapping.md):
  which domain concerns each responsibility helps to address. Illustrative,
  not an allocation.
- [Coordination semantics](./coordination-semantics.md): the generic engine,
  event-mediated execution and recursive composition.

## Assurance

The registers of the logical architecture, listed apart from its
explanations. Each register entry has a stable identifier. One page holds each kind; other
pages link to it.

- [Quality attributes](./quality-attributes.md): `QA-01` to `QA-13`.
- [Architectural invariants](./invariants.md): `INV-01` to `INV-13`. The
  semantic invariants of 11 December on
  [placement and lifetimes](./domain/placement-and-lifetimes.md) are a
  separate, candidate set, and some INV entries predate that direction: for
  example, how far [INV-03](./invariants.md#inv-03-progression-is-authoritative-in-the-event-model)'s
  authoritative event record holds is open
  ([UK-10](./domain/untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)).
- [Acceptance scenarios](./acceptance-scenarios.md): `AS-01` to `AS-10`.
- [Architectural assurance and effective human governance](./assurance.md):
  how the registers connect, from quality attribute to evidence bound to a
  revision, and the Airlock Problem: consent asked for without an
  intelligible choice. An explanation, not a register. Its
  [traceability chain](./assurance.md#the-traceability-chain) is the picture
  of how the registers fit together.

## Evidence

Evidence about existing implementations. It is not architecture.

- [Historical implementation evidence](./observed-implementation.md): where
  the architecture-recovery investigation's observations live, outside
  Wayfinder.
- [Research evidence](https://github.com/spec-kitty/wayfinder/tree/main/docs/research/):
  the research collection. It is kept in the repository and is not published
  on the site, so this link leaves the site. It is evidence, kept apart from
  guidance.
