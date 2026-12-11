---
title: Roadmap
description: The order of work that follows from the strategic direction - Charter usable independently, a manual composition experiment, a first automated integration, continuing elaboration.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Plan
kind: Planning
tags: [roadmap, strategic-direction, charter, integration]
sidebar:
  order: 1
related:
  - plans/strategic-direction
  - plans/charter-integration-dependencies
  - plans/composition-experiment
  - plans/architectural-elaboration
  - plans/discussion-agenda
  - ref: context/inception-dossier
    note: Section 10 holds the earlier provisional sequence.
  - context/architect-direction-2026-12-01-ecosystem-composition
  - context/architect-direction-2026-12-01-coherence
  - context/architect-interview-2026-12-01
---

# Roadmap

*Plan.*

The roadmap shows the order in which work builds on earlier work: first a
Charter that is usable on its own, then a manual composition experiment, then
the smallest meaningful automated integration, with architectural elaboration
throughout. It follows the
[strategic direction](./strategic-direction.md) of 2026-12-01 and carries no
dates. Each component plans and tracks its own work; this page names that
work and says what Wayfinder contributes.

The order below is a candidate. Three things are still open: whether Core (the existing spec-kitty
implementation, which today carries several responsibilities at once) keeps
its present shape, how a release is qualified, and the order of design work.

## The order of work

```mermaid
flowchart LR
    A["Charter usable<br/>on its own"] --> B["Manual composition<br/>experiment"]
    B --> C["Smallest meaningful<br/>automated integration"]
    D["Architectural elaboration<br/>in design sessions"]
    A -.->|experience| D
    B -.->|experience| D
    C -.->|experience| D
    D -.->|guidance| A
    D -.->|guidance| B
    D -.->|guidance| C
```

Solid arrows show what builds on what. Dashed arrows show that guidance and
experience flow throughout. An item that comes later builds on what comes
before it; it does not wait for a sign-off, and the order is not a gate.

## The planning approach

All of the work below is planned from the intended Charter and Events
contracts towards Core, not the other way round. This is the Architect's
direction, which applies now
([interview](../context/architect-interview-2026-12-01.md), answer 7); its
decision record,
[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md),
is accepted. Since 11 December 2026 this is qualified for Events only: Core is not
required to conform to an intended Events contract that has not been
sufficiently described, and that contract is not yet described. The Charter
obligation stands as written
([ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)).
Charter is made usable on its own terms first, and Core adapts
to the intended contracts. "We are designing the intended ecosystem, then
determining how to get there." The
[strategic direction](./strategic-direction.md#planning-from-the-intended-contract)
shows what this changes in practice.

## Now: Charter usable on its own

The immediate engineering priority is a Charter service that is stable, easy
to reach and useful in practice.

**What "usable" means.** The first user is "Any client, agent or human.
Usability is determined by the scenario or "can this be used to achieve my
goal/describe how to do it?""
([interview](../context/architect-interview-2026-12-01.md), answer 3). So
Charter is usable on its own when a person or an agent, with no other Spec
Kitty component, can use it to reach a goal of their own, or to learn how to
reach it. The test is a scenario, not a list of features.

The route is Operation First Light, an assessment and plan run from the
Charter repository. Its five parts are named after the direction's list.
Their state on 2026-12-01 is as reported by the dispatcher (the coordinator
of the Charter work); it was not verified here.

| Part | State | Owned by |
|---|---|---|
| Compatible Open Packs content | The directive-code rewrite merged on 2026-12-01 (Open Packs pull request 361, main at `1c8959f246`). Before it, pack content did not load in the service. Whether the merged content loads end to end has not been re-run here. | Open Packs |
| Reproducible service distribution | In flight. No released build of the service's main branch exists yet; an exact baseline is being defined. | Charter |
| Straightforward standalone operation | Not started; a plan is being drafted (a personal start script and a quickstart). | Charter |
| Accessible guidance consumption by humans and agents | Not started; a plan is being drafted (a small read script first; a richer adapter only after use). | Charter |
| Demonstrated correctness of the capabilities required for initial practical use | Partly established by First Light's eleven checks. | Charter |

**What the other parts wait on.** The direction gives the five parts no
order. One dependency was observed: until the pack content was rewritten,
the service loaded none of the published packs, so no scenario with real
content could run
([dependencies](./charter-integration-dependencies.md#1-a-stable-independently-usable-charter)).
That rewrite merged on 2026-12-01.

Where Charter's serving of guidance stops and Harness Adaptation (expressing
guidance in the form a given agent tool needs) starts is not drawn yet. The
Architect's answer is "Let the experiment show"
([interview](../context/architect-interview-2026-12-01.md), answer 6). The
[experiment](./composition-experiment.md#what-to-record) records where a read
tool needed knowledge of a particular tool.

**Wayfinder contributes:** the
[account of architectural dependencies](./charter-integration-dependencies.md),
and answers to the few architectural questions that genuinely obstruct this
work. It does not plan or track the engineering.

**Alongside, on its own track:** Legacy (Core's 4.0 release line) is
qualified as a separate undertaking. Charter and Open Packs are not required
to stay compatible with its release candidate, and no additional service
integration is introduced into it to satisfy the successor architecture.

## Next: a manual composition experiment

An exploratory experiment on a meaningful undertaking, preferably not
software. Guidance is retrieved through Charter. The work is coordinated by
any suitable means; Core is not required to coordinate it. Every crossing
between the two is observed. Provisional distributions are permitted; the
results are exploratory and are not qualification evidence.

"Manual composition is an investigative technique, not a mandatory waiting
period. Proceed towards automation when the relevant interaction and
guarantees are sufficiently understood."

The plan is in [composition experiment](./composition-experiment.md).

**Wayfinder contributes:** the experiment plan and the record of what was
observed, kept as [research evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md).

**A separate opportunity:** catfooding (using our own products on real
work) an independently qualified release candidate with an independently
qualified Charter distribution. It is kept apart from this exploratory
experiment.

## Then: the smallest meaningful automated integration

Chosen from what the experiment shows, and shaped by the
[conditions](./strategic-direction.md#conditions-for-the-first-automated-integration)
the direction sets. Which consumer integrates first is not assumed
([D-14](./open-decisions.md#left-to-solution-design)).

**Wayfinder contributes:** a description of the responsibility allocation the
integration demonstrates and the guarantees it relies on. The integration
does not wait for it.

## Throughout: architectural elaboration

Design sessions between the Architect and an adviser continue, as the
[design handbook](../handbook/design-sessions.md) describes. The
[discussion agenda](./discussion-agenda.md) and the
[design session companion](./design-sessions.md) stay available. Neither is a
checklist to finish before integration begins. What the Now, Next and Then
work teaches is brought into the sessions as evidence.

The [seven-step elaboration model](./architectural-elaboration.md) still
describes which parts of the design depend on which.

## How this relates to the earlier provisional sequence

The [inception dossier](../context/inception-dossier.md#10-two-independent-development-tracks)
of 2026-11-29 gave a provisional sequence for successor development. It is
kept as a historical record. This roadmap follows the later direction.

The one item this roadmap moves is "finalise and integrate Charter", which the
dossier placed after Wayfinder, invariants, assurance and Core remediation:
Charter usable on its own now comes first, then composition, then
integration. "Define higher-level invariants and acceptance" continues
throughout, informed by practice, and is not a precondition. The dossier's
other items (assurance and test surfaces, Core and CLI friction, a successor
pre-release, Events, reassessing Core) are not sequenced here; the direction
asks only that the first consumer be assessed, not assumed.

## Not on this roadmap

Six things are left out on purpose, because nothing in the direction calls
for them now. Leaving them out decides nothing about them.

- A Charter contract 1.0.
- A hosted Charter.
- The cutover of Core as a whole to the Charter service.
- Events integration.
- Creeds and values as data.
- Any organisational intelligence capability.

The first three are also on First Light's own "safe to defer" list.
