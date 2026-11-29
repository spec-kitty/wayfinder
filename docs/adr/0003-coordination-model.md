---
title: "ADR-0003: Coordination model"
description: Proposed - one coordination model for Mission definitions, transitions, evidence and delegation, which settles D-06, D-07 and D-08 together as its sub-decisions.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: ADR
kind: ADR
tags: [coordination-model, mission-engine, semantic-floor, proposal]
related:
  - ref: architecture/coordination-semantics
    note: The model this record proposes to adopt, with its diagrams and examples.
  - adr/0002-founding-logical-architecture
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - plans/open-decisions
  - ref: context/architect-rulings-2026-11-29
    note: Section 4 asks for D-06, D-07 and D-08 to be addressed within one coherent coordination model.
---

# ADR-0003: Coordination model

## Status

Proposed. Not approved.

## Context

The Architect ruled on 2026-11-29 that coordination is to be defined before its
responsibilities are allocated, and that D-06, D-07 and D-08 are to be
addressed "in the context of a coherent coordination model rather than as
isolated administrative decisions"
([rulings](../context/architect-rulings-2026-11-29.md), section 4).

The [founding sources](../context/founding-sources.md) give the outline: a
generic engine that interprets configuration-defined state machines, execution
mediated through Events, outcomes as evidence, recursive composition, and the
event model as the authoritative record. They leave named points open
([dossier](../context/inception-dossier.md), sections 04, 05 and 13):

- the semantic floor, with dependency satisfaction, cancellation, child
  fulfilment and cycle prevention
  ([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment));
- how a running Mission binds to a definition revision
  ([D-07](../plans/open-decisions.md#d-07-definition-revision-binding));
- the transition request and outcome contract: correlation, duplicate
  delivery, concurrency, durable requests, recovery, cancellation, evidence
  validity and authorisation
  ([D-08](../plans/open-decisions.md#d-08-transition-request-and-outcome-contract)).

The three depend on each other. What recovery must restore depends on what a
pending transition is (D-06). What a recorded decision means later depends on
the revision it was made under (D-07). Whether a child's result moves its
parent depends on what counts as evidence (D-08). Deciding them one by one
would produce three answers that need not fit.

This record stays at the logical level. It names no package, service, API,
schema, file format, broker, queue, daemon or scheduler, and it allocates
nothing to the seven responsibilities beyond what the sources already state.

## Decision (proposed)

Adopt the coordination model on
[coordination semantics](../architecture/coordination-semantics.md) as the
intended meaning of coordination in Spec Kitty. In short:

1. **A Mission definition** holds lifecycles, transition requirements, assets
   and policy. A lifecycle declares its initial state, its terminal states and
   whether each terminal state is fulfilled or unfulfilled.
2. **A transition** is requested by an actor, requires guards and actions, and
   is decided by the engine on evidence. An action's execution outcome is
   evidence; so is another subject's recorded progression; so is a recorded
   decision by an authorised person. None of them moves a subject by itself.
3. **A pending transition is not a state.** A request ends as authorised,
   refused or withdrawn; only an authorised one changes the subject's state.
4. **Recovery reads the authoritative record and nothing else.**
5. **Delegation** makes a child Mission whose fulfilment is evidence for the
   parent work package.

Accepting this record would accept the model as direction and settle D-06,
D-07 and D-08 as below. It would not approve the coordination semantics page;
a page is approved only by its own marker
([ADR-0001](./0001-architectural-authority-and-knowledge-lifecycle.md) §2).

The three sub-decisions follow. Each gives the question, the options that fit
the model, what each option commits the system to, and a recommendation.

### Sub-decision A: the semantic floor (D-06)

**Question.** Which meanings does the engine fix without knowing any state
name, and do dependency satisfaction, cancellation, child fulfilment and cycle
prevention belong among them?

| Option | The engine fixes | Commits the system to |
|---|---|---|
| A1. The candidate floor only | Initial state, terminality, fulfilled or unfulfilled, pending transition distinct from state. | The smallest engine. But dependency and child fulfilment need some way for one subject's result to reach another's guard; with none in the floor, each definition or provider invents its own, and recursion stops being "the same mechanics". |
| A2. The candidate floor and three relations | A1, and: one subject's recorded progression can be evidence for another's guard; a pending transition can be withdrawn; a work package can delegate to a child Mission whose fulfilment is evidence. Dependency satisfaction and cancelling a subject stay configuration. | A small engine with one cross-subject mechanism. Definitions carry more: every dependency rule and every way to abandon work is written as a guard or a transition. |
| A3. A rich floor | A2, and fixed rules for dependency satisfaction, a built-in cancelled condition, and automatic roll-up of child fulfilment into the parent. | Less to configure. But the engine then holds policy that differs by domain: which progression satisfies a dependency, whether a failed child fails its parent. That is domain knowledge by another name. |

**Recommended: A2.** It adds to the dossier's candidate floor only what
dependency, cancellation and recursion each need from the engine, and it keeps
every rule that could differ by domain in the definition. It treats a child's
fulfilment exactly as the dossier treats an executor's success: as evidence,
not authority. Cycles are prevented by construction: a delegation creates its
child, and a child has one parent work package, so no Mission can be its own
ancestor. Depth is policy, held by Charter (the Architect's answer Q-13,
[questions for the operator](../plans/open-decisions.md#questions-for-the-operator)).

### Sub-decision B: definition revision binding (D-07)

**Question.** Does a running Mission keep the definition revision it started
with, and how does it move to a newer one?

| Option | Rule | Commits the system to |
|---|---|---|
| B1. Pinned for life | A Mission keeps its starting revision until it ends. | Simple and predictable. A long Mission can never take a correction to its definition; the only way out is to abandon it and start again. |
| B2. Floating | A Mission always follows the newest revision. | Corrections arrive at once. But a subject can find itself in a state the new revision does not have, and a past decision can no longer be explained by the rules in force. Recovery from the record becomes unreliable. |
| B3. Pinned, with explicit rebinding | A Mission is bound at start and the binding is recorded. Moving to another revision is an explicit, authorised, recorded request, refused when the present state has no place in the new revision or a transition is pending. Past progression is never judged again. A child Mission is bound on its own. | Predictable by default, correctable on purpose. Someone must decide to rebind, and a definition's owner must say how states carry over. |

**Recommended: B3.** The record can always be read under the revision each
decision was made under, which recovery and integrity need. A lifecycle can
still change without touching the engine. The stop before rebinding is
deliberate friction: changing the rules of running work is a governance act.

### Sub-decision C: transition request and outcome (D-08)

**Question.** What must hold of requests and outcomes, whatever contract the
owning components choose, for a transition to be decided once, on valid
evidence, and to be recoverable?

| Option | Wayfinder records | Commits the system to |
|---|---|---|
| C1. Nothing | The contract is wholly component-owned. | No cross-boundary expectation. Recovery, duplicates and evidence validity would be whatever each component happens to do, and could not be allocated or assured. |
| C2. Properties, not formats | A short list of properties the contract must have. Components choose every format and mechanism. | Enough to allocate and to assure. Components must show their contracts have the properties. |
| C3. The contract itself | Fields, message shapes and protocols. | Wayfinder would own a component contract, against the founding direction. |

**Recommended: C2**, with these properties:

1. **Identity and correlation.** A transition request, an execution request
   and an execution attempt each have their own identity. An execution outcome
   names the execution request it answers, the attempt and provider it came
   from, and its principal and agent.
2. **Recorded before acted on.** A pending transition, its execution requests
   and their outcomes are in the authoritative record before anyone acts on
   them. Nothing depends on a waiting process.
3. **Once only.** A transition request is decided once. A repeated outcome
   changes nothing. A subject has at most one pending transition. A request
   that assumed an older state is refused.
4. **Evidence validity.** An outcome counts as evidence only if it answers a
   recorded request, comes from a provider authorised for it, carries its
   attribution, belongs to a transition still pending, and is about the thing
   the guard judges.
5. **Two failure kinds.** A failed verification is valid evidence with a
   negative finding, and the transition is refused. An infrastructure failure
   is no evidence, and the transition stays pending. An asset contract says
   whether repeating its action is safe; if not, a person with authority
   decides.
6. **Refusal and withdrawal are explicit and recorded**, each with its reason.
   A pending transition can be withdrawn by an authorised actor. A late
   outcome for a withdrawn transition is kept as history and satisfies
   nothing. Side effects are not rolled back.
7. **Recovery from the record alone.** After an interruption, each pending
   transition is resumed from what the record shows, and no outcome is ever
   assumed.

## Proposals beyond the sources

The sources are silent or open on each point below. Each is a proposal of this
elaboration and is marked with the same number on the
[coordination semantics](../architecture/coordination-semantics.md) page.
The Architect may accept, change or reject each one separately.

| # | Proposal | Sub-decision |
|---|---|---|
| P-01 | A definition carries three contracts: the lifecycle contract, the transition requirement and the asset contract. | Model |
| P-02 | The definition declares the terminal states and gives each one fulfilment value; the engine never infers either. | A |
| P-03 | Terms: "subject" for a Mission or work package that follows a lifecycle; "execution outcome" kept apart from "fulfilment"; definitions of actor, principal, agent, execution attempt and session. | Model |
| P-04 | A request is admitted or refused at admission (no such transition, no authority, or unsupported, not permitted or unauthorised semantics). An admitted request ends as authorised, refused or withdrawn. These words are engine-fixed and are not lifecycle state names. | A |
| P-05 | Three kinds of evidence, treated alike: an execution outcome, another subject's recorded progression, a recorded decision by an authorised person. A human stop is a configured guard. | Model |
| P-06 | One subject's recorded progression can be evidence for another's guard. Dependency satisfaction is a configured guard, not a floor concept. | A |
| P-07 | Cancelling a subject is a configured transition to an unfulfilled terminal state. Withdrawing a pending transition is a floor concept. | A |
| P-08 | A child's fulfilment is evidence, not authority; the parent concludes only what its guards say; an unfulfilled child is evidence too; a delegation creates its child and a child has one parent work package. | A |
| P-09 | Binding at start, recorded; explicit rebinding; past progression stands; a child is bound on its own. | B |
| P-10 | Identities for transition request and execution request; an outcome carries correlation, origin and attribution. | C |
| P-11 | Recorded before acted on; recovery reads only the record. | C |
| P-12 | Once only: one decision per request, one pending transition per subject, stale requests refused. | C |
| P-13 | Five conditions for an outcome to count as evidence. | C |
| P-14 | Failed verification refuses; infrastructure failure leaves the transition pending; an asset contract says whether repeating is safe. | C |
| P-15 | Refusals and withdrawals are recorded with their reason. | C |

## Questions for the Architect

The model needs an answer to each of these and the sources give none. No
answer is assumed on the page.

1. **Leaving a terminal state.** Is a terminal state final in the floor, or
   may a definition allow a subject to be reopened? If it may, a fulfilment
   already used as evidence elsewhere could later be withdrawn.
2. **Degrees of fulfilment.** Are "fulfilled" and "unfulfilled" enough, or
   must the floor allow a partial fulfilment?
3. **A parent that ends first.** When a parent work package is abandoned,
   what happens to its running child Mission? The model fixes nothing. Is it
   a floor rule or policy?
4. **One parent per child.** Is it acceptable that a Mission fulfils one work
   package only, and that a shared result is expressed as a dependency?
5. **People who do the work.** Is a person who performs a required action an
   execution provider like any other, with a request and an attributed
   outcome? The model assumes the same pattern for people and for AI.
6. **One pending transition per subject.** Is this restriction acceptable, or
   must a subject allow several requests in flight?
7. **Tasks.** The dossier says a Mission decomposes into work packages and
   tasks. Do tasks have a lifecycle of their own, or are they content of a
   work package?

## Consequences

### Positive

- D-06, D-07 and D-08 get answers that fit each other, from one model.
- A new domain needs no engine change for its dependency rules, its ways of
  abandoning work or its human stops; all three are configuration.
- Recovery, duplicate handling and evidence validity become properties that
  can be allocated to responsibilities and assured, without Wayfinder owning a
  contract.
- Deliberate friction has a defined place: a guard that needs a person's
  recorded decision, and the stop before rebinding.

### Negative

- Definitions carry more. Writing a good definition becomes real work, and a
  poor one can deadlock or never end; the model does not yet say who checks.
- One pending transition per subject and one parent per child are
  restrictions. Some ways of working will have to be expressed differently.
- Recording refusals, withdrawals and every request adds to the authoritative
  record.

### Risks

- Fifteen points go beyond the sources. If several are rejected the model may
  need reworking as a whole, not patching.
- "Is about the thing the guard judges" (evidence validity) is easy to state
  and hard to make exact. It may need its own decision.
- The model has no notion of time. An infrastructure failure can leave a
  transition pending indefinitely until a later step adds a rule.

## Alternatives considered

### Decide D-06, D-07 and D-08 separately

Not proposed: the Architect ruled against isolated decisions, and the three
constrain each other as the context shows.

### Derive the model from the existing implementation

Not proposed: the inception brief rules that intended architecture is not
assembled from historical code, tests, ADRs or tracker issues. The existing
nine-state work-package lifecycle appears only as an example configuration.

### A rich floor, a floating binding, or a Wayfinder-owned contract

Options A3, B2 and C3 above. Not recommended, for the reasons given with each.

## What this record does not decide

It allocates nothing to the seven responsibilities; the allocation questions
the model raises are in
[elaboration inputs](../plans/elaboration-inputs.md#4-responsibility-allocation).
It does not settle D-09, D-10 or D-11. It does not answer the two questions in
D-06 and D-08 that came only from the investigation. The page lists
[what the model does not cover](../architecture/coordination-semantics.md#what-the-model-does-not-cover).

## References

- [Coordination semantics](../architecture/coordination-semantics.md), the
  model.
- Founding sources: [inception dossier](../context/inception-dossier.md)
  sections 04, 05, 06, 08 and 13;
  [inception brief](../context/inception-brief.md#coordination-semantics);
  [Architect's rulings](../context/architect-rulings-2026-11-29.md) sections 2
  and 4, and the Architect's answers Q-09 and Q-13 under
  [questions for the operator](../plans/open-decisions.md#questions-for-the-operator).
- [ADR-0002](./0002-founding-logical-architecture.md), the founding baseline
  this model elaborates. ADR-0002 is itself *Proposed*.
- Candidate registers the model was checked against:
  [invariants](../architecture/invariants.md),
  [quality attributes](../architecture/quality-attributes.md),
  [acceptance scenarios](../architecture/acceptance-scenarios.md).
