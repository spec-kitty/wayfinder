---
title: Strategic direction
description: The Architect's strategic direction of 2026-12-01 - Charter stability first, capability maturity before automated composition, integration as a near-term objective.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Plan
kind: Planning
tags: [strategic-direction, charter, integration, roadmap]
sidebar:
  order: 0
related:
  - ref: context/architect-direction-2026-12-01-ecosystem-composition
    note: The direction itself, verbatim but for one shortened sentence. This page organises it.
  - ref: context/architect-direction-2026-12-01-core-adapts
    note: The direction on Core, Charter and Events, verbatim.
  - ref: context/architect-direction-2026-12-01-coherence
    note: The direction on ADR-0004, Wayfinder's purpose and architectural coherence.
  - ref: context/architect-direction-2026-12-01-reconciliation
    note: The direction on the reconciliation; it fixes the confirmed scope of ADR-0004.
  - ref: context/architect-interview-2026-12-01
    note: The Architect's seven answers of 2026-12-01, cited below as "interview, answer n".
  - plans/roadmap
  - plans/charter-integration-dependencies
  - plans/composition-experiment
  - plans/discussion-agenda
  - plans/architectural-elaboration
  - ref: adr/0001-architectural-authority-and-knowledge-lifecycle
    note: The authority model, unchanged.
  - ref: adr/0003-wayfinder-scope-authority-and-views
    note: Wayfinder's scope, unchanged.
---

# Strategic direction

*Plan.*

This page sets out what the Architect directed on 2026-12-01: what the
ecosystem works on first, and how Wayfinder supports that work. It is
direction, not a design decision.

Sources, all of 2026-12-01:
["From architectural preparation to ecosystem composition"](../context/architect-direction-2026-12-01-ecosystem-composition.md);
the direction on
[Core, Charter and Events](../context/architect-direction-2026-12-01-core-adapts.md);
the direction on
[ADR-0004, Wayfinder's purpose and architectural coherence](../context/architect-direction-2026-12-01-coherence.md);
the direction on the
[architectural reconciliation](../context/architect-direction-2026-12-01-reconciliation.md);
and the Architect's
[seven answers](../context/architect-interview-2026-12-01.md), cited below as
"interview, answer *n*".

Some names used on this page. **Charter** is the capability that determines
which guidance and governance apply to a piece of work; see the
[Charter overview](../architecture/domain/charter-domain.md). **Core** is the existing
spec-kitty implementation, which today carries several responsibilities at
once. **Legacy** is Core's 4.0 release line, and **rc9** is that line's
current release candidate. The **successor** is the intended architecture
that Wayfinder describes. The [glossary](../context/glossary.md) has an entry
for each.

## The direction

The direction has five priorities:

1. **Charter first.** Making the Charter service stable, easy to reach and
   useful in practice is the immediate engineering priority.
2. **Maturity before automation.** Each capability becomes mature on its own
   before anyone automates its composition with the others.
3. **Integration soon.** Integrating the ecosystem is a near-term objective.
   It does not wait until the whole successor architecture is specified.
4. **Guidance alongside the work.** Wayfinder guides this work while it
   happens. It is not a prerequisite for all implementation.
5. **Practice informs design.** What the work teaches is brought back into
   the architecture.

In the Architect's words: "The objective is to move from architectural
preparation towards useful, coherent system composition."

### The direction applies now

The Architect's stated direction guides work from the moment it is given. An
accepted decision record is the durable form that follows (interview,
answer 7). So the direction quoted here guides work today. Guiding work is
not approval: this page is a draft until the Architect's approval act
(ADR-0001 §2). The part of the direction on who adapts is an accepted
decision,
[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md).
Engineering progress approves nothing.

### What the direction says about Charter

- **Who uses Charter first.** "Any client, agent or human. Usability is
  determined by the scenario or "can this be used to achieve my goal/describe
  how to do it?"" (interview, answer 3). Charter is usable on its own when a
  client can do that without any other Spec Kitty component.
- **Which copy of the selected governance is the record.** "In a multi-user
  environment, the service wins by default. Though, in general: the service is
  autorative, the local copy serves to identify discrepancies, or recover from
  failed persistance/changes. The operator decides what happens." (interview,
  answer 4). A local copy "does not constitute a competing source of
  authority", and the operator decides how to respond to a discrepancy, not
  which copy is authoritative
  ([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
  section 2). Charter's own accepted record, ADR-0033, calls the local file
  "the source of truth" (evidence: Charter ADR-0033 at `acb4b140b`, via the [activation authority records](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md)); the Architect has asked the Charter team to examine
  the difference and to propose explicit supersession where necessary. More
  on the [Charter page](../architecture/domain/charter-domain.md#authority-and-local-copies).
- **Governance is live.** When a pack is updated, the update takes effect for
  the projects that use it, and work in flight sees the change. This is the
  intended design, not a limitation (interview, answer 5). Being able to
  reconstruct what applied to earlier work is a complementary capability, not
  an alternative; see the
  [Charter page](../architecture/domain/charter-domain.md#live-governance-and-historical-provenance).

## What changes

| Before | Now |
|---|---|
| The [inception dossier](../context/inception-dossier.md#10-two-independent-development-tracks) gave a provisional sequence for successor development that began with Wayfinder and higher-level invariants, and came to "finalise and integrate Charter" later. It called itself "provisional sequencing, not a fixed schedule". | Charter's stability and practical use come first. See the [roadmap](./roadmap.md). The dossier is a historical record and is not rewritten. |

## What Wayfinder is for

Wayfinder says where we intend to go and how we intend to get there. It is a
compass as well as a map. The table of the six concerns it keeps apart, and
where each one lives, is on the [documentation home page](../README.md).

Wayfinder centralises architectural knowledge and direction. Engineering
responsibility stays with the components. In the Architect's words, it is
"not merely a repository of architecture descriptions, nor is it intended to
become a centralised operational approval system". A design dependency is
not a phase gate.

### Knowing and knowing how

Wayfinder is knowledge: what the architecture is meant to be, why, and how we
intend to get there. Charter is applicable ways of working: the guidance,
practices and constraints that apply to a piece of work. Wayfinder does not
prescribe how contributors work; that belongs to Charter. The human stays in
charge.

The Architect puts it this way
([reconciliation](../context/architect-direction-2026-12-01-reconciliation.md),
section 1), using the French words for knowledge ("savoir") and know-how
("savoir-faire"): "Wayfinder provides architectural savoir: the map, the
compass, and the rationale behind both. Charter provides applicable
savoir-faire. The human remains in charge."

```mermaid
flowchart TD
    W["Wayfinder<br/>Architectural knowledge<br/>Architecture, rationale,<br/>destination, direction"] --> J["Human and agent contributors<br/>Contextual understanding and judgement"]
    C["Charter<br/>Applicable ways of working<br/>Practices, governance,<br/>applicable guidance"] --> J
```

The arrows show what informs a contributor's judgement. Wayfinder and Charter
are independent: this documentation and its published site are meant to be
useful to people and agents with no integration with Charter. "The map and
compass support the navigator. They do not command the ship."

## What does not change

- **Who decides.** The Architect approves architectural knowledge by the act of
  [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).
  Components keep authority over their own contracts and design.
- **What Wayfinder describes.** The intended architecture
  ([ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md)). Research
  and experiment records are [evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md), kept apart
  from guidance.
- **How design is done.** The [design handbook](../handbook/README.md) stands.
- **The discussion agenda.** It stays "available for subsequent architectural
  sessions. It is not a checklist that must be completed before integration
  can begin."
- **The Legacy release.** The 4.0 line keeps its own track and its own
  qualification. This direction does not widen it.

## Direction, open semantics and implementation proposals, kept apart

| Kind | Example | Where it lives | Who settles it |
|---|---|---|---|
| **Strategic direction** | "Charter service stability, accessibility and practical utility constitute the immediate engineering priority." | This page and the [roadmap](./roadmap.md) | The Architect, by direction |
| **Unresolved semantic decision** | Whether a running Mission's own definition may change while it runs. | The [discussion agenda](./discussion-agenda.md), the [design session companion](./design-sessions.md), the [open decisions](./open-decisions.md) | The Architect and an adviser in design sessions; ratified by ADR-0001 |
| **Implementation proposal** | A start script and a read script for the Charter service. | The component's own repository | That component, within its authority |

A strategic direction does not answer a semantic question, and an
implementation proposal does not become architecture by being built.

## Conditions for the first automated integration

The direction sets five conditions on the shape of the first automated
integration:

- Charter keeps authority over its applicable guidance and over resolving
  governance.
- The capability that coordinates work uses Charter's capabilities "without
  unnecessarily reproducing them".
- The integration leaves fewer competing semantic authorities, not more:
  "Integration should reduce, rather than increase, competing semantic
  authorities."
- Provenance, failure behaviour and operational guarantees are understood.
- No integration infrastructure or compatibility machinery is built on
  speculation, without a demonstrated need.

Which consumer integrates first is open: "Do not assume that the first
integration must target Legacy Core. Assess the appropriate consumer against
the emerging architecture, operational evidence and cost of responsibility
transfer." It is listed as
[D-14](./open-decisions.md#left-to-solution-design).

What is known today about each condition is set out under
[dependencies for Charter stability and initial integration](./charter-integration-dependencies.md).

## Core adapts to the intended contracts

When Core and the intended Charter or Events contract disagree, Core adapts.
Nobody changes Charter or Events only to suit Core's history. A difference is
examined first; it need not be a fault on either side, and a real defect in a
contract is raised separately, with evidence. This fixes who adapts. It does
not fix how Core is built in future. The decision, the wider principle behind
it and the steps to follow are in
[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md).

Since 11 December 2026 this is qualified for Events only: Core is not
required to conform to an intended Events contract that has not been
sufficiently described, and that contract is not yet described. The Charter
obligation stands as written
([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)).

### Planning from the intended contract

The Architect calls this "the most often overlooked planning approach". It
changes the first question asked about any work that touches the boundary
between Core and Charter or Events (the two questions below are the editors'
framing):

| Planning that starts from Core | Planning that starts from the intended contract |
|---|---|
| What must the contract become so that Core need not change? | What does the contract intend, and what must Core or its adaptation layer change to use it? |
| A difference is logged against Charter or Events. | A difference is examined first: what is the intended contract, what does Core actually do, and what kind of difference is it? |
| An upstream change is justified by Core's convenience. | An upstream change needs a violated guarantee or an unmet product requirement, with evidence. |

How this looks from the side of the logical responsibilities is on the
[logical architecture](../architecture/logical-architecture.md#contracts-and-the-direction-of-adaptation)
page.

### Three things kept apart

The Architect's advisers propose keeping three efforts separate: qualifying
the Legacy release, maturing Charter and Events independently, and composing
the successor. The Architect has confirmed the first: Legacy qualification
stays separate, and release decisions remain the Architect's.

### The Legacy release

Legacy gets no new service integration for the sake of the successor
architecture. Charter and Open Packs (the repository of published packs) do
not have to stay compatible with rc9. Core's current main branch may still be
examined for integration assessment and research, "without granting its
implementation normative authority over the intended contracts".

## Keeping architectural coherence

The Architect has stated a working hypothesis: engineering decisions that
each make sense locally may add up to architectural compromise when
contributors lack architectural context, responsibility boundaries or
strategic orientation. Wayfinder may be one of the candidate interventions;
that is a candidate, not a finding. The problem statement, the hypothesis and
the research that tests it are kept as
[research evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md), not here.
The principle that guides it: "A contributor must understand not only what
they are trying to accomplish, but also what must remain true whilst
accomplishing it."

## The evidence behind the direction

Two investigations stand behind the direction.

| Evidence | What it shows | Limits |
|---|---|---|
| [Operation Rosetta](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/README.md), 2026-11-30: a reading of the Charter ecosystem's documents, contracts and source | What the Charter ecosystem can express, and how the existing consumer uses it | The Java Charter service was not run; live probes used Core's Python charter |
| Operation First Light, 2026-12-01: an assessment that ran the Charter service | The Charter service, built from its main branch and run without Core, registered packs, composed and changed an Active Charter (the governance in force for one project), resolved guidance for a task and traced its provenance | One assessment in one agent session; seven of eleven checks demonstrated, three with friction, one gap. Being recorded in the Charter repository, not here |

Rosetta never ran the Charter service. First Light did, so that caveat no
longer applies to the operations First Light exercised, and to those only.
