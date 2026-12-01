---
title: Acceptance scenarios
description: The ten candidate acceptance scenarios, AS-01 to AS-10, by which anyone could observe that the architecture holds, with their sources and notes.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Architecture
kind: Reference
tags: [acceptance, scenarios, register, proposal]
related:
  - architecture/quality-attributes
  - architecture/invariants
  - architecture/observed-implementation
  - ref: architecture/assurance
    note: The Airlock Problem, which AS-10 illustrates.
sidebar:
  order: 8
---

# Acceptance scenarios

An acceptance scenario describes behaviour by which anyone could observe
that the architecture holds. This page registers ten candidate scenarios,
AS-01 to AS-10.

*View: logical architecture.*

The scenarios are inputs for review. They are not Product Promises, and they
do not claim that any existing implementation conforms. Obstacles that the
architecture-recovery investigation observed are recorded outside Wayfinder;
[historical implementation evidence](./observed-implementation.md#obstacles-by-scenario)
points to them.

Where the scenarios come from:

| Scenarios | Source |
|---|---|
| AS-01 to AS-08 | The eight [candidate scenarios of the inception brief](../context/inception-brief.md#candidate-acceptance-scenarios). The [inception dossier](../context/inception-dossier.md#08-candidate-acceptance-scenarios) lists the same eight first. |
| AS-09 | The dossier's ninth scenario. |
| AS-10 | The collection prepared by the Architect's advisers and handed over on 2026-12-01. It is not from the founding sources. |

The dossier also has a tenth scenario, on a qualified release that preserves
work and Mission integrity. It is not registered here: the operator kept it
out on 2026-11-29
([Q-06](../plans/open-decisions.md#questions-for-the-operator)). AS-10 is a
different scenario and does not take its place.

The "Responsibilities" and "Exercises" columns were drawn up scenario by
scenario. They are not yet reconciled with the "Upheld by" and "Serves" clauses
of the [invariants](./invariants.md): some scenarios name a quality attribute
that none of their invariants serves, and some name fewer responsibilities than
their invariants do. Reconciling them needs design choices, so the differences
are kept as
[elaboration inputs](../plans/elaboration-inputs.md#5-architectural-assurance).
QA-10 testability applies to every scenario through its verification evidence
and is not repeated in the table.

| Id | Scenario | Responsibilities | Exercises |
|---|---|---|---|
| AS-01 | A non-software Mission type is added by configuration, without modifying the engine. | Charter, Mission Engine | INV-01, INV-02; QA-01, QA-09, QA-12 |
| AS-02 | A Mission lifecycle changes without altering engine semantics. | Charter, Mission Engine | INV-01, INV-02; QA-02, QA-09 |
| AS-03 | A work package delegates its fulfilment recursively to a child Mission. | Mission Engine, Events | INV-08, INV-09; QA-08 |
| AS-04 | Pending progression is recovered from authoritative events after an interruption. | Events, Mission Engine | INV-03; QA-05, QA-06 |
| AS-05 | A different presentation surface is introduced without a new authoritative state model. | Presentation, Events | INV-04; QA-04, QA-07 |
| AS-06 | The workspace storage arrangement changes without changing coordination semantics. | Workspace Infrastructure, Mission Engine | INV-05; QA-01, QA-02, QA-09 |
| AS-07 | A straightforward Mission runs on the reference Git provider without the operator manipulating Git directly. | Workspace Infrastructure, Presentation | INV-05; QA-11, QA-12 |
| AS-08 | Unsupported or unauthorised execution semantics are refused explicitly instead of silently degraded. | Harness Adaptation, Execution Providers, Mission Engine | INV-06, INV-07; QA-04 |
| AS-09 | Components remain independently buildable and operable without Wayfinder being available. | Every component | INV-10, INV-11; QA-03 |
| AS-10 | *Candidate, 2026-12-01.* An operator can ask for an explanation of a consequential decision and deliberate without authorising it; a tentative or accidental response does not authorise a broader action. | Not yet drawn up | Not drawn up |

## Scenario notes

**AS-01.** The test is that the new type works with an unchanged engine. A
writing, research or cooking Mission is a fair candidate. Fulfilment, not mere
terminality, is what the scenario checks.

**AS-03.** How the child's outcome becomes evidence for the parent, cycle
prevention and the exact fulfilment semantics are open
([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)).

**AS-04.** A pending execution remains distinguishable from lifecycle state.
Whether "recovered" also means no duplicated and no lost transition is a
candidate refinement; duplicate delivery and recovery are open contract
questions ([D-08](../plans/open-decisions.md#d-08-transition-request-and-outcome-contract)).

**AS-07.** The scenario itself is the brief's and the dossier's. It is read
with this sentence, the same one quoted under
[QA-11](./quality-attributes.md#qa-11-usability): "The operator should not need to understand worktrees, event persistence, internal lifecycle transitions, or service deployment merely to commission straightforward work."
The sentence is retained as intended direction by the Architect's
[answer Q-12](../plans/open-decisions.md#questions-for-the-operator) of
2026-11-29. It was first recorded in the steer cited on
[quality attributes](./quality-attributes.md#evidence-and-open-points). Deliberate stops that governance requires
still apply (QA-11).

**AS-08.** A capability a contract can express but no provider supports is
refused, not approximated.

**AS-10.** The advisers' collection gives this illustration: an operator on a phone receives a
consequential decision request with unfamiliar issue references and incomplete
trade-offs. They can request an explanation and deliberate without authorising
execution. A tentative or accidental response cannot silently authorise a
broader destructive action. Routine delegated work need not interrupt the
operator. Exact mechanisms and verification criteria remain to be designed.
The collection calls this "a design concern and illustrative scenario, not an
implementation prescription". Background:
[the Airlock Problem](./assurance.md#the-airlock-problem).

## Refinement

When the Architect accepts a scenario, it is refined with:

1. **Stimulus**: what happens.
2. **Context**: the configuration and state it happens in.
3. **Expected response**: what must be true afterwards.
4. **Measurable criterion**: how pass or fail is decided.
5. **Responsible boundaries**: which responsibilities owe the response.
6. **Verification evidence**: what each responsible component provides, at
   which revision.

A refinement does not prescribe a mechanism unless the guarantee genuinely
requires one. It distinguishes fulfilment from mere terminality, and explicit
human authority from mandatory manual approval at every transition
([dossier, section 08](../context/inception-dossier.md#08-candidate-acceptance-scenarios)).
