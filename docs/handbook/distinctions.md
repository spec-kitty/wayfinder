---
title: Distinctions to preserve
description: Eight conceptual distinctions to keep during architectural elaboration, and the diagram relating objective, Mission, Mission type, active Charter and fulfilment.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Guide
kind: Explanation
tags: [design-guidance, distinctions, mission, charter, candidate]
sidebar:
  order: 3
related:
  - handbook
  - handbook/design-sessions
  - context/glossary
  - architecture/domain-language
  - plans/strategic-design-conflicts
  - ref: context/architect-brief-2026-12-01-design-handbook
    note: Section 3.3 holds the table and diagram, reproduced here unchanged.
---

# Distinctions to preserve

Eight pairs of ideas that are easy to confuse and must be kept apart while
the architecture is elaborated, and a diagram that relates objective, Mission,
Mission type, Active Charter and fulfilment.

The table and the diagram are the Architect's, reproduced unchanged from the
[brief of 2026-12-01](../context/architect-brief-2026-12-01-design-handbook.md),
section 3.3. The brief adds: "These are distinctions to preserve during
architectural elaboration. Their detailed semantics and responsibility
allocation remain subject to design." This page defines no term; definitions
are in the [glossary](../context/glossary.md).

> [!NOTE]
> **Since 11 December 2026.** The Architect's direction of that date refines
> "Objective and Mission" and "Mission type and Mission": the committed
> pursuit is an Undertaking, and a Mission is one arrangement for coordinating
> it. The table and diagram are left as supplied; the current picture is on
> [undertakings and coordination](../architecture/domain/undertakings-and-coordination.md)
> (UKR-02 in the [register](../architecture/domain/untangled-kitty-reconciliation.md#mission-undertaking-and-coordination)).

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

## What the Architect has since clarified

On 2026-11-30 the Architect clarified three of these terms, as recorded in the
collection prepared by the Architect's advisers and handed over on 2026-12-01
(the advisers' collection;
[reconciliation direction](../context/architect-direction-2026-12-01-reconciliation.md)).
These are confirmed distinctions. They are not ratified definitions.

- **Objective, Mission type, Mission.** An objective is what is sought. A
  Mission type is a reusable definition, Charter's *recipe*, of how an
  undertaking may be conducted. A Mission is a particular undertaking in
  pursuit of an objective.
- **A goal is not yet a Mission.** "Write a book about architectural
  decision-making" is a goal pending allocation to a Mission type. It may be
  pursued through one Mission or through several, depending on the granularity
  chosen and the Mission types used. A goal is not automatically a commissioned
  Mission. No fixed depth and no mapping of one goal to one Mission is implied;
  the single Mission box in the diagram does not limit this.

Open: how a goal is allocated to a Mission type, what commissioning is, how
fulfilment relates to terminality, and what a revision of the applicable
Charter means for a Mission already under way.

*What Charter's own documents say.* This is reported from Charter, not decided
here. Charter's [conceptual model](https://github.com/spec-kitty/spec-kitty-charter/blob/main/docs/context/conceptual-model.md) and [glossary](https://github.com/spec-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md) describe Mission
types as activated recipes whose steps request roles, not fixed specialist
profiles. The glossary records one Active Charter per project, not an
independently activated Charter per Mission; the Mission type contributes
recipe ingredients in context during execution.

*A difference in provenance.* The advisers' collection keeps the diagram
above as a "candidate conceptual relationship" retained from a design
conversation with an adviser. This page gives it as the Architect's, from the
brief. Both descriptions are recorded; the diagram is identical.

How Missions compose, and what the Architect confirmed about recursion, is on
[coordination semantics](../architecture/coordination-semantics.md#recursive-composition).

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

The Architect records these as emerging from the Architect's discussions with an adviser and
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
