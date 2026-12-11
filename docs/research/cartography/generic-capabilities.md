---
title: Generic capabilities
description: The four generic capability subdomains - information persistence, message transport, version management and execution infrastructure - kept deliberately brief.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, domain-architecture, generic-capabilities]
audience:
  - profile: architect
    guidance_text: Kept short under ruling C-15. Say if the handover's request for a breakdown is meant to lift that ruling.
  - profile: software-engineer
    guidance_text: These are needs any coordinated work has. Git, brokers and runtimes are ways of meeting them, not part of the domain.
related:
  - research
  - architecture/domain
  - research/founding-solution-architecture/domain-decomposition
  - architecture/domain/work-context
  - context/architect-direction-2026-12-07-operation-cartography
---

# Generic capabilities

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> the hub's section on [generic
> capabilities](../../architecture/domain/README.md#generic-capabilities).
> Only this note, the frontmatter and link targets have changed, and the pages
> it links to have been rewritten since.

Four needs that collaborative work coordination has in common with most other
kinds of system: keeping information, carrying messages, managing revisions
and providing somewhere for execution to happen.

*View: domain decomposition.*

Standing: **Retained, not elaborated.** The
[proposal of 2026-11-29](../../context/strategic-domain-proposal.md) lists the
four as Generic capability subdomains and gives them no question and no
primary concepts. The Architect ruled that mapping them "is unnecessary at
this stage. Do not elaborate it merely for completeness" (ruling C-15). The
handover asks only to "retain and reconcile" them. This page follows the
common section order and says "not elaborated" where there is nothing to say.

## Purpose and scope

| Candidate subdomain | Concern (proposal, section 2) |
|---|---|
| Information persistence | Durable information |
| Message transport | Communication infrastructure |
| Version management | Revision management |
| Execution infrastructure | Execution facilities |

They exist independently of implementation in the sense that any coordinated
work needs things remembered, communicated, revised and run. They are generic
because nothing about them is particular to coordinating work.

## Boundaries

| | |
|---|---|
| **Included** | The four concerns above. |
| **Excluded** | Any meaning. What a piece of information means, who may change it and what a message obliges belong to the other domains. "Coordination semantics do not depend on the storage arrangement" ([INV-05](../../architecture/invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement)). |
| **Neighbours** | Every other domain uses them. |

"Git, CLI, harnesses, event buses and services are solution mechanisms", not
part of the domain. Git is the reference workspace provider, a tactical
choice and not a requirement of the Mission domain. Event-mediated execution
is not infrastructure: it prescribes no broker, queue, daemon or scheduler
([coordination semantics](../founding-solution-architecture/coordination-semantics.md#event-mediated-execution)).

## Ubiquitous language

Not elaborated. The proposal names no concepts for these subdomains.

## Roles

Not elaborated.

## Responsibilities

Not elaborated beyond the concerns in the table above. No decision belongs to
these subdomains.

## Incoming events and notifications

Not elaborated. The handover's collaboration catalogue has no row for the
generic capabilities.

## Outgoing events and notifications

Not elaborated.

## Collaboration and decision boundaries

The other domains use these capabilities and are not shaped by them. That is
the whole of the relationship as far as any source states it.

## Examples and scenarios

- **Workplace safety.** A filing cabinet, the internal post, dated revisions
  of the procedure, and a training room.
- **Software.** A repository, a message queue or simply a shared file, version
  control, and a build machine.

## Open questions

- What "messaging" means within Events
  ([D-16](../../plans/open-decisions.md#a-home-for-custody-of-results-and-the-operational-record)).
- Where the event record and artefacts are stored
  ([D-09](../../plans/open-decisions.md#the-default-placement-of-coordination-records)).

No new question is raised.

## Traceability

- [Proposal of 2026-11-29](../../context/strategic-domain-proposal.md), section 2.
- Ruling C-15, in the Architect's [response of 2026-11-29](../../context/architect-response-2026-11-29-strategic-design.md).
- [Domain-to-responsibility mapping](../founding-solution-architecture/domain-responsibility-mapping.md#what-the-mapping-does-not-show).
- [Reconciliation](./reconciliation.md).
