---
okf_version: "0.2"
title: Wayfinder — Architectural Knowledge
description: Root index of Wayfinder, the architectural knowledge base of the Spec Kitty ecosystem, with its status and where to go next.
doc_status: draft
updated: 2026-12-11T00:00:00Z
kind: Hub
agent:
  priority: 1
---

# Wayfinder — Architectural Knowledge

Wayfinder is where the Spec Kitty ecosystem keeps its architecture: what the
system is meant to be, how we intend to get there, and what must stay true
along the way.

Wayfinder works by **Objective & Collaboration-Driven Development (OCDD)**,
its approved principal methodology: shared objectives, explicit collaboration
contracts and contextual governance, with capable actors left discretion over
how an objective is fulfilled ([methodology](./context/methodology.md)).
Wayfinder is both the guiding architectural reference and a living
demonstration of that way of working.

Spec Kitty is a system for coordinating and carrying out work. It lets humans
and artificial intelligence work together towards shared objectives under
explicit governance, in software development and in other domains
([vision](./context/vision.md)).

## The architecture in brief

The problem space is **collaborative work coordination**
([domain architecture](./architecture/domain/README.md)). Strategic
coordination decides what is worth pursuing. Operational coordination
organises the pursuit. The organisational domain says who holds
responsibility and authority, and the Charter domain says which ways of
working apply.

At its centre is the distinction the Architect set on 11 December 2026
([undertakings and coordination](./architecture/domain/undertakings-and-coordination.md)):

- An **Objective** describes an intended outcome.
- An **Undertaking** is the pursuit of an Objective within an established
  scope. It is identifiable and referenceable, and its Objective, scope and
  arrangements may evolve through legitimate operations. It keeps its
  identity whatever arrangement coordinates it, and adding coordination
  structure need not change it.
- How an Undertaking is coordinated varies along independent lines: who
  coordinates, how far ahead it is planned, how it is decomposed, how much
  formality and record it needs. **Mission** and **Governed Operation** are
  useful names for recognisable arrangements, not an exhaustive or
  necessarily mutually exclusive partition. **Mission Types** are reusable coordination knowledge, not
  prerequisites.
- A **Work Package** is a coherent unit of intended work, distinct from any
  attempt to carry it out.
- Traceability is proportionate, governance comes from several contexts, and
  completion, acceptance, incorporation, persistence and publication are
  separate matters.

These distinctions are meanings to keep apart, not a list of things to
build ([modelling restraint](./handbook/design-from-the-problem.md#modelling-restraint)).

**Outstanding architectural decisions.** What is still open is kept as one
[architectural worklist](./plans/open-decisions.md):
who answers for an Undertaking, what the arrangement names imply, which Work
Package properties are shared, who owes each guarantee, how far the
authority of history reaches, and what counts as a governance failure, among
others. The Architect and collaborators continue to explore them. They do
not hold up other work, and a capability assessment may proceed with stated
assumptions
([which findings depend on which open interpretation](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md#findings-that-depend-on-an-unresolved-interpretation)).
The [architecture overview](./architecture/README.md#standing-of-statements)
says how established direction, candidate propositions and acceptance
criteria, open decisions, historical observations and implementation
questions are told apart, and where each lives.

The solution space has seven logical responsibilities. The Mission Engine
coordinates work. Charter determines which guidance and governance apply.
Events records and distributes what happened. Workspace Infrastructure,
Harness Adaptation, Execution Providers and Presentation complete the set
([logical architecture](./architecture/logical-architecture.md)). These are
responsibilities, not repositories, and which component carries which is not
decided
([D-05](./plans/open-decisions.md#left-to-solution-design),
[D-11](./plans/open-decisions.md#left-to-solution-design)). The
candidate invariant
[INV-03](./architecture/invariants.md#inv-03-derived-representations-do-not-compete-with-authoritative-information)
makes the event record authoritative for progression. The direction of 11
December keeps event distribution, durable history, current state,
reconstruction and the assessment of historical evidence against current
circumstances apart, and says a bus or ledger does not by itself establish
completeness; how far the record's authority reaches is open
([UK-10](./plans/open-decisions.md#what-operational-history-is-authoritative-for)).

## Status

Wayfinder is moving from architectural preparation to composing the ecosystem
([strategic direction](./plans/strategic-direction.md)).

- Three decision records are accepted:
  [ADR-0001](./adr/0001-architectural-authority-and-knowledge-lifecycle.md)
  (how approval works),
  [ADR-0003](./adr/0003-wayfinder-scope-authority-and-views.md) (what
  Wayfinder covers) and
  [ADR-0004](./adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
  (who adapts when a consumer and an intended contract differ). ADR-0002 is
  proposed.
- Every other page is a draft until the Architect approves it. Each page
  carries its status in its metadata, and the site shows it.
- The Architect's stated direction applies from the moment it is given. An
  accepted decision record is the durable form that follows
  ([the Architect's answers of 2026-12-01](./context/architect-interview-2026-12-01.md),
  answer 7).
- Direction guides work. It is not approval: a page or record that carries
  it stays a candidate until the approval act of
  [ADR-0001](./adr/0001-architectural-authority-and-knowledge-lifecycle.md)
  §2. Merging, a green check or engineering progress approves nothing.
- Research pages are evidence, not guidance.

Pages do not repeat this.

## How the parts fit together

The methodology is the guiding principle of the work, not a research note
beside it. Objectives are stated. Expectations and boundaries are explicit.
The applicable governance is known. The people and agents doing the work
choose how to do it, and consequential decisions go to the Architect. These
are not steps in an order.

| | What it is | Where |
|---|---|---|
| **Architectural intent** | What the ecosystem is meant to be and which guarantees must hold. | [Vision](./context/vision.md), [Architecture](./architecture/), [Decision records](./adr/) |
| **Domain collaboration** | How the problem domains work together, including how Undertakings are coordinated and how work is carried out. | [Domain architecture](./architecture/domain/README.md) |
| **Collaboration between initiatives** | Wayfinder, Untangled Kitty, Legacy and Switchyard, Hidden Treasure and Common Ground each keep their own objective, authority and lifetime. They are not stages of one lifecycle. | [Methodology](./context/methodology.md#collaboration-between-initiatives) |
| **Progressive learning** | Each undertaking leaves its commission, findings, review and corrections. Later work builds on them, revises the current pages, and keeps the earlier record as history. | [Current understanding and its history](#current-understanding-and-its-history) |
| **Evidence-informed evolution** | What exists is assessed against the intended architecture before anything is retained, adapted, replaced or retired. Evidence informs and challenges the design; it does not become the design. | [Approach and evolutionary assessment](./handbook/evolutionary-assessment.md) |

Applying the methodology here is a living case study. It does not show that
the methodology is generally effective
([OCDD in practice](./context/methodology-in-practice.md)). The table answers
section 8B of the
[supplementary commission of 2026-12-11](./context/architect-direction-2026-12-11-ocdd.md);
the descriptions are this page's reading.

## Current understanding and its history

Wayfinder keeps what is understood now apart from how that understanding was
reached. A reader should not have to reconstruct the history to understand
the current architecture, and the history stays available for anyone who
needs it.

```mermaid
flowchart LR
    S["Source records<br/>commissions, directions, debriefs"] --> R["Reconciliation records<br/>what changed and why"]
    V["Reviews and research<br/>evidence and challenge"] --> R
    R --> C["Current pages<br/>vision, methodology, architecture, handbook"]
    C --> Q["Open questions<br/>for the Architect"]
    Q --> D["Decisions<br/>directions and ADRs"]
    D --> S
```

| To read | What it holds | Where |
|---|---|---|
| **Current understanding** | The architecture as now understood, each statement with its standing. Pages are rewritten when understanding changes; a short line says how it changed. | [Vision](./context/vision.md), [Methodology](./context/methodology.md), [Architecture](./architecture/README.md), [Glossary](./context/glossary.md), [Handbook](./handbook/README.md) |
| **Decisions and rationale** | What was decided, by whom and why. | [Decision records](./adr/README.md), [rulings and remaining uncertainties](./plans/strategic-design-conflicts.md) |
| **Open questions** | What still needs the Architect's judgement. | The [architectural worklist](./plans/open-decisions.md), [open decisions](./plans/open-decisions.md), [domain questions](./plans/open-decisions.md) |
| **Source records** | Commissions, directions and debriefs, kept as given and not edited to track later decisions. | [Source records](./context/founding-sources.md) |
| **Reconciliation records** | How a newer understanding relates to an earlier one: what was kept, refined, moved or left open. | [Reconciliation with the earlier decomposition](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/reconciliation.md), [Untangled Kitty reconciliation](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md) |
| **Review evidence** | Challenges to the design, with disagreements kept. A challenge does not by itself supersede a decision. | [Critical review](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-critical-review.md), [OCDD in practice](./context/methodology-in-practice.md#critical-challenge) |
| **Research evidence** | Observations of existing implementations. It informs and challenges the design; it does not become the design. | [Research evidence](https://github.com/spec-kitty/wayfinder/tree/main/docs/research/), [Changelog](./changelog/) |

Earlier formulations are evidence of what was understood at the time. They do
not keep authority because they were kept
([Historical Calcification](./handbook/failure-patterns.md#historical-calcification)).

## Start here, by reader

A starting point for each of the four
[readers Wayfinder writes for](./context/audience/README.md). It is not a
required order. Read on from wherever is useful.

| If you are | And want | Start at |
|---|---|---|
| New to Spec Kitty ([the Innocent Bystander](./context/audience/innocent-bystander.md)) | To know what it is, and whether to read on | [Vision](./context/vision.md), then the [Methodology](./context/methodology.md), the [Glossary](./context/glossary.md) and the [Architecture](./architecture/README.md) overview |
| Building or extending a component ([the Software Engineer](./context/audience/software-engineer.md)) | A component's responsibilities, and the guarantees it must keep | [Logical architecture](./architecture/logical-architecture.md), the [invariants](./architecture/invariants.md) and the [decision records](./adr/README.md) |
| Reasoning about the whole design ([the Architect, as a reader](./context/audience/architect.md)) | The whole picture, and what is decided, candidate or open | The [Architecture](./architecture/README.md) overview, the [open decisions](./plans/open-decisions.md) and the [source records](./context/founding-sources.md) |
| Maintaining a component or pack ([the Kitty Maintainer](./context/audience/kitty-maintainer.md)) | What is expected of the component, and what is changing | [Logical architecture](./architecture/logical-architecture.md), the [Plans](./plans/README.md) overview and the [Changelog](./changelog/README.md) |

## A compass as well as a map

Wayfinder says where we intend to go and how we intend to get there. It keeps
architectural knowledge and strategic direction in one place. Each component
keeps responsibility for its own engineering, and Wayfinder approves no
operational work. Charter provides the applicable ways of working, and the
human remains in charge. The site is meant to be useful on its own, to people
and to agents, with no integration with Charter.

| Concern | Purpose | Where |
|---|---|---|
| Intended architecture | Describe the destination and its governing constraints. | [Architecture](./architecture/), [Decision records](./adr/) |
| Strategic direction | Explain how we intend to approach that destination and why. | [Strategic direction](./plans/strategic-direction.md) |
| Roadmap | Communicate meaningful increments, dependencies, and learning opportunities. | [Roadmap](./plans/roadmap.md) |
| Component-local design | Establish how individual responsibilities are realised. | Each component's own repository |
| Operational coordination | Organise and execute actual work. | Each component's own tracker and tools |
| Research evidence | Inform and challenge our understanding without acquiring normative authority. | [Research evidence](https://github.com/spec-kitty/wayfinder/tree/main/docs/research/) |

The first two columns are the Architect's words
([direction of 2026-12-01](./context/architect-direction-2026-12-01-coherence.md),
section 2). A design dependency is not a mandatory phase gate: "Wayfinder
should be a compass, not a railway track."

## Four different things

| | Where |
|---|---|
| **How we design** | The [design handbook](./handbook/) |
| **What we have designed** | [Architecture](./architecture/), with the vision, principles and glossary in [Context](./context/) and the open decisions in [Plans](./plans/) |
| **What we have decided** | The accepted [decision records](./adr/) |
| **What we have observed** | [Research evidence](https://github.com/spec-kitty/wayfinder/tree/main/docs/research/): records and findings about existing implementations |

## Where to go next

| To find | Go to |
|---|---|
| What Spec Kitty is for | [Vision](./context/vision.md) |
| How Wayfinder works: the methodology | [Methodology (OCDD)](./context/methodology.md), [OCDD in practice](./context/methodology-in-practice.md) |
| Undertakings, coordination arrangements, Work Packages and attempts | [Undertakings and coordination](./architecture/domain/undertakings-and-coordination.md), [Work Packages and execution](./architecture/domain/work-packages-and-execution.md) |
| How the current understanding came about | [Current understanding and its history](#current-understanding-and-its-history) |
| The seven logical responsibilities | [Logical architecture](./architecture/logical-architecture.md) |
| The problem-space view and the bounded contexts | [Architecture](./architecture/) |
| What we work on first, and in which order | [Strategic direction](./plans/strategic-direction.md), [Roadmap](./plans/roadmap.md) |
| The decisions needed next | [Open decisions](./plans/open-decisions.md), and the [architectural worklist](./plans/open-decisions.md) of design topics still open |
| Which statements are established, candidate, open, observed or left to implementation | [Five kinds of statement](./architecture/README.md#standing-of-statements) |
| The Architect's rulings on the strategic design | [Rulings and remaining uncertainties](./plans/strategic-design-conflicts.md) |
| What a term means | [Glossary](./context/glossary.md) |
| The Architect's directions and the founding records, as given | [Source records](./context/founding-sources.md) |
| How this repository is protected and validated | [Operations](./operations/) |
| What changed, and when | [Changelog](./changelog/) |

## How to read a page

**Scope.** "Wayfinder describes the intended architecture, its quality
attributes, invariants, guarantees, and design direction. It is not a
repository for comprehensive descriptions of existing implementations."
([the Architect's response of 2026-11-29](./context/architect-response-2026-11-29-strategic-design.md),
section 4). Three kinds of knowledge follow from that:

| Kind | Where |
|---|---|
| Ratified architectural intent | The accepted [decision records](./adr/README.md): ADR-0001, ADR-0003 and ADR-0004 |
| Candidate architectural intent | The pages of [Context](./context/), [Architecture](./architecture/) and [Plans](./plans/), and the proposed [decision records](./adr/) |
| Historical observations and implementation evidence | Kept apart from guidance, under [Research evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md#how-this-sits-with-adr-0003). The architecture recovery investigation stays in the Spec Kitty repository and is [linked from here](./architecture/observed-implementation.md). |

**View and authority.** Each page states its view (domain decomposition,
bounded contexts, logical architecture) and its authority (candidate or
ratified), as
[ADR-0003](./adr/0003-wayfinder-scope-authority-and-views.md) requires.

**Sources.** Source records, [Operations](./operations/) and the
[Changelog](./changelog/) hold no architectural knowledge. Where two sources
differ, the page says so. It does not reconcile them unless the Architect has
ruled. Where the Architect has ruled, the current page states the ruling
directly and links the earlier wording, instead of keeping both as equally
current.

## Sources

- The founding sources are four records, each pinned to a revision. They are
  listed with the Architect's later directions and the design proposals in
  [source records](./context/founding-sources.md).
- Convention: Doc Kitty
  [`docs/context/convention.md`](https://github.com/spec-kitty/doc-kitty/blob/1acc49fbe209436d3c1666a86e8b3960ee19e5ac/docs/context/convention.md)
  at commit `1acc49f`.
- Historical evidence: the architecture-recovery investigation in
  [`spec-kitty/spec-kitty`](https://github.com/spec-kitty/spec-kitty/tree/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28)
  at commit `b77416b`. It is evidence, not design, and it stays there.

## Contributing

See [CONTRIBUTING.md](https://github.com/spec-kitty/wayfinder/blob/main/CONTRIBUTING.md) for issues, proposals and approval.
