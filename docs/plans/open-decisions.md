---
title: Open decisions
description: The architectural decisions Spec Kitty needs next, and the questions this inception leaves for the operator, each with its source.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Plan
kind: Planning
tags: [decisions, questions, proposal]
related:
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0002-founding-logical-architecture
  - architecture/coordination-semantics
---

# Open decisions

> [!NOTE]
> These are review topics for the human in charge, not inception gates. Each
> names where it arose. "Investigation Q*n*" means row *n* of the open questions
> in section 4 of the investigation's
> [consolidated writeup](https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/21-consolidated-writeup.md#4-open-questions-for-wayfinders-inception).
> The investigation raised the questions; it does not answer them.

## Decisions about Wayfinder

### D-01 Approval act and accountable role

Which single act makes a Wayfinder item approved, and who performs it.
A proposal is in [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).
*Arose in:* founding direction; investigation Q1.

### D-02 Ratifying the founding baseline

Whether to accept [ADR-0002](../adr/0002-founding-logical-architecture.md), and
whether the founding records bind sentence by sentence or as direction.
*Arose in:* founding direction; investigation Q2.

### D-03 Scope of "approved current architecture"

Whether the approved current architecture includes descriptions of components as
built, or only responsibilities, authorities and decisions in force. Related:
whether earlier architecture material elsewhere in the ecosystem is marked
historical when Wayfinder is founded, and whether any investigation file moves
here. *Arose in:* investigation Q3, Q7, Q8.

### D-04 Ratification of expectations

Who ratifies a quality attribute, an invariant, an acceptance scenario and a
Product Promise; whether a user-observable guarantee is always a Product
Promise; and what becomes of the 41 inferred guarantees and the promise
identifiers held outside the promise store
([observed implementation](../architecture/observed-implementation.md#the-41-inferred-guarantees)).
*Arose in:* investigation Q4 to Q6.

### D-05 Allocation and verification bindings

How an expectation is allocated to a component and bound to its verification:
identifier plus revision, which repository owes which check, whether an
allocation index is generated or hand-written, and how a public pointer resolves
to a promise in a private store. Any consistency check stays optional and
design-time. *Arose in:* founding direction; investigation Q9, Q10.

## Decisions about the system

### D-06 Semantic floor and recursive fulfilment

Which meanings the engine fixes without knowing a state name. The candidate
floor: initial state, terminality, fulfilled versus unfulfilled outcome, pending
transition execution distinct from state. Open within it: dependency
satisfaction, cancellation, child fulfilment, and cycle prevention. Related: the
end state of today's built-in guards. *Arose in:* founding direction;
investigation Q12, Q13.

### D-07 Definition revision binding

Whether a running Mission keeps the definition revision it started with, and how
it moves to a newer one. *Arose in:* founding direction; investigation Q15.

### D-08 Transition request and outcome contract

Correlation, duplicate delivery, concurrency, durable requests, recovery,
cancellation, evidence validity, authorisation and actor identity: what makes an
executor's report count as evidence, and who certifies the guarantees of a
custom mission type. The contract itself belongs to the components that own it;
Wayfinder records the expectations. *Arose in:* founding direction;
investigation Q11, Q14.

### D-09 Ledger and artefact storage

Where the authoritative event record lives on the reference provider, whether
the record and Mission artefacts are located by separate rules, and which records
stay next to the code. *Arose in:* founding direction; investigation Q16.

### D-10 Neutral state readout

What a neutral state readout contains, and which readout a presentation surface
consumes. *Arose in:* investigation Q17.

### D-11 Packaging and deployment

How the seven logical responsibilities are packaged and deployed, decided after
the logical design. *Arose in:* founding direction; investigation Q19.

Investigation Q18 (running a Mission without typing a git command) is candidate
scenario [AS-07](../architecture/acceptance-scenarios.md). Q20 (verdicts of the
first reconnaissance) concerns that evidence and needs no architectural
decision here.

## Questions for the operator

Raised by this inception where the founding direction is silent or two sources
differ. Each was answered provisionally as stated, pending the operator.

| # | Question | Provisional handling |
|---|---|---|
| Q-01 | Should the inception dossier of 2026-11-29 be committed to Wayfinder (as Markdown), so that pages can cite their baseline in the repository? | Cited by name only; not committed. |
| Q-02 | Who is the human in charge for Wayfinder, and under which actor id (`human:<id>`) is approval recorded? | Left unnamed in [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md). |
| Q-03 | The dossier gives the `needs:` and `impact:` label families two and three colours; the contribution instructions ask for one colour per family. Which? | One colour per family, as instructed; dossier colours kept for `type:`, `area:` and the standalone labels. |
| Q-04 | The operator's earlier steer lists six principles of operator experience. Do they become register entries, or refinements of QA-11 to QA-13? | Mentioned as evidence in the [quality attributes](../architecture/quality-attributes.md#evidence-and-open-points); not entered. |
| Q-05 | The repository carries GitHub's nine default labels (`bug`, `enhancement`, `question` and others), unused by any issue. Keep or retire? | Kept; the manifest adds the new taxonomy beside them and deletes nothing. |
| Q-06 | AS-09 and AS-10 appear in the dossier but not in the brief's list of eight. Keep them? | Kept, marked as dossier candidates. |
| Q-07 | Should the Doc Kitty validators run in CI? The published toolkit is on GitHub Packages and needs a token. | No CI added. |
| Q-08 | The dossier recommends a `main` ruleset (`wayfinder-main-guard`). Apply it? | Not applied; out of scope for this pull request. |
