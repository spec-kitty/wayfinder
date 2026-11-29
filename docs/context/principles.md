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
  - ref: architecture/quality-attributes
    note: The operator-experience principles refine QA-11 usability, QA-12 adoptability and QA-13 enjoyability.
  - ref: context/inception-dossier
    note: Founding principles in section 02 of the dossier.
sources:
  - resource: https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/direction/steer-2026-11-29.md#9-operator-experience-and-system-feel
    title: Operator steer of 2026-11-29, section 9, operator experience and system feel
---

# Principles

> [!NOTE]
> **Perspective: intended architecture, proposed.** The repository
> [README](https://github.com/spec-kitty/wayfinder/blob/main/README.md#architectural-principles) states the first six
> principles publicly; this page does not restate them. It records what each
> means for design, the operator-experience principles, and the principles the
> [inception dossier](./inception-dossier.md) adds.

## Principles from the README

| Principle | Consequence for design |
|---|---|
| Intent precedes implementation | Requirements come from purpose, quality attributes and deliberate trade-offs. Existing code, tests, ADRs and tracker issues are evidence and context, never requirements by default. |
| Preserve guarantees, not mechanisms | A mechanism may be replaced, consolidated or retired once the guarantee it served is assured some other way. Acceptance criteria say what must hold, not how. |
| Independent evolution | Each component stays buildable, operable and evolvable within its responsibility and contracts. Wayfinder is never required at build or run time ([INV-10](../architecture/invariants.md#inv-10-wayfinder-is-design-time-only)). |
| Explicit authority | Authority comes from explicit approval, not from a document existing, being repeated or being distributed ([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)). |
| Human in Charge | Humans hold authority over objectives, governance, delegation and architectural decisions. Human participation in every operation is not mandatory ([INV-12](../architecture/invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step)). |
| Operator experience matters | The complexity an operator sees reflects the work, not the implementation ([QA-11](../architecture/quality-attributes.md#qa-11-usability) to [QA-13](../architecture/quality-attributes.md#qa-13-enjoyability)). |

## Operator experience

The operator's steer of 2026-11-29 (section 9; see `sources`) gives six principles
for how Spec Kitty should feel to use. They refine the candidate quality
attributes [QA-11 usability](../architecture/quality-attributes.md#qa-11-usability),
[QA-12 adoptability](../architecture/quality-attributes.md#qa-12-adoptability) and
[QA-13 enjoyability](../architecture/quality-attributes.md#qa-13-enjoyability).

### Progressive disclosure

Complexity is available on demand. Refines QA-11 and QA-12.

### Interaction economy

Effort is proportionate to intent and consequences. Refines QA-11.

### Expressive coherence

Expose the conceptual model rather than implementation history. Refines QA-11 and
QA-12.

### Deliberate friction

Remove friction from expressing intent; preserve friction where exercising
judgement matters. Refines QA-11. The inception brief adds: preserve deliberate
friction where judgement, safety or governance requires a stop, and do not
optimise indiscriminately for fewer interactions.

### Interaction continuity

Retain identity, context, intent and progress across interaction surfaces.
Refines QA-11.

### Enjoyability

Positive engagement is an independent quality attribute. Refines QA-13.

A simple Mission should feel simple. A complex organisational programme should
remain expressible without fundamentally different coordination mechanics.

## Principles the founding direction adds

### Affordances for serendipity

Protect the freedom to explore, disagree and experiment. Do not mandate or
measure spontaneous creativity.

### One authoritative home per knowledge item

Each item of architectural knowledge lives in one place and is referenced
elsewhere, not copied. Decisions, tests and compatibility mechanisms that have
been replaced do not keep authority silently; they are retired or explicitly
superseded.
