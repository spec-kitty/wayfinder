---
title: Distinctions to preserve
description: Eight conceptual distinctions to keep during architectural elaboration, and the diagram relating objective, Mission, Mission type, active Charter and fulfilment.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Guide
kind: Explanation
tags: [design-guidance, distinctions, mission, charter, candidate]
sidebar:
  order: 3
related:
  - handbook
  - handbook/design-sessions
  - research
  - context/glossary
  - architecture/domain-language
  - plans/strategic-design-conflicts
  - ref: context/architect-brief-2026-12-01-design-handbook
    note: Section 3.3 holds the table and diagram, reproduced here unchanged.
---

# Distinctions to preserve

> [!IMPORTANT]
> **Design guidance. Not ratified architecture.** The table and the diagram
> are the Architect's, from the
> [brief of 2026-12-01](../context/architect-brief-2026-12-01-design-handbook.md),
> section 3.3, reproduced unchanged. The brief describes them as "design guidance
> emerging from the Architect's discussions with Kira and the Operation Rosetta
> research", and adds: "These are distinctions to preserve during architectural
> elaboration. Their detailed semantics and responsibility allocation remain
> subject to design." This page defines no term; definitions stay in the
> [glossary](../context/glossary.md), whose current entries for Mission,
> Mission type and Fulfilment were written before this guidance and are not
> reconciled with it here. It is `draft`.

## The eight distinctions

| Distinction | Design guidance |
|---|---|
| Objective and Mission | An objective describes what we seek. A Mission is a particular undertaking in pursuit of an objective. An objective does not intrinsically determine Mission granularity. |
| Mission type and Mission | A Mission type is a reusable definition of how an undertaking may be conducted. A Mission is a particular undertaking, not the reusable definition. |
| Work definition and coordination | Defining how work may be conducted is distinct from coordinating a particular undertaking. |
| Governance applicability and compliance | Establishing that governance applies does not establish that the work complies with it. |
| Guidance and judgement | Guidance and values inform judgement without silently assuming decision-making authority. |
| Competency and authority | Suitability to perform work does not intrinsically confer authority to make decisions. |
| Vocabulary availability and contextual meaning | Access to vocabulary does not establish which meaning applies in a particular context. |
| Lifecycle termination and fulfilment | Reaching a terminal lifecycle state does not establish that the undertaking fulfilled its objective. |

## How the concepts relate

```mermaid
flowchart TD
    O["Objective<br/>What we seek"] -->|motivates| M["Mission<br/>A particular undertaking"]
    T["Mission type<br/>Reusable recipe"] -->|structures| M
    C["Active Charter<br/>Applicable governance"] -->|governs| M
    M -->|assessed for| F["Fulfilment<br/>What was accomplished"]
```

The diagram expresses conceptual relationships. It does **not** prescribe:

- **cardinality** (how many Missions pursue one objective, or the reverse);
- **persistence** (what is stored, or where);
- **runtime dependencies** (which component calls which);
- **a mandatory execution sequence** (that one box happens before another).

## Each distinction in an everyday case

The cases below only show what each distinction separates. They are
illustrations, not definitions and not requirements.

| Distinction | A case where the two come apart |
|---|---|
| Objective and Mission | "Publish this memoir" is what a publisher seeks. Whether that is one undertaking, or one for editing and another for the launch, is not settled by the objective. |
| Mission type and Mission | "How we take a book from manuscript to print" is reusable. The work on one particular memoir this spring is not. |
| Work definition and coordination | Writing down that a legal read comes before printing is one activity. Noticing that this memoir's legal read is still outstanding is another. |
| Governance applicability and compliance | The libel policy applies to every memoir. That says nothing yet about whether this memoir was actually cleared. |
| Guidance and judgement | "Preserve the author's voice" and "follow house style" both guide a copy editor. Neither decides the case where they pull apart; whoever holds that decision does. |
| Competency and authority | An experienced copy editor is well placed to spot a libel risk. That does not make the clearance theirs to give. |
| Vocabulary availability and contextual meaning | Both the editorial and the legal glossary define "release". Having both to hand does not say which one a given sentence means. |
| Lifecycle termination and fulfilment | The book's production schedule reached its last step. Whether the publisher got what it sought is a separate question. |

## Where these came from, and how far that goes

The Architect records these as emerging from the Architect's discussions with Kira and
the Operation Rosetta research. That research is evidence about what exists;
it is not the source of authority for this page. See
[research evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md) for what it is and how far it
can be trusted.

## What is not settled here

The detailed semantics of every term in the table, and which responsibility
holds what, remain subject to design. Related open questions are kept in the
[design session companion](../plans/design-sessions.md), the
[discussion agenda](../plans/discussion-agenda.md) and the
[remaining uncertainties](../plans/strategic-design-conflicts.md#remaining-uncertainties).
