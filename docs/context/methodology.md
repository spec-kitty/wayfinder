---
title: Objective & Collaboration-Driven Development (OCDD)
description: Wayfinder's principal methodology - its definition, seven principles, relation to other approaches and to the architecture, the initiatives around it, and its limits.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Explanation
tags: [untangled-kitty, ocdd, methodology, candidate, intended-architecture]
audience:
  - profile: innocent-bystander
    guidance_text: Start here to learn how the people and agents behind Wayfinder work together. The first three sections need no prior knowledge.
  - profile: software-engineer
    guidance_text: OCDD does not replace specifications, behavioural examples or tests. Read the section on other approaches, then the mapping to the architecture.
  - profile: kitty-maintainer
    guidance_text: The initiatives and convergence sections say what is and is not implied for existing components. Nothing here changes release or recovery guarantees.
  - profile: architect
    guidance_text: The decision and the working definition are quoted from your commission. The elaborations, illustrations and open questions are for you to confirm or correct.
related:
  - context/methodology-in-practice
  - context/vision
  - context/principles
  - operations/ways-of-working
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - handbook/evolutionary-assessment
  - ref: context/architect-direction-2026-12-11-ocdd
    note: The supplementary commission that approves the name and the working definition.
  - ref: context/design-debrief-2026-12-11-ocdd
    note: The methodology debrief the commission names as its primary source.
---

# Objective & Collaboration-Driven Development (OCDD)

How the people and agents who develop the Spec Kitty ecosystem intend to work
together: agree what is sought, agree what each may expect of the others, and
leave the manner of doing the work to those who do it.

> [!NOTE]
> **Approved direction (Architect, 2026-12-11).** Two things on this page are
> approved, and only these two:
>
> 1. The decision: "The Architect approves Objective & Collaboration-Driven
>    Development (OCDD) as the principal methodology of Wayfinder."
>    ([supplementary commission](./architect-direction-2026-12-11-ocdd.md#1-architectural-and-methodological-decision),
>    section 1).
> 2. The name, and the "current working definition" (section 2):
>    «Objective & Collaboration-Driven Development is an approach to
>    purposeful development in which heterogeneous actors collaborate towards
>    shared objectives, guided by contextual governance, explicit
>    collaboration contracts and delegated decision authority, whilst
>    retaining discretion over the manner of fulfilment.»
>
> Approved direction is not page approval. This page is a draft. Everything
> else on it is elaboration: statements quoted from the commission or the
> [methodology debrief](./design-debrief-2026-12-11-ocdd.md) are the
> **Architect's direction (2026-12-11)**; illustrations and readings are
> **proposed here** unless marked otherwise. The commission calls the
> definition a *working* definition, and this page keeps that word.

## The definition, read slowly

A newcomer can read the definition one phrase at a time. The readings in the
right-hand column are **proposed here**; the phrases are the Architect's.

| Phrase | Plain reading |
|---|---|
| "purposeful development" | Work that is meant to bring something about. Software is one case, not the only one. |
| "heterogeneous actors" | People, software agents and deterministic tools, each able to do different things. |
| "collaborate towards shared objectives" | They work on the same intended outcome, and know what it is. |
| "contextual governance" | The principles, values and constraints that apply depend on where and for whom the work is done. |
| "explicit collaboration contracts" | What each party may expect of the others is stated, not assumed. |
| "delegated decision authority" | Who may decide what has been allocated by someone entitled to allocate it. |
| "discretion over the manner of fulfilment" | Within those limits, the actor doing the work chooses how. |

The commission closes with a three-line guiding principle, which the debrief
repeats (page 1):

> Be deliberate about intent.
> Be explicit about expectations.
> Be flexible about execution.

The three lines correspond to objectives, collaboration contracts and actor
discretion. They sit beside the ecosystem's existing motto, "Coordinate
through contracts. Collaborate through events. Specialise through
configuration." ([vision](./vision.md)); the commission does not replace it.

## Rationale and history

**Architect's direction (2026-12-11)**, commission section 1. The name
"reflects an important development in our understanding of the ecosystem we
are designing":

- "We are not exclusively constructing a spec-driven development ecosystem,
  nor an ecosystem specifically concerned with AI-assisted software
  development."
- "We are developing an ecosystem that enables heterogeneous actors to
  collaborate towards shared objectives, guided by contextual governance,
  explicit collaboration contracts, appropriate competencies and delegated
  decision authority."
- "Software development is our principal proving ground, but the underlying
  principles are applicable to other purposeful undertakings."

This continues a line Wayfinder already held. The [vision](./vision.md)
describes Spec Kitty as "a domain-agnostic system for effective work
coordination and execution", in which software development "does not define
the domain". OCDD gives that position a name and a set of principles for how
the work is conducted.

**What changed, and when.** OCDD was approved on 11 December 2026. Before
that date no Wayfinder page names a methodology, and earlier pages and source
records are not rewritten to suggest otherwise. The commission speaks of "the
ecosystem's earlier spec-driven development orientation" (section 8D) and
asks that historical descriptions of it be preserved "where they remain
relevant to its evolution". That orientation is where the ecosystem came
from, and the product's name still carries it. Specifications remain a
practice OCDD can use (see
[Relationship to other approaches](#relationship-to-other-approaches)).
Wayfinder's own pages written before 11 December do not use the phrase
"spec-driven"; the commission is this page's source for the description.

## The seven principles

The commission lists seven supporting principles, and directs: "These
principles should be elaborated and illustrated, not converted into a
mandatory procedural checklist." It adds: "The methodology deliberately
preserves room for contextual judgement." (section 2).

So this section is elaborated and illustrated, not converted into a mandatory
procedural checklist. Nobody is asked to show adherence to seven items. A
principle is something to reason with when deciding how to do a piece of
work.

For each principle the table gives the commission's wording and the debrief's
"practical meaning" (debrief section 01), both quoted. The subsections add a
short elaboration and one illustration, **proposed here**, and the page that
carries the principle in the architecture.

| Principle | Commission, section 2 | Debrief, "practical meaning" |
|---|---|---|
| Objective-driven | "establish intent, purpose and desired outcomes." | "Establish purpose and verifiable outcomes; distinguish objective, undertaking and coordination." |
| Contract-first | "establish collaboration expectations, responsibilities, boundaries and guarantees." | "Clarify expectations, responsibilities, boundaries, guarantees and failure semantics." |
| Contextually governed | "apply relevant principles, values, constraints and ways of working." | "Resolve relevant Charter principles, values and constraints; distinguish advice, obligation and enforcement." |
| Actor-centric | "leverage appropriate competencies, judgement and delegated authority." | "Use human, agent and deterministic capabilities appropriately; distinguish role, profile, authority and technical permission." |
| Proportionately coordinated | "organise work according to the actual needs of the undertaking." | "Select direct, human-led, autonomous or recipe-informed coordination according to need." |
| Evidence-informed | "assess outcomes, preserve accountability and learn from experience." | "Assess outcomes and record consequential decisions; preserve provenance and distinguish historical evidence from current applicability." |
| Evolutionary | "adapt both the product architecture and the ways of working." | "Learn from practice, codify useful recipes and adapt product and production architecture. Preserve understanding and guarantees rather than sunk code." |

### Objective-driven

Work starts from what is sought and how one would know it had been achieved.
The objective, the commitment to pursue it (the Undertaking) and the way the
pursuit is organised are three different things; changing the third does not
change the first two.

*Illustration.* "Readers can find the methodology from the README" is an
objective. "Add a link in the second paragraph" is one way of meeting it. An
actor given only the second cannot tell whether a better way exists.

Carried by [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md).

### Contract-first

Before actors depend on one another, they establish what each may rely on:
who is responsible for what, where the boundaries are, what is guaranteed,
and what happens when something fails. A contract here is a semantic
collaboration contract, a stated expectation. It is not necessarily a schema,
an interface file or a legal document.

*Illustration.* A writer commissioned to draft one page is told which file is
theirs, which sources govern, and what to hand back. The writer can then work
without asking permission at each step, and the commissioner knows what to
expect.

Carried by [Work Packages and execution](../architecture/domain/work-packages-and-execution.md)
and the [collaboration catalogue](../architecture/domain/collaboration-catalogue.md).

### Contextually governed

The governance that applies is resolved for the context of the work. It is
not one fixed rulebook, and it is not attached only to the actor. Three
things are kept apart: advice, obligation and enforcement. Wayfinder already
separates guides, signposts, signals and guards
([behavioural influence](../architecture/domain/behavioural-influence.md)).

*Illustration.* The same editing agent works in two repositories. In one, a
house style is advice. In the other, a regulated one, a named reviewer must
authorise publication. The agent is the same; the applicable governance is
not.

Carried by [Contextual governance](../architecture/domain/contextual-governance.md)
and the [Charter domain](../architecture/domain/charter-domain.md).

### Actor-centric

Work is given to actors who are able to do it, and their judgement is used.
Four things are kept apart: the role an actor fills, the profile that
describes it, the decision authority it has been given, and what the tooling
technically allows it to do.

*Illustration.* An agent with write access to a repository is technically
able to merge. Whether it may merge depends on an explicit instruction from
someone authorised to give it
([ways of working](../operations/ways-of-working.md#proposing-changes-and-merging)).

Carried by the [organisational and accountability domain](../architecture/domain/organisational-domain.md)
and [collaborative execution](../architecture/domain/collaborative-execution.md).

### Proportionately coordinated

The amount of organisation matches what the undertaking needs. The debrief
names four arrangements: direct, human-led, autonomous and recipe-informed.
None is the default from which the others are exceptions.

*Illustration.* Fixing a typing error needs one actor and one change. A
release in a regulated setting may need prescribed assessments and a
legitimate authorisation. Opening a multi-stage coordination for the typing
error would cost more than the error.

Carried by [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md).

### Evidence-informed

Outcomes are assessed against the objective. Decisions that matter are
recorded with their reasons and sources. Evidence about how something was is
kept apart from a claim that it still applies.

*Illustration.* A research finding that a hypothesis is unsupported is kept,
not discarded. It is evidence. It does not by itself change the objective;
the person entitled to change it decides.

Carried by [Decisions and operational history](../architecture/domain/decisions-and-operational-history.md)
and [operational awareness](../architecture/domain/operational-awareness.md).

### Evolutionary

Both the product and the way of producing it are expected to change with
experience. A collaboration that works repeatedly may be written down as
reusable coordination knowledge. What is preserved is understanding and
guarantees, not code for its own sake.

*Illustration.* After several similar documentation undertakings, the
arrangement that worked is described so that the next one can start from it.
The description is offered; it is not imposed on undertakings it does not
suit.

Carried by [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md)
(reusable coordination knowledge and the learning loop) and by
[evolutionary assessment](../handbook/evolutionary-assessment.md).

### Discretion is not absence of governance

**Architect's direction (2026-12-11)**, debrief section 01:

> An actor can choose a sensible approach within delegated authority. Binding
> constraints still apply. Findings do not automatically authorise a change
> of objective; consequential decisions may require referral. Technical
> permission is not legitimate authority.

The last sentence restates what the ratified ways of working already hold:
"Legitimate authority is recorded there. It is not inferred from technical
permissions." ([ways of working](../operations/ways-of-working.md#authority-and-participation)).

### Proportionate formalisation

**Architect's direction (2026-12-11)**, debrief section 01:

> A small editorial correction may require only a direct Work Package
> invocation. A regulated release may require explicit assessments and
> authorisations. The methodology does not mandate equal administrative
> effort for both.

### One short example

The debrief's own example, architectural research (section 02):

> Commission a researcher to investigate a hypothesis. Establish the
> objective, evidential standards, resources, authority and expected result.
> Leave the investigative route and conclusion to the researcher. If the
> hypothesis is unsupported, preserve that finding; refer changes of
> direction outside delegated authority.

Six fuller scenarios, from a direct editorial correction to a regulated
release, are on [OCDD in practice](./methodology-in-practice.md).

## Relationship to other approaches

**Architect's direction (2026-12-11)**, debrief section 02 and commission
section 4. "OCDD is an organising philosophy, not an exclusive replacement
for other practices." The debrief gives its own caveat on the table below:
the comparisons "are working descriptions of emphasis, not exhaustive
definitions or externally researched claims." They are reproduced as given.
They are not a survey of the literature on any of these approaches, and
practitioners of each would describe their practice more fully.

| Approach | Relationship to OCDD (debrief section 02, quoted) |
|---|---|
| Spec-driven development | "Explicit specifications guide development. Use them where ambiguity, risk or coordination warrants them; do not make exhaustive specification a prerequisite for all work." |
| Behaviour-driven development | "Shared understanding of desired behaviour, often through examples. Useful for meaningful behavioural guarantees, without prescribing every actor action." |
| Test-driven development | "Tests guide implementation and feedback. Preserve the purpose of the practice rather than manufacturing red/green history." |
| Contract-first development | "Clarifies expectations and guarantees at collaboration boundaries; a central supporting principle." |
| Objective-driven development | "Establishes intended outcomes and delegates pursuit; a central supporting principle." |
| OCDD | "Organises development around shared objectives and collaboration among capable, contextually governed actors. Can employ all the above practices." |

The commission adds how each may be useful (section 4):

- "Detailed specifications may be valuable when ambiguity, risk or
  coordination complexity warrants them."
- "Behavioural examples may clarify expected system behaviour and
  collaboration guarantees."
- "Test-driven development may provide valuable feedback and guide
  implementation."
- "Contract-first design establishes expectations at collaboration
  boundaries."
- "Objective-driven development preserves actor discretion concerning the
  manner of fulfilment."

Three points follow from the commission's wording.

- **These are not alternatives to choose between.** "It is not necessary to
  reject specifications, behavioural examples, tests, reusable recipes or
  established engineering practices. Their usefulness depends on context."
  An undertaking conducted under OCDD may be specified in detail, driven by
  examples and implemented test-first, where that serves its objective.
- **Two of them are inside OCDD.** "Contract-first and objective-driven
  development are particularly important supporting principles of OCDD."
  OCDD takes them from existing practice.
- **No claim of novelty, ownership or superiority is made.** The commission
  directs: "Do not claim external novelty, exclusive ownership of the
  terminology or empirical superiority without supporting evidence." The
  debrief says of novelty and superiority that "neither has been
  established" (section 05). The purpose is that the methodology "should
  help actors select appropriate practices, not introduce another layer of
  methodological dogmatism."

The remark on test-driven development matches the engineering directive
[Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md)
of 8 December 2026: "Use test-first development where it provides useful
feedback, design discovery or defect reproduction" and "Do not
retrospectively manufacture procedural compliance."

## Relationship to the architecture

The primary Untangled Kitty commission supplies architectural concepts. The
supplementary commission (section 5) asks how they support the methodology.
The debrief draws the relationship as one chain (section 03).

```mermaid
flowchart TD
    O["Objective"] --> U["Undertaking"]
    U --> C["Proportionate coordination"]
    C --> W["Work Packages and actors"]
    W --> R["Results and evidence"]
    R --> A["Assess fulfilment and learn"]
```

*Redrawn from the methodology debrief, section 03, "Operational
collaboration". The debrief's caption: "Contextual Charter and organisational
authority apply throughout, not merely to actor profiles. Learning informs
subsequent objectives and reusable coordination recipes. This diagram is
conceptual, not a mandatory lifecycle or persistence hierarchy."*

Read the diagram with these cautions:

- It is conceptual, not a mandatory lifecycle or persistence hierarchy. The
  arrows say what gives rise to what. They are not stages an undertaking
  must pass through, states, events or records.
- Charter and organisational authority apply throughout. They are not a box
  in the chain because they are not a step in it.
- Do not infer a service from a box in a diagram. The introduction of a
  concept does not require a corresponding software component or persistent
  entity ([primary commission](./architect-direction-2026-12-11-untangled-kitty.md#4-principal-conceptual-abstraction),
  section 4).

The debrief continues (section 03): "An Undertaking is the committed pursuit
of an objective. Operational coordination can be direct invocation or Mission
coordination; a Mission Type is optional reusable coordination knowledge.
Work Package identity survives execution attempts, interruption and
reassignment. Events may support traceability and state queries, subject to
verified guarantees." And: "Charter, Organisation, operational coordination,
execution and Events retain distinct responsibilities. Their semantic
collaboration contracts belong in the architectural reference."

### Where each concept is described

The first two columns are the commission's list (section 5), quoted. The
third column says where Wayfinder describes the concept. The principle column
is **proposed here**.

| Concept | How it supports the methodology (commission section 5) | Described on | Principle it mainly serves |
|---|---|---|---|
| Objectives | "Objectives establish intended outcomes." | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md); [strategic coordination](../architecture/domain/strategic-coordination.md) | Objective-driven |
| Undertakings | "Undertakings represent committed pursuit of objectives." | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md) | Objective-driven |
| Operational coordination | "Operational coordination organises work proportionately." | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md); [operational coordination](../architecture/domain/operational-coordination.md) | Proportionately coordinated |
| Mission Types | "Mission Types provide reusable coordination knowledge without being mandatory prerequisites." | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md) | Proportionately coordinated; Evolutionary |
| Work Packages | "Work Packages provide coherent units of valuable work." | [Work Packages and execution](../architecture/domain/work-packages-and-execution.md) | Contract-first |
| Actors | "Actors contribute competencies and exercise legitimate discretion." | [Work Packages and execution](../architecture/domain/work-packages-and-execution.md); [collaborative execution](../architecture/domain/collaborative-execution.md) | Actor-centric |
| Charter | "Charter provides contextual governance." | [Contextual governance](../architecture/domain/contextual-governance.md); [Charter domain](../architecture/domain/charter-domain.md) | Contextually governed |
| Organisational responsibilities | "Organisational responsibilities establish decision rights and delegated authority." | [Organisational and accountability domain](../architecture/domain/organisational-domain.md); [contextual governance](../architecture/domain/contextual-governance.md) | Actor-centric; Contextually governed |
| Execution capabilities | "Execution capabilities enable actors to perform work." | [Work Packages and execution](../architecture/domain/work-packages-and-execution.md); [capabilities and realisations](../architecture/domain/capabilities-and-realisations.md) | Actor-centric |
| Events | "Events and associated historical information support accountability and coordination." | [Decisions and operational history](../architecture/domain/decisions-and-operational-history.md); [operational awareness](../architecture/domain/operational-awareness.md) | Evidence-informed |
| Reflection | "Reflection upon results supports learning and the evolution of ways of working." | [Undertakings and coordination](../architecture/domain/undertakings-and-coordination.md) (the learning loop); [evolutionary assessment](../handbook/evolutionary-assessment.md) | Evolutionary |

How these concepts are placed, and how their lifetimes differ, is on
[placement and lifetimes](../architecture/domain/placement-and-lifetimes.md).
Differences from earlier Wayfinder pages are registered on the
[Untangled Kitty reconciliation](../architecture/domain/untangled-kitty-reconciliation.md).

### What the methodology does not imply

**Architect's direction (2026-12-11)**, commission section 5: "Preserve the
distinction between these conceptual responsibilities and their technical
realisations. OCDD does not imply a particular workflow engine, repository
structure, execution topology, persistence mechanism or event architecture."

Section 11 lists what the supplement does not authorise:

- "A separate production implementation."
- "New mandatory governance mechanisms."
- "A prescribed OCDD execution lifecycle."
- "Compulsory methodology compliance artefacts."
- "Changes to existing release or recovery guarantees."
- "Premature convergence of Legacy and successor architecture."
- "Commencement of Operation Hidden Treasure."

## Relation to Wayfinder's ways of working

The [ways of working](../operations/ways-of-working.md) were ratified on 5
December 2026, six days before OCDD was named. They remain the authoritative
statement of how contributors work in Wayfinder. This page does not change
them. The correspondences below are a reading, **proposed here**; the ways of
working were not written as an application of OCDD and are not presented as
one.

| OCDD principle | What the ways of working already say |
|---|---|
| Objective-driven | "Intent precedes implementation." ([Evidence and intent](../operations/ways-of-working.md#evidence-and-intent)) |
| Contract-first | Changes reach `main` through pull requests; merges happen on explicit instruction; each item has one authoritative home. These are stated expectations between contributors. |
| Contextually governed | The practices are Wayfinder's local allocation, "not an ecosystem-wide rule"; a Charter may later carry them ([Charter](../operations/ways-of-working.md#charter)). |
| Actor-centric | "Human and agent participants alike may fulfil roles"; decision rights are "allocated explicitly"; "Exercise judgement within the authority you were given." |
| Proportionately coordinated | "Wayfinder prescribes no execution harness or coordination mechanism." "Don't open Ops or Missions just because an agent is doing the work". |
| Evidence-informed | Evidence discipline "in proportion to the claims made"; three kinds of trace kept apart ([Tools, coordination and traceability](../operations/ways-of-working.md#tools-coordination-and-traceability)). |
| Evolutionary | Gaps found in Charter "should inform Charter's development, not make Wayfinder compromise these practices." |

Where the two appear to differ, the ratified page holds, and the difference
is raised, not settled here. One such point is recorded under
[Limitations and unresolved questions](#limitations-and-unresolved-questions).

## Wayfinder's dual purpose

**Architect's direction (2026-12-11)**, commission section 3: "Wayfinder has
two complementary purposes."

```mermaid
flowchart TD
    W["Wayfinder"] --> A["Guiding architectural reference"]
    W --> B["Living demonstration of OCDD"]
    A --> C["Product and ways of working co-evolve"]
    B --> C
```

*Redrawn from the methodology debrief, page 1, "Wayfinder has two purposes".
The debrief's text beneath it: "Wayfinder captures intended architecture,
domain collaboration and operational guarantees. It also captures the
collaboration among initiatives through which that understanding emerges. Its
application is a living case study, not empirical proof of superiority."*

| | A. Guiding architectural reference | B. Living demonstration of OCDD |
|---|---|---|
| What Wayfinder captures (commission section 3, quoted) | "Architectural intent and objectives." "Problem-domain semantics." "Domain responsibilities and boundaries." "Capabilities and semantic collaboration contracts." "Intended operational guarantees." "Architectural decisions and their rationale." "Outstanding questions and evolutionary alternatives." | "Human architectural direction and decision-making." "Specialist human and agent contributions." "Independent but related engineering initiatives." "Architectural challenge and counterexample development." "Progressive elaboration of domain understanding." "Evidence-informed reconsideration of earlier decisions." "Transfer of knowledge between undertakings." "Evolution of reusable approaches and ways of working." |
| What it is for | "It provides a reference against which existing and proposed technical realisations can be assessed." | "The development of Wayfinder is itself an application of OCDD." |
| Where to look | The [architecture](../architecture/README.md) pages and the [decision records](../adr/README.md) | The [source records](./founding-sources.md), the [research programme](../plans/research-programme.md) and [OCDD in practice](./methodology-in-practice.md) |

Two guardrails apply, one to each purpose. Both are the Architect's
direction:

- "Do not present Wayfinder solely as a static architectural description of
  a future system."
- "Equally, do not claim that its application constitutes empirical
  validation of the methodology's general effectiveness." In the debrief's
  words, its application is "a living case study, not empirical proof of
  superiority".

A case study shows that something was done in one setting and what happened.
It does not show that the same approach would work elsewhere, or that it
works better than another.

## Collaboration between initiatives

**Architect's direction (2026-12-11)**, commission section 6 and debrief
section 04. Several initiatives are under way around Wayfinder. "These
initiatives retain their own objectives, responsibilities, authority and
lifetimes. Their collaboration should not be represented as mandatory stages
of a single overarching execution lifecycle."

The first two columns below are quoted from the commission and the debrief.
The third column gives only what those sources, or an existing Wayfinder
page, say about authority and lifetime; where they say nothing, the cell says
so.

| Initiative | Objective (commission section 6) | What it contributes | Authority and lifetime, as the sources state them |
|---|---|---|---|
| Wayfinder | "Establishes intended architecture, domain semantics, collaboration contracts and operational guarantees." | The architectural reference that realisations are assessed against. The debrief: it "clarifies intended semantics and boundaries". | Architectural authority rests with the Architect ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)). Wayfinder is a standing knowledge base with no stated end. |
| Untangled Kitty | "Formalises and critically reviews the emerging operational coordination design." | The pages of this undertaking, with their discrepancy register and questions. The debrief: it "formalises and challenges the design". | A documentation undertaking under two commissions of 11 December 2026. It decides nothing: it ends in a reviewable change, and "The Architect reviews the resulting reference before capability assessment." (debrief section 05). |
| Legacy and Switchyard | "Investigate existing implementation capabilities, restore operational guarantees and identify opportunities for more coherent responsibilities." | Evidence about what exists and what it guarantees. The debrief: this work "restores existing guarantees and investigates the machinery". | Legacy, Core's 4.0 release line, "keeps its own track and its own qualification" ([strategic direction](../plans/strategic-direction.md#what-does-not-change)). "Independent initiative objectives, lifetimes and release authority remain intact." (debrief section 04). Switchyard's findings are relayed by the debriefs only; the findings themselves are not in Wayfinder. |
| Hidden Treasure | "Will subsequently assess existing capabilities against the reviewed architectural reference." | Not yet anything: it has not started. "Its purpose is to identify corroborating evidence, contradictory evidence, missing capabilities, misplaced responsibilities and potentially overlooked complexity." | "It remains explicitly held until the architectural reference has been reviewed." Its own authority and lifetime are not stated. |
| Common Ground | "Captures transferable knowledge emerging from engineering, architectural research, pattern writing, education, authoring and actor collaboration." | Portable knowledge. The debrief: it "captures transferable knowledge from these undertakings for patterns, education, authoring and actor collaboration". | Not stated in the commission. Wayfinder's [research programme](../plans/research-programme.md#emerging-patterns--experiments) describes it under the name Emerging Patterns & Experiments. |

```mermaid
flowchart TD
    LS["Legacy / Switchyard"] --> HT["Hidden Treasure assessment"]
    WF["Wayfinder"] --> UK["Untangled Kitty formalisation"]
    UK --> RC["Architect review checkpoint"]
    RC --> HT
    HT --> EO["Evidence-informed evolutionary options"]
    EO --> PC["Potential convergence"]
```

*Redrawn from the methodology debrief, section 04, "Initiatives and potential
convergence". The debrief's text beneath it: "Hidden Treasure remains held
until the architectural reference has been reviewed. It will seek
corroboration, counterexamples and missing complexity. Convergence is
conditional, not a required outcome. Independent initiative objectives,
lifetimes and release authority remain intact."*

Read this diagram with care, because it looks more like a pipeline than the
text allows:

- The arrows show what informs what. They are not stages of one lifecycle,
  and no initiative is a phase of another.
- Hidden Treasure is drawn, but it has not started and this undertaking does
  not start it.
- "Potential convergence" is the last box because it is the least certain,
  not because it is the destination. The next section says why.
- The debrief also describes which adviser supports which initiative. This
  page does not reproduce that allocation. What matters for a reader is one
  sentence: The Architect retains architectural decision authority.

## Potential evolutionary convergence

**Architect's direction (2026-12-11)**, commission section 7: "Preserve the
possibility that Legacy remediation and successor architectural development
may converge."

The possibility rests on a hypothesis, which the commission states as a
hypothesis: "It is possible that the original conceptual architecture was
substantially sound, whilst implementation decisions, local optimisation and
overlapping responsibilities progressively obscured it." And: "If this
hypothesis is corroborated, Legacy remediation and Wayfinder's architectural
direction may converge through evolutionary change."

The commission then directs: "Do not assume this outcome."

| What this section says | What it does not say |
|---|---|
| Convergence is a possibility to keep open. | That convergence is planned, scheduled or expected. |
| It is "to be evaluated through evidence". | That the hypothesis is true. Its truth is not established here; the primary commission reserves that for later work. |
| The evidence would come from a later assessment against the reviewed reference. | That any assessment of existing code has been made for this page. None has. |
| Initiatives keep their responsibilities. | "an instruction to merge the responsibilities of the initiatives". |
| "Retain the existing authority boundaries and release qualification safeguards." | Any change to release or recovery guarantees. |

It is not a roadmap. The commission's words are "not as a predetermined
roadmap".

What the Architect wishes to preserve is stated as intellectual investment,
which "consists primarily of":

- "Original conceptual models."
- "Architectural understanding."
- "Progressive learning."
- "Knowledge acquired through remediation."
- "Established user needs."
- "Operational guarantees."
- "Useful ways of working."

"Preserving existing code is not an objective in itself." This agrees with
the existing principle "Preserve guarantees, not mechanisms"
([principles](./principles.md)) and with the handbook's caution about sunk
cost when weighing whether to keep, change or replace something
([evolutionary assessment](../handbook/evolutionary-assessment.md#biases)).
The same handbook page sets out
[seven evolutionary alternatives](../handbook/evolutionary-assessment.md#seven-alternatives);
convergence, if evidence ever supported it, would be weighed among them, not
ahead of them.

## Limitations and unresolved questions

The commission asks for limitations to be stated and for "substantive
counterexamples, limitations and disagreements" to be preserved (section
10). The fuller critical challenge, taking the commission's nine questions in
turn, is on [OCDD in practice](./methodology-in-practice.md). This section
states the limits a reader of this page should carry away. Unless quoted,
they are **proposed here**.

| Limitation | What it means |
|---|---|
| No external validation | Nobody outside the ecosystem has examined OCDD. The debrief: "Do not claim external novelty or empirical superiority: neither has been established." |
| One ecosystem, one Architect | Everything known about OCDD in use comes from one ecosystem under one person's architectural authority. Nothing shows how it behaves with several authorities, in a larger organisation, or under commercial pressure. |
| The principles are young | The name was approved on 11 December 2026 and the principles were consolidated the same day. The debrief calls them "the emerging principles". They have not yet been tested by an undertaking that began under them. |
| The demonstration is retrospective | Most of Wayfinder's work predates the name. Describing it afterwards as OCDD risks fitting the account to the label. The commission forbids rewriting history that way; the risk in new writing remains. |
| Overlap with existing named practices | Two of the seven principles are established practices in their own right, and others resemble ideas found in agile, mission-command and outcome-oriented approaches. This page has not researched those literatures. Whether OCDD adds a meaningful distinction, or mainly a name for a combination, is open. The commission itself asks "Whether the methodology risks becoming an overly broad umbrella term." |
| Breadth | A methodology that can "employ all the above practices" excludes little. It is not yet clear what conduct OCDD would count as contrary to it, other than ignoring objectives, contracts or authority altogether. |
| Software is the only proving ground so far | The commission claims the principles "are applicable to other purposeful undertakings". That is a claim of applicability, not a report of application. |
| Dependence on judgement | Proportion and discretion require actors who judge well and contracts that are clear enough. Where either is missing, the methodology gives little protection of its own; governance and guards must supply it. |
| Self-defeat | The risk that the methodology becomes the checklist it rejects. See below. |

**Methodological self-defeat.** The debrief names the risk directly (section
02): "Do not convert these principles into a compulsory checklist, a new
approval gate or a universal workflow. Repetition alone does not establish
effectiveness or normative authority." A page like this one contributes to
the risk: seven named principles in a table invite a seven-row review form.
No such form exists, and none is asked for. The engineering directive of 8
December says the same of practices in general: "Observable adherence is not
a substitute for those benefits."
([Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md)).

**What would count as evidence.** OCDD is not validated, so it helps to say
what would bear on it. These are **proposed here**, as kinds of observation,
not as a measurement programme.

| Would support it | Would count against it |
|---|---|
| Undertakings of very different sizes are each coordinated with effort that those involved judge proportionate. | Small work regularly attracts the apparatus of large work, or large work regularly lacks coordination it needed. |
| Actors given an objective and a contract produce results that meet the objective without step-by-step instruction. | Results regularly miss the objective until detailed instruction is supplied, whatever the contract said. |
| Findings that contradict a hypothesis are kept and change later decisions. | Contradicting findings are softened, dropped or left without effect. |
| Authority boundaries hold when an actor could technically cross them. | Technical permission is routinely treated as authority. |
| Coordination knowledge written down from experience is reused by choice and found useful. | Recipes are followed because they exist, or adherence to the principles is audited as an end in itself. |
| People outside the ecosystem can apply the principles from the description alone. | The principles can only be applied by those who took part in the conversations that produced them. |

A single case in either column settles nothing. The Wayfinder case study can
supply observations of this kind; it cannot supply a comparison.

### Open questions

These need the Architect, or evidence that does not yet exist. Identifiers
are assigned on the
[Untangled Kitty reconciliation](../architecture/domain/untangled-kitty-reconciliation.md).

1. **Scope of "principal methodology of Wayfinder".** The decision names
   Wayfinder; the rationale speaks of "the ecosystem we are designing". Is
   OCDD the methodology of the Wayfinder undertaking, of the ecosystem's own
   development, or also what the product is meant to enable for its users?
2. **Standing relative to the ratified ways of working.** OCDD is approved
   direction; the ways of working are ratified. This page reads OCDD as the
   organising philosophy and the ways of working as Wayfinder's authoritative
   local practices, with the ratified page prevailing on any difference. Is
   that the intended relation, and should the ways of working eventually
   refer to OCDD?
3. **The two wordings of each principle.** The commission's and the
   debrief's glosses differ in emphasis: for example "desired outcomes" and
   "verifiable outcomes", and only the debrief mentions "failure semantics".
   This page quotes both and prefers neither. Should one be taken as the
   working statement?
4. **The motto and the guiding principle.** "Coordinate through contracts.
   Collaborate through events. Specialise through configuration." and "Be
   deliberate about intent. Be explicit about expectations. Be flexible about
   execution." now stand side by side. This page reads the first as about the
   product's architecture and the second as about conduct. Is that reading
   right?
5. **When the working definition stops being "working".** What review, or
   what experience, would lead the Architect to settle it?

## Traceability

| Section | Rests on |
|---|---|
| Status note; the definition | [Supplementary commission](./architect-direction-2026-12-11-ocdd.md), sections 1 and 2; [methodology debrief](./design-debrief-2026-12-11-ocdd.md), page 1 ("Decision", "Definition"). The debrief's definition begins "OCDD is an approach"; the commission's begins with the full name. The commission's wording is quoted. |
| Guiding principle | Commission, closing "Guiding principle"; debrief, page 1 |
| Rationale and history | Commission, sections 1 and 8D; [vision](./vision.md) |
| The seven principles | Commission, section 2; debrief, section 01 ("Principles and decision space", "Discretion is not absence of governance", "Proportionate formalisation") and section 02 ("Example: architectural research"). Elaborations and illustrations are proposed here. |
| Relationship to other approaches | Commission, section 4; debrief, section 02 and section 05 ("Critical review"); [Purpose before proxy](./architect-direction-2026-12-08-purpose-before-proxy.md) |
| Relationship to the architecture | Commission, sections 5 and 11; debrief, section 03; [primary commission](./architect-direction-2026-12-11-untangled-kitty.md), section 4 |
| Relation to Wayfinder's ways of working | [Ways of working](../operations/ways-of-working.md), ratified 2026-12-05; the correspondences are proposed here |
| Wayfinder's dual purpose | Commission, section 3; debrief, page 1 |
| Collaboration between initiatives | Commission, section 6; debrief, sections 04 and 05; [strategic direction](../plans/strategic-direction.md); [research programme](../plans/research-programme.md) |
| Potential evolutionary convergence | Commission, sections 7 and 11; debrief, section 04; primary commission, section 3; [principles](./principles.md); [evolutionary assessment](../handbook/evolutionary-assessment.md) |
| Limitations and unresolved questions | Commission, section 10; debrief, section 02 ("Avoid methodological self-defeat") and section 05 ("Critical review"). The limitations table, the evidence table and the open questions are proposed here. |
