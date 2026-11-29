---
title: Historical implementation evidence
description: Pointers to the architecture-recovery investigation in the Spec Kitty core repository, kept for provenance and rationale. Wayfinder does not describe the existing implementation.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Reference
tags: [evidence, provenance, observed-implementation]
related:
  - architecture/acceptance-scenarios
  - architecture/invariants
  - plans/open-decisions
  - ref: context/architect-response-2026-11-29-strategic-design
    note: Section 4 rules that implementation descriptions belong outside Wayfinder.
  - adr/0003-wayfinder-scope-authority-and-views
sources:
  - resource: https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/21-consolidated-writeup.md
    title: Consolidated writeup of the architecture recovery investigation
  - resource: https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/11-test-suite-recovery-strategy.md
    title: Test suite recovery strategy (the 41 inferred guarantees)
sidebar:
  order: 9
---

# Historical implementation evidence

> [!WARNING]
> **Not a description of the existing implementation.** A reference page. It
> points to historical observations and implementation evidence held outside
> Wayfinder, for provenance and rationale only. The Architect ruled on
> 2026-11-29 that Wayfinder "is not a repository for comprehensive descriptions
> of existing implementations", and that such descriptions "belong in
> investigation records or the relevant component repositories"
> ([response](../context/architect-response-2026-11-29-strategic-design.md),
> section 4). Nothing referenced here is intended architecture, and nothing is
> derived from it. The page keeps its path and its linked headings so that
> existing references still resolve. ADR-0003 is accepted, and under its
> decision 2 this page is a reference page: evidence cited for provenance, not a
> kind of Wayfinder page. It retires the observed-implementation perspective of
> ADR-0001 §4.

## Where the evidence lives

The architecture-recovery investigation is in `spec-kitty/spec-kitty` at commit
[`b77416b`](https://github.com/spec-kitty/spec-kitty/tree/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28),
under `docs/reports/architecture-recovery-assessment/2026-11-28/`. Its
consolidated writeup is `21-consolidated-writeup.md`; the release naming rulings
it refers to are in its `direction/` folder. Cite a finding there by file and
section, for example `21 §2.6`. Nothing is moved into this repository.

## Obstacles by scenario

The investigation's observations of obstacles to the behaviours the candidate
[acceptance scenarios](./acceptance-scenarios.md) describe are in
[`21-consolidated-writeup.md`](https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/21-consolidated-writeup.md)
§2.3 to §2.9.

## The 41 inferred guarantees

The 41 guarantees GP-01 to GP-41, inferred from existing tests in core, are
listed in
[`11-test-suite-recovery-strategy.md`](https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/11-test-suite-recovery-strategy.md)
§2. None is ratified, and none is imported into the [invariants](./invariants.md);
what becomes of them is [D-04](../plans/open-decisions.md#d-04-ratification-of-expectations).
