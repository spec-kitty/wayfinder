---
title: Strategic domain design
description: The Architect and Kira's strategic domain proposal kept as a source record and set out as candidate views, a canvas template, a seven-step elaboration model and an agenda.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Changelog
kind: Changelog
tags: [strategic-design, elaboration, candidate]
related:
  - context/strategic-domain-proposal
  - context/strategic-domain-design-brief
  - architecture/domain-decomposition
  - architecture/contexts
  - plans/architectural-elaboration
  - plans/design-sessions
  - plans/strategic-design-conflicts
---

# 2026-11-29 — Strategic domain design

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. **Everything added is a candidate or a proposal**: every new page is
> `draft`, no domain, boundary or mapping is decided, and accepted ADR-0001 is
> unchanged.

The Architect supplied the proposal "Wayfinder: Strategic domain decomposition"
(the Architect and Kira, "Draft — not ratified") with an assignment to prepare
the documentation for it. A squad formalised and organised it; it did not decide
the domain model.

## What was added

- **Two source records.** The
  [proposal](../context/strategic-domain-proposal.md) and the
  [assignment](../context/strategic-domain-design-brief.md), verbatim, listed as
  later records on [founding sources](../context/founding-sources.md).
- **Problem space, candidates.**
  [Strategic domain decomposition](../architecture/domain-decomposition.md): the
  three views, the candidate domain map with its candidate classifications, and the
  candidate domain responsibilities. [Domain language](../architecture/domain-language.md):
  which concept belongs to which candidate domain; it defines nothing. The
  [glossary](../context/glossary.md) gains proposed entries only where the
  proposal has quotable wording.
- **Semantic boundaries, candidates.** [Bounded contexts](../architecture/contexts/README.md),
  a reusable canvas [template](../architecture/contexts/template.md) adapted from
  the DDD Crew Bounded Context Canvas, and the
  [Mission Coordination](../architecture/contexts/mission-coordination.md) canvas
  as a worked candidate example. Fields the proposal leaves empty say so. On the
  site the canvas is laid out as panels by a stylesheet, from the same Markdown.
- **Traceability, illustrative.** The
  [domain-to-responsibility mapping](../architecture/domain-responsibility-mapping.md):
  contributions, not runtime dependencies, data ownership or an approved
  allocation. The seven logical responsibilities are unchanged.
- **Elaboration model.** The seven-step model of proposal section 7 replaces the
  five-step model in the README and in
  [architectural elaboration](../plans/architectural-elaboration.md).
- **Design sessions.** A [discussion agenda](../plans/design-sessions.md) of 62
  questions in seven sessions and a group on the proposal itself, starting with
  "What exactly is a Mission, independently of the system that coordinates it?"
- **Conflicts.** [Strategic design conflicts](../plans/strategic-design-conflicts.md)
  lists 24 places where the proposal and the earlier pages disagree, each with a
  question for the Architect.
- **Indexes.** The docs index gains a "Strategic design views" entry point; the
  Architecture and Plans indexes list the new pages in reading order.

## Decisions taken to place the material

The coordinator of the squad took three decisions. They are recorded on the
[conflicts page](../plans/strategic-design-conflicts.md#recorded-facts-how-the-material-was-placed)
so that the Architect can overrule them.

1. **Source records.** The proposal and the assignment are committed verbatim as
   records 5 and 6. Whether the proposal is a founding source stays open (C-05).
   No PDF is committed.
2. **Renames.** `responsibility-allocation.md` became
   `domain-responsibility-mapping.md`, and `_canvas-template.md` became
   `contexts/template.md`. A domain-language page is created and holds no
   definitions.
3. **README diagram.** The README is a founding source. Its elaboration diagram is
   replaced on the Architect's explicit instruction (assignment item 4); its
   surrounding prose is kept, with the sentence "Assurance informs earlier design;
   it is not postponed until the end." added.
