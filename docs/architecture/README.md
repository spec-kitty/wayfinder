---
okf_version: "0.2"
title: Architecture
description: The founding logical architecture of Spec Kitty, its candidate assurance registers, and the observed implementation it is compared with.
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
> page.

## Design

- [Logical architecture](./logical-architecture.md) — the seven logical
  responsibilities and how they relate.
- [Coordination semantics](./coordination-semantics.md) — the proposed
  coordination model: what a Mission definition holds, what a transition means,
  the semantic floor, execution and outcomes, and delegation
  ([ADR-0003](../adr/0003-coordination-model.md), *Proposed*).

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
