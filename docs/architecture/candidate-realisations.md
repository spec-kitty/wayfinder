---
title: "Candidate realisation: lifecycle interpretation and event-mediated execution"
description: One candidate way to realise coordination, a lifecycle interpreter with event-mediated execution, where it fits, and three structural choices for any realisation.
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Architecture
kind: Explanation
tags: [candidate, realisation, lifecycle, events, intended-architecture]
related:
  - architecture/logical-architecture
  - architecture/invariants
  - architecture/domain/undertakings-and-coordination
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - context/architect-disposition-2026-12-11-hidden-treasure
sidebar:
  order: 8
---

# Candidate realisation: lifecycle interpretation and event-mediated execution

*View: logical architecture (candidate realisation).*

This page describes one coherent way to realise the coordination of work.
The whole page is **Candidate**. The design fits coordination that follows a
reusable recipe and warrants a durable, replayable history. It is not
required for work to be undertaken, and nothing here is an obligation on
direct or lightly coordinated work. State machines and event-mediated
execution are candidate mechanisms, not foundations (**Decided**,
[ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md),
decision 1). The earlier commitment to event-mediated execution is not an
unconditional architectural requirement; event mediation remains a
candidate realisation (**Decided**,
[disposition of Operation Clear Deck](../context/architect-disposition-2026-12-11-clear-deck.md),
section 3; [ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)).
"Candidate" does not mean "rejected": the design remains a good fit where
its conditions hold.

The page uses the design's own vocabulary: Mission, lifecycle, transition,
guard; the [glossary](../context/glossary.md) gives them. It describes no
existing software and defines no API, schema or message format.

## The design in brief

A **lifecycle interpreter** coordinates a Mission. It reads a Mission
definition, which a Mission Type supplies, and holds no knowledge of the
application domain. When a transition needs work, the interpreter does not
call a performer. It records an **execution request**, waits logically for a
correlated outcome, and judges that outcome against the definition's guards.
The **event record** is the authority for where the Mission stands; every
other view is derived from it. A Work Package may delegate its fulfilment to
a **child Mission**, coordinated in the same way.

```mermaid
sequenceDiagram
    autonumber
    actor A as Actor (human or agent)
    participant LI as Lifecycle interpreter
    participant CH as Charter
    participant EV as Event record
    participant PF as Performer

    A->>LI: Request progression
    LI->>CH: Which definition, guards, actions and evidence apply?
    CH-->>LI: Applicable definition
    LI->>EV: Record execution request
    EV-->>PF: Request (when an authorised performer takes it)
    PF->>EV: Correlated outcome, with origin and attribution
    EV-->>LI: Outcome as evidence
    LI->>LI: Evaluate evidence against guards
    alt Guards satisfied
        LI->>EV: Record progression
    else Refused
        LI-->>A: Refuse progression
    end
```

The diagram is logical. It names who decides and who records, not calls,
transports or process boundaries. The adaptation of the request to the
performer's native form is left out for brevity.

## The lifecycle interpreter

The interpreter runs configuration-defined state machines. The lifecycle of
a Mission and the lifecycle of a Work Package are both configuration. The
interpreter does not know software-development phases, the names of states,
or a hierarchy of projects, epics and tasks. A nine-state software
Work Package lifecycle is a reference configuration, not interpreter
vocabulary. Stable execution semantics do not imply stable lifecycle
definitions.

- **Mission definition.** The configuration a recipe supplies: lifecycle,
  transition requirements, guards and assets.
- **Semantic floor.** The few meanings the interpreter fixes without knowing
  a state name: an initial state, terminality, a fulfilled or unfulfilled
  outcome, and pending transition execution kept apart from lifecycle
  state. This is the floor of the interpreter. The floor for work under any
  arrangement is the
  [shared work semantics](./domain/work-packages-and-execution.md#three-things-kept-apart).
- **Boundary test.** A new Mission Type is introduced by configuration, and
  the interpreter is not modified.

*Example.* A writing Work Package asks to move on to review. Assets supplied
with the recipe run a spellcheck, formatting and a delivery validation. If
all pass, the Work Package moves to review. If one fails, progression is
refused and the reviewer is not troubled: the author finishes the job first.
Nothing already done is undone by the refusal. This is a lifecycle
definition with guards, not a writing-specific path through the interpreter.

Friction met while fitting a kind of work to the interpreter may point to an
invalid abstraction, not to a missing workaround.

## Event-mediated execution

- The interpreter requests execution through the event record and waits
  *logically* for a correlated outcome. No thread is blocked, and the
  interpreter depends on no particular performer.
- Performers do the work and report outcomes. They do not advance lifecycle
  state. An outcome is evidence
  ([INV-09](./invariants.md#inv-09-outcomes-are-evidence-not-authority)).
- A refusal is explicit, and it does not imply that earlier effects are
  undone
  ([INV-06](./invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly)).
  A failed verification is not an infrastructure failure.
- **Event-mediated is not infrastructure.** It prescribes no new broker,
  queue, daemon or scheduler. Participants may work remotely,
  asynchronously or on demand.
- Recipes supply transition actions and verifications as assets. An
  execution may be a prompt instruction, a simple command or an elaborate
  executable in any language. Prompt templates stay thin: placeholder
  substitution and section aggregation, then adaptation to the performer.
  They are not a second coordination engine.
- No new scripting language or plugin ecosystem is introduced without
  demonstrated need.
- Closed, software-specific enumerations of state or topology are not
  frozen into contracts.
- Shared event semantics are reused for directly invoked and
  Mission-coordinated work wherever their meanings coincide (candidate
  direction of the commission of 11 December 2026).

## Event-derived progression

Within this design the event record is the authoritative account of how a
Mission progressed. Readouts, projections and status documents are derived
and do not become competing stores of state. That is this design's answer
to a general requirement: for each kind of operational information, one
representation is authoritative ([INV-03](./invariants.md)).

The design would have to provide what it relies on. None of it is assumed:

- the order and correlation of the facts recorded;
- how complete the record is expected to be, and a witness against which a
  missing or altered entry can be detected
  ([history integrity](./domain/guarantees.md#history-integrity));
- that a readout claims nothing about present validity or availability
  that the record does not support.

No history is claimed to detect its own truncation universally. Recovery by
replaying the record
holds only as far as those conditions hold.

## Recursion by child Mission

A Mission breaks intent into Work Packages. A Work Package may delegate its
fulfilment to a child Mission, to any depth, with no special entity for a
campaign, an epic or any other organisational level. The child's outcome is
evidence for the parent Work Package. It does not by itself fulfil it. The
mechanics are the same at every level; the representation need not be. The
general form, in which a Work Package delegates to a further pursuit however
that is coordinated, is on
[Work Packages and execution](./domain/work-packages-and-execution.md#decomposition-and-execution-arrangement).

## Its boundary

A boundary was drawn around this design under the name Mission Coordination.
It bounds lifecycle-governed coordination. It does not bound all operational
coordination, because a defined lifecycle is optional.

| Aspect | Content |
|---|---|
| Purpose | Enable participants to progress towards a shared objective according to a defined lifecycle, without prescribing the nature of their work. |
| Concepts it owns | Mission instance, lifecycle state, transition, pending transition, progression, child Mission. |
| Decision it alone makes | Whether and how a Mission may progress, according to its governing definition and the available evidence. |
| Messages in | Lifecycle definitions; transition requests; execution outcomes; authorised interventions. |
| Messages out | Execution requests; progression decisions; state change events; Mission outcomes. |
| Guarantees it would offer | Progression independent of the application domain. The governing lifecycle is respected. Mission state is recoverable. Transition decisions are consistent. No competing authority over progression. |
| Exclusions | It defines no domain-specific lifecycle, executes no domain task, prescribes no storage mechanism, owns no presentation and interprets no performer-specific instruction. |

Where a recipe declares named states, their meanings belong to whoever
defines the recipe. Where a running Mission currently stands belongs
semantically to coordination. Neither settles where anything is stored.

## Where it fits and where it does not

The four cases illustrate; they are not a classification of
[coordination arrangements](./domain/undertakings-and-coordination.md#coordination-arrangements).

| Arrangement | Fit |
|---|---|
| Mission-based coordination that follows a recipe, with several Work Packages, guards, and a need for durable history and recovery | Good. This is what the design was made for. |
| The same, with coordination records kept apart from the result | Workable, but the design's guarantees must be restated for separated places: no single act covers both, and partial success must be intelligible. |
| A Governed Operation: direct governed invocation of one piece of work | Poor. A lifecycle definition, a request record and a correlated outcome are more than the work needs. One lightweight record may hold all that is required. |
| Human-led or jointly held work, where people agree progress among themselves | Poor. Progress is not a sequence of guarded transitions, and no recipe need exist. |

Work may start in an arrangement where the design does not fit and later
warrant it. Moving to it must not restart the Undertaking or duplicate its
history
([progressive formalisation](./domain/undertakings-and-coordination.md#progressive-formalisation)).

## Git as the reference arrangement

The existing reference arrangement keeps results and coordination records in
Git. It gives versioning, good multi-user support and reuse without building
a distributed state-management system, and a single commit can cover records
that are kept together. Git is a tactical choice, not a requirement of the
domain
([INV-05](./invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement)).
Independence from a particular infrastructure is the direction; it is not a
commitment to build other providers now. Confirmed by the Architect on
29 November 2026, and kept here as a statement about this arrangement: a
configurable storage location never means untracked local files. In a
Git-backed deployment, coordination records are still committed and
pushed. Where records are placed, and what
each placement can and cannot guarantee, is on
[placement, custody and recovery](./domain/placement-and-lifetimes.md#co-located-and-separated-arrangements).

## Three structural choices

**Candidate.** Three choices shape any realisation of the
[responsibilities](./logical-architecture.md#the-responsibilities), this
design or another. Each alternative is given with what it gives and costs.
None is preferred beyond the reasons given, none is decided, and none is a
cutover: existing mechanisms keep their operational authority
([ADR-0006](../adr/0006-component-contracts-and-semantic-authority.md)).
Statements about existing software are evidence from
[Operation First Assembly](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md).

**Where coordination records live.** The default is a separate product
decision
([worklist](../plans/open-decisions.md#the-default-placement-of-coordination-records)).
Only the first alternative has been observed.

| Alternative | Gives | Costs | Asks of the arrangement |
|---|---|---|---|
| Co-located on the lines that carry the product | One act for a contribution and its record. The product's history witnesses the record for free. | Bookkeeping in what an assessor reads. Writing a status fact is writing the Target. The record forks with every working copy, so exclusivity needs one line singled out. | Nothing new. An operation that moves several places still needs its own intent. |
| A line or namespace of its own in the same store | Review clarity. One line for all writers. The store's history still witnesses. | Nothing across the two is one act, so partial success is ordinary. Unpublished references do not travel between copies. | An operation intent or self-identifying contributions; "destination missing" told apart from "empty". |
| A separate store or service | Independent lifetimes; several Undertakings; products not kept in version control. | The integrity witness must be replaced. Reachability becomes a [fault](./arrangement-statements.md#faults-in-scope). Retiring the store is a retirement under [continued availability](./domain/guarantees.md#continued-availability). | All of the second, plus a declared witness and "unreachable is not empty". |

**One attempt record, or several.** The rule either way: an attempt
recorded under one arrangement can be referred to from another without
being copied or replayed
([Execution attempt](./domain/work-packages-and-execution.md#execution-attempt)).

| Alternative | Gives | Costs |
|---|---|---|
| One attempt identity carried on the facts that already exist | The smallest change and no new store. One derivation of who performed. | Two representations remain and every reader applies the join. Direct and Mission attempts still look different. |
| One record shape for every attempt, that of a direct operation | One reader and one listing of what is unfinished. Progressive formalisation by construction. | A Mission's taking-on and state annotations are re-expressed around it: a convergence with migration questions for existing records. |
| Attempt-like records that cannot be joined | No work. | Work and attempt cannot be told apart, and recovery cannot tell one attempt's effects from another's. Not credible. |

The first leaves the second reachable: the identity it introduces is what
the second would need.

**How a half-done operation is found without its performer.** The
[common condition](./domain/guarantees.md#the-common-condition) asks for
one of the first two; the arrangement says which.

| Alternative | Gives | Costs |
|---|---|---|
| Operation intent before the first effect, in the Coordination role | A successor finds everything in one place. Undo is possible, since the intent says what was expected and what will be left. | The Coordination role must be reachable before any effect. An intent can outlive its truth and needs discharge. |
| Self-identifying effects: each names its work and attempt | Works when the Coordination role cannot be reached. An orphan misleads nobody. | The successor asks every destination. Nothing says what was about to happen. Every contribution needs the convention. |
| Both, by class of operation | An attempt handing in its own contribution writes nothing extra. An operation on several places is recoverable. An effect that cannot be undone has two witnesses. | Two rules, and a judgement about which class an operation is in. |

## Open design questions

These are questions about this mechanism. They are left to solution design
and are not on the
[worklist](../plans/open-decisions.md#left-to-solution-design) one by one.

- **The floor.** Dependency satisfaction, cancellation, child fulfilment and
  the prevention of cycles.
- **Request and outcome.** Correlation, duplicate delivery, concurrent
  requests, durable requests, retries, side effects, cancellation, recovery,
  and what makes a report count as evidence.
- **Transitions.** How far a transition is atomic, given that no placement
  gives universal atomicity; where guard evaluation starts and stops.
- **Definitions.** Which revision of a definition binds work in flight
  ([recipes and binding governance](../plans/open-decisions.md#recipes-and-binding-governance-in-charter)).
- **Delegation.** Identity, authority, failure propagation and acceptance
  between a parent Work Package and a child Mission.
- **Readout.** What a neutral readout of state contains, and whether it
  covers recursive relationships.
- **Vocabulary.** Whether "Mission instance" differs from "Mission"; whether
  a "Mission outcome" is a report, a verdict or a deliverable; one name for
  pending transition execution; in which sense the boundary "owns"
  progression while the record holds it; how its candidate guarantees relate
  to the [invariants](./invariants.md).

## Sources

- [Disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md),
  Decision 1, and
  [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md):
  the standing of these mechanisms.
- [Operation First Assembly](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/first-assembly/README.md):
  the three structural choices and their evidence.
- [Inception brief](../context/inception-brief.md) and
  [inception dossier](../context/inception-dossier.md), sections 04 to 06:
  the design's origin.
- [Strategic domain proposal](../context/strategic-domain-proposal.md),
  section 5: the Mission Coordination canvas.
- [The Architect's response of 29 November 2026](../context/architect-response-2026-11-29-strategic-design.md):
  the ruling on declared states and current state.
- The design as first described, with the Architect's confirmations of
  29 November to 1 December 2026, kept as written:
  [coordination semantics](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/coordination-semantics.md),
  [the Mission Coordination canvas](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/contexts/mission-coordination.md)
  and the
  [logical architecture](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/logical-architecture.md)
  of that date.
