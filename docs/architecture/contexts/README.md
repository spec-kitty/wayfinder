---
okf_version: "0.2"
title: Bounded contexts
description: What a Wayfinder bounded context canvas is for, the candidate canvases so far, and the context map, which cannot exist yet because only one candidate is drafted.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Hub
tags: [bounded-context-canvas, context-map, intended-architecture]
related:
  - architecture/contexts/template
  - architecture/contexts/mission-coordination
  - architecture/domain-decomposition
  - context/strategic-domain-proposal
  - plans/strategic-design-conflicts
---

# Bounded contexts

> [!NOTE]
> **Perspective: intended architecture, proposed.** From the Architect and Kira's
> proposal of 29 November 2026 (draft, not ratified). Nothing here is an
> established bounded context. Everything awaits the Architect
> ([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).

## What a canvas is for

A bounded context is a semantic boundary: the place where particular concepts, rules and models apply. A Wayfinder canvas records one such boundary on one page. It adapts the [DDD Crew Bounded Context Canvas](https://github.com/ddd-crew/bounded-context-canvas) with explicit decision authority, exclusions and candidate guarantees. The canvases are plain Markdown. A visual canvas on the site is derived from the same Markdown, so there is no second copy and no parallel authority.

A canvas helps people agree where a meaning starts and stops. It does not decide the domain model.

## Candidate domains are not bounded contexts

The [candidate domains](../domain-decomposition.md) belong to the problem space. A bounded context is a separate view. The two need not match one to one. A candidate domain, a bounded context, a logical responsibility, a repository and a deployable service are different things, and none is assumed to equal another. The seven logical responsibilities are not automatically seven bounded contexts.

## Canvases

| Canvas | Standing |
|---|---|
| [Mission Coordination](./mission-coordination.md) | A worked candidate example, transcribed from the proposal. |

Only this one canvas exists. No other canvas is drafted, and none is implied.

Start a new candidate from the [canvas template](./template.md). A canvas is completed with the Architect, not for them.

## Context map

There is no context map yet. A map shows the boundaries of several bounded contexts and how they collaborate: which context sends what to which, and which model each respects or translates. One candidate context gives no collaboration to show. Its inbound and outbound messages are listed on its own canvas, and their counterparts are not yet stated.

The map becomes possible when the Architect and Kira establish further contexts. Until then this section draws nothing and implies no relationship. Open points about boundaries are collected in [strategic design conflicts](../../plans/strategic-design-conflicts.md).
