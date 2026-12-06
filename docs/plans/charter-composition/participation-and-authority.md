---
title: Participation and delegated authority
description: Design material on how participants take part in governed work - involvement, delegated authority, autonomy and representation - kept for later consideration.
doc_status: draft
updated: 2026-12-05T00:00:00Z
type: Plan
kind: Explanation
tags: [participation, authority, delegation, candidate]
related:
  - plans/charter-composition
  - plans/open-decisions
  - architecture/assurance
  - context/architect-interview-2026-12-04-wayfinder-charter
---

# Participation and delegated authority

*Plan.* Design material for later consideration. Index:
[charter composition](./README.md).

On 5 December 2026 the Architect clarified how participants take part in
governed work, and asked that "the broader implications for governance and
collaborative execution" be kept "as architectural design material for later
consideration"
([clarification](../../context/architect-interview-2026-12-04-wayfinder-charter.md#clarification-on-participants-and-authority-2026-12-05)).
The clarification also says what not to do with it: "Do not introduce a
mandatory autonomy classification, approval workflow or new implementation
mechanism".

Wayfinder's own practice is set on the
[ways of working](../../operations/ways-of-working.md#authority-and-participation)
page. This page keeps what goes beyond Wayfinder.

## Four things kept apart

| Dimension | Question | Example |
|---|---|---|
| Authority holder's involvement | How closely is the authority holder taking part? | A discussion in which the Architect reasons with an assisting agent; a report delivered for later reading |
| Extent of delegated decision authority | Which decisions has the participant been explicitly entrusted to make? | None; the choice of research methods; broad decision rights within bounds |
| Operational autonomy | How independently does the participant work? | Under active oversight; commissioned and working alone |
| Representation | Is the participant communicating someone else's decision? | An agent relaying an explicitly established human decision |

The Architect's illustration plots the first two as independent dimensions:
"Illustrative conceptual space, not a quantitative assessment or maturity
model." Its five points are:
- direct decision;
- assisted decision;
- supervised delegation;
- independent recommendation;
- autonomous delegation.

The illustration is kept with the
[clarification](../../context/architect-interview-2026-12-04-wayfinder-charter.md#the-illustrations).

**The central claim:** "Neither operational independence nor close
supervision determines the extent of legitimate decision authority." An
authority holder "may exercise authority with assistance without transferring
that authority to the assisting participant".

## How it connects to existing knowledge

- **Human in Charge and INV-12.** Human in Charge "is authority, not a
  mandatory step" ([invariants](../../architecture/invariants.md)). Assisted
  exercise of authority is one way of keeping authority human without making
  every step a human step.
- **The Airlock Problem.** A recorded approval is not proof of informed
  judgement ([assurance](../../architecture/assurance.md)). Representation adds
  a variant: a relayed decision must stay distinguishable from the relaying
  agent's own recommendation, or a recommendation can pass for a decision.
- **D-12, approval granularity and delegation** ([open decisions](../open-decisions.md)).
  This is the closest open decision. The four dimensions may help frame it,
  without settling it.
- **D-15: is a human participant an Execution Provider?** "Participants and
  execution mechanisms" are already a distinction to keep. Agent and human
  participants alike may fill roles; what differs is the authority allocated,
  not the kind of participant.
- **Decision traceability.** The three traceability concerns of the
  [interview synthesis](./interview-insights.md#3-three-traceability-concerns)
  apply. A record of a decision should say whose decision it is, including
  when an agent communicated it.

## Questions for later consideration

These are not on the current agenda, and are not numbered into the CQ series.

- **Recognisable modes.** Should the ecosystem's models of governed work
  (Charter's operator role, Events' decision records with an authority role)
  be able to represent the mode of participation? Or is it enough that
  authority and its delegation are explicit?
- **Representation in records.** When an agent communicates a human's
  decision, should the record distinguish the decider from the communicator?
  Events' `DecisionPoint` already carries an actor and an authority role.
- **Delegation scope.** How are the boundaries of delegated decision-making
  stated and checked, without an approval workflow? This relates to the
  authorisation-integrity candidate in
  [invariants](../../architecture/invariants.md).
