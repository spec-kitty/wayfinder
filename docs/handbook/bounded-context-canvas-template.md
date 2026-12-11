---
title: Bounded context canvas template
description: The reusable Wayfinder canvas for one candidate bounded context, with the sections in fixed order and a one-line instruction under each. Copy it for a new candidate.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Template
kind: Reference
tags: [bounded-context-canvas, template, intended-architecture]
related:
  - architecture/contexts
  - architecture/contexts/mission-coordination
  - context/strategic-domain-design-brief
  - adr/0001-architectural-authority-and-knowledge-lifecycle
sidebar:
  hidden: true
---

# Bounded context canvas template

*View: bounded contexts (template).*

> [!NOTE]
> This is the template for a bounded context canvas: the sections of a canvas
> in fixed order, with one line under each that says what belongs there. Copy
> the headings, then replace each instruction with content.
> [How to use this template](#how-to-use-this-template) is at the foot of the
> page.
>
> *View: bounded contexts (template, not a canvas).*
>
> The template adapts the
> [DDD Crew Bounded Context Canvas](https://github.com/ddd-crew/bounded-context-canvas).
> Its section list, order and headings follow item 3 of the Architect's
> [assignment](../../context/strategic-domain-design-brief.md) of 2026-11-29;
> only "Purpose and strategic classification" is split into two headings.

## Purpose

*Why the context exists, in one or two sentences, without naming a mechanism.*

## Strategic classification

*Core, supporting or generic capability, always marked as a candidate until approved.*

## Domain role

*The role the context plays, in a few words, for example coordination or enforcement.*

## Owned concepts and ubiquitous language

*A table of the concepts this context owns. Which kind of ownership this denotes (semantic ownership, logical responsibility or component allocation, ruling C-07) is open under [C-09](../../plans/strategic-design-conflicts.md#c-09-what-the-canvas-owns-against-the-mission-engine-row). Columns: Concept, Meaning. Link the [glossary](../../context/glossary.md) entry when it defines that exact term. Otherwise write "named, not defined". Never define a term here.*

## Decision authority

*What this context alone decides, and on what basis.*

## Inbound communication

*A table of what other contexts or actors send in. Columns: Message, Counterpart. Write "Not yet stated" for a counterpart nobody has named. If no message has a named counterpart, use the Message column alone and end the table with a row that says so.*

## Outbound communication

*A table of what the context sends out. Columns: Message, Counterpart. Same rule as inbound.*

## Business rules and candidate guarantees

*A table. Columns: Kind, Statement. Kind is "Business rule" or "Candidate guarantee". A candidate guarantee is a candidate. How candidate guarantees relate to the invariants, or become invariants, is open ([C-10](../../plans/strategic-design-conflicts.md#c-10-candidate-guarantees-and-the-registers), [D-04](../../plans/open-decisions.md#d-04-ratification-of-expectations)).*

## Explicit exclusions and non-responsibilities

*A list of what the context does not do. Exclusions are as binding as responsibilities, so state them.*

## Assumptions

*What the canvas takes for granted and has not verified.*

## Boundary verification and observable acceptance

*How anyone could observe that the boundary holds. Link an acceptance scenario once one exists.*

## Open design questions

*A list of the questions the Architect and an adviser must still answer. Do not answer them here.*

## Related architectural decisions and source records

*A list of the ADRs, open decisions, rulings, remaining uncertainties and source records this canvas depends on or came from.*

## How to use this template

- This section is guidance. Leave it out of a copied canvas.
- Copy this page to `docs/architecture/contexts/<context-name>.md`. Keep the opening note, adapted to the new page: what the context is, then its view.
- Fill only what is known. Write "Not yet stated" for the rest. An empty section is honest. An invented one is not.
- Keep the section headings and their order unchanged. The site's canvas layout finds them by name, and a renamed heading drops the page to a plain stacked layout ([presentation and its limits](./README.md#presentation-and-its-limits)).
- Put one block (one paragraph, one table or one list) under each heading, so each panel stays whole.
- A canvas is a candidate until the Architect approves it under [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md).
- One canvas describes one candidate context. A candidate subdomain is not yet a bounded context.
- Do not complete a canvas without the Architect.
