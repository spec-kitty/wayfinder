---
title: Collaborative execution
description: The domain of who performs the work and what happened - participants, attempts, assignments, execution requests and outcomes.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, collaborative-execution, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Retained from the proposal of 2026-11-29 and read against the direction of 11 December. The line with operational coordination at assignment is the point to test.
  - profile: software-engineer
    guidance_text: Doing the work and reporting it is kept apart from deciding that the work may move on.
  - profile: kitty-maintainer
    guidance_text: Harnesses and providers serve this concern. They are mechanisms, and the page allocates nothing to them.
related:
  - architecture/domain
  - architecture/domain/operational-coordination
  - architecture/domain/collaboration-catalogue
  - architecture/coordination-semantics
  - context/glossary
  - context/architect-direction-2026-12-07-operation-cartography
  - architecture/domain/work-packages-and-execution
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: Section 2, Work Packages and attempts.
sidebar:
  order: 6
---

# Collaborative execution

Collaborative execution is the concern of the work actually being done: who
performs it, together with whom, and what happened.

*View: domain decomposition.*

Standing: **Retained** from the
[proposal of 2026-11-29](../../context/strategic-domain-proposal.md), where it
is a candidate subdomain classified Core. The handover says to "retain and
reconcile" it and adds its candidate exchanges. The distinctions between
intended work and its attempts, and between responsibility, allocation,
participation and performance, are **Direction, 11 December 2026**
([reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#work-packages-and-attempts),
section 2), set out on
[Work Packages and execution](./work-packages-and-execution.md).

## Purpose and scope

Coordinated work is carried out by someone: a person, a team, an agent, a
machine. They take on a piece of work, do it within what they are able and
allowed to do, often with others, and say what came of it. Each occurrence of
doing the work is an Execution Attempt. The work itself, the Work Package,
outlasts any one attempt: an attempt may be interrupted, retried or
continued by someone else, and the work is still the same work. The proposal's
question for this subdomain is "Who performs the work, and what happened?"
Its concern is "Assignment, collaboration, outcomes".

## Boundaries

| | |
|---|---|
| **Included** | Participants; taking on work, whether allocated, offered or jointly held; execution attempts and what each produced; carrying the work out, alone or together; reporting outcomes with origin and attribution; contributions and observations made along the way. |
| **Excluded** | Deciding whether the undertaking may progress ([operational coordination](./operational-coordination.md)): "Executors perform the work and report outcomes. They do not advance lifecycle state themselves." Deciding what applies ([Charter domain](./charter-domain.md)). Holding or allocating authority ([organisational domain](./organisational-domain.md)). Keeping artefacts ([work context](./work-context.md)). |
| **Neighbours** | Operational coordination (requests in, outcomes out); the Charter domain (applicable guidance); work context (what the work needs and produces); operational awareness (observations). |

Unresolved boundaries:

- **Assignment.** The handover lists "Coordination of assignments" under
  operational coordination and "Assignments" as incoming here. The proposal's
  two tables place assignment here. Where coordinating stops and taking on
  begins is not drawn ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits);
  [UK-56](./untangled-kitty-reconciliation.md#uk-56-the-boundary-between-coordination-and-execution)).
- **Execution Attempt.** Performing an attempt is this domain's; knowing that
  several attempts served one Work Package is coordination's. Where the
  concept sits is open ([UK-30](./untangled-kitty-reconciliation.md#uk-30-where-execution-attempt-sits)).
- **People.** Whether a human who performs work is an Execution Provider, or
  whether that abstraction is only the mechanism through which participation
  is coordinated, is open
  ([D-15](../../plans/open-decisions.md#d-15-human-participants-and-execution-providers)).
- **Contribution.** The handover lists "contributions" as outgoing.
  "Contribution" is an exploratory term, not ratified.

## Ubiquitous language

Meanings are in the [glossary](../../context/glossary.md) only.

| Concept | Standing | In the glossary |
|---|---|---|
| Execution request, Outcome, Evidence | Founding sources | [Execution](../../context/glossary.md#execution) |
| Execution Attempt, Result | Architect's direction (2026-12-11) | [Execution](../../context/glossary.md#execution) |
| Execution provider, Harness, Harness adaptation | Founding sources; solution-space terms that serve this domain | [Execution](../../context/glossary.md#execution) |
| Contribution | Exploratory | [Exploratory](../../context/glossary.md#exploratory-not-ratified) |
| Participant, assignment | Named in the proposal | Named, not defined |
| Observation | Named in the proposal, under Operational awareness | Named, not defined |

## Roles

A role here is a part played in doing work. It is not a person, a profile, a
reader persona or a component.

| Role | Meaning | Standing |
|---|---|---|
| Participant | Whoever takes part in the work, human or agent. | Named in the proposal; not defined |
| Whoever performs | Carries out an attempt at a piece of work and reports what happened. | Founding sources, as "executor" |
| Whoever collaborates | Works with the performer without holding the work: a reviewer, an assistant. | Proposed here |

Holding the work, performing an attempt and taking part are different
things, and the one allocated the work need not be the one who performs it.
Work may also be held jointly, held by two parties on purpose as a control,
or offered and taken with no allocation at all; "Joint work, two-person
controls and offered work challenge a universal
single-responsible-individual assumption" (Direction, 11 December 2026).
Whether a group may hold a Work Package is open
([UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)).
Competency and assignment do not confer authority
([organisational domain](./organisational-domain.md), collaboration
guarantees); allocating work is operational coordination's.

## Responsibilities

What the domain must accomplish (semantic responsibility only):

- Do the work asked for, within capability and authorisation.
- Say what happened, attributably: who performed each attempt, apart from
  who was allocated the work and which profile was loaded. Principal and
  agent attribution are preserved
  ([coordination semantics](../coordination-semantics.md#a-generic-interpreter)).
- Leave the work intelligible when an attempt stops short, so that another
  attempt can continue it ("An interrupted execution attempt does not
  inherently terminate the intended work.").
- Refuse explicitly what cannot or may not be done, without silently weakening
  it ([INV-06](../invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly)).

Decisions it concerns: how to carry out the work, within what was delegated.
It does not decide that the work is accepted or that the undertaking moves on.

Relevant expectations:
[INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority), INV-06
and [INV-07](../invariants.md#inv-07-four-separate-questions-about-execution).
None is added.

## Incoming events and notifications

Identifiers refer to the [collaboration catalogue](./collaboration-catalogue.md).

| Exchange | Candidate origin | Why it matters here | Resulting obligation or decision |
|---|---|---|---|
| X-08 Assignment | Operational coordination | A participant is given responsibility for a piece of work. | Take it on, or decline explicitly. |
| X-09 Execution request | Operational coordination | A piece of work is asked for. | Perform it and report, or refuse explicitly. |
| X-16 Applicable guidance, X-18 Governance change | Charter domain | How the work ought to be done, and changes to it. | Informs judgement. Applicability is not compliance. |
| X-24 Contextual information, X-23 Resource availability | Work context | What the work needs. | None by itself. |
| X-12 Responsibility allocation, X-14 Delegation decision | Organisational domain | What the participant is responsible for, and may decide alone. | Bounds the participant's own decisions. |

## Outgoing events and notifications

| Exchange | Potential consumers | Meaning | Authority it represents |
|---|---|---|---|
| X-20 Execution outcome | Operational coordination; operational awareness | What happened, with origin and attribution. | None: "An outcome is evidence, not authority to advance state." |
| X-21 Contribution | Work context; operational coordination | An identifiable output. | None. |
| X-22 Observation | Operational awareness | Something noticed while working. | None. |
| X-33 Escalation request (catalogued as originating with any participant) | Organisational domain, then an authority holder | The participant needs a decision it may not make. | None: it asks. |

## Collaboration and decision boundaries

- **With operational coordination.** Requests come in and outcomes go back.
  The logical design needs no blocked waiting thread, and a failed
  verification is not an infrastructure failure
  ([coordination semantics](../coordination-semantics.md#a-generic-interpreter)).
- **With the Charter domain.** Guidance reaches participants directly or in a
  form adapted to their tools. What applies, how it is expressed and who
  executes are three separate questions
  ([logical architecture](../logical-architecture.md#separations-the-boundaries-protect)).
- **With the organisational domain.** A participant acts within what was
  delegated to it. Working independently is not holding authority.

## Examples and scenarios

- **Workplace safety.** A trainer runs the session for the night shift, with a
  machine operator demonstrating the lockout. The trainer reports who attended
  and notes that two operators struggled with the new guard. The report is
  evidence; the trainer does not declare the programme complete.
- **Writing.** An author drafts a chapter, an agent checks references, an
  editor reads. Each reports what it did.
- **An interrupted inspection.** An inspector is called away after two floors
  of a five-floor fire inspection. A second inspector completes it, relying on
  the first floor's notes. One Work Package, two attempts
  ([coordination scenarios, N6](./coordination-scenarios.md#n6-interrupted-execution-followed-by-reassignment)).
- **Software.** An agent in a coding harness implements a change and reports
  the test results.

## Open questions

- The line at assignment ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)).
- Human participants and Execution Providers
  ([D-15](../../plans/open-decisions.md#d-15-human-participants-and-execution-providers)).
- Where Execution Attempt sits ([UK-30](./untangled-kitty-reconciliation.md#uk-30-where-execution-attempt-sits)),
  jointly held and offered work ([UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)),
  and refusal ([UK-66](./untangled-kitty-reconciliation.md#uk-66-refusal-and-work-silently-dropped)).
- Whether "contribution" should become more than an exploratory term. Not
  raised as a new question: it is already with
  [session 7](../../plans/design-sessions.md#session-7-context-boundaries).

## Traceability

- [Proposal of 2026-11-29](../../context/strategic-domain-proposal.md), sections 2 and 3.
- [Handover](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 5 and 8.
- [Coordination semantics](../coordination-semantics.md#event-mediated-execution).
- [Reconciliation](./reconciliation.md).
- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md), section 2: Work Packages and attempts. Before the second pass of 11 December this page carried only a dated note pointing to it.
