---
title: Collaboration catalogue
description: The candidate semantic exchanges between the domains of collaborative work coordination, each with its producer, interested consumers, meaning, kind and how certain it is.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Architecture
kind: Reference
tags: [domain-architecture, collaboration, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: The rows to challenge first are those marked uncertain, and those whose kind is given as a reading.
  - profile: software-engineer
    guidance_text: These are meanings to investigate, not messages to implement. No name here is an event name.
  - profile: kitty-maintainer
    guidance_text: Look up what your domain is thought to produce and consume, and say where the catalogue is wrong.
related:
  - architecture/domain
  - architecture/coordination-semantics
  - architecture/invariants
  - context/architect-direction-2026-12-07-operation-cartography
sidebar:
  order: 10
---

# Collaboration catalogue

One row for each candidate exchange between domains: who would produce it, who
would care, what it means and what kind of thing it is.

*View: domain decomposition.*

> [!NOTE]
> The exchanges come from section 8 of the
> [handover](../../context/architect-direction-2026-12-07-operation-cartography.md#8-initial-collaboration-catalogue),
> which calls them "candidate semantic exchanges for investigation. They are
> not approved event names, schemas or transport contracts." The identifiers
> `X-01` to `X-35` exist only so that a design conversation can point at a
> row. They are not names for anything built. The producer, consumers, kind
> and certainty columns are **proposed here**, as the handover asks ("For each
> proposed exchange, establish its semantic producer, interested consumers,
> meaning, and whether it is a request, fact, decision or notification").

## Kinds of exchange

The handover distinguishes five kinds. Its wording is in the first column.

| Kind | What it is | What it is not |
|---|---|---|
| A request to perform work | Asks a participant to do something. | It is not yet work done. |
| A request for a decision | Asks whoever holds the authority to decide. | It decides nothing. |
| An authorised decision | A decision made by someone entitled to make it. | It is not a recommendation or an assessment. |
| A fact about something that has occurred | States that something happened. | It carries no instruction and no authority. |
| A notification communicating relevant information | Tells someone something they may need to know. | "Notifications do not themselves confer decision authority." |

Two further points from the handover apply to every row:

- "Do not assume all information exchanges require asynchronous events." A row
  may turn out to be a question asked and answered, a document read, or a
  conversation.
- A row names a *semantic* producer: the domain in which the thing comes to be
  true. It says nothing about which component stores or sends it.

The Architect's
[clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md)
of the same day adds four forms of behavioural influence: guide, signpost,
signal and guard. A "fact about something that has occurred" is close to a
signal; whether they are the same notion is open
([DA-18](./questions.md#da-18-where-signposts-and-signals-belong)). How the
kinds and the four forms line up is on [perspectives](./perspectives.md#how-the-pages-are-prepared-for-correlation).
What each principal interaction guarantees, and how it fails, is on
[interaction semantics](./interaction-semantics.md).

Some rows are requests for information, or the information given in reply.
The five kinds have no place for these; the rows say so
([DA-14](./questions.md#da-14-requests-for-information)).

**Certainty** is one of: *stated* (the handover or an earlier source names the
exchange and the reading of it is direct), *reading* (named in a source, with
producer or kind inferred here) or *uncertain* (ownership or necessity is
unclear).

## Produced by strategic coordination

| Id | Exchange | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|
| X-01 | Objective established or revised | Operational coordination; operational awareness | What is sought has been set or changed. Missions pursuing the Objective may no longer serve it. | Authorised decision | Reading. Who is entitled to decide is the organisational domain's concern. |
| X-02 | Commissioning decision | Operational coordination | A commitment to undertake a Mission has been established. Candidate entry boundary of operational coordination. | Authorised decision | Stated as candidate. Who commissions, and whether strategic coordination is always involved, is open ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)). |
| X-03 | Priority change | Operational coordination; operational awareness | The relative importance of, or relationship between, undertakings has changed. | Authorised decision | Uncertain: what obligation a priority change creates for a Mission under way is not stated. |

## Produced by operational coordination

| Id | Exchange | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|
| X-04 | Progression fact | Operational awareness; strategic coordination | A Mission or work package moved, or was refused a move. The authoritative record is in the event model ([INV-03](../invariants.md#inv-03-progression-is-authoritative-in-the-event-model)). | Fact | Stated |
| X-05 | Impediment | Operational awareness; whoever can remove it | Something prevents an undertaking from progressing. | Fact, communicated as a notification | Reading. Whether an impediment obliges anyone is uncertain. |
| X-06 | Mission outcome | Strategic coordination; a parent work package | A Mission ended, with what it produced. For a parent it is evidence, not automatic fulfilment. | Fact | Stated |
| X-07 | Fulfilment assessment | Strategic coordination; a parent work package | A judgement of whether an undertaking met its objective and acceptance conditions. | Uncertain: a fact if it follows from stated conditions, an authorised decision if someone must judge ([DA-10](./questions.md#da-10-who-assesses-fulfilment)) | Uncertain |
| X-08 | Assignment | Collaborative execution | Responsibility for carrying out a piece of work is given to a participant. | Request to perform work, resting on an authorised decision | Reading. The line between commissioning and assignment is open. |
| X-09 | Execution request | Collaborative execution | A request for delegated work ([glossary](../../context/glossary.md#execution)). | Request to perform work | Stated |
| X-10 | Referral for a decision | Whoever the organisational domain says holds the authority | The undertaking has reached a point where a decision is needed that operational coordination may not make. | Request for a decision | Reading of section 3.7: "Operational coordination encounters situations requiring the exercise of that authority." |
| X-11 | Resource requirement | Work context | The undertaking needs information or a resource. | Request for information or a resource | Reading. The handover lists it as incoming to work context and names no producer. |

## Produced by the organisational domain

| Id | Exchange | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|
| X-12 | Responsibility allocation | Strategic and operational coordination; collaborative execution | Who is responsible or accountable for a concern, and to what degree. | Authorised decision | Stated |
| X-13 | Authority change | Every domain that relies on the authority | Who may decide something has changed. | Fact about an authorised decision | Stated |
| X-14 | Delegation decision | The participant delegated to; coordination | Specified decision rights are entrusted to a participant, within stated limits. | Authorised decision | Stated. The handover lists "delegation decisions" as incoming *and* outgoing: the authority holder decides, and the domain makes the decision known. Whether those are one exchange or two is uncertain. |
| X-15 | Escalation decision | Whoever escalated; coordination | The answer of an authority holder to an escalation. | Authorised decision | Reading |

## Produced by the Charter domain

| Id | Exchange | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|
| X-16 | Applicable guidance | Any client, human or agent; strategic and operational coordination; collaborative execution | What applies to this work, in this context, now. | Information given in reply to X-29. None of the five kinds fits. | Stated |
| X-17 | Definition revision | Operational coordination; pack users | A reusable definition (a Mission type, lifecycle, guard or asset) has changed. | Fact | Stated. What a revision means for a Mission under way is open ([D-07](../../plans/open-decisions.md#d-07-definition-revision-binding)). |
| X-18 | Governance change | Operational coordination; collaborative execution; operational awareness | The governance in force has changed. Governance is live: work in flight sees the change. | Fact about an authorised decision | Stated |
| X-19 | Resolution diagnostics | Whoever asked; pack authors | Why guidance resolved as it did, or could not be resolved. | Notification | Stated |

## Produced by collaborative execution

| Id | Exchange | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|
| X-20 | Execution outcome | Operational coordination; operational awareness | A correlated report of an execution, with origin and attribution. "An outcome is evidence, not authority to advance state" ([INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority)). | Fact | Stated |
| X-21 | Contribution | Work context; operational coordination | An identifiable output intended to advance an undertaking. "Contribution" is an exploratory term. | Fact, with a reference to what was produced | Uncertain: the term is not ratified. |
| X-22 | Observation | Operational awareness | Something a participant noticed while working. | Fact | Stated |

## Produced by work context

| Id | Exchange | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|
| X-23 | Resource availability | Operational coordination; collaborative execution | A needed resource is, or is not, available. | Fact | Stated |
| X-24 | Contextual information | Whoever asked (X-11); collaborative execution; any participant | The information that work needs. | Information given in reply to X-11. None of the five kinds fits. | Stated |
| X-25 | Artefact change | Operational coordination; operational awareness | An artefact was created or changed. | Fact | Stated |

## Produced by operational awareness

| Id | Exchange | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|
| X-26 | Readout | People and programs, through a presentation surface; strategic coordination | A view derived from what happened. Never a competing authoritative state ([INV-04](../invariants.md#inv-04-presentation-holds-no-authoritative-state)). | Notification | Stated |
| X-27 | Relevant notification | Whoever the information concerns | Something has happened that this person or participant may need to know. | Notification | Stated |
| X-28 | Attention request | A person or participant able to act | Something appears to need a human's or a participant's attention. | Notification | Uncertain: whether it is ever a request for a decision. If it were, operational awareness would be asking for the exercise of authority, which is X-10's ground. |

## Produced outside these domains, or by a producer not yet identified

| Id | Exchange | Candidate origin | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|---|
| X-29 | Contextual guidance request | Any client, human or agent, in any domain | Charter domain | "What applies to this work?" | Request for information. None of the five kinds fits. | Stated |
| X-30 | Change to adopted governance | Whoever holds authority over the governance in force | Charter domain | A decision to adopt, activate or change governance. | Authorised decision | Reading. Who holds that authority is open ([D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter)). |
| X-31 | Offering revision | Pack authors | Charter domain | What could be adopted has changed. | Fact | Reading. Whether pack authors act inside or outside the Charter domain is uncertain. |
| X-32 | Change in organisational responsibility | The organisation itself | Organisational domain | The real allocation of responsibility changed. | Fact | Stated |
| X-33 | Escalation request | Any participant, usually through operational coordination | Organisational domain, then an authority holder | A matter is raised to someone with more authority. | Request for a decision | Reading. It overlaps X-10; they may be one exchange. |
| X-34 | Authorised intervention | An authority holder | Operational coordination | Someone entitled to do so changes the course of an undertaking. | Authorised decision | Stated, on the [Mission Coordination](../contexts/mission-coordination.md) canvas and in the handover. |
| X-35 | Realised effect; changed constraint | The world outside the undertaking | Strategic coordination | What the results actually changed, or a change in what limits the options. | Fact | Uncertain: no producer is identified ([DA-11](./questions.md#da-11-value-realisation)). |

## What the catalogue shows

- **Authority travels with decisions, not with messages.** Every row whose
  kind is "authorised decision" depends on the organisational domain to say
  who is entitled. No fact, notification or readout carries authority.
- **Most rows fit facts and decisions.** About half the rows are readings
  or uncertain on kind or producer; these are where the model is thinnest.
- **Seven exchanges have no producing domain.** Three of them, X-30, X-32 and
  X-34, originate with people who hold authority, not with a domain. That is
  consistent with Human in Charge: authority is held by people and is not a
  property of a part of the system. The other four (X-29, X-31, X-33, X-35)
  come from any participant, from pack authors or from the world outside.
