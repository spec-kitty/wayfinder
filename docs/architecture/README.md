---
okf_version: "0.2"
title: Architecture
description: The candidate strategic design views, the founding logical architecture of Spec Kitty, its candidate assurance registers, and the observed implementation.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Hub
agent:
  priority: 0.9
---

# Architecture

> [!NOTE]
> Doc Kitty places the present design here. The owner selected the description
> in the [inception dossier](../context/inception-dossier.md) as Wayfinder's
> founding baseline; the dossier adds that detailed designs "remain subject to
> explicit approval". Selecting a source is not approving these pages. They
> elaborate the [founding sources](../context/founding-sources.md) and are
> **proposals** until the Architect approves each one: not an approved current
> architecture and not a description of the code as built. The code as built
> appears only on the [observed implementation](./observed-implementation.md)
> page. The strategic design pages elaborate a later source record, the
> [strategic domain decomposition proposal](../context/strategic-domain-proposal.md)
> ("Draft — not ratified"), whose standing beside the founding sources is open
> ([C-05](../plans/strategic-design-conflicts.md#c-05-the-standing-of-the-proposal)).

The strategic design views are new and every one is a **candidate**. The
proposal of 2026-11-29 distinguishes three "perspectives": the domain decomposition
(problem space), bounded contexts (semantic boundaries) and the logical
architecture (solution space). They are traceable to one another but not one to
one; their home is [strategic domain decomposition](./domain-decomposition.md),
and what to call them is conflict
[C-01](../plans/strategic-design-conflicts.md#c-01-perspective-names-two-different-triples).

The list below is a reading order: problem before solution, and names before the
pages that use them. It is not the order of
[architectural elaboration](../plans/architectural-elaboration.md).

## Problem space (candidates)

- [Strategic domain decomposition](./domain-decomposition.md) — what the
  overarching domain is, the ten candidate domains and their candidate
  classifications.
- [Domain language](./domain-language.md) — which concept belongs to which
  candidate domain, and how concepts relate. Meanings stay in the
  [glossary](../context/glossary.md).

## Semantic boundaries (candidates)

- [Bounded contexts](./contexts/README.md) — what a canvas is, the context map
  and the canvas template.
- [Mission Coordination](./contexts/mission-coordination.md) — the one candidate
  canvas, a worked candidate example from the proposal.

## Solution space

- [Logical architecture](./logical-architecture.md) — the seven logical
  responsibilities and how they relate.
- [Domain-to-responsibility mapping](./domain-responsibility-mapping.md) — which
  candidate domain each responsibility helps address. Illustrative, not an
  allocation.
- [Coordination semantics](./coordination-semantics.md) — the generic engine,
  event-mediated execution and recursive composition.

## Assurance registers (candidates)

Each register entry has a stable identifier. One page holds each kind; others
link to it.

- [Quality attributes](./quality-attributes.md) — `QA-01` to `QA-13`.
- [Architectural invariants](./invariants.md) — `INV-01` to `INV-13`.
- [Acceptance scenarios](./acceptance-scenarios.md) — `AS-01` to `AS-09`.

```mermaid
flowchart LR
    V["Vision and principles"] --> QA["Quality attributes<br/>QA-nn"]
    QA --> INV["Invariants<br/>INV-nn"]
    INV --> AS["Acceptance scenarios<br/>AS-nn"]
    AS --> R["Responsibility allocation"]
    R --> E["Verification evidence<br/>in component repositories"]
    E -. "informs" .-> V
```

## Evidence

- [Observed implementation](./observed-implementation.md) — what the
  architecture-recovery investigation found, set against the registers, and the
  provenance of its 41 inferred guarantees.
