---
title: The Kitty Maintainer
description: A maintainer of a Spec Kitty component or pack who reads Wayfinder to keep their component aligned with the ecosystem's intent while evolving it independently.
doc_status: active
updated: 2026-12-05T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-05T13:03:03Z
type: Context
kind: Persona
tags: [persona, audience]
role: A maintainer of a Spec Kitty component, pack or repository - Core, Charter, Events, the open packs, Doc Kitty and the like - who takes part in stewarding its design, releases and contracts within that component's own governance.
goals:
  - Know which ecosystem-level guarantees and responsibilities their component is expected to uphold.
  - Evolve the component independently without breaking what other components rely on.
  - See early when the intended architecture is moving in a direction that affects them.
responsibilities:
  - Reads for what is allocated to their component, and for what is changing around it.
  - Tends to report deviations and contradictions between the component and Wayfinder, with evidence.
related:
  - context/audience
  - architecture/domain-responsibility-mapping
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
---

# The Kitty Maintainer

> [!NOTE]
> **Agent-written.** Written by an agent on 5 December 2026 at the Architect's request,
> following the writing-audience persona template. The Architect approved it
> on 5 December 2026.

**Category:** `INTERNAL Stakeholder`
**Audience Type:** Maintainer of a Spec Kitty component, pack or repository.
**Primary Goal:** Keep their component coherent with the ecosystem while it evolves on its own schedule.
**Reading Context:** Planning a release, reviewing a cross-component change, answering "who owns this?", and discovering that a decision made elsewhere affects their component.

## Overview

> **Purpose:**
> The person who knows the component best, and who needs to know what the rest of the ecosystem expects of it.

* **Role Focus:** A component's responsibilities, contracts, releases and compatibility.
* **Primary Function:** Translates ecosystem-level intent into component-level design, and reports back where that does not work.
* **Environment / Context:** Lives mostly in their own repository, its issue tracker and its decision records. Visits Wayfinder with a specific question and limited patience for detours.

## Core Motivations

* **Professional Drivers:** A component that is independently buildable, operable and evolvable; contracts that others can rely on.
* **Emotional or Cognitive Drivers:** Care for their component; wariness of decisions made about it without its maintainers.
* **Systemic Positioning:** Stewards a component whose own governance holds authority over its contracts and design (ADR-0001). An individual maintainer's decision rights are those that governance allocates; stewardship is not unrestricted individual authority. The component is bound by the guarantees the ecosystem allocates to it.

## Desiderata

| Category | Expectation / Need | Description |
|---|---|---|
| Allocation | Clear responsibilities | What the component is expected to do, and what it is not. |
| Stability | Change visibility | Know when intended architecture changes in a way that affects the component. |
| Authority | Component governance respected | Wayfinder describes intent; it does not redesign the component or own its contracts. |
| Evidence | Fair treatment of deviations | A deviation is a question to resolve, not automatically a defect. |
| Language | Shared terms | Component-owned terms used as the component defines them. |

## Frustrations and Constraints

* **Pain Points:** Architecture pages that prescribe mechanisms; decisions about the component taken without its maintainers; terms redefined away from the component's glossary.
* **Trade-Off Awareness:** Balances following the ecosystem's direction against the component's own users and release commitments.
* **Environmental Constraints:** Legacy releases, existing consumers, and the cost of migrations.

## Behavioral Cues

| Situation | Typical Behavior | Interpretation |
|---|---|---|
| New ADR touching the component | Reads its consequences section first | Assesses impact |
| Guarantee seems wrong for the component | Opens a deviation or a question | Engages rather than ignores |
| Term used differently from the component | Points to the component's glossary | Protects shared language |
| Long page without a summary | Searches for the component's name | Time-boxed visit |

## Collaboration Preferences

* **Decision Style:** Consultative; wants to be involved before decisions that affect the component are taken.
* **Communication Style:** Direct, with links to the decision and the evidence.
* **Feedback Expectations:** Contributions to judgement, not instructions; recommendations clearly marked as such.

## Measures of Success

| Dimension | Indicator | Type |
|---|---|---|
| Alignment | Can name the guarantees allocated to their component | Qualitative (comprehension) |
| Awareness | Learns of relevant changes before they land | Practical (change visibility) |
| Autonomy | Evolves the component without unexpected breakage elsewhere | Practical (independent evolution) |

## Cross-Context Adaptation

| Domain | Specific Focus | Adaptation Notes |
|---|---|---|
| Architecture | Responsibility allocation | Show what is allocated to the component and why. |
| Governance | Charter and packs | Distinguish the component's own governance from ecosystem guidance. |
| Research | Observed implementation | Treat the component's current behaviour as evidence, with its revision. |

## Narrative Summary

The Kitty Maintainer keeps one part of the ecosystem running, and running well. They come to Wayfinder to find out what is expected of their component and what is changing around it, and they leave with either an answer or a well-founded question. They are the first to notice when the map and the territory disagree, and the best placed to say which one should move.

## Metadata

| Field | Value |
|---|---|
| **Persona ID** | `writing-audience-kitty-maintainer` |
| **Domain / Context** | Component maintenance, releases, contracts, cross-component change |
| **Linked Artifacts** | Domain responsibility mapping, invariants, ADRs, deviation issues, component repositories |
