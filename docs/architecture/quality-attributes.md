---
title: Quality attributes
description: Candidate register of the quality attributes that determine Spec Kitty's architectural fitness, awaiting architectural review.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Architecture
kind: Reference
tags: [quality-attributes, register, proposal]
related:
  - architecture/invariants
  - architecture/acceptance-scenarios
  - ref: architecture/assurance
    note: How the registers are meant to connect, and the Airlock Problem behind QA-11.
  - ref: context/principles
    note: The six operator-experience principles that refine QA-11 to QA-13.
  - adr/0001-architectural-authority-and-knowledge-lifecycle
sidebar:
  order: 6
---

# Quality attributes

A quality attribute is a property by which the architecture's fitness is
judged, such as modularity or recoverability. This page registers thirteen
candidates, QA-01 to QA-13.

*View: logical architecture.*

Priorities, stakeholders and measurable criteria are not set. The thirteen
names are the
[inception brief](../context/inception-brief.md#quality-attributes-for-initial-consideration)'s
and the [dossier](../context/inception-dossier.md#07-quality-attributes-and-assurance-philosophy)'s;
the one-line meanings are this page's proposals unless a source is cited. The
dossier names modularity, orthogonality, independent evolvability,
interoperability and integrity as *initial candidate priorities*; that
ordering is a candidate too.

Identifiers are stable and never reused. An entry links to the invariants and
scenarios that would exercise it, where it has them. The trace is incomplete:
QA-10, QA-12 and QA-13 have no invariant, and QA-13 has no scenario. These and
other gaps in the trace are kept as
[elaboration inputs](../plans/elaboration-inputs.md#5-architectural-assurance),
not filled in here. A scenario's measurable criterion is set when the scenario
is accepted ([acceptance scenarios](./acceptance-scenarios.md#refinement)).

## Register

### QA-01 Modularity

Each responsibility can be understood, changed and replaced within its boundary.
*Invariants:* [INV-01](./invariants.md#inv-01-the-engine-holds-no-domain-knowledge), [INV-11](./invariants.md#inv-11-components-own-their-contracts). *Scenarios:* AS-01, AS-06.

### QA-02 Orthogonality

One concern, one owner: a rule or decision is held in one place, and changing
one concern does not force changes in another.
*Invariants:* [INV-02](./invariants.md#inv-02-charter-determines-what-applies), [INV-07](./invariants.md#inv-07-four-separate-questions-about-execution). *Scenarios:* AS-02, AS-06.

### QA-03 Independent evolvability

Components evolve, release and are operated independently within their
contracts. Wayfinder is never needed to build or run them.
*Invariants:* [INV-10](./invariants.md#inv-10-wayfinder-is-design-time-only), [INV-11](./invariants.md#inv-11-components-own-their-contracts). *Scenarios:* AS-09.

### QA-04 Interoperability

Responsibilities and their providers, harnesses and surfaces interact through
explicit contracts. How contracts are versioned is open
([D-08](../plans/open-decisions.md#d-08-transition-request-and-outcome-contract)).
*Invariants:* [INV-06](./invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly). *Scenarios:* AS-05, AS-08.

### QA-05 Integrity

Work and Mission records are never silently lost, corrupted or contradicted.
Progression reflects the evidence it was decided on.
*Invariants:* [INV-03](./invariants.md#inv-03-progression-is-authoritative-in-the-event-model), [INV-09](./invariants.md#inv-09-outcomes-are-evidence-not-authority). *Scenarios:* AS-04.

### QA-06 Recoverability

After an interruption, pending progression is recovered from authoritative
events. What recovery must guarantee about duplicate delivery is open
([D-08](../plans/open-decisions.md#d-08-transition-request-and-outcome-contract)).
*Invariants:* [INV-03](./invariants.md#inv-03-progression-is-authoritative-in-the-event-model). *Scenarios:* AS-04.

### QA-07 Observability

Context, intent, progress, decisions and their evidence can be seen and traced to
origin and attribution. The dossier (section 06) also names *joyful
observability* as an exploratory quality: watching capable collaborators work
together may itself be valuable.
*Invariants:* [INV-04](./invariants.md#inv-04-presentation-holds-no-authoritative-state). *Scenarios:* AS-05.

### QA-08 Composability

Missions compose recursively through one mechanism, without special entities per
organisational level.
*Invariants:* [INV-08](./invariants.md#inv-08-recursion-uses-the-same-semantics-at-every-level). *Scenarios:* AS-03.

### QA-09 Adaptability

New domains, lifecycles, storage arrangements, harnesses and surfaces are added
by configuration or by a new provider, not by changing coordination semantics.
*Invariants:* [INV-01](./invariants.md#inv-01-the-engine-holds-no-domain-knowledge), [INV-02](./invariants.md#inv-02-charter-determines-what-applies), [INV-05](./invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement). *Scenarios:* AS-01, AS-02, AS-06.

### QA-10 Testability

Each guarantee can be verified at the boundary of the responsibility that owns
it, without depending on another component's internal structure. Verification
may include behavioural scenarios, structural fitness checks, isolated
installation, recovery experiments and fault injection.
*Scenarios:* all, through their verification evidence. The scenario table does
not repeat QA-10 on each row.
A candidate pairing of each kind of verification with the kind of claim it
suits is on
[architectural assurance](./assurance.md#a-kind-of-verification-for-each-kind-of-claim).

### QA-11 Usability

The complexity an operator sees reflects the work, not the implementation
(README and dossier, "Operator experience matters"). **Deliberate friction is
preserved** where judgement, safety or governance requires a stop; fewer
interactions is not a goal in itself
([inception brief](../context/inception-brief.md#quality-attributes-for-initial-consideration)).

"The operator should not need to understand worktrees, event persistence, internal lifecycle transitions, or service deployment merely to commission straightforward work."
Retained as intended direction by the Architect's
[answer Q-12](../plans/open-decisions.md#questions-for-the-operator) of
2026-11-29. It was
first recorded in the steer cited under
[evidence and open points](#evidence-and-open-points).
*Refined by:* [progressive disclosure](../context/principles.md#progressive-disclosure),
[interaction economy](../context/principles.md#interaction-economy),
[expressive coherence](../context/principles.md#expressive-coherence),
[deliberate friction](../context/principles.md#deliberate-friction),
[interaction continuity](../context/principles.md#interaction-continuity).
*Invariants:* [INV-12](./invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step). *Scenarios:* AS-07.

A candidate addition from the collection prepared by the Architect's advisers
and handed over on 2026-12-01: a stop is only useful if the choice it presents
is intelligible. The concern, which the Architect named the Airlock Problem,
is on [architectural assurance](./assurance.md#the-airlock-problem).

### QA-12 Adoptability

A new user, team or domain can start with little set-up and grow into the
system's capability. Distinct from raw execution capability (dossier,
section 06).

A simple Mission should feel simple; a complex organisational programme should
remain expressible without fundamentally different coordination mechanics. Retained
as intended direction by the Architect's
[answer Q-12](../plans/open-decisions.md#questions-for-the-operator) of
2026-11-29. It was
first recorded in the steer cited under
[evidence and open points](#evidence-and-open-points).
*Refined by:* [progressive disclosure](../context/principles.md#progressive-disclosure),
[expressive coherence](../context/principles.md#expressive-coherence).
*Scenarios:* AS-01, AS-07.

### QA-13 Enjoyability

Working with the system is pleasant in its own right. An independent quality,
not a by-product of usability. Voluntary human mediation can be enjoyable
without becoming an operational dependency.
*Refined by:* [enjoyability](../context/principles.md#enjoyability).
*Scenarios:* none yet; how to assess it is open.

## Tensions to review

- **Usability against deliberate friction.** Interaction economy must not remove
  a stop that governance or safety needs (QA-11, INV-12). The reverse failure
  is a candidate concern: stops so frequent or so opaque that approval becomes
  ceremonial ([the Airlock Problem](./assurance.md#the-airlock-problem)).
- **Integrity against adaptability.** Configurable storage (QA-09) must not
  weaken the guarantees of the reference provider (QA-05).
- **Independent evolvability against interoperability.** Independent releases
  (QA-03) depend on how contracts evolve (QA-04); contract versioning is open
  ([D-08](../plans/open-decisions.md#d-08-transition-request-and-outcome-contract)).

## Evidence and open points

- The six operator-experience principles refine QA-11 to QA-13 as shown above.
  They are stated on [principles](../context/principles.md#operator-experience).
  The Architect retained them as intended direction in the
  [rulings of 2026-11-29](../context/architect-rulings-2026-11-29.md)
  (section 1); they await explicit ratification
  ([founding source records](../context/founding-sources.md#the-operator-experience-principles)).
- **Evidence, not a founding source.** The six principles, and the two
  sentences under QA-11 and QA-12 that answer Q-12 retains as intended direction,
  were first recorded
  in section 9 of a steer filed with the architecture-recovery investigation:
  `docs/reports/architecture-recovery-assessment/2026-11-28/direction/steer-2026-11-29.md`
  in `spec-kitty/spec-kitty` at commit
  [`b77416b`](https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/direction/steer-2026-11-29.md#9-operator-experience-and-system-feel).
  Appearing there gives a statement no authority.
- Who ratifies an entry is part of
  [D-04](../plans/open-decisions.md#d-04-ratification-of-expectations).
