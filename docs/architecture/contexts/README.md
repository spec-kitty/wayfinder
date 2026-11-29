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

## Candidate subdomains are not bounded contexts

The [candidate subdomains](../domain-decomposition.md) belong to the problem space. Bounded contexts are a separate architectural view (the proposal says "perspective"; ruling C-01 in the Architect's [response](../../context/architect-response-2026-11-29-strategic-design.md)). The two need not match one to one. A candidate subdomain, a bounded context, a logical responsibility, a repository and a deployable service are different things, and none is assumed to equal another. The seven logical responsibilities are not automatically seven bounded contexts. Semantic ownership, logical responsibility and concrete component allocation are distinct, and bounded contexts and logical responsibilities are not interchangeable (ruling C-07).

## Canvases

| Canvas | Standing |
|---|---|
| [Mission Coordination](./mission-coordination.md) | A worked candidate example, transcribed from the proposal. |

Only this one canvas exists. No other canvas is drafted, and none is implied.

Start a new candidate from the [canvas template](./template.md). A canvas is completed with the Architect, not for them.

## Presentation and its limits

On the site, a canvas page is shown as panels. The panels come from a stylesheet only ([`site/src/styles/canvas.css`](https://github.com/spec-kitty/wayfinder/blob/main/site/src/styles/canvas.css)), applied to the HTML generated from the same Markdown. There is no second copy of the canvas, and the Markdown reads correctly on its own, on GitHub or anywhere else.

- **It keys on the template's heading names.** A page gets the panel layout only when it has the template's headings. A renamed heading drops the page to the plain stacked layout, which still reads correctly.
- **Each section is one block.** One paragraph, one table or one list under each heading. A second block joins its panel on narrow screens but falls out of place in the wide grid.
- **Panels in a row share a height.** A long panel makes its neighbours tall and partly empty.
- **The wide layout is fixed.** Above 72rem the panels sit in three columns, with inbound communication on the left and outbound on the right, as in the DDD Crew canvas. Below that width they stack in page order. A new section needs a stylesheet edit.
- **Light and dark themes both work**, because the stylesheet uses only the theme's colour tokens.

A layout that does not depend on heading names, or that lets a section hold several blocks, would need a canvas component or a Markdown extension in the Doc Kitty toolkit. That is a change to the toolkit, not to this repository.

## Context map

There is no context map yet. A map shows the boundaries of several bounded contexts and how they collaborate: which context sends what to which, and which model each respects or translates. One candidate context gives no collaboration to show. Its inbound and outbound messages are listed on its own canvas, and their counterparts are not yet stated.

The map becomes possible when the Architect and Kira establish further contexts. Until then this section draws nothing and implies no relationship. The uncertainties that remain about boundaries are in the [account of remaining uncertainties](../../plans/strategic-design-conflicts.md) and the [discussion companion](../../plans/design-sessions.md).
