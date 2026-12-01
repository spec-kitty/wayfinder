---
okf_version: "0.2"
title: Design handbook
description: How the Architect and Kira develop the intended architecture - designing from the problem, reasoning with evidence, distinctions to preserve and how design sessions work.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Guide
kind: Hub
agent:
  priority: 0.9
---

# Design handbook

> [!NOTE]
> **How we design. Not architectural knowledge.** The handbook explains how the
> Architect and Kira develop the intended architecture. It adds no procedure
> and no gate, decides nothing and ratifies nothing. It was prepared from the
> Architect's [brief of 2026-12-01](../context/architect-brief-2026-12-01-design-handbook.md)
> and is `draft`.

## Four different things

Keep them apart when reading and when writing.

| | What it is | Where |
|---|---|---|
| **How we design** | The way of working and the reasoning habits | This handbook |
| **What we have designed** | Candidate intended architecture, awaiting the Architect | [Architecture](../architecture/), with the vision, principles and glossary in [Context](../context/) and the open decisions in [Plans](../plans/). All `draft`. Source records in Context are kept as given. Being there approves nothing; how the Architect's rulings sit among these kinds is not decided. |
| **What we have decided** | Ratified decisions | [Decision records](../adr/) with status *Accepted*, and any page carrying the approval marker of ADR-0001 §2 (none yet) |
| **What we have observed** | Historical records and investigation findings about existing implementations, kept apart from guidance | [Research evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md) |

Something observed does not become designed by being written down, and
something designed does not become decided by being published. Only the
approval act of
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
decides.

## Pages

1. [Design from the problem](./design-from-the-problem.md) — meaning before
   mechanism; domain before responsibilities; iteration, not stage gates.
2. [Reasoning and evidence](./reasoning-and-evidence.md) — seven kinds of
   statement, and why a difference between them is not automatically a defect.
3. [Distinctions to preserve](./distinctions.md) — eight conceptual
   distinctions and the diagram that relates objective, Mission, Mission type,
   active Charter and fulfilment.
4. [Design sessions](./design-sessions.md) — the working approach, the
   question catalogue and the discussion agenda.

## What the handbook reuses

It does not restate these; it points to them.

| Subject | Home |
|---|---|
| Architectural principles | [Principles](../context/principles.md) |
| The seven-step elaboration model and its diagram | [Architectural elaboration](../plans/architectural-elaboration.md) |
| Scope, authority and architectural views | [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md) |
| Who approves, and how | [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) |
| The question catalogue for design sessions | [Design session companion](../plans/design-sessions.md) |
| The questions the Operation Rosetta research raised | [Synthesis, section 7](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md), with the [discussion agenda](../plans/discussion-agenda.md) as the way in |
| The bounded context canvas | [Bounded contexts](../architecture/contexts/README.md) |
