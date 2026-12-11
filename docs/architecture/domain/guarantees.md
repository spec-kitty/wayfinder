---
title: Qualities, invariants and guarantees
description: Design qualities D-01 to D-27, semantic invariants I-01 to I-08 and the four practicable guarantees with their conditions, responsible parties and limits.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, guarantees, invariants, desiderata, intended-architecture]
audience:
  - profile: architect
    guidance_text: The four guarantees are your direction made practicable. The property is marked Decided; conditions, limits and responsible parties are Candidate and link to the worklist.
  - profile: kitty-maintainer
    guidance_text: Nothing here withdraws or weakens a guarantee a product already supports. Which those are is a worklist matter.
  - profile: software-engineer
    guidance_text: The qualities and invariants are design aids. None is a feature to build, a field to add or a check to pass.
  - profile: innocent-bystander
    guidance_text: An invariant says one fact does not prove another. A guarantee is a promise someone has to keep, so it says who and under what conditions.
related:
  - architecture/domain
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/invariants
  - architecture/quality-attributes
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/untangled-kitty-acceptance-material-2026-12-11
---

# Qualities, invariants and guarantees

*View: domain decomposition.*

This page is the one home of three lists: the design qualities by which
alternative designs are compared, the semantic invariants that forbid
certain inferences, and the four guarantees the architecture intends
someone to provide. How the guarantees bind the logical architecture is
on [guarantees and invariants](../invariants.md).

## Kinds of statement

Four kinds of statement are kept apart, so that none becomes another by
repetition.

- A **semantic invariant** forbids an inference: one fact does not
  establish another. It is kept by not inferring. Nobody has to act for
  it to hold.
- A **guarantee** is something intended to hold that someone has to
  provide. It has conditions, a responsible party, an applicability and
  limits. A guarantee never claims knowledge that the party providing it
  cannot have.
- An **existing supported guarantee** is something a product already
  promises. It stays in force until an explicit authorised decision
  changes it.
- A **hypothesis** proposes an explanation, to be tested against
  evidence. It does not become a guarantee because the design adopts a
  distinction it suggested. That independent lifetimes explain a family
  of past incidents is a research hypothesis; that an established
  dependency stays satisfied is a guarantee the design intends.

A **design quality** is none of these. It states a benefit to weigh.

## Design qualities D-01 to D-27

The guiding qualities of the intended design, used to compare alternative
realisations. They are reasoning and validation aids. They are not an
inventory of features, and no row is a check to pass. The wording is that
of the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
which holds the full text. Particular weight is placed on D-01 and D-12:
capabilities that today come as one indivisible package are to be useful
separately and combinable.

| Id | Quality | Intended benefit |
|---|---|---|
| D-01 | Proportionate coordination | Simple undertakings remain simple. |
| D-02 | Independent lifetimes | Activities, contributions, resources and assurance can evolve independently. |
| D-03 | Operational autonomy | Participants retain discretion within legitimate constraints. |
| D-04 | Asynchronous collaboration | Participants need not be simultaneously available. |
| D-05 | Execution independence | Coordination does not prescribe execution environments or mechanisms. |
| D-06 | Contribution independence | Useful results remain intelligible independently of their production environment. |
| D-07 | Semantic integrity | Operational facts, assessments, decisions and outcomes remain distinguishable. |
| D-08 | Non-interference | Participants do not inadvertently destroy or invalidate independently produced work. |
| D-09 | Practicable recoverability | Interrupted or unsuccessful activities leave intelligible recovery options. |
| D-10 | Dependency continuity | Required capabilities, information and contributions remain available or are appropriately substituted. |
| D-11 | Contextual governance | Expectations and decision authority remain applicable to the undertaking. |
| D-12 | Composability | Coordination, isolation, incorporation and assurance capabilities can be combined when needed. |
| D-13 | Operational intelligibility | Participants can understand what happened, what remains outstanding and what requires attention. |
| D-14 | Evolutionary adaptability | Existing operational mechanisms can be substituted without unnecessarily disrupting collaboration. |
| D-15 | Placement independence | Logical associations survive alternative physical arrangements. |
| D-16 | Storage independence | Domain semantics remain independent of storage mechanisms, whilst guarantees available through particular arrangements remain explicit. |
| D-17 | Topological flexibility | Appropriate individual, shared or parallel execution arrangements. |
| D-18 | Mechanical transparency | Participants need not manually orchestrate incidental persistence and retrieval. |
| D-19 | Review signal preservation | Coordination records do not unnecessarily obscure substantive results. |
| D-20 | Bounded accommodation | Coherent supported variation without unlimited operator-specific exceptions. |
| D-21 | Incremental coherence | Meaningful assessable increments. |
| D-22 | Decomposition independence | Decomposition does not unnecessarily prescribe execution arrangements. |
| D-23 | Selective concurrency | Sequencing and parallelisation reflect expected benefits, dependencies and interference. |
| D-24 | Proportionate orchestration | Bounded activity without unnecessary Mission-level administration. |
| D-25 | Recipe independence | Short formulation only. |
| D-26 | Independent coordination dimensions | Planning, orchestration, durability. Short formulation only. |
| D-27 | Context separation independent of physical topology | Short formulation only. |

Notes on reading them:

- D-25 to D-27 were recorded as short formulations. They can be cited;
  they cannot yet be applied as criteria.
- In D-24, "Mission-level administration" means the administration of a
  fuller coordination arrangement. Orchestration sophistication and
  administrative overhead are different things. D-26's list is shorter
  than the
  [characteristics that vary independently](./undertakings-and-coordination.md#characteristics-that-vary-independently),
  which is the current statement.
- The second half of D-16 is the general form of every guarantee below:
  what an arrangement offers is relative to that arrangement, and is
  said.
- D-12 is not the composability of the
  [quality attributes](../quality-attributes.md). The quality attributes
  QA-01 to QA-13 are a separate list for the logical architecture; the
  two are not merged.
- The identifiers D-nn on this page are unrelated to decision records
  numbered in the same form elsewhere.

## Semantic invariants I-01 to I-08

Distinctions to preserve, in the wording of the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md).
They do not imply a separate entity, event store, state machine or
approval ceremony for each. Several of these facts may legitimately
become established through one action.

| Id | Invariant | Semantics on |
|---|---|---|
| I-01 | Termination does not establish fulfilment. | [Objective and Undertaking](./undertakings-and-coordination.md#objective-and-undertaking) |
| I-02 | Production does not establish acceptance. | [Contribution and disposition](./work-packages-and-execution.md#contribution-and-disposition) |
| I-03 | Acceptance does not establish incorporation. | [Contribution and disposition](./work-packages-and-execution.md#contribution-and-disposition) |
| I-04 | Incorporation does not establish permission to retire resources. | [Retirement and deletion](./placement-and-lifetimes.md#retirement-and-deletion) |
| I-05 | Resource retirement does not extinguish outstanding dependencies. | [Custody and continued availability](./placement-and-lifetimes.md#custody-and-continued-availability) |
| I-06 | Historical evidence does not establish present applicability. | [Historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability) |
| I-07 | Technical capability does not confer legitimate authority. | [Who answers, who decides, who acts](./organisational-domain.md#who-answers-who-decides-who-acts) |
| I-08 | An operation must not silently reverse independently produced changes. | [Partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery) |

Seven of the eight say that one thing does not establish, extinguish or
confer another. I-08 is different in form: it forbids an act, so some
operation, and someone answerable for it, has to refrain. It is given its
practicable form [below](#protection-against-silent-overwrite).

An invariant is not a complete contract. It says what may not be
inferred; it does not say who must do what. Where a promise is intended,
it is stated as a guarantee. The eight are not entries in the register
INV-01 to INV-13 of the [logical architecture](../invariants.md), which
has its own numbering.

## The four guarantees

**Decided** as direction: the intent of each guarantee is preserved, and
its enabling conditions, responsible party, applicability and limits are
established
([disposition, 3.2](../../context/architect-disposition-2026-12-11-hidden-treasure.md)).
They are architectural directions, not final contract specifications.

The wording of conditions and limits below is **Candidate**. So is each
responsible party, named as a responsibility and not as a component.
Each guarantee is written the same way because the same five things were
asked of these four. It is not a form to be filled in for every promise
in the architecture.

### History integrity

*Desired property.* Where an arrangement keeps a record of work, a missing
or inconsistent entry can be detected against the evidence that was
expected and an integrity witness. Whether the record also prevails about
the facts it holds is a Candidate reading of "authoritative", and open.

*What it needs.* Two things outside the record itself. **Expected
evidence**: governance and the arrangement establish what is expected to
be recorded for this work. Light work may legitimately record little.
**An integrity witness**: something independent of the record against
which it can be compared, such as the contribution it describes, a
second copy, a count or chained digest, or the version history of the
place where the record is kept.

*Who provides it.* Whoever sets the applicable expectations says what
must be kept. Whoever performs or coordinates the work sees that the
expected evidence reaches the record. Whoever keeps the record preserves
what it accepted and checks it against the witnesses it holds. Whoever
relies on the record for a claim about the present compares it with the
witness that claim needs, usually the result itself, at the time of
relying: that is the minimum, and the only check owed when nothing else
was arranged. Which witnesses an
arrangement offers is left to solution design; what a history is
authoritative for is an
[open matter](../../plans/open-decisions.md#what-operational-history-is-authoritative-for).

*Applicability and limits.* No claim is made that a history can
universally detect its own truncation. Completeness is claimed only up to the
expected evidence. The absence of a record establishes nothing. Nothing
is promised if the record and every witness are lost together.

*Fulfilment and failure.* Fulfilled when an expected record is present
and agrees with its witnesses, or its absence or disagreement is reported
in terms someone can act on. It fails when a shortened or altered record
is accepted as whole. Work for which nothing was expected to be recorded
is outside the guarantee, not a failure of it.

Related: I-06; D-07 and D-13; journey UJ-17;
[five things about history](./decisions-and-operational-history.md#five-things-about-history).

### Continued availability

*Desired property.* A dependency that has been established, on a
contribution, a result, a decision or a capability, stays satisfied until
it is discharged, transferred, substituted or otherwise legitimately
resolved.

*What it needs.* The dependency must have been established. **Decided**
([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.4): an established dependency has an identifiable dependent
party or undertaking, an identifiable provider or responsible party, an
intelligible description of what must remain available, and conditions
under which it is satisfied, transferred, substituted or discharged. It
is stated where the party retiring a resource can consult it. A need that
was never established is not protected: the party retiring a resource
cannot honour a need it has no means of seeing. No universal dependency
registry, mandatory declaration ceremony or indefinite retention is
required; what is kept is proportionate to the guarantee given.

*Who provides it.* The provider or responsible party named when the
dependency was established. Responsibility for pursuing an Undertaking
does not by itself make its accountable party responsible for everything
the Undertaking depends on (**Decided**, the same section). **Candidate:**
whoever has custody of what is depended on acts on it at the moment the
thing would be retired or deleted; the dependent states and withdraws the
need; operational coordination keeps track of the dependencies of an
Undertaking. Who the provider is in a given arrangement is
[left to solution design](../../plans/open-decisions.md#who-keeps-an-established-dependency-available).

*Applicability and limits.* It does not mean keeping everything for ever,
or preserving the environment in which a contribution was produced. The
need is what is preserved; a copy, a transfer or an equivalent may meet
it. Whether a substitute is adequate is judged by whoever relies on it,
or by whoever may decide for them.

*Fulfilment, discharge and failure.* Discharged when the need ends, is
met by a substitute or a transfer, or is released by whoever relies on
it. A retirement or deletion that would extinguish an established
dependency does not go ahead as it stands: it is refused with its reason,
or the dependency is first transferred, substituted, discharged or
otherwise legitimately resolved. The guarantee fails when an established
dependency is extinguished without having been resolved; telling the
dependent afterwards does not by itself resolve it. A retirement is
reported, so that a dependent can find out that what it relied on is
gone and whether it is gone for good, and so that one whose need was
never established can at least learn of it.

Related: I-04 and I-05; D-02, D-06 and D-10; journeys UJ-07 and UJ-09;
[custody and continued availability](./placement-and-lifetimes.md#custody-and-continued-availability).

### Applicable expectations

*Desired property.* A participant can establish which expectations apply
to a piece of work in its context, and how strongly: as guidance or as
obligation.

*What it needs.* The contexts that bear on the work are identifiable.
Each expectation carries its source and its force. There are stated
semantics for selecting expectations from those contexts, for combining
them, and for precedence between them.

*Who provides it.* Whoever offers and maintains ways of working answers
for their content; whoever adopted an expectation in a context answers
for its force there; the responsibility that resolves what applies gives
the answer; the participant that asked is responsible for acting on it.
How expectations from several contexts combine, and the precedence rule,
are an
[open decision](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine).

*Applicability and limits.* The guarantee holds as far as the selection,
combination and precedence semantics have been stated; they are not yet
stated in full. Where two expectations conflict and no stated precedence
resolves it, the answer is "not established", which is a legitimate
answer. The conflict is surfaced to someone entitled to judge. It is not
resolved silently by the actor it binds. Establishing what applies is not
establishing that it was complied with.

*Fulfilment and failure.* Fulfilled when the participant receives the
applicable expectations with their sources, or a named unresolved
conflict. It fails when an actor proceeds on an expectation it chose for
itself among conflicting ones, or when an expectation that was in force
could not have been found by the participant it binds.

Related: I-07; D-03 and D-11; journey UJ-12;
[establishing what applies](./contextual-governance.md#establishing-what-applies).

### Protection against silent overwrite

*Desired property.* Within supported operations, an operation does not
silently duplicate, overwrite or reverse work that was produced
independently of it: on incorporation, on retry or during recovery.

*What it needs.* A destination that can detect prior effect or concurrent
change, and an operation that looks before it writes.

*Who provides it.* Whoever performs the operation on the destination. On
detection the operation refuses, reconciles or offers a recovery, and its
outcome tells accomplished effects from outstanding obligations. Partial
success is not reported as success. Where reconciliation needs judgement,
the conflict goes to whoever may decide. A reconciliation that replaces
independent work reports what it replaced to whoever holds that work's
disposition, so that a record of acceptance is not left standing for
something no longer present. What a presumed-ended attempt
may still do is an
[open matter](../../plans/open-decisions.md#refusal-lapse-and-concurrent-attempts).

*Applicability and limits.* The protection is stated per arrangement.
Where a destination cannot detect prior effect or concurrent change, the
protection is not available there, and the arrangement says so. Changes
made outside supported operations, directly on the storage, are not
covered. An overwrite that someone entitled to decide has chosen, and
that is reported, is not silent; the guarantee concerns the silence, not
the replacement.

*Fulfilment and failure.* Fulfilled when independent work is left intact,
or the operation stops and says what it found. It fails when independent
work is lost, duplicated or reversed without notice.

Related: I-08; D-08, D-09 and D-16; journeys UJ-04, UJ-08 and UJ-17;
[partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery).

## Existing supported guarantees

This section concerns existing software products.

**Decided.** Existing supported guarantees are not silently weakened.
The upgrade, integrity and recovery guarantees that a product supports
today stay binding until an explicit authorised decision changes them. A
material change to an obligation, to the conditions under which it is
supported or to an accepted risk needs explicit architectural
consideration.

The four guarantees above restate intent in a form that can be kept. They
withdraw nothing. Where a product already promises more than the
practicable wording, for example a full rollback when an incorporation is
refused, that promise stands. Where a product falls short of something it
already promises, that is a defect for its maintainers to assess, not a
reason to restate the promise downward.

**Decided** ([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 4). Existing implementation behaviour is not ratified
indiscriminately: the objective is "to preserve meaningful guarantees, not
to sanctify the current implementation". Five things are distinguished:
intended and applicable guarantees; observed implementation behaviour;
existing assurance evidence and its limitations; incidental implementation
constraints; and candidate guarantees and unresolved architectural
expectations. Partial success and outstanding obligations should remain
intelligible and discoverable without depending exclusively on the
continued availability of the actor that performed the work.

Which guarantees are supported today is not recorded in this reference.
Establishing them, and concrete specifications of the four guarantees for
representative arrangements, is work for solution design; see the
[worklist](../../plans/open-decisions.md#which-existing-guarantees-are-supported).
The evidence gathered so far is in the capability assessment named below.

## Sources

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: section 3.2, recorded in
  [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md).
- [Operation Clear Deck commission](../../context/architect-direction-2026-12-11-clear-deck.md),
  section 7: the five things distinguished for a guarantee.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
  11 December 2026: D-01 to D-27 and I-01 to I-08 in full, with the
  journeys and their criteria. Its standing: agreed design direction and
  candidate criteria.
- [Reconciliation direction](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  and
  [first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
  of 11 December 2026: the kinds of statement; existing supported
  guarantees.
- Evidence and feasibility arguments, and how this page was reconciled:
  [Operation Clear Deck](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md)
  and the
  [Hidden Treasure capability assessment](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/hidden-treasure/capability-assessment.md).
