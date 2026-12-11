---
title: Operational coordination
description: The domain of committed undertakings - progression, decomposition, dependencies, assignments and fulfilment.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, operational-coordination, mission, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Commissioning as the entry boundary, and who assesses fulfilment, are the open points. The coordination semantics are unchanged.
  - profile: software-engineer
    guidance_text: This is the problem the Mission Engine addresses. The mechanics stay on the coordination semantics page.
  - profile: kitty-maintainer
    guidance_text: Read the exclusions. Coordinating work is kept apart from defining it, authorising it and doing it.
related:
  - architecture/domain
  - architecture/domain/strategic-coordination
  - architecture/coordination-semantics
  - architecture/contexts/mission-coordination
  - architecture/domain/collaboration-catalogue
  - context/glossary
  - context/architect-direction-2026-12-07-operation-cartography
sidebar:
  order: 3
---

# Operational coordination

Operational coordination is the concern of carrying committed undertakings
through: making work progress coherently towards what it was committed to.

*View: domain decomposition.*

> [!NOTE]
> **Since 11 December 2026.** By the Architect's direction the committed
> pursuit is an Undertaking, and a Mission is one arrangement for coordinating
> it. See [undertakings and coordination](./undertakings-and-coordination.md),
> [work packages and execution](./work-packages-and-execution.md) and the
> [reconciliation](./untangled-kitty-reconciliation.md). The text below is otherwise unchanged.

Standing: the distinction from strategic coordination is **Confirmed**
(handover, section 3.5). Most of the semantics below were confirmed earlier
and are held on [coordination semantics](../coordination-semantics.md); this
page links to them and does not restate them.

## Purpose and scope

Once a group has committed to an undertaking, someone has to keep it coherent:
know where it stands, what depends on what, who has been asked to do which
part, whether the conditions for moving on are met, and whether the
undertaking achieved what it was for. That concern is the same for a book, a
safety programme or a software release, and it exists whether or not any
software supports it.

"Operational coordination concerns committed undertakings." Its
responsibilities, in the handover's words:

- "Mission coordination and lifecycle progression."
- "Work decomposition and recursive undertakings."
- "Dependencies between units of work."
- "Coordination of assignments and execution requests."
- "Evaluation of evidence against progression requirements."
- "Coordination of fulfilment."

"The Mission Engine is principally concerned with operational coordination."
That sentence relates a domain to a logical responsibility. It does not make
them the same thing, and it does not say the Mission Engine is the only
responsibility that serves this domain. *Added 2026-12-11:* the sentence
predates the Architect's direction of 11 December 2026, under which a Mission
is one arrangement among several; whether the Mission Engine covers direct
invocation and the shared work semantics is open (UKR-04 in the
[register](./untangled-kitty-reconciliation.md#mission-undertaking-and-coordination);
[UK-03](./untangled-kitty-reconciliation.md#uk-03-the-mission-engine-and-the-canvas)).

## Boundaries

| | |
|---|---|
| **Included** | A Mission's current state and progression; work packages and their decomposition; child Missions; dependencies; coordinating assignments and execution requests; evaluating evidence against requirements; coordinating fulfilment. |
| **Excluded** | Deciding what to pursue or commission ([strategic coordination](./strategic-coordination.md)). Defining lifecycles, guards and Mission types ([Charter domain](./charter-domain.md)). Deciding who holds authority ([organisational domain](./organisational-domain.md)). Performing the work ([collaborative execution](./collaborative-execution.md)). Storing artefacts ([work context](./work-context.md)). Presenting progress ([operational awareness](./operational-awareness.md)). Any knowledge of an application domain ([INV-01](../invariants.md#inv-01-the-engine-holds-no-domain-knowledge)). |
| **Neighbours** | All six other domain pages. |

Unresolved boundaries:

- **The entry.** "Commissioning is a candidate semantic entry boundary for the
  Mission Engine. The precise collaboration contract and allocation of
  commissioning responsibilities remain open"
  ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)).
- **Assignment.** Coordinating an assignment is listed here; receiving one is
  listed under collaborative execution. Where one becomes the other is not
  drawn.
- **Fulfilment.** "Coordination of fulfilment" is here; "Evaluating broader
  achievement" is strategic. Who judges that a Mission fulfilled its objective
  is open ([DA-10](./questions.md#da-10-who-assesses-fulfilment)).
- **The canvas.** The [Mission Coordination](../contexts/mission-coordination.md)
  candidate bounded context was drawn before this distinction. Whether its
  boundary is that of this domain is not stated
  ([DA-16](./questions.md#da-16-the-canvas-and-operational-coordination)).

## Ubiquitous language

Meanings are in the [glossary](../../context/glossary.md) only.

| Concept | Standing | In the glossary |
|---|---|---|
| Mission | Confirmed | [Mission](../../context/glossary.md#coordination) |
| Work package | Confirmed (2026-11-29) | [Work package](../../context/glossary.md#coordination) |
| Child Mission | Founding sources | [Child Mission](../../context/glossary.md#coordination) |
| Transition, Pending transition execution, Progression | Founding sources | [Coordination](../../context/glossary.md#coordination) |
| Fulfilment | Confirmed distinction from termination | [Fulfilment](../../context/glossary.md#coordination) |
| Evidence, Outcome, Execution request | Founding sources | [Execution](../../context/glossary.md#execution) |
| Commissioning | Candidate vocabulary | [Commissioning](../../context/glossary.md#coordination) |
| Dependency, assignment, state | Named in the proposal of 2026-11-29 | Named, not defined |

The distinction the handover asks to preserve: "Termination is a property of
the lifecycle. Fulfilment is a property of the undertaking relative to its
objective and applicable acceptance conditions." And: "A terminal child
Mission does not automatically establish fulfilment of its parent work
package."

Research and planning Missions are ordinary Missions: "Do not introduce
special-case Mission semantics for research or planning."

## Roles

A role here is a part played in coordinating an undertaking. It is not a
participant, a profile, a reader persona or a component, and it confers no
decision right by itself.

| Role | Meaning | Standing |
|---|---|---|
| Whoever requests progression | Asks that an undertaking move on. The existing sequence calls this the "Actor (human or agent)". | Founding sources ([coordination semantics](../coordination-semantics.md#event-mediated-execution)) |
| Whoever coordinates the undertaking | Keeps the undertaking coherent: decomposition, dependencies, assignments. | Proposed here. Whether this is a role people hold or only something the Mission Engine does is open. *Added 2026-12-11:* the Architect's commission of 11 December 2026 describes the coordinating actor as an operator, or "A coordinating agent" that "receives an objective, applicable governance and delegated authority" ([commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#6-alternative-coordination-arrangements), section 6). That bears on this open point and does not close it: the commission does not say whether coordinating is a role people hold, or what the Mission Engine does. See UKR-10 in the [register](./untangled-kitty-reconciliation.md#mission-undertaking-and-coordination). |
| Whoever intervenes with authority | Changes the course of an undertaking, being entitled to. | Candidate: "Authorised interventions" on the canvas and in the handover |
| Whoever assesses fulfilment | Judges the undertaking against its objective and acceptance conditions. | Proposed here; open |

## Responsibilities

What the domain must accomplish (semantic responsibility only):

- Know the current state of each committed undertaking and what may happen
  next. The current state of a running Mission "belongs semantically to
  coordination. This does not establish physical data ownership or persistence
  arrangements" (ruling C-25).
- Decide whether a requested progression is permitted, against the applicable
  definition and the available evidence.
- Keep decomposition and dependencies coherent, at every level of recursion,
  with the same semantics ([INV-08](../invariants.md#inv-08-recursion-uses-the-same-semantics-at-every-level)).
- Ask for work to be done and take its outcome as evidence, never as authority
  ([INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority)).
- Notice when a decision is needed that it may not make, and refer it.
- Keep termination and fulfilment apart.

Decisions it concerns: whether an undertaking may progress. It does not decide
what the rules are, who holds authority, or what is worth pursuing.

Relevant expectations: INV-01, INV-03, INV-08, INV-09 and
[INV-06](../invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly);
the candidate guarantees on the Mission Coordination canvas. None is added.

## Incoming events and notifications

Identifiers refer to the [collaboration catalogue](./collaboration-catalogue.md).

| Exchange | Candidate origin | Why it matters here | Resulting obligation or decision |
|---|---|---|---|
| X-02 Commissioning decision | Strategic coordination, or an authority holder | A committed undertaking now exists to coordinate. | Coordination begins. Commencement may come later. |
| X-01 Objective revised, X-03 Priority change | Strategic coordination | What the undertaking is for, or how much it matters, changed. | Uncertain: no source says what a Mission under way must do. |
| X-20 Execution outcome | Collaborative execution | Evidence about requested work. | Evaluate it against the requirements; permit or refuse progression. |
| X-16 Applicable guidance, X-17 Definition revision, X-18 Governance change | Charter domain | The rules that apply have changed. | Governance is live. Whether a running Mission's definition changes is open ([D-07](../../plans/open-decisions.md#d-07-definition-revision-binding)). |
| X-34 Authorised intervention; X-15 Escalation decision | An authority holder; for X-15, made known through the organisational domain | A decision by someone entitled to make it. | Act on it. Its authority comes from the holder, not from the message. |
| X-12 Responsibility allocation, X-13 Authority change, X-14 Delegation decision | Organisational domain | Says who may be assigned, and who may decide what. | Bounds assignments and referrals. |
| X-23 Resource availability, X-25 Artefact change, X-21 Contribution | Work context; collaborative execution | Something the work needs is, or is not, there. | May unblock or impede progression. |
| X-06 Mission outcome (of a child) | Operational coordination, one level down | Evidence for the parent work package. | Weigh it. It does not establish fulfilment automatically. |

## Outgoing events and notifications

| Exchange | Potential consumers | Meaning | Authority it represents |
|---|---|---|---|
| X-04 Progression fact | Operational awareness; strategic coordination | The undertaking moved, or a move was refused. | A fact. The decision behind it is this domain's. |
| X-05 Impediment | Operational awareness; whoever can remove it | Something prevents progress. | None. |
| X-06 Mission outcome | Strategic coordination; a parent work package | The undertaking ended, with what it produced. | A fact; evidence for others. |
| X-07 Fulfilment assessment | Strategic coordination; a parent work package | Whether the objective and acceptance conditions were met. | Uncertain. |
| X-08 Assignment, X-09 Execution request | Collaborative execution | Work is asked of a participant. | A request. Any authority behind an assignment comes from the organisational domain. |
| X-10 Referral for a decision; X-33 Escalation request | Whoever holds the authority | A decision is needed here that coordination may not make. X-33 overlaps X-10 in the [catalogue](./collaboration-catalogue.md); they may be one exchange. | None: it asks. |
| X-11 Resource requirement | Work context | The undertaking needs information or a resource. | None: it asks. |

## Collaboration and decision boundaries

- **With strategic coordination.** It receives commitment and returns outcomes
  and evidence. It does not commission follow-on work.
- **With the Charter domain.** Charter says what applies; coordination
  interprets it for one undertaking
  ([INV-02](../invariants.md#inv-02-charter-determines-what-applies)).
  "Defining how work may be conducted is distinct from coordinating a
  particular undertaking."
- **With the organisational domain.** "Charter may prescribe that a particular
  decision requires architectural approval. The organisational domain
  determines who holds the applicable architectural authority. Operational
  coordination encounters situations requiring the exercise of that
  authority" (candidate collaboration distinction). Coordination meets the
  moment; it does not own the rule or the authority.
- **With collaborative execution.** Coordination asks; participants do the
  work and report. Participants do not advance state.
- **With operational awareness.** Awareness makes progress intelligible and
  may ask for attention. It decides no progression.

## Examples and scenarios

- **Workplace safety.** The retraining programme is commissioned. Coordination
  splits it into sessions per shift, notes that the night shift cannot be
  trained until the new procedure is signed off, assigns a trainer, and
  records attendance as evidence. The programme reaches its last step with
  every session held. Whether injuries fell is a separate question, asked
  later and elsewhere.
- **A child Mission.** A book's "chapter 5" work package delegates to a child
  Mission, which ends when the draft is delivered. The parent still has to
  judge whether the draft meets what chapter 5 needed.
- **A referral.** A release reaches a step that the applicable governance says
  needs architectural approval. Coordination cannot approve it. It refers the
  decision to whoever holds that authority.

## Open questions

- The entry boundary and commissioning ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)).
- Who assesses fulfilment ([DA-10](./questions.md#da-10-who-assesses-fulfilment)).
- The canvas and this domain ([DA-16](./questions.md#da-16-the-canvas-and-operational-coordination)).
- The existing open decisions that live in this domain:
  [D-06](../../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment),
  [D-07](../../plans/open-decisions.md#d-07-definition-revision-binding) and
  [D-08](../../plans/open-decisions.md#d-08-transition-request-and-outcome-contract).
  This page settles none of them.

## Traceability

- [Handover](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 3.2, 3.3, 3.5 and 8.
- [Coordination semantics](../coordination-semantics.md): the generic interpreter, event-mediated execution and recursive composition.
- [Mission Coordination canvas](../contexts/mission-coordination.md) and ruling C-25.
- [Direction of 2026-12-01 on final wording](../../context/architect-direction-2026-12-01-final-wording.md): a child Mission's outcome and the parent's fulfilment.
- [Reconciliation](./reconciliation.md).
