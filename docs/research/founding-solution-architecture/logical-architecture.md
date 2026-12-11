---
title: Logical architecture
description: The seven logical responsibilities of the Spec Kitty ecosystem, what each owns and does not own, and how they relate.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, boundaries, responsibilities]
related:
  - research
  - research/founding-solution-architecture/coordination-semantics
  - research/founding-solution-architecture/charter
  - architecture/invariants
  - adr/0002-founding-logical-architecture
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - context/architect-interview-2026-12-01
---

# Logical architecture

> [!NOTE]
> **Historical record.** This page is a copy, as at revision `173498b`, of a
> page of the architectural reference that was rewritten on 11 December 2026.
> It is kept as written. It is not current architecture. The current reference
> is the [architecture overview](../../architecture/README.md); what replaced
> this page: the rewritten [logical
> architecture](../../architecture/logical-architecture.md), with the engine
> design moved to the [candidate
> realisation](../../architecture/candidate-realisations.md). Only this note,
> the frontmatter and link targets have changed, and the pages it links to
> have been rewritten since.

Spec Kitty is described here as seven logical responsibilities. This page
says what each one is for, what it does not own, and how the seven relate.

*View: logical architecture.*

These are **logical** boundaries. They are not packages, repositories, processes
or deployment units. Several responsibilities may ship together, and one may be
split across deliverables: distribution unity does not require implementation
unity. Packaging and deployment are an open decision
([D-11](../../plans/open-decisions.md#left-to-solution-design)). On
architecture pages each of the seven names means the responsibility, not a
repository or a service that carries the same name.

The seven come from the inception brief's
[logical responsibilities](../../context/inception-brief.md#logical-responsibilities)
and the dossier's
[section 03](../../context/inception-dossier.md#03-logical-architecture).

## The seven responsibilities

| Responsibility | Purpose | Does not own |
|---|---|---|
| **Mission Engine** | Coordinates work, interprets configured lifecycles, and evaluates progression and fulfilment. | Application-domain knowledge: mission types, state names, phases or a fixed hierarchy. The authoritative record of progression. |
| **Charter** | Defines the applicable governance, doctrine, mission types, lifecycle definitions, guards and executable assets. Determines *what applies*. | Interpretation of lifecycles at run time; execution. |
| **Events** | Provides the authoritative event history, communication contracts, projections and state readouts. Holding events does not by itself establish completeness or authoritative reconstruction (Direction, 11 December 2026); in what sense the history is authoritative is open ([UK-10](../untangled-kitty/untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). | Deciding whether progression is allowed. |
| **Workspace Infrastructure** | Supplies configurable persistence, isolation, versioning and integration mechanics. Git is the reference provider. | Coordination semantics. Git is not an intrinsic domain requirement. |
| **Harness Adaptation** | Translates applicable instructions and capabilities into supported, harness-native forms. Determines *how to express it*. | Deciding what applies; executing it. |
| **Execution Providers** | Perform delegated work and report outcomes within their capabilities and authorisation. | Authority to advance state: an outcome is evidence. |
| **Presentation** | Exposes context, intent, progress, decisions and interaction. Chooses terminology and visible hierarchy. | A competing domain model or authoritative state. |

Three notes on the table:

- **One name for the coordinating side.** Mission Engine is the logical
  responsibility. [Mission Coordination](./contexts/mission-coordination.md)
  is the candidate bounded context that covers it. Architecture pages use no
  other name for this side. The two differ on one acknowledged point: the
  canvas lists progression among the concepts it owns, while the engine does
  not own the authoritative record of progression. That difference is open
  ([C-09](../../plans/strategic-design-conflicts.md#c-09-what-the-canvas-owns-against-the-mission-engine-row)).
- **Charter** has its own overview: [Charter](./charter.md).
- **Events.** The intended Events contract is not yet described in Wayfinder.
  This page says only what Events is for.

Open ([D-15](../../plans/open-decisions.md#left-to-solution-design)):
"Whether a human participant constitutes an Execution Provider, or whether
that abstraction represents the mechanism through which participation is
coordinated."

## How they relate

Presentation submits intent to the Mission Engine and reads readouts from
Events. Charter supplies the applicable definitions, and the engine interprets
them. Events records authoritative progression and mediates execution requests
and outcomes. Execution Providers perform the work, using instructions that
Harness Adaptation has put into their native form. Workspace Infrastructure
provides persistence and integration to the participants that need them.
Wayfinder supplies design-time expectations to every responsibility and makes no
runtime calls.

```mermaid
flowchart TB
    WF["Wayfinder<br/>(design time only)"]
    subgraph SK["Spec Kitty: seven logical responsibilities"]
        P["Presentation"]
        ME["Mission Engine"]
        CH["Charter"]
        EV["Events"]
        HA["Harness Adaptation"]
        EP["Execution Providers"]
        WI["Workspace Infrastructure"]
    end

    WF -. "expectations to every responsibility,<br/>no runtime calls" .-> SK
    P -- "submits intent" --> ME
    EV -- "readouts" --> P
    CH -- "applicable definitions" --> ME
    ME -- "records progression,<br/>issues requests" --> EV
    EV -- "correlated outcomes" --> ME
    EV -- "execution requests" --> EP
    EP -- "outcomes" --> EV
    CH -- "applicable guidance" --> HA
    HA -- "harness-native instructions" --> EP
    WI -. "persistence, isolation, versioning, integration<br/>(which participant uses which: open)" .- EV
    WI -.- EP
```

The diagram shows logical flows. It prescribes no transport, broker, process
boundary or call direction at the level of code. The founding direction does not
say which participants use which workspace capability; the dotted edges to
Workspace Infrastructure mark that open point, including where the event record
is stored ([D-09](../../plans/open-decisions.md#the-default-placement-of-coordination-records)).

## Separations the boundaries protect

- **What applies, how it is expressed, who executes.** Charter determines what
  guidance applies; Harness Adaptation determines how to express it; the harness
  or provider executes it. The Architect has confirmed this split (2026-11-29):
  Charter supplies guidance in a stack-agnostic form, and a distinct adaptation
  capability translates it for each harness and its native quirks. Proposed by
  an adviser (candidate): adaptation consists of capability negotiation,
  translation, materialisation and validation, and semantics a harness cannot
  support are named explicitly, not left to weaken governance silently. The
  dossier, section 06, says the same in its own words. Where Charter's serving
  stops and Harness Adaptation starts is not drawn yet; the Architect's answer
  (2026-12-01) is "Let the experiment show"
  ([Charter](./charter.md#who-uses-it-and-how)).
- **Four questions about execution.** What a contract can express, what a
  provider supports, what a deployment permits and what governance authorises
  are answered separately ([INV-07](../../architecture/invariants.md#inv-07-four-separate-questions-about-execution)).
  The four-way split is the
  [inception brief](../../context/inception-brief.md#coordination-semantics)'s;
  the dossier also separates four, with slightly different names (see INV-07).
- **Record and view.** Events holds the authoritative record; readouts and
  projections are derived ([INV-03](../../architecture/invariants.md#inv-03-derived-representations-do-not-compete-with-authoritative-information)).
  The Architect's direction of 11 December 2026 keeps event distribution,
  durable history, current state, reconstruction and the assessment of
  historical evidence apart: a bus or a ledger does not by itself establish
  completeness or authoritative reconstruction. In what sense the history is
  authoritative, how complete it must be and how gaps are detected are open ([UK-10](../untangled-kitty/untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)).
- **Artefact, persistence, workspace.** What an artefact means, where it is
  stored and how the workspace isolates and integrates it are separate concerns.
  Mission planning artefacts are not operational state.

## A second picture: the engine and five neighbours

A second diagram, dated 2026-11-29, shows the Mission Engine and the five
neighbours it exchanges with. The Architect approved its wording, and the
labels are the Architect's. It comes from the collection prepared by the
Architect's advisers and handed over on 2026-12-01
([reconciliation direction](../../context/architect-direction-2026-12-01-reconciliation.md)),
which labels it: "Candidate logical decomposition. Independent deployability
and packaging boundaries remain to be decided."

```mermaid
flowchart TD
    I["Interaction surfaces<br/>CLI, GUI, API, collaborative assistants"] <--> M["Mission Engine<br/>Doing shit effectively<br/>Mission coordination, work-package lifecycle,<br/>governed operations, acceptance, progression"]
    M <--> C["Charter<br/>How shit ought to be done<br/>Doctrine, guidance, profiles, Mission definitions"]
    M <--> E["Events<br/>What shit actually happened<br/>Ledger, event contracts, projections, messaging"]
    M <--> W["Workspace infrastructure<br/>Where the fuck shit goes<br/>Storage, paths, isolation, versioning, integration"]
    M <--> H["Harness adaptation<br/>How we tell things to do shit<br/>Native instructions, skills, commands, profiles, capability mapping"]
```

An arrow means that the two sides exchange something. The diagram shows
conceptual relationships, not runtime dependencies, deployment topology or a
mandatory sequence.

The two pictures show different things. The first names seven
responsibilities and what passes between them. The second is drawn from the
engine's side, so every arrow passes through the engine. That is the point of
view, not a claim that the other responsibilities never exchange directly.

| In the second picture | Among the seven | Difference |
|---|---|---|
| Interaction surfaces | Presentation | Another name for the same ground. |
| Mission Engine | Mission Engine | Names "governed operations" and "acceptance" inside the engine. |
| Charter | Charter | Names "profiles". |
| Events | Events | Names "messaging". |
| Workspace infrastructure | Workspace Infrastructure | Joined to the engine, not to Events and Execution Providers. |
| Harness adaptation | Harness Adaptation | Joined to the engine, not to Charter. |
| Not drawn | Execution Providers | The picture stops at harness adaptation. |

Three points are left open between the pictures:

- **Who uses Workspace Infrastructure.** The first picture marks this as open;
  the second joins it to the engine.
- **How guidance reaches Harness Adaptation.** Directly from Charter in the
  first picture, through the engine in the second. A third picture, the
  [second diagram on coordination semantics](./coordination-semantics.md#event-mediated-execution),
  joins executors and the agent harness to Events.
- **"Messaging" in Events.** The word is the picture's label. Coordination
  semantics says event-mediated execution prescribes no broker or queue, and
  the [domain decomposition](./domain-decomposition.md#candidate-subdomain-map)
  lists message transport as a separate generic subdomain. What messaging
  means within Events is retained for discussion
  ([D-16](../../plans/open-decisions.md#a-home-for-custody-of-results-and-the-operational-record)).

## Authority over contracts

Each responsibility's contracts belong to the component that implements it, in
that component's repository. Wayfinder records ecosystem-level expectations and
their allocation; it does not own or restate component contracts. Which
repository implements which responsibility today is historical implementation
evidence, held outside Wayfinder and not part of this design
([historical implementation evidence](../../architecture/observed-implementation.md)).

## Contracts and the direction of adaptation

A boundary has two sides: the responsibility that publishes an intended,
governed contract, and the responsibilities that consume it. When the two
disagree, something has to change. By default the change is made on the
consuming side. In the Architect's words (2026-12-01): "The intended, governed
contract takes precedence over incidental implementation constraints."

```mermaid
flowchart LR
    PB["Publishing responsibility<br/>an intended, governed contract"]
    CN["Consuming responsibility<br/>adapts by default"]
    PB -- "intended contract" --> CN
    CN -. "a genuine defect or unmet need,<br/>raised with evidence" .-> PB
```

The solid arrow shows a contract reaching a consumer. The dashed arrow shows
how a consumer's experience reaches the contract. The diagram is conceptual.

Two limits come with the principle:

- **Adaptation is not blind compliance.** A consumer may show that a contract
  has a real defect or does not meet a need. Then the contract is examined,
  and publishing it gives the publisher no unlimited authority.
- **An incompatibility need not be anyone's violation.** It may be a consumer
  that does not conform, a deficient contract, a wrong allocation of
  responsibility, a difficulty of integration or migration, or a legitimate
  change in what the product needs.

The principle is stated here for responsibilities. It assigns no
responsibility to any component
([D-05](../../plans/open-decisions.md#left-to-solution-design)).
The specific decision about the existing implementation, and the principle in
full, are in
[ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md).
