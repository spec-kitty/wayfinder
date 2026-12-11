---
title: Reconciliation with the earlier decomposition
description: A reconciliation record - how the domain view relates to the subdomains of 2026-11-29 and earlier confirmed terms, with the current meaning of each.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, domain-architecture, reconciliation]
audience:
  - profile: architect
    guidance_text: Check each reading against what you meant. The rows marked as a reading are interpretations, not your words.
  - profile: kitty-maintainer
    guidance_text: See which earlier names still apply and which have moved, before relying on an older page.
related:
  - research
  - architecture/domain
  - research/founding-solution-architecture/domain-decomposition
  - research/founding-solution-architecture/domain-language
  - context/architect-direction-2026-12-07-operation-cartography
  - context/strategic-domain-proposal
  - plans/strategic-design-conflicts
---

# Reconciliation with the earlier decomposition

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> the hub states the domains directly; the earlier decomposition it compares
> with is in the [founding solution
> architecture](../founding-solution-architecture/README.md) record. Only this
> note, the frontmatter and link targets have changed, and the pages it links
> to have been rewritten since.

This page is a reconciliation record. It relates the
[domain view](../../architecture/domain/README.md) to what Wayfinder held before it: the ten
candidate subdomains of the
[proposal of 2026-11-29](../../context/strategic-domain-proposal.md) and the
terms the Architect confirmed on 29 and 30 November. For each, it says what
was kept, refined, moved or left open, and gives the current understanding.

*View: domain decomposition.*

The current description of the domains is on the [domain pages](../../architecture/domain/README.md);
read this page to see how it was reached. Earlier wordings are kept in their
source records and named here with their dates. They are history, not
current alternatives. How the design of 11 December 2026 relates to earlier
pages is recorded separately, on the
[Untangled Kitty reconciliation](../untangled-kitty/untangled-kitty-reconciliation.md).

The rule that governs it comes from the
[handover](../../context/architect-direction-2026-12-07-operation-cartography.md):
"The latest explicit Architect directions take precedence over conflicting
exploratory positions. Preserve historical provenance." A row marked
**Reading** is the preparing agent's interpretation of how two sources fit.
It decides nothing.

## The ten candidate subdomains

| Candidate subdomain (2026-11-29) | Outcome | In the current domain view |
|---|---|---|
| Work coordination | **Refined** | Two coordination concerns, strategic and operational. The proposal's primary concepts for Work coordination (Mission, state, transition, dependency) concern committed pursuit, so they sit with [operational coordination](../../architecture/domain/operational-coordination.md). [Strategic coordination](../../architecture/domain/strategic-coordination.md) has no counterpart in the proposal. **Confirmed** (7 December): the two "collectively cover and extend the earlier Work coordination concern"; whether that warrants replacing the earlier decomposition is open ([DA-02](./questions.md#da-02-strategic-and-operational-coordination-and-work-coordination)). |
| Work definition | **Refined and partly relocated** | Lifecycles, activities and reusable definitions of how work is conducted are concerns of the [Charter domain](../../architecture/domain/charter-domain.md): the handover lists "Mission types, lifecycle definitions, guards and assets" there. **Objective** moves: it "belongs conceptually with strategic intent and coordination", and operational coordination consumes it in committed Undertakings; semantic ownership and persistence are not settled ([DA-03](./questions.md#da-03-where-objective-sits)). |
| Governance | **Refined and split** | Which rules, constraints, guards and policies apply is the [Charter domain](../../architecture/domain/charter-domain.md)'s concern. Who is entitled to make a decision is the [organisational domain](../../architecture/domain/organisational-domain.md)'s. **Confirmed** (7 December): decision authority, delegated responsibility and technical access permission are distinct; their precise allocation is open ([DA-04](./questions.md#da-04-the-charter-domain-work-definition-and-governance)). Governance also comes from project, repository, undertaking, coordination and work contexts (direction, 11 December; [contextual governance](../../architecture/domain/contextual-governance.md)). |
| Collaborative execution | **Retained** | [Collaborative execution](../../architecture/domain/collaborative-execution.md). The handover says to "retain and reconcile" it. |
| Work context | **Retained** | [Work context](../../architecture/domain/work-context.md). |
| Operational awareness | **Retained** | [Operational awareness](../../architecture/domain/operational-awareness.md). |
| Information persistence, Message transport, Version management, Execution infrastructure | **Retained, not elaborated** | One page, [generic capabilities](./generic-capabilities.md), kept brief under ruling C-15: "Do not elaborate it merely for completeness." |

The proposal already foresaw part of this: "Governance and work definition are
distinct concerns but may legitimately share a coherent model in Charter."
The Charter domain is consistent with that sentence. What is new is that
authority and its delegation are named as a domain of their own.

## What is new

| Concept | Standing | Note |
|---|---|---|
| Strategic coordination as a distinct concern | **Confirmed** (2026-12-07) | Not in the proposal. Wayfinder's own [strategic direction](../../plans/strategic-direction.md) and roadmap are, in the handover's words, "arguably" a realisation of it. |
| Organisational domain | **Confirmed** as a concern, described as "a fleshed-out representation of the Chain of Accountability"; classified as supporting (2026-12-09) | On 2026-12-01 the Architect placed the organisation's own structure "outside Charter and its packs" ([coordination semantics](../founding-solution-architecture/coordination-semantics.md#recursive-composition)). The handover gives that outside a name. The domain describes concerns a future organisational intelligence capability could serve; it is not that capability, and none is commissioned ([DA-05](./questions.md#da-05-the-organisational-domain-and-the-deferred-capability)). |
| Charter domain | **Candidate** as a domain name | "Charter" also names a logical responsibility and an existing repository. The three senses are kept apart in the [glossary](../../context/glossary.md#domains-of-the-problem-space). |
| Undertaking | **Decision (Architect)** and **Direction** (2026-12-11) | The pursuit of an Objective within an established scope ([baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking)), independent of how it is coordinated ([undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md)). It takes over the commitment that the 7 December wording gave to Mission (below). |
| Mission Proposal, Commissioning | **Candidate** vocabulary | No entity, and no stage, is introduced. Commissioning, allocation and acceptance of work are candidate distinct acts ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)). |

## Terms whose meaning changed

The current understanding is in the second column and in the
[glossary](../../context/glossary.md#coordination). The earlier confirmed
wordings stay in their source records; the third column names them so that a
reader of an older page can see what it meant.

| Term | Current understanding | Earlier confirmed wordings | Open |
|---|---|---|---|
| Goal | "A statement of desired direction." (Confirmed, 7 December.) It may be pursued through one Undertaking or several; no allocation to a Mission Type is needed. | 30 November: "A stated aim … not yet allocated to a Mission type." **Reading:** the two separate definitions of 7 December make Goal and Objective two concepts. | How Goal relates to Project ([UK-07](../untangled-kitty/untangled-kitty-reconciliation.md#uk-07-goal-and-project)) |
| Objective | An intended outcome (direction, 11 December). | 30 November: "What is sought." 7 December: "A more tangible, measurable target to reach." | What "measurable" and "verifiable" mean ([DA-07](./questions.md#da-07-what-measurable-means)) |
| Mission | A useful name for a recognisable coordination arrangement through which an Undertaking may be pursued. Mission and Governed Operation do not divide all arrangements between them (direction, 11 December). | 30 November: "A particular undertaking in pursuit of an objective." 7 December: "An undertaking to which we have committed in pursuit of an Objective." The commitment those wordings carried now belongs to the Undertaking (UKR-01). | Precise definition ([UK-01](../untangled-kitty/untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission)); the founding wording "an intent pursued under an applicable Mission definition" ([DA-09](./questions.md#da-09-mission-type-mission-definition-and-the-founding-wording)) |
| Mission type | Reusable coordination knowledge, not a prerequisite for an Undertaking (direction, 11 December). | 30 November, unchanged on 7 December: "A reusable definition of how an undertaking may be conducted." 7 December response: "a reusable recipe or approach" (UKR-06). | How Mission Type, Mission definition and Charter revisions relate ([DA-09](./questions.md#da-09-mission-type-mission-definition-and-the-founding-wording), [UK-05](../untangled-kitty/untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)) |
| Fulfilment | "A property of the undertaking relative to its objective and applicable acceptance conditions." Termination "is a property of the lifecycle." (Confirmed, 7 December.) Completion, acceptance, incorporation, persistence, publication and retirement are further distinct matters (direction, 11 December). | 30 November: "Whether a Mission or work package achieved its intent." (UKR-18) | Who assesses fulfilment ([DA-10](./questions.md#da-10-who-assesses-fulfilment), [UK-31](../untangled-kitty/untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work)) |

## Concepts that moved or split

| Concept | Where the proposal put it | Where it sits now | Standing |
|---|---|---|---|
| Objective | Work definition | Strategic coordination establishes and revises it; operational coordination pursues it through Undertakings. | Confirmed (DA-03, 7 December) |
| Authority | Governance | Organisational domain (who holds it). Charter may prescribe *that* a decision needs a given authority. Technical permission is not authority. | Confirmed in principle (DA-04); allocation open |
| Delegation | Work coordination (section 2) and Governance (section 3) | Two different things, as [domain language](../founding-solution-architecture/domain-language.md#words-with-more-than-one-sense) records. Delegating *decision rights* is organisational. A Work Package delegating *fulfilment* to a child Mission is operational coordination; whether what it delegates to is better described as a further Undertaking is a reading (UKR-11), and [INV-08](../../architecture/invariants.md#inv-08-delegated-fulfilment-uses-the-same-work-semantics-at-every-level) is unchanged. | Reading |
| Policy, guard | Governance | Charter domain, for applicable governance. The transition guard is a special case of a broader guard concept, and Charter need not own every guard ([DA-17](./questions.md#da-17-the-two-meanings-of-guard)). | Confirmed (7 December); consistent with [INV-02](../../architecture/invariants.md#inv-02-charter-determines-what-applies) |
| Lifecycle | Work definition | Charter domain defines it; operational coordination interprets it (ruling C-25). Not every Undertaking needs a defined lifecycle. | Confirmed earlier; the last sentence follows the direction of 11 December |
| Assignment | Collaborative execution | Commissioning, allocation and acceptance of work are candidate distinct acts. Standing organisational responsibility, allocation within an Undertaking and a participant's acceptance of work are distinguished, and how they cooperate is to be investigated. | Confirmed as distinctions (DA-08, DA-12); semantics open |
| Roles | Not placed | Charter holds "Roles as requested by reusable work definitions". The organisational domain says who holds a role. | Candidate; binding is open ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)) |

## What stays as it was

- The three architectural views and their separation
  ([ADR-0003](../../adr/0003-wayfinder-scope-authority-and-views.md)).
- The seven logical responsibilities, and the
  [domain-to-responsibility mapping](../founding-solution-architecture/domain-responsibility-mapping.md),
  which still shows the proposal's arrows. No source maps strategic
  coordination or the organisational domain to a logical responsibility. The
  handover says only that "The Mission Engine is principally concerned with
  operational coordination."
- The [Mission Coordination](../founding-solution-architecture/contexts/mission-coordination.md) candidate
  canvas. It is not to be equated with all of operational coordination
  without further assessment
  ([DA-16](./questions.md#da-16-the-canvas-and-operational-coordination)).
- Every accepted decision record, quality attribute, invariant and acceptance
  scenario. None is changed by this reconciliation.
- The exploratory terms Workspace, Contribution and Consolidation, which stay
  exploratory.

## Unresolved

- **Domain or subdomain.** Ruling C-22 says "Use subdomain consistently" for
  a subdivision of collaborative work coordination; the handover says
  "organisational domain" and "Charter domain". The Architect's answer:
  retain the distinction between domain and subdomain; C-22 is not shown to
  be superseded; no terminology migration is commissioned
  ([DA-01](./questions.md#da-01-domain-or-subdomain)). These pages keep the
  handover's names meanwhile.
- **Classifications.** The proposal classifies its subdomains as Core,
  Supporting or Generic capability. Classification is deferred until the
  capability and interaction studies give enough context, except that the
  organisational and accountability domain is classified as supporting
  ([DA-06](./questions.md#da-06-classifying-the-domains); direction of
  2026-12-09).
- **Two tables, two lists.** The differences between the proposal's sections 2
  and 3, recorded on [domain decomposition](../founding-solution-architecture/domain-decomposition.md#what-the-proposal-leaves-open),
  are not resolved.
- **"Operational coordination" has an earlier use.** The Architect's
  [direction of 2026-12-01](../../context/architect-direction-2026-12-01-coherence.md)
  uses the phrase for organising and executing the ecosystem's own work, kept
  in each component's tracker. That is one instance of the domain concern, not
  a second meaning; [domain language](../founding-solution-architecture/domain-language.md#words-with-more-than-one-sense)
  records both uses.
- **Where the pages live.** The handover's illustrative structure puts the
  decomposition and domain language pages inside `architecture/domain/`. They
  stay where they are for now, so that published links keep working, and the
  organisation is to be reconsidered after semantic reconciliation
  ([DA-15](./questions.md#da-15-relocating-the-existing-pages)).
