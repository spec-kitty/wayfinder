---
title: Undertakings and coordination arrangements
description: Undertaking as the committed pursuit of an Objective, kept apart from the arrangement that coordinates it, with Mission, Mission Type and four illustrative arrangements.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [untangled-kitty, domain-architecture, undertaking, operational-coordination, mission, mission-type, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: The approved direction is quoted, not paraphrased. The readings to check are what commissioning now establishes, and the critical review near the end.
  - profile: kitty-maintainer
    guidance_text: Mission no longer names every committed pursuit. Read the two definitions side by side before reading any older page.
  - profile: software-engineer
    guidance_text: Nothing here is a component, a record or a state. The four arrangements are not four engines or modes.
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
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The commission, sections 4, 6 and 7.
  - ref: context/design-debrief-2026-12-11-untangled-kitty
    note: The design debrief, sections 1, 2, 4 and 5.
sidebar:
  order: 18
---

# Undertakings and coordination arrangements

Committing to pursue an Objective is one thing. The arrangement through which
that pursuit is organised is another. Until 11 December 2026 Wayfinder used
one word, Mission, for both. This page records the separation and what
follows from it.

*View: domain decomposition.*

Standing. One thing on this page is **Approved direction (Architect,
2026-12-11)**: "The introduction of Undertaking and the separation between
undertaking identity and coordination arrangement are explicitly approved
architectural directions."
([commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#4-principal-conceptual-abstraction),
section 4). Approved direction is not page approval; this page is a draft.
Everything else carries its own mark: **Architect's direction (2026-12-11)**
for what the commission or the
[design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
state as the design to capture, **Candidate** for working descriptions,
**Proposed here** for readings made on this page, and **Open** for what is
unresolved.

The marks are defined in the
[legend on the reconciliation page](./untangled-kitty-reconciliation.md#marks).
Statements from the debrief are marked Architect's direction because the
commission names the debrief as its source material and says to consult it
"in its entirety". The debrief was written by an adviser, and how far the
Architect's approval of it extends is **Open** (UK-52, under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)).

## What changed, and why

The debrief's executive finding: "The missing abstraction is Undertaking:
committed pursuit of an objective, independent of the arrangement used to
coordinate it."

The earlier vocabulary gave a committed pursuit no name of its own. It was a
Mission, and Mission also named the coordinated, lifecycle-bearing thing that
the Mission Engine interprets. Two consequences followed. Small work, such as
one editorial pass on one document, either had to be dressed as a Mission or
had no place in the vocabulary. And a pursuit that started small and grew had
no identity that stayed the same while its organisation changed.

The separation gives the pursuit its own name, Undertaking, and treats
direct invocation and Mission coordination as arrangements that serve it.
The debrief states the three companion findings: "Direct invocation and
Mission coordination share Work Package semantics. Mission Types are reusable
coordination recipes, not prerequisites for meaningful work. Applicable
Charter governs the entire operational context, not merely individual
profiles." The first is elaborated on
[Work Packages and execution](./work-packages-and-execution.md), the last on
[contextual governance](./contextual-governance.md).

## The concepts

**Architect's direction (2026-12-11)**, commission section 4, quoted in the
middle column. The right-hand column adds the wording of the debrief's
working vocabulary (section 2) where it says something the commission does
not.

| Concept | The commission's wording | Nuance from the debrief |
|---|---|---|
| **Project** | "A Project provides a context in which related Objectives and Undertakings are situated." | "Project contextualises the objective." (section 1) |
| **Objective** | "An Objective describes an intended, verifiable outcome." | |
| **Undertaking** | "An Undertaking represents the committed pursuit of an Objective." | "Committed pursuit of an objective, independent of coordination." "Commitment establishes the undertaking." |
| **Operational coordination** | "Operational coordination describes the arrangement through which that Undertaking is organised and its progression managed." | "Arrangement organising work and progression." |
| **Governed Operation** | "A Governed Operation represents direct invocation of work under applicable governance." | "Direct invocation arrangement under applicable governance." |
| **Mission** | "A Mission represents an arrangement supporting coordinated pursuit of an Objective." | "Arrangement supporting coordinated pursuit; not necessarily recipe-driven or multi-actor." |
| **Mission Type** | "A Mission Type represents a reusable recipe for coordinating work." | "Reusable coordination recipe; optional unless governance requires it." |
| **Work Package** | "A Work Package represents a coherent, valuable increment of intended work allocated to a responsible actor." | "Coherent viable valuable increment of intended work allocated to a responsible actor." |
| **Task** | "A Task represents an activity contributing to a Work Package result." | |
| **Execution Attempt** | "An Execution Attempt represents a particular occurrence of performing intended work." | |
| **Results** | "Results represent the outcomes or contributions produced through execution." | "Results may be artefacts, findings, decisions or other outcomes." (section 1) |

The debrief's vocabulary also lists actor, profile and role, and lane. Those
are treated on [Work Packages and execution](./work-packages-and-execution.md).
Work Package, Task, Execution Attempt and Results are listed here for
completeness and elaborated there.

The sources use Governed Operation in two ways. In the commission's section
4 and the debrief's vocabulary it is the direct invocation arrangement. In
the commission's section 8 it is the directly invoked work: "directly
invoked Governed Operations" are set beside "Mission-allocated Work
Packages". This page uses it of the arrangement, as a **Candidate**; which
is meant is **Open** ([UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation)).

### What the relationships are not

**Architect's direction (2026-12-11)**, commission section 4: "Do not
interpret the conceptual hierarchy as a mandatory persistence hierarchy,
object inheritance hierarchy, aggregate structure or prescribed service
topology." And: "The introduction of a concept does not automatically require
the introduction of a corresponding software component or persistent entity."

The debrief says the same of its diagram: "These are semantic levels, not
compulsory records, phases or one-to-one containment relationships."

So, for each row above: it names a meaning that people and software need to
be able to tell apart. It does not say that a record of that name must be
kept, that one thing contains the next, that each has a lifecycle, or that a
service exists for it.

## The operational context

Redrawn from the debrief's Figure 1, with the debrief's labels and edges as
its [transcription](../../context/design-debrief-2026-12-11-untangled-kitty.md#1-the-operational-context)
has them. The figure does not label its solid arrows. A reading, **proposed
here**: a solid arrow from one level to the next reads *gives rise to* or
*is organised through*. The dashed arrows from Applicable Charter are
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

Three cautions for reading it:

- The governance edges drawn are a selection. The absence of a dashed arrow
  to Undertaking or to direct invocation does not mean governance is absent
  there; the caption says the opposite.
- The edge from Applicable Charter to Objective is drawn solid, as the
  transcription has it: the PDF shows that line solid, where the other
  lines from Applicable Charter are dashed. The transcription notes record
  this as a reading of lines that run close together. Whether the solid
  line is meant to say something different from the dashed ones is not
  stated by the debrief.
- A box is not a service. "Do not infer a service from a box in a diagram."
  (debrief, section 13.)

How governance reaches each subject, from which scopes, and how Charter, the
organisational domain and operational coordination divide the matter, is on
[contextual governance](./contextual-governance.md).

## What the refinement changes for Mission

The two definitions, dated. Neither record is rewritten; the
[glossary](../../context/glossary.md#coordination) keeps the earlier wording
with its date.

| | 7 December 2026 | 11 December 2026 |
|---|---|---|
| **Wording** | "An undertaking to which we have committed in pursuit of an Objective." | "A Mission represents an arrangement supporting coordinated pursuit of an Objective." |
| **Standing** | Confirmed by the Architect, 2026-12-07. Now the earlier working definition. | Architect's direction, commission section 4. |
| **What the word covers** | Every committed pursuit. | One kind of coordination arrangement. The committed pursuit is the Undertaking. |
| **What small, directly invoked work is** | A Mission, or nothing. | **Proposed here**, not said in these words by either source: an Undertaking under direct invocation, with no Mission. Whether the Governed Operation is that arrangement, one use of it or the work itself is **Open** ([UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation)). |

The commission asks for reconciliation, not replacement: "Earlier working
definitions in which Mission represented every committed pursuit of an
objective should be reconciled with this refinement." The debrief is
blunter: "The approved Undertaking abstraction supersedes the earlier working
definition of Mission as every committed pursuit. Preserve historical
terminology in dated records; reconcile current glossary and design views."

### What stays true

| Statement of 7 December | After the refinement |
|---|---|
| A pursuit comes into existence through commitment, "not merely through considering possible work". | Unchanged in substance, and now said of the Undertaking: "Commitment establishes the undertaking." (debrief, section 1) |
| One Objective may motivate several Missions. | **Proposed here:** read as *one Objective may motivate several Undertakings* ([UK-22](./untangled-kitty-reconciliation.md#uk-22-one-objective-and-several-undertakings)). The sources of 11 December do not restate it; nothing in them contradicts it. |
| Termination is a property of the lifecycle; fulfilment is a property of the undertaking relative to its objective. | Strengthened. The earlier sentence already used "undertaking" for the thing that is fulfilled. The debrief, section 8: "Fulfilment of objective differs from termination of pursuit." |
| Objective belongs conceptually with strategic intent; operational coordination "consumes objectives in the context of committed undertakings" ([DA-03](./questions.md#da-03-where-objective-sits)). | Unchanged. The response of 7 December already spoke of committed undertakings. |

### Consequences worth noticing

**Commissioning and Mission Proposal.** The candidate vocabulary of 7
December defines Commissioning as "Establishing an authorised commitment to
undertake a Mission", and a Mission Proposal as a proposed undertaking
without an established commitment.

- *What the sources of 11 December say:* commitment establishes the
  Undertaking; a Mission is an arrangement and does not have to exist for
  the Undertaking to exist.
- *What they do not say:* neither the commission nor the
  debrief uses the words Commissioning or Mission Proposal, so neither
  redefines them.
- *Reading, **proposed here**:* if commitment establishes the Undertaking,
  then what commissioning establishes is an Undertaking, and choosing or
  setting up a Mission is a separate, later and optional act. On the same
  reading a Mission Proposal is a proposal to undertake something, and its
  name is now narrower than its meaning. This reading is not adopted. It is
  raised as a question ([UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning)), because it changes the candidate
  vocabulary of 7 December and touches
  [DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits).

**The small case in DA-08.** DA-08 asked whether a Mission can be
commissioned "with no strategic coordination at all, as when someone simply
decides to do a small piece of work". The refinement gives that case a
plainer description, **proposed here**: an operator's direct invocation
establishes an Undertaking under the direct invocation arrangement, and no
Mission is involved. No source says this in these words, and it presupposes
an answer to what a Governed Operation is ([UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation)). Who may commit, and
with what authority, stays where DA-08 left it.

**Child Missions.** The glossary has a Work Package delegating its
fulfilment to a child Mission. Whether what it delegates to is now an
Undertaking, which may or may not be coordinated as a Mission, is not
addressed by the sources. **Open** ([UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion)).

**One Undertaking, more than one arrangement.** The sources say:

- "An undertaking may acquire additional coordination as its needs become
  apparent." (commission, section 6)
- "Such progressive elaboration should not unnecessarily require restarting
  the undertaking, duplicating records or changing the identity of already
  established work." (commission, section 6)
- The separation "between undertaking identity and coordination arrangement"
  is approved direction.

Together these say that an Undertaking's identity does not depend on its
arrangement, and that an arrangement may grow without the Undertaking
becoming a different one. They do not say whether an Undertaking can be
served by several arrangements at once (for example a Mission plus an
occasional direct invocation alongside it), whether it can move to a lighter
arrangement, or what marks the moment a Governed Operation has become a
Mission. Those stay **Open** ([UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements); the last is part of [UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission)).

## Coordination arrangements

**Architect's direction (2026-12-11)**, commission section 6: "The
architecture should support at least the following illustrative
arrangements".

| | Arrangement (commission) | The debrief's name | What it is | Illustrative use |
|---|---|---|---|---|
| **A** | Direct invocation | Direct invocation | "An operator invokes a single specialist to perform a bounded Work Package." | "an editor is supplied with an existing document, relevant expectations and a request to perform an editorial pass." |
| **B** | Human-led coordination | Human-led Mission | "An operator manually invokes multiple Work Packages and coordinates their relationships." | The operator selects researchers, requests synthesis, commissions editorial work and obtains a final consistency review "without first defining a reusable Mission Type". |
| **C** | Autonomous coordination | Autonomous Mission | "A coordinating agent receives an objective, applicable governance and delegated authority." It decides which specialists to invoke, how to decompose, which dependencies matter and how the undertaking progresses. | "Dispatcher elaborates the graph and selects specialists as knowledge emerges." (debrief, section 4) |
| **D** | Recipe-driven coordination | Recipe-driven Mission | "A reusable Mission Type informs the organisation of work." | "Reusable approach informs coordination; contextual discretion remains." (debrief, section 4) |

Points the commission attaches to particular rows:

- **A:** "No heavyweight specification, planning or Mission scaffolding is
  inherently necessary."
- **C:** "The complete execution graph need not be known before execution
  commences." And, from the debrief, section 3: "Autonomous does not mean
  ungoverned."
- **D:** the recipe "may prescribe or recommend activities, collaboration
  relationships, relevant competencies, assessments and decision practices",
  and "may also deliberately permit contextual discretion and progressive
  elaboration."

The commission names B, C and D "coordination"; the debrief names them
"Mission". On the debrief's naming, A is the Governed Operation and B, C and
D are three ways a Mission may be coordinated. This page uses that reading,
as a **Candidate**, and returns to it in the
[critical review](#critical-review).

### Not four engines or modes

**Architect's direction (2026-12-11)**: "These are illustrative combinations
of independently varying concerns, not necessarily four distinct execution
engines or mandatory product modes."

A to D are four points picked from a space with several dimensions, chosen
because they are easy to recognise. A real undertaking may sit between them.

### Six concerns that vary independently

The commission lists six things to distinguish. The explanations and
examples are readings, **proposed here**, except where quoted.

| Concern | What it asks | Example of it varying by itself |
|---|---|---|
| **Coordination arrangement** | Is the work a single direct invocation, or are several Work Packages and their relationships being coordinated? | The same editorial pass may be invoked directly, or allocated as one package among several in a writing Mission. |
| **Coordinating actor** | Who keeps the work coherent: the operator, or a coordinating agent with delegated authority? | B and C can coordinate the same packages; only who coordinates differs. |
| **Source of approach** | Where does the way of organising the work come from: improvised, the coordinator's judgement, or a reusable Mission Type? | An operator may follow a recipe by hand; an autonomous coordinator may work with no recipe at all. |
| **Planning depth** | How much is worked out before execution begins? | "A single actor may need substantial coordination; multiple actors may need little formal planning." (debrief, section 4) |
| **Orchestration sophistication** | How elaborate is the handling of sequencing, concurrency, dependencies and convergence? | Six packages done one after another need little; two packages that must converge on one result may need more. |
| **Required durability of coordination information** | How long, and how reliably, must information about the coordination itself be kept? | A typo correction and a regulated release differ here even if each is a single package. What governance requires is a matter for [contextual governance](./contextual-governance.md); what is worth keeping is on [decisions and operational history](./decisions-and-operational-history.md). |

The debrief groups them the same way: "Arrangement, coordinating actor and
source of approach vary independently. Planning depth, orchestration
sophistication and record durability also vary independently."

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
plugin system." One change from the debrief's figure: its lowest box has two
lines, "Shared work capabilities" and "Allocation / execution / progression
/ results / events", which are joined here by a colon.

The figure says that whatever the arrangement, the work beneath it means the
same thing: a Work Package allocated, attempted, progressed and producing
results is the same kind of thing whether an operator invoked it directly or
a Mission allocated it. That proposition is formalised on
[Work Packages and execution](./work-packages-and-execution.md). The dashed
box says the list of arrangements is not closed. It does not say that
arrangements are pluggable modules behind an interface, and "Shared work
capabilities" is not a component.

### Progressive elaboration

**Architect's direction (2026-12-11)**: "An undertaking may acquire
additional coordination as its needs become apparent. Such progressive
elaboration should not unnecessarily require restarting the undertaking,
duplicating records or changing the identity of already established work."

An illustration, **proposed here**. An operator asks an editor for an
editorial pass on a paper (A). The editor reports that one section rests on
a claim with no support. The operator asks a researcher to look into it and
then a writer to redraft the section (B). The Undertaking is the same one
throughout. The editorial Work Package already done keeps its identity and
its result. Nothing is restarted, and nothing done under A has to be
re-recorded because coordination was added.

The word "unnecessarily" matters. The commission does not promise that no
arrangement change will ever cost anything; it says the design should not
impose such costs without need.

## Mission Types as reusable coordination knowledge

**Architect's direction (2026-12-11)**, commission section 7: "A Mission Type
represents a reusable approach to organising work, rather than a prerequisite
for the existence of an Undertaking." And: "Reusable approaches may be
designed prospectively or derived from operational experience."

### The structured writing example

The commission's example: "an operator may repeatedly coordinate a writing
undertaking through research, synthesis, drafting, editorial review,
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
definition. The same shape can be coordinated by hand (B), by a coordinating
agent (C) or informed by a recipe (D).

### The learning loop

The commission asks that the loop be preserved, in five steps:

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
process that must be run, and its boxes are not stages, records or
services: "Do not introduce a mandatory recipe-authoring lifecycle or
organisational learning service merely to represent this relationship."
(commission, section 7.) The words "where useful" in step 4 mean that most
undertakings codify nothing.

### What a recipe should and should not capture

**Architect's direction (2026-12-11)**:

- "Repeated use alone does not establish effectiveness, general applicability
  or normative authority."
- "A reusable recipe should capture useful collaboration logic, conditions,
  rationale and discretion rather than blindly reproducing one historical
  execution trace."

The debrief: "Capture collaboration logic, conditions, rationale and
discretion, not the exact history of one run."

| A recipe captures | Meaning (reading, **proposed here**) |
|---|---|
| Collaboration logic | Which kinds of work relate to which, and what passes between them. |
| Conditions | When the approach fits, and when it does not. |
| Rationale | Why it is arranged so, so that someone adapting it knows what they would be giving up. |
| Discretion | What is deliberately left to whoever coordinates in context. |

The first of the two quoted sentences separates three things that are easy
to run together: that an approach was used often, that it works, and that
anyone is bound to follow it. Whether a Mission Type is available,
recommended or required in a context is a matter of applicable governance
(commission, section 5), not a property a recipe gains through use. That is
what the debrief's "optional unless governance requires it" points at.

### Relation to the existing glossary entry

The [glossary](../../context/glossary.md#coordination) entry "Mission type"
(confirmed 2026-11-30): "A reusable definition of how an undertaking may be
conducted: Charter's *recipe*, for example software development, research or
writing, with its lifecycle definitions, guards and assets. It is introduced
by configuration."

| | |
|---|---|
| **Agreement** | Both call it a recipe and both call it reusable. The earlier entry already says "how an undertaking may be conducted", and already separates the recipe from the one undertaking that uses it. The response of 7 December ([DA-09](./questions.md#da-09-mission-type-mission-definition-and-the-founding-wording)) says "Mission type describes a reusable recipe or approach." |
| **Change of emphasis** | The earlier entry describes what a Mission Type contains (lifecycle definitions, guards, assets). The direction of 11 December describes what it is for: reusable knowledge about coordinating work, which may be designed in advance or derived from experience, and which may deliberately leave discretion. |
| **Tension 1: optional or presupposed** | The founding wording of Mission, "an intent pursued under an applicable Mission definition", and a Lifecycle that the Mission Engine interprets, read as though every Mission has a definition. The debrief's Mission is "not necessarily recipe-driven", and B and C have no Mission Type. Whether a Mission with no Mission Type has a Mission definition, a lifecycle, or neither, is not stated. **Open** ([UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)). |
| **Tension 2: prescription or discretion** | The words "lifecycle definitions, guards" suggest something interpreted and enforced. A recipe that "may prescribe or recommend" and "may also deliberately permit contextual discretion" covers more than that. A Mission Type may contain enforceable parts and advisory parts; how the two are told apart belongs with the distinction between recommendations and binding expectations on [contextual governance](./contextual-governance.md). **Open** ([UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)). |
| **Unchanged and still open** | How Mission type and Mission definition relate (DA-09). The new direction does not use the term "Mission definition". |

None of this rewrites the entry of 30 November. It was a description of the
recipe as configuration; the direction of 11 December adds what the recipe
means and when one is needed.

## Critical review

The commission asks for critical review, and the debrief (section 12) asks
that each scenario be challenged. The points below are **Proposed here** and
**Open**. They are not objections to the approved direction, which concerns
Undertaking and its separation from arrangement; they are about the concepts
around it.

**1. Is Governed Operation against a one-package Mission a real distinction?**
([UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission).)
The debrief allows a Mission that is "not necessarily recipe-driven or
multi-actor". A human-led Mission with one Work Package, one actor and no
recipe is then hard to tell from a Governed Operation by anything observable.
If directly invoked and Mission-allocated Work Packages share their
semantics, as the commission asks, the difference may lie only in whether
anything is being coordinated *between* packages. That makes the line a
matter of degree. A matter of degree is acceptable as a description; it is a
weak basis for anything that must be decided, such as which governance
expectations attach.

**2. Where does a Mission begin?** Progressive elaboration says a direct
invocation may acquire coordination. At the second package? When
relationships between packages need managing? When someone decides to call
it a Mission? If nothing needs to turn on the answer, the design is the
better for it, and the page should say so plainly. If governance may
require a Mission Type for some kinds of work, something does turn on it
([UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission), [UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)).

**3. Is "Governed Operation" a second concept or a second name?** The
commission's Governed Operation "represents direct invocation of work under
applicable governance"; the debrief's is the "Direct invocation arrangement
under applicable governance."
Figure 1 writes "Direct invocation / Governed Operation" in one box. Either
the two are one thing with two names, or Governed Operation names the
invocation and direct invocation names the arrangement. The sources do not
separate them, and since all four arrangements are governed, the name does
not by itself pick out the direct case ([UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation)).

**4. Who establishes an Undertaking, and can it be told from its Objective
for trivial work?** For five typographical corrections the operator's
request states the outcome wanted, commits to it and invokes the work in one
sentence. Objective, Undertaking, Governed Operation and Work Package are
then four meanings of one act. That is consistent with "semantic levels, not
compulsory records", and it is the intended reading. The risk is in the
other direction: that a later design gives each level a record because each
has a name. The guardrail in section 4 of the commission is the defence, and
it needs repeating wherever these concepts are realised. The guardrail has a
limit on the other side, which this page does not resolve: an identity that
is to stay the same while the arrangement changes needs something durable to
carry it. That is raised on
[Work Packages and execution](./work-packages-and-execution.md#critical-review)
(UK-54).

**5. Is the commitment always deliberate?** "Commitment establishes the
undertaking." For direct invocation the commitment is implicit in asking.
For an autonomous coordinator that decides further work is needed, whether
that further work is part of the same Undertaking or a new commitment that
needs authority is a real question. The commission answers part of it
elsewhere: "The technical ability to spawn a specialist does not establish
authority to delegate arbitrary work or commission additional objectives"
(section 10).

**6. Does "Mission" remain needed as a concept?** With Undertaking carrying
identity, operational coordination carrying the arrangement, and Work
Package carrying the work, Mission is left as the name for *coordination
beyond a single direct invocation*. Arguments for keeping it: it is
existing vocabulary, the Mission Engine and Mission Types are named after
it, and people need a word for the coordinated case. Arguments for doubting
it: it now names a region on a continuum, and its earlier meaning will keep
leaking into the new one. This page does not propose retiring it. It
proposes only that the question be asked before more is built on the word.

**7. Do the six concerns really vary independently?** They are distinct, but
some combinations are improbable: deep planning with no durable coordination
information, or a required recipe with no record of which recipe was used.
The commission's "independently varying" is best read as *not determined by
one another*, not as *every combination is useful*.

**8. Does the hierarchy flatter the tidy case?** Figure 1 runs from one
Objective to one Undertaking. Earlier material has one Objective motivating
several pursuits, Work Packages delegating to child Missions, and research
whose finding changes the Objective itself (see
[decisions and operational history](./decisions-and-operational-history.md)).
The figure does not deny these, but a reader could take it for a tree.

**9. What makes an Undertaking the same Undertaking?** **Proposed here**
as an objection, and **Open** (UK-53, under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)).
The approved direction is "the separation between undertaking identity and
coordination arrangement". The sources say what that identity is not, and
not what it is.

| | What the sources give |
|---|---|
| Not the arrangement | Approved direction. An Undertaking "may acquire additional coordination" without "changing the identity of already established work" (commission, section 6). |
| Not the Objective | Only on a reading of this page: *one Objective may motivate several Undertakings* ([UK-22](./untangled-kitty-reconciliation.md#uk-22-one-objective-and-several-undertakings)). If that holds, two Undertakings can share an Objective, so the Objective cannot be what tells them apart. |
| What it is | Not stated. "Commitment establishes the undertaking" (debrief, section 1) names the act that brings one about. It does not say whether the identity lies in that act, in who committed, in the pair of commitment and Objective, or in something else. |
| Whether it survives a change of Objective | Not stated. The commission distinguishes "Authority to alter the overarching objective" and "Subsequent adaptation of the undertaking" (section 12), which reads as one undertaking continuing under an altered Objective. It does not say so, and the alternative, that the first Undertaking ends and another begins, is not excluded. [Decisions and operational history](./decisions-and-operational-history.md#decisions) meets the same point. |
| Which domain holds it | Not stated. The response of 7 December places Objective with strategic intent, with operational coordination consuming it "in the context of committed undertakings" ([DA-03](./questions.md#da-03-where-objective-sits)). Commitment happens before any arrangement exists, which points away from operational coordination; the arrangement is operational coordination's. The question is asked for Objective and for Execution Attempt ([UK-30](./untangled-kitty-reconciliation.md#uk-30-where-execution-attempt-sits)) and not for the central concept. |

Why it matters: the one approved abstraction rests on an identity that the
pages can only describe by negation. A later assessment asked whether an
existing capability preserves undertaking identity would have no criterion
to apply. This page proposes none. Choosing one is the Architect's, and it
should not be answered by introducing a record: the commission's guardrail
stands, and where it meets the need for something durable is UK-54.

## Open questions

Each question is stated in full under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)
on the reconciliation page.

| Id | Question, in short |
|---|---|
| [UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning) | Does commissioning now establish an Undertaking, and what becomes of Commissioning and Mission Proposal? |
| [UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation) | Is a Governed Operation the arrangement, one use of it or the work, and is it always exactly one Work Package? |
| [UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission) | What distinguishes a single-package, human-led Mission from a Governed Operation, and where does a Mission begin? |
| [UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements) | May one Undertaking be served by more than one arrangement at a time, or move to a lighter one? |
| [UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe) | Does a Mission without a Mission Type have a Mission definition or a lifecycle? |
| [UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion) | Does a Work Package now delegate to a child Undertaking, where the glossary says child Mission? |
| [UK-22](./untangled-kitty-reconciliation.md#uk-22-one-objective-and-several-undertakings) | Is *one Objective may motivate several Undertakings* the intended restatement? |
| UK-53 | What makes an Undertaking the same Undertaking: its identity criterion, whether it survives a change of Objective, and which domain holds it (critical review, point 9). |
| UK-54 | Where the guardrail against records stops, given guarantees that need a durable identifier (critical review, point 4). |
| UK-52 | How far the Architect's approval of the debrief extends (see Standing). |

UK-52 to UK-55 were added after review; they are linked through the
reconciliation page's questions section.

Already open elsewhere and not for decision here: who may establish an
Undertaking, and with what authority, for each arrangement
([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits) and
the [organisational domain](./organisational-domain.md)); and where
Objective sits ([DA-03](./questions.md#da-03-where-objective-sits)), on
which the response of 7 December stands.

## Traceability

- [Commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty.md):
  section 4 (principal conceptual abstraction; the approved direction),
  section 6 (alternative coordination arrangements), section 7 (Mission Types
  as reusable coordination knowledge); sections 5 and 10 are quoted once
  each. The page was first written from sections 1 to 13, before the full
  text arrived; sections 14 to 21 do not change what it states.
- [Design debrief of 2026-12-11](../../context/design-debrief-2026-12-11-untangled-kitty.md):
  executive finding; section 1 (Figure 1); section 2 (working vocabulary);
  section 4 (Figure 3 and the arrangements table); section 5 (Figures 4 and
  5); single sentences from sections 3, 8, 12 and 13.
- [Glossary](../../context/glossary.md#coordination): Mission (confirmed
  2026-12-07), Mission Proposal and Commissioning (candidate vocabulary,
  2026-12-07), Mission type (confirmed 2026-11-30), Work package, Child
  Mission, Fulfilment.
- [Domain architecture questions](./questions.md): DA-03, DA-08 and DA-09,
  with the responses of 7 December 2026.
- [Operational coordination](./operational-coordination.md) and
  [strategic coordination](./strategic-coordination.md), as written on 7
  December 2026, before this refinement.
- [Coordination semantics](../coordination-semantics.md): recursive
  composition, for the child Mission wording.
