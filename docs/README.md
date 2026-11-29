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

Wayfinder holds the ecosystem-level architectural knowledge of Spec Kitty: its
vision, logical boundaries, quality attributes, invariants, acceptance scenarios
and the allocation of expectations to components. The repository
[README](https://github.com/spec-kitty/wayfinder/blob/main/README.md) states its public purpose.

> [!IMPORTANT]
> **Inception state.** Every page in this tree except ADR-0001 is `draft`, and
> nothing here is approved architecture yet. How approval works is decided:
> [ADR-0001](./adr/0001-architectural-authority-and-knowledge-lifecycle.md),
> accepted 2026-11-29. All other ADRs are *Proposed*.

## Sections

- [Context](./context/) — vision, principles and terminology. Start with the
  [vision](./context/vision.md).
- [Architecture](./architecture/) — the seven logical responsibilities, their
  coordination semantics, the candidate quality attribute, invariant and
  acceptance registers, and what was observed of the existing implementation.
- [Decision Records](./adr/) — architectural decisions, accepted or proposed.
- [Plans](./plans/) — the architectural decisions needed next.
- [Operations](./operations/) — how this repository is protected and validated.
- [Changelog](./changelog/) — dated record of notable changes.

## How to read a page

Each page says which knowledge perspective it belongs to:

| Perspective | Meaning | Where |
|---|---|---|
| Approved current architecture | The authorised baseline | None yet |
| Intended architecture | The desired structure and its evolution | [Architecture](./architecture/), [Plans](./plans/) |
| Observed implementation | Evidence of how the system is built and behaves today | [Observed implementation](./architecture/observed-implementation.md) |
| Proposal | A candidate change awaiting explicit approval | Every page and ADR in this tree, until approved |

Differences between perspectives are stated, not silently reconciled.

## Sources

- The founding design baseline: the repository README and the
  [architectural inception dossier](./context/inception-dossier.md) of
  2026-11-29, transcribed from the PDF the operator supplied.
- Convention: Doc Kitty
  [`docs/context/convention.md`](https://github.com/spec-kitty/doc-kitty/blob/1acc49fbe209436d3c1666a86e8b3960ee19e5ac/docs/context/convention.md)
  at commit `1acc49f`.
- Reference evidence: the architecture-recovery investigation in
  [`spec-kitty/spec-kitty`](https://github.com/spec-kitty/spec-kitty/tree/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28)
  at commit `b77416b`. It is evidence, not design.

## Contributing

See [CONTRIBUTING.md](https://github.com/spec-kitty/wayfinder/blob/main/CONTRIBUTING.md) for issues, proposals and approval.
