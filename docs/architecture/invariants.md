---
title: Guarantees and invariants
description: The invariants INV-01 to INV-13 as they bind the logical architecture, each marked Decided or Candidate, with the four practicable guarantees that qualify them.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Reference
tags: [invariants, guarantees, register]
related:
  - architecture/quality-attributes
  - architecture/acceptance-scenarios
  - architecture/logical-architecture
  - ref: architecture/domain/guarantees
    note: The one home of the four guarantees, the semantic invariants I-01 to I-08 and the design qualities.
  - ref: architecture/candidate-realisations
    note: The event-derived form of INV-03 and the other mechanism-bound wordings, as a candidate.
  - ref: architecture/assurance
    note: How a guarantee is traced to evidence, and authorisation integrity.
  - adr/0005-problem-space-direction-and-authority-over-meanings
sidebar:
  order: 7
---

# Guarantees and invariants

*View: logical architecture.*

An architectural invariant is a property that must hold whatever the
implementation. This page holds the thirteen invariants INV-01 to INV-13 as
they bind the logical architecture, and says how the four practicable
guarantees qualify them.

Three kinds of statement are kept apart.

- A **semantic invariant** forbids an inference: one fact does not establish
  another. It is kept by not inferring. Nobody has to act for it to hold.
- A **guarantee** is something intended to hold that someone has to provide.
  It has conditions, a responsible party, an applicability and limits. A
  guarantee never claims knowledge that the party providing it cannot have.
- An **existing supported guarantee** is something a product already
  promises. It stays in force until an explicit decision changes it. Nothing
  on this page withdraws or weakens one.

The kinds are defined in full on
[qualities, invariants and guarantees](./domain/guarantees.md#kinds-of-statement).

## How to read an entry

Each entry keeps its identifier; identifiers are never reused
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
Each carries one mark:

- **Decided**: an Architect decision or approved direction, with its source.
  The sources are linked once, under [Sources](#sources).
- **Candidate**: proposed from the founding sources and not decided.

An entry that restates an earlier wording says in one line what it restates.
*Upheld by* names the logical responsibilities of the
[logical architecture](./logical-architecture.md) that would carry the
invariant. It allocates nothing to a repository, package or service; that is
solution design. *Serves* names [quality attributes](./quality-attributes.md).

An invariant says what must hold, not how. None is derived from existing
tests or code; guarantees inferred from an implementation are
[evidence](./observed-implementation.md), not entries here.

## The invariants

### INV-01 Coordination holds no application-domain knowledge

**Decided** (the Architect's answer of 29 November 2026 that other domains
*must* be expressible; disposition, Decision 1). Restates "The engine holds
no domain knowledge", which assumed an engine.

The shared work semantics, and whatever coordinates work, contain no
knowledge of the application domain of the work: no names of kinds of work,
phases, lifecycle states or organisational levels. Such names belong to
whoever defines an arrangement or a Mission Type, and to presentation.
*Upheld by:* coordinating work. *Serves:* QA-01, QA-09.

### INV-02 Charter determines what applies

**Decided** in two respects (disposition, Decision 1 and section 3.2): what
applies is resolved from context, and a Mission Type is not a prerequisite.
The rest is **Candidate**, as the founding sources state it. Restates the
earlier wording, which made every lifecycle definition a supply from
Charter to a Mission.

The expectations that apply to a piece of work are established by resolving
contextual governance. Charter determines which ways of working apply to
work in its context. Neither whoever coordinates the work nor whoever
performs it defines them for itself.

Where a Mission Type is used, the lifecycle definitions, transition
requirements, guards and assets that apply come from that Mission Type,
which Charter holds and offers. Work undertaken without a Mission Type is
legitimate, and still has applicable expectations.

This does not place every source of governance in Charter: who holds
authority is the organisation's to establish. How expectations from several
contexts combine is
[open](../plans/open-decisions.md#how-expectations-from-several-contexts-combine).
*Upheld by:* establishing what applies; coordinating work. *Serves:*
QA-02, QA-09. *Guarantee:*
[applicable expectations](./domain/guarantees.md#applicable-expectations).

### INV-03 Derived representations do not compete with authoritative information

**Decided** (disposition, Decision 2 and section 3.4; ADR-0005). Restates
"Progression is authoritative in the event model". As a universal claim,
that progression is authoritative in, and wholly derivable from, an event
record, the earlier wording is superseded by ADR-0005.

For each kind of operational information an arrangement keeps, it can be
told which representation is authoritative. Views, projections, readouts,
status documents and copies held by consumers are derived. They may be kept
where useful. They never become competing authorities. A current-state
representation claims nothing about continuing validity or availability
that its sources do not support.

Which representation is authoritative, whether an event record, a
current-state record or another, is a matter of realisation. Progression
derived from an authoritative event record is a **Candidate** realisation,
described on [candidate realisations](./candidate-realisations.md). In what
sense a record is authoritative is
[open](../plans/open-decisions.md#what-operational-history-is-authoritative-for).
*Upheld by:* operational record and awareness; presentation and
interaction. *Serves:* QA-05, QA-07. *Guarantee:*
[history integrity](./domain/guarantees.md#history-integrity).

### INV-04 Presentation holds no authoritative state

**Decided** as an instance of INV-03; the rest **Candidate**.

A presentation surface reads state from derived views and submits intent to
whoever is entitled to decide. It creates no competing domain model or
authoritative state store. Different surfaces share operations and
authority and do not implement competing control logic. *Upheld by:*
presentation and interaction. *Serves:* QA-07.

### INV-05 Coordination semantics do not depend on the storage arrangement

**Decided** (disposition, Decision 4; the Architect's confirmation of
29 November 2026 that Git is a tactical choice).

The shared work semantics do not change with the storage arrangement, the
physical placement of records and contributions, or the execution topology.
A guarantee that is available only through a particular arrangement is
stated for that arrangement. Git is the existing reference realisation. It
is not a domain requirement. *Upheld by:* custody of contributions and
results; coordinating work. *Serves:* QA-09.

### INV-06 Unsupported or unauthorised semantics are refused explicitly

**Candidate** (founding sources; compatible with the direction).

When a performer, a harness or a deployment cannot support what is asked,
or governance does not authorise it, the request is refused explicitly. It
is never silently weakened. A refusal is a legitimate outcome. It does not
imply that earlier effects are undone. *Upheld by:* adapting guidance to
the performer; performing work; coordinating work. *Serves:* QA-04.

### INV-07 Four separate questions about execution

**Candidate** (founding sources; compatible with the direction).

What a contract can express, what a performer supports, what a deployment
permits and what governance authorises are four questions with four
answers. None is inferred from another. *Upheld by:* establishing what
applies; adapting guidance to the performer; performing work. *Serves:*
QA-02. *Related:* I-07.

### INV-08 Delegated fulfilment uses the same work semantics at every level

**Decided**: no fixed hierarchy and no entity per organisational level
(confirmed 29 November 2026); a delegated outcome is evidence, not
fulfilment (direction of 1 December 2026). Restates "Recursion uses the
same semantics at every level", which was worded on child Missions and an
engine. Whether the delegated pursuit is itself an Undertaking is not
settled here; see the [worklist](../plans/open-decisions.md#left-to-solution-design).

A Work Package may delegate its fulfilment to a further pursuit, however
that pursuit is coordinated. The same work semantics apply at every level.
There is no special entity, nesting depth or taxonomy for an organisational
level. The outcome of the delegated pursuit is evidence for the delegating
Work Package. It does not by itself establish its fulfilment. *Upheld by:*
coordinating work. *Serves:* QA-08. *Related:* I-01.

### INV-09 Outcomes are evidence, not authority

**Decided** (confirmed 29 November 2026; disposition, section 3.3). The
earlier wording required the outcome to be "correlated to its request";
correlation belongs to the event-mediated candidate, and the invariant
needs only attribution.

The reported outcome of an Execution attempt, attributed to its origin, is
evidence for whoever is entitled to judge completion, acceptance or
progression. It does not by itself advance the standing of the work. An
actor label supplied by the caller does not establish who decided. *Upheld
by:* coordinating work; performing work. *Serves:* QA-05. *Related:* I-02.

### INV-10 Wayfinder is design-time only

**Candidate** (founding sources).

No component needs Wayfinder at build time or run time, or as a code
dependency. *Upheld by:* every component. *Serves:* QA-03.

### INV-11 Authority over a meaning follows domain responsibility

**Decided** (disposition, Decision 2; ADR-0005). Restates "Components own
their contracts": the rule that a component repository is the authority for
the meaning of what it carries is superseded by ADR-0005.

The meaning of a concept, and the guarantees intended for it, are
established where the domain responsibility lies, and are stated in
Wayfinder. A component is authoritative for the technical interface and
transport contracts it publishes, and for its internal design. Owning an
envelope, a schema or a delivery mechanism does not confer authority over
the meaning carried. Wayfinder holds no technical contract. The kinds are
set out under
[authority over meanings and contracts](./logical-architecture.md#authority-over-meanings-and-contracts).
*Upheld by:* every component; Wayfinder. *Serves:* QA-01, QA-03.

### INV-12 Human in Charge is authority, not a mandatory step

**Decided** as a principle (the founding principle; direction of
1 December 2026).

Humans retain authority over objectives, delegation, governance and
architectural decisions. Human participation in every operation is not
mandatory: explicit human authority is distinct from manual approval at
every step. This says where authority sits. It does not say that an
approval is informed, nor what it permits; that is
[authorisation integrity](./assurance.md#human-authority-and-authorisation-integrity),
below. *Upheld by:* establishing who may decide; coordinating work.
*Serves:* QA-11.

### INV-13 Distribution confers no authority

**Decided**
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md),
section 3).

Distributing an expectation to a component, merging a pull request, closing
an issue or applying a label does not make architectural knowledge
approved. Only the explicit approval act does. *Upheld by:* Wayfinder.

## Candidates without a number

- **Authorisation integrity** (**Candidate**; the Architect recommends
  keeping it apart from INV-12). An authorisation permits what was presented
  to the person and understood, and nothing wider. A tentative or accidental
  response authorises nothing. Its wording and number are not settled.
- **Invalidated attestations** (**Candidate**). Invalidating an attestation
  revokes its authority. It does not erase the record that it was made and
  later invalidated.

## The four practicable guarantees

**Decided** as direction (disposition, section 3.2); the wording of their
conditions and limits is **Candidate**. Each is stated in full once, on
[the four guarantees](./domain/guarantees.md#the-four-guarantees), with its
enabling conditions, responsible party, limits and what counts as
fulfilment, failure or discharge. Here is only what each adds to the
invariants above.

| Guarantee | In one line | Qualifies |
|---|---|---|
| [History integrity](./domain/guarantees.md#history-integrity) | Where a record of work is kept, it prevails about the facts it holds, and a missing or inconsistent entry can be detected against expected evidence and an integrity witness. No history is claimed to detect its own truncation. | INV-03: it says how far an authoritative record can be relied on. |
| [Continued availability](./domain/guarantees.md#continued-availability) | An established dependency stays satisfied until it is discharged, transferred, substituted or otherwise legitimately resolved. A need that was never established is not protected. | No numbered invariant states it. It bears on INV-05, since it is provided per arrangement, and on QA-06. |
| [Applicable expectations](./domain/guarantees.md#applicable-expectations) | A participant can establish which expectations apply to a piece of work, and how strongly. An unresolved conflict is surfaced for judgement, not settled silently by the actor it binds. | INV-02, and INV-07 for the question of what governance authorises. |
| [Protection against silent overwrite](./domain/guarantees.md#protection-against-silent-overwrite) | Within supported operations, nothing silently duplicates, overwrites or reverses independently produced work. Where a destination cannot detect prior effect, the arrangement says so. | INV-05 (limits are stated per arrangement) and INV-06 (refusal instead of a silent effect). |

Who provides each guarantee is not settled:
[custody](../plans/open-decisions.md#who-keeps-an-established-dependency-available)
and
[which existing guarantees are supported](../plans/open-decisions.md#which-existing-guarantees-are-supported)
are on the worklist.

## The semantic invariants I-01 to I-08

Eight distinctions from the acceptance material have their one home at
[semantic invariants I-01 to I-08](./domain/guarantees.md#semantic-invariants-i-01-to-i-08).
They are distinctions to preserve. None requires a separate entity, record,
state machine or approval step, and several of the facts they keep apart
may legitimately be established by one action.

The invariants above relate to them as marked: INV-07 to I-07, INV-08 to
I-01, INV-09 to I-02, and INV-03 to I-06 through its last sentence. I-08
differs in form. It forbids an act, so someone must refrain; the guarantee
of protection against silent overwrite says who, and under what conditions.

## Sources

- [Architectural disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decisions 1 to 4 and sections 3.2 to 3.4.
- [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md),
  which records those decisions and lists their effect on earlier wordings.
- [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md):
  INV-13 and stable identifiers.
- [Untangled Kitty acceptance material](../context/untangled-kitty-acceptance-material-2026-12-11.md):
  I-01 to I-08.
- [Founding sources](../context/founding-sources.md) and the
  [vision](../context/vision.md), which records the answer that other
  domains must be expressible.
- The Architect's directions of 1 December 2026 on
  [final wording](../context/architect-direction-2026-12-01-final-wording.md)
  (a delegated outcome is evidence) and on
  [principle, views and authorisation](../context/architect-direction-2026-12-01-principle-views-authorisation.md)
  (INV-12 and authorisation integrity).
- The wording of this page before 11 December 2026, including the
  confirmations of 29 November 2026 that it carried, is preserved as
  written in the
  [historical record](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/invariants.md).
