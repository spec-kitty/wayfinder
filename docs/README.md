---
okf_version: "0.2"
title: Wayfinder — Architectural Knowledge
description: Root index of Wayfinder, the architectural knowledge base of the Spec Kitty ecosystem, in its inception state.
doc_status: draft
updated: 2026-11-29T00:00:00Z
kind: Hub
agent:
  priority: 1
---

# Wayfinder — Architectural Knowledge

Wayfinder holds the ecosystem-level architectural knowledge of Spec Kitty. Today
that is its vision, logical boundaries, and candidate quality attributes,
invariants and acceptance scenarios. Allocating expectations to components is
part of its purpose and is not done yet
([D-05](./plans/open-decisions.md#d-05-allocation-and-verification-bindings),
[D-11](./plans/open-decisions.md#d-11-packaging-and-deployment)). The repository
[README](https://github.com/spec-kitty/wayfinder/blob/main/README.md) states its public purpose.

> [!IMPORTANT]
> **Inception state.** Every page in this tree except ADR-0001 is `draft`, and
> nothing here is approved architecture yet. How approval works is decided:
> [ADR-0001](./adr/0001-architectural-authority-and-knowledge-lifecycle.md),
> accepted 2026-11-29. All other ADRs are *Proposed*.
>
> The owner selected the description in the
> [inception dossier](./context/inception-dossier.md) as the founding baseline.
> That selects a source. It does not approve the pages that elaborate it: the
> dossier itself says detailed designs "remain subject to explicit approval".

## Sections

- [Context](./context/) — vision, principles and terminology. Start with the
  [vision](./context/vision.md).
- [Architecture](./architecture/) — the candidate domain decomposition and
  bounded contexts, the seven logical responsibilities and their illustrative
  mapping to the domains, the coordination semantics, the candidate quality
  attribute, invariant and acceptance registers, and what was observed of the
  existing implementation.
- [Decision Records](./adr/) — architectural decisions, accepted or proposed.
- [Plans](./plans/) — the elaboration model, the architectural decisions needed
  next, and the agenda for the design sessions.
- [Operations](./operations/) — how this repository is protected and validated.
- [Changelog](./changelog/) — dated record of notable changes.

## Strategic design views

Proposed on 2026-11-29 by the Architect and Kira, draft and not ratified. Every
domain, boundary and mapping in them is a candidate. The proposal calls its three
views "perspectives", a word this site already uses for a page's standing
([C-01](./plans/strategic-design-conflicts.md#c-01-perspective-names-two-different-triples)).

1. [Strategic domain decomposition](./architecture/domain-decomposition.md) —
   the candidate domains of collaborative work coordination.
2. [Domain language](./architecture/domain-language.md) — which concepts belong
   to which candidate domain.
3. [Bounded context canvases](./architecture/contexts/README.md) — the template
   and the candidate Mission Coordination canvas.
4. [Domain-to-responsibility mapping](./architecture/domain-responsibility-mapping.md)
   — illustrative, not an allocation.
5. [Architectural elaboration](./plans/architectural-elaboration.md) — the
   seven-step model of design dependencies.
6. [Design session agenda](./plans/design-sessions.md) — the questions, starting
   with "What exactly is a Mission, independently of the system that coordinates
   it?"

Where the proposal and the earlier pages disagree is listed in
[strategic design conflicts](./plans/strategic-design-conflicts.md).

## How to read a page

A page's opening note says **what it describes**, and its metadata says
**whether it is approved**
([ADR-0001](./adr/0001-architectural-authority-and-knowledge-lifecycle.md) §4).

| Perspective | Meaning | Where |
|---|---|---|
| Approved current architecture | The authorised present baseline | None yet |
| Intended architecture | The desired structure and its evolution | [Context](./context/), [Architecture](./architecture/), [Plans](./plans/) |
| Observed implementation | Evidence of how the system is built and behaves today | [Observed implementation](./architecture/observed-implementation.md) |

A **proposal** is not a fourth perspective here. It is the approval state of a
page with `doc_status: draft` or an ADR with status *Proposed*: every page and
ADR in this tree except ADR-0001. The founding sources list proposals as a
fourth perspective; ADR-0001 §4 records them as an approval state.

Source records, [Operations](./operations/) and the [Changelog](./changelog/)
hold no architectural knowledge and carry none of the three perspectives.

Differences between perspectives are stated, not silently reconciled.

## Sources

- The founding sources: four records, listed in
  [founding source records](./context/founding-sources.md). They carry intent;
  they are not ratified knowledge.
- Convention: Doc Kitty
  [`docs/context/convention.md`](https://github.com/spec-kitty/doc-kitty/blob/1acc49fbe209436d3c1666a86e8b3960ee19e5ac/docs/context/convention.md)
  at commit `1acc49f`.
- Reference evidence: the architecture-recovery investigation in
  [`spec-kitty/spec-kitty`](https://github.com/spec-kitty/spec-kitty/tree/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28)
  at commit `b77416b`. It is evidence, not design.

## Contributing

See [CONTRIBUTING.md](https://github.com/spec-kitty/wayfinder/blob/main/CONTRIBUTING.md) for issues, proposals and approval.
