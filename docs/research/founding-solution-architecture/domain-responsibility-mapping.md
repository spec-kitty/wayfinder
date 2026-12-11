---
title: Domain-to-responsibility mapping
description: The illustrative mapping of the candidate subdomains' domain concerns to the seven logical responsibilities, from the proposal of 2026-11-29. Not an allocation.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, strategic-design, traceability]
related:
  - research
  - context/strategic-domain-proposal
  - research/founding-solution-architecture/domain-decomposition
  - architecture/logical-architecture
  - plans/architectural-elaboration
  - ref: plans/open-decisions
    note: D-05 holds allocation and verification bindings, which this page does not decide.
  - ref: plans/strategic-design-conflicts
    note: The Architect's rulings applied here, and the uncertainties that remain.
---

# Domain-to-responsibility mapping

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [architecture
> overview](../../architecture/README.md); what replaced this page: the
> [logical
> architecture](../../architecture/logical-architecture.md#the-responsibilities),
> which states the responsibilities against the domains. Only this note, the
> frontmatter and link targets have changed, and the pages it links to have
> been rewritten since.

This page shows which logical responsibilities help to address which candidate
subdomain. It relates the problem space to the solution space.

*View: traceability between the domain decomposition and the logical
architecture.*

The mapping is illustrative. It is not an allocation, which the Architect
reserves "for assigning architectural expectations to responsible solution
elements" (ruling C-06,
[response](../../context/architect-response-2026-11-29-strategic-design.md)
section 3). It is not a runtime dependency graph, and it establishes no
semantic ownership and no allocation to components (C-07). Allocation and its
verification bindings are open
([D-05](../../plans/open-decisions.md#left-to-solution-design)).
The mapping is section 4 of the Architect and their adviser's
[strategic domain decomposition proposal](../../context/strategic-domain-proposal.md)
of 2026-11-29. The candidate subdomains are on
[strategic domain decomposition](./domain-decomposition.md); the seven logical
responsibilities are on [logical architecture](../../architecture/logical-architecture.md).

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

Governance has arrows to both Charter and the Mission Engine. No page yet says
what the engine's share of governance is.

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
