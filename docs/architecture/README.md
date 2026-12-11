---
okf_version: "0.2"
title: Architecture
description: The intended architecture of Spec Kitty in three views, with the Charter overview, the assurance registers and a pointer to historical evidence.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Hub
agent:
  priority: 0.9
---

# Architecture

*View: index of the architectural views.*

These pages propose the intended architecture of Spec Kitty. They do not
describe the code as built; evidence about existing implementations is under
[research](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md). The domain decomposition and
bounded-context pages come from the Architect and their adviser's
[proposal of 2026-11-29](../context/strategic-domain-proposal.md). Which pages
are approved is stated once, under [status](../README.md#status).

The architecture is described in three **views**: the domain decomposition
(problem space), bounded contexts (semantic boundaries) and the logical
architecture (solution space). The views can be traced to one another, but
they do not match one to one. Each page names its view in its opening lines.

The list below is a reading order: problem before solution, and names before
the pages that use them. The site's sidebar follows it: the same groups, in
the same order.

## Problem space

*View: domain decomposition.* Two generations, in reading order. The order
says nothing about which is ratified or superseded; neither is.

The domain architecture of 7 December 2026:

- [Domain architecture](./domain/README.md): the candidate domain-level
  structural view, with strategic and operational coordination, the
  organisational and Charter domains, one breakdown page per domain, the
  material that runs across the domains, and the questions for the
  Architect. Its own hub lists its pages.

The design of 11 December 2026, added beside the domain architecture:

- [Untangled Kitty reconciliation](./domain/untangled-kitty-reconciliation.md):
  the hub for the pages on Undertakings and coordination arrangements,
  governance of the operational context, Work Packages and execution,
  decisions and operational history, and placement and lifetimes. The
  Undertaking and its separation from the coordination arrangement are the
  Architect's approved direction; the pages are drafts.

The decomposition of 29 November 2026:

- [Strategic domain decomposition](./domain-decomposition.md): the
  overarching domain, the ten candidate subdomains of 2026-11-29 and their
  classifications.
- [Domain language](./domain-language.md): which concept belongs to which
  candidate subdomain, and how concepts relate. Meanings stay in the
  [glossary](../context/glossary.md).

## Semantic boundaries

*View: bounded contexts.*

- [Bounded contexts](./contexts/README.md): what a canvas is, the context map
  and the canvas template.
- [Mission Coordination](./contexts/mission-coordination.md): the one
  candidate canvas so far.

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
- [Architectural invariants](./invariants.md): `INV-01` to `INV-13`.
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
