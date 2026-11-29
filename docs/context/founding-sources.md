---
title: Founding source records
description: The finite set of records that carry Wayfinder's founding intent, how each is used, and how source material differs from ratified architectural knowledge.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Context
kind: Reference
tags: [founding-baseline, source-record, authority]
related:
  - context/inception-dossier
  - context/inception-brief
  - context/architect-rulings-2026-11-29
  - context/strategic-domain-proposal
  - context/strategic-domain-design-brief
  - ref: adr/0001-architectural-authority-and-knowledge-lifecycle
    note: The approval act that turns a proposal into ratified knowledge.
  - ref: adr/0002-founding-logical-architecture
    note: The proposal to ratify the founding baseline.
---

# Founding source records

> [!NOTE]
> **Perspective: source record index.** Established on the Architect's ruling of
> 2026-11-29 ([rulings](./architect-rulings-2026-11-29.md), section 1). It lists
> sources; it ratifies nothing.

Where a page says **the founding direction** or **the founding sources**, it
means records 1 to 4 below and nothing else. Records 5 and 6 are later records
supplied by the Architect on 2026-11-29. They are kept as source records, but
whether they belong to the founding set is open (conflict C-05 on the
[conflicts page](../plans/strategic-design-conflicts.md)). Until the Architect
answers, they are not founding sources and no page cites them as founding intent.

| # | Record | What it is | Where |
|---|---|---|---|
| 1 | Repository README | The public statement of purpose and principles | [`README.md`](https://github.com/spec-kitty/wayfinder/blob/main/README.md) |
| 2 | Inception dossier | The founding design baseline selected by the owner, 2026-11-29 | [inception dossier](./inception-dossier.md) |
| 3 | Inception brief | The operator's brief for the inception and its repository conventions, 2026-11-29 | [inception brief](./inception-brief.md) |
| 4 | Architect's rulings | Two records, both of 2026-11-29: the rulings on the inception review, and the answers Q-09 to Q-13 | [rulings of 2026-11-29](./architect-rulings-2026-11-29.md); [answers Q-09 to Q-13](../plans/open-decisions.md#questions-for-the-operator) |
| 5 | Strategic domain decomposition proposal | Draft, not ratified: a proposal of the Architect and Kira, 2026-11-29. Standing open (C-05) | [strategic domain decomposition proposal](./strategic-domain-proposal.md) |
| 6 | Strategic domain design brief | Assignment: the Architect's assignment to prepare the documentation for strategic domain design, 2026-11-29. Standing open (C-05) | [strategic domain design brief](./strategic-domain-design-brief.md) |

The set is finite. The operator's answers Q-01 to Q-08 and Q-14 in the same table settle
how this repository is run; they are not a founding source. A new source joins it only when the Architect supplies or
names it and it is committed here as a source record, with this table updated in
the same change.

## Source material is not ratified knowledge

- **A source record carries intent.** It is kept as given and is not edited to
  follow later decisions.
- **A knowledge page elaborates the sources.** While it is `draft`, or an ADR is
  *Proposed*, it is a proposal, however faithfully it follows a source.
- **Ratification is a separate act.** Only the approval act of
  [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
  makes a page or an ADR approved architectural knowledge. Being quoted from a
  founding source does not.
- **Where the sources are silent**, a page records a question for the Architect.
  It does not fill the gap from elsewhere.

## What is not a founding source

- **The architecture-recovery investigation** in the Spec Kitty core repository,
  including the direction and steer documents filed in its folder. It is
  reference evidence about the existing system and about how the direction was
  reached. A statement does not become intended architecture by appearing there.
- **Existing code, tests, decision records and tracker issues** of any component.
- **Process guidance** given to the sessions that work on this repository.

## The operator-experience principles

The six operator-experience principles on the [principles](./principles.md#operator-experience)
page were first written down in a steer that is filed with the investigation.
The Architect ruled on 2026-11-29 that they are retained as intended
architectural direction, and that their authority is to come from explicit
ratification, not from where they were first recorded
([rulings](./architect-rulings-2026-11-29.md), section 1). Until that
ratification they are proposals, like the rest of the principles page.
