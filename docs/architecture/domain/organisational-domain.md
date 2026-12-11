---
title: Organisational and accountability domain
description: The supporting domain that makes responsibility, accountability and decision authority intelligible - purpose, boundaries, guarantees, language and exchanges.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, organisational-domain, authority, accountability, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Your debrief of 9 December is followed throughout, with your direction of 11 December on the collaboration with coordination. The readings marked "proposed here", and the evidence section, are what to check.
  - profile: innocent-bystander
    guidance_text: This is the part that answers "whose call is this?". It is about people and responsibility, not about software permissions.
  - profile: kitty-maintainer
    guidance_text: Technical permission is not decision authority. This page explains the difference and asks nothing of a component.
related:
  - architecture/domain
  - architecture/domain/chain-of-accountability
  - architecture/domain/charter-domain
  - architecture/domain/collaboration-catalogue
  - architecture/domain/contextual-governance
  - operations/ways-of-working
  - plans/charter-composition/participation-and-authority
  - context/architect-direction-2026-12-07-operation-cartography
  - ref: context/architect-direction-2026-12-09-organisational-domain
    note: The Architect's debrief that this page follows.
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: The direction on collaboration with coordination over accountability and authority.
sidebar:
  order: 4
---

# Organisational and accountability domain

The organisational and accountability domain establishes, and makes
intelligible, who is responsible and accountable for a concern, who may make
a particular decision, what authority has been delegated, and where
consultation, referral or escalation is appropriate.

*View: domain decomposition.*

Standing: **Direction**, 9 December 2026: the Architect's
[debrief](../../context/architect-direction-2026-12-09-organisational-domain.md) gives the purpose, the classification, the responsibilities,
the vocabulary, the boundaries, the guarantees and the realisation
considerations on this page. **Direction, 11 December 2026**: the
[reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#governance-and-authority)
places this domain in collaboration with coordination on accountability and
authority ([below](#with-operational-coordination-accountability-and-authority)).
Nothing here is ratified. The domain was **confirmed** as a distinct concern,
orthogonal to the others, on 7 December (handover, section 3.6), as "a
fleshed-out representation of the Chain of Accountability".

## Purpose and scope

"Establish and make intelligible the allocation of responsibility,
accountability and decision authority within collaborative contexts. The
domain enables participants to determine who is responsible for a concern,
who may make a particular decision, what authority has been delegated, and
where consultation or escalation is appropriate."

Whenever people and agents work together, questions of standing arise that
neither the plan nor the rulebook answers. Whose decision is this? Who
answers for it if it goes wrong? May this participant decide alone, or must
it ask? Whom does one go to when stuck? An organisation has answers to these
questions whether or not anyone wrote them down, and whether or not any
software knows them.

The handover of 7 December listed the same concern in more detail: who owns
what and to what degree; which decisions may be delegated, and within which
limits; which require referral to a human authority holder; which humans,
organisational capabilities, agents or conventional systems are responsible;
and the escalation and consultation relationships. "The organisational domain
is richer than an organisational chart or access-control model."

## Strategic classification

**Supporting domain.** *Direction, 9 December 2026.* "Organisational
accountability enables governed collaboration but does not constitute the
primary differentiating capability of the Kitty ecosystem. Existing
organisational arrangements, external systems and human practices may
adequately realise its capabilities."

It is the only one of the domains of 7 December to be classified; the others
stay unclassified until "the capability and interaction studies provide
sufficient context" ([DA-06](./questions.md#da-06-classifying-the-domains)).
A classification is the Architect's direction, not ratification
([ways of working](../../operations/ways-of-working.md#domain-modelling)).

## Boundaries

"The organisational domain does not define the ways of working applicable to
an undertaking, select its objectives, allocate its individual work items,
coordinate execution or establish technical access permissions." (debrief)

| | |
|---|---|
| **Included** | Standing responsibilities and accountabilities; who holds a decision authority, and within which limits; delegation and its scope; decisions reserved to human authority holders; consultation, referral and escalation relationships; telling others when these change. |
| **Excluded** | The ways of working that apply, and the kinds of authority they require: the [Charter domain](./charter-domain.md). Objectives: [strategic coordination](./strategic-coordination.md). Allocating individual work items within an undertaking: [operational coordination](./operational-coordination.md). Coordinating execution, and actors performing work: [operational coordination](./operational-coordination.md) and [collaborative execution](./collaborative-execution.md). Technical access permissions. |
| **Neighbours** | Every other domain relies on it to know who may decide. It relies on none of them to exist. |

The division of labour, in the debrief's words: "Charter expresses applicable
expectations and required kinds of authority. The organisational domain
establishes who holds that authority and within which limits. Operational
coordination allocates work within undertakings. Collaborative execution
concerns actors undertaking and performing that work."

Where the lines fall:

- **Standing responsibility and allocation.** Standing responsibilities and
  accountabilities are this domain's. Allocating individual pieces of work
  within an undertaking is operational coordination's. The two meet: see
  [with operational coordination](#with-operational-coordination-accountability-and-authority).
- **Technical permissions.** Excluded from this domain. Which domain, if any,
  establishes them is open
  ([DA-04](./questions.md#da-04-the-charter-domain-work-definition-and-governance)).
  Technical permission is one of six things that the direction of
  11 December keeps apart, with guidance, obligations, decision authority,
  delegated discretion and mechanical enforcement
  ([contextual governance](./contextual-governance.md#six-things-kept-apart)).
  This domain answers for decision authority and its delegation.
- **How far to go now.** The [brief of 2026-12-01](../../context/architect-brief-2026-12-01-design-handbook.md)
  said not to "design the future organisational intelligence capability".
  The debrief keeps "broader organisational intelligence, personnel
  management and organisational design" outside the present scope, and asks
  for an initial capability "proportionate to the needs of governed
  collaboration" ([DA-05](./questions.md#da-05-the-organisational-domain-and-the-deferred-capability)).

Still open:

- **Roles.** Charter holds "roles as requested by reusable work definitions";
  this domain says who holds a role. What binds one to the other is open
  ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)).

## Ubiquitous language

Meanings are in the [glossary](../../context/glossary.md) only. The debrief
names the conceptual vocabulary: "Actor, organisational capability, role,
role holder, responsibility, accountability, ownership, decision authority,
delegation, consultation, referral and escalation." Most of it is named and
not yet defined; this page does not define it. "The Chain of Accountability
provides a conceptual reference. RACI, RAPID and comparable approaches may
provide useful realisations without constituting mandatory representations."

| Concept | Standing | In the glossary |
|---|---|---|
| Chain of Accountability | The Architect's published model; a conceptual reference | [Chain of Accountability](../../context/glossary.md#domains-of-the-problem-space); the [correlation](./chain-of-accountability.md) |
| Human in Charge | Founding principle | [Human in Charge](../../context/glossary.md#authority-and-architectural-knowledge) |
| Architect | The role in Wayfinder's own governance | [Architect](../../context/glossary.md#authority-and-architectural-knowledge) |
| Actor | Named in the debrief (9 December) | Named, not defined |
| Role, role holder | Named in the handover and the debrief | Named, not defined |
| Responsibility, accountability, ownership | Named in the handover | Named, not defined |
| Decision right, decision authority | Named in the handover | Named, not defined. [Domain language](../domain-language.md#words-with-more-than-one-sense) lists four senses of "authority". |
| Delegation | Named in the handover | Named, not defined; five senses are listed on [domain language](../domain-language.md#words-with-more-than-one-sense) |
| Escalation, consultation, referral | Named in the handover and the debrief | Named, not defined |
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

*Direction, 9 December 2026* ([debrief](../../context/architect-direction-2026-12-09-organisational-domain.md#responsibilities)). No
representation, store or component is implied:

- "Establish and communicate standing responsibilities and accountabilities."
- "Identify applicable decision authorities."
- "Express the scope and limitations of delegated authority."
- "Identify decisions reserved to human authority holders."
- "Establish consultation, referral and escalation relationships."
- "Communicate relevant changes to responsibility and authority."

Decisions it concerns: allocations of responsibility and accountability;
delegations; the answers to escalations. These decisions are made by people
who hold authority. The domain is where they are established and can be
known; it does not make them.

Relevant expectations: Human in Charge and
[INV-12](../invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step);
[INV-13](../invariants.md#inv-13-distribution-confers-no-authority); the
[Airlock Problem](../assurance.md#the-airlock-problem), where consent is asked
without an intelligible choice. No new expectation is proposed.

## Collaboration guarantees

*Direction, 9 December 2026.* "Participants should be able to establish:

- Who is entitled to make a relevant decision.
- Whether their own delegated authority covers that decision.
- Which decisions require consultation or referral.
- Who is accountable for a relevant concern.
- Whether an authority or responsibility allocation has materially changed."

Two conditions hold across all five:

- "Uncertainty concerning authority must remain distinguishable from the
  absence of authority." A participant who cannot tell who may decide is in a
  different position from one who knows that nobody may. **Proposed here**,
  as a reading: an answer to "who may decide?" can therefore be a holder, "no
  one", or "not established", and the third must not be reported as either
  of the others.
- "Technical permission, competency, assignment and operational autonomy do
  not independently confer legitimate decision authority."

These are guarantees of meaning between domains, not service-level promises.
The [Charter domain](./charter-domain.md) relies on the first and third when a
practice names a kind of authority, for example who may accept a deviation
([DA-27](./questions.md#da-27-waiving-obligations-and-recording-deviations)).

## Realisation considerations

*Direction, 9 December 2026.* "The domain does not require a dedicated
organisational management service. Responsibilities and authority may be
established through organisational policies, responsibility matrices,
external management systems, explicit human decisions or lightweight
contextual configuration. The initial capability should be proportionate to
the needs of governed collaboration. Broader organisational intelligence,
personnel management and organisational design remain outside the present
scope."

This is the principle of the
[architectural approach](../../handbook/evolutionary-assessment.md#a-capability-need-not-mean-new-software)
applied to one domain: a needed capability need not mean new software. The
[capabilities and realisations](./capabilities-and-realisations.md#organisational-domain)
page cites such realisations in Wayfinder's own records, each for a narrow
case.

## Evidence that bears on it

Research evidence, not guidance. It shows what happens when the guarantees
above are not met in existing implementations; it designs nothing.

- **No named authority to accept a deviation.** Operation Crime Scene found
  that Charter's doctrine names no severity and, for most rules, no authority
  to accept a deviation (E3), and that in Core the authority to accept a
  deviation is "a baseline file that the implementing agent edits under a
  meta-gate" ([synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md), sections 1 and 9).
  This is the guarantee "who is entitled to make a relevant decision" left
  unanswered.
- **Technical permission as the operating model.** In Charter, the account
  that merges every pull request can always bypass the one required check:
  14 of about 243 merges did, 2 ended red, none since 13 November (E4, U2
  after review). The synthesis calls the bypass "the operating model under
  one account" ([synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md), sections 1 and 14).
  Technical permission and the authority to accept a red merge are held by
  the same account.
- **"Preferred" read as "blocking".** The governance text "rarely states
  severity or who may waive" (synthesis, section 8: a participant's reading,
  corroborated as a property of the text, not of how agents read it).

**Proposed here**, as a reading: each is an instance of the conditions of the
debrief, namely that technical permission and assignment do not confer
authority, and that an unestablished authority should be visible as such.
The research does not say this; the reading is this page's. So are two
further readings of the evidence above: that decision authority falls to
whoever holds the technical means (the round-1 review reads it as implicit,
held by the operator; the synthesis keeps both readings), and that nothing
records which of technical permission and authority is being exercised when
the same account holds both.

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
- **Orthogonal to coordination, and collaborating with it.** A plan does not
  say who may approve it, and a lifecycle does not say who is accountable for
  the result. The two domains still work together on accountability and
  authority; see the next section.
- **Participation is not authority.** The
  [four dimensions](../../plans/charter-composition/participation-and-authority.md#four-things-kept-apart)
  the Architect set out on 5 December 2026 belong to this domain: the
  authority holder's involvement, the extent of delegated decision authority,
  operational autonomy, and representation. "Neither operational independence
  nor close supervision determines the extent of legitimate decision
  authority."
- **Communicating a decision is not making it.** An agent may relay a human's
  established decision. The relayed decision stays the human's.

## With operational coordination: accountability and authority

*Direction, 11 December 2026:* "Organisational and coordination domains
collaborate on accountability and authority; UK-57, UK-60 and UK-64 remain
open." The division of labour stands: this domain says who holds authority,
who answers for a concern and what has been delegated; coordination allocates
work and accommodates authorised decisions
([contextual governance](./contextual-governance.md#three-responsibilities-kept-apart)).
The collaboration is where the two answers have to fit together: coordination
allocates within what has been delegated, and this domain can only say who
answers for work in the light of how the work was allocated.

The same direction asks that responsibility, accountability, allocation,
participation, decision authority and actual attempts be distinguished, and
observes that joint work, two-person controls and offered work challenge a
universal single-responsible-individual assumption. **Proposed here**, as a
reading:

| Kept apart | Whose answer, mainly | In one sentence |
|---|---|---|
| Responsibility | This domain, for standing responsibility; coordination, for a piece of work | Who is to do, or see to, something. |
| Accountability | This domain | Who answers for it, which may be someone else. |
| Allocation | Operational coordination | How a piece of work came to someone: given, offered and taken, or noticed and done. |
| Participation | Collaborative execution | Who took part, in what capacity. |
| Decision authority | This domain | Who may decide a matter, and within which limits. |
| Actual attempts | Collaborative execution | Who actually carried the work out, on which occasion. |

Open, and not answered here:

- **Who answers for an Undertaking** as a whole, and whether delegating
  coordination or work leaves that answerability where it was
  ([UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking)).
- **How governance fails**, and who may relax what was made binding
  ([UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation)).
- **Jointly held and self-selected work**: whether the responsible party for
  a Work Package may be a group, and how a deliberate two-person control or
  work nobody was given is described
  ([UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)).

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

- How this relates to the deferred organisational intelligence capability ([DA-05](./questions.md#da-05-the-organisational-domain-and-the-deferred-capability)). *Reading (this page):* largely settled by the debrief's direction of no dedicated service, a proportionate initial capability, and organisational intelligence outside the present scope. What "proportionate" requires first is open.
- Which domain, if any, establishes technical access permissions, now that this one excludes them ([DA-04](./questions.md#da-04-the-charter-domain-work-definition-and-governance)).
- How "not established" is told apart from "no one" in practice, so that uncertainty concerning authority stays distinguishable from its absence.
- How a role requested by a work definition is bound to a holder ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)).
- Accountability and authority shared with coordination: [UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking), [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation) and [UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work), set out [above](#with-operational-coordination-accountability-and-authority).
- Whether the three Chain of Accountability relationships are this domain's
  vocabulary or only an illustration, like RACI and RAPID ([DA-11](./questions.md#da-11-value-realisation)).
- Existing open decisions that touch it:
  [D-12](../../plans/open-decisions.md#d-12-approval-granularity-delegation-and-page-status),
  [D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter) and
  [D-15](../../plans/open-decisions.md#d-15-human-participants-and-execution-providers).
- The three [questions for later consideration](../../plans/charter-composition/participation-and-authority.md#questions-for-later-consideration)
  on recognisable modes, representation in records and delegation scope.

## Traceability

- [Debrief of 9 December 2026](../../context/architect-direction-2026-12-09-organisational-domain.md): purpose, classification, responsibilities, vocabulary, boundaries, guarantees and realisation considerations. The page was called "Organisational domain" until then; its address is unchanged. Before it, the page read a standing allocation of responsibility and an assignment within one undertaking as possibly different things; the debrief drew the line.
- [Reconciliation commission of 11 December 2026](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#governance-and-authority): the collaboration with coordination on accountability and authority, the six distinctions, and the distinctions among responsibility, allocation, participation and attempts ([Work Packages and attempts](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#work-packages-and-attempts)).
- [Handover](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 3.6, 3.7 and 4.
- The Architect's [clarification on participants and authority](../../context/architect-interview-2026-12-04-wayfinder-charter.md#clarification-on-participants-and-authority-2026-12-05), 2026-12-05.
- The clarification of 2026-12-01 that the organisation's own structure is outside Charter ([coordination semantics](../coordination-semantics.md#recursive-composition)).
- [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md): Wayfinder's own allocation of architectural authority.
- Evidence, not guidance: the [Operation Crime Scene synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/crime-scene/00-synthesis.md), sections 1, 8, 9 and 14.
- Evidence, not guidance: Operation Rosetta's [report R9](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r9-organisational-intelligence-boundary.md) on where organisational structure, roles and authority are represented in the existing Charter ecosystem.
