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
  - ref: context/founding-sources
    note: The standing of the six operator-experience principles.
  - ref: context/architect-rulings-2026-11-29
    note: Section 1 retains the operator-experience principles as intended direction.
sources:
  - resource: https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/direction/steer-2026-11-29.md#9-operator-experience-and-system-feel
    title: Evidence only - the steer of 2026-11-29, section 9, where the six operator-experience principles were first recorded. Not a founding source.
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

Six principles say how Spec Kitty should feel to use. The Architect retained
them as intended architectural direction in the
[rulings of 2026-11-29](./architect-rulings-2026-11-29.md) (section 1). Their
authority is to come from explicit ratification, which has not been given: until
then they are proposals
([founding source records](./founding-sources.md#the-operator-experience-principles)).
They were first written down in a steer filed with the architecture-recovery
investigation (see `sources`). That steer is evidence of where the wording came
from. It is not a founding source and gives the principles no authority.

The principles refine the candidate quality attributes [QA-11 usability](../architecture/quality-attributes.md#qa-11-usability),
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
judgement matters. Refines QA-11. The dossier's principle "Operator experience
matters" has nearly the same wording
([section 02](./inception-dossier.md#02-vision-and-design-principles)). The
[inception brief](./inception-brief.md#quality-attributes-for-initial-consideration)
adds: preserve deliberate friction where judgement, safety or governance
requires a stop, and do not optimise indiscriminately for fewer interactions.

### Interaction continuity

Retain identity, context, intent and progress across interaction surfaces.
Refines QA-11.

### Enjoyability

Positive engagement is an independent quality attribute. Refines QA-13.

> [!NOTE]
> **Retained as intended direction.** The same steer also says: "A simple mission
> should feel simple. A complex organisational programme should remain
> expressible without requiring fundamentally different coordination mechanics."
> That sentence is not one of the six principles. The Architect's
> [answer Q-12](../plans/open-decisions.md#questions-for-the-operator) of
> 2026-11-29 retains it as intended direction; it is not approved under ADR-0001
> while this page is `draft`.

## Principles the inception dossier adds

Both are from the [inception dossier](./inception-dossier.md): the first from
section 02, the second from section 09.

### Affordances for serendipity

Protect the freedom to explore, disagree and experiment. Do not mandate or
measure spontaneous creativity.

### One authoritative home per knowledge item

Each item of architectural knowledge lives in one place and is referenced
elsewhere, not copied. Decisions, tests and compatibility mechanisms that have
been replaced do not keep authority silently; they are retired or explicitly
superseded.
