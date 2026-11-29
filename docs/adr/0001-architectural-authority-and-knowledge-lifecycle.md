---
title: "ADR-0001: Architectural authority and the knowledge lifecycle"
description: "Proposed: how Wayfinder knowledge moves from proposal to approval, the single act that confers authority, and what never does."
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: ADR
kind: ADR
tags: [authority, approval, knowledge-lifecycle, proposal]
related:
  - adr/0002-founding-logical-architecture
  - plans/open-decisions
  - architecture/invariants
---

# ADR-0001: Architectural authority and the knowledge lifecycle

## Status

Proposed. Not approved. This record proposes the approval mechanism; it cannot
approve itself. It takes effect only when the human in charge accepts it as
described under *Decision* below.

## Context

Wayfinder is to be the authoritative ecosystem-level architectural knowledge
repository. The founding direction requires that:

- explicit human architectural approval confers authority, and distribution does
  not;
- a merged pull request, a closed issue or a label is not sufficient by itself;
- four perspectives stay distinct: approved current architecture, intended
  architecture, observed implementation and proposals;
- component repositories keep authority over their own contracts and design;
- no separate approval mechanism is created outside Wayfinder's own knowledge
  lifecycle, and no workflow engine or mandatory issue-state machine is added.

Doc Kitty, the convention Wayfinder follows, already provides a document
lifecycle (`doc_status`: `draft`, `active`, `deprecated`, `superseded`,
`durable`), a `verified` field holding `{by, at}` stamps with an actor, and, for
ADRs, a decision status in the body's `## Status` section, kept apart from the
document lifecycle. Accepted ADRs are immutable; they are superseded, never
edited.

The founding direction leaves open which single act approves, and who performs
it ([D-01](../plans/open-decisions.md#d-01-approval-act-and-accountable-role)).

## Decision (proposed)

### 1. Authority is conferred by one recorded act

An item of Wayfinder knowledge is **approved** when the human in charge records
the approval in the item itself, and that change is on `main`:

- **An ADR**: its `## Status` reads `Accepted`, with the date and the approver.
- **A knowledge page** (context, architecture, plans): its `doc_status` is
  `active`, and its frontmatter carries a `verified` entry whose `by` is the human
  in charge (`human:<id>`) and whose `at` is the approval instant.

Both markers must be authored or explicitly confirmed by the human in charge in
the pull request that introduces them. The merge carries the act; the merge
alone is not the act.

### 2. What never confers authority

The existence, repetition or distribution of a document; a merged pull request
that carries no approval marker; a closed issue; any label; a CI result; a
review by anyone other than the human in charge; an agent's statement.

### 3. Perspectives map onto the convention

| Perspective | Marked by |
|---|---|
| Proposal | `doc_status: draft`; an ADR with `## Status` *Proposed* |
| Intended architecture | An approved page whose opening note says *intended architecture* |
| Approved current architecture | An approved page whose opening note says *approved current architecture* |
| Observed implementation | A page whose opening note says *observed implementation*; never approved as design, only maintained as evidence |
| Retired | `doc_status: deprecated` or `superseded`, with the replacement in `related`; a superseded ADR names its successor |

### 4. Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Approved : human in charge records approval
    Proposed --> Withdrawn : withdrawn or declined
    Approved --> Superseded : replaced by an approved successor
    Approved --> Deprecated : no longer applies
    Superseded --> [*]
    Deprecated --> [*]
    Withdrawn --> [*]
```

Distribution is not a state. An approved expectation may be distributed at any
time; distributing it changes nothing about its status.

### 5. Identifiers and provenance

Register entries carry stable identifiers (`QA-nn`, `INV-nn`, `AS-nn`), never
reused. A component that receives an expectation cites the identifier and the
Wayfinder commit it was taken from (for example `INV-03@<sha>`). The component
decides how to verify it, in its own repository.

### 6. Issues, proposals, approval and delegated work

| Thing | What it is | Confers authority? |
|---|---|---|
| An issue | A request for architectural consideration: a conversation | No |
| A pull request with `draft` pages or *Proposed* ADRs | A proposed knowledge artefact | No |
| A page or ADR carrying the approval marker of §1 | An approved knowledge artefact | Yes, within Wayfinder's scope |
| Work in a component repository | Implementation delegated to that component, under its own governance | Over that component's contracts only |

### 7. Deviations

A difference between an approved expectation and observed implementation is a
**deviation**. It is not automatically a defect. Its disposition is one of: change
the implementation (delegated to the component), revise the architecture (a new
proposal here), or accept the deviation explicitly (recorded on the expectation's
page and approved like any other change).

### 8. The human in charge

The human in charge holds architectural decision authority for Wayfinder. Who
that is, and the actor id used in `verified`, are to be named on acceptance of
this record ([Q-02](../plans/open-decisions.md#questions-for-the-operator)).

## Consequences

### Positive

- Approval is visible in the item itself and in its history, with no registry or
  tool outside the convention.
- The four perspectives are distinguishable on every page.
- Contributors can propose freely: proposing never accidentally approves.

### Negative

- Every approval is a deliberate edit by one person, which is slower than
  approval by merge.
- Doc Kitty does not check that an `active` page carries a human `verified`
  entry; until a check exists, the rule relies on review.

### Risks

- `verified` normally means "checked as accurate"; reusing it as the approval
  stamp needs to be stated wherever it is read.
- A single human in charge is a bottleneck; delegation of approval is not
  covered here.

## Alternatives considered

### Approval by merge

Every merge to `main` approves what it carries. Not proposed: the founding
direction says a merged pull request is not sufficient by itself, and it would
make every proposal approved on landing.

### A separate approval register

A file or service listing approved items. Not proposed: it would be a second
approval mechanism beside the knowledge lifecycle, which the brief rules out,
and it would separate the approval from the item.

### Approval by label or issue state

Not proposed: labels and issue states are mutable, live outside the
repository's history, and the founding direction excludes them as authority.

### A custom `approved` document status

Doc Kitty allows a consumer to add statuses. Not proposed for now: `active` with
an approval stamp says the same within the canonical set. It remains an option
if review prefers an explicit status.

## References

- Doc Kitty convention, frontmatter and ADR status reconciliation:
  [`docs/context/convention.md`](https://github.com/spec-kitty/doc-kitty/blob/1acc49fbe209436d3c1666a86e8b3960ee19e5ac/docs/context/convention.md)
  at `1acc49f`; the `verified` field in
  [`docs/architecture/metadata-model.md`](https://github.com/spec-kitty/doc-kitty/blob/1acc49fbe209436d3c1666a86e8b3960ee19e5ac/docs/architecture/metadata-model.md).
- [CONTRIBUTING.md](../../CONTRIBUTING.md) applies this record to issues and
  pull requests.
- [INV-13](../architecture/invariants.md#inv-13-distribution-confers-no-authority).
