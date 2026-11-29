---
title: Observed implementation
description: What the architecture-recovery investigation observed of the existing implementation, set against the candidate registers, with the provenance of its 41 inferred guarantees.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Reference
tags: [evidence, observed-implementation]
related:
  - architecture/acceptance-scenarios
  - architecture/invariants
  - plans/open-decisions
sources:
  - resource: https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/21-consolidated-writeup.md
    title: Consolidated writeup of the architecture recovery investigation
  - resource: https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/11-test-suite-recovery-strategy.md
    title: Test suite recovery strategy (the 41 inferred guarantees)
sidebar:
  order: 9
---

# Observed implementation

> [!WARNING]
> **Perspective: observed implementation (evidence).** Every statement on this
> page is evidence from the architecture-recovery investigation, as reported by
> that investigation. None is intended architecture, and none is re-verified
> here. Use it to challenge assumptions and find obstacles, not to derive design.

## Source and how to cite it

The investigation is in `spec-kitty/spec-kitty` at commit
[`b77416b`](https://github.com/spec-kitty/spec-kitty/tree/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28),
under `docs/reports/architecture-recovery-assessment/2026-11-28/`. Below, `[21 §2.6]`
means section 2.6 of `21-consolidated-writeup.md` in that folder, and so on. The
investigation grades each finding (read, checked, relayed, estimate); the grade
is given where it matters. It records statements to disregard in
`18-planning-reset.md` §L and `19-dialectic-record.md` §7; none of those is used
here. No usage figures exist, and none is used.

The investigation names the releases differently. This page writes **the legacy
release (4.0.0)** and **the successor (5.0)**. The names follow the operator's
release rulings R1 to R5 of 2026-11-29, which are held in the Spec Kitty core
repository at
[`docs/reports/architecture-recovery-assessment/2026-11-28/direction/rulings-2026-11-29e.md`](https://github.com/spec-kitty/spec-kitty/blob/main/docs/reports/architecture-recovery-assessment/2026-11-28/direction/rulings-2026-11-29e.md)
(added there by commit `061b407`, later than the commit `b77416b` pinned above).
Those rulings are evidence for the naming only. They are not a
[founding source](../context/founding-sources.md). The
[dossier](../context/inception-dossier.md#10-two-independent-development-tracks)
was written before them: it calls the 4.0.0 naming a recommendation, "not owner
rulings", and says "exact version numbering is secondary".

## Obstacles by scenario

Each row is an observed obstacle to a candidate scenario. An obstacle is not a
defect of the design and not automatically a defect of the implementation; its
disposition is a separate decision.

| Scenario | Observed | Source |
|---|---|---|
| AS-01, AS-02 | The nine state names are fixed in Events in nine places and in 71 core source files; several rules depend on a state name (relayed and checked). | [21 §2.7] |
| AS-01, AS-02 | Charter's contracts define lifecycle, guard and executable-asset kinds, and a foundation pack ships the nine-state lifecycle as data; core reads none of it, and no component runs an asset (checked). | [21 §2.7] |
| AS-01 | A research Mission stalls at a guard with no documented producer (checked by replay). | [21 §2.3, §2.9] |
| AS-01 | Built-in mission types bypass the extension mechanism in ten cases (read). | [21 §2.4] |
| AS-03 | No existing promise or guarantee covers recursive delegation to a child Mission. | [21 §1.7] |
| AS-04 | For work packages the event log is already the authority; for Mission-level state the ledger holds nothing that is read (relayed). | [21 §2.6] |
| AS-04 | 148 of 817 committed status snapshots differ from what their log reduces to (relayed). | [21 §2.6] |
| AS-05 | Core has no application layer; other interfaces call the command function, capture its printed output, or re-implement the operation. Three doors move a work package with different guards (relayed and read). | [21 §2.5] |
| AS-06, AS-07 | The status log is a tracked file on code branches, and sits under at least nine other obstructions (relayed). | [21 §2.5] |
| AS-07 | The CLI prints 56 git remedies to the operator (relayed). | [21 §2.5] |
| AS-08 | Entry points enforce different rule sets; the investigation calls this its most dangerous duplication pattern (read). | [21 §2.4] |

## Observed allocation to repositories

Which repository holds which mechanism today is recorded in [21 §2.1]. The
investigation records Charter and Events repositories as the authorities for
their concerns, with core as a consumer [21 §1.1]. Wayfinder does not map the
seven logical responsibilities onto repositories
([D-11](../plans/open-decisions.md#d-11-packaging-and-deployment)).

## The 41 inferred guarantees

**Provenance.** `11-test-suite-recovery-strategy.md` §2 lists 41 guarantees,
GP-01 to GP-41, inferred from existing tests in core. Each is one sentence a test
could assert.

**Status.** None is ratified [21 §2.8]. No source sorts them into the kinds the
[dossier](../context/inception-dossier.md#07-quality-attributes-and-assurance-philosophy)
lists for classifying tests (Product Promise, architectural invariant, component
contract, valuable implementation property, replaceable mechanism, historical
workaround, redundant or obsolete assertion). The investigation's own partial
classification reports, as an estimate, that 14 are stated on git, 6 are of
general intent in git or nine-lane wording, 20 are "candidates for universal
guarantees" and 1 is about packaging [21 §2.8].

**Treatment here.** They are not imported into the
[invariant register](./invariants.md) or the
[acceptance scenarios](./acceptance-scenarios.md). They remain evidence of past
intent. Whether any becomes a Wayfinder expectation, a Product Promise or a
component contract is [D-04](../plans/open-decisions.md#d-04-ratification-of-expectations).

## Gaps the evidence exposes

These are gaps between the founding direction and what exists. They are recorded
for architectural consideration, not answered.

1. **No guarantee for the core domain objects.** No promise exists for a Mission,
   a work package, a transition, a review or a landing [21 §2.8].
2. **Capabilities with no guarantee.** Nine documented capabilities have no
   entry in the 41, among them a human accepting a Mission [21 §2.8].
3. **Two of the investigation's own candidate fitness criteria have no promise
   anywhere**: changing hierarchy and terminology without changing execution
   semantics, and recursive delegation [21 §1.7]. The criteria are the
   investigation's list, not a Wayfinder register. Recursive delegation is
   candidate scenario AS-03; the first has no Wayfinder entry.
4. **Fragmented promise stores.** A central store holds two candidate pages;
   87 identifiers live elsewhere, and four carry two verdicts [21 §2.8].
5. **Actor identity.** The actor is a string the caller asserts, and the one
   external client records every transition of a run under one actor [21 §2.2,
   §2.5]. This bears on INV-09 and on what makes an outcome count as evidence.
6. **Failure modes of a new design** are not covered by any historical test. The
   investigation names three for its own candidate design, not for the founding
   design, for example an event rejected after it moved a branch [`11` §2.3].
