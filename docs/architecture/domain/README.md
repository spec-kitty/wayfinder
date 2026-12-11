---
okf_version: "0.2"
title: Domain architecture
description: The candidate domain-level view of collaborative work coordination, with a page per domain, the collaboration catalogue and the questions for the Architect.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Hub
tags: [domain-architecture, domain-decomposition, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Start with the structural view and the reconciliation, then the questions. Every statement carries its standing.
  - profile: kitty-maintainer
    guidance_text: Find the domain your component serves and read its boundaries and exchanges. Nothing here allocates work to a component.
  - profile: software-engineer
    guidance_text: Read the domain pages for meaning, not for interfaces. No event name, schema or service boundary is defined here.
  - profile: innocent-bystander
    guidance_text: The structural view and the scenarios show what the parts are and how they work together, with an example outside software.
related:
  - architecture/domain-decomposition
  - architecture/domain-language
  - context/glossary
  - ref: context/architect-direction-2026-12-07-operation-cartography
    note: The commission and design handover these pages elaborate.
  - ref: context/architect-direction-2026-12-07-cartography-clarification
    note: The clarification on ecosystem coherence, behavioural influence and collaboration semantics.
  - ref: context/strategic-domain-proposal
    note: The proposal of 2026-11-29 that the reconciliation starts from.
sidebar:
  order: 3
---

# Domain architecture

These pages describe the problem space of Spec Kitty, **collaborative work
coordination**, as a small number of domains: what each is concerned with,
where it stops, and what passes between them.

*View: domain decomposition.*

> [!NOTE]
> **Candidate material for design conversations.** The pages elaborate the
> [design handover](../../context/architect-direction-2026-12-07-operation-cartography.md)
> of the Architect of 7 December 2026, prepared with an adviser. The handover calls its
> structure "a starting point, not a complete or ratified domain
> decomposition". Nothing here is ratified, and nothing here defines an event
> name, a schema, a lifecycle state, a service boundary or an implementation.
> A domain is not a bounded context, a logical responsibility or a deployed
> component, and no one-to-one correspondence is assumed.
>
> The domain pages are not yet revised to follow the Architect's responses in
> [the open questions](./questions.md).

Statements on these pages are marked:

| Mark | Means |
|---|---|
| **Confirmed** | The Architect said so, in the handover or an earlier direction. It is not yet in an accepted decision record. |
| **Candidate** | Proposed in the handover or an earlier source, for discussion. |
| **Proposed here** | Suggested by the agent that prepared these pages, to make a gap discussable. The weakest standing. |
| **Open** | Not settled. Listed among the [questions](./questions.md) where it needs the Architect's judgement. |

## The structural view

```mermaid
flowchart TD
    subgraph CWC["Collaborative work coordination"]
        ORG["<b>Organisational domain</b><br/>Chain of Accountability<br/>Authority and responsibility<br/>Delegation and escalation"]
        CH["<b>Charter domain</b><br/>Ways of working<br/>Work definitions<br/>Applicable governance"]
        S["<b>Strategic coordination</b><br/>Goals · Objectives · Priorities<br/>Selection and commissioning"]
        O["<b>Operational coordination</b><br/>Missions · Dependencies · Progression<br/>Commitments and fulfilment"]
        X["<b>Additional existing domain concerns</b><br/>Collaborative execution · Work context<br/>Operational awareness · Generic capabilities"]

        ORG -->|"Responsibility and authority"| S
        CH -->|"Applicable guidance"| S
        ORG -.->|"Responsibility and authority"| O
        CH -.->|"Applicable guidance"| O
        S -->|"Commissioned undertakings"| O
        O -->|"Outcomes and evidence"| S
        O -.- X
    end

    classDef organisational fill:#7953b0,color:#fff,stroke:#9971d0
    classDef charter fill:#c18a32,color:#fff,stroke:#986c26
    classDef strategic fill:#2f6fb5,color:#fff,stroke:#24588f
    classDef operational fill:#16877d,color:#fff,stroke:#12665f
    class ORG organisational
    class CH charter
    class S strategic
    class O operational
    style X stroke-dasharray: 5 5
```

Candidate domain-level structural view. Relationships represent conceptual
collaboration, not runtime dependencies. Additional concerns remain subject to
reconciliation.

The diagram recreates the Architect's
[picture](../../context/architect-direction-2026-12-07-operation-cartography.md#the-diagram-supplied-with-the-handover)
as editable Mermaid source. Two things are added from the handover's own
Mermaid diagram (section 5), which the picture leaves unlabelled: the labels
"Responsibility and authority" and "Applicable guidance". The picture labels
the upward arrow "Outcomes and evidence"; the handover's diagram says
"Outcomes and fulfilment evidence". The picture draws the lines to operational
coordination dashed; no source says what the dashes mean
([DA-13](./questions.md#da-13-what-the-dashed-lines-mean)).

*Added 2026-12-11:* the diagram is the picture of 7 December 2026 and is not
redrawn for the Architect's direction of 11 December 2026, which makes
Undertaking a named concept; its labels "Commissioned undertakings" and
"Missions" keep their 7 December sense (UKR-09 in the
[register](./untangled-kitty-reconciliation.md#mission-undertaking-and-coordination)).

How to read it:

- **Two orthogonal domains sit beside coordination.** The organisational
  domain says who holds responsibility and authority. The Charter domain says
  which ways of working apply. Neither coordinates work, and neither contains
  the other (Confirmed: "The organisational domain is orthogonal to Charter
  and coordination concerns").
- **Coordination is two concerns.** Strategic coordination decides what is
  worth pursuing and which undertakings to commit to. Operational coordination
  carries committed undertakings through (Confirmed: "strategic coordination
  is distinct from operational coordination").
- **The existing concerns remain.** Collaborative execution, work context,
  operational awareness and the generic capabilities are retained from the
  [proposal of 2026-11-29](../domain-decomposition.md), and their
  relationships to the four boxes above are drawn only as one undifferentiated dashed line.

## The pages

| Page | What it holds |
|---|---|
| [Reconciliation](./reconciliation.md) | How this view relates to the ten candidate subdomains of 2026-11-29: what is retained, refined, relocated and unresolved. |
| [Questions for the Architect](./questions.md) | `DA-01` onwards: what needs judgement before the next design conversations. |
| [Strategic coordination](./strategic-coordination.md) | Goals, Objectives, priorities, selection and commissioning. |
| [Operational coordination](./operational-coordination.md) | Committed undertakings: progression, decomposition, dependencies and fulfilment. |
| [Organisational and accountability domain](./organisational-domain.md) | Who is responsible and accountable, who may decide, delegated authority, consultation, referral and escalation. Classified as a supporting domain (2026-12-09). |
| [Charter domain](./charter-domain.md) | Applicable ways of working, governance and reusable work definitions. |
| [Charter's collaboration contracts](./charter-collaboration.md) | What Charter and its neighbours contribute and rely on; candidate commands, queries, events and notifications; sequence diagrams. Added 2026-12-08. |
| [Charter scenarios](./charter-scenarios.md) | Twelve scenarios and counterexamples that test the Charter domain model, from value-informed selection to continuity of authorisation. Added 2026-12-08. |
| [Collaborative execution](./collaborative-execution.md) | Who performs the work, and what happened. |
| [Work context](./work-context.md) | The information and resources work needs. |
| [Operational awareness](./operational-awareness.md) | What is happening, and where attention is needed. |
| [Generic capabilities](./generic-capabilities.md) | Persistence, transport, versioning and execution facilities. Deliberately brief. |
| [Collaboration catalogue](./collaboration-catalogue.md) | The candidate exchanges between domains, each with a producer, consumers and a kind. |
| [Chain of Accountability correlation](./chain-of-accountability.md) | How the Architect's published model relates to these domains, with its source. |
| [Cross-domain scenarios](./scenarios.md) | The Charter extraction undertaking and a workplace-safety example, walked through the domains. |
| [Interaction semantics](./interaction-semantics.md) | Eight principal interactions, each with purpose, inputs and outputs, provenance, authority, guarantees, failure semantics and retained autonomy. |
| [Capabilities and realisations](./capabilities-and-realisations.md) | Seed capabilities per domain, with candidate realisations and an illustrative assessment. No new software is proposed. |
| [Guides, signposts, signals and guards](./behavioural-influence.md) | Four ways in which the conduct of work is influenced, and where each shows up. |
| [Complementary perspectives](./perspectives.md) | Six complementary perspectives (six since 2026-12-08), how they inform one another, and how these pages are prepared for them. |

### The design of 11 December 2026

[Operation Untangled Kitty](../../context/architect-direction-2026-12-11-untangled-kitty.md)
adds a design that runs across operational coordination, the Charter
domain, the organisational domain, collaborative execution, work context
and operational awareness. Its central abstraction, the Undertaking (the
committed pursuit of an objective, independent of how it is coordinated),
is the Architect's approved direction. These pages are added beside the
domain pages. The domain pages above carry notes that point to them and are
otherwise as they were; the
[reconciliation](./untangled-kitty-reconciliation.md) lists each
difference.

| Page | What it holds |
|---|---|
| [Untangled Kitty reconciliation](./untangled-kitty-reconciliation.md) | The hub of these pages: what was received, the register of differences from the existing pages, scenario coverage, and the questions for the Architect (`UK-01` onwards). |
| [Undertakings and coordination arrangements](./undertakings-and-coordination.md) | Project, Objective, Undertaking, operational coordination, Governed Operation, Mission and Mission Type; direct, human-led, autonomous and recipe-driven coordination; reusable coordination knowledge. |
| [Governance of the operational context](./contextual-governance.md) | What governance may influence, at which scopes, and how Charter, the organisational domain and operational coordination divide the responsibility. |
| [Work Packages, attempts and execution arrangements](./work-packages-and-execution.md) | Intended work and its identity, execution attempts, progression, the dispatcher and specialists, dependencies and lanes. |
| [Proportionate traceability, decisions and operational history](./decisions-and-operational-history.md) | What is recorded and why, findings against decisions and referrals, and the responsibilities around events. |
| [Placement, incorporation and independent lifetimes](./placement-and-lifetimes.md) | Target, contribution and coordination destinations, independent lifetimes, the design desiderata and eight semantic invariants. |
| [Capability and collaboration views](./capability-and-collaboration-views.md) | The capabilities the design needs, kept apart from components, and the candidate interactions between operational coordination, Charter, organisational authority, execution actors and Events. |
| [Coordination scenarios and behavioural view](./coordination-scenarios.md) | Nine scenarios, each with an unsuccessful, interrupted or uncertain outcome, and sequence diagrams for the four coordination arrangements, decision referral and interrupted execution. |
| [Critical review](./untangled-kitty-critical-review.md) | The design challenged by four specialised reviewers on the commission's thirteen points, with their disagreements kept. |

Every domain page has the same sections, in the same order: purpose and scope,
boundaries, ubiquitous language, roles, responsibilities, incoming and
outgoing events and notifications, collaboration and decision boundaries,
examples, open questions and traceability. Meanings stay in the
[glossary](../../context/glossary.md); a domain page links to it and defines
nothing.

## Domains are not components

The Architect's
[clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md)
of 7 December 2026 sets the emphasis for all of these pages: "Domain
descriptions and ecosystem capabilities must remain independent of their
technical realisations." Three consequences:

- **Naming a domain builds nothing.** "Identifying a domain or capability does
  not imply a requirement to build a dedicated software component, service,
  subsystem or data model." "Existing tools, external services, human
  practices, configuration and custom software are equally legitimate
  candidate realisations."
- **Absence of software is not absence of capability.** "Do not mistake the
  absence of a Spec Kitty implementation for the absence of an ecosystem
  capability."
- **Interfaces before internals.** "Prioritise the design of collaboration
  semantics and interfaces over the internal design of tactical solutions."
  A mechanism "should be justified by the capability it provides, the
  guarantees it supports, and the inadequacy of simpler alternatives."

## Where this sits among the other pages

- [Strategic domain decomposition](../domain-decomposition.md) keeps the ten
  candidate subdomains of the proposal of 2026-11-29, as supplied.
- [Domain language](../domain-language.md) keeps which concept that proposal
  placed where, and the words that carry more than one sense.
- [Bounded contexts](../contexts/README.md) is a different view. The
  [Mission Coordination](../contexts/mission-coordination.md) canvas is
  unchanged.
- [Logical architecture](../logical-architecture.md) is the solution space.
  Its seven responsibilities are unchanged, and no domain here is allocated to
  one.

## What this material does not do

It follows the handover's guardrails. It creates no Mission Proposal entity
and no proposal stage; it does not widen Charter into organisational or
portfolio management; it adds no lifecycle state and no event schema; it
infers no service boundary; and it does not reinterpret a definition the
Architect confirmed to fit an existing implementation.
