---
title: Reconciliation with the earlier decomposition
description: How the domain view of 2026-12-07 relates to the ten candidate subdomains of 2026-11-29 and to earlier confirmed terms - what is retained, refined, relocated and unresolved.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, reconciliation, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Check each reading against what you meant. The rows marked as a reading are interpretations, not your words.
  - profile: kitty-maintainer
    guidance_text: See which earlier names still apply and which have moved, before relying on an older page.
related:
  - architecture/domain
  - architecture/domain-decomposition
  - architecture/domain-language
  - context/architect-direction-2026-12-07-operation-cartography
  - context/strategic-domain-proposal
  - plans/strategic-design-conflicts
sidebar:
  order: 1
---

# Reconciliation with the earlier decomposition

This page relates the [domain view](./README.md) of 7 December 2026 to what
Wayfinder already held: the ten candidate subdomains of the
[proposal of 2026-11-29](../../context/strategic-domain-proposal.md), the
terms the Architect confirmed on 29 and 30 November, and the directions of 1
and 5 December.

*View: domain decomposition.*

Two rules from the
[handover](../../context/architect-direction-2026-12-07-operation-cartography.md)
govern it: "The latest explicit Architect directions take precedence over
conflicting exploratory positions. Preserve historical provenance." So an
earlier statement is never rewritten in its source record. Where a later
statement changes it, the row says which statement and when.

A row marked **Reading** is the preparing agent's interpretation of how two
sources fit. It is offered for the Architect's judgement and decides nothing.

## The ten candidate subdomains

| Candidate subdomain (2026-11-29) | Outcome | In the view of 2026-12-07 |
|---|---|---|
| Work coordination | **Refined** | The handover confirms two coordination concerns, strategic and operational. The proposal's primary concepts for Work coordination (Mission, state, transition, dependency) all concern committed undertakings, so they sit with [operational coordination](./operational-coordination.md). [Strategic coordination](./strategic-coordination.md) has no counterpart in the proposal. **Reading:** the two together cover and extend Work coordination ([DA-02](./questions.md#da-02-strategic-and-operational-coordination-and-work-coordination)). |
| Work definition | **Refined and partly relocated** | Lifecycles, activities and reusable definitions of how work is conducted are concerns of the [Charter domain](./charter-domain.md): the handover lists "Mission types, lifecycle definitions, guards and assets" there. **Objective** moves: the handover places "Establishing and revising Goals and Objectives" with strategic coordination ([DA-03](./questions.md#da-03-where-objective-sits)). |
| Governance | **Refined and split** | "Under what conditions may work proceed?" has two parts in the handover. Which rules, constraints, guards and policies apply is the [Charter domain](./charter-domain.md)'s concern. Who holds authority, and which decisions may be delegated, is the [organisational domain](./organisational-domain.md)'s. **Reading:** the proposal's "Authority" and "delegation" go to the organisational domain; "policy" and "guard" go to Charter; "permissions" is unresolved ([DA-04](./questions.md#da-04-the-charter-domain-work-definition-and-governance)). |
| Collaborative execution | **Retained** | [Collaborative execution](./collaborative-execution.md). The handover says to "retain and reconcile" it. |
| Work context | **Retained** | [Work context](./work-context.md). |
| Operational awareness | **Retained** | [Operational awareness](./operational-awareness.md). |
| Information persistence, Message transport, Version management, Execution infrastructure | **Retained, not elaborated** | One page, [generic capabilities](./generic-capabilities.md), kept brief under ruling C-15: "Do not elaborate it merely for completeness." |

The proposal already foresaw part of this: "Governance and work definition are
distinct concerns but may legitimately share a coherent model in Charter."
The handover's Charter domain is consistent with that sentence. What is new is
that authority and its delegation are named as a domain of their own.

## What is new

| Concept | Standing | Note |
|---|---|---|
| Strategic coordination as a distinct concern | **Confirmed** (2026-12-07) | Not in the proposal. Wayfinder's own [strategic direction](../../plans/strategic-direction.md) and roadmap are, in the handover's words, "arguably" a realisation of it. |
| Organisational domain | **Confirmed** as a concern, described as "a fleshed-out representation of the Chain of Accountability" | On 2026-12-01 the Architect placed the organisation's own structure "outside Charter and its packs" ([coordination semantics](../coordination-semantics.md#recursive-composition)). The handover gives that outside a name. How it relates to the "future organisational intelligence capability", which the [brief of 2026-12-01](../../context/architect-brief-2026-12-01-design-handbook.md) said not to design, is open ([DA-05](./questions.md#da-05-the-organisational-domain-and-the-deferred-capability)). |
| Charter domain | **Candidate** as a domain name | "Charter" has so far named a logical responsibility and an existing repository. The handover speaks of the "Charter domain" as a problem-space concern. The three senses are kept apart in the [glossary](../../context/glossary.md#domains-of-the-problem-space). |
| Mission Proposal, Commissioning | **Candidate** vocabulary | No entity, and no stage, is introduced. |

## Terms whose meaning changed

The earlier wording stays in its source record. The
[glossary](../../context/glossary.md#coordination) now gives the latest
confirmed wording and names the earlier one.

| Term | Earlier (confirmed 2026-11-30) | Now (confirmed 2026-12-07) | What that settles, and what it does not |
|---|---|---|---|
| Goal | "A stated aim … not yet allocated to a Mission type." | "A statement of desired direction." | **Reading:** two separate confirmed definitions answer the glossary's open point of whether goal and objective are one concept: they are two. |
| Objective | "What is sought." | "A more tangible, measurable target to reach." | "Measurability need not imply numerical measurement" is "a design interpretation to preserve for discussion" ([DA-07](./questions.md#da-07-what-measurable-means)). |
| Mission | "A particular undertaking in pursuit of an objective." | "An undertaking to which we have committed in pursuit of an Objective." | Adds commitment: "A Mission comes into existence through commitment to pursuing its objective, not merely through considering possible work." **Reading, left open:** this may also bear on the founding wording "an intent pursued under an applicable Mission definition", since an intent that is only considered is not yet a Mission ([DA-09](./questions.md#da-09-mission-type-mission-definition-and-the-founding-wording)). |
| Mission type | "A reusable definition of how an undertaking may be conducted." | Unchanged. | How "Mission type" and "Mission definition" relate stays open. |
| Fulfilment | "Whether a Mission or work package achieved its intent." | "A property of the undertaking relative to its objective and applicable acceptance conditions." Termination "is a property of the lifecycle." | Names what fulfilment is measured against. Who assesses it stays open ([DA-10](./questions.md#da-10-who-assesses-fulfilment)). |

*Added 2026-12-11.* The Architect's direction of 11 December 2026 refines
Mission, Mission type and Fulfilment again. No row above is rewritten. The
later reading is in the
[Untangled Kitty reconciliation](./untangled-kitty-reconciliation.md#discrepancy-register)
(UKR-01, UKR-06 and UKR-18) and in the glossary entries, which keep the
wordings above with their dates.

## Concepts that moved or split

| Concept | Where the proposal put it | Where it sits now | Standing |
|---|---|---|---|
| Objective | Work definition | Strategic coordination establishes and revises it; operational coordination pursues it. | Reading of the handover, section 3.4 |
| Authority | Governance | Organisational domain (who holds it). Charter may prescribe *that* a decision needs a given authority. | Candidate: the handover's "candidate collaboration distinction", section 3.7 |
| Delegation | Work coordination (section 2) and Governance (section 3) | Two different things, as [domain language](../domain-language.md#words-with-more-than-one-sense) already recorded. Delegating *decision rights* is organisational. A work package delegating *fulfilment* to a child Mission is operational coordination. | Reading |
| Policy, guard | Governance | Charter domain. | Consistent with [INV-02](../invariants.md#inv-02-charter-determines-what-applies) |
| Lifecycle | Work definition | Charter domain defines it; operational coordination interprets it for a running Mission (ruling C-25, unchanged). | Confirmed earlier |
| Assignment | Collaborative execution | Named in both operational coordination ("Coordination of assignments and execution requests") and collaborative execution (incoming "Assignments"). The line between coordinating an assignment and receiving one is not drawn. | Open ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)) |
| Roles | Not placed | Charter holds "Roles as requested by reusable work definitions". The organisational domain says who holds a role. | Candidate; binding is open ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)) |

## What stays exactly as it was

- The three architectural views and their separation
  ([ADR-0003](../../adr/0003-wayfinder-scope-authority-and-views.md)).
- The seven logical responsibilities, and the
  [domain-to-responsibility mapping](../domain-responsibility-mapping.md),
  which still shows the proposal's arrows. It is not redrawn for the new view:
  no source maps strategic coordination or the organisational domain to a
  logical responsibility. The handover says only that "The Mission Engine is
  principally concerned with operational coordination."
- The [Mission Coordination](../contexts/mission-coordination.md) candidate
  canvas ([DA-16](./questions.md#da-16-the-canvas-and-operational-coordination)).
- Every accepted decision record, quality attribute, invariant and acceptance
  scenario. None is changed, and none is added.
- The exploratory terms Workspace, Contribution and Consolidation, which stay
  exploratory.

## Unresolved

- **A word.** Ruling C-22 says "Use subdomain consistently" for a subdivision
  of collaborative work coordination. The handover says "organisational
  domain" and "Charter domain". These pages use the handover's names and call
  the set "domains", pending [DA-01](./questions.md#da-01-domain-or-subdomain).
- **Classifications.** The proposal classifies its subdomains as Core,
  Supporting or Generic capability. The handover classifies nothing, and these
  pages propose no classification
  ([DA-06](./questions.md#da-06-classifying-the-domains)). *Updated 2026-12-09:*
  the organisational and accountability domain is classified as supporting by
  direction (DA-06); the others remain unclassified.
- **Two tables, two lists.** The differences between the proposal's sections 2
  and 3, recorded on [domain decomposition](../domain-decomposition.md#what-the-proposal-leaves-open),
  are not resolved by the handover.
- **"Operational coordination" has an earlier use.** The Architect's
  [direction of 2026-12-01](../../context/architect-direction-2026-12-01-coherence.md)
  uses the phrase for organising and executing the ecosystem's own work, kept
  in each component's tracker. That is one instance of the domain concern, not
  a second meaning; [domain language](../domain-language.md#words-with-more-than-one-sense)
  records both uses.
- **Where the pages live.** The handover's illustrative structure puts the
  decomposition and domain language pages inside `architecture/domain/`. They
  are left where they are, so that published links keep working
  ([DA-15](./questions.md#da-15-relocating-the-existing-pages)).
