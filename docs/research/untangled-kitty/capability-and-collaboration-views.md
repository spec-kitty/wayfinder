---
title: Capability and collaboration views
description: The capabilities the current design needs, kept apart from components, and candidate interactions between coordination, Charter, authority, execution actors and Events.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, historical-record, untangled-kitty, domain-architecture, capabilities, collaboration, semantic-contract]
audience:
  - profile: architect
    guidance_text: The capability rows and the interaction rows are readings of the sibling pages, proposed here. The last table lists what this view could not settle and where each question is put to you.
  - profile: kitty-maintainer
    guidance_text: Nothing here allocates a capability to your component, assesses what exists or asks for anything to be built. Say where a row misdescribes the behaviour you know.
  - profile: software-engineer
    guidance_text: A capability is something that must be possible, not a service. An interaction row is a meaning, not an endpoint, an event name or a schema.
  - profile: innocent-bystander
    guidance_text: The first half lists what has to be possible for the work to go as described. The second half lists who says what to whom, and what nobody has yet promised.
related:
  - research
  - research/untangled-kitty/untangled-kitty-reconciliation
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/placement-and-lifetimes
  - research/untangled-kitty/coordination-scenarios
  - research/untangled-kitty/untangled-kitty-critical-review
  - architecture/domain/capabilities-and-realisations
  - research/cartography/charter-collaboration
  - architecture/domain/collaboration-catalogue
  - research/cartography/interaction-semantics
  - context/glossary
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The commission; section 16 asks for these two views, and sections 12, 18 and 20 bound them.
  - ref: context/untangled-kitty-acceptance-material-2026-12-11
    note: The acceptance material; the design desiderata, with the emphasis on D-01 and D-12, are the qualities the capability view is read against.
  - ref: context/architect-direction-2026-12-07-cartography-clarification
    note: The clarification that keeps capabilities independent of their realisations.
---

# Capability and collaboration views

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> the [capability
> view](../../architecture/domain/capabilities-and-realisations.md) and the
> [collaboration view and
> catalogue](../../architecture/domain/collaboration-catalogue.md). Only this
> note, the frontmatter and link targets have changed, and the pages it links
> to have been rewritten since.

Two views of the current design, as the Architect's direction of
11 December 2026 states it: what has to be possible for the intended
behaviour to occur, and which semantic interactions between the
participants that behaviour involves. Both are indexes over the sibling pages
of this undertaking. Neither adds design.

*View: domain decomposition.*

Standing: the two views are asked for by the
[commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#16-architectural-views-and-documentation-deliverables)
(section 16), which is **Architect's direction (2026-12-11)**. Every
capability row, every interaction row, every local label and both diagrams
are **Proposed here**: readings of the sibling pages, which carry the sources
and their marks. The established direction they read from is the
[reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#2-established-architectural-direction)
of the same day (**Direction, 11 December 2026**); "commission, section *n*"
below means the first commission. The marks are defined in the
[legend on the reconciliation page](./untangled-kitty-reconciliation.md#marks).
The page is a draft.

> [!NOTE]
> **Four guardrails for this page.**
>
> - **No component per capability.** "Do not assign each capability to a
>   dedicated software component." (commission, section 16). "Do not infer a
>   service from a box in a diagram." (debrief, section 13).
> - **No event catalogue.** "Do not prescribe event sourcing, a dedicated
>   ledger service or a new event catalogue as part of this commission."
>   (commission, section 12).
> - **Names are descriptions.** Every capability phrase and every interaction
>   phrase is a plain description. None is a proposed event name, command
>   name, schema, endpoint or state.
> - **Nothing here assesses an existing implementation.** Operation Hidden
>   Treasure is not started: "Do not commence Operation Hidden Treasure as
>   part of this commission." (commission, section 19). No repository or code
>   was examined for this page.

## Capability view

"Identify the capabilities needed to realise the intended behaviour.
Distinguish domain responsibilities, logical capabilities and deployed
service boundaries. Do not assign each capability to a dedicated software
component." (commission, section 16)

### The qualities the capabilities serve

**Agreed design direction and candidate criteria (acceptance material,
11 December 2026).** The
[design desiderata](../../context/untangled-kitty-acceptance-material-2026-12-11.md#3-design-desiderata)
D-01 to D-27 are, in the source's words, "the guiding qualities of the
intended operational coordination domain. They provide a basis for
evaluating alternative realisations later." That is their use on this page:
they are what a realisation of the capabilities below would be compared
against, later. They are not capabilities, not rows, and not checks to pass
now. (A D-number here is a desideratum, not one of the
[open decisions](../../plans/open-decisions.md) of the same form.)

The source singles out two: "I would place particular emphasis on D-01 and
D-12."

| Desideratum | Intended benefit | What it asks of a capability view |
|---|---|---|
| D-01 Proportionate coordination | "Simple undertakings remain simple." | That small work exercises few capabilities, each lightly. The typo correction does. |
| D-12 Composability | "Coordination, isolation, incorporation and assurance capabilities can be combined when needed." | That each capability is useful without the rest, and that taking one does not bring the others with it. |

The reason given is a diagnosis: "Our existing machinery appears to make
several useful capabilities available as an indivisible package. We want
those capabilities to be independently useful and composable." It is the
source's observation about existing machinery, relayed and not verified
here; this page assesses no implementation.

Three consequences for reading the table, **proposed here**:

- **The rows are separable on purpose.** Allocation (UCap-05) without
  isolated placement (UCap-15), durable history (UCap-11) without a recipe
  (UCap-18), incorporation (UCap-16) without decomposition: each should make
  sense. A realisation in which one cannot be had without another fails
  D-12, even if every row is covered.
- **Composable does not mean one component each.** D-12 is about what can
  be used apart, not about how software is divided. One thing may realise
  several rows and still let them be used singly. The guardrail "Do not
  assign each capability to a dedicated software component" stands.
- **"Indivisible package" names the failure to look for.** The later
  assessment's question is then less "which capabilities exist" than "which
  can be had alone". The source's review aid puts the mapping neutrally:
  "Existing capabilities can be mapped to the design without presuming
  their preservation or replacement."

The other desiderata are taken up on the sibling pages; the list, with
where each is treated, is on
[placement and lifetimes](../../architecture/domain/guarantees.md#design-qualities-d-01-to-d-27).

### Three kinds of thing kept apart

| Kind | What it is | Where it is treated | What this page does with it |
|---|---|---|---|
| Domain responsibility | A concern of the problem: something a domain answers for, stated in the problem's own words. | The [domain pages](../../architecture/domain/README.md) and the sibling pages of this undertaking. | Names, for each capability, the existing domain whose concern it mainly is. It moves no responsibility. |
| Logical capability | Something the ecosystem must be able to do for the intended behaviour to occur, independent of how it is done. | [Capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md), for the earlier domain model. | Lists the capabilities the current design needs. |
| Deployed service boundary | Where running software is divided. | Not on this page, and not in this undertaking. | Names none, and implies none. |

The principle is the one
[capabilities and realisations](../cartography/capabilities-and-realisations.md#the-principle)
already rests on, from the Architect's
[clarification of 7 December](../../context/architect-direction-2026-12-07-cartography-clarification.md#ecosystem-coherence-over-implementation-completeness):
"Identifying a domain or capability does not imply a requirement to build a
dedicated software component, service, subsystem or data model." And:
"Existing tools, external services, human practices, configuration and custom
software are equally legitimate candidate realisations."

So a capability below may be realised by a human practice, by configuration,
by an existing tool or by software, and several capabilities may be realised
by one thing. A conversation in which an operator tells an editor what is
wanted is a realisation of allocation. A page that people read is a
realisation of resolving what applies.

The table has **no realisation column**, on purpose. Saying how a capability
is realised today, or whether that is adequate, is the assessment the
commission reserves for later. This differs from the earlier page, which
cites realisations for the earlier model; that page also warns that "Do not
populate exhaustive capability matrices without evidence." applies to it. The
table here is kept to what the sibling pages ground, and is not exhaustive.

### How to read the table

- **Label.** `UCap-nn` exists only so that a conversation can point at a row.
  It names nothing built.
- **Mainly whose concern.** One of the existing domains: strategic
  coordination, operational coordination, the organisational domain, the
  Charter domain, collaborative execution, work context, operational
  awareness, or the generic capabilities. Where the sources do not say, the
  cell says so.
- **Would have to support.** Taken from the lists of "Guarantees to establish
  in later capability assessment" on
  [work packages and execution](../../architecture/domain/guarantees.md#the-four-guarantees),
  [decisions and operational history](../../architecture/domain/guarantees.md#the-four-guarantees)
  and
  [placement and lifetimes](../../architecture/domain/guarantees.md#the-four-guarantees),
  abbreviated WP, DH and PL. These are things to establish, not things
  established. "None listed" means that no sibling page lists a guarantee for
  the row.
- **Across arrangements.** Whether the capability is meant to differ with
  the coordination arrangement, from direct invocation to elaborate
  coordination. Arrangements are not a binary partition, and their
  characteristics vary independently (**Direction, 11 December 2026**). The
  direction is shared semantics "where their meanings coincide" (commission,
  section 9), and "direct operation equivalence requires verification"
  (debrief, as quoted on the Work Packages page). "Intended the same"
  therefore states the direction, not a verified fact.
- **Standing.** Where the capability comes from. The wording of every row is
  **Proposed here** whatever its source.

### Capabilities the design needs

| Label | Capability | What it enables | Mainly whose concern | Would have to support | Across arrangements | Standing |
|---|---|---|---|---|---|---|
| UCap-01 | Establish an Undertaking | The pursuit of an Objective within an established scope exists and can be identified and referred to, whatever coordinates it. | Not stated. Commitment is a concern of strategic coordination; which domain holds the Undertaking is a placement question kept open ([UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking), [UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning)). | None listed. | The same: the Undertaking is independent of its arrangement (**Approved direction**). | Commission, section 4 |
| UCap-02 | Choose and elaborate a coordination arrangement | The pursuit is organised as lightly or as fully as it needs, and can acquire more coordination later. | Operational coordination | None listed. The commission asks that elaboration "should not unnecessarily require restarting the undertaking, duplicating records or changing the identity of already established work." | This is where arrangements differ, and they differ along several independent characteristics, not as kinds. | Commission, section 6; Direction, 11 December 2026 |
| UCap-03 | Resolve applicable governance for a context | An actor, a coordinator or an operator can learn which expectations bear on this work, here, and how strongly, from organisational, project, repository, undertaking, coordination and work contexts; and can tell guidance from obligation, and both from enforcement. | Charter domain, for ways of working; not all applicable governance is Charter content ([UK-25](./untangled-kitty-reconciliation.md#uk-25-applicable-charter-or-applicable-governance)) | None listed. | Intended the same in meaning. How the answer reaches a directly invoked actor is open ([UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor)). | Commission, section 5 |
| UCap-04 | Establish who may decide | For a given decision, it can be told who holds the right, within which delegation and discretion, and where to refer; and technical permission is not taken for either. | Organisational domain, in collaboration with operational coordination on accountability and authority ([UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking), [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation)) | WP: a coordinating actor's ability to start a specialist is bounded by what it has authority to delegate. PL: resolving a location is kept apart from being authorised to act there. | Intended the same. | Commission, section 5 |
| UCap-05 | Allocate a Work Package to a responsible actor | A coherent unit of intended work is given to someone who answers for it. | Operational coordination | WP: who was allocated the work and who actually performed each attempt can both be told, and told apart from the profile loaded. | Who allocates differs (the operator, or a coordinating actor). The meaning is intended the same ([UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment), [UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property)). Whether allocation is always to one actor, and how offered, taken or jointly held work is described, is open ([UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)). | Commission, sections 4 and 8 |
| UCap-06 | Perform work in an attempt | The intended work is actually carried out, on a particular occasion, by a particular actor. | Collaborative execution. Where Execution Attempt sits is open ([UK-30](./untangled-kitty-reconciliation.md#uk-30-where-execution-attempt-sits)). | WP: an interruption can be told from an unsuccessful execution and from an abandonment. WP: specialist sessions can be separated in context without requiring separate repositories, branches, worktrees, lanes or destinations. | Intended the same. | Commission, sections 9 and 10 |
| UCap-07 | Preserve work identity across attempts | The same piece of work survives interruption, retry, reassignment and a change of execution environment. | Operational coordination | WP: a Work Package keeps one identity. WP: several attempts can serve one package without each retry appearing as a new package. WP: useful partial results of an ended attempt can reach a later attempt. | Intended the same. | Commission, sections 8 and 9 |
| UCap-08 | Progress work with shared meanings | Where a piece of work stands can be said in terms that mean the same under any arrangement. | Operational coordination | WP: a package progresses with the same meanings, whatever arrangement coordinates it, where those meanings coincide. WP: the coordination state of an arrangement and Work Package progression are kept apart. | Shared "where their meanings coincide"; where they do not is unknown ([UK-09](./untangled-kitty-reconciliation.md#uk-09-shared-progression-and-the-semantic-floor)). | Commission, section 9 |
| UCap-09 | Establish legitimate transitions | A change in the state of work is known to be valid: the conditions hold and whoever asked may ask. | Operational coordination | DH, legitimacy of a transition: what establishes it and where, and whether the answer is the same under every arrangement. | To be established (DH). | Commission, section 12 |
| UCap-10 | Distribute operational events, so that interested participants can act | Those with an interest learn what happened and can coordinate what follows. | Not placed in a domain by the sources. The meaning of what is distributed belongs to the domain where it came to be true; carrying it is a generic capability. | DH: delivery, ordering, correlation, completeness. WP: transitions are communicated through events, as reported, and what that communication guarantees. | Reuse of shared event semantics "wherever their meanings coincide" (candidate direction). | Commission, section 12 |
| UCap-11 | Preserve durable operational history, including significant decisions | What happened, and what was decided by whom, can be inspected later, in proportion to what the work warrants. | Not placed in a domain by the sources. Keeping is a generic capability; what must be kept is governance's and the work's to say ([UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [UK-35](./untangled-kitty-reconciliation.md#uk-35-who-judges-proportion)). | DH: durability, completeness, reconstruction, decisions, attribution. WP: completion, acceptance, incorporation and retirement permission can be distinguished after the fact. | Intended the same in meaning. How much is kept may differ with the work, not with the arrangement as such. | Commission, sections 11 and 12 |
| UCap-12 | Answer current-state queries intelligibly | Someone can ask where things stand now and understand the answer. | Operational awareness | DH, current-state answers: whether an answer and the history can disagree, which prevails, and how a reader tells that an answer is stale or partial. The answer is not assumed to be derived from the history. | Intended the same. | Commission, section 12; Direction, 11 December 2026 |
| UCap-13 | Refer a decision and receive it | A question beyond an actor's authority reaches someone entitled to answer, and the answer comes back with its provenance. | Operational coordination raises it; the organisational domain says to whom; the authority holder decides. | DH, decisions: the decision, its actual maker, scope and evidence can be preserved and found again, and a later reader can tell that it has been superseded. | Intended the same. In direct invocation the operator may be the authority holder, or may not. | Commission, section 12 |
| UCap-14 | Express dependencies and learn whether what is depended on is available | Dependent work can state what it needs and find out whether that is there, and still there. | Operational coordination for the relationship; work context for availability. | WP: dependent work can rely on the availability of a contribution, not only on the completion of the package that produced it, and learns when that availability ends. PL: what a dependent requires remains available, or is substituted or renegotiated, when a resource is retired. | Hardly arises for one directly invoked package; the meanings are otherwise intended the same. Dependency meaning is open ([UK-13](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)). | Commission, section 13 |
| UCap-15 | Resolve placement destinations | A participant can find where incorporated work belongs, where work is performed and recorded, and where coordination records are kept. | Work context (reading; the sources do not place it). | PL: the destination playing each role can be seen. PL: a missing or inaccessible destination is reported distinctly from an empty one. PL: changing placement cannot leave two sets of records each taken as current without notice. | Intended the same. The three roles may coincide more often in direct invocation. | Commission, section 14; debrief, section 10, relaying Switchyard, whose findings are not in Wayfinder |
| UCap-16 | Accept and incorporate results | A result is judged acceptable, and separately is brought to where it belongs. | Not settled. Whose act incorporation is, and on whose authority, is open ([UK-15](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [UK-08](./untangled-kitty-reconciliation.md#uk-08-result-outcome-contribution-and-acceptance)). | PL: unrelated work is protected while an incorporation proceeds. PL: each destination's outcome is distinguishable after a partial success. PL: repeating an operation cannot duplicate or overwrite independent work without notice. PL: a contribution's identity and provenance survive the removal of the environment that produced it. | Intended the same. | Commission, sections 8 and 14 |
| UCap-17 | Assess fulfilment | It can be judged whether the Undertaking reached its Objective, apart from whether work ended. | Not settled between strategic and operational coordination ([UK-14](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [DA-10](../cartography/questions.md#da-10-who-assesses-fulfilment)). | None listed. | The same: fulfilment belongs to the Undertaking, not to an arrangement. | Commission, sections 9 and 18 |
| UCap-18 | Reflect, and codify reusable coordination knowledge where useful | Experience of coordinating work can become a reusable approach that later undertakings select and adapt. | Charter domain for holding and offering a Mission Type. Who reflects and who codifies is not stated. | None listed. "Do not introduce a mandatory recipe-authoring lifecycle or organisational learning service merely to represent this relationship." | Not a difference of kind: experience under any arrangement may be reflected on. Mission Types are reusable coordination knowledge, not prerequisites (Direction, 11 December 2026). | Commission, section 7 |
| UCap-19 | Assess historical evidence against current circumstances | Someone can judge whether a recorded decision, finding or assurance still applies now, knowing the circumstances in which it was made. | Not placed by the sources. The judgement belongs to whoever is entitled to act on it; the history only supplies evidence. | DH, assessment against current circumstances; DH, decisions: a later reader can tell that a decision has been superseded. | Intended the same. | Direction, 11 December 2026; debrief, section 9 ("historical decision is not necessarily currently applicable") |

What was merged or left out, against the candidates this view started from:

- **"Recording progression"** is not a row. It divides, without remainder,
  into saying where work stands with shared meanings (UCap-08), keeping what
  happened (UCap-11) and answering where things stand (UCap-12). The
  commission asks that these not be assumed of one another.
- **"Supporting interested participants in coordinating subsequent work"**,
  the fifth of the commission's five responsibilities, is joined to
  distribution (UCap-10), as the debrief's Figure 12 does with "Subscribers".
- **Preserving decisions and their provenance** is joined to durable history
  (UCap-11). It is a use of that capability with its own guarantee row.
- **Retiring resources and recovering from failure** have no row. The
  commission lists "Resource disposition and recovery" as not sufficiently
  elaborated (section 18). The acceptance material's journeys UJ-07, UJ-08
  and UJ-17 state candidate criteria for both, set out on
  [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md#custody-and-continued-availability).
  They say what a participant must be able to rely on and name no one who
  provides it, so no row is added: a row would be this page adding design
  ([UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks),
  [UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee)).

### Capabilities by domain concern

```mermaid
flowchart TB
    subgraph SCO["Strategic coordination, or not settled"]
        C01["Establish an Undertaking"]
        C17["Assess fulfilment"]
    end
    subgraph OPC["Operational coordination"]
        C02["Choose and elaborate an arrangement"]
        C05["Allocate a Work Package"]
        C07["Preserve work identity across attempts"]
        C08["Progress work with shared meanings"]
        C09["Establish legitimate transitions"]
        C13["Refer a decision and receive it"]
        C14["Express dependencies and learn availability"]
    end
    subgraph CHD["Charter domain"]
        C03["Resolve applicable governance"]
        C18["Reflect and codify reusable knowledge"]
    end
    subgraph ORG["Organisational domain"]
        C04["Establish who may decide"]
    end
    subgraph CEX["Collaborative execution"]
        C06["Perform work in an attempt"]
    end
    subgraph WCX["Work context, by reading"]
        C15["Resolve placement destinations"]
    end
    subgraph OAW["Operational awareness"]
        C12["Answer current-state queries"]
    end
    subgraph NPL["Not placed by the sources"]
        C10["Distribute operational events"]
        C11["Preserve durable history"]
        C16["Accept and incorporate results"]
        C19["Assess historical evidence"]
    end
```

*Capabilities grouped by the domain whose concern each mainly is. Proposed
here; not a debrief figure. The boxes are not services, components, stores or
teams, and a group is not a deployment boundary. Do not infer a service from
a box in a diagram. No arrows are drawn: the diagram says nothing about what
calls or depends on what.*

Three things the grouping shows:

- **Operational coordination carries the most rows.** That is a count of
  concerns, not a case for one large component. An operator coordinating by
  hand carries all seven without any software.
- **Four capabilities have no domain in the sources.** Distribution, durable
  history, acceptance with incorporation, and assessing historical evidence
  against current circumstances are named as responsibilities or
  distinctions and are not placed. The page does not place them ([UK-67](./untangled-kitty-reconciliation.md#uk-67-a-domain-for-events-history-and-incorporation)).
- **The Events capability is not a group.** The sources name Kitty Events as
  an existing capability (**Architect's report (not verified)**), and the
  earlier pages name Events as a logical responsibility. Neither is a domain.
  UCap-09 to UCap-12 are the commission's five responsibilities, and "One
  capability may carry several. The point is that carrying one does not
  establish that it carries another."
  ([decisions and operational history](../../architecture/domain/decisions-and-operational-history.md#five-things-about-history)).

## Collaboration view

"Describe representative semantic interactions between operational
coordination, Charter, organisational authority, execution actors and Events.
Identify relevant candidate commands, queries, responses, events and
notifications. Where semantics remain unresolved, explicitly identify the
open question rather than inventing a contract." (commission, section 16)

These are semantic interactions: who asks or tells whom, and what it means.
They are not endpoints, message formats or deployment interfaces, and, as
[Charter's collaboration contracts](../cartography/charter-collaboration.md) puts it,
"Decision authority is not derived from message transport, component
ownership or technical permission." An interaction may be realised by a
conversation, a document read, or a message; the
[catalogue](../../architecture/domain/collaboration-catalogue.md#kinds-of-exchange) records "Do not
assume all information exchanges require asynchronous events."

### Participants

The first five are the commission's. The sixth is added because direct
invocation begins with a person.

| Participant | Who or what that is here | Not to be read as |
|---|---|---|
| Requester or operator | Whoever asks for the work: the operator in direct invocation and human-led coordination; whoever commits to the Undertaking. | Always the authority holder. An operator may ask for work whose decisions are reserved to someone else. |
| Operational coordination | Whoever keeps the undertaking coherent: the operator, or a coordinating actor with delegated authority. In direct invocation the operator plays this part. | A coordinating service. |
| Charter | The source of applicable expectations and of the kind of authority a decision requires. | Who holds the authority, or whether work complied. |
| Organisational authority | Two parts, kept apart: the organisational domain, which says who may decide, and the authority holder, who decides. | One participant. Saying who decides is not deciding. |
| Execution actor | A participant, human or agent, performing a Work Package in an attempt. | A session, a profile or a tool. |
| Events | The capability that carries, keeps and answers about what happened, as far as each of those is established. | Kitty Events, or any existing software. The reported capability is **Architect's report (not verified)**. |

### Kinds

The kinds are used as
[Charter's collaboration contracts](../cartography/charter-collaboration.md#candidate-interaction-catalogue)
uses them, which in turn rest on the catalogue's
[five kinds](../../architecture/domain/collaboration-catalogue.md#kinds-of-exchange).

| Kind (commission) | As used here | Catalogue kind |
|---|---|---|
| Command | A request to perform work, a request for a decision, or an authorised decision. The row says which. | Request to perform work; request for a decision; authorised decision |
| Query | A request for information. | None of the five fits ([DA-14](../cartography/questions.md#da-14-requests-for-information)) |
| Response | Information, or an explicit answer, given in reply. | None of the five fits (DA-14) |
| Event | A fact about something that has occurred. It carries no instruction and no authority. | Fact |
| Notification | Something told to someone who may need to know. It confers no decision authority. | Notification |

### Candidate interactions

`UC-nn` stands for "Untangled collaboration". It is a local label for
pointing at a row. It is not an event name, a command name, a schema or an
identifier in the [collaboration catalogue](../../architecture/domain/collaboration-catalogue.md),
and no row is added to that catalogue by this page. The phrase in the second
column describes the interaction in plain words and is not a proposed name.

The "Corresponds to" column gives the nearest existing catalogue row. The
catalogue's rows were first written with the Mission as the committed
undertaking. The catalogue now describes its commitment rows in terms of the
Undertaking, which follows from the direction. Reading its rows for a Work
Package under any arrangement, or for an Execution Attempt, remains a
proposal, referred as
[UK-16](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks).
"Near" means the correspondence is partial.

| Label | Interaction, described | Kind | From → to | Meaning | Corresponds to | Unresolved |
|---|---|---|---|---|---|---|
| UC-01 | Request to pursue an Objective, establishing an Undertaking | Command: authorised decision | Requester → operational coordination | A commitment to pursue this Objective now exists. It does not say that work has started or how it will be coordinated. | X-02, read with the Undertaking as subject | Who commits, and whether a Mission Proposal precedes it ([UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning)); who is authorised to establish it ([UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking)). That an Undertaking is identifiable and referenceable is decided ([UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking)). |
| UC-02 | Ask which governance applies to this context | Query | Any participant → Charter | "What applies to this work, here, now?" | X-29 | What the context of the question consists of; whether the answer is "applicable Charter" or "applicable governance" ([UK-25](./untangled-kitty-reconciliation.md#uk-25-applicable-charter-or-applicable-governance)); how scopes compose ([UK-23](./untangled-kitty-reconciliation.md#uk-23-composition-and-relaxation-between-scopes)). |
| UC-03 | Governance that applies, with its force | Response | Charter → whoever asked | These expectations bear on the work, this strongly, and this kind of authority is required for these decisions. Applicability, not compliance, and not a decision. | X-16, with X-19 when it cannot be resolved | Who answers for a binding expectation that never reached a directly invoked actor ([UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor)); what follows when the arrangement itself is not permitted ([UK-27](./untangled-kitty-reconciliation.md#uk-27-an-arrangement-that-governance-does-not-permit)). |
| UC-04 | Ask who may decide a given matter | Query | Any participant → organisational domain | "Who holds the authority this decision requires, and does my delegation cover it?" | No row. The catalogue has the standing facts X-12 to X-14 and no question that asks for them. | Whether this is a question that is asked or standing knowledge that is read ([UK-62](./untangled-kitty-reconciliation.md#uk-62-who-consults-charter-and-the-organisational-domain-and-who-tells-events)); "authority" and "authorisation" ([UK-28](./untangled-kitty-reconciliation.md#uk-28-authority-and-authorisation)). |
| UC-05 | Who may decide | Response | Organisational domain → whoever asked | The holder, the scope of any delegation, whether the decision is reserved, and where to refer. "Not established" is a possible answer, distinct from "no one". | Near X-12 and X-14 | As UC-04. |
| UC-06 | Allocate a Work Package | Command: request to perform work, resting on an authorised decision | Operational coordination → execution actor | This intended work is now yours to answer for. Allocation is not execution. | X-08, with X-09 for the request to perform | Who the responsible actor is under whole-package delegation, and whether reassignment is a new allocation ([UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment)); whether work may be held jointly, or offered and taken rather than allocated ([UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)); allocation cardinalities ([UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property)). |
| UC-07 | Accept or decline an allocation | Response | Execution actor → operational coordination | The actor takes the work on, or says explicitly that it does not or cannot. | No row. Collaborative execution has "Take it on, or decline explicitly." as a reaction to X-08. | Refusal is not elaborated by the sources of 11 December: whether an actor may decline, what becomes of the Work Package, who may allocate again ([UK-66](./untangled-kitty-reconciliation.md#uk-66-refusal-and-work-silently-dropped)). |
| UC-08 | Attempt started | Event | Execution actor → operational coordination; Events | A particular occasion of performing this Work Package has begun, by this actor. | No row | Where Execution Attempt sits, and whether a start is reported at all for light work ([UK-30](./untangled-kitty-reconciliation.md#uk-30-where-execution-attempt-sits)). |
| UC-09 | Attempt interrupted | Event | Execution actor, or whoever notices → operational coordination; Events | This occasion stopped before it finished. The intended work is not thereby ended. | No row. Near X-05 where it impedes the undertaking. | Who establishes an interruption, since the interrupted actor may be unable to report it ([UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work)); reliance on partial results ([UK-32](./untangled-kitty-reconciliation.md#uk-32-reliance-on-partial-results)). |
| UC-10 | Attempt ended | Event | Execution actor → operational coordination; Events | This occasion is over, and the actor says how: finished, unsuccessful or given up. Not completion of the Work Package, which coordination weighs. | X-20, read as attaching to an attempt | Who establishes unsuccessful execution, abandonment and completion ([UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work)). |
| UC-11 | Report a result | Event, with a reference to what was produced | Execution actor → operational coordination | This is what the work produced. Evidence, not authority to advance anything. | X-20 and X-21 | Result, Outcome and Contribution ([UK-08](./untangled-kitty-reconciliation.md#uk-08-result-outcome-contribution-and-acceptance)); contribution identity ([UK-17](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)). |
| UC-12 | Report a finding | Event | Execution actor → operational coordination | Something was established in the course of the work that may bear on the undertaking. "A finding does not automatically authorise a change of objective." | X-22 | Whether a finding is an observation or part of the result; who assesses its implications. |
| UC-13 | Refer a decision | Command: request for a decision | Any participant who reaches the limit of its authority, usually through operational coordination → authority holder | A decision is needed that the sender may not make, with what is needed to make it. "A referral is not approval." | X-10; X-33 | Whether X-10 and X-33 are one; an unanswered referral, and what may continue meanwhile ([UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral)). |
| UC-14 | Decision given | Command: authorised decision | Authority holder → operational coordination; whoever referred | This is decided, by this person, within this scope. Relaying it does not make it the relayer's decision. | X-15; X-34 when it comes unasked | Scope of an answer beyond the case referred; what makes a decision operationally significant ([UK-34](./untangled-kitty-reconciliation.md#uk-34-what-makes-a-decision-operationally-significant)). |
| UC-15 | Adapt the undertaking | Command: requests to perform work, within the decision's scope | Operational coordination → execution actors | Work is reallocated, added, dropped or reordered in consequence of an authorised decision or within delegated authority to adapt. | Near X-08 and X-09. No row for the adaptation as such. | Who is authorised to determine whether an altered Objective amends the Undertaking or establishes another ([UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking), sufficiently resolved; [UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking)); a change of arrangement ([UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements)). |
| UC-16 | Progression changed | Event | Operational coordination → Events; interested participants | A piece of work moved, or was refused a move, and the move was established as legitimate. | X-04 | What is shared between arrangements, and what Done stands for ([UK-09](./untangled-kitty-reconciliation.md#uk-09-shared-progression-and-the-semantic-floor)); whether INV-03 extends to directly invoked work ([UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). |
| UC-17 | Ask the current state | Query, with its response | Any participant → Events, or whoever answers | "Where does this work stand now?", answered in terms the asker understands. | X-26 as the answer. No row for the question. | Whether the answer can disagree with the history, and which prevails ([UK-19](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). |
| UC-18 | Ask the history | Query, with its response | Any participant → Events, or whoever answers | "What happened to this work, and what was decided, by whom?" A decision found there is not thereby still applicable: that is a separate assessment against current circumstances (UCap-19). | No row | Completeness, ordering and reconstruction ([UK-19](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)); the minimum kept ([UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)); decisions as content of awareness ([UK-37](./untangled-kitty-reconciliation.md#uk-37-decision-provenance-and-operational-awareness)). |
| UC-19 | Result accepted | Not settled: an event if it follows from stated conditions, an authorised decision if someone must judge | Whoever may accept → operational coordination; the execution actor | The result is judged acceptable. Not completion, and not incorporation. | No row | Who accepts, and on what authority ([UK-08](./untangled-kitty-reconciliation.md#uk-08-result-outcome-contribution-and-acceptance), [UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work)); whether acceptance is a fact or an authorised decision, and who holds it when one actor does everything ([UK-65](./untangled-kitty-reconciliation.md#uk-65-acceptance-when-one-actor-performs-accepts-and-incorporates)). |
| UC-20 | Result incorporated | Event | Whoever incorporates → operational coordination; Events | The result has been brought to where it belongs. Not permission to retire what produced it. | Near X-25 | Whose act incorporation is; one concern or two with integration ([UK-15](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)); the placement roles ([UK-39](./untangled-kitty-reconciliation.md#uk-39-evidence-and-the-three-placement-roles)). |
| UC-21 | Fulfilment assessed | Not settled, as X-07 | Not settled → requester; strategic coordination | A judgement of whether the Undertaking reached its Objective. Termination of an arrangement is not fulfilment. | X-07; X-06 for the ending it is distinct from | Who assesses, and whether the assessment may be revised ([UK-14](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [DA-10](../cartography/questions.md#da-10-who-assesses-fulfilment)). |

Two rows are deliberately absent. A request to retire a resource and a
report of recovery are not listed, because the sibling pages state no
behaviour for them
([UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)).
A change of governance under work in flight is not repeated here; it is
interaction 3 on [interaction semantics](../cartography/interaction-semantics.md#3-governance-and-definitions-changing-under-work-in-flight)
and unchanged by the sources of 11 December.

### What is promised and what is not

For delivery, durability and ordering the answer is the same for every row:
**not established**. The commission says "Do not assume that event
distribution guarantees durable history" and "Do not assume that durable
history guarantees complete authoritative state reconstruction", and asks
only that the guarantees to establish be identified. They are listed on
[decisions and operational history](../../architecture/domain/guarantees.md#the-four-guarantees)
and carried as [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities),
[UK-16](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)
and [UK-19](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks).

What can be said is semantic. The "promised" column states what the
interaction means if it occurs, from the sibling pages and the earlier
[interaction semantics](../cartography/interaction-semantics.md). It is intended meaning,
not a verified property of anything.

| Rows | Promised, as meaning | Not promised |
|---|---|---|
| UC-01 | A commitment exists. | That work has started, that anyone is allocated, or which arrangement will be used. |
| UC-02, UC-03 | The answer states what applies and how strongly, and distinguishes what binds from what advises (the latter **Proposed** on the Charter pages). | That an answer can always be resolved; that the asker complied; that the asker received it at all in direct invocation (UK-26). |
| UC-04, UC-05 | The answer names a holder, or says that none is established. Technical permission is not offered as an answer. | That a holder is always identifiable; that the answer still holds later. |
| UC-06, UC-07 | Allocation makes an actor answerable for intended work. A decline, if made, is explicit. | That the actor accepted; that work began; that a decline leaves the Work Package as it was (UK-66). |
| UC-08 to UC-10 | Each concerns one attempt and leaves the Work Package's identity intact. An interruption does not end the intended work. | That every start, interruption or ending is reported, or reported once; that an interrupted actor can report; that reports arrive in the order things happened. |
| UC-11, UC-12 | A result and a finding are evidence, attributed to the actor that produced them. | That the report is complete or accurate ("Incomplete or misleading specialist reports" is a cost the commission names); that it advances anything; that what it refers to stays available. |
| UC-13, UC-14 | A referral decides nothing. A decision carries the authority of whoever gave it, within its scope. | That a referral is answered, or answered in time (UK-36); that the decision extends beyond the case; that it remains applicable later. |
| UC-15 | Adaptation stays within the scope of the decision or of the delegated authority to adapt. | That work done meanwhile on the earlier basis counts. |
| UC-16 | A reported move was established as legitimate before it was reported. | That every interested participant learns of it; that it is kept; that state can be rebuilt from such reports. |
| UC-17, UC-18 | The answer is given in terms the asker understands. | That a current-state answer is current, complete or derived from the history; that the history is complete or ordered; that the two agree (UK-19). |
| UC-19 to UC-21 | Acceptance, incorporation and fulfilment are three different statements, and none implies the next. | Who may make each; that any of them permits retirement of what produced the result. |

### Two sequences

Two diagrams, for the two cases where order and the gaps between steps say
something the table cannot. Sequences for the four coordination
arrangements, and for interrupted execution, are on
[coordination scenarios](./coordination-scenarios.md) and are not repeated
here.

**Direct invocation with a governance lookup.**

```mermaid
sequenceDiagram
    participant O as Operator
    participant C as Charter
    participant A as Execution actor
    participant E as Events
    O->>A: Allocate a Work Package (UC-06)
    A->>C: Which governance applies here (UC-02)
    C-->>A: What applies and how strongly (UC-03)
    Note over A: Performs the work in one attempt
    A-->>O: Result reported (UC-11)
    opt Where the work warrants it
        A-->>E: Attempt and progression facts (UC-08, UC-10, UC-16)
    end
    Note over O: Accepts the result or asks again (UC-19)
```

*A candidate semantic sequence, proposed here; not a call protocol, a
required workflow or a component design. The participants are roles in the
interaction, not services. "Charter" may be a page that the actor reads.*

What the sequence leaves open:

- **Who asks Charter.** The diagram has the actor ask. The operator might
  equally supply what applies with the request, or a profile might carry it.
  The sources do not choose ([UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor)).
- **Whether anything reaches Events.** "No heavyweight specification,
  planning or Mission scaffolding is inherently necessary" for direct
  invocation (commission, section 6). Whether the lightest work emits the
  shared facts, and at what cost, is part of
  [UK-16](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks).
- **The operator plays two parts.** Here the operator is requester and
  coordinator. Whether the operator is also the authority holder for every
  decision the work raises is a separate matter, and is UC-04.

**Decision referral.**

```mermaid
sequenceDiagram
    participant A as Execution actor
    participant K as Operational coordination
    participant G as Organisational domain
    participant H as Authority holder
    participant E as Events
    A-->>K: Finding reported (UC-12)
    Note over K: Assesses what the finding implies
    K->>G: Who may decide this (UC-04)
    G-->>K: Holder and scope, or not established (UC-05)
    alt Within delegated authority
        Note over K: Decides, and is the actual decision maker
    else Beyond it
        K->>H: Refer the decision (UC-13)
        Note over K,H: May wait. No answer is not approval
        H-->>K: Decision given (UC-14)
    end
    opt Where operationally significant
        K-->>E: Decision and its provenance
    end
    K->>A: Adapt the work within the decision's scope (UC-15)
```

*A candidate semantic sequence, proposed here, following the debrief's
Figure 11 as redrawn on
[decisions and operational history](../../architecture/domain/decisions-and-operational-history.md#decisions-and-referrals).
"Finding is not authorisation to change the objective." Not a workflow, a
state machine or a component design.*

What the sequence leaves open:

- **The wait.** Between the referral and the decision nothing is promised:
  whether work continues on other fronts, and what happens if no answer
  comes ([UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral)).
- **The third branch.** "Not established" from the organisational domain is
  neither branch of the alternative. An actor that cannot tell whether it
  may decide is not within its delegated authority.
- **One finding, both branches.** Adapting the work may fall within the
  coordinator's authority while altering the objective does not. The
  alternative is taken per decision, not per finding.
- **Recording.** "Where operationally significant" has no definition in the
  sources ([UK-34](./untangled-kitty-reconciliation.md#uk-34-what-makes-a-decision-operationally-significant)),
  and who judges it is open ([UK-35](./untangled-kitty-reconciliation.md#uk-35-who-judges-proportion)).

The acceptance material's review aid asks of contracts what this table
gives only in part: "Collaboration contracts describe intent,
responsibility, guarantees and uncertainty." The table states intent and
what is not promised. Responsibility for each guarantee is not stated in
any source. Journey UJ-10 confirms one separation the rows already make:
"A request for information is distinguishable from a request for
authorisation" (AC-10.3). UC-04 asks who may decide and is a request for
information; UC-13 refers a decision and is a request for authorisation.
"Pending authorisation does not constitute approval" (AC-10.4) is the
first cell of the UC-13 and UC-14 row above.

### Unresolved in this view

The commission's section 18 lists areas "not yet sufficiently elaborated to
prescribe their final semantics or implementation". Those that bear on these
two views, with where each is put to the Architect:

| Area (commission, section 18) | What this view could not say | Questions |
|---|---|---|
| "Semantic collaboration contracts and failure guarantees." | For every row: delivery, duplication, ordering and what a participant that was absent can learn. Whether light work must report the same facts as elaborately coordinated work. Whether the earlier catalogue rows may be read for Undertakings, Work Packages and attempts. Who asks Charter and the organisational domain, and who tells Events. | UK-16; UK-62; [DA-14](../cartography/questions.md#da-14-requests-for-information); [D-08](../../plans/open-decisions.md#left-to-solution-design) |
| The same, for refusal | Whether an actor may decline an allocation, a referral or an incorporation, and what follows (UC-07). | UK-66; UK-27; UK-46 |
| The same, for referral | What happens while a referral waits, or is never answered (UC-13, UC-14). | UK-36 |
| "The precise boundary between coordination and neighbouring execution responsibilities." | Where Execution Attempt sits, and so who reports UC-08 to UC-10. Who is the responsible actor in UC-06. Who establishes each ending. What a Work Package delegates to. | UK-30; UK-29; UK-31; UK-06 |
| "Required durability of coordination information." | Which of UC-01 to UC-21 must leave anything durable, for which work, and who decides. | UK-20; UK-34; UK-35; UK-54 |
| "Guarantees associated with current-state queries and historical reconstruction." | What UC-17 and UC-18 may be relied on for; whether they can disagree. | UK-19; UK-10 |
| "Fulfilment determination and associated authority." | The kind, the producer and the recipient of UC-21. | UK-14; DA-10 |
| "Incorporation and reconciliation." | Whose act UC-20 is, and the kind of UC-19. | UK-15; UK-08; UK-65 |
| "Contribution identity, provenance and external references." | What UC-11 refers to, and whether that reference survives. | UK-17 |
| "Dependency satisfaction, substitution and continued availability." | No interaction is listed for stating a dependency or learning that a contribution is no longer available; UCap-14 has no row in the collaboration table for that reason. Journey UJ-09 gives candidate criteria for the dependent's side (AC-09.1 to AC-09.5) and no interaction. | UK-13; UK-11 |
| "Resource disposition and recovery." | No capability and no interaction is listed. Journeys UJ-07, UJ-08 and UJ-17 give candidate criteria; who owes them is not stated. | UK-18 |

The UK questions are stated in full under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect).

## Critical notes

**Proposed here.** Points on which these two views may mislead or may be
wrong. A fuller challenge of the design is on the
[critical review](./untangled-kitty-critical-review.md).

1. **A list of capabilities invites a list of components.** Nineteen rows
   with labels look like a backlog. They are not one. The typo correction on
   [decisions and operational history](../../architecture/domain/decisions-and-operational-history.md)
   exercises most of them in a single exchange between two people. The
   opposite error is as near: reading nineteen rows as one package that
   comes whole. The emphasis on D-12 is against that reading.
2. **A table of interactions invites a catalogue of events.** Twenty-one
   labelled rows with kinds are close in form to what the commission says
   not to prescribe. The defence is thin: the labels are local, the phrases
   are descriptions, and no row is added to the collaboration catalogue. If
   the rows start being cited as names, the table should lose its labels.
3. **"Intended the same" appears in ten rows and is verified nowhere.** The
   capability table's sixth column states the direction of shared semantics.
   The property-by-property question is
   [UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property),
   and until it is answered the column is an expectation.
4. **"Events" as a participant is the riskiest word on the page.** The
   commission names it, so it is here. Drawn as a lifeline it reads as a
   service. It stands for up to four separable responsibilities (UCap-09 is
   before it; UCap-10 to UCap-12 are within it), and whether one thing
   carries all of them is exactly what is not to be assumed.
5. **The correspondence to X-rows is uneven.** Nine of twenty-one
   interactions have no catalogue row or only a near one: asking who may
   decide and its answer, accepting or declining, the start and interruption
   of an attempt, adaptation, asking the history, acceptance and
   incorporation. That is where the
   earlier model, written for Missions and transitions, is silent. It does
   not show that nine new exchanges are needed; several may be parts of
   existing rows.
6. **Some rows may be no interaction at all.** In direct invocation by a
   person, UC-07, UC-08 and UC-19 may be nothing more than the person
   continuing the conversation. Listing them risks implying that each must
   be expressed. The commission's own caution applies: "Do not interpret the
   twenty-plus sections of this commission as a requirement to create an
   equivalent number of Work Packages, phases, documents or approval gates."
7. **Four capabilities without a domain is a finding about the domain
   model.** Distribution, durable history, incorporation and the assessment
   of historical evidence sit between the existing domains. The page records that and proposes no new domain; the
   question is [UK-67](./untangled-kitty-reconciliation.md#uk-67-a-domain-for-events-history-and-incorporation).

## Open questions

Pointers only. Each is stated in full under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect).

| Id | Bears on |
|---|---|
| [UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning), [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking) | UCap-01, UC-01, UC-15 |
| [UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion) | The boundary between coordination and execution |
| [UK-08](./untangled-kitty-reconciliation.md#uk-08-result-outcome-contribution-and-acceptance) | UCap-16, UC-11, UC-19 |
| [UK-09](./untangled-kitty-reconciliation.md#uk-09-shared-progression-and-the-semantic-floor), [UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property) | UCap-05, UCap-08, UC-16 |
| [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities) | UCap-09 to UCap-12, UC-16 to UC-18 |
| [UK-13 to UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | The areas retained open; see [Unresolved in this view](#unresolved-in-this-view) |
| [UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements) | UCap-02, UC-15 |
| [UK-23](./untangled-kitty-reconciliation.md#uk-23-composition-and-relaxation-between-scopes), [UK-25](./untangled-kitty-reconciliation.md#uk-25-applicable-charter-or-applicable-governance), [UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor), [UK-27](./untangled-kitty-reconciliation.md#uk-27-an-arrangement-that-governance-does-not-permit) | UCap-03, UC-02, UC-03 |
| [UK-28](./untangled-kitty-reconciliation.md#uk-28-authority-and-authorisation) | UCap-04, UC-04, UC-05 |
| [UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment), [UK-30](./untangled-kitty-reconciliation.md#uk-30-where-execution-attempt-sits) | UCap-05, UCap-06, UC-06, UC-08 to UC-10 |
| [UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work), [UK-32](./untangled-kitty-reconciliation.md#uk-32-reliance-on-partial-results) | UC-07, UC-09, UC-10, UC-19 |
| [UK-34](./untangled-kitty-reconciliation.md#uk-34-what-makes-a-decision-operationally-significant), [UK-35](./untangled-kitty-reconciliation.md#uk-35-who-judges-proportion), [UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral), [UK-37](./untangled-kitty-reconciliation.md#uk-37-decision-provenance-and-operational-awareness) | UCap-11, UCap-13, UC-13, UC-14, UC-18 |
| [UK-39](./untangled-kitty-reconciliation.md#uk-39-evidence-and-the-three-placement-roles) | UCap-15, UC-20 |
| [UK-46](./untangled-kitty-reconciliation.md#uk-46-an-incomplete-or-contradictory-contract), [UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity) | An incomplete contract; durability |
| [UK-62](./untangled-kitty-reconciliation.md#uk-62-who-consults-charter-and-the-organisational-domain-and-who-tells-events) | UC-02 to UC-05, UC-16; who asks and who tells |
| [UK-65](./untangled-kitty-reconciliation.md#uk-65-acceptance-when-one-actor-performs-accepts-and-incorporates) | UC-19, UC-20 |
| [UK-66](./untangled-kitty-reconciliation.md#uk-66-refusal-and-work-silently-dropped) | UC-07; refusal |
| [UK-67](./untangled-kitty-reconciliation.md#uk-67-a-domain-for-events-history-and-incorporation) | UCap-10, UCap-11, UCap-16, UCap-19; the capabilities placed in no domain |
| [UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking), [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation), [UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work) | UCap-04, UCap-05, UC-06; accountability and authority between the organisational domain and coordination |

## Traceability

- [Reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md) of 11 December 2026: section 2, the established direction the rows are read against (arrangements not a partition; governance contexts and distinctions; operational history; lifetimes and placement).
- How this changed: the capability table first had a column "Direct invocation and Mission coordination", setting a directly invoked Governed Operation against work allocated within a Mission. It is now "Across arrangements", and UCap-19 was added for the assessment of historical evidence.
- [First commission](../../context/architect-direction-2026-12-11-untangled-kitty.md) of 11 December 2026: section 16 (capability view and collaboration view), which this page answers; section 12 (the five logical responsibilities, the three cautions on events and the instruction to identify guarantees); section 18 (outstanding design questions); section 19 (Hidden Treasure not commenced); section 20 (scope and authority). Sections 4 to 10, 13 and 14 are cited through the sibling pages.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md) of 11 December 2026: section 3 (the desiderata as guiding qualities; the emphasis on D-01 and D-12 and its reason); section 5 (UJ-07 to UJ-10, UJ-17, by identifier); section 10 (the review aid, "not an additional automated compliance gate"). Standing: agreed design direction and candidate criteria.
- [Design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md) of 11 December 2026: section 4 (Figure 3, shared work capabilities), section 9 (Figures 11 and 12), section 10 (placement, relaying Switchyard; the Switchyard synthesis is held as research evidence and is not used on this page) and section 13 ("Do not infer a service from a box in a diagram."; outstanding questions).
- [Architectural clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md#ecosystem-coherence-over-implementation-completeness) of 7 December 2026: capabilities independent of their realisations; the quotation on equally legitimate candidate realisations.
- Sibling pages of this undertaking, from which every row is derived: [undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md), [contextual governance](../../architecture/domain/contextual-governance.md), [work packages and execution](../../architecture/domain/work-packages-and-execution.md), [decisions and operational history](../../architecture/domain/decisions-and-operational-history.md), [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md) and the [reconciliation](./untangled-kitty-reconciliation.md).
- Earlier models followed for form and not changed: [capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md), [Charter's collaboration contracts](../cartography/charter-collaboration.md), the [collaboration catalogue](../../architecture/domain/collaboration-catalogue.md) (rows X-01 to X-50; none added or altered) and [interaction semantics](../cartography/interaction-semantics.md).
- [Collaborative execution](../../architecture/domain/collaborative-execution.md): the earlier wording on declining an assignment, quoted for UC-07.
