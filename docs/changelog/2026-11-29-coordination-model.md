---
title: Coordination model proposed
description: The coordination semantics page rewritten as one proposed model, with ADR-0003 proposing answers to D-06, D-07 and D-08 inside it. Nothing is approved.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Changelog
kind: Changelog
tags: [coordination-model, elaboration]
related:
  - architecture/coordination-semantics
  - adr/0003-coordination-model
  - plans/architectural-elaboration
  - plans/open-decisions
---

# 2026-11-29 — Coordination model proposed

**Coordination has a proposed model.** The first two steps of the Architect's
elaboration order, Mission definition and coordination semantics, are
elaborated as one model, reaching into execution and outcomes only as far as
coherence needs. Everything in it is a proposal: the page is `draft` and
ADR-0003 is *Proposed*. D-06, D-07 and D-08 stay open.

## What changed

- **Coordination semantics rewritten.**
  [Coordination semantics](../architecture/coordination-semantics.md) now sets
  out what a Mission definition holds, what a transition means (request, guard,
  action, execution outcome, evidence), the semantic floor, pending transitions,
  the two kinds of failure, refusal, recovery, delegation to a child Mission and
  binding to a definition revision. Every statement names its source. Fifteen
  points go beyond the sources; each is marked P-01 to P-15 as a proposal of
  the elaboration. The page ends with what the model does not cover.
- **ADR-0003 proposed.**
  [ADR-0003](../adr/0003-coordination-model.md) proposes the model as one
  decision and treats D-06, D-07 and D-08 as its sub-decisions, each with
  options, what each option commits the system to, and a recommendation. It
  lists seven questions for the Architect.
- **Open decisions.** [D-06, D-07 and D-08](../plans/open-decisions.md#decisions-about-the-system)
  point at the proposal. Their status is unchanged.
- **Glossary.** Terms the model uses are added to the
  [glossary](../context/glossary.md); those that do not come from the sources
  are marked *(proposed)*.
- **Registers.** [Invariants](../architecture/invariants.md),
  [quality attributes](../architecture/quality-attributes.md) and
  [acceptance scenarios](../architecture/acceptance-scenarios.md) link to the
  model where they speak about coordination. No register entry was added or
  changed in meaning.
- **Elaboration inputs.** Four inputs the model takes up were removed from
  [elaboration inputs](../plans/elaboration-inputs.md): the tracker-mapping
  sentence, the undefined coordination terms, progression for work packages,
  and the two senses of "evidence" and "outcome". Questions the model leaves,
  the allocation questions it raises and the candidate invariants and scenarios
  it suggests were added, marked "model".
- **Elaboration plan.** [Architectural elaboration](../plans/architectural-elaboration.md)
  shows where each step now lives.
