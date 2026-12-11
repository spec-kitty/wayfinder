---
title: Chain of Accountability correlation
description: How the Architect's published Chain of Accountability relates to the domains - the source, the exploratory correlation and where the vocabularies differ.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, domain-architecture, chain-of-accountability, organisational-domain]
audience:
  - profile: architect
    guidance_text: The source is yours; the correlation is exploratory. The terminology table is where a reading could be wrong.
  - profile: innocent-bystander
    guidance_text: A short account of a general model of who answers for what, and how it lines up with the parts of Spec Kitty.
related:
  - research
  - architecture/domain
  - architecture/domain/organisational-domain
  - architecture/domain/strategic-coordination
  - context/glossary
  - context/architect-direction-2026-12-07-operation-cartography
---

# Chain of Accountability correlation

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> the [organisational and accountability
> domain](../../architecture/domain/organisational-domain.md#who-answers-who-decides-who-acts).
> Only this note, the frontmatter and link targets have changed, and the pages
> it links to have been rewritten since.

The Chain of Accountability is a published model of how an idea is carried
from a goal to a lasting effect, and of who answers for each step. This page
says what the source holds, how the handover relates it to the domains, and
where the two vocabularies differ.

*View: domain decomposition.*

> [!NOTE]
> **A conceptual reference, with an exploratory correlation.** The
> [handover](../../context/architect-direction-2026-12-07-operation-cartography.md#4-chain-of-accountability-correlation)
> says the model "provides a conceptual reference for organisational
> responsibility", and of its own diagram: "It is not the original source
> diagram or a prescribed lifecycle." Nothing on this page adopts the model as
> architecture, and the chain is not a lifecycle that any Mission must follow.

## The source

| | |
|---|---|
| Title | "Chain of Accountability" |
| Author | Stijn Dejongh, who holds the Architect role in Wayfinder |
| Published | 16 July 2024, on *Pragmatic Penguin Patterns* |
| Address | <https://patterns.sddevelopment.be/concepts/chain_of_accountability/> |
| Read | 7 December 2026. The page's two diagrams are images and were not examined; this account rests on its text. The quotations below were checked against the page a second time that day. |
| Licence | The site's licence page states the EUPL, version 1.2 or later, "(c) 2022 Stijn Dejongh". The source is summarised here with short attributed quotations, and not reproduced or adapted. |

The source describes the model as a hierarchy of roles and phases for
implementing an idea, project or plan, meant to make accountability clear at
each step. It traces the idea to the military chain of command, adapted for
civilian organisations, and presents it as lighter than project-management
methods and complementary to agile ones.

### The seven components

The descriptions are summaries of the source, except where quoted.

| Component | In the source |
|---|---|
| Goal | "Defining the target, or overall objective." It guides every other component. |
| Strategy | The high-level plan for achieving the goal: broad enough to leave room, detailed enough to give direction. |
| Tactics | The specific, practical actions that carry out the strategy, "concrete and actionable". |
| Execution | The actual implementation of the tactics, where the plan meets reality and usually has to be adjusted. |
| Result | The outcome of execution, measured against the goal to judge how the strategy fared. |
| Rollout | Delivering the result to those it is for, stabilising it and making sure the benefits are realised. |
| Follow-up | Keeping the benefits: gathering feedback, tracking impact and reflecting on the process. |

All seven contribute towards "achieving an effect within the organization",
which may or may not contribute to the overall goal.

### Capabilities and three relationships

The source maps *organisational capabilities* to the components. A capability
is an ability an organisation has to perform a task or function. "They are
realized by various elements of the organization, such as people, processes,
and technology." Thinking in capabilities lets one reason about what an
organisation can do without going into its structure.

| Relationship | In the source |
|---|---|
| Accountable for | "The people (or capabilities) who are ultimately responsible for the component." |
| Influences | "The people (or capabilities) who have a direct influence on the component." |
| Impacted by | "The people (or capabilities) who are affected by the component." |

## The exploratory correlation

The diagram is the handover's, unchanged.

```mermaid
flowchart TD
    subgraph S["Strategic concerns"]
        G[Goal] --> ST[Strategy]
    end

    subgraph O["Operational concerns"]
        T[Tactics] --> E[Execution] --> R[Result]
    end

    subgraph V["Value realisation"]
        RO[Rollout] --> F[Follow-up]
    end

    ST --> T
    R --> RO
    F --> EF[Effect]
    EF -. informs assessment .-> G

    C["Organisational capabilities:
    Accountable for / Influences / Impacted by"]

    C -.- G
    C -.- ST
    C -.- T
    C -.- E
    C -.- R
    C -.- RO
    C -.- F
```

The handover adds four statements about it:

- "The groupings do not establish exclusive semantic ownership."
- "A Mission may concern strategy, tactics, execution, rollout, follow-up, or
  evaluation."
- "Completing work, delivering results, realising value, and sustaining value
  are distinct concerns."
- "Preserve the original source terminology while distinguishing Wayfinder's
  newer Goal and Objective definitions."

## How it lines up with the domains

Everything in this section is a **reading**, proposed here from the handover's
diagram and statements.

| In the chain | Closest domain concern | Note |
|---|---|---|
| Goal, Strategy | [Strategic coordination](../../architecture/domain/strategic-coordination.md) | Setting direction and choosing how to pursue it. |
| Tactics, Execution, Result | [Operational coordination](../../architecture/domain/operational-coordination.md) and [collaborative execution](../../architecture/domain/collaborative-execution.md) | The chain's Execution is the doing of the work; the coordinating of it is a separate concern in Wayfinder. |
| Rollout, Follow-up | Not placed | The handover groups them as "Value realisation", which is not one of the domains. Strategic coordination evaluates "realised effects" ([DA-11](./questions.md#da-11-value-realisation)). |
| Effect, and its assessment against the Goal | Strategic coordination | "Evaluating broader achievement and realised effects." |
| Capabilities and the three relationships | [Organisational domain](../../architecture/domain/organisational-domain.md) | The domain is described as "a fleshed-out representation of the Chain of Accountability". |

Two things the correlation does *not* say:

- **A chain link is not a kind of Mission, and not a phase of every Mission.**
  A planning Mission concerns Strategy or Tactics and is still coordinated
  operationally like any other. The chain describes one implementation from
  idea to effect. The domains describe concerns that are all present at once.
- **The chain is not Charter content by default.** A particular organisation
  may adopt it as a way of working, and then it would be guidance like any
  other. As a reference for the organisational domain it is orthogonal to
  Charter.

## Where the vocabularies differ

The source's terms are kept as they are. Where a Wayfinder term looks the
same, the table says how they relate. The readings are proposed here.

| Chain term | Wayfinder term | Relation |
|---|---|---|
| Goal: "the target, or overall objective" | [Goal](../../context/glossary.md#coordination): "A statement of desired direction." [Objective](../../context/glossary.md#coordination): "A more tangible, measurable target to reach." | The chain's one word covers both Wayfinder terms. Wayfinder's distinction is newer and finer. |
| Strategy, Tactics | No counterpart term | Wayfinder has "strategic coordination" and "strategic direction", which name a concern and a document, not the chain's component. |
| Execution | "Execution request", "Execution provider", collaborative execution | Close in meaning. In Wayfinder, executing never advances state by itself. |
| Result | [Outcome](../../context/glossary.md#execution); Mission outcome | Close. A Wayfinder outcome is evidence; whether the undertaking is fulfilled is a further judgement. |
| Effect | "Realised effects" (handover) | The handover uses the chain's word. Not a glossary term. |
| Rollout, Follow-up | No counterpart term | See DA-11. |
| Accountable for | Accountability (named, not defined) | The chain's phrase reads "ultimately responsible". The handover asks to keep responsibility and accountability apart, so the phrase is not taken as a definition of either. |
| Capability | "Generic capability" (a classification); what a provider can do | Three unrelated senses. [Domain language](../founding-solution-architecture/domain-language.md#words-with-more-than-one-sense) lists the two earlier ones. |

## Four concerns that are not one

"Completing work, delivering results, realising value, and sustaining value
are distinct concerns." Set beside the chain and Wayfinder's terms (a reading,
proposed here):

| Concern | In the chain | In Wayfinder |
|---|---|---|
| Completing work | The end of Execution | Reaching a terminal lifecycle state |
| Delivering results | Result | A Mission outcome |
| Realising value | Rollout | Not placed |
| Sustaining value | Follow-up | Not placed |

Fulfilment is "a property of the undertaking relative to its objective and
applicable acceptance conditions". Which of the four an Objective reaches for
depends on how the Objective is stated: "every session held" is completion;
"no lost-time injuries for twelve months" is realised and sustained value.
That makes the choice of Objective, and with it the scope of the Mission, a
strategic matter.

## Open questions

- Where rollout, follow-up and the observation of effects belong ([DA-11](./questions.md#da-11-value-realisation)).
- Whether the three relationships are the organisational domain's own
  vocabulary, or one illustration among others such as RACI and RAPID
  (also DA-11).

## Traceability

- The source, cited above.
- [Handover](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 3.6 and 4.
- [Organisational domain](../../architecture/domain/organisational-domain.md) and [strategic coordination](../../architecture/domain/strategic-coordination.md).
