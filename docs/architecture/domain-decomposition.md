---
title: Strategic domain decomposition
description: The candidate problem-space decomposition of collaborative work coordination, its three views, candidate domains and their classifications, as proposed on 2026-11-29.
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
    note: Conflicts between this proposal and existing pages, for the Architect.
  - ref: plans/design-sessions
    note: The questions for the Architect and Kira's design sessions.
sidebar:
  order: 1
---

# Strategic domain decomposition

> [!NOTE]
> **Perspective: intended architecture, proposed.** Transcribes sections 1 to 3 of
> the Architect and Kira's
> [strategic domain decomposition proposal](../context/strategic-domain-proposal.md)
> of 29 November 2026, "Draft — not ratified". Every domain, classification and
> boundary here is a **candidate**. Nothing on this page is decided, and it
> supersedes no accepted decision. The page is `draft`. It becomes approved only by
> its own approval marker
> ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §2).
> Quoted text is the proposal's, word for word; the prose around it is this page's.

The proposal's own words for these three are "three traceable perspectives". On
this site "perspective" already names what a page describes (approved current
architecture, intended architecture, observed implementation:
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §4).
This page keeps the proposal's word in headings that transcribe it, and calls
the three **views** only in its own connective prose. Which word the repository
keeps is conflict
[C-01](../plans/strategic-design-conflicts.md#c-01-perspective-names-two-different-triples).

## Three perspectives (proposal §1)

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

Where each view lives on this site:

| View | Page |
|---|---|
| Domain decomposition (problem space) | This page; the concepts each candidate domain names are on [domain language](./domain-language.md). |
| Bounded contexts (semantic boundaries) | The [bounded contexts](./contexts/README.md) hub and its one worked candidate example, [Mission Coordination](./contexts/mission-coordination.md). |
| Logical architecture (solution space) | [Logical architecture](./logical-architecture.md): the seven logical responsibilities, unchanged. |
| Traceability between the views | [Domain-to-responsibility mapping](./domain-responsibility-mapping.md), illustrative. |

The proposal names its reference and the techniques beside it:

> Reference: [DDD Crew Bounded Context Canvas](https://github.com/ddd-crew/bounded-context-canvas).
> Adapt its purpose, strategic classification, domain roles, communication,
> terminology, business rules, assumptions, verification metrics and open
> questions. Core Domain Charts and Domain Message Flow Modelling are
> complementary techniques.

## Candidate domain map

The proposal, section 2. The table is quoted exactly.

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

## Candidate domain responsibilities

The proposal, section 3. The heading and the table are quoted exactly. The word
"responsibilities" here is the proposal's, and it is not the seven logical
responsibilities of the [logical architecture](./logical-architecture.md).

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

Which concept the proposal places in which candidate domain, and which of those
concepts the glossary defines, is on [domain language](./domain-language.md).

## What the proposal leaves inconsistent

These are recorded as found. This page does not choose between them; each is
listed for the Architect on the [conflicts page](../plans/strategic-design-conflicts.md),
and the questions they raise are on the [design sessions](../plans/design-sessions.md)
page.

- **"Domain" and "subdomain".** Section 2 calls the rows "Candidate domain".
  Section 3 calls the same rows "candidate subdomains". Both words are kept here
  as the proposal uses them.
- **Two tables, two lists.** For each of the six candidate domains in section 3,
  the "Concern" of section 2 and the "Primary concepts" of section 3 differ. For
  example, Work coordination has the concern "Progression, dependencies,
  delegation" and the primary concepts "Mission, state, transition, dependency";
  Governance has "Authority, constraints, permissions" and "Authority, policy,
  guard, delegation".
- **Delegation in two places.** "Delegation" is a concern of Work coordination
  (section 2) and a primary concept of Governance (section 3).
- **Four candidate domains in one table only.** The four Generic capability
  domains appear in section 2 and not in section 3, and not in the
  [mapping](./domain-responsibility-mapping.md).
- **"Responsibilities" twice.** Section 3's heading uses "responsibilities" for
  domains; the logical architecture uses it for the seven logical responsibilities.
