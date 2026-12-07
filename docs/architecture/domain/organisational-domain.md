---
title: Organisational domain
description: The domain concerned with accountability, responsibility, decision rights, delegation and escalation - its boundaries, language, roles, responsibilities and exchanges.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, organisational-domain, authority, accountability, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: How far to take this now, given that the organisational intelligence capability was deferred, is the first thing to settle.
  - profile: innocent-bystander
    guidance_text: This is the part that answers "whose call is this?". It is about people and responsibility, not about software permissions.
  - profile: kitty-maintainer
    guidance_text: Technical permission is not decision authority. This page explains the difference and asks nothing of a component.
related:
  - architecture/domain
  - architecture/domain/chain-of-accountability
  - architecture/domain/charter-domain
  - architecture/domain/collaboration-catalogue
  - operations/ways-of-working
  - plans/charter-composition/participation-and-authority
  - context/architect-direction-2026-12-07-operation-cartography
sidebar:
  order: 4
---

# Organisational domain

The organisational domain is the concern of establishing who is responsible
and accountable for what, who may decide what, and how decisions are
delegated, escalated and referred.

*View: domain decomposition.*

Standing: **Confirmed** as a distinct concern, orthogonal to the others
(handover, section 3.6). The Architect describes it as "a fleshed-out
representation of the Chain of Accountability". Everything about how it might
be represented is open, and nothing is designed here.

## Purpose and scope

Whenever people and agents work together, questions of standing arise that
neither the plan nor the rulebook answers. Whose decision is this? Who
answers for it if it goes wrong? May this participant decide alone, or must
it ask? Whom does one go to when stuck? An organisation has answers to these
questions whether or not anyone wrote them down, and whether or not any
software knows them.

"Its concern is establishing:

- Who owns what, and to what degree.
- Who is responsible and accountable for particular concerns.
- Which decisions may be delegated.
- The scope and limitations of delegated decision rights.
- Which decisions require referral to a human authority holder.
- Which humans, organisational capabilities, agents or conventional systems
  are responsible.
- Appropriate escalation and consultation relationships."

"The organisational domain is richer than an organisational chart or
access-control model." "RACI and RAPID are illustrative approaches, not
prescribed representations."

## Boundaries

| | |
|---|---|
| **Included** | Ownership, responsibility and accountability; decision rights and their delegation, with scope and limits; referral to human authority holders; escalation and consultation relationships; which kinds of participant are responsible. |
| **Excluded** | What the rules are, and that a rule requires a given authority: the [Charter domain](./charter-domain.md). What is being pursued: [strategic coordination](./strategic-coordination.md). Assigning a particular piece of work in a particular undertaking: [operational coordination](./operational-coordination.md). Technical permissions: a different thing from decision authority. |
| **Neighbours** | Every other domain relies on it to know who may decide. It relies on none of them to exist. |

Unresolved boundaries:

- **How far to go now.** The [brief of 2026-12-01](../../context/architect-brief-2026-12-01-design-handbook.md)
  said not to "design the future organisational intelligence capability", and
  the [roadmap](../../plans/roadmap.md) defers it. This page describes the
  problem-space concern and designs no capability. Whether the two are the
  same thing is open ([DA-05](./questions.md#da-05-the-organisational-domain-and-the-deferred-capability)).
- **Roles.** Charter holds "Roles as requested by reusable work definitions".
  This domain says who holds a role. What binds one to the other is open
  ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)).
- **Assignment.** "Competency and assignment" is a distinction to preserve
  here; assignment also appears in operational coordination and collaborative
  execution. A standing allocation of responsibility and an assignment within
  one undertaking may be different things. **Proposed here** as a reading.
- **Permissions.** The proposal of 2026-11-29 listed "permissions" as a concern
  of Governance. No source places technical permission in a domain
  ([DA-04](./questions.md#da-04-the-charter-domain-work-definition-and-governance)).

## Ubiquitous language

Meanings are in the [glossary](../../context/glossary.md) only. Most of this
domain's vocabulary is named in the handover and not defined anywhere; this
page does not define it.

| Concept | Standing | In the glossary |
|---|---|---|
| Chain of Accountability | The Architect's published model; a conceptual reference | [Chain of Accountability](../../context/glossary.md#domains-of-the-problem-space); the [correlation](./chain-of-accountability.md) |
| Human in Charge | Founding principle | [Human in Charge](../../context/glossary.md#authority-and-architectural-knowledge) |
| Architect | The role in Wayfinder's own governance | [Architect](../../context/glossary.md#authority-and-architectural-knowledge) |
| Role, role holder | Named in the handover | Named, not defined |
| Responsibility, accountability, ownership | Named in the handover | Named, not defined |
| Decision right, decision authority | Named in the handover | Named, not defined. [Domain language](../domain-language.md#words-with-more-than-one-sense) lists four senses of "authority". |
| Delegation | Named in the handover | Named, not defined; five senses are listed on [domain language](../domain-language.md#words-with-more-than-one-sense) |
| Escalation, consultation, referral | Named in the handover | Named, not defined |
| Organisational capability | The Chain of Accountability's term | Named, not defined; see the [correlation](./chain-of-accountability.md) |

Distinctions the handover asks to preserve:

| Keep apart | Why |
|---|---|
| Role and role holder | A role is a part to be played. A holder is whoever plays it now. |
| Responsibility and accountability | Doing something, and answering for it, can rest with different parties. |
| Competency and assignment | "Suitability to perform work does not intrinsically confer authority to make decisions" ([distinctions](../../handbook/distinctions.md)). |
| Decision authority and technical permission | Being able to press the button is not being entitled to. |
| Delegation and assistance | "Assistance is not a transfer of authority." |
| Operational autonomy and authority holder involvement | "Autonomy is not authority. Oversight is not delegation." |

The right-hand column is explanation **proposed here**, except where quoted.

## Roles

This domain is *about* roles, so the usual caution applies with more force. A
role is not a person, a contributor or agent profile, a reader persona or an
implementation component. Fulfilling a role "does not by itself confer every
decision right" ([ways of working](../../operations/ways-of-working.md#authority-and-participation)).

| Role | Meaning | Standing |
|---|---|---|
| Authority holder | Whoever holds a decision right. The handover speaks of "a human authority holder" for decisions that require referral. | Named in the handover |
| Delegate | A participant entrusted with specified decision rights, within limits. | Proposed here, from "delegated decision rights" |
| Accountable party | Whoever answers for a concern. The Chain of Accountability's "Accountable for". | Candidate, from the [correlation](./chain-of-accountability.md) |
| Consulted or influencing party | Whoever has a say without holding the decision. The chain's "Influences". | Candidate |
| Affected party | Whoever is affected without deciding. The chain's "Impacted by". | Candidate |

Any of these may be "humans, organisational capabilities, agents or
conventional systems", except where a decision is reserved to a human.

## Responsibilities

What the domain must accomplish (semantic responsibility; no representation,
store or component is implied):

- Make it possible to answer, for a given decision, who may make it.
- Make the scope and limits of a delegation explicit, so that a delegate and
  everyone else can tell where it stops.
- Make it possible to tell which decisions must go to a human.
- Give escalation and consultation somewhere to go.
- Keep allocated responsibility distinct from mere ability or permission.

Decisions it concerns: allocations of responsibility and accountability;
delegations; the answers to escalations. These decisions are made by people
who hold authority. The domain is where they are established and can be
known; it does not make them.

Relevant expectations: Human in Charge and
[INV-12](../invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step);
[INV-13](../invariants.md#inv-13-distribution-confers-no-authority); the
[Airlock Problem](../assurance.md#the-airlock-problem), where consent is asked
without an intelligible choice. No new expectation is proposed.

## Incoming events and notifications

Identifiers refer to the [collaboration catalogue](./collaboration-catalogue.md).

| Exchange | Candidate origin | Why it matters here | Resulting obligation or decision |
|---|---|---|---|
| X-32 Change in organisational responsibility | The organisation itself | The real allocation changed; what is known here must follow it. | What other domains are told must change with it. |
| X-14 Delegation decision | An authority holder | A decision right was entrusted, with limits. | The delegation, and its limits, must be knowable to those who rely on it. |
| X-33 Escalation request, X-10 Referral for a decision | Any participant; operational coordination | Someone needs a decision they may not make. | Identify who holds the authority. The holder decides, not the domain. |

## Outgoing events and notifications

| Exchange | Potential consumers | Meaning | Authority it represents |
|---|---|---|---|
| X-12 Responsibility allocation | Strategic and operational coordination; collaborative execution | Who is responsible or accountable for a concern. | The authority of whoever made the allocation. |
| X-13 Authority change | Every domain that relies on it | Who may decide something has changed. | A fact about a decision already made. |
| X-14 Delegation decision | The delegate; coordination | Decision rights are entrusted within limits. | The delegating authority holder's. |
| X-15 Escalation decision | Whoever escalated; coordination | An authority holder's answer. | The authority holder's. |

## Collaboration and decision boundaries

- **Orthogonal to Charter.** Charter may say that a decision "requires
  architectural approval". This domain says who holds that authority. "Do not
  assume that Charter owns actual organisational topology or the allocation of
  decision rights to individual participants." "Pack hierarchy need not mirror
  organisational hierarchy."
- **Orthogonal to coordination.** A plan does not say who may approve it, and
  a lifecycle does not say who is accountable for the result.
- **Participation is not authority.** The
  [four dimensions](../../plans/charter-composition/participation-and-authority.md#four-things-kept-apart)
  the Architect set out on 5 December 2026 belong to this domain: the
  authority holder's involvement, the extent of delegated decision authority,
  operational autonomy, and representation. "Neither operational independence
  nor close supervision determines the extent of legitimate decision
  authority."
- **Communicating a decision is not making it.** An agent may relay a human's
  established decision. The relayed decision stays the human's.

## Examples and scenarios

- **Workplace safety.** The plant manager is accountable for the injury rate.
  The safety officer is responsible for running the retraining and may decide
  the schedule alone. Stopping a production line for a safety concern is a
  decision any operator may take; restarting it needs the shift supervisor. A
  near miss that suggests the procedure itself is wrong goes to the safety
  committee. None of this is in the training plan, and none of it is in the
  safety rulebook.
- **Wayfinder.** The Architect ratifies architectural knowledge. Who may
  instruct a merge is recorded on
  [repository governance](../../operations/repository-governance.md#authority-to-instruct-merges)
  and is not inferred from repository permissions. This is one small,
  hand-written realisation of the concern.
- **A publishing house.** "An experienced copy editor is well placed to spot a
  libel risk. That does not make the clearance theirs to give"
  ([distinctions](../../handbook/distinctions.md#each-distinction-in-an-everyday-case)).

## Open questions

- How this relates to the deferred organisational intelligence capability ([DA-05](./questions.md#da-05-the-organisational-domain-and-the-deferred-capability)).
- How a role requested by a work definition is bound to a holder ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)).
- Whether the three Chain of Accountability relationships are this domain's
  vocabulary or only an illustration, like RACI and RAPID ([DA-11](./questions.md#da-11-value-realisation)).
- Existing open decisions that touch it:
  [D-12](../../plans/open-decisions.md#d-12-approval-granularity-delegation-and-page-status),
  [D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter) and
  [D-15](../../plans/open-decisions.md#d-15-human-participants-and-execution-providers).
- The three [questions for later consideration](../../plans/charter-composition/participation-and-authority.md#questions-for-later-consideration)
  on recognisable modes, representation in records and delegation scope.

## Traceability

- [Handover](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 3.6, 3.7 and 4.
- The Architect's [clarification on participants and authority](../../context/architect-interview-2026-12-04-wayfinder-charter.md#clarification-on-participants-and-authority-2026-12-05), 2026-12-05.
- The clarification of 2026-12-01 that the organisation's own structure is outside Charter ([coordination semantics](../coordination-semantics.md#recursive-composition)).
- [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md): Wayfinder's own allocation of architectural authority.
- Evidence, not guidance: Operation Rosetta's [report R9](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r9-organisational-intelligence-boundary.md) on where organisational structure, roles and authority are represented in the existing Charter ecosystem.
