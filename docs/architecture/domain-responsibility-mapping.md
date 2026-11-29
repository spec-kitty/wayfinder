---
title: Domain-to-responsibility mapping
description: The illustrative mapping of the candidate domains to the seven logical responsibilities, from the strategic domain proposal of 2026-11-29. Not an approved allocation.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Explanation
tags: [strategic-design, traceability, candidate, intended-architecture]
related:
  - context/strategic-domain-proposal
  - architecture/domain-decomposition
  - architecture/logical-architecture
  - plans/architectural-elaboration
  - ref: plans/open-decisions
    note: D-05 holds allocation and verification bindings, which this page does not decide.
  - ref: plans/strategic-design-conflicts
    note: Conflicts the mapping raises, for the Architect.
sidebar:
  order: 4
---

# Domain-to-responsibility mapping

> [!NOTE]
> **Perspective: intended architecture, proposed.** Transcribes section 4 of the
> Architect and Kira's
> [strategic domain decomposition proposal](../context/strategic-domain-proposal.md)
> of 29 November 2026, "Draft — not ratified". The page is `draft`
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §2).

> [!IMPORTANT]
> **This mapping is illustrative.** It is not an approved allocation, and it is
> not a runtime dependency graph. Allocation proper is open:
> [D-05](../plans/open-decisions.md#d-05-allocation-and-verification-bindings),
> and the step "Responsibility allocation" of the
> [elaboration model](../plans/architectural-elaboration.md). The candidate
> domains are on [strategic domain decomposition](./domain-decomposition.md); the
> seven logical responsibilities are on
> [logical architecture](./logical-architecture.md), unchanged.

## The mapping

The diagram is the proposal's Mermaid source, exactly as supplied.

```mermaid
flowchart LR
    subgraph Problem["Problem space"]
        WC["Work coordination"]
        WD["Work definition"]
        GV["Governance"]
        CE["Collaborative execution"]
        CT["Work context"]
        OA["Operational awareness"]
    end
    subgraph Solution["Logical responsibilities"]
        ME["Mission Engine"]
        CH["Charter"]
        EV["Events"]
        HA["Harness Adaptation"]
        EX["Execution Providers"]
        WS["Workspace Infrastructure"]
        PR["Presentation"]
    end
    WC --> ME
    WD --> CH
    GV --> CH
    GV --> ME
    CE --> ME
    CE --> HA
    CE --> EX
    CE --> EV
    CT --> WS
    CT --> CH
    OA --> EV
    OA --> PR
```

Arrows indicate contributions to addressing a domain, not runtime dependencies or
data ownership. Harness Adaptation must not acquire progression authority merely
because it generates instructions. Events must not decide permitted transitions
merely because it maintains the ledger.

## The same mapping as a table

Derived from the diagram's arrows only. A mark means the diagram has an arrow
from the candidate domain (row) to the logical responsibility (column). Nothing
is added.

| Candidate domain | Mission Engine | Charter | Events | Harness Adaptation | Execution Providers | Workspace Infrastructure | Presentation |
|---|---|---|---|---|---|---|---|
| Work coordination | ✓ | | | | | | |
| Work definition | | ✓ | | | | | |
| Governance | ✓ | ✓ | | | | | |
| Collaborative execution | ✓ | | ✓ | ✓ | ✓ | | |
| Work context | | ✓ | | | | ✓ | |
| Operational awareness | | | ✓ | | | | ✓ |

## What the mapping does not show

These are observations of the diagram, not additions to it.

- The four Generic capability domains of the
  [candidate domain map](./domain-decomposition.md#candidate-domain-map)
  (Information persistence, Message transport, Version management, Execution
  infrastructure) have no arrows. The proposal does not say whether that is
  deliberate. It is listed on the [conflicts page](../plans/strategic-design-conflicts.md).
- The diagram does not show bounded contexts. Which candidate context addresses
  which candidate domain is not stated in the proposal.
