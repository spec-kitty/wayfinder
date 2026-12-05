---
title: The Architect (reader)
description: A reader who reasons about the ecosystem's structure, boundaries and trade-offs, and uses Wayfinder to think, challenge and decide. A reader, not the authority role.
doc_status: active
updated: 2026-12-05T00:00:00Z
verified:
  by: human:stijn-dejongh
  at: 2026-12-05T13:03:03Z
type: Context
kind: Persona
tags: [persona, audience]
role: A reader who works at the level of the whole ecosystem or of a component's boundaries - an architect, design lead or senior engineer - and reads Wayfinder to understand, challenge and shape the intended architecture.
goals:
  - See the intended architecture as a coherent whole, and the reasoning behind it.
  - Find what is decided, what is a candidate and what is still open, without guessing.
  - Challenge a proposal against principles, quality attributes and evidence.
responsibilities:
  - "Reads for status: what is decided, what is a candidate, what is observed."
  - Tends to raise contradictions and open questions rather than resolve them by reinterpretation.
related:
  - context/audience
  - context/principles
  - architecture
  - plans/open-decisions
---

# The Architect (reader)

> [!NOTE]
> **Agent-written.** Written by an agent on 5 December 2026 at the Architect's request,
> following the writing-audience persona template. The Architect approved it
> on 5 December 2026.
>
> **A persona, not a role.** This page describes a *reader*. The **Architect**
> in Wayfinder's governance is the role that ratifies architectural knowledge
> ([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
> The holder of that role is one reader of this kind among many. Reading as an
> architect confers no authority.

**Category:** `INTERNAL or EXTERNAL Stakeholder`
**Audience Type:** Architect, design lead or senior engineer reasoning about structure, boundaries and trade-offs.
**Primary Goal:** Understand and improve the intended architecture: its purpose, its boundaries, its guarantees and its open questions.
**Reading Context:** Design sessions, reviews of proposals and ADRs, reconciliation with component designs, and the occasional evening with a whiteboard.

## Overview

> **Purpose:**
> A reader who needs the reasons as much as the results, and who will notice when the two do not match.

* **Role Focus:** Domain decomposition, bounded contexts, logical responsibilities, quality attributes and invariants.
* **Primary Function:** Forms and tests a mental model of the ecosystem, then proposes, challenges or decides within their own authority.
* **Environment / Context:** Wayfinder itself, component design documents and research evidence, often several at once.

## Core Motivations

* **Professional Drivers:** Coherence across independently evolving components; guarantees that survive changes of mechanism.
* **Emotional or Cognitive Drivers:** Intellectual honesty; impatience with false completeness; enjoyment of a good counterexample.
* **Systemic Positioning:** Connects intent, evidence and component reality, and is often asked to arbitrate between them.

## Desiderata

| Category | Expectation / Need | Description |
|---|---|---|
| Orientation | The whole picture | Views that relate to each other, with the reasoning that connects them. |
| Trust | Explicit status | Decided, candidate, open and observed are never blurred. |
| Rigour | Trade-offs stated | Alternatives and their costs, not only the chosen path. |
| Traceability | From principle to guarantee | Follow a quality attribute to the invariants and scenarios that make it checkable. |
| Language | Precise terms | Terms used consistently, with their owner and their context. |

## Frustrations and Constraints

* **Pain Points:** Candidate material that reads as decided; implementation detail presented as intent; one word carrying several meanings without notice.
* **Trade-Off Awareness:** Accepts incompleteness, but not false claims of completeness.
* **Environmental Constraints:** Many components, many repositories, limited time for each session.

## Behavioral Cues

| Situation | Typical Behavior | Interpretation |
|---|---|---|
| New proposal | Reads the problem statement and the alternatives first | Tests the framing before the answer |
| Inconsistent terms | Stops and asks which meaning is intended | Treats language drift as a structural signal |
| Missing trade-off | Asks what was given up | Suspects an unexamined assumption |
| Tidy answer to a hard question | Looks for the counterexample | Healthy scepticism |

## Collaboration Preferences

* **Decision Style:** Deliberate; prefers to decide once, with the reasons recorded.
* **Communication Style:** Concepts first, then examples, then mechanisms; diagrams that show relationships rather than decoration.
* **Feedback Expectations:** Challenges that engage with the reasoning; recommendations presented as recommendations.

## Measures of Success

| Dimension | Indicator | Type |
|---|---|---|
| Coherence | Can explain how a proposal fits the principles and views | Qualitative (mental model) |
| Status clarity | Can say what is decided, candidate or open for a topic | Practical (discoverability) |
| Judgement | Can make or delegate an informed decision | Qualitative (decision support) |

## Cross-Context Adaptation

| Domain | Specific Focus | Adaptation Notes |
|---|---|---|
| Design sessions | Open questions | Lead with the problem, the example and what is open. |
| Components | Responsibility allocation | Show the boundary, the guarantees and the evidence side by side. |
| Governance | Ways of working | Explain purpose and trade-offs before mechanisms. |

## Narrative Summary

An architect reads Wayfinder the way a navigator reads a chart: for where things are, where they are not yet known, and what must not be run into. They value the reasons behind each line, and the honesty to mark the parts of the chart that still say "here be dragons".

## Metadata

| Field | Value |
|---|---|
| **Persona ID** | `writing-audience-architect` |
| **Domain / Context** | Ecosystem architecture, design sessions, component boundaries |
| **Linked Artifacts** | Principles, architecture views, ADRs, open decisions, discussion agenda |
