---
title: Operational awareness
description: The domain of knowing what is happening and where attention is needed - progress, evidence, impediments and observations.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, operational-awareness, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Retained from the proposal of 2026-11-29. The point to test is whether asking for attention ever amounts to asking for a decision.
  - profile: software-engineer
    guidance_text: Readouts are derived views. This domain never becomes a second source of truth and decides no progression.
related:
  - architecture/domain
  - architecture/domain/operational-coordination
  - architecture/domain/collaboration-catalogue
  - architecture/domain/decisions-and-operational-history
  - architecture/assurance
  - context/glossary
  - context/architect-direction-2026-12-07-operation-cartography
sidebar:
  order: 8
---

# Operational awareness

Operational awareness is the concern of making what is happening intelligible
to the people and participants who need to know, and of showing where
attention is needed.

*View: domain decomposition.*

Standing: **Retained** from the
[proposal of 2026-11-29](../../context/strategic-domain-proposal.md), where it
is a candidate subdomain classified Supporting. The handover adds its
candidate exchanges. The Architect's **Direction, 11 December 2026** on
operational history and proportionate traceability bears on it; it is set
out on
[decisions and operational history](./decisions-and-operational-history.md#operational-events)
and stated below where it applies.

## Purpose and scope

Work that nobody can see cannot be steered, trusted or helped. People in
charge need to know where things stand without reading every record;
participants need to know what concerns them; and someone has to notice when
something is stuck. The proposal's question is "What is happening, and where
is intervention needed?" Its concern is "Progress, evidence, intervention".

In the handover's scenario: "Operational awareness makes progress and relevant
evidence intelligible."

## Boundaries

| | |
|---|---|
| **Included** | Making progress, evidence, impediments and observations intelligible; telling people what concerns them; drawing attention to where it is needed. |
| **Excluded** | The durable history of what happened, and its authority, which existing pages place with the event model ([INV-03](../invariants.md#inv-03-progression-is-authoritative-in-the-event-model); what that authority amounts to is open, [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). Deciding progression ([operational coordination](./operational-coordination.md)). Intervening: an intervention is an authorised decision by someone entitled to make it ([organisational domain](./organisational-domain.md)). Evaluating achievement against Goals ([strategic coordination](./strategic-coordination.md)). |
| **Neighbours** | Operational coordination and collaborative execution (what happened); strategic coordination and people in charge (who need to know). |

Unresolved boundaries:

- **Intervention.** The proposal's concern names "intervention"; its question
  asks "where is intervention needed?". **Reading:** awareness shows where
  intervention may be needed and does not intervene. If that reading is wrong,
  this domain would hold decision authority.
- **Attention and decision.** Whether an attention request is ever a request
  for a decision is uncertain ([DA-14](./questions.md#da-14-requests-for-information)).
- **Evidence.** "Evidence" is listed as a primary concept here, and it is what
  coordination evaluates. Awareness makes evidence intelligible; it does not
  weigh it.
- **Current state, history and assessment.** The direction of 11 December
  keeps event distribution, durable history, current state, reconstruction
  and the assessment of historical evidence against current circumstances
  apart, and says that a bus or ledger does not establish completeness or
  authoritative reconstruction. Awareness answers where things stand now. Its
  answer is not to be assumed derived from the history, consistent with it,
  current or complete, and a decision it shows from the record is not thereby
  still applicable. Whether making decisions and their provenance intelligible
  is part of this domain is open
  ([UK-37](./untangled-kitty-reconciliation.md#uk-37-decision-provenance-and-operational-awareness)).

## Ubiquitous language

Meanings are in the [glossary](../../context/glossary.md) only.

| Concept | Standing | In the glossary |
|---|---|---|
| Evidence | Founding sources | [Execution](../../context/glossary.md#execution) |
| Projection, readout; Presentation surface | Founding sources; solution-space terms that serve this domain | [Persistence and presentation](../../context/glossary.md#persistence-and-presentation) |
| Airlock Problem | Candidate | [Authority and architectural knowledge](../../context/glossary.md#authority-and-architectural-knowledge) |
| Progress, impediment, observation | Named in the proposal | Named, not defined |
| Notification, attention request | Named in the handover | Named, not defined |

## Roles

A role here is a part played in relation to what is happening. It is not a
person, a profile, a reader persona or a component.

| Role | Meaning | Standing |
|---|---|---|
| Whoever needs to know | A person or participant whom a development concerns: someone in charge, someone waiting, someone affected. | Proposed here |
| Whoever observes | Notices and reports something about the work. | Proposed here, from "observation" |

## Responsibilities

What the domain must accomplish (semantic responsibility only):

- Make the state of work intelligible to those who need it, in their terms.
  Presentation "chooses terminology and visible hierarchy".
- Bring what matters to the people it matters to, without burying it.
- Make a choice intelligible before consent is asked. The
  [Airlock Problem](../assurance.md#the-airlock-problem) is the failure this
  guards against: "a recorded approval proves no informed judgement".
- Never become a competing source of truth
  ([INV-04](../invariants.md#inv-04-presentation-holds-no-authoritative-state)).
- Work from what ordinary execution leaves behind, in proportion to the work.
  No universal mandatory artefact set follows from the need to know what is
  happening (**Direction, 11 December 2026**).

Decisions it concerns: none. "Notifications do not themselves confer decision
authority."

Relevant expectations: [QA-07](../quality-attributes.md#qa-07-observability),
[QA-11](../quality-attributes.md#qa-11-usability), INV-03 and INV-04; the
operator-experience [principles](../../context/principles.md#operator-experience).
None is added.

## Incoming events and notifications

Identifiers refer to the [collaboration catalogue](./collaboration-catalogue.md).

| Exchange | Candidate origin | Why it matters here | Resulting obligation or decision |
|---|---|---|---|
| X-04 Progression fact | Operational coordination | The substance of progress. | Make it intelligible. |
| X-05 Impediment | Operational coordination | Something is stuck. | Bring it to whoever can act. |
| X-20 Execution outcome, X-22 Observation | Collaborative execution | Evidence and what was noticed. | Make it intelligible; weigh nothing. |
| X-01 Objective revised, X-03 Priority change, X-18 Governance change | Strategic coordination; Charter domain | Changes people may need to know about. | Tell those concerned. |
| X-25 Artefact change | Work context | Something was produced or changed. | May be worth showing. |

## Outgoing events and notifications

| Exchange | Potential consumers | Meaning | Authority it represents |
|---|---|---|---|
| X-26 Readout | People and programs; strategic coordination | A derived view of what happened. | None. It is never authoritative state. |
| X-27 Relevant notification | Whoever it concerns | Something happened that you may need to know. | None. |
| X-28 Attention request | A person or participant able to act | Something appears to need attention. | None. |

## Collaboration and decision boundaries

- **With operational coordination.** Awareness reads what coordination and the
  record establish. It does not write to them.
- **With the organisational domain.** Who needs to know, and who is able to
  act, depends on who is responsible and accountable. Awareness relies on that
  and does not decide it.
- **With strategic coordination.** Awareness supplies readouts. Judging
  whether the Goal is advanced is strategic.

## Examples and scenarios

- **Workplace safety.** A board on the shop floor shows which shifts have been
  retrained. The safety officer gets a note that the night-shift session is
  blocked by an unsigned procedure. The board decides nothing; the note asks
  nothing but attention.
- **Writing.** An editor sees at a glance which chapters are drafted, in
  review and accepted.
- **Software.** A dashboard, a status line in a chat, a weekly summary.

## Open questions

- Whether "intervention" in the proposal's concern means more than showing
  where it is needed. Folded into
  [DA-16](./questions.md#da-16-the-canvas-and-operational-coordination).
- What a neutral readout contains
  ([D-10](../../plans/open-decisions.md#d-10-neutral-state-readout)).
- How a reader tells that a readout is current and complete enough to act on,
  and which prevails when it disagrees with the history
  ([UK-19](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks),
  [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)).
- Whether decisions and their provenance are content of awareness
  ([UK-37](./untangled-kitty-reconciliation.md#uk-37-decision-provenance-and-operational-awareness)).

## Traceability

- [Proposal of 2026-11-29](../../context/strategic-domain-proposal.md), sections 2 and 3.
- [Handover](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 5, 8 and 9.
- [Architectural assurance](../assurance.md): the Airlock Problem.
- [Coordination semantics](../coordination-semantics.md#authoritative-record).
- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#operational-history-and-evidence): operational history and proportionate traceability, set out on [decisions and operational history](./decisions-and-operational-history.md).
- [Reconciliation](./reconciliation.md).
