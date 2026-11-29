---
title: Principles
description: The architectural principles that guide Spec Kitty decisions, each with its consequence for design and for this knowledge base.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Context
kind: Explanation
tags: [principles, intended-architecture]
related:
  - context/vision
  - architecture/invariants
  - architecture/quality-attributes
---

# Principles

> [!NOTE]
> **Perspective: intended architecture, proposed.** The repository
> [README](../../README.md#architectural-principles) states the first six
> principles publicly; this page does not restate them. It records what each
> means for design, plus the principles the founding direction of 2026-11-29
> adds.

## Principles from the README

| Principle | Consequence for design |
|---|---|
| Intent precedes implementation | Requirements come from purpose, quality attributes and deliberate trade-offs. Existing code, tests, ADRs and tracker issues are evidence and context, never requirements by default. |
| Preserve guarantees, not mechanisms | A mechanism may be replaced, consolidated or retired once the guarantee it served is assured some other way. Acceptance criteria say what must hold, not how. |
| Independent evolution | Each component stays buildable, operable and evolvable within its responsibility and contracts. Wayfinder is never required at build or run time ([INV-10](../architecture/invariants.md#inv-10-wayfinder-is-design-time-only)). |
| Explicit authority | Authority comes from explicit approval, not from a document existing, being repeated or being distributed ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)). |
| Human in Charge | Humans hold authority over objectives, governance, delegation and architectural decisions. Authority is not participation: a lifecycle may be wholly automated within delegated authority, and explicit approval is required where governance demands it, not at every transition ([INV-12](../architecture/invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step)). |
| Operator experience matters | The complexity an operator sees reflects the work, not the implementation ([QA-11](../architecture/quality-attributes.md#qa-11-usability) to [QA-13](../architecture/quality-attributes.md#qa-13-enjoyability)). |

## Principles the founding direction adds

### Deliberate friction

Remove friction from expressing intent. Keep a stop where judgement, safety or
governance needs one. The number of interactions is not a measure to minimise
for its own sake.

### Affordances for serendipity

Protect the freedom to explore, disagree and experiment. Do not mandate or
measure spontaneous creativity.

### One authoritative home per knowledge item

Each item of architectural knowledge lives in one place and is referenced
elsewhere, not copied. Decisions, tests and compatibility mechanisms that have
been replaced do not keep authority silently; they are retired or explicitly
superseded.

### Configuration over special cases

A behaviour a domain needs is expressed as configuration of generic semantics,
not as a branch of the engine for that domain. A writing Mission that needs
spell-checking before review is a lifecycle definition with a guard, not a
writing-specific engine path.
