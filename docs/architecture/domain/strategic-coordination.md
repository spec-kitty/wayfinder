---
title: Strategic coordination
description: The domain concerned with Goals, Objectives, priorities and deciding which undertakings to commit to - its boundaries, language, roles, responsibilities and exchanges.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, strategic-coordination, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: The boundary with operational coordination at commissioning, and the place of value realisation, are the points to test.
  - profile: innocent-bystander
    guidance_text: This is the part that decides what is worth doing. The examples show it without any software.
  - profile: kitty-maintainer
    guidance_text: Nothing here asks for a planning or portfolio system. Existing trackers and documents already serve this concern.
related:
  - architecture/domain
  - architecture/domain/operational-coordination
  - architecture/domain/organisational-domain
  - architecture/domain/collaboration-catalogue
  - context/glossary
  - context/architect-direction-2026-12-07-operation-cartography
  - architecture/domain/undertakings-and-coordination
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: Section 2, Objective and Undertaking.
sidebar:
  order: 2
---

# Strategic coordination

Strategic coordination is the concern of deciding what is worth pursuing and
which Undertakings to commit to.

*View: domain decomposition.*

Standing: the distinction from operational coordination is **Confirmed**
(handover, section 3.4). That an Objective describes an intended outcome, and
that an Undertaking is the pursuit of one within an established scope,
whatever arrangement later coordinates it, is **Direction** and **Decision
(Architect), 11 December 2026**
([baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking),
section 1;
[reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#objective-and-undertaking),
section 2; [undertakings and coordination](./undertakings-and-coordination.md)).
The detail on this page is **Candidate** unless marked. How to read the
marks is on the [hub](./README.md).

*How this changed.* The page was written on 7 December 2026, when a Mission
was every committed pursuit, and spoke of commissioning a Mission. It now
says Undertaking where the committed pursuit is meant. Quotations keep their
words. The earlier reading is in the
[discrepancy register](./untangled-kitty-reconciliation.md#governance-and-collaboration)
(UKR-33).

## Purpose and scope

People who work together have to settle what they are trying to achieve
before, and while, they organise the work. They set a direction, turn it into
targets, weigh possible undertakings against each other and commit to some of
them. Afterwards they ask whether the results changed anything. That concern
exists wherever work is coordinated, whether it is recorded in a tracker, a
planning document or a conversation.

The handover lists what it covers:

- "Establishing and revising Goals and Objectives."
- "Considering alternative undertakings."
- "Determining priorities and relationships between undertakings."
- "Deciding which undertakings to commission."
- "Evaluating broader achievement and realised effects."

"Existing realisations include epics and features in issue trackers, planning
documents, and arguably parts of Wayfinder. These are mechanisms supporting
the concern, not its defining concepts." It "does not require a new portfolio
management system."

## Boundaries

| | |
|---|---|
| **Included** | Goals and Objectives; alternatives; priorities; relationships between undertakings; the decision to commission; evaluating achievement and effects. |
| **Excluded** | Carrying a committed undertaking through: that is [operational coordination](./operational-coordination.md). Who is entitled to set an Objective or to commission: the [organisational domain](./organisational-domain.md). How the work is to be conducted: the [Charter domain](./charter-domain.md). |
| **Neighbours** | Operational coordination (hands over commissioned undertakings, receives outcomes and evidence); the organisational domain (responsibility and authority); the Charter domain (applicable guidance, for example on how to plan or prioritise). |

Unresolved boundaries:

- **Commissioning.** It is the candidate entry boundary of operational
  coordination. Whether the commitment is *made* in strategic coordination, or
  made by an authority holder and merely *prepared* here, is open
  ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)).
- **Value realisation.** Evaluating "realised effects" is listed here. Rollout
  and follow-up, which produce those effects, are not placed in any domain
  ([DA-11](./questions.md#da-11-value-realisation)).
- **Considered work.** A Mission Proposal is candidate vocabulary for a
  proposed undertaking: an Objective considered for pursuit and not committed
  to. No entity and no stage is modelled. The name is older than Undertaking;
  whether it changes is the Architect's
  ([UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning)).

## Ubiquitous language

Meanings are in the [glossary](../../context/glossary.md) only.

| Concept | Standing | In the glossary |
|---|---|---|
| Goal | Confirmed | [Goal](../../context/glossary.md#coordination) |
| Objective | Confirmed | [Objective](../../context/glossary.md#coordination) |
| Undertaking | Approved direction (Architect, 2026-12-11) | [Undertaking](../../context/glossary.md#coordination) |
| Mission Proposal | Candidate vocabulary; a proposed undertaking | [Mission Proposal](../../context/glossary.md#coordination) |
| Commissioning | Candidate vocabulary; establishes an Undertaking | [Commissioning](../../context/glossary.md#coordination) |
| Priority | Named in the handover | Named, not defined |
| Alternative undertaking | Named in the handover | Named, not defined |
| Realised effect | Named in the handover; "effect" is the Chain of Accountability's word | Named, not defined. See the [correlation](./chain-of-accountability.md). |

Two distinctions the handover fixes:

- "A declined proposal is not a cancelled Mission. A deferred proposal is not
  a suspended Mission." Declining and deferring happen before commitment;
  cancelling and suspending can only happen to something committed to, which
  is now called an Undertaking.
- "Commitment to exploration is not commitment to the explored course of
  action."

## Roles

A role here is a part someone plays in this concern. It is not a person, a
profile, a reader persona or a component, and holding one confers no decision
right: the [organisational domain](./organisational-domain.md) says who holds
which authority. No source names roles for this domain; all three are
**proposed here**, in descriptive words, to make the discussion concrete.

| Role | Meaning |
|---|---|
| Whoever sets direction | States Goals and establishes or revises Objectives. |
| Whoever commissions | Establishes the authorised commitment to pursue an Objective, and so an Undertaking. Choosing how it is coordinated is a separate matter. |
| Whoever advises | Contributes alternatives, findings and recommendations. Advising decides nothing: research "may produce findings, alternatives, recommendations and Mission Proposals without commissioning the proposed undertakings." |

In Wayfinder's own practice the Architect sets architectural direction and
commissions undertakings such as this one, and agents and advisers advise.
That is a local allocation, not a rule of the domain.

## Responsibilities

What the domain must accomplish (semantic responsibility; nothing here says
where anything is stored or which component does it):

- Keep Goals and Objectives stated, so that an undertaking can be related to
  what it is for.
- Make alternatives and priorities visible enough to choose between.
- Make the commitment to an undertaking explicit, so that "considered" and
  "committed to" are never confused.
- Relate outcomes and evidence back to the Objective, and effects back to the
  Goal.

Decisions it concerns: what to seek; which undertakings to commit to, decline
or defer; which matter more.

Relevant expectations: Human in Charge, where humans hold "authority over
objectives" ([glossary](../../context/glossary.md#authority-and-architectural-knowledge));
[INV-12](../invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step);
and the usability expectation that an operator need not understand internals
"merely to commission straightforward work"
([QA-11](../quality-attributes.md#qa-11-usability)). No new expectation is
proposed.

## Incoming events and notifications

Identifiers refer to the [collaboration catalogue](./collaboration-catalogue.md).

| Exchange | Candidate origin | Why it matters here | Resulting obligation or decision |
|---|---|---|---|
| X-06 Mission outcome | Operational coordination | Shows what an Undertaking produced, however it was coordinated. | May prompt revising an Objective, or considering a further undertaking. It commissions nothing by itself. |
| X-07 Fulfilment assessment | Operational coordination (uncertain) | Says whether the undertaking met its objective. | Informs whether the Objective is reached. |
| X-04 Progression fact, X-26 Readout | Operational coordination; operational awareness | Shows whether committed work is moving. | May prompt a priority change. |
| X-35 Realised effect; changed constraint | Outside the undertaking; no producer identified | Shows whether results advanced the Goal, or that the options changed. | May prompt revising a Goal or an Objective. |
| X-12 Responsibility allocation, X-14 Delegation decision | Organisational domain | Says who may set Objectives and commission. | Bounds who may make the decisions below. |
| X-16 Applicable guidance | Charter domain | Ways of working that apply to planning and deciding. | None by itself: guidance informs judgement. |

## Outgoing events and notifications

| Exchange | Potential consumers | Meaning | Authority it represents |
|---|---|---|---|
| X-01 Objective established or revised | Operational coordination; operational awareness | What is sought was set or changed. | The decision of whoever holds authority over the Objective. |
| X-02 Commissioning decision | Operational coordination | An Undertaking exists: a commitment to pursue an Objective. | The decision of whoever may commission. |
| X-03 Priority change | Operational coordination; operational awareness | Relative importance changed. | A decision; what it obliges is uncertain. |

## Collaboration and decision boundaries

- **With operational coordination.** Strategic coordination hands over a
  commissioned undertaking and gets outcomes and evidence back. "The research
  outcome informs strategic coordination without automatically commissioning
  implementation": a returning outcome is information, never a commitment.
- **With the organisational domain.** Strategic coordination needs to know who
  may decide; it does not decide that. An Objective set by someone without the
  authority is a suggestion.
- **With the Charter domain.** Charter may supply guidance on how to plan,
  research or prioritise. It does not own Goals, Objectives or the portfolio
  of undertakings: "Do not expand Charter into organisational or portfolio
  management."
- **"Commissioning and commencement need not coincide."** A commitment may
  exist before any work starts, and, as the current hypothesis has it, before
  anyone is assigned.

## Examples and scenarios

- **Workplace safety.** A plant manager states a Goal: a safer workplace. The
  safety committee turns it into an Objective: no lost-time injuries on the
  packing line for twelve months. They consider three undertakings (retraining,
  new guards on two machines, a redesign of the line), commission the first
  two and defer the third. A year later they compare the injury record with
  the Objective.
- **A book.** "Write a book about architectural decision-making" is a Goal.
  "A complete manuscript accepted by the publisher" is an Objective. Whether
  that is pursued as one Undertaking or as a research Undertaking followed by
  a writing one is a choice made here. How each is then coordinated is not.
- **Research before commitment.** A research undertaking is commissioned to
  find out whether a product line is viable. It finds that it is not. The
  research fulfilled its own objective; no implementation was ever committed
  to.

The [cross-domain scenarios](./scenarios.md) walk two cases through every
domain.

## Open questions

- Who commissions, and where the commitment is made ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)).
- What "measurable" requires of an Objective ([DA-07](./questions.md#da-07-what-measurable-means)).
- Where rollout, follow-up and the observation of effects belong ([DA-11](./questions.md#da-11-value-realisation)).
- Whether Objective moves here from Work definition ([DA-03](./questions.md#da-03-where-objective-sits)).
- Whether small ad hoc work needs a stated Objective. An Undertaking is the
  pursuit of an Objective; for a direct request the Objective may be no more
  than what the request asks for, and nothing says it must be recorded
  separately: "No heavyweight specification, planning or Mission scaffolding
  is inherently necessary." Whether every such request establishes an
  Undertaking is open
  ([UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking)).

## Traceability

- [Handover](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 3.1 to 3.4 and 8.
- [Distinctions to preserve](../../handbook/distinctions.md): objective and Mission; the earlier clarification that a goal is not yet a Mission.
- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md), section 2: Objective and Undertaking.
- [Strategic direction](../../plans/strategic-direction.md) and [roadmap](../../plans/roadmap.md): Wayfinder's own realisation of this concern.
- [Reconciliation](./reconciliation.md): what changed from the proposal of 2026-11-29.
