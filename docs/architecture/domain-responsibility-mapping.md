---
title: Domain-to-responsibility mapping
description: The illustrative mapping of candidate subdomain concerns to the seven logical responsibilities, from the strategic domain proposal of 2026-11-29. Not an allocation.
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
    note: The Architect's rulings applied here, and the uncertainties that remain.
sidebar:
  order: 4
---

# Domain-to-responsibility mapping

> [!NOTE]
> **Perspective: intended architecture, proposed.** Transcribes section 4 of the
> Architect and Kira's
> [strategic domain decomposition proposal](../context/strategic-domain-proposal.md)
> of 29 November 2026, "Draft — not ratified", an architectural design
> proposal. The page is `draft`
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §2).

> [!IMPORTANT]
> **This mapping is illustrative.** It is a domain-to-responsibility mapping:
> the relationship between problem-space concerns and logical responsibilities.
> It is not an allocation, which the Architect reserves "for assigning
> architectural expectations to responsible solution elements" (ruling C-06,
> [response](../context/architect-response-2026-11-29-strategic-design.md)
> section 3), and it is not a runtime dependency graph. It does not establish
> semantic ownership or concrete component allocation (C-07). Allocation and its
> verification bindings stay open under
> [D-05](../plans/open-decisions.md#d-05-allocation-and-verification-bindings)
> and the step "Responsibility allocation" of the
> [elaboration model](../plans/architectural-elaboration.md). The candidate
> subdomains are on [strategic domain decomposition](./domain-decomposition.md);
> the seven logical responsibilities are on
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

Derived from the diagram's arrows only. Each row lists the logical
responsibilities the diagram draws an arrow to from that candidate subdomain,
in the diagram's order. Nothing is added.

| Candidate subdomain | The diagram draws an arrow to |
|---|---|
| Work coordination | Mission Engine |
| Work definition | Charter |
| Governance | Charter, Mission Engine |
| Collaborative execution | Mission Engine, Harness Adaptation, Execution Providers, Events |
| Work context | Workspace Infrastructure, Charter |
| Operational awareness | Events, Presentation |

## What the mapping does not show

These are observations of the diagram, not additions to it.

- **The generic capabilities are deliberately not mapped.** The four Generic
  capability subdomains of the
  [candidate subdomain map](./domain-decomposition.md#candidate-subdomain-map)
  (Information persistence, Message transport, Version management, Execution
  infrastructure) have no arrows. The Architect ruled that mapping them "is
  unnecessary at this stage. Do not elaborate it merely for completeness."
  (C-15)
- **Bounded contexts are not shown.** Which candidate context addresses which
  candidate subdomain is not stated in the proposal. Bounded contexts and
  logical responsibilities are not interchangeable (C-07).
