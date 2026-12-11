---
title: Logical architecture
description: The logical responsibilities of the Spec Kitty ecosystem, the separations between them, authority over meanings and contracts, and the direction of adaptation.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [boundaries, responsibilities, contracts, intended-architecture]
related:
  - architecture/domain
  - architecture/invariants
  - architecture/candidate-realisations
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - context/architect-disposition-2026-12-11-hidden-treasure
sidebar:
  order: 3
---

# Logical architecture

*View: logical architecture.*

This page names the responsibilities that together provide the
[capabilities](./domain/capabilities-and-realisations.md#capabilities) the
problem space asks for. It says what each is for and what it does not own,
which separations hold between them, where authority over a meaning or a
contract lies, and who adapts when a contract and its consumer disagree.

The responsibilities are **logical**. They are not packages, repositories,
processes, services or deployment units. One thing may realise several of
them, one of them may be split across deliverables, and a human practice may
realise one with no software at all. Packaging and deployment are
[left to solution design](../plans/open-decisions.md#left-to-solution-design).

## The responsibilities

**Candidate.** The table is derived from the capability view and follows the
[domain architecture](./domain/README.md#the-domains). It allocates nothing
to a component. The capability column is an index: the capability view says
whose concern each capability is, also where several are concerned. The last
column gives the name under which a reader may have met the responsibility
before. Today those names also name existing software, which is a different
thing.

| Responsibility | Purpose | Does not own | Domain concern | Capabilities | Earlier name |
|---|---|---|---|---|---|
| **Establishing intent** | Keeps Objectives stated above individual Undertakings and assesses whether an Undertaking fulfilled its Objective. An Undertaking is established where this responsibility meets coordinating work. | How the work is coordinated or performed. | Strategic coordination, at its seam with operational coordination | UCap-17, 20; UCap-01 at the seam | none |
| **Coordinating work** | Carries an Undertaking through under whatever coordination arrangement: states Work Packages, allocates or offers them, keeps dependencies and referrals, says where work stands, and judges progression and completion on evidence. | Knowledge of the application domain. The content of governance or of a recipe. The performing of work. Custody of results. Who holds authority. | Operational coordination | UCap-01, 02, 05, 07, 08, 09, 13, 14, 21 | Mission Engine |
| **Establishing what applies** | Establishes which expectations apply to work in its context: selection, combination, precedence, and the surfacing of unresolved conflicts. Offers reusable coordination knowledge (Mission Types) that governance may make available, recommend or require. | Who holds authority. Coordination. Execution. Enforcement on work. A model of the organisation. | Charter domain, within contextual governance | UCap-03, 18 | Charter |
| **Establishing who may decide** | For a given decision, including the acceptance of a contribution, says who holds the right, within which delegation, and where to refer it. | The decision itself. Technical permission, a caller-supplied actor label and a reviewer label establish none of this. | Organisational domain | UCap-04, 16, 27 | none |
| **Performing work** | Carries out Execution attempts and reports results with attribution, within capability and authorisation. The performer may be a person, an agent or a tool. | Authority to advance the standing of work: a reported outcome is evidence. | Collaborative execution | UCap-06, 24 | Execution Providers |
| **Adapting guidance to the performer** | Puts applicable guidance and capabilities into the form a performer natively takes. Names what cannot be expressed instead of weakening it. | Deciding what applies. Performing the work. Progression. | Between the Charter domain and collaborative execution | none of its own | Harness Adaptation |
| **Providing working environments** | Provides places to perform work, with isolation where it is wanted and none where it is not. | The shared work semantics. | Work context | supports UCap-06 | Workspace Infrastructure |
| **Custody of contributions and results** | Holds the places that play the Target, Contribution and Coordination roles. Keeps what they hold available while established dependencies stand. Carries out retirement and deletion. Reconciles and recovers after interruption or partial success. | The decision to accept, incorporate or retire. Whose act incorporation is (UCap-26) is open. | Work context | UCap-15, 19, 22, 23, 25 | Workspace Infrastructure |
| **Operational record and awareness** | Three duties that one realisation may carry and that do not imply one another: letting interested participants learn what happened; keeping a durable history in proportion to what the work warrants; answering where things stand now. | The meaning of what is recorded, which stays where the fact came to be true. Deciding whether progression is allowed. Dispatch of work. | Operational awareness; durable history is a generic capability | UCap-10, 11, 12 | Events |
| **Presentation and interaction** | Shows context, intent, progress and decisions, and puts choices to people in a form they can judge. Chooses terminology and visible hierarchy. Passes intent and decisions to whoever is entitled to act on them. | A competing domain model or authoritative state. | Operational awareness | UCap-12 | Presentation |

Notes on the table:

- **Custody sits with work context. Decided**
  ([disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
  section 2.3;
  [who is concerned with what](./domain/placement-and-lifetimes.md#who-is-concerned-with-what)).
  Custody of contributions and results is distinct from the recording and
  preservation of operational facts: two logical responsibilities, which
  need not be separate domains, bounded contexts, deployed services or
  stores. One thing may realise both work-context rows, as Git does today.
- **Incorporation** has no row of its own. Whose act it is, is
  [open](../plans/open-decisions.md#a-home-for-custody-of-results-and-the-operational-record).
- **The ten are candidates. Decided**
  ([disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
  section 2.6): the ten are retained as candidates, and "Neither the
  original seven nor the revised ten constitute a required decomposition."
  They are to be validated through constructive design. "Responsibilities
  must earn their existence through the work they perform." A component
  architecture is not derived by giving each responsibility its own
  software component.
- **Recipes and binding governance.** Whether establishing what applies and
  offering reusable recipes are one responsibility or two is
  [open](../plans/open-decisions.md#recipes-and-binding-governance-in-charter).
- **Who may decide** may be realised wholly by an organisation, outside any
  software ([organisational domain](./domain/organisational-domain.md#realisation)).
- **Ten responsibilities are not ten bounded contexts**, and not ten
  components. See [semantic boundaries](#semantic-boundaries).

```mermaid
flowchart LR
    INT["Establishing intent<br/>Objectives and Undertakings"]
    APP["Establishing what applies"]
    AUT["Establishing who may decide"]
    COO["Coordinating work<br/>Work Packages, allocation,<br/>dependencies, progression"]
    ADA["Adapting guidance<br/>to the performer"]
    PER["Performing work<br/>Execution attempts"]
    CUS["Work context<br/>environments, placement,<br/>custody, recovery"]
    REC["Operational record<br/>and awareness"]
    PRE["Presentation<br/>and interaction"]

    INT -- "objective and scope" --> COO
    COO -- "evidence of fulfilment" --> INT
    APP -- "applicable expectations" --> COO
    APP -- "applicable guidance" --> ADA
    AUT -- "who may decide; decisions" --> COO
    ADA -- "native instructions" --> PER
    COO -- "intended work" --> PER
    PER -- "results, attributed" --> COO
    PER -- "contributions" --> CUS
    COO -- "acceptance and incorporation decisions" --> CUS
    CUS -- "availability; what succeeded, what is outstanding" --> COO
    COO -. "what is worth keeping" .-> REC
    PER -. "what is worth keeping" .-> REC
    CUS -. "what is worth keeping" .-> REC
    REC -- "answers and notifications" --> PRE
    PRE -- "intent and decisions" --> COO
```

The diagram shows flows of meaning between responsibilities. A dotted edge
is proportionate: it is used where the work warrants a record. No transport,
call direction, process boundary or component is shown, and no exchange is
required to be an asynchronous event. The exchanges themselves, with their
semantic contracts, are in the
[collaboration view](./domain/collaboration-catalogue.md#principal-interactions).

## Separations the boundaries protect

- **What applies, how it is expressed, who performs.** One responsibility
  establishes what guidance applies, in a form that favours no performer.
  Another puts it into a performer's native form. The performer carries it
  out. **Candidate:** the split was confirmed by the Architect on 29
  November 2026 in its earlier form and is not contradicted by ADR-0005.
  Adaptation consists of capability negotiation, translation,
  materialisation and validation. Where establishing stops and
  adapting starts is not drawn; the Architect's answer is to let an
  experiment show.
- **Four questions about execution.** What a contract can express, what a
  performer supports, what a deployment permits and what governance
  authorises are four questions with four answers
  ([INV-07](./invariants.md#inv-07-four-separate-questions-about-execution)).
- **Record and view.** For each kind of operational information an
  arrangement keeps, it can be told which representation is authoritative.
  Views, readouts and copies are derived and do not compete with it
  ([INV-03](./invariants.md)). Distributing events, keeping a durable
  history, answering for current state, reconstructing and assessing
  historical evidence are
  [five different things](./domain/decisions-and-operational-history.md#five-things-about-history).
- **Performing is not deciding.** A reported outcome is evidence for whoever
  is entitled to judge
  ([INV-09](./invariants.md#inv-09-outcomes-are-evidence-not-authority)).
  Generating a performer's instructions confers no authority over
  progression. Keeping a record confers no authority to decide what may
  happen next.
- **Artefact, place and environment.** What an artefact means, which
  [placement role](./domain/placement-and-lifetimes.md#placement-roles) a
  place plays, and how an environment isolates the work are separate
  concerns. Planning artefacts are not operational state.
- **Hierarchy, terminology and work semantics.** "The hierarchy is policy.
  The terminology is presentation. The mechanics are universal." A
  department's increment and an author's chapter use the same work
  semantics. A real organisational restriction is enforced through
  governance, not by hiding controls. A visible representation never limits
  what the system can do.

## Authority over meanings and contracts

**Decided**
([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md),
decision 2). Authority over a meaning or a contract follows domain
responsibility. It does not follow repository boundaries or ownership of an
implementation. Six things are told apart:

| Kind | What it is | Where it is stated or held (**Candidate**) |
|---|---|---|
| Architectural meaning and intended guarantees | What a concept means and what is intended to hold of it. | Wayfinder, on the page of the responsible domain and on [guarantees](./domain/guarantees.md). |
| Semantic collaboration contract | What collaborating responsibilities may rely on from one another: purpose, meaning, authority, expected outcome. | Wayfinder, in the [collaboration view](./domain/collaboration-catalogue.md#what-a-contract-states). |
| Technical interface and transport contract | How an exchange is carried: envelope, schema, protocol, delivery. | The component that publishes it. Wayfinder holds none. |
| Authoritative operational information | The representation taken as authoritative for a given operational fact. | Kept by the arrangement in use. Which representation it is belongs to realisation. |
| Derived representation or projection | A view a consumer keeps for its own use. | With the consumer. It never becomes a competing authority. |
| Implementation | What realises a capability. | The components. Observations of them are [evidence](./observed-implementation.md). |

Owning an event envelope or a delivery mechanism does not establish
ownership of the meaning an event conveys. Publishing a schema does not make
the publisher the authority for the concept the schema carries.

**Decided** ([disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
section 3; reconciled with the accepted records in the proposed
[ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)). "A component owns its
technical contract. A domain responsibility owns the semantic meaning that
the contract expresses." A component may determine its internal design,
technical interfaces, transport mechanisms and implementation-specific
guarantees, within the applicable architectural constraints. It may not
independently redefine shared domain semantics merely because it
implements, stores or communicates information concerning them. Equally,
Wayfinder does not prescribe a component's internal implementation where
the relevant guarantees and collaboration contracts are satisfied. This is
how "each component keeps authority over its own contracts and design"
(ADR-0001 §7, ADR-0004 A5) and ADR-0005 are read together.

**Candidate.** For four meanings that several components carry, the table
says where the architectural meaning is authoritative. The disposition asks
that the appropriate authority for each meaning be identified; these are
the proposed answers. The concrete repository, package or service
responsible for each contract is
[left to solution design](../plans/open-decisions.md#left-to-solution-design)
where it is not already established.

| Meaning | Authority lies with | Stated once on | Other copies are |
|---|---|---|---|
| **Work progression**: what it means for intended work to be allocated, attempted, interrupted, completed, accepted or incorporated, and how an attempt differs from the work | Operational coordination, through the shared work semantics | [Work Packages and execution](./domain/work-packages-and-execution.md#three-things-kept-apart) | Derived representations. A named lifecycle, such as a nine-state software lifecycle, is a recipe's definition: its meaning belongs to whoever defines the recipe. A lane or state list held by an event package or a pack file is a copy. |
| **Event ordering**, two things under one name: (a) the order and correlation of operational facts; (b) the ordering and delivery of messages | (a) The domain in which the facts came to be true, and only as far as a guarantee needs it. (b) Whatever distributes the messages, as a technical contract. | (a) [Operational history](./domain/decisions-and-operational-history.md#authority-over-recorded-meanings). (b) Not in Wayfinder. | Distribution establishes no ordering of facts, and none is assumed. |
| **Mission Type**: a reusable coordination recipe, not a prerequisite for work | The meaning is **Decided**. Holding and offering recipes is the Charter domain's, as Candidate. | [Undertakings and coordination](./domain/undertakings-and-coordination.md#mission-types) | The Charter domain page says how recipes are offered. A "Mission definition" handed to an interpreter is configuration that a recipe supplies ([candidate realisation](./candidate-realisations.md)). |
| **Governance artefacts**: charter, pack, directive, selection and activation, adherence, local copies | Content and resolution: the Charter domain. Who holds authority: the organisational domain. What is enforced on work: the consumer that enforces. | [Charter domain](./domain/charter-domain.md) and [contextual governance](./domain/contextual-governance.md#establishing-what-applies) | A local copy of governance is a derived representation, not a competing authority. Planning records link the domain page for meanings. |

Where a domain home is still open, authority over the meaning is open with
it, and the page concerned says so.

## Contracts and the direction of adaptation

A boundary has two sides: the responsibility that publishes an intended,
governed contract, and the responsibilities that consume it. When the two
disagree, something has to change. By default the change is made on the
consuming side. In the Architect's words: "The intended, governed contract
takes precedence over incidental implementation constraints."

**Decided**
([ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
Part B). The principle applies throughout the ecosystem. Two limits come
with it:

- **Adaptation is not blind compliance.** A consumer may show that a
  contract has a real defect or does not meet a need. Then the contract is
  examined. Publishing it gives the publisher no unlimited authority.
- **An incompatibility need not be anyone's violation.** It may be a
  consumer that does not conform, a deficient contract, a wrong allocation
  of responsibility, a difficulty of integration or migration, or a
  legitimate change in what the product needs.

How this applies to the existing implementation, called Core, which today
carries several responsibilities at once (**Decided**; ADR-0004 Part A, read
with ADR-0005):

- **Charter.** Core is the adapting consumer of the intended Charter
  contract. The obligation stands as ADR-0004 states it. Intended
  architectural authority is distinguished from current operational
  authority: a decision about the intended authority of the Charter
  service does not itself transfer operational authority from an existing
  Core ledger. The current authority remains in effect until an authorised
  transition establishes its successor and preserves the applicable
  guarantees, and nothing here authorises that transition (**Decided**,
  [disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
  section 3).
- **Events.** The intended Events contract is not yet described in
  Wayfinder, and this page does not describe it. Core is not required to
  conform to an intended Events contract that has not been sufficiently
  described
  ([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)).
- **Direction, not topology.** The decision fixes who adapts. It does not
  fix whether Core's present responsibilities stay together, are
  decomposed or are realised by other components.

The principle is stated for responsibilities and assigns none to a
component. What remains open, the standing of the Charter service as the
contract Core adapts to and the describing of the Events contract, is on
the
[worklist](../plans/open-decisions.md#the-contracts-core-adapts-to).

## Semantic boundaries

*View: bounded contexts.*

No bounded context is established yet, and none is implied by this page. A
bounded context is a semantic boundary: the place where particular concepts,
rules and models have one meaning. A domain, a bounded context, a logical
responsibility, a repository and a deployable service are five different
things, and none is assumed to equal another. Semantic ownership, logical
responsibility and allocation to a component are likewise distinct.

Drawing bounded contexts is solution design. It follows from the domain
responsibilities and the semantic collaboration contracts; it does not
precede them. One boundary was drawn earlier, around lifecycle-governed
coordination. It is kept as the boundary of a
[candidate realisation](./candidate-realisations.md#its-boundary), not as a
boundary of all operational coordination.

## Sources

- [Disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md):
  Decisions 1 to 4 and the supplementary direction on custody.
- [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md):
  the durable record of those decisions.
- [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md):
  who adapts, and the principle.
- [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md): the three
  views.
- [The Architect's response of 29 November 2026](../context/architect-response-2026-11-29-strategic-design.md):
  the rulings that keep subdomain, bounded context, responsibility and
  component apart.
- [Founding sources](../context/founding-sources.md): the seven
  responsibilities from which this table was restated.
- How this page was reconciled, and the page as it stood before:
  [Operation Clear Deck](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md)
  and the
  [founding solution architecture](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/README.md).
