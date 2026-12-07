---
title: Charter domain
description: The domain of applicable ways of working, governance and reusable work definitions - boundaries, language, roles, responsibilities and exchanges.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, charter, governance, work-definition, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Whether this domain is the earlier Work definition and Governance subdomains, less authority, is the reading to confirm or correct.
  - profile: kitty-maintainer
    guidance_text: This is the problem-space concern. The Charter responsibility and the Charter service are described on other pages and in Charter's own repository.
  - profile: software-engineer
    guidance_text: Read the exclusions - Charter does not model the organisation and does not coordinate work.
related:
  - architecture/domain
  - architecture/charter
  - architecture/domain/organisational-domain
  - architecture/domain/collaboration-catalogue
  - plans/charter-composition
  - context/glossary
  - context/architect-direction-2026-12-07-operation-cartography
sidebar:
  order: 5
---

# Charter domain

The Charter domain is the concern of knowing how work ought to be done: which
ways of working and governance apply, and which reusable definitions say how
an undertaking may be conducted.

*View: domain decomposition.*

Standing: the concerns are stated in the handover (section 3.7). "Charter
domain" as the name of a problem-space domain is **Candidate**. Three senses
of "Charter" are in use and are kept apart: this domain; the
[Charter logical responsibility](../charter.md); and the existing
`spec-kitty-charter` repository and service. This page is about the first.

## Purpose and scope

People who work together carry knowledge about how to do it well: rules they
must follow, practices they have found useful, procedures for particular
situations, the words they use and the values they hold. They also carry
reusable descriptions of whole kinds of work, such as how a book goes from
manuscript to print. For any piece of work the practical question is which of
all this applies here. That question exists in every organisation, written
down or not.

"Charter concerns applicable ways of working, governance, and reusable
definitions of how work may be conducted. It should remain independently
useful to humans, agents and conventional systems, without requiring the
adoption of a particular execution harness or the Mission Engine."

Relevant concerns, from the handover:

- "Charter offerings and packs."
- "Composition, legitimate adoption, activation and contextual resolution."
- "Rules, guidelines, practices, procedures and paradigms."
- "Roles as requested by reusable work definitions."
- "Mission types, lifecycle definitions, guards and assets."
- "Values, creeds and lexicons."

## Boundaries

| | |
|---|---|
| **Included** | What could be adopted, and what is in force; composing, adopting, activating and resolving guidance for a context; reusable work definitions; the roles a definition asks for; values and vocabulary. |
| **Excluded** | Who holds a role or an authority: the [organisational domain](./organisational-domain.md). "Do not assume that Charter owns actual organisational topology or the allocation of decision rights to individual participants." What to pursue, and the set of undertakings: [strategic coordination](./strategic-coordination.md). "Do not expand Charter into organisational or portfolio management." Interpreting a lifecycle for a running undertaking: [operational coordination](./operational-coordination.md). Whether work complies: applicability is not compliance. A Mission Proposal: "it does not belong in the Charter Service domain." |
| **Neighbours** | Every domain may ask what applies. The organisational domain supplies who holds an authority that a rule names. |

Unresolved boundaries:

- **Its relation to the earlier subdomains.** The proposal of 2026-11-29 had
  Work definition and Governance, and said they "may legitimately share a
  coherent model in Charter". **Reading:** this domain is those two, with
  Objective moved to strategic coordination and authority moved to the
  organisational domain ([DA-04](./questions.md#da-04-the-charter-domain-work-definition-and-governance)).
- **Roles.** A definition may request a role. Who fills it is not Charter's
  to say ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)).
- **Legitimate adoption.** Adoption that is legitimate implies someone
  entitled to adopt. Who that is belongs to the organisational domain; what
  adoption means belongs here. The line is not drawn
  ([D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter)).
- **Hierarchy policy.** Restrictions on how work may be composed are held by
  Charter as governance, "not a model of the organisation"
  ([coordination semantics](../coordination-semantics.md#recursive-composition)).

## Ubiquitous language

Meanings are in the [glossary](../../context/glossary.md), and for terms that
Charter owns, in Charter's own glossary, which the Wayfinder glossary points
to. Component-owned terms are referenced, not redefined
([ways of working](../../operations/ways-of-working.md#terms-and-shared-language)).

| Concept | Standing | Where it is defined |
|---|---|---|
| Pack, Offering, Activation | Charter's terms | [Charter and its content](../../context/glossary.md#charter-and-its-content) |
| Active Charter | Confirmed (2026-12-01), reported from Charter | [Active Charter](../../context/glossary.md#coordination) |
| Mission type, Mission definition | Confirmed; their relation is open | [Coordination](../../context/glossary.md#coordination) |
| Lifecycle, Guard (on a transition) | Founding sources; ruling C-25 | [Coordination](../../context/glossary.md#coordination) |
| Asset | Founding sources | [Execution](../../context/glossary.md#execution) |
| Guide, Signpost, Signal, Guard | Confirmed distinctions (2026-12-07). Guard is wider than a condition on a transition. | [Behavioural influence](../../context/glossary.md#behavioural-influence); explained on [guides, signposts, signals and guards](./behavioural-influence.md) |
| Composition, adoption, contextual resolution | Named in the handover; candidates in the [composition material](../../plans/charter-composition/terms-and-boundaries.md) | Named, not defined |
| Rule, guideline, practice, procedure, paradigm | Named in the handover | Named, not defined |
| Value, creed, lexicon | Named in the handover | Named, not defined |
| Role (as requested by a work definition) | Named in the handover | Named, not defined |

Distinctions to preserve, from the [handbook](../../handbook/distinctions.md):
governance applicability and compliance; guidance and judgement; vocabulary
availability and contextual meaning; work definition and coordination.

## Roles

A role here is a part played in relation to guidance. It is not a person, a
profile, a reader persona or a component. Separately, Charter's *content*
includes roles that a work definition asks for; those are concepts of this
domain, not roles in it.

| Role | Meaning | Standing |
|---|---|---|
| Whoever authors guidance | Writes what could be adopted. | Proposed here, from "offerings and packs" |
| Whoever adopts | Decides what is in force for a project or organisation. The decision needs authority, which the organisational domain locates. | Proposed here, from "legitimate adoption" |
| Whoever consults | Asks what applies and reads the answer: "Any client, agent or human" ([Charter](../charter.md#what-usable-on-its-own-means)). | Direction (answer 3, 2026-12-01) |

## Responsibilities

What the domain must accomplish (semantic responsibility; no service, store or
file layout is implied):

- Say what applies to a piece of work in its context
  ([INV-02](../invariants.md#inv-02-charter-determines-what-applies)).
- Say why it applies: where each item came from. **Proposed here.**
- Hold reusable definitions of how work may be conducted, so that a new kind
  of work needs a new definition and not a new engine.
- Let governance be composed from several sources without the sources having
  to know each other. **Proposed here.**
- Stay useful on its own, to a person with no tooling at all.

Decisions it concerns: what a definition or rule says. It does not decide
whether work may progress, whether work complied, or who may approve.

Relevant expectations: INV-02;
[QA-12](../quality-attributes.md#qa-12-adoptability) and
[QA-08](../quality-attributes.md#qa-08-composability); the candidate
guarantees `CG-1` to `CG-10` of the
[composition material](../../plans/charter-composition/candidate-guarantees.md),
which stay outside the registers. None is added.

## Incoming events and notifications

Identifiers refer to the [collaboration catalogue](./collaboration-catalogue.md).

| Exchange | Candidate origin | Why it matters here | Resulting obligation or decision |
|---|---|---|---|
| X-29 Contextual guidance request | Any client, in any domain | Someone needs to know what applies. | Answer with what applies and why, or say why it cannot be resolved. |
| X-30 Change to adopted governance | Whoever holds authority over the governance in force | What is in force changes. | The change takes effect for work in flight (governance is live). |
| X-31 Offering revision | Pack authors | What could be adopted changed. | Uncertain: whether those who adopted the earlier revision must be told. |
| X-13 Authority change | Organisational domain | A rule that names an authority still names it; who holds it changed. | None for the rule. Charter does not record the holder. |

## Outgoing events and notifications

| Exchange | Potential consumers | Meaning | Authority it represents |
|---|---|---|---|
| X-16 Applicable guidance | Any client; coordination; collaborative execution | What applies here, now. | The authority of the governance in force. Guidance informs judgement "without silently assuming decision-making authority" ([distinctions](../../handbook/distinctions.md)). |
| X-17 Definition revision | Operational coordination; pack users | A reusable definition changed. | The author's, over the definition. |
| X-18 Governance change | Operational coordination; collaborative execution; operational awareness | The governance in force changed. | A fact about a decision made by whoever adopted. |
| X-19 Resolution diagnostics | Whoever asked; pack authors | Why guidance resolved as it did. | None. |

## Collaboration and decision boundaries

- **With the organisational domain.** "Charter may prescribe that a particular
  decision requires architectural approval. The organisational domain
  determines who holds the applicable architectural authority." A rule names a
  kind of authority; it does not name a person.
- **With operational coordination.** Charter defines; coordination interprets.
  A declared lifecycle state and its meaning belong to the definition; the
  current state of a running Mission belongs to coordination (ruling C-25).
- **With strategic coordination.** Charter may guide how to plan and choose.
  It holds no Goals, Objectives or priorities.
- **With collaborative execution.** Participants read applicable guidance,
  directly or in a form adapted to their tools. Adapting guidance to a tool is
  not deciding what applies.
- **A separate undertaking.** Aligning the existing Charter service with
  this intent is an independent undertaking, which the handover keeps
  separate. This page investigates no implementation and no capability of
  that service.

## Examples and scenarios

- **Workplace safety.** The plant's lockout procedure, the rule that guards
  are never bypassed, the standard way a safety training course is run, and
  the vocabulary ("near miss", "lost-time injury") are all Charter concerns.
  The rule may say that restarting a line "needs supervisor approval". It does
  not say that Dana is tonight's supervisor.
- **Wayfinder.** The ratified [ways of working](../../operations/ways-of-working.md)
  are Wayfinder's ways of working, held as a page. They are "the reference
  case for composing a Charter and assessing it", and are useful with no
  tooling at all.
- **A publishing house.** "How we take a book from manuscript to print" is a
  reusable definition. The libel policy applies to every memoir; whether this
  memoir was cleared is a different question.

## Open questions

- The relation to Work definition and Governance, and where "permissions" go ([DA-04](./questions.md#da-04-the-charter-domain-work-definition-and-governance)).
- Binding requested roles to holders ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)).
- How "Mission type" and "Mission definition" relate ([DA-09](./questions.md#da-09-mission-type-mission-definition-and-the-founding-wording)).
- The composition questions `CQ-1` to `CQ-26` stay where they are, in the
  [composition material](../../plans/charter-composition/questions-and-approaches.md).
- Existing open decisions: [D-07](../../plans/open-decisions.md#d-07-definition-revision-binding) and
  [D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter).

## Traceability

- [Handover](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 3.2, 3.7 and 8.
- [Charter](../charter.md): the logical responsibility, with the directions of 2026-12-01.
- [Direction on the Charter undertaking](../../context/architect-direction-2026-12-05-charter-undertaking.md), 2026-12-05.
- [Preference-driven Charter composition](../../plans/charter-composition/README.md): design-session material.
- [Ways of working](../../operations/ways-of-working.md#charter): composing, approving, activating and consuming kept apart.
