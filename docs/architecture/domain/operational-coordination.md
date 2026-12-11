---
title: Operational coordination
description: The domain that carries Undertakings through under whatever arrangement - progression, decomposition, dependencies, assignments and fulfilment.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, operational-coordination, mission, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Commissioning as the entry boundary, who assesses fulfilment and whether the Mission Engine covers every arrangement are the open points.
  - profile: software-engineer
    guidance_text: This is the problem the Mission Engine addresses, for direct and elaborate coordination alike. The mechanics stay on the coordination semantics page.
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
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/work-packages-and-execution
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: Section 2, the established direction on Undertaking and arrangements.
sidebar:
  order: 3
---

# Operational coordination

Operational coordination is the concern of carrying Undertakings through:
making work progress coherently towards what was committed to, however that
work is arranged.

*View: domain decomposition.*

Standing: the distinction from strategic coordination is **Confirmed**
(handover, section 3.5). What an Undertaking is, and that arrangements vary,
is **Direction, 11 December 2026**
([reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#2-established-architectural-direction),
section 2), set out on
[undertakings and coordination](./undertakings-and-coordination.md). Most of
the semantics below were confirmed earlier and are held on
[coordination semantics](../coordination-semantics.md); this page links to
them and does not restate them.

*How this changed.* The page was written on 7 December 2026 with the Mission
as its only unit, when Mission meant every committed pursuit. It now speaks
of Undertakings and of the arrangements that coordinate them. Quotations
from the handover keep their words; the earlier reading is in the
[discrepancy register](./untangled-kitty-reconciliation.md#mission-undertaking-and-coordination)
(UKR-04, UKR-10, UKR-38).

## Purpose and scope

Once a group has committed to an Undertaking, someone has to keep it coherent:
know where it stands, what depends on what, who has been asked to do which
part, whether the conditions for moving on are met, and whether the
undertaking achieved what it was for. That concern is the same for a book, a
safety programme or a software release, and it exists whether or not any
software supports it. It exists, too, whether the work is one direct request
or many packages under a recipe: the arrangement varies, the concern does
not.

```mermaid
flowchart TD
    O["Objective"] --> U["Undertaking"]
    U --> C["Operational coordination"]
    C --> A["Ad hoc or reusable approach"]
    C --> B["Human, agent or mechanism"]
    C --> D["Direct or decomposed work"]
    C --> F["Lightweight or elaborate formality"]
    C --> T["Concurrency and isolation"]
    C --> E["Durability and traceability"]
```

*The reconciliation commission's figure, section 2, redrawn. Each box is a
range along which coordination varies independently of the others; none is
a component or a mode. Explained on
[undertakings and coordination](./undertakings-and-coordination.md#characteristics-that-vary-independently).*

"Operational coordination concerns committed undertakings." Its
responsibilities, in the handover's words:

- "Mission coordination and lifecycle progression." Read now as the
  coordination and progression of an Undertaking under any arrangement, of
  which Mission coordination is one recognisable kind.
- "Work decomposition and recursive undertakings."
- "Dependencies between units of work."
- "Coordination of assignments and execution requests."
- "Evaluation of evidence against progression requirements."
- "Coordination of fulfilment."

"The Mission Engine is principally concerned with operational coordination."
That sentence relates a domain to a logical responsibility. It does not make
them the same thing, and it does not say the Mission Engine is the only
responsibility that serves this domain. The working reading is that the
responsibility covers every arrangement, direct invocation included, and
keeps its older name; whether it does, and whether it is renamed, is the
Architect's to decide
([UK-03](./untangled-kitty-reconciliation.md#uk-03-the-mission-engine-and-the-canvas)).

## Boundaries

| | |
|---|---|
| **Included** | An Undertaking's current state and progression under whatever arrangement coordinates it; Work Packages and their decomposition; pursuits to which a Work Package delegates (child Missions); dependencies; coordinating assignments and execution requests; evaluating evidence against requirements; coordinating fulfilment. |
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
  achievement" is strategic. Who judges that an Undertaking fulfilled its
  Objective is open ([DA-10](./questions.md#da-10-who-assesses-fulfilment)).
- **The canvas.** The [Mission Coordination](../contexts/mission-coordination.md)
  candidate bounded context was drawn before this distinction, and before
  Undertaking. Whether its boundary is that of this domain is not stated
  ([DA-16](./questions.md#da-16-the-canvas-and-operational-coordination);
  [UK-03](./untangled-kitty-reconciliation.md#uk-03-the-mission-engine-and-the-canvas)).

## Ubiquitous language

Meanings are in the [glossary](../../context/glossary.md) only.

| Concept | Standing | In the glossary |
|---|---|---|
| Undertaking | Approved direction (Architect, 2026-12-11) | [Undertaking](../../context/glossary.md#coordination) |
| Mission, Governed Operation | Direction, 11 December 2026: names for recognisable arrangements, not a partition | [Mission](../../context/glossary.md#coordination), [Governed Operation](../../context/glossary.md#coordination) |
| Work package | Direction, 11 December 2026 | [Work package](../../context/glossary.md#coordination) |
| Execution Attempt | Architect's direction (2026-12-11) | [Execution Attempt](../../context/glossary.md#execution) |
| Child Mission | Founding sources; current meaning restated | [Child Mission](../../context/glossary.md#coordination) |
| Transition, Pending transition execution, Progression | Founding sources; Progression restated | [Coordination](../../context/glossary.md#coordination) |
| Fulfilment | Confirmed distinction from termination | [Fulfilment](../../context/glossary.md#coordination) |
| Evidence, Outcome, Execution request | Founding sources | [Execution](../../context/glossary.md#execution) |
| Commissioning | Candidate vocabulary; current meaning restated | [Commissioning](../../context/glossary.md#coordination) |
| Dependency, assignment, state | Named in the proposal of 2026-11-29 | Named, not defined |

The distinction the handover asks to preserve: "Termination is a property of
the lifecycle. Fulfilment is a property of the undertaking relative to its
objective and applicable acceptance conditions." And: "A terminal child
Mission does not automatically establish fulfilment of its parent work
package."

Research and planning undertakings are ordinary undertakings: "Do not
introduce special-case Mission semantics for research or planning."

## Roles

A role here is a part played in coordinating an undertaking. It is not a
participant, a profile, a reader persona or a component, and it confers no
decision right by itself.

| Role | Meaning | Standing |
|---|---|---|
| Whoever requests progression | Asks that an undertaking move on. The existing sequence calls this the "Actor (human or agent)". | Founding sources ([coordination semantics](../coordination-semantics.md#event-mediated-execution)) |
| Whoever coordinates the undertaking | Keeps the undertaking coherent: decomposition, dependencies, assignments. The coordinating actor may be a human, an agent or a mechanism, or several of these; it varies independently of the rest of the arrangement (Direction, 11 December 2026). An agent coordinates within the authority delegated to it. | Proposed here, on the Direction. What the Mission Engine itself does is open ([UK-03](./untangled-kitty-reconciliation.md#uk-03-the-mission-engine-and-the-canvas)). |
| Whoever intervenes with authority | Changes the course of an undertaking, being entitled to. | Candidate: "Authorised interventions" on the canvas and in the handover |
| Whoever assesses fulfilment | Judges the undertaking against its objective and acceptance conditions. | Proposed here; open |

## Responsibilities

What the domain must accomplish (semantic responsibility only):

- Know the current state of each Undertaking and what may happen next. In
  ruling C-25's words, the current state of a running Mission "belongs
  semantically to coordination. This does not establish physical data
  ownership or persistence arrangements". Read now for any arrangement.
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
Several are worded for Missions, and one disagrees with the current
direction:
[INV-03](../invariants.md#inv-03-progression-is-authoritative-in-the-event-model)
says Mission progression "is derivable from the authoritative event record",
while the Direction of 11 December 2026 keeps event distribution, durable
history, current state, reconstruction and the assessment of historical
evidence against current circumstances apart, and says that "A bus or
ledger does not establish completeness or authoritative reconstruction". The
invariant is not changed here. Which history is authoritative, and how gaps
are detected, is open
([UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)).

## Incoming events and notifications

Identifiers refer to the [collaboration catalogue](./collaboration-catalogue.md).

| Exchange | Candidate origin | Why it matters here | Resulting obligation or decision |
|---|---|---|---|
| X-02 Commissioning decision | Strategic coordination, or an authority holder | An Undertaking now exists to coordinate. | Coordination begins, in whatever arrangement suits it. Commencement may come later. |
| X-01 Objective revised, X-03 Priority change | Strategic coordination | What the Undertaking is for, or how much it matters, changed. | Uncertain: no source says what an Undertaking under way must do. It may stay the same Undertaking: its Objective "may evolve through legitimate operations", and authorised actors determine whether to amend it or establish another ([UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking)). |
| X-20 Execution outcome | Collaborative execution | Evidence about requested work. | Evaluate it against the requirements; permit or refuse progression. |
| X-16 Applicable guidance, X-17 Definition revision, X-18 Governance change | Charter domain | The rules that apply have changed. | Governance is live. Whether work under way takes up a revised definition is open ([D-07](../../plans/open-decisions.md#d-07-definition-revision-binding)). |
| X-34 Authorised intervention; X-15 Escalation decision | An authority holder; for X-15, made known through the organisational domain | A decision by someone entitled to make it. | Act on it. Its authority comes from the holder, not from the message. |
| X-12 Responsibility allocation, X-13 Authority change, X-14 Delegation decision | Organisational domain | Says who may be assigned, and who may decide what. | Bounds assignments and referrals. |
| X-23 Resource availability, X-25 Artefact change, X-21 Contribution | Work context; collaborative execution | Something the work needs is, or is not, there. | May unblock or impede progression. |
| X-06 Mission outcome (of a delegated pursuit) | Operational coordination, one level down | Evidence for the parent work package. | Weigh it. It does not establish fulfilment automatically. |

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
- **A delegated pursuit (child Mission).** A book's "chapter 5" work package
  delegates its fulfilment to a further pursuit, coordinated however suits
  it, which ends when the draft is delivered. The parent still has to judge
  whether the draft meets what chapter 5 needed. Whether that pursuit is an
  Undertaking of its own is open
  ([UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion)).
- **Coordination added.** A department books a hall for a lecture with one
  request. A week later there are four pieces of work and an ordering between
  two of them. Coordination has been added; the Undertaking and the booking
  already done are unchanged
  ([coordination scenarios, N5](./coordination-scenarios.md#n5-progressive-elaboration-of-a-small-undertaking)).
- **A referral.** A release reaches a step that the applicable governance says
  needs architectural approval. Coordination cannot approve it. It refers the
  decision to whoever holds that authority.

## Open questions

- The entry boundary and commissioning ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)).
- Who assesses fulfilment ([DA-10](./questions.md#da-10-who-assesses-fulfilment)).
- The canvas and this domain ([DA-16](./questions.md#da-16-the-canvas-and-operational-coordination)).
- Whether the Mission Engine covers every arrangement ([UK-03](./untangled-kitty-reconciliation.md#uk-03-the-mission-engine-and-the-canvas)).
- What history is authoritative, and INV-03's wording ([UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)).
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
- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md), section 2, and the [Untangled Kitty reconciliation](./untangled-kitty-reconciliation.md#mission-undertaking-and-coordination), UKR-04, UKR-10 and UKR-38.
