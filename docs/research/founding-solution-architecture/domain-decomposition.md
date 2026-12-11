---
title: Strategic domain decomposition
description: The problem-space decomposition of collaborative work coordination into ten candidate subdomains with classifications and concerns, and the three architectural views.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, strategic-design, domain-decomposition]
related:
  - research
  - context/strategic-domain-proposal
  - research/founding-solution-architecture/domain-language
  - research/founding-solution-architecture/domain-responsibility-mapping
  - architecture/logical-architecture
  - research/founding-solution-architecture/contexts
  - ref: plans/strategic-design-conflicts
    note: The Architect's rulings applied here, and the uncertainties that remain.
  - ref: plans/design-sessions
    note: The discussion companion for the Architect and their adviser's design sessions.
---

# Strategic domain decomposition

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [architecture
> overview](../../architecture/README.md); what replaced this page: the
> [domain architecture](../../architecture/domain/README.md). Only this note,
> the frontmatter and link targets have changed, and the pages it links to
> have been rewritten since.

The overarching domain of Spec Kitty is **collaborative work coordination**.
This page divides it into ten candidate subdomains, each with a
classification and a concern, and says how this view relates to the other two.

*View: domain decomposition.*

> [!NOTE]
> **A later view exists.** This page keeps the ten candidate subdomains of the
> proposal of 2026-11-29, as supplied. On 2026-12-07 the Architect and an adviser
> handed over a further structural view, with strategic and operational
> coordination, an organisational domain and a Charter domain. It is on
> [domain architecture](../../architecture/domain/README.md), and how the two relate is in the
> [reconciliation](../cartography/reconciliation.md). Neither view is ratified.

## Candidate subdomain map

| Classification | Candidate domain | Concern |
|---|---|---|
| Core | Work coordination | Progression, dependencies, delegation |
| Core | Work definition | Objectives, lifecycles, activities |
| Core | Governance | Authority, constraints, permissions |
| Core | Collaborative execution | Assignment, collaboration, outcomes |
| Supporting | Work context | Resources, artefacts, knowledge |
| Supporting | Operational awareness | Progress, evidence, intervention |
| Generic capability | Information persistence | Durable information |
| Generic capability | Message transport | Communication infrastructure |
| Generic capability | Version management | Revision management |
| Generic capability | Execution infrastructure | Execution facilities |

The table is quoted exactly from section 2 of the Architect and their adviser's
[strategic domain decomposition proposal](../../context/strategic-domain-proposal.md)
of 2026-11-29; sections 1 to 3 of that proposal are the source of this page.
The proposal says "perspectives" and "domains"; this site says "views" and
"subdomains". Quotations keep the proposal's words.

*Updated 2026-12-09 (outside the quotation):* in the later view, technical
access permissions are excluded from the
[organisational domain](../../architecture/domain/organisational-domain.md) and remain unplaced
([DA-04](../cartography/questions.md#da-04-the-charter-domain-work-definition-and-governance)),
so the "permissions" of the Governance row above have no settled home there.

"Core" in the Classification column is a classification of a subdomain. It is
unrelated to the existing implementation that plans and decision records call
Core. The classifications Core, Supporting and Generic capability are
candidates, and the proposal gives them no definitions.

Git, CLI, harnesses, event buses and services are solution mechanisms.
Software development is, in the proposal's words, "an application domain".
None of these is intrinsic to collaborative work coordination.

## Candidate subdomains and their domain concerns

The proposal, section 3, gives six of the ten a fundamental question and
primary concepts. The table is quoted exactly; its column "Domain" names the
candidate subdomains. The proposal's heading is "Candidate domain
responsibilities". This page says "domain concerns", because the entries
describe the problem space and are not logical solution responsibilities
(ruling C-19). The seven logical responsibilities are on
[logical architecture](../../architecture/logical-architecture.md).

| Domain | Fundamental question | Primary concepts |
|---|---|---|
| Work coordination | How does work progress coherently? | Mission, state, transition, dependency |
| Work definition | What work is to be undertaken? | Objective, lifecycle, task, activity, deliverable |
| Governance | Under what conditions may work proceed? | Authority, policy, guard, delegation |
| Collaborative execution | Who performs the work, and what happened? | Participant, assignment, execution request, outcome |
| Work context | What information and resources are needed? | Artefact, resource, context, reference |
| Operational awareness | What is happening, and where is intervention needed? | Progress, evidence, impediment, observation |

These are candidate subdomains, not established bounded contexts. Governance and
work definition are distinct concerns but may legitimately share a coherent model
in Charter. Classifications and boundaries require architectural review.

Which concept the proposal places in which candidate subdomain, and which of those
concepts the glossary defines, is on [domain language](./domain-language.md).

## Three architectural views (proposal §1)

The proposal, section 1, "Purpose and perspectives", sets this view beside
two others:

> Establish the domains of knowledge and behaviour underlying Spec Kitty before
> elaborating component contracts. The seven logical responsibilities are not
> automatically seven bounded contexts. A domain is not necessarily a component,
> repository or deployable service.
>
> Distinguish three traceable perspectives without imposing a one-to-one
> relationship:
>
> - **Domain decomposition (problem space):** concerns existing independently of
>   implementation.
> - **Bounded contexts (semantic boundaries):** where particular concepts, rules
>   and models apply.
> - **Logical architecture (solution space):** responsibilities fulfilling those
>   concerns.

Where each architectural view lives on this site:

| View | Page |
|---|---|
| Domain decomposition (problem space) | This page; the concepts each candidate subdomain names are on [domain language](./domain-language.md). |
| Bounded contexts (semantic boundaries) | The [bounded contexts](./contexts/README.md) hub and its one worked candidate example, [Mission Coordination](./contexts/mission-coordination.md). |
| Logical architecture (solution space) | [Logical architecture](../../architecture/logical-architecture.md): the seven logical responsibilities, unchanged. |
| Traceability between the views | [Domain-to-responsibility mapping](./domain-responsibility-mapping.md), illustrative. |

The proposal names its reference and the techniques beside it:

> Reference: [DDD Crew Bounded Context Canvas](https://github.com/ddd-crew/bounded-context-canvas).
> Adapt its purpose, strategic classification, domain roles, communication,
> terminology, business rules, assumptions, verification metrics and open
> questions. Core Domain Charts and Domain Message Flow Modelling are
> complementary techniques.

## What the proposal leaves open

These are recorded as found. This page does not choose between them. Those that
expose a semantic choice are in the
[discussion companion](../../plans/design-sessions.md); the
[account of remaining uncertainties](../../plans/strategic-design-conflicts.md)
lists them.

- **Two tables, two lists.** For each of the six candidate subdomains in
  section 3, the "Concern" of section 2 and the "Primary concepts" of section 3
  differ. For example, Work coordination has the concern "Progression,
  dependencies, delegation" and the primary concepts "Mission, state,
  transition, dependency"; Governance has "Authority, constraints, permissions"
  and "Authority, policy, guard, delegation".
- **Delegation in two places.** "Delegation" is a concern of Work coordination
  (section 2) and a primary concept of Governance (section 3).
- **Four candidate subdomains in one table only.** The four Generic capability
  subdomains appear in section 2 and not in section 3. They are deliberately not
  mapped to logical responsibilities at this stage (ruling C-15).

The proposal's use of both "domain" and "subdomain" for the same rows, and of
"responsibilities" in the section 3 heading, is settled in wording by rulings
C-22 and C-19.
