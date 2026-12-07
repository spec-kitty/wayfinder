---
title: Complementary perspectives
description: Four analytical lenses the domain pages are prepared to be correlated with - a capability map, event and interaction flows, behavioural influence and systems thinking.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, perspectives, systems-thinking, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: This page prepares the ground and draws nothing. Say which lens to take up first, if any.
  - profile: software-engineer
    guidance_text: None of these lenses is a required step or a design method to follow. Each is a way of looking for what the others miss.
related:
  - architecture/domain
  - architecture/domain/capabilities-and-realisations
  - architecture/domain/interaction-semantics
  - architecture/domain/behavioural-influence
  - architecture/domain/collaboration-catalogue
  - ref: context/architect-direction-2026-12-07-cartography-clarification
    note: The clarification that names the four perspectives.
sidebar:
  order: 17
---

# Complementary perspectives

Four further ways of looking at the same ground, and what in the domain pages
each one would start from.

*View: domain decomposition.*

> [!NOTE]
> The Architect's
> [clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md#complementary-architectural-perspectives)
> of 7 December 2026 asks that the domain documentation be prepared "so that
> it can subsequently be correlated with" four perspectives. They "should
> help reveal missing capabilities, inappropriate responsibility allocations,
> unintended coupling and systemic feedback effects", and they are
> "complementary analytical lenses, not mandatory procedural stages". This
> page prepares that correlation. It draws no capability map, no event flow
> and no causal diagram, and it adds no step to anyone's work.

## The four, and what each starts from

| Perspective | The question it asks | What in these pages it starts from | What it may reveal |
|---|---|---|---|
| Ecosystem capability map | What must the ecosystem be able to do, and how is each ability realised today? | The seed capabilities and their candidate realisations on [capabilities and realisations](./capabilities-and-realisations.md), drawn from each domain page's Responsibilities. | Missing capabilities; capabilities assumed to need software that existing tools or practice already provide. |
| EventStorming-style event and interaction flows | What happens, in what order, and who reacts? | The exchanges `X-01` to `X-35` on the [collaboration catalogue](./collaboration-catalogue.md), the seven interactions on [interaction semantics](./interaction-semantics.md), and the two [scenarios](./scenarios.md). | Exchanges with no producer or no consumer; decisions with no one entitled to make them; responsibilities allocated to the wrong place. |
| Guides, signposts, signals and guards | Does this inform, point, indicate or enforce? | [Guides, signposts, signals and guards](./behavioural-influence.md), and the Kind column of the catalogue. | Advice treated as a rule with nothing enforcing it, or an enforced rule presented as advice; a signal that everyone supposes someone else will act on; a guard that prescribes the manner as well as the consequence. |
| Systems thinking and causal relationships | What feeds back on what, and what does the whole do that no part intends? | The two feedback paths already in the structural view (below), and the "strained" list at the foot of the scenarios. | Systemic feedback effects and unintended coupling. |

The right-hand column pairs each lens with the four things the clarification
hopes they reveal. The pairing is a reading, **proposed here**.

## How the pages are prepared for correlation

Nothing below is new content. It says which features of the existing pages a
later correlation can rely on.

- **Things to point at.** Exchanges carry identifiers (`X-nn`), questions carry
  identifiers (`DA-nn`), and each domain page has the same sections in the
  same order. A map, a flow or a diagram can point at a row or a section.
- **Semantics before mechanism.** Every exchange has a semantic producer,
  consumers, a meaning and a kind, and no transport, schema or name to be
  built. An event flow can therefore be drawn without implying an event bus,
  and a capability can be mapped without implying a component.
- **Kinds that line up.** The catalogue's kinds and the four forms of
  behavioural influence are related, and the relation is not yet exact:

  | Catalogue kind | Closest form of influence | Standing |
  |---|---|---|
  | A fact about something that has occurred | Signal | Reading; whether they are one notion is open ([DA-18](./questions.md#da-18-where-signposts-and-signals-belong)) |
  | A notification | A signal made known to someone; sometimes a signpost | Reading |
  | Applicable guidance (X-16) | Guide, and where it points onward, signpost | Reading |
  | An authorised decision | None of the four. A guard may *require* one, or enforce its consequence. | Reading |
  | A request to perform work, a request for a decision | None of the four | Reading |

- **Standing is marked.** Confirmed, candidate, proposed here and open are
  marked where a statement could be mistaken for settled, so a later lens can
  tell what it may lean on.

## Systems thinking: the source and two starting points

| | |
|---|---|
| Title | "Thinking in Systems" |
| Author | Stijn Dejongh, who holds the Architect role in Wayfinder |
| Published | 31 July 2024, on *Pragmatic Penguin Patterns* |
| Address | <https://patterns.sddevelopment.be/concepts/systems_thinking/> |
| Read | 7 December 2026. The page's diagrams are images and were not examined. |

The source describes systems thinking as "a sense-making technique that
emphasizes understanding situations as interconnected systems". In summary,
it names three components: identifying building blocks and their
interactions; taking a holistic view; and making mental models or visual maps
of a system. It contrasts analytical thinking, which breaks a problem into
parts, with systemic thinking, which looks at the interconnections of the
whole, and it speaks of finding leverage points for intervention. It places
the technique beside the Stacey Matrix and the Cynefin framework, and says it
matters more as complexity rises.

The source text describes no notation for causal diagrams. A later causal
relationship diagram would therefore need a notation chosen for it, and this
page chooses none ([DA-19](./questions.md#da-19-which-perspective-first)).

Two feedback paths are natural starting points. The first is drawn in the
structural view; the second is not, and is assembled here from other pages.
Both are readings, **proposed here**.

- **Outcomes back to direction.** Strategic coordination commissions;
  operational coordination returns outcomes and evidence; effects inform the
  assessment of the Goal ([correlation](./chain-of-accountability.md#the-exploratory-correlation)).
  The loop can be slow: in the [packing-line scenario](./scenarios.md#scenario-2-a-safer-packing-line)
  the effect is known a year after the work ends.
- **Experience back to guidance.** Work is done under applicable guidance;
  friction and gaps found in the work are meant to inform the guidance. The
  ways of working say that gaps found "should inform Charter's development"
  ([ways of working](../../operations/ways-of-working.md#charter)), and the
  direction of adaptation lets a consumer raise "a genuine defect or unmet
  need" ([logical architecture](../logical-architecture.md#contracts-and-the-direction-of-adaptation)).

A third candidate is the subject of Wayfinder's own coherence research:
locally successful work producing a systemic failure. It is evidence, not
guidance, and is kept under
[research](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/architectural-coherence/README.md).

## What this page does not do

It does not produce the four perspectives; that is later work, if and when
the Architect asks for it. Which to take up first is a question for the Architect (DA-19). None of
them is a stage that a design must pass through.

## Open questions

- Which perspective, if any, to take up first, and in what form
  ([DA-19](./questions.md#da-19-which-perspective-first)).

## Traceability

- [Clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md) of 7 December 2026, section "Complementary architectural perspectives".
- The source cited above.
- The proposal of 2026-11-29 names "Core Domain Charts and Domain Message Flow Modelling" as "complementary techniques" ([domain decomposition](../domain-decomposition.md#three-architectural-views-proposal-1)).
