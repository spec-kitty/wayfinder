---
okf_version: "0.2"
title: Domain architecture
description: The candidate domain-level view of collaborative work coordination, how Undertakings are coordinated across it, and its questions and reconciliation records.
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
where it stops, and what passes between them. They also describe how an
Undertaking is coordinated and carried out across those domains.

*View: domain decomposition.*

> [!NOTE]
> **Candidate material for design conversations.** Nothing here is ratified.
> Nothing here defines an event name, a schema, a lifecycle state, a service
> boundary or an implementation. A domain is not a bounded context, a logical
> responsibility or a deployed component, and no one-to-one correspondence is
> assumed. The domain structure started from the Architect's
> [design handover](../../context/architect-direction-2026-12-07-operation-cartography.md)
> of 7 December 2026, "a starting point, not a complete or ratified domain
> decomposition". The Architect answered the first
> [questions](./questions.md) on 7 December and set the direction on
> Undertakings on 11 December
> ([reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md),
> section 2), and decided the same day what an Undertaking is
> ([baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking),
> section 1). Where a page and a later direction differ, the direction holds
> and the page should say so.

Statements on these pages are marked:

| Mark | Means |
|---|---|
| **Confirmed**, **Direction** or **Decision** | The Architect said so, in a handover, an answer, a direction or a decision. It is not yet in an accepted decision record. |
| **Candidate** | Proposed in a handover or an earlier source, for discussion. |
| **Proposed here** | Suggested by the agent that prepared a page, to make a gap discussable. The weakest standing. |
| **Open** | Not settled. Listed among the [questions](./questions.md) or the [Untangled Kitty questions](./untangled-kitty-reconciliation.md#questions-for-the-architect) where it needs the Architect's judgement. |

## The structural view

```mermaid
flowchart TD
    subgraph CWC["Collaborative work coordination"]
        ORG["<b>Organisational domain</b><br/>Chain of Accountability<br/>Authority and responsibility<br/>Delegation and escalation"]
        CH["<b>Charter domain</b><br/>Ways of working<br/>Work definitions<br/>Applicable governance"]
        S["<b>Strategic coordination</b><br/>Goals · Objectives · Priorities<br/>Selection and commissioning"]
        O["<b>Operational coordination</b><br/>Undertakings · Coordination arrangements<br/>Dependencies · Progression<br/>Commitments and fulfilment"]
        X["<b>Additional existing domain concerns</b><br/>Collaborative execution · Work context<br/>Operational awareness · Generic capabilities"]

        ORG -->|"Responsibility and authority"| S
        CH -->|"Applicable guidance"| S
        ORG -.->|"Responsibility and authority"| O
        CH -.->|"Applicable guidance"| O
        S -->|"Committed Undertakings"| O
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
collaboration, not runtime dependencies. Dashed lines carry no dependency,
transport or synchronisation meaning
([DA-13](./questions.md#da-13-what-the-dashed-lines-mean)). Additional
concerns remain subject to reconciliation.

*How this changed.* The diagram is the Architect's
[picture of 7 December](../../context/architect-direction-2026-12-07-operation-cartography.md#the-diagram-supplied-with-the-handover),
redrawn for the direction of 11 December: operational coordination now names
Undertakings and coordination arrangements where the picture said
"Missions", and the arrow the picture labelled "Commissioned
undertakings" names the concept. The picture as supplied stays in the source
record (UKR-09 in the
[register](./untangled-kitty-reconciliation.md#mission-undertaking-and-coordination)).

How to read it:

- **Two orthogonal domains sit beside coordination.** The organisational
  domain says who holds responsibility and authority. The Charter domain says
  which ways of working apply. Neither coordinates work, and neither contains
  the other (Confirmed: "The organisational domain is orthogonal to Charter
  and coordination concerns").
- **Coordination is two concerns.** Strategic coordination decides what is
  worth pursuing and which Undertakings to commit to. Operational coordination
  organises committed Undertakings and their progression (Confirmed:
  "strategic coordination is distinct from operational coordination").
- **The existing concerns remain.** Collaborative execution, work context,
  operational awareness and the generic capabilities are retained from the
  [proposal of 2026-11-29](../domain-decomposition.md). Their relationships to
  the four boxes above are not yet elaborated.

## Undertakings and their coordination

The Architect's direction of 11 December 2026 sets the central distinctions,
and the Architect's decision of the same day says what an Undertaking is.
They are stated here in brief; each page linked holds the full account.

| | Direction and decision, 11 December 2026 | Still open |
|---|---|---|
| Objective and Undertaking | An Objective describes an intended outcome. **Decision (Architect):** an Undertaking is the pursuit of an Objective within an established scope. It is identifiable and referenceable. Its Objective, scope and operational arrangements may evolve through legitimate operations, and authorised actors determine whether to amend it or establish another. No commitment ontology, identity calculus or continuity mechanism is required. **Direction:** it is independent of coordination arrangement, Mission Type, workflow, coordinating actor, topology, storage, formality and the number of actors or Work Packages, and adding coordination structure need not change its identity. ([Undertakings and coordination](./undertakings-and-coordination.md)) | Identity and continuity are sufficiently resolved ([UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking), [UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity)). Open: what is and is not an Undertaking ([UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking)); who is authorised to amend or establish one ([UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking)) |
| Arrangements | Mission and Governed Operation are useful names for recognisable coordination arrangements, not an exhaustive or necessarily mutually exclusive partition. Direct invocation, human-led coordination, autonomous dispatch without a recipe, reusable Mission Types and progressive formalisation are all accommodated. | Precise definitions and governance implications ([UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission), [UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation)) |
| Independent characteristics | Coordination knowledge, coordinating actors, planning depth, decomposition, orchestration, concurrency, isolation, administrative formality, durability and traceability vary independently. | |
| Mission Types | Reusable coordination knowledge, not prerequisites. An Undertaking is not restarted or reconstructed because its coordination becomes more elaborate. | |
| Work Packages | A coherent unit of intended work, distinct from an execution attempt. Retry, interruption and reassignment need not create a new package. Responsibility, accountability, allocation, participation, decision authority and attempts are distinguished. ([Work Packages and execution](./work-packages-and-execution.md)) | Shared properties, lifecycle and allocation cardinalities ([UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property), [UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)) |
| Traceability | Proportionate: enough about intent, responsibility, consequential decisions, work, results and outstanding obligations. No universal mandatory artefact set. ([Decisions and operational history](./decisions-and-operational-history.md)) | |
| Governance | Derives from organisational, project, repository, undertaking, coordination and work contexts. Guidance, obligations, decision authority, delegated discretion, technical permission and mechanical enforcement are distinct. ([Contextual governance](./contextual-governance.md)) | Accountability and authority between the organisational and coordination domains ([UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking), [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation), [UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)) |
| History and evidence | Event distribution, durable history, current state, reconstruction and the assessment of historical evidence are distinct. A bus or ledger does not by itself establish completeness or authoritative reconstruction. | Authority, completeness and gap detection ([UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)) |
| Lifetimes and placement | Completion, acceptance, incorporation, persistence, publication, retirement and continuing dependencies are distinct. Target, Contribution and Coordination are logical destination roles that may coincide. Topology, placement and storage are independent. Semantic invariants, candidate guarantees and hypotheses are distinct. ([Placement and lifetimes](./placement-and-lifetimes.md)) | Continued availability, preservation, recovery and retirement obligations need contractual elaboration ([UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)) |

**What is still open.** The open topics are kept as one
[architectural worklist](./untangled-kitty-reconciliation.md#architectural-worklist).
None blocks a capability assessment by being open; the register says
[which findings would depend on which open interpretation](./untangled-kitty-reconciliation.md#findings-that-depend-on-an-unresolved-interpretation).

**Modelling restraint.** The rows above are distinctions of meaning. They
are not a list of entities, lifecycles or mechanisms to build, and several
independently meaningful facts may be established through one operation
([modelling restraint](../../handbook/design-from-the-problem.md#modelling-restraint);
Direction, 11 December 2026).

## The pages

Every domain page has the same sections, in the same order: purpose and scope,
boundaries, ubiquitous language, roles, responsibilities, incoming and
outgoing events and notifications, collaboration and decision boundaries,
examples, open questions and traceability. Meanings stay in the
[glossary](../../context/glossary.md); a domain page links to it and defines
nothing.

### The domains

| Page | What it holds |
|---|---|
| [Strategic coordination](./strategic-coordination.md) | Goals, Objectives, priorities, selection and commissioning. |
| [Operational coordination](./operational-coordination.md) | Committed Undertakings: progression, decomposition, dependencies and fulfilment. |
| [Organisational and accountability domain](./organisational-domain.md) | Who is responsible and accountable, who may decide, delegated authority, consultation, referral and escalation. Classified as a supporting domain (2026-12-09). |
| [Charter domain](./charter-domain.md) | Applicable ways of working, governance and reusable work definitions. |
| [Collaborative execution](./collaborative-execution.md) | Who performs the work, and what happened. |
| [Work context](./work-context.md) | The information and resources work needs. |
| [Operational awareness](./operational-awareness.md) | What is happening, and where attention is needed. |
| [Generic capabilities](./generic-capabilities.md) | Persistence, transport, versioning and execution facilities. Deliberately brief. |

### Coordinating and carrying out Undertakings

| Page | What it holds |
|---|---|
| [Undertakings and coordination arrangements](./undertakings-and-coordination.md) | Project, Objective, Undertaking and operational coordination; Mission, Governed Operation and Mission Type; direct, human-led, autonomous and recipe-informed coordination; reusable coordination knowledge. |
| [Governance of the operational context](./contextual-governance.md) | What governance may influence, at which scopes, and how Charter, the organisational domain and operational coordination divide the responsibility. |
| [Work Packages, attempts and execution arrangements](./work-packages-and-execution.md) | Intended work and its identity, execution attempts, progression, the dispatcher and specialists, dependencies and lanes. |
| [Proportionate traceability, decisions and operational history](./decisions-and-operational-history.md) | What is recorded and why, findings against decisions and referrals, and the responsibilities around events. |
| [Placement, incorporation and independent lifetimes](./placement-and-lifetimes.md) | Target, contribution and coordination destinations, independent lifetimes, the design desiderata and the semantic invariants. |

### Collaboration and behaviour

| Page | What it holds |
|---|---|
| [Charter's collaboration contracts](./charter-collaboration.md) | What Charter and its neighbours contribute and rely on; candidate commands, queries, events and notifications; sequence diagrams. |
| [Collaboration catalogue](./collaboration-catalogue.md) | The candidate exchanges between domains, each with a producer, consumers and a kind. |
| [Interaction semantics](./interaction-semantics.md) | Eight principal interactions, each with purpose, inputs and outputs, provenance, authority, guarantees, failure semantics and retained autonomy. |
| [Capability and collaboration views](./capability-and-collaboration-views.md) | The capabilities the coordination of Undertakings needs, kept apart from components, and the candidate interactions between operational coordination, Charter, organisational authority, execution actors and Events. |
| [Capabilities and realisations](./capabilities-and-realisations.md) | Seed capabilities per domain, with candidate realisations and an illustrative assessment. No new software is proposed. |
| [Guides, signposts, signals and guards](./behavioural-influence.md) | Four ways in which the conduct of work is influenced, and where each shows up. |
| [Chain of Accountability correlation](./chain-of-accountability.md) | How the Architect's published model relates to these domains, with its source. |
| [Complementary perspectives](./perspectives.md) | Six complementary perspectives, how they inform one another, and how these pages are prepared for them. |

### Scenarios

| Page | What it holds |
|---|---|
| [Cross-domain scenarios](./scenarios.md) | The Charter extraction undertaking and a workplace-safety example, walked through the domains. |
| [Charter scenarios](./charter-scenarios.md) | Twelve scenarios and counterexamples that test the Charter domain model, from value-informed selection to continuity of authorisation. |
| [Coordination scenarios and behavioural view](./coordination-scenarios.md) | Nine scenarios, each with an unsuccessful, interrupted or uncertain outcome, and sequence diagrams for the coordination arrangements, decision referral and interrupted execution. |

### Questions, reconciliation and review

These pages record what is open and how the current understanding was
reached. Read them for judgement and history, not for the current
description.

| Page | What it holds |
|---|---|
| [Questions for the Architect](./questions.md) | `DA-01` onwards, with the Architect's answers where given. |
| [Reconciliation with the earlier decomposition](./reconciliation.md) | How this view relates to the ten candidate subdomains of 2026-11-29 and to earlier confirmed terms. |
| [Untangled Kitty reconciliation](./untangled-kitty-reconciliation.md) | The current understanding in one place; the architectural worklist of open decision topics (`UK-nn`); what a capability assessment can rely on and which findings would be conditional; and the record of the first pass (`UKR-nn`). |
| [Critical review](./untangled-kitty-critical-review.md) | The 11 December design challenged by four specialised reviewers, with their disagreements kept. |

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
  [Mission Coordination](../contexts/mission-coordination.md) canvas predates
  Undertaking; how it relates to operational coordination is open
  ([DA-16](./questions.md#da-16-the-canvas-and-operational-coordination)).
- [Logical architecture](../logical-architecture.md) is the solution space.
  No domain here is allocated to one of its seven responsibilities.

## What this material does not do

It follows the handover's guardrails and the direction of 11 December. It
creates no Mission Proposal entity and no proposal stage; it imposes no
binary classification of arrangements and no mandatory artefact set; it does
not widen Charter into organisational or portfolio management; it adds no lifecycle state and no event schema; it
infers no service boundary; and it does not reinterpret a definition the
Architect confirmed to fit an existing implementation.
