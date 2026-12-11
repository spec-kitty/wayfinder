---
okf_version: "0.2"
title: Architecture
description: The intended architecture of Spec Kitty in three views, with the Charter overview, the assurance registers and pointers to reconciliation records and evidence.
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

How the 11 December design was reconciled with the earlier pages, and the
questions it leaves for the Architect, are on the
[Untangled Kitty reconciliation](./domain/untangled-kitty-reconciliation.md),
a record of change rather than a description of the architecture.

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
