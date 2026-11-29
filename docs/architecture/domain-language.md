---
title: Domain language
description: Which concept the strategic domain proposal places in which candidate domain, the relationships its sources state, and the words that carry more than one sense.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Reference
tags: [strategic-design, terminology, candidate, intended-architecture]
related:
  - context/glossary
  - context/strategic-domain-proposal
  - architecture/domain-decomposition
  - architecture/contexts/mission-coordination
  - ref: plans/design-sessions
    note: The semantic questions these lists raise.
  - ref: plans/strategic-design-conflicts
    note: Conflicts between the proposal's terms and existing pages.
sidebar:
  order: 2
---

# Domain language

> [!NOTE]
> **Perspective: intended architecture, proposed.** Organises the concepts named in
> the Architect and Kira's
> [strategic domain decomposition proposal](../context/strategic-domain-proposal.md)
> of 29 November 2026, "Draft — not ratified". This page holds **no
> definitions**. Meanings live only in the [glossary](../context/glossary.md). A
> concept the glossary defines under that exact term links to its glossary
> section; every other concept is marked "named, not defined". Nothing here
> decides a meaning, a membership or a boundary. The page is `draft`
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §2).

The glossary is written as tables, so a term has no anchor of its own. Links go
to the glossary section that holds the term.

The questions this page raises are on the
[design sessions](../plans/design-sessions.md) page. The conflicts with existing
pages are on the [conflicts page](../plans/strategic-design-conflicts.md).

## Concepts by candidate domain

From the proposal, section 3, "Primary concepts", in the proposal's order. The
candidate domains themselves are on
[strategic domain decomposition](./domain-decomposition.md). Section 2 of the
proposal lists a different set of concerns for the same domains; that page
records the difference.

| Candidate domain | Concept | In the glossary |
|---|---|---|
| Work coordination | Mission | [Mission](../context/glossary.md#coordination) |
| Work coordination | state | named, not defined |
| Work coordination | transition | [Transition](../context/glossary.md#coordination) |
| Work coordination | dependency | named, not defined |
| Work definition | Objective | named, not defined |
| Work definition | lifecycle | [Lifecycle](../context/glossary.md#coordination) |
| Work definition | task | named, not defined |
| Work definition | activity | named, not defined |
| Work definition | deliverable | named, not defined |
| Governance | Authority | named, not defined |
| Governance | policy | named, not defined |
| Governance | guard | [Guard](../context/glossary.md#coordination) |
| Governance | delegation | named, not defined |
| Collaborative execution | Participant | named, not defined |
| Collaborative execution | assignment | named, not defined |
| Collaborative execution | execution request | [Execution request](../context/glossary.md#execution) |
| Collaborative execution | outcome | [Outcome](../context/glossary.md#execution) |
| Work context | Artefact | named, not defined |
| Work context | resource | named, not defined |
| Work context | context | named, not defined |
| Work context | reference | named, not defined |
| Operational awareness | Progress | named, not defined |
| Operational awareness | evidence | [Evidence](../context/glossary.md#execution) |
| Operational awareness | impediment | named, not defined |
| Operational awareness | observation | named, not defined |

The four Generic capability domains (Information persistence, Message transport,
Version management, Execution infrastructure) have no primary concepts in the
proposal.

## Concepts of the candidate Mission Coordination context

From the proposal, section 5, "Owned concepts" of the worked candidate example
[Mission Coordination](./contexts/mission-coordination.md). The proposal does not
say which candidate domain this candidate context serves.

| Concept | In the glossary |
|---|---|
| Mission instance | named, not defined |
| lifecycle state | named, not defined |
| transition | [Transition](../context/glossary.md#coordination) |
| pending transition | named, not defined |
| progression | [Progression](../context/glossary.md#coordination) |
| child mission | [Child Mission](../context/glossary.md#coordination) |

The glossary has "Pending transition execution", not "pending transition". Whether
the two names mean one concept is a question for the design sessions.

## Relationships the sources state

Each edge below is stated in a source. None is inferred. A relationship that is
not stated is not drawn; such relationships are asked as questions on the
[design sessions](../plans/design-sessions.md) page.

### Between concepts, as the glossary states them

The edges come from the glossary entries Mission, Mission definition, Lifecycle,
Guard, Asset, Transition, Pending transition execution, Progression, Work package,
Child Mission, Outcome and Evidence. They are the glossary's statements, not the
proposal's; the proposal states no relationship between concepts.

```mermaid
flowchart LR
    MD["Mission definition"]
    M["Mission"]
    LC["Lifecycle"]
    GD["Guard"]
    AS["Asset"]
    TR["Transition"]
    ST["Lifecycle state"]
    PT["Pending transition execution"]
    PG["Progression"]
    WP["Work package"]
    CM["Child Mission"]
    OU["Outcome"]
    EV["Evidence"]

    M -- "is pursued under" --> MD
    MD -- "includes lifecycle definitions" --> LC
    MD -- "includes guards" --> GD
    MD -- "includes assets" --> AS
    TR -- "is a move between" --> ST
    TR -- "requires" --> GD
    GD -- "is evaluated against" --> EV
    PT -- "is a requested" --> TR
    PT -. "is distinct from" .- ST
    PG -- "is the sequence of a Mission's" --> TR
    WP -- "is inside" --> M
    WP -- "delegates fulfilment to" --> CM
    CM -- "is a" --> M
    CM -- "outcome is" --> EV
    OU -- "is" --> EV
```

The glossary does not say that an outcome answers an execution request, so no
edge joins them.

### Between the perspectives, as the proposal states them

```mermaid
flowchart TB
    OD["Collaborative work coordination<br/>(overarching domain)"]
    CD["Candidate domains<br/>core, supporting, generic capability"]
    PC["Primary concepts (section 3)"]
    AD["Application domain<br/>for example software development"]
    SM["Solution mechanisms<br/>Git, CLI, harnesses, event buses, services"]
    LR["Logical responsibilities (seven)"]
    BC["Bounded contexts (candidates)"]

    OD -- "decomposes into" --> CD
    CD -- "has" --> PC
    CD -. "may or may not correspond to, not one-to-one" .- BC
    BC -. "may or may not correspond to, not one-to-one" .- LR
    AD -. "is not intrinsic to" .- OD
    SM -. "is not intrinsic to" .- OD
```

The proposal states: the decomposition of the overarching domain; the
classifications; the primary concepts; that the mapping's arrows "indicate
contributions to addressing a domain, not runtime dependencies or data
ownership"; that the views are traceable "without imposing a one-to-one
relationship"; and that software development and the solution mechanisms are not
intrinsic. It does not state which candidate domain corresponds to which bounded
context. The arrows from six of the ten candidate domains to the logical
responsibilities are on
[domain-to-responsibility mapping](./domain-responsibility-mapping.md). No edge
joins candidate domains and logical responsibilities here: the proposal draws
its arrows from domain to responsibility and says they "indicate contributions to
addressing a domain", so which way a contribution runs is not drawn until the
Architect says (design session question
[P.6](../plans/design-sessions.md#questions-the-proposal-raises)).

## Words with more than one sense

Each sense is listed with where it is used. This page does not choose between
them. The questions are on the [design sessions](../plans/design-sessions.md)
page.

| Word | Senses, and where each is used |
|---|---|
| domain | (a) An application domain such as software development ([vision](../context/vision.md); proposal section 2). (b) The overarching domain, "collaborative work coordination" (proposal section 2). (c) A candidate domain, a row of the proposal's section 2. (d) A subdomain: the same rows in the proposal's section 3. (e) Domain knowledge the engine does not own ([logical architecture](./logical-architecture.md)). (f) A domain model: "a competing domain model" ([logical architecture](./logical-architecture.md)). (g) "Domain role", a canvas field (proposal section 5). |
| context | (a) The Context section of this site. (b) A bounded context. (c) Work context, a candidate domain, and "context", one of its primary concepts (proposal section 3). (d) What a presentation surface exposes ([glossary](../context/glossary.md#persistence-and-presentation)). (e) The setting of an [acceptance scenario](./acceptance-scenarios.md). (f) The first section of an ADR. (g) "Context mapping" ([brief](../context/strategic-domain-design-brief.md)). |
| perspective | (a) What a page describes: approved current architecture, intended architecture, observed implementation ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §4). (b) Domain decomposition, bounded contexts, logical architecture (proposal section 1). See conflict C-01. |
| delegation | (a) A work package delegates fulfilment to a child Mission ([glossary](../context/glossary.md#coordination)). (b) Delegated work given to an execution provider ([glossary](../context/glossary.md#execution)). (c) Human authority over delegation ([glossary](../context/glossary.md#authority-and-architectural-knowledge), Human in Charge). (d) Delegation of approval authority ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)). (e) Implementation "delegated to that component" ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)). The proposal lists it under Work coordination (section 2) and Governance (section 3). |
| authority | (a) The Architect's architectural decision authority ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)). (b) Human authority over objectives, governance, delegation (Human in Charge). (c) Authority to decide progression: "Decision authority" in the canvas (proposal section 5). (d) A component's authority over its own contracts ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)). |
| evidence | (a) What the engine evaluates ([glossary](../context/glossary.md#execution)). (b) Investigation findings, evidence and not design ([founding sources](../context/founding-sources.md)). (c) Verification evidence for expectations ([elaboration inputs](../plans/elaboration-inputs.md)). (d) Observed implementation: "Evidence of how the system is built" ([glossary](../context/glossary.md#authority-and-architectural-knowledge)). |
| outcome | (a) A correlated report of an execution ([glossary](../context/glossary.md#execution)). (b) Fulfilled or unfulfilled ([elaboration inputs](../plans/elaboration-inputs.md)). (c) A child Mission's outcome, evidence for its parent ([glossary](../context/glossary.md#coordination)). (d) "Mission outcomes", an outbound message of the canvas (proposal section 5). |
| state | (a) A state declared in a lifecycle definition ([glossary](../context/glossary.md#coordination), Lifecycle). (b) The current state of a Mission: "lifecycle state", "recoverable mission state" (proposal section 5). (c) State in general: "state readouts" ([logical architecture](./logical-architecture.md)), "State change events" (proposal section 5). |
| progression | (a) The recorded sequence of a Mission's transitions ([glossary](../context/glossary.md#coordination)). (b) What Mission Coordination does: "Coordination and progression", "Progression decisions" (proposal section 5). |
| participant | (a) Someone who works: an execution provider is "a participant that performs delegated work" ([glossary](../context/glossary.md#execution)); "Enable participants to progress" (proposal section 5). (b) A logical responsibility that needs persistence and integration ([logical architecture](./logical-architecture.md)). |
| policy | (a) Configurable rules: "configurable policy" ([dossier](../context/inception-dossier.md)). (b) Restrictions on hierarchy, held by Charter ([coordination semantics](./coordination-semantics.md); Q-13 in [open decisions](../plans/open-decisions.md#questions-for-the-operator)). (c) Deployment policy ([invariants](./invariants.md)). (d) Delivery policy ([inception brief](../context/inception-brief.md)). (e) A primary concept of Governance (proposal section 3). |
| dependency | (a) Between units of work: "Dependency satisfaction" ([coordination semantics](./coordination-semantics.md)). (b) A runtime dependency: Wayfinder "is not a runtime dependency" ([vision](../context/vision.md)). (c) Design dependencies in the elaboration model ([architectural elaboration](../plans/architectural-elaboration.md)). |
| reference | (a) An exemplar: "reference configuration" ([glossary](../context/glossary.md#coordination)), "reference provider" ([glossary](../context/glossary.md#persistence-and-presentation)). (b) A pointer: "Stable references" ([elaboration inputs](../plans/elaboration-inputs.md)). (c) Source material: "reference evidence" ([founding sources](../context/founding-sources.md)). (d) A primary concept of Work context (proposal section 3). |
| task | (a) A level of a hierarchy the engine must not know: "projects, epics and tasks" ([coordination semantics](./coordination-semantics.md)). (b) A unit below the work package: "work packages and tasks" ([coordination semantics](./coordination-semantics.md)). (c) A primary concept of Work definition (proposal section 3). |
| deliverable | (a) A shippable unit: "split across deliverables" ([logical architecture](./logical-architecture.md)). (b) A work output of this repository, as in the [brief](../context/strategic-domain-design-brief.md)'s "Deliverables". (c) A primary concept of Work definition (proposal section 3). |
| capability | (a) "Generic capability", a classification (proposal section 2). (b) What a provider or harness can do: "within their capabilities" ([logical architecture](./logical-architecture.md)), "capability negotiation" ([glossary](../context/glossary.md#execution)). |
| core | (a) "Core", a classification (proposal section 2). (b) The Spec Kitty core repository ([founding sources](../context/founding-sources.md)). (c) "core domain objects" ([observed implementation](./observed-implementation.md)). |
| observation | (a) A primary concept of Operational awareness (proposal section 3). (b) A finding type in [elaboration inputs](../plans/elaboration-inputs.md). (c) Part of "Observed implementation" ([glossary](../context/glossary.md#authority-and-architectural-knowledge)). |
| resource | (a) A primary concept of Work context (proposal section 3). (b) The Doc Kitty `resource` frontmatter field. |
| artefact | (a) A Mission artefact, stored and isolated by the workspace ([logical architecture](./logical-architecture.md)). (b) A knowledge artefact ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)). (c) A primary concept of Work context (proposal section 3). |
