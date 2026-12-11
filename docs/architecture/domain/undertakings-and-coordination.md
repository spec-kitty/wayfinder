---
title: Undertakings and coordination arrangements
description: Undertaking as the pursuit of an Objective within an established scope, apart from how it is coordinated; Mission and Governed Operation as arrangements; Mission Types.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [untangled-kitty, domain-architecture, undertaking, operational-coordination, mission, mission-type, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: The decision and direction of 11 December are stated, not argued. Check the compounds of Mission, the narrowed critical review and the questions left open.
  - profile: kitty-maintainer
    guidance_text: An Undertaking is the pursuit of an Objective within an established scope. Mission and Governed Operation name arrangements; they are not two kinds that every piece of work must be sorted into.
  - profile: software-engineer
    guidance_text: Nothing here is a component, a record or a state. The arrangements are not engines or modes, and the characteristics are not configuration fields.
  - profile: innocent-bystander
    guidance_text: Deciding to do something is one thing. How the doing is organised is another, and it can change without the first changing.
related:
  - architecture/domain
  - architecture/domain/operational-coordination
  - architecture/domain/strategic-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/untangled-kitty-reconciliation
  - architecture/coordination-semantics
  - context/glossary
  - ref: context/architect-direction-2026-12-11-untangled-kitty-baseline
    note: The baseline instruction. Section 1 decides what an Undertaking is; section 2 asks for modelling restraint.
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: The reconciliation commission, section 2, is the established direction this page states.
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The first commission, sections 4, 6 and 7.
  - ref: context/design-debrief-2026-12-11-untangled-kitty
    note: The design debrief, sections 1, 2, 4 and 5.
  - ref: context/untangled-kitty-acceptance-material-2026-12-11
    note: The acceptance material. Desiderata D-01, D-12 and D-21 to D-27 and journeys UJ-01, UJ-02, UJ-03 and UJ-15 are cited from it by identifier.
sidebar:
  order: 18
---

# Undertakings and coordination arrangements

An Objective describes an intended outcome. An Undertaking is the pursuit of
an Objective within an established scope. How that pursuit is coordinated is
a separate matter, and it can change without the Undertaking becoming a
different one.
This page describes the Undertaking, the arrangements that coordinate it and
the reusable knowledge that may inform them.

*View: domain decomposition.*

Standing. The page uses these marks:

- **Decision (Architect), 11 December 2026**: what an Undertaking is, as
  section 1 of the Architect's
  [baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking)
  decides it.
- **Approved direction (Architect, 2026-12-11)**: "The introduction of
  Undertaking and the separation between undertaking identity and
  coordination arrangement are explicitly approved architectural directions."
  ([first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#4-principal-conceptual-abstraction),
  section 4).
- **Direction, 11 December 2026**: the "Established architectural direction"
  of the Architect's
  [reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#2-established-architectural-direction),
  section 2. It restates and refines the first commission, and where the two
  differ this page follows it.
- **Architect's direction (2026-12-11)**, **Candidate**, **Proposed here** and
  **Open**, as defined in the
  [legend on the reconciliation page](./untangled-kitty-reconciliation.md#marks).
  Section 2 of the reconciliation commission states the established direction, marked **Direction, 11 December 2026**. Statements of the first commission or the debrief that it does not restate keep the mark **Architect's direction (2026-12-11)**, and inferred consequences remain unapproved (first commission, section 17). This settles [UK-52](./untangled-kitty-reconciliation.md#uk-52-how-far-the-approval-of-11-december-extends).

Neither a decision on a concept nor approved direction is page approval.
This page is a draft.

*How this changed.* Until 11 December 2026 Wayfinder used one word, Mission,
both for the committed pursuit and for the coordinated arrangement. The
first commission of that day introduced Undertaking for the pursuit. The
reconciliation commission of the same day confirmed that Mission and
Governed Operation are names for recognisable arrangements, not a binary
classification. The baseline instruction of the same day decided the
Undertaking as "the pursuit of an objective within an established scope";
the earlier phrase, "committed pursuit of an Objective", is read as
compatible with it (**Candidate interpretation**, this page's reading). The earlier wordings are kept in the
[source records](../../context/founding-sources.md) and in the
[discrepancy register](./untangled-kitty-reconciliation.md#mission-undertaking-and-coordination)
(UKR-01); [below](#what-the-refinement-changes-for-mission) is a short
comparison.

## The established direction

**Decision (Architect), 11 December 2026.** What an Undertaking is:

- "An Undertaking represents the pursuit of an objective within an
  established scope."
- The objective and scope inform appropriate coordination arrangements,
  required roles and competencies, the allocation of responsibilities,
  applicable decision authority and operational execution. "These
  arrangements remain subject to contextual governance and organisational
  authority."
- "An Undertaking is identifiable and referenceable. Its objective, scope
  and operational arrangements may evolve through legitimate operations.
  Authorised actors determine whether to amend an existing Undertaking or
  establish another."
- "We do not require a separate commitment ontology, formal identity
  calculus or elaborate continuity mechanism."

So an Undertaking can be pointed at and referred to, it can change, and
people with the authority to do so decide whether a change amends it or
calls for a new one. Nothing more formal is asked of it.

**Direction, 11 December 2026.**

- **Independence from the arrangement.** An Undertaking is "independent of
  coordination arrangement, Mission Type, workflow, coordinating actor,
  topology, storage, formality or number of actors or Work Packages.
  Additional coordination structure need not change its identity." The same
  sentence calls it "committed pursuit of an Objective". **Candidate interpretation**
  (this page's reading, not part of the decision or the direction): that is
  compatible with the decision, as a pursuit taken up and not one merely
  considered. The decision requires no separate model of commitment, and
  what establishes an Undertaking stays open
  ([UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking)).
- **Mission and Governed Operation.** "These are useful names for
  recognisable coordination arrangements, not an exhaustive or necessarily
  mutually exclusive partition." Direct invocation, human-led coordination,
  autonomous dispatch without a recipe, reusable Mission Types, progressive
  formalisation and future arrangements are all accommodated. "Do not impose
  the implementation's binary classification."
- **Characteristics.** Coordination knowledge, coordinating actors, planning
  depth, decomposition, orchestration, concurrency, isolation, administrative
  formality, durability and traceability "vary independently".
- **Mission Types.** They "represent reusable coordination knowledge, not
  mandatory prerequisites".

```mermaid
flowchart TD
    O["Objective"] --> U["Undertaking"]
    U --> C["Operational coordination"]
    C --> A["Ad hoc or reusable approach"]
    C --> B["Human, agent or mechanism"]
    C --> D["Direct or decomposed work"]
    C --> F["Lightweight or elaborate formality"]
    C --> T["Concurrency and isolation"]
    C --> E["Durability and traceability"]
```

*The reconciliation commission's figure, section 2, redrawn. Each box below
operational coordination is a range along which an arrangement may sit, not a
choice between two kinds. The boxes are not components.*

The identity and continuity of an Undertaking are "sufficiently resolved for
the present architectural reference and capability assessment"
([UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking),
[UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity)).
**Open:** who is authorised to amend an Undertaking or establish another
([UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking));
what is and is not an Undertaking
([UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking));
the precise definitions of Mission and Governed Operation and any further
governance implications
([UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission),
[UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation)).

### The desiderata behind the direction

**Agreed design direction and candidate criteria (acceptance material,
11 December 2026).** The design desiderata are "the guiding qualities of
the intended operational coordination domain", offered as "a basis for
evaluating alternative realisations later". They are held, with their
wording, in the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md#3-design-desiderata);
the full list is set beside the quality attributes on
[placement and lifetimes](./placement-and-lifetimes.md#design-desiderata-d-01-to-d-27).
They are aids to reasoning, not features or checks. On this page a D-number
is always a desideratum, never one of the unrelated
[open decisions](../../plans/open-decisions.md) that share the form.

The source puts two first: "I would place particular emphasis on D-01 and
D-12." Its reason: "Our existing machinery appears to make several useful
capabilities available as an indivisible package. We want those capabilities
to be independently useful and composable."

| Desideratum | In the source's words | What it says of this page |
|---|---|---|
| D-01 Proportionate coordination | "Simple undertakings remain simple." | The subject is the undertaking. Simplicity is kept as an undertaking stays small; it is not a lighter product mode. |
| D-12 Composability | "Coordination, isolation, incorporation and assurance capabilities can be combined when needed." | The four named capabilities can each be used without the others. This is why the [characteristics](#characteristics-that-vary-independently) are independent: an arrangement takes what the work needs. |
| D-21 Incremental coherence | "meaningful assessable increments" | [Work Package](./work-packages-and-execution.md#work-package) |
| D-22 Decomposition independence | "decomposition does not unnecessarily prescribe execution arrangements" | Dividing the work does not settle where or in what order it is done ([decomposition and lanes](./work-packages-and-execution.md#decomposition-execution-arrangement-and-lanes)). |
| D-23 Selective concurrency | "sequencing and parallelisation reflect expected benefits, dependencies and interference" | Concurrency is chosen for a reason. It is not a default of any arrangement. |
| D-24 Proportionate orchestration | "bounded activity without unnecessary Mission-level administration"; refined: "distinguish orchestration sophistication from administrative overhead" | Two characteristics, not one: orchestration and administrative formality. The direction says the same: "Heavy orchestration can be administratively lightweight." |
| D-25 Recipe independence | A short formulation only | Read with the direction: Mission Types are "not mandatory prerequisites", and "A recipe does not dictate topology or administrative structure." What more D-25 was meant to say is not recorded. |
| D-26 Independent coordination dimensions | "(planning, orchestration, durability)"; a short formulation only | Three of the ten characteristics. The direction's list is the longer and the current one. |
| D-27 Context separation independent of physical topology | A short formulation only | [Dispatcher and specialists](./work-packages-and-execution.md#dispatcher-and-specialists) |

Three notes, **proposed here**:

- **D-24's wording predates the direction.** "Mission-level administration"
  reads now as the administration of a fuller coordination arrangement. It
  does not make Mission a level above other work, and the acceptance
  material's own note on status says Mission and Governed Operation "are
  non-exhaustive arrangements".
- **D-25 to D-27 cannot yet be applied.** The source records them "as short
  formulations, not expanded requirements". They are cited, and the
  direction's fuller statements are what this page rests on.
- **D-12 is the stronger claim.** D-01 could be met by a second, lighter
  path beside a heavy one. D-12 rules that out: the same capabilities,
  taken singly. That is the reading the [capability view](./capability-and-collaboration-views.md#capability-view)
  follows.

## The concepts

The current meaning of each concept. The quotations are from the first
commission (section 4) unless marked; where the reconciliation commission
refines a wording, its wording leads.

| Concept | Current meaning | Standing |
|---|---|---|
| **Project** | "A Project provides a context in which related Objectives and Undertakings are situated." | Architect's direction (2026-12-11). Its relation to organisation, repository and Goal is open ([UK-07](./untangled-kitty-reconciliation.md#uk-07-goal-and-project)). |
| **Objective** | "An Objective describes an intended outcome." The first commission adds "verifiable". | Direction, 11 December 2026 |
| **Undertaking** | "An Undertaking represents the pursuit of an objective within an established scope." It is identifiable and referenceable, it may evolve through legitimate operations, and it is independent of how it is coordinated. | Decision (Architect), 11 December 2026; independence is Direction, 11 December 2026 |
| **Operational coordination** | "The arrangement through which that Undertaking is organised and its progression managed." Also the name of the [domain](./operational-coordination.md) that is concerned with all such arrangements. | Architect's direction (2026-12-11) |
| **Mission** | A useful name for a recognisable arrangement that supports coordinated pursuit of an Objective. "Not necessarily recipe-driven or multi-actor" (debrief, section 2). | Direction, 11 December 2026. Precise definition open ([UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission)). |
| **Governed Operation** | A useful name for a recognisable arrangement: direct invocation of work under applicable governance. | Direction, 11 December 2026 (a useful name, not a partition); that it names the arrangement rather than the work is a supported consequence. Precise definition and governance implications open ([UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation)). |
| **Mission Type** | Reusable coordination knowledge: "a reusable approach to organising work, rather than a prerequisite for the existence of an Undertaking" (first commission, section 7). | Direction, 11 December 2026 |
| **Work Package** | A coherent unit of intended work, distinct from an execution attempt. | Direction, 11 December 2026. See [Work Packages and execution](./work-packages-and-execution.md). |
| **Task** | "An activity contributing to a Work Package result." | Architect's direction (2026-12-11) |
| **Execution Attempt** | "A particular occurrence of performing intended work." | Architect's direction (2026-12-11) |
| **Results** | "The outcomes or contributions produced through execution." "Results may be artefacts, findings, decisions or other outcomes." (debrief, section 1) | Architect's direction (2026-12-11) |

Actor, profile, role and lane are treated on
[Work Packages and execution](./work-packages-and-execution.md).

Mission and Governed Operation are not opposites. A piece of work is not
required to be one or the other, and an arrangement may fit both names, or
neither. The sources also use Governed Operation for the work itself: the
first commission's section 8 sets "directly invoked Governed Operations"
beside "Mission-allocated Work Packages". **Supported consequence:**
Governed Operation names the arrangement, that phrase is historical
wording, and the work is a *directly invoked Work Package*. The precise
definition and any governance implications remain open
([UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation)).

### What the relationships are not

**Architect's direction (2026-12-11)**, first commission, section 4: "Do not
interpret the conceptual hierarchy as a mandatory persistence hierarchy,
object inheritance hierarchy, aggregate structure or prescribed service
topology." And: "The introduction of a concept does not automatically require
the introduction of a corresponding software component or persistent entity."
The debrief says the same of its diagram: "These are semantic levels, not
compulsory records, phases or one-to-one containment relationships."

Each row above names a meaning that people and software need to be able to
tell apart. It does not say that a record of that name must be kept, that one
thing contains the next, that each has a lifecycle, or that a service exists
for it. An Undertaking is identifiable and referenceable; that is all the
decision asks of it, and it prescribes no record and no continuity mechanism
([UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity)).

**Direction, 11 December 2026**, on [modelling restraint](../../handbook/design-from-the-problem.md#modelling-restraint): "Not every
useful conceptual distinction requires a corresponding software
abstraction", and several independently meaningful facts "may legitimately
be established through one operation".

## The operational context

Redrawn from the debrief's Figure 1, with the debrief's labels and edges as
its [transcription](../../context/design-debrief-2026-12-11-untangled-kitty.md#1-the-operational-context)
has them. A reading, **proposed here**: a solid arrow reads *gives rise to*
or *is organised through*. The dashed arrows from Applicable Charter are
governance.

```mermaid
flowchart TD
    subgraph CTX["Operational context: organisation / project / repository"]
        P["Project"] --> O["Objective"]
        CH["Applicable Charter"] --> O
        O --> U["Undertaking"]
        U --> OC["Operational coordination"]
        OC --> GO["Direct invocation / Governed Operation"]
        OC --> MC["Mission coordination"]
        GO --> WP["Work Package"]
        MC --> WP
        WP --> A["Actor / role / profile / authority"]
        WP --> X["Execution attempt"]
        A --> X
        X --> R["Result"]
        MT["Mission Type (optional recipe)"]
        CH -.-> MT
        CH -.-> OC
        CH -.-> WP
        CH -.-> A
        CH -.-> X
        CH -.-> R
        MT -. informs .-> MC
    end
```

*Figure 1 (debrief, section 1).* "Governance applies to every relevant
subject, including undertaking and direct invocation; selected edges shown
for legibility. Organisation supplies decision rights. No class hierarchy
implied."

Four cautions for reading it:

- **Two branches, not a partition.** The figure draws direct invocation and
  Mission coordination as two branches because they are the two most
  recognisable arrangements. Under the direction of 11 December they do not
  exhaust operational coordination and are not necessarily mutually
  exclusive; the
  figure above it on this page is the better guide.
- **Governance edges are a selection.** The absence of a dashed arrow to
  Undertaking or to direct invocation does not mean governance is absent
  there. Governance may derive from organisational, project, repository,
  undertaking, coordination and work contexts
  ([contextual governance](./contextual-governance.md)).
- **One solid governance line.** The edge from Applicable Charter to
  Objective is drawn solid, as the transcription has it. The debrief does not
  say whether this differs in meaning from the dashed lines.
- **A box is not a service.** "Do not infer a service from a box in a
  diagram." (debrief, section 13.)

## Coordination arrangements

The first commission (section 6) names four illustrative arrangements. They
are points chosen because they are easy to recognise, in a space whose
dimensions are the characteristics [below](#characteristics-that-vary-independently).

| | Arrangement (first commission) | The debrief's name | What it is | Illustrative use |
|---|---|---|---|---|
| **A** | Direct invocation | Direct invocation | "An operator invokes a single specialist to perform a bounded Work Package." | "an editor is supplied with an existing document, relevant expectations and a request to perform an editorial pass." |
| **B** | Human-led coordination | Human-led Mission | "An operator manually invokes multiple Work Packages and coordinates their relationships." | The operator selects researchers, requests synthesis, commissions editorial work and obtains a final consistency review "without first defining a reusable Mission Type". |
| **C** | Autonomous coordination | Autonomous Mission | "A coordinating agent receives an objective, applicable governance and delegated authority." It decides which specialists to invoke, how to decompose, which dependencies matter and how the undertaking progresses. | "Dispatcher elaborates the graph and selects specialists as knowledge emerges." (debrief, section 4) |
| **D** | Recipe-driven coordination | Recipe-driven Mission | "A reusable Mission Type informs the organisation of work." | "Reusable approach informs coordination; contextual discretion remains." (debrief, section 4) |

Points the first commission attaches to particular rows:

- **A:** "No heavyweight specification, planning or Mission scaffolding is
  inherently necessary."
- **C:** "The complete execution graph need not be known before execution
  commences." From the debrief, section 3: "Autonomous does not mean
  ungoverned."
- **D:** the recipe "may prescribe or recommend activities, collaboration
  relationships, relevant competencies, assessments and decision practices",
  and "may also deliberately permit contextual discretion and progressive
  elaboration."

Four journeys of the acceptance material probe the same ground from the
participant's side. They are candidate criteria, cited and not copied.

| Journey | Its intent or title | Bears on |
|---|---|---|
| [UJ-01](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-01--a-simple-individual-undertaking) | "Perform a small, well-understood task and communicate its outcome." | A. "Completion does not require unnecessary administrative activity" (AC-01.4), and the outcome still "remains intelligible to another participant" (AC-01.3). Light, and still accountable. |
| [UJ-02](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-02--parallel-independent-contributions) | "Obtain several contributions without requiring contributors to work synchronously or interfere with one another." | B, C or D with concurrent packages. Its actors are a "Coordinator and multiple contributors"; it does not say whether the coordinator is a person, an agent or a recipe's interpreter. |
| [UJ-03](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-03--collaborative-work-in-a-shared-environment) | "Develop a shared result without unnecessarily isolating each participant." | None of A to D as drawn. Several actors hold one piece of work together. The source calls it "an important counterexample to treating lanes as a universal abstraction"; it is equally a counterexample to reading every arrangement as one actor per package. |
| [UJ-15](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-15--alternative-execution-arrangements) | Alternative execution arrangements | The isolation and concurrency characteristics, not the letters: "Isolation is available without becoming universally mandatory" (AC-15.4); "Coordination semantics remain consistent across supported arrangements" (AC-15.3). |

The journeys do not use the letters A to D, and none distinguishes a
Mission from a Governed Operation. They vary the number of actors, whether
work is shared, and where it is done. That is further support for reading
the four arrangements as recognisable points and not as kinds.

The debrief calls B, C and D Missions and A a Governed Operation. Those are
useful names. They do not sort all work into two kinds: an operator who
follows a recipe by hand for a single package, an undertaking that is being
progressively formalised, and arrangements not yet described all fit the
model without first being placed on one side of a line.

### Not four engines or modes

**Architect's direction (2026-12-11)**: "These are illustrative combinations
of independently varying concerns, not necessarily four distinct execution
engines or mandatory product modes." A real undertaking may sit between them,
or change position as it goes.

### Characteristics that vary independently

**Direction, 11 December 2026**: "Coordination knowledge, coordinating
actors, planning depth, decomposition, orchestration, concurrency, isolation,
administrative formality, durability and traceability vary independently.
Heavy orchestration can be administratively lightweight. A single actor may
require substantial coordination. A recipe does not dictate topology or
administrative structure."

The explanations and examples are readings, **proposed here**.

| Characteristic | What it asks | Example of it varying by itself |
|---|---|---|
| **Coordination knowledge** | Where the way of organising the work comes from: improvised, the coordinator's judgement, a reusable Mission Type, a composition of several. | An operator may follow a recipe by hand; an autonomous coordinator may work with no recipe at all. |
| **Coordinating actors** | Who keeps the work coherent: an operator, a coordinating agent with delegated authority, a mechanism, or several of these. | B and C can coordinate the same packages; only who coordinates differs. |
| **Planning depth** | How much is worked out before execution begins. | "A single actor may need substantial coordination; multiple actors may need little formal planning." (debrief, section 4) |
| **Decomposition** | Whether the work is done directly or divided into several Work Packages. | The same editorial pass may be invoked directly, or be one package among several. |
| **Orchestration** | How elaborate the handling of sequencing, dependencies and convergence is. | Six packages done one after another need little; two that must converge on one result may need more. |
| **Concurrency** | Whether pieces of work proceed at the same time. | Three research strands may run at once or one after another, under the same recipe. |
| **Isolation** | Whether pieces of work need separate places or copies to avoid interfering. | Separate specialist sessions do not by themselves need separate branches or environments ([placement and lifetimes](./placement-and-lifetimes.md)). |
| **Administrative formality** | How much ceremony surrounds the work: plans, approvals, documents. | Heavily orchestrated work may need almost none; a single package in a regulated setting may need a great deal. |
| **Durability** | How long, and how reliably, information about the coordination must be kept. | A typo correction and a regulated release differ here even if each is a single package. |
| **Traceability** | What must remain intelligible afterwards about intent, responsibility, decisions, work, results and outstanding obligations. | Proportionate: the five corrections of a typo pass leave what ordinary execution leaves ([decisions and operational history](./decisions-and-operational-history.md#the-typo-example)). |

The first commission listed six concerns: coordination arrangement,
coordinating actor, source of approach, planning depth, orchestration
sophistication and required durability of coordination information. The ten
characteristics refine them. *Coordination arrangement* is described by
decomposition and orchestration, *source of approach* by coordination
knowledge, and durability is joined by traceability. The figure in
[the established direction](#the-established-direction) groups the ten into
six boxes; planning depth and orchestration are not drawn there. The
desideratum D-26 names three of them, "planning, orchestration, durability",
and D-24's refinement separates a fourth, administrative formality, from
orchestration
([above](#the-desiderata-behind-the-direction)).

"Vary independently" is best read as *not determined by one another*, not as
*every combination is useful*. Deep planning with nothing durable, or a
required recipe with no trace of which recipe was used, are improbable
combinations. **Proposed here.**

### What the arrangements share

Redrawn from the debrief's Figure 3.

```mermaid
flowchart TD
    OC["Operational coordination"] --> DI["Direct invocation"]
    OC --> MC["Mission coordination"]
    OC -.-> FA["Future arrangement"]
    DI --> SW["Shared work capabilities: Allocation / execution / progression / results / events"]
    MC --> SW
    FA -.-> SW
    style FA stroke-dasharray: 5 5
```

*Figure 3 (debrief, section 4).* "Shared semantic contract, not a prescribed
plugin system." Its lowest box has two lines in the original, joined here by
a colon.

Whatever the arrangement, the work beneath it means the same thing: a Work
Package allocated, attempted, progressed and producing results is the same
kind of thing however it came to be done. **Direction, 11 December 2026**:
"Shared semantics should support direct and elaborate coordination without
requiring the package to know its enclosing mechanism." That proposition is
on [Work Packages and execution](./work-packages-and-execution.md#the-proposition).
The dashed box says the list of arrangements is not closed. It does not say
that arrangements are pluggable modules behind an interface, and "Shared work
capabilities" is not a component.

### Progressive elaboration

**Architect's direction (2026-12-11)**: "An undertaking may acquire
additional coordination as its needs become apparent. Such progressive
elaboration should not unnecessarily require restarting the undertaking,
duplicating records or changing the identity of already established work."
**Direction, 11 December 2026**: "Do not restart or retrospectively
reconstruct an Undertaking merely because its coordination becomes more
elaborate."

An illustration, **proposed here**. An operator asks an editor for an
editorial pass on a paper (A). The editor reports that one section rests on
a claim with no support. The operator asks a researcher to look into it and
then a writer to redraft the section (B). The Undertaking is the same one
throughout. The editorial Work Package already done keeps its identity and
its result. Nothing is restarted, and nothing done under A has to be
re-recorded because coordination was added. Nothing turns on naming the
moment it "became a Mission".

The word "unnecessarily" matters. The design should not impose such costs
without need; it does not promise that a change of arrangement never costs
anything. Whether an Undertaking may also shed coordination, or be served by
several arrangements at once, is **Open**
([UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements)).

## Mission Types as reusable coordination knowledge

**Direction, 11 December 2026**: "Mission Types represent reusable
coordination knowledge, not mandatory prerequisites. Ad hoc approaches,
reusable recipes, contextual compositions and progressively developed
approaches are valid. Repeated useful collaboration may be codified."
"Historical terminology must not constrain the capability."

The first commission (section 7): "Reusable approaches may be designed
prospectively or derived from operational experience." Whether a Mission
Type is available, recommended or required in a context is a matter of
applicable governance (first commission, section 5), not a property a recipe
gains through use. That is what the debrief's "optional unless governance
requires it" points at.

### The structured writing example

The first commission's example: "an operator may repeatedly coordinate a
writing undertaking through research, synthesis, drafting, editorial review,
formatting and conceptual consistency assessment. Having discovered that this
arrangement is useful, the operator may formalise its collaboration logic as
a reusable Structured Writing Mission Type."

Redrawn from the debrief's Figure 4.

```mermaid
flowchart TD
    I["Idea and original intent"] --> RC["Research: corroborate"]
    I --> RP["Research: counterpoints"]
    I --> RA["Research: alternatives"]
    RC --> S["Synthesis and drafting"]
    RP --> S
    RA --> S
    S --> E["Editorial pass"]
    E --> L["Layout / formatting"]
    L --> C["Architect / researcher consistency review"]
    C -. feedback .-> S
    C --> R["Result"]
```

*Figure 4 (debrief, section 5).* "Structured writing example; actual package
count and iteration are contextual."

The figure is one shape such an undertaking may take, not a lifecycle
definition. The same shape can be coordinated by hand, by a coordinating
agent, or informed by a recipe.

### The learning loop

The first commission asks that the loop be preserved, in five steps:

1. "Pursue an objective."
2. "Perform and coordinate work."
3. "Reflect upon effectiveness and contextual applicability."
4. "Codify a reusable approach where useful."
5. "Select and adapt that approach in subsequent undertakings."

Redrawn from the debrief's Figure 5.

```mermaid
flowchart TD
    U["Undertake work"] --> CE["Coordinate and execute"]
    CE --> RF["Reflect on effectiveness and conditions"]
    RF --> CD["Codify reusable Mission Type"]
    CD --> SA["Select / adapt under Charter"]
    SA -.-> U
```

*Figure 5 (debrief, section 5).* "Recipes may emerge from practice or be
designed prospectively."

The loop describes a relationship between practice and recipes. It is not a
process that must be run, and its boxes are not stages, records or services:
"Do not introduce a mandatory recipe-authoring lifecycle or organisational
learning service merely to represent this relationship." (first commission,
section 7.) The words "where useful" in step 4 mean that most undertakings
codify nothing.

### What a recipe should and should not capture

**Architect's direction (2026-12-11)**:

- "Repeated use alone does not establish effectiveness, general applicability
  or normative authority."
- "A reusable recipe should capture useful collaboration logic, conditions,
  rationale and discretion rather than blindly reproducing one historical
  execution trace."

| A recipe captures | Meaning (reading, **proposed here**) |
|---|---|
| Collaboration logic | Which kinds of work relate to which, and what passes between them. |
| Conditions | When the approach fits, and when it does not. |
| Rationale | Why it is arranged so, so that someone adapting it knows what they would be giving up. |
| Discretion | What is deliberately left to whoever coordinates in context. |

The first quoted sentence separates three things that are easy to run
together: that an approach was used often, that it works, and that anyone is
bound to follow it.

**What remains open about Mission Types.** Two points are genuine and
stay **Open** ([UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)):

- **Enforceable and advisory parts.** The glossary's earlier description of a
  Mission Type as configuration with "lifecycle definitions, guards and
  assets" describes something interpreted and enforced. A recipe that "may
  prescribe or recommend" and "may also deliberately permit contextual
  discretion" covers more. Guards carry guarantees, so how a recipe's binding
  parts are told from its advisory parts matters; it belongs with the
  distinction between guidance and obligations on
  [contextual governance](./contextual-governance.md).
- **Work with no Mission Type.** Where a lifecycle or definition comes from
  for work that no recipe informs, and how Mission Type and Mission definition
  relate ([DA-09](./questions.md#da-09-mission-type-mission-definition-and-the-founding-wording)).

## The compounds of Mission

Several terms were coined while Mission meant every committed pursuit. Each
is given here with a current meaning stated against the current
understanding. **Proposed here**, except where a source is quoted. None is
renamed: renaming is a decision for the Architect, and whether the compounds
are decided one by one or as a set is
[UK-70](./untangled-kitty-reconciliation.md#uk-70-homonyms-and-the-compounds-of-mission).

| Term | Current meaning | What is still open |
|---|---|---|
| **Mission Type** | Reusable coordination knowledge, which may inform any arrangement. Not a prerequisite for an Undertaking. | Its enforceable parts, and its relation to Mission definition ([UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)). |
| **Mission Proposal** | A proposed undertaking: an Objective considered for pursuit, with no commitment yet. The glossary's definition already says "proposed undertaking"; only the name carries the earlier sense. | The name ([UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning)). |
| **Commissioning** | Establishing an authorised commitment to pursue an Objective, which establishes an Undertaking. Choosing or setting up an arrangement, a Mission among them, is a separate act and may come later or not at all. Follows from "Commitment establishes the undertaking." (debrief, section 1). | Who commissions ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)); whether every direct invocation is a commissioning ([UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning), [UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking)). |
| **Child Mission** | The pursuit to which a Work Package delegates its fulfilment, however that pursuit is coordinated. Its outcome is evidence for the parent package, not its fulfilment. | Whether it is a further Undertaking, with a commitment of its own, or coordination of the same package ([UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion)). |
| **Mission Engine** | The logical responsibility for operational coordination. Its name is older than the distinction. | Whether it covers every arrangement, the working reading, or Mission coordination only ([UK-03](./untangled-kitty-reconciliation.md#uk-03-the-mission-engine-and-the-canvas)). |
| **Mission definition** | The applicable configuration for coordinated work: lifecycle definitions, transition requirements, guards and assets, as Charter determines. | Whether work with no Mission Type has one ([UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)). |
| **Progression** | How far intended work, or its coordination, has come, as a sequence of transitions. The first commission separates "Mission coordination state" from "Work Package progression"; one word covers both. | What progression is shared across arrangements ([UK-09](./untangled-kitty-reconciliation.md#uk-09-shared-progression-and-the-semantic-floor)); what history is authoritative ([UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). |

The meanings are carried into the [glossary](../../context/glossary.md#coordination),
which keeps one current definition per term.

## What the refinement changes for Mission

A short comparison, kept for readers of earlier pages. The earlier record is
not rewritten; its home is the
[source record of 7 December](../../context/architect-direction-2026-12-07-operation-cartography.md).

| | 7 December 2026 | 11 December 2026 |
|---|---|---|
| **Wording** | "An undertaking to which we have committed in pursuit of an Objective." | A useful name for a recognisable arrangement supporting coordinated pursuit of an Objective. |
| **What the word covers** | Every committed pursuit. | One kind of recognisable arrangement. The committed pursuit is the Undertaking. |
| **Small, directly invoked work** | A Mission, or nothing. | An Undertaking coordinated by direct invocation, with no Mission. Whether every request establishes an Undertaking is open ([UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking)). |

The first commission: "Earlier working definitions in which Mission
represented every committed pursuit of an objective should be reconciled with
this refinement." "Mission" is not replaced by "Undertaking" mechanically:
each earlier use is read for which of the two it means (UKR-01).

### What stays true

| Statement of 7 December | Now |
|---|---|
| A pursuit comes into existence through commitment, "not merely through considering possible work". | Said of the Undertaking: "Commitment establishes the undertaking." (debrief, section 1) |
| One Objective may motivate several Missions. | Read as *one Objective may motivate several Undertakings*. **Proposed here** ([UK-22](./untangled-kitty-reconciliation.md#uk-22-one-objective-and-several-undertakings)); nothing in the sources of 11 December contradicts it. |
| Termination is a property of the lifecycle; fulfilment is a property of the undertaking relative to its objective. | Strengthened: "Fulfilment of objective differs from termination of pursuit." (debrief, section 8) |
| Objective belongs conceptually with strategic intent; operational coordination "consumes objectives in the context of committed undertakings" ([DA-03](./questions.md#da-03-where-objective-sits)). | Unchanged. |

## Critical review

**Proposed here** and **Open**. These points concern the concepts around the
approved direction, not the direction itself.

Four points in an earlier version of this review asked where the line falls
between a Governed Operation and a Mission: whether a one-package, human-led
Mission differs from a Governed Operation, where a Mission begins, whether
Governed Operation is a second concept or a second name, and whether Mission
remains needed. The direction of 11 December removes their premise: no
binary classification is imposed, so no line has to be drawn, and nothing
should depend on whether an arrangement is called a Mission. What remains is
narrower and stays with
[UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission)
and [UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation):
the precise definitions, and any governance implication. If governance may
require a Mission Type for some work, the requirement attaches to the
coordination knowledge used, one of the characteristics, and not to a
category the work must first be sorted into. **Proposed here.**

**1. Can an Undertaking be told from its Objective for trivial work?** For
five typographical corrections the operator's request states the outcome
wanted, commits to it and invokes the work in one sentence. Objective,
Undertaking, direct invocation and Work Package are then four meanings of
one act. That is consistent with "semantic levels, not compulsory records",
and it is the intended reading. The risk is that a later design gives each
level a record because each has a name. The guardrail of the first
commission's section 4 is the defence, and the direction on
[modelling restraint](../../handbook/design-from-the-problem.md#modelling-restraint) now says the same in general: several
independently meaningful facts "may legitimately be established through one
operation". On the other side, the decision asks that an Undertaking be
identifiable and referenceable, and asks for no continuity mechanism
([UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity);
[Work Packages and execution](./work-packages-and-execution.md#critical-review)).

**2. Is the commitment always deliberate?** "Commitment establishes the
undertaking." For direct invocation the commitment is implicit in asking. For
an autonomous coordinator that decides further work is needed, whether that
work is part of the same Undertaking or a new commitment that needs authority
is a real question. The first commission answers part of it: "The technical
ability to spawn a specialist does not establish authority to delegate
arbitrary work or commission additional objectives" (section 10). Work that
accretes, or is seen afterwards to form one pursuit, has no datable
commitment at all
([UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking)).
The decision of 11 December takes the weight off the act: no commitment
ontology is required, and "Authorised actors determine whether to amend an
existing Undertaking or establish another." What remains is who is
authorised
([UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking)).

**3. Does the hierarchy flatter the tidy case?** Figure 1 runs from one
Objective to one Undertaking. Earlier material has one Objective motivating
several pursuits, Work Packages delegating to further pursuits, and research
whose finding changes the Objective itself (see
[decisions and operational history](./decisions-and-operational-history.md)).
The figure does not deny these, but a reader could take it for a tree.

**4. What makes an Undertaking the same Undertaking?** This point asked for
an identity criterion and found none in the sources. The Architect has since
decided it, without a formal criterion (**Decision (Architect), 11 December
2026**).

| What the point asked | Now |
|---|---|
| Not the arrangement | Settled. "Additional coordination structure need not change its identity." (Direction, 11 December 2026) |
| Not the Objective | Still a reading: *one Objective may motivate several Undertakings* ([UK-22](./untangled-kitty-reconciliation.md#uk-22-one-objective-and-several-undertakings)). |
| What it is | Decided. "An Undertaking represents the pursuit of an objective within an established scope." It is "identifiable and referenceable". No "formal identity calculus" is required. |
| Whether it survives a change of Objective | Decided. "Its objective, scope and operational arrangements may evolve through legitimate operations. Authorised actors determine whether to amend an existing Undertaking or establish another." |
| Which domain holds it | Not stated. A question of placement, kept as an operational question under [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking) ([DA-03](./questions.md#da-03-where-objective-sits)). |
| Who answers for it, and who is authorised to amend or establish one | Open. A party is named for a Work Package, none for the Undertaking ([UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking)). |

An assessment asked whether a capability preserves undertaking identity can
ask whether an Undertaking stays identifiable and referenceable through a
change of arrangement, objective or scope. It need not look for a record
([UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking)).

## Open questions

Each question is stated in full under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect),
whose topics form the
[architectural worklist](./untangled-kitty-reconciliation.md#architectural-worklist).

| Id | Question, in short |
|---|---|
| [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking), [UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity) | Sufficiently resolved by the decision of 11 December. Kept, as operational questions where consequential: what makes a scope established, which domain holds the concept, and what a reference to an Undertaking must survive where a guarantee relies on it. |
| [UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking) | Who answers for an Undertaking, and who is authorised to amend one or establish another. |
| [UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking) | What is and is not an Undertaking, and by what act one is established. |
| [UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission), [UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation) | The precise definitions of Mission and Governed Operation, and any governance implications, given that they are not a partition. |
| [UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning), [UK-70](./untangled-kitty-reconciliation.md#uk-70-homonyms-and-the-compounds-of-mission) | The names of Mission Proposal, Commissioning and the other compounds of Mission. |
| [UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe) | A Mission Type's enforceable and advisory parts; what applies to work with no Mission Type. |
| [UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion) | What a Work Package delegates its fulfilment to. |
| [UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements) | Several arrangements at once, or a move to a lighter one. |
| [UK-22](./untangled-kitty-reconciliation.md#uk-22-one-objective-and-several-undertakings) | One Objective and several Undertakings. |
Already open elsewhere: who may establish an Undertaking, and with what
authority ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)
and the [organisational domain](./organisational-domain.md)); where Objective
sits ([DA-03](./questions.md#da-03-where-objective-sits)).

## Traceability

- [Baseline instruction of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md): section 1, the decision on
  Undertaking, quoted under [the established direction](#the-established-direction)
  and in [the concepts](#the-concepts); section 2, modelling restraint,
  whose home is the [handbook](../../handbook/design-from-the-problem.md#modelling-restraint).
- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md),
  section 2: Objective and Undertaking; Mission and Governed Operation, with
  the figure redrawn under [the established direction](#the-established-direction);
  independently varying characteristics; Mission Types; Work Packages and
  attempts. Section 6 asks for this page to state current understanding
  directly.
- [First commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty.md):
  section 4 (the concepts; the approved direction), section 6 (the four
  arrangements and six concerns), section 7 (Mission Types), with single
  sentences from sections 5, 10 and 12.
- [Acceptance material of 2026-12-11](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  section 3 (D-01, D-12, D-21 to D-27; the emphasis on D-01 and D-12; the
  refinement of D-24); section 5 (UJ-01, UJ-02, UJ-03, UJ-15). Standing:
  agreed design direction and candidate criteria, "not blanket ratification
  of implementation consequences".
- [Design debrief of 2026-12-11](../../context/design-debrief-2026-12-11-untangled-kitty.md):
  section 1 (Figure 1), section 2 (working vocabulary), section 4 (Figure 3
  and the arrangements table), section 5 (Figures 4 and 5); single sentences
  from sections 3, 8 and 13.
- How the page changed: it first described Mission and Governed Operation as
  two kinds of arrangement and set the earlier and later definitions of
  Mission side by side, with dated notes. The second pass of 11 December
  rewrote it to the reconciliation commission. The first-pass reasoning is
  kept in the [discrepancy register](./untangled-kitty-reconciliation.md#mission-undertaking-and-coordination)
  (UKR-01, UKR-05) and in the question entries linked above.
- [Glossary](../../context/glossary.md#coordination): Undertaking, Mission,
  Governed Operation, Mission Type and the compounds of Mission.
- [Domain architecture questions](./questions.md): DA-03, DA-08 and DA-09,
  with the responses of 7 December 2026.
- [Coordination semantics](../coordination-semantics.md): recursive
  composition, for the child Mission wording.
