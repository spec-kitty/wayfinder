---
title: Collaboration catalogue
description: The candidate semantic exchanges between the domains of collaborative work coordination, each with its producer, interested consumers, meaning, kind and how certain it is.
doc_status: draft
updated: 2026-12-11T00:00:00Z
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
  - architecture/domain/undertakings-and-coordination
  - context/architect-direction-2026-12-07-operation-cartography
  - context/architect-direction-2026-12-11-untangled-kitty-reconciliation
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
> `X-01` to `X-50` exist only so that a design conversation can point at a
> row. They are not names for anything built. The producer, consumers, kind
> and certainty columns are **proposed here**, as the handover asks ("For each
> proposed exchange, establish its semantic producer, interested consumers,
> meaning, and whether it is a request, fact, decision or notification").

**What is committed to, and what coordinates it.** An Undertaking is the
pursuit of an Objective within an established scope, independent of the
arrangement that coordinates it; a Mission is one recognisable arrangement,
not the commitment itself (**Decision (Architect)** and **Direction,
11 December 2026**;
[baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking);
[undertakings and coordination](./undertakings-and-coordination.md)). The
meanings below say "Undertaking" where a row concerns the commitment, and
"coordination arrangement" where it concerns how the pursuit is organised.
Exchange names and identifiers are unchanged. Two readings remain proposals,
**proposed here** and referred to the Architect as UK-16 among the
[questions retained open](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks):
that X-04 applies to a Work Package under any arrangement, and that X-09 and
X-20 attach to an Execution Attempt. How this changed: the rows were first
written with the Mission as the committed undertaking. The re-reading was
first proposed as UKR-32 in the
[reconciliation register](./untangled-kitty-reconciliation.md#governance-and-collaboration),
and the earlier meanings of X-01 to X-06 and X-17 are in the history of this
page.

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
| X-01 | Objective established or revised | Operational coordination; operational awareness | What is sought has been set or changed. Undertakings pursuing the Objective may no longer serve it. | Authorised decision | Reading. Who is entitled to decide is the organisational domain's concern. |
| X-02 | Commissioning decision | Operational coordination | A commitment to pursue an Objective has been established: an Undertaking exists. It does not say how the Undertaking will be coordinated. Candidate entry boundary of operational coordination. | Authorised decision | Stated as candidate. Who commissions, and whether strategic coordination is always involved, is open ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)). |
| X-03 | Priority change | Operational coordination; operational awareness | The relative importance of, or relationship between, undertakings has changed. | Authorised decision | Uncertain: what obligation a priority change creates for an Undertaking under way is not stated. |

## Produced by operational coordination

| Id | Exchange | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|
| X-04 | Progression fact | Operational awareness; strategic coordination | A Work Package, or the coordination of an Undertaking, moved, or was refused a move. Existing pages place the authoritative record in the event model ([INV-03](../invariants.md#inv-03-progression-is-authoritative-in-the-event-model)); distributing the fact does not establish that it is kept, and what the record's authority amounts to is open ([UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). | Fact | Stated |
| X-05 | Impediment | Operational awareness; whoever can remove it | Something prevents an undertaking from progressing. | Fact, communicated as a notification | Reading. Whether an impediment obliges anyone is uncertain. |
| X-06 | Mission outcome | Strategic coordination; a parent work package | A coordination arrangement, such as a Mission, ended, with what it produced. Its end need not be the end of the Undertaking ([UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements)), and is not its fulfilment. For a parent it is evidence. | Fact | Stated. Read as the end of an arrangement; the end of the pursuit itself has no row of its own. |
| X-07 | Fulfilment assessment | Strategic coordination; a parent work package | A judgement of whether an undertaking met its objective and acceptance conditions. | Uncertain: a fact if it follows from stated conditions, an authorised decision if someone must judge ([DA-10](./questions.md#da-10-who-assesses-fulfilment)) | Uncertain |
| X-08 | Assignment | Collaborative execution | Responsibility for carrying out a Work Package is allocated to a participant. Allocation is not execution, and not the only way work is taken up: offered and jointly held work are open ([UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)). | Request to perform work, resting on an authorised decision | Reading. The line between commissioning and assignment is open. |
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

Rows X-36 to X-50 were added on 2026-12-08, from the elaboration of the
Charter domain; their material interactions are on
[Charter's collaboration contracts](./charter-collaboration.md).

| Id | Exchange | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|
| X-16 | Applicable guidance | Any client, human or agent; strategic and operational coordination; collaborative execution | What applies to this work, in this context, now. | Information given in reply to X-29. None of the five kinds fits. | Stated |
| X-17 | Definition revision | Operational coordination; pack users | A reusable definition (a Mission type, lifecycle, guard or asset) has changed. | Fact | Stated. What a revision means for work in flight that follows the definition is open ([D-07](../../plans/open-decisions.md#d-07-definition-revision-binding)). |
| X-18 | Governance change | Operational coordination; collaborative execution; operational awareness | The governance in force has changed. Whether work in flight sees the change is not settled: the 8 December commission says "Do not assume universal revision pinning or universal immediate adoption" ([DA-23](./questions.md#da-23-revision-applicability-under-work-in-flight); [evolution and applicability](./charter-domain.md#evolution-and-applicability)). | Fact about an authorised decision | Stated, 1 December ("work in flight sees the change"); qualified by the 8 December commission. |
| X-19 | Resolution diagnostics | Whoever asked; pack authors | Why guidance resolved as it did, or could not be resolved. | Notification | Stated |
| X-36 | Interview definition | Whoever selects ways of working; an interview facilitator | The questions relevant to establishing a Charter in this context, with permitted answers, defaults and unanswered states. | Information given in reply to X-42. None of the five kinds fits. | Reading, from the 3 December composition material and the 8 December direction. |
| X-37 | Candidate Charter | Whoever selects at establishment | A proposed selection, with rationale, alternatives, conflicts, open choices and what it would bring into force. Inspectable, not in force. | Information given in reply to X-42 and X-43; advice, not a decision | Reading. "Neither a score nor an interview response constitutes activation authority" (adviser's interpretation, 8 December). |
| X-38 | Approach recommendation | Whoever selects during work | Which applicable approaches suit the situation at hand, and why, with trade-offs, uncertainty and applicable constraints. | Information given in reply to X-42; advice, not a decision | Reading, from "operational selection" (8 December) |
| X-39 | Tension explanation | Whoever selects; whoever activates | Where selected or applicable elements compete, support or exclude one another, and what each choice would cost. | Notification, or information given with X-37 or X-38 | Uncertain: whether it is a separate exchange or part of X-37 and X-38. |
| X-40 | Reassessment notice | Whoever selected or activated; the relevant authority holder | A relevant change (an offering revision, a value declaration, new evidence, a changed context) may make a selection or activation unsuitable. | Notification: a request for attention, not for a decision | Uncertain: what counts as relevant, and whether it ever obliges anyone. |

## Produced by collaborative execution

| Id | Exchange | Interested consumers | Meaning | Kind | Certainty |
|---|---|---|---|---|---|
| X-20 | Execution outcome | Operational coordination; operational awareness | A correlated report of an execution, with origin and attribution. "An outcome is evidence, not authority to advance state" ([INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority)). | Fact | Stated |
| X-21 | Contribution | Work context; operational coordination | An identifiable output intended to advance an undertaking. "Contribution" is an exploratory term. | Fact, with a reference to what was produced | Uncertain: the term is not ratified. |
| X-22 | Observation | Operational awareness | Something a participant noticed while working. | Fact | Stated |
| X-41 | Deviation account | Operational awareness; whoever enforces; the Charter domain where reassessment needs it | A participant departed from expected or preferred conduct, and says how and why, for example reporting test-after development honestly. | Fact, with the participant's reason | Reading, from the "justification" response (8 December). Whether an account is volunteered or only requested is uncertain. |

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
| X-30 | Change to adopted governance | Whoever holds authority over the governance in force | Charter domain | A decision to adopt, activate or change governance. | Authorised decision | Reading. Who holds that authority is open ([D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter)). Adoption, selection and activation are separate acts (direction of 8 December): this row carries adoption and activation, and X-44 carries selection. See [Charter's collaboration contracts](./charter-collaboration.md). |
| X-31 | Offering revision | Pack authors | Charter domain | What could be adopted has changed. | Fact | Reading. Whether pack authors act inside or outside the Charter domain is uncertain. |
| X-32 | Change in organisational responsibility | The organisation itself | Organisational domain | The real allocation of responsibility changed. | Fact | Stated |
| X-33 | Escalation request | Any participant, usually through operational coordination | Organisational domain, then an authority holder | A matter is raised to someone with more authority. | Request for a decision | Reading. It overlaps X-10; they may be one exchange. |
| X-34 | Authorised intervention | An authority holder | Operational coordination | Someone entitled to do so changes the course of an undertaking. | Authorised decision | Stated, on the [Mission Coordination](../contexts/mission-coordination.md) canvas and in the handover. |
| X-35 | Realised effect; changed constraint | The world outside the undertaking | Strategic coordination | What the results actually changed, or a change in what limits the options. | Fact | Uncertain: no producer is identified ([DA-11](./questions.md#da-11-value-realisation)). |
| X-42 | Selection advice request | Whoever selects ways of working, at establishment or during work | Charter domain | "Which ways of working suit this context?" | Request for information. None of the five kinds fits. | Reading, from the 8 December direction |
| X-43 | Preference answers | The person whose preferences, priorities and values they are | Charter domain | Answers to an interview, each with its kind and provenance; unanswered stays unanswered. | Information supplied by its owner. None of the five kinds fits. | Reading, from the 3 December composition material |
| X-44 | Charter selection decision | Whoever holds authority to establish the Charter | Charter domain | Ways of working are selected and identified from the offering as a Charter. Puts nothing in force. | Authorised decision | Reading. Overlaps the "adopt" in X-30. Who holds the authority is open ([D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter)). |
| X-45 | Value or creed declaration | Open: whoever may declare organisational, project or profile values | Charter domain | Values and creeds that inform selection have been declared or changed. | Authorised decision, as read here | Uncertain: "Ownership of value declarations … remain[s] open" (8 December). |
| X-46 | Offering annotation | Offering authors or assessors | Charter domain | An impact assessment or a relationship between offering elements was added or changed. | Fact | Uncertain: it may be a form of X-31, and an assessment may be contextual rather than the author's. |
| X-47 | External verification evidence | An external actor or system: a review, a check, branch protection | Operational awareness; whoever enforces | Evidence that a practice was or was not met outside the deliverable. An observation, not an obligation. | Fact | Reading, from the 8 December direction on external controls |
| X-48 | Enforcement response | Whoever realises a guard or reviews | The participant concerned; operational awareness | The response to a deviation: no intervention, observation, advice, request for justification, referral or blocking. | Varies with the response; a referral is X-10 | Uncertain: the categories are exploratory (8 December), and who chooses the response is open. |
| X-49 | Exception decision | An authority holder | The participant; operational coordination; the Charter domain for provenance | An authorised departure from, or transition period for, an expectation. | Authorised decision | Uncertain: whether Charter records exceptions. |
| X-50 | Investigation required by a guard | Whoever realises a guard | Strategic coordination; whoever holds commissioning authority | A condition, for example sustained degradation, calls for an investigation. "A guard requiring commissioning must respect legitimate commissioning authority" (7 December). | Request for a decision | Reading |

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
  This counts `X-01` to `X-35`. The Charter exchanges added on 2026-12-08
  (`X-36` to `X-50`, from
  [Charter's collaboration contracts](./charter-collaboration.md)) add nine
  more whose producer is outside these domains or open, `X-42` to `X-50`:
  most are decisions or declarations by people with authority, or responses
  whose producer is not yet settled.
