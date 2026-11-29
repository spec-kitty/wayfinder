---
title: Coordination semantics
description: The proposed coordination model of Spec Kitty - what a Mission definition holds, what a transition means, and how execution, failure, recovery and delegation fit it.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Explanation
tags: [mission-engine, events, charter, coordination-model, intended-architecture, proposal]
related:
  - ref: adr/0003-coordination-model
    note: The proposed decision that carries this model and treats D-06, D-07 and D-08 inside it.
  - architecture/logical-architecture
  - architecture/invariants
  - architecture/acceptance-scenarios
  - context/glossary
  - plans/open-decisions
  - ref: context/architect-rulings-2026-11-29
    note: Section 4 asks for coordination to be defined before its responsibilities are allocated.
---

# Coordination semantics

> [!NOTE]
> **Perspective: intended architecture, proposed.** This page elaborates the
> first two steps of the
> [elaboration order](../plans/architectural-elaboration.md), Mission definition
> and coordination semantics, and reaches into the third, execution and
> outcomes, only as far as coherence needs. It elaborates the
> [founding sources](../context/founding-sources.md); it is a proposal, not a
> decision. The decision it supports is
> [ADR-0003](../adr/0003-coordination-model.md), which is *Proposed*.
> This is a logical model: it defines no API, schema, message format, storage
> layout or process, and it prescribes no broker, queue, daemon or scheduler.

## How to read this page

Every statement names where it comes from.

| Mark | Meaning |
|---|---|
| (dossier 04), (dossier 05) ... | A section of the [inception dossier](../context/inception-dossier.md). |
| (brief) | The [inception brief](../context/inception-brief.md#coordination-semantics), "Coordination semantics" unless another heading is named. |
| (rulings 4) | A section of the [Architect's rulings](../context/architect-rulings-2026-11-29.md). |
| (answer Q-13) | An answer of the Architect recorded under [questions for the operator](../plans/open-decisions.md#questions-for-the-operator). |
| **P-nn** | A **proposal of this elaboration, not sourced intent.** The sources are silent or leave the point open, and the model needs a choice. Each is listed in [ADR-0003](../adr/0003-coordination-model.md#proposals-beyond-the-sources) for the Architect to accept, change or reject. |

Terms are defined once, in the [glossary](../context/glossary.md). A term in
*italics* is used here for the first time.

Two examples run through the page. In the **writing Mission**, an author writes
chapter five of a book: draft, review, publish. In the **dinner Mission**, a
household plans and cooks a dinner for eight: menu, shopping, cooking, serving.
Neither is software: other domains must be expressible without changing the
fundamental coordination mechanics (brief, "Vision"; answer Q-09). The nine-state software work-package lifecycle is one more
example configuration, as the dossier says (dossier 04).

## 1. What a Mission definition holds

A Mission is an intent pursued under a *Mission definition*. Charter determines
which definition applies, with its transition requirements, guards and assets
(brief). The Mission Engine interprets it and knows nothing of the domain: no
software phases, no state names, no fixed hierarchy (brief; dossier 04).

A definition holds four kinds of thing.

| Part | What it is | Source |
|---|---|---|
| **Lifecycles** | Finite state machines: one for the Mission and one for its work packages. Each is a set of states and the transitions between them. | dossier 04 |
| **Transition requirements** | For each transition: the guards that must hold, the actions that must be done, and the evidence that is needed. | dossier 05; brief |
| **Assets** | Executable definitions that say how an action is done: a prompt, a command or another supported form. | dossier 05; brief |
| **Policy** | Restrictions that are not mechanics, such as how deep delegation may go. That policy is held by Charter: the founding sources name no holder, and the Architect permitted naming Charter on 2026-11-29. | dossier 04 ("Hierarchy restrictions may be policy"); answer Q-13 |

A Mission or a work package that follows a lifecycle is called a *subject*
(**P-03**, a naming proposal). *Progression* is the recorded sequence of a
subject's transitions. The sources use the word for Missions and for work
packages alike (dossier 04, 05); so does this model.

The dossier also says a Mission decomposes into work packages *and tasks*
(dossier 04). It gives tasks no lifecycle. This model leaves tasks out
([what the model does not cover](#what-the-model-does-not-cover)).

### A lifecycle

```mermaid
stateDiagram-v2
    direction LR
    state "Drafting" as drafting
    state "In review" as review
    state "Published" as published
    state "Abandoned" as abandoned
    [*] --> drafting : initial state
    drafting --> review : submit
    review --> drafting : revise
    review --> published : accept
    drafting --> abandoned : abandon
    review --> abandoned : abandon
    published --> [*] : terminal and fulfilled
    abandoned --> [*] : terminal and unfulfilled
```

This is a work-package lifecycle of the writing Mission. The names in the boxes
belong to the definition. The engine reads only what is written on the arrows
to and from the black dots: where a subject starts, where it ends, and whether
that end fulfilled the intent. Those are items of the
[semantic floor](#3-the-semantic-floor).

- A lifecycle has one *initial state* (dossier 04, "initial state").
- A lifecycle has *terminal states*. A subject in a terminal state has ended
  (dossier 04, "terminality").
- A terminal state is either *fulfilled* or *unfulfilled*. Fulfilment is not
  the same as ending: "Abandoned" is terminal and unfulfilled (dossier 04;
  dossier 08, "Distinguish fulfilment from mere terminality").
- **P-02.** The definition declares which states are terminal and gives each
  one fulfilment value. The engine reads the declaration. It never infers
  either from a name or from the shape of the machine.

### The contracts a definition carries

The Architect names the first step "configurable lifecycles and contracts"
(rulings 4). The sources name one contract of a definition outright, the *asset
contract* (dossier 05). **P-01** proposes that a definition carries three
contracts, each between Charter and one other party:

| Contract | Says | Read by |
|---|---|---|
| **Lifecycle contract** | The states, the initial state, the terminal states and their fulfilment values, the transitions. | The engine, which interprets it. |
| **Transition requirement** | For one transition: its guards, its actions and the evidence each guard is judged on. | The engine, which identifies and evaluates them (dossier 05). |
| **Asset contract** | What an asset expresses: what is to be done, what it needs, and what outcome it reports. | Whoever performs the action. |

The asset contract says what *can be expressed*. Whether a provider supports
it, whether a deployment permits it and whether governance authorises it are
three further, separate questions (brief; dossier 05;
[INV-07](./invariants.md#inv-07-four-separate-questions-about-execution)).
A prompt template stays thin: placeholder substitution and section aggregation,
"not a second coordination engine" (dossier 05).

External tracker mappings do not define this model (dossier 04). An epic or a
ticket in another tool may be shown as a Mission; it does not add a kind of
subject.

### Definition revisions

A definition changes over time. The sources ask how a running Mission binds to
a *definition revision* and do not answer (dossier 04, 05, 13). The proposal is
in [section 6](#6-binding-to-a-definition-revision).

## 2. What a transition means

A *transition* is a move of a subject from one state to another. Five things
take part in it. They are easy to confuse, so each is set against the others.

```mermaid
flowchart LR
    S1["Source state"] --> T{{"Transition"}}
    T --> S2["Target state"]
    R["Request<br/>an actor asks"] --> T
    G["Guards<br/>conditions that must hold"] -.-> T
    A["Actions<br/>work that must be done"] -.-> T
    A -- "execution outcome" --> E["Evidence<br/>recorded facts"]
    E -. "judged by" .-> G
```

| Thing | What it is | What it is not | Source |
|---|---|---|---|
| **Request** | An *actor* asks for a transition of a subject. | Not a change of state. A request can be refused. | dossier 05 |
| **Guard** | A condition the transition requires. It is judged on evidence. | Not work. A guard does nothing; it is true or false. | dossier 05; brief |
| **Action** | Work the transition requires, described by an asset and performed by an execution provider. | Not a decision. Doing the work does not move the subject. | dossier 04, 05 |
| **Execution outcome** | The report of one action: what was done and what was found, tied to its request, with origin and attribution. | Not authority. "Executor success is evidence, not independent authority to advance state." | dossier 05 |
| **Evidence** | A recorded fact that a guard is judged on. | Not a verdict. Evidence says what happened; the engine decides what follows. | dossier 05; brief |

The engine makes the *decision*: it evaluates the evidence and authorises or
refuses the transition, and the authoritative progression is recorded in Events
(dossier 05). Only an authorised transition changes the subject's state.

*Example.* In the writing Mission, "submit" requires three actions: a spelling
check, a formatting check and a delivery check. Its guard is "all three found
no fault". A failed check refuses the transition; the reviewer is not
disturbed. "This is configuration, not a writing-specific engine branch"
(dossier 05).

### Words that had two meanings

- **Outcome.** An *execution outcome* is the report of an action. Whether a
  subject achieved its intent is its *fulfilment*. This page never uses
  "outcome" for fulfilment (**P-03**).
- **Evidence.** Here it means only what a guard is judged on. Evidence that a
  component meets an expectation is *verification evidence*; what an
  investigation found is *investigation evidence*.

### Who asks, and on whose authority

The sources require that "principal and agent attribution" be preserved
(dossier 04) and do not define the words. **P-03** proposes: the *principal*
is the party on whose authority something is asked or done; the *agent* is the
party that asks or does it. They can be the same. A person who asks directly is
both. When an AI assistant submits a chapter for an author, the assistant is
the agent and the author is the principal. An *actor* is whoever makes a
request, agent and principal taken together.

### Where evidence comes from

**P-05.** The engine accepts evidence of three kinds and treats them alike:

1. an execution outcome;
2. the recorded progression of another subject, such as a child Mission
   reaching a terminal state;
3. a recorded decision by an authorised person.

The third is how a definition asks for human judgement. "Accept" in the writing
Mission requires an editor's decision. "Serve" in the dinner Mission might
require nothing but the cook's own request. Both are configuration. Human in
Charge is authority over objectives, delegation and governance; it is not a
mandatory approval at every transition (dossier 02, 08;
[INV-12](./invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step)).
Where judgement, safety or governance needs a stop, the definition puts a guard
there, and the engine holds the stop (brief, "Preserve deliberate friction").

## 3. The semantic floor

The engine "needs stable interpretation and fulfilment semantics, not
hard-coded software phases" (dossier 04). The *semantic floor* is what the
engine fixes without knowing any state name. The dossier names a candidate
floor of four items and leaves three questions open: dependency satisfaction,
cancellation and child fulfilment (dossier 04). That is
[D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment).

| # | The engine fixes | Standing |
|---|---|---|
| F1 | A lifecycle has an initial state. A new subject is in it. | dossier 04 |
| F2 | Terminality: a subject in a terminal state has ended. | dossier 04 |
| F3 | Fulfilment: an ended subject is fulfilled or unfulfilled. | dossier 04, 08 |
| F4 | A pending transition is not a state. The subject stays where it is until the transition is authorised. | dossier 04 |
| F5 | The recorded progression of one subject can be evidence for a guard of another. | **P-06** |
| F6 | A pending transition can be *withdrawn*. | **P-07** |
| F7 | A work package can *delegate* its fulfilment to a child Mission, and the child's fulfilment is evidence for it. | dossier 04 (delegation); **P-08** (the reading) |

What the floor leaves to the definition, on purpose:

- **Dependency satisfaction** is not a floor concept (**P-06**). "Shopping must
  be done before cooking starts" is a guard on a transition of "cooking" that
  uses F5. The definition says which progression of the other subject
  satisfies it.
- **Cancelling a subject** is not a floor concept (**P-07**). It is an ordinary
  transition to a terminal, unfulfilled state, such as "abandon" above. What
  the floor does fix is withdrawal of a pending transition (F6), because
  pending transitions belong to the floor.
- **No names, phases or levels.** Nothing in F1 to F7 mentions a state name, a
  phase or an organisational level
  ([INV-01](./invariants.md#inv-01-the-engine-holds-no-domain-knowledge)).

### Pending transition and state

A subject has exactly one state at a time. A *pending transition* is a request
that has been admitted and not yet decided: its actions may be running, or
evidence may be missing. It is recorded beside the state, not as a state
(dossier 04). Pending work "must not require a blocked thread": participants
may be remote, asynchronous or on demand (dossier 05).

```mermaid
stateDiagram-v2
    [*] --> Pending : request admitted and recorded
    [*] --> Refused : request not admissible
    Pending --> Pending : infrastructure failure, no evidence yet
    Pending --> Authorised : every guard is satisfied
    Pending --> Refused : a guard is not satisfied
    Pending --> Withdrawn : withdrawn by an authorised actor
    Authorised --> [*] : progression recorded, state changes
    Refused --> [*] : state unchanged
    Withdrawn --> [*] : state unchanged
```

**P-04.** A request ends in exactly one of three ways: *authorised*, *refused*
or *withdrawn*. These three words are fixed by the engine. They describe
requests, not subjects, so they are not lifecycle state names and no definition
can rename them. While the request is pending, the subject's state has not
changed, and a reader of the record can tell "in review" from "drafting, with a
submit pending".

## 4. From request to outcome

Execution reaches a provider through Events and returns as evidence
(dossier 05; brief). The dossier gives the steps; the diagram adds the pending
transition and the two refusal points.

```mermaid
sequenceDiagram
    autonumber
    actor A as Actor
    participant ME as Mission Engine
    participant CH as Charter
    participant EV as Events
    participant EP as Execution Provider

    A->>ME: Request a transition
    ME->>CH: What applies under the bound revision?
    CH-->>ME: Guards, actions and evidence required
    alt Request not admissible
        ME->>EV: Record the refusal and its reason
        ME-->>A: Refused
    else Request admissible
        ME->>EV: Record the pending transition and the execution request
        Note over EV,EP: Nobody waits. An authorised provider takes the request when it can.
        EV-->>EP: Execution request
        EP->>EV: Execution outcome, correlated and attributed
        EV-->>ME: Outcome as evidence
        ME->>ME: Judge the guards on the evidence
        alt Every guard is satisfied
            ME->>EV: Record the progression
        else A guard is not satisfied
            ME->>EV: Record the refusal and its reason
        end
    end
```

The diagram is logical. It says who decides and who records. It does not show
calls, transports or processes, and "Events" here is the responsibility, not a
broker (dossier 05; brief). Harness Adaptation, which puts the request into the
provider's native form (dossier 06), is left out for brevity.

Four identities stay distinct: Mission, work package, execution attempt and
session (dossier 04). **P-10** adds two and fixes how they relate:

| Identity | What it identifies | Standing |
|---|---|---|
| *Transition request* | One actor asking once for one transition of one subject. | **P-10** |
| *Execution request* | One action of one transition request, to be performed. | dossier 05; identity **P-10** |
| *Execution attempt* | One try at one execution request by one provider. A request can have several attempts. | dossier 04; definition **P-03** |
| *Session* | One continuous period of work by one actor or provider. Nothing in a lifecycle refers to it. | dossier 04; definition **P-03** |

An execution outcome names the execution request it answers (*correlation*),
the attempt and provider it came from (*origin*), and its principal and agent
(*attribution*) (dossier 05; the three-part reading is **P-10**).

### Two kinds of failure

"Distinguish failed verification from infrastructure failure" (dossier 05).
The model gives each a different meaning (**P-14**).

| | Failed verification | Infrastructure failure |
|---|---|---|
| What happened | The action ran and found a fault. | The action did not run to a report: no provider, a crash, a lost connection. |
| Is there evidence? | Yes. A valid execution outcome with a negative finding. | No. Nothing is known about the work. |
| What the engine does | Refuses the transition. | Nothing yet. The transition stays pending. |
| Dinner example | The meat thermometer reads too low. "Serve" is refused. | The thermometer battery is dead. Nobody knows yet. |

An infrastructure failure is never read as a negative finding, and never as a
positive one. Whether the action may simply be tried again depends on the
asset: **P-14** proposes that an asset contract says whether repeating the
action is safe. If it is, a new execution attempt may be made. If it is not, a
person with authority decides. "Side effects do not imply automatic rollback"
(dossier 05): a chapter that was sent to the printer stays sent, whatever the
engine then decides.

### Refusal

A refusal is explicit, never a silent weakening (dossier 08;
[INV-06](./invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly)).
There are two points of refusal:

- **At admission.** The lifecycle has no such transition from the subject's
  state; the actor lacks the authority; or the transition needs something no
  provider supports, no deployment permits or governance does not authorise.
- **At decision.** A guard is not satisfied on the evidence.

**P-15.** Each refusal and each withdrawal is recorded with its reason, so that
an operator can see why a subject did not move
([QA-07](./quality-attributes.md#qa-07-observability)).

### What makes an outcome count as evidence

The sources leave "evidence validity" open (dossier 05). **P-13** proposes that
an execution outcome counts as evidence for a guard only if all of these hold:

1. it answers an execution request that is in the authoritative record;
2. its origin is a provider that was authorised for that request;
3. its attribution is present;
4. the request it answers belongs to a pending transition, not a withdrawn one;
5. it is about the thing the guard judges. A spelling check of last week's
   draft says nothing about today's.

An outcome that fails a condition is still kept in the record as history. It
does not satisfy a guard.

### Once only

**P-12.** Three rules keep repeated or competing messages harmless:

- A transition request is decided once. A second copy of the same execution
  outcome changes nothing.
- A subject has at most one pending transition at a time. A second request
  while one is pending is refused at admission.
- A transition is authorised from the state the subject is in when the engine
  decides. A request that assumed an older state is refused.

### Recovery

"Pending progression can be recovered from authoritative events following
interruption" (dossier 08;
[AS-04](./acceptance-scenarios.md)). For that to be possible, whatever is
needed to resume must already be in the record. **P-11** therefore proposes:
a pending transition, its execution requests and their outcomes are recorded
before anyone acts on them, and recovery reads nothing but the record.

After an interruption the record shows, for each pending transition, one of
three positions:

| The record shows | What recovery does |
|---|---|
| Execution requests with no outcome | The work may or may not have been done. If repeating is safe, make a new attempt. If not, ask a person with authority (**P-14**). |
| Outcomes for every action, no decision | Judge the guards and decide. |
| A decision | Nothing. The transition is over. |

Recovery never guesses an outcome and never authorises a transition that the
evidence does not support
([QA-05](./quality-attributes.md#qa-05-integrity),
[QA-06](./quality-attributes.md#qa-06-recoverability)).

## 5. Delegation to a child Mission

"A work package may delegate its fulfilment to another mission" (dossier 04).
The child is an ordinary Mission: it has its own definition, its own lifecycle
and its own work packages, and it runs by the same semantics
([INV-08](./invariants.md#inv-08-recursion-uses-the-same-semantics-at-every-level)).
A campaign, an epic or a chapter is this one mechanism used again; the engine
has no entity per level (dossier 04; brief). Terminology and visible depth are
presentation concerns, and a surface's visible hierarchy "must not limit
underlying capability" (dossier 04, 06).

*Example.* The dinner Mission has a work package "dessert". The household
hands it to a neighbour who bakes, as a child Mission "bake the cake" with a
lifecycle of its own.

```mermaid
sequenceDiagram
    participant PW as Parent work package
    participant ME as Mission Engine
    participant EV as Events
    participant CM as Child Mission

    PW->>ME: A transition requires delegated fulfilment
    ME->>EV: Record the delegation and the new child Mission
    Note over CM: Runs its own lifecycle under its own definition
    CM->>ME: Reaches a terminal state
    ME->>EV: Record the child's progression, fulfilled or unfulfilled
    EV-->>ME: Child progression as evidence for the parent
    ME->>ME: Judge the parent's guards on it
    alt Every guard is satisfied
        ME->>EV: Record the parent's progression
    else A guard is not satisfied
        ME->>EV: Record the refusal, parent state unchanged
    end
```

The sources ask "how child outcomes become parent evidence" and how cycles are
prevented (dossier 04). **P-08** proposes four rules.

1. **The child's fulfilment is evidence, not authority.** It is evidence of the
   second kind in [section 2](#where-evidence-comes-from). It does not move
   the parent work package. This is the rule for execution outcomes (dossier
   05) applied to a child Mission.
2. **What the parent may conclude is what its own guards say.** A fulfilled
   child satisfies a guard that asks for a fulfilled child. The parent's
   definition may ask for more: a tasting, an inspection, an editor's
   decision. A cake that was baked is not yet a dessert that was accepted.
3. **An unfulfilled child is evidence too.** The parent work package does not
   fail by itself. Its definition decides what is possible next: delegate
   again, do the work another way, or move to an unfulfilled terminal state.
4. **A delegation creates its child, and a child has one parent work
   package.** A Mission can then never be its own ancestor, so no cycle check
   is needed. How deep delegation may go is policy (dossier 04), held by
   Charter (answer Q-13), not mechanics. Two work packages that both need one result use a dependency
   guard (F5), not a shared child.

## 6. Binding to a definition revision

**P-09** answers
[D-07](../plans/open-decisions.md#d-07-definition-revision-binding):

- A Mission is *bound* to one definition revision when it starts. The binding
  is part of the authoritative record.
- The binding covers the whole definition: the Mission's lifecycle, its
  work-package lifecycles, their requirements and assets.
- A newer revision does not reach a running Mission by itself. Moving to it is
  a *rebinding*: an explicit request by an authorised actor, recorded, and
  refused when the subject's present state has no place in the new revision or
  a transition is pending.
- What was decided under an earlier revision stands. Past progression is never
  judged again under a later revision.
- A child Mission is bound on its own. It need not follow its parent.

*Example.* The publisher adds a legal check before "accept". Chapters already
in review finish under the rules they started with, unless the editor rebinds
them.

## Authoritative record

The authoritative record of progression belongs to the event model (brief;
dossier 06;
[INV-03](./invariants.md#inv-03-progression-is-authoritative-in-the-event-model)).
In this model the record holds, for every subject: its bound revision, each
transition request with how it ended, each execution request and outcome, and
each authorised transition. A subject's state is what the authorised
transitions add up to. Readouts, projections and documents such as Markdown
status files are derived views and "must not become competing state
authorities" (dossier 06). Mission planning artefacts are not operational
state (dossier 06). What a neutral readout contains is open
([D-10](../plans/open-decisions.md#d-10-neutral-state-readout)).

## Workspace

Git is the reference workspace provider. It supplies versioning and multi-user
collaboration without building a distributed state-management system, and it
keeps decisions and development documentation near the code, which is
intentional. Committed and pushed artefacts remain a desired property
(dossier 06). Storage arrangements are configurable; colocated files, separate
refs and separate repositories are candidates, not approved layouts
([D-09](../plans/open-decisions.md#d-09-ledger-and-artefact-storage)).
Integration and landing must preserve work and Mission integrity (dossier 06).

Nothing in sections 1 to 6 depends on where or how the record is stored
([INV-05](./invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement)).

## What the model does not cover

The model is incomplete, and says so (rulings 2).

- **Who may ask for what.** The model says a request needs authority and that
  principal and agent are recorded. It does not say how authority is granted,
  delegated or checked.
- **Time.** No deadlines, time limits or expiry of evidence. An infrastructure
  failure leaves a transition pending with no rule for how long.
- **Undoing side effects.** The model says rollback is not automatic. It
  offers no way to describe or request a compensating action.
- **Actions after a decision.** Every action here is done before the decision.
  Whether a definition can ask for work once a transition is authorised, such
  as a notification, is not addressed.
- **Tasks.** The dossier names them; the model gives them no semantics.
- **Whether a definition is well formed.** A lifecycle with no reachable
  terminal state, or two work packages that each wait for the other, is not
  ruled out here.
- **Order across subjects.** "Once only" covers one subject. The model says
  nothing about order between subjects or between Missions.
- **Leaving a terminal state**, degrees of fulfilment, and what happens to
  running children when their parent ends. These are
  [questions for the Architect](../adr/0003-coordination-model.md#questions-for-the-architect).
- **Rebinding in detail.** How states of one revision map to states of
  another is left to the definition's owner.
- **Allocation.** Which responsibility checks, records, detects or resumes
  each thing above the level the sources already state is step 4. The
  questions the model raises are kept in
  [elaboration inputs](../plans/elaboration-inputs.md#4-responsibility-allocation).
- **Contracts as such.** Formats, fields and protocols belong to the
  components that own them
  ([INV-11](./invariants.md#inv-11-components-own-their-contracts)).
- **Two questions that came only from the investigation**: the end state of
  today's built-in guards, and who certifies the guarantees of a custom
  mission type
  ([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment),
  [D-08](../plans/open-decisions.md#d-08-transition-request-and-outcome-contract)).
  The model does not answer them.
