---
title: Strategic domain decomposition
description: The candidate problem-space decomposition of collaborative work coordination, with three architectural views, candidate subdomains and classifications, proposed 2026-11-29.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Explanation
tags: [strategic-design, domain-decomposition, candidate, intended-architecture]
related:
  - context/strategic-domain-proposal
  - architecture/domain-language
  - architecture/domain-responsibility-mapping
  - architecture/logical-architecture
  - architecture/contexts
  - ref: plans/strategic-design-conflicts
    note: The Architect's rulings applied here, and the uncertainties that remain.
  - ref: plans/design-sessions
    note: The discussion companion for the Architect and Kira's design sessions.
sidebar:
  order: 1
---

# Strategic domain decomposition

> [!NOTE]
> **Perspective: intended architecture, proposed.** Transcribes sections 1 to 3 of
> the Architect and Kira's
> [strategic domain decomposition proposal](../context/strategic-domain-proposal.md)
> of 29 November 2026, "Draft — not ratified", an architectural design proposal
> ([source records](../context/founding-sources.md#architectural-design-proposals)).
> Every subdomain, classification and boundary here is a **candidate**. Nothing on this page is decided, and it
> supersedes no accepted decision. The page is `draft`. It becomes approved only by
> its own approval marker
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §2).
> Quoted text is the proposal's, word for word; the prose around it is this page's.

**Words.** This page uses the terms the Architect ruled on 2026-11-29
([response](../context/architect-response-2026-11-29-strategic-design.md),
section 3). The three are **architectural views** (C-01); the proposal calls
them "perspectives", a word this site keeps for the governance meaning of
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §4.
The subdivisions of collaborative work coordination are **subdomains** (C-22);
the proposal also calls them "domains". What they describe in the problem space
are **domain concerns**, distinct from logical solution responsibilities (C-19).
Quotations keep the proposal's words.

## Three architectural views (proposal §1)

The proposal, section 1, "Purpose and perspectives":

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
| Logical architecture (solution space) | [Logical architecture](./logical-architecture.md): the seven logical responsibilities, unchanged. |
| Traceability between the views | [Domain-to-responsibility mapping](./domain-responsibility-mapping.md), illustrative. |

The proposal names its reference and the techniques beside it:

> Reference: [DDD Crew Bounded Context Canvas](https://github.com/ddd-crew/bounded-context-canvas).
> Adapt its purpose, strategic classification, domain roles, communication,
> terminology, business rules, assumptions, verification metrics and open
> questions. Core Domain Charts and Domain Message Flow Modelling are
> complementary techniques.

## Candidate subdomain map

The proposal, section 2. The table is quoted exactly; its column "Candidate
domain" names the candidate subdomains.

The overarching domain is **collaborative work coordination**.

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

Git, CLI, harnesses, event buses and services are solution mechanisms; software
development is an application domain. None is intrinsic to collaborative work
coordination.

**What is not intrinsic**, as the proposal lists it:

- Git
- CLI
- harnesses
- event buses
- services
- software development, which the proposal calls "an application domain"

The classifications Core, Supporting and Generic capability are candidates. The
proposal gives them no definitions.

## Candidate subdomains and their domain concerns

The proposal, section 3. The proposal's heading is "Candidate domain
responsibilities"; this page says "domain concerns", because the entries
describe the problem space and are not logical solution responsibilities
(C-19), and "subdomain" for the subdivisions (C-22). The table is quoted exactly; its column "Domain" names the candidate
subdomains. The seven logical responsibilities are on
[logical architecture](./logical-architecture.md).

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

## What the proposal leaves open

These are recorded as found. This page does not choose between them. Those that
expose a semantic choice are in the
[discussion companion](../plans/design-sessions.md); the
[account of remaining uncertainties](../plans/strategic-design-conflicts.md)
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
