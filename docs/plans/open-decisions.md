---
title: Open decisions
description: The architectural decisions Spec Kitty needs next, each with its source, and the operator's answers to the inception questions.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Plan
kind: Planning
tags: [decisions, questions, proposal]
related:
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0002-founding-logical-architecture
  - architecture/coordination-semantics
  - ref: context/architect-interview-2026-12-01
    note: Answers 4 and 5 bear on D-07, D-13 and D-14.
  - plans/charter-integration-dependencies
sidebar:
  order: 2
---

# Open decisions

*Plan.*

The architectural decisions Spec Kitty needs next. Decisions about the system
come first, then decisions about Wayfinder itself, then the two already
decided, then the operator's answers on how this repository is run.

Each entry names where it arose. "Founding direction" means the four
[founding source records](../context/founding-sources.md). "Investigation
Q*n*" means row *n* of the open questions in section 4 of the investigation's
[consolidated writeup](https://github.com/spec-kitty/spec-kitty/blob/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28/21-consolidated-writeup.md#4-open-questions-for-wayfinders-inception).
The investigation raised the questions; it does not answer them. "Interview"
means the Architect's
[answers of 2026-12-01](../context/architect-interview-2026-12-01.md). The
[plans index](./README.md#open-questions) says how this list relates to the
other question lists. The design topics left open by Operation Untangled
Kitty are a separate list, the
[architectural worklist](../architecture/domain/untangled-kitty-reconciliation.md#architectural-worklist);
it is not copied here.

## Decisions about the system

### D-06 Semantic floor and recursive fulfilment

Which meanings the engine fixes without knowing a state name. The candidate
floor: initial state, terminality, fulfilled versus unfulfilled outcome, pending
transition execution distinct from state. Open within it: dependency
satisfaction, cancellation, child fulfilment, and cycle prevention. Related: the
end state of today's built-in guards. *Arose in:* founding direction;
investigation Q12, Q13.

Since the direction of 11 December 2026, the floor is wanted for Work
Packages under every coordination arrangement, including work with no
Mission Type, because Mission Types are no longer prerequisites. Which
properties and which lifecycle are shared is open: see
[shared Work Package properties and lifecycle](../architecture/domain/untangled-kitty-reconciliation.md#shared-work-package-properties-and-lifecycle)
(UK-09, UK-55). Recursion is UK-06, under
[arrangement semantics](../architecture/domain/untangled-kitty-reconciliation.md#arrangement-semantics-mission-and-governed-operation).
Neither replaces this decision.

### D-07 Definition revision binding

Whether work in progress keeps the definition revision it started with (a
running Mission's, in the founding wording), and how it moves to a newer
one. *Arose in:* founding direction; investigation Q15.

**The Architect's direction separates two things this question had joined.**
Governance is live: the governance that applies to work in flight is the
governance that applies now. Whether the definition of work in progress can
change is a different matter and stays open: "Changing applicable governance
is not necessarily equivalent to changing the lifecycle of an undertaking
already in progress"
([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
section 3).

Also by that direction: it should be possible to reconstruct the governance
that applied to earlier work without freezing governance, and no mechanism
for doing so is chosen yet
([Charter page](../architecture/charter.md#live-governance-and-historical-provenance)).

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

The direction of 11 December 2026 bears on this without settling it.
Target, contribution and coordination destinations are logical roles that
may coincide or be distributed; topology, placement and storage are
independent; and a ledger does not by itself establish completeness or
authoritative reconstruction. See
[history authority](../architecture/domain/untangled-kitty-reconciliation.md#history-authority-and-proportionate-traceability)
(UK-10) and
[guarantees and independent lifetimes](../architecture/domain/untangled-kitty-reconciliation.md#guarantees-and-independent-lifetimes)
(UK-39). Neither replaces this decision.

### D-10 Neutral state readout

What a neutral state readout contains, and which readout a presentation surface
consumes. *Arose in:* investigation Q17.

By the direction of 11 December 2026, current state is distinct from
event distribution, durable history, reconstruction and the assessment of
historical evidence against current circumstances. What a readout
guarantees is open with UK-10 and UK-19, under
[history authority](../architecture/domain/untangled-kitty-reconciliation.md#history-authority-and-proportionate-traceability),
which does not replace this decision.

### D-11 Packaging and deployment

How the seven logical responsibilities are packaged and deployed, decided after
the logical design. *Arose in:* founding direction; investigation Q19.

### D-13 Authority over the Active Charter

Which copy of a project's selected governance (its Active Charter) is the
record once the Charter service is involved.
**Answered as direction** by the Architect on 2026-12-01: "The Charter
service is authoritative." A local copy "does not constitute a competing
source of authority"
([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
section 2; first given in the interview, answer 4). The four things the
Architect keeps apart, and what the operator's decision does and does not
mean, are on the [Charter page](../architecture/charter.md#authority-and-local-copies).

**Still open, by direction:** who maintains local copies, and who detects and
communicates discrepancies. Not every client need keep a copy. "Let
standalone use and the composition experiment inform responsibility
allocation and appropriate mechanisms."

**With the Charter team:** Charter's accepted ADR-0033 calls the local file
"the source of truth" (evidence: Charter ADR-0033 at `acb4b140b`, via the [activation authority records](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md)). The Architect has asked the Charter team to
examine this and the other affected records and to propose explicit
supersession where necessary ([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md), section 4).

*Arose in:* the Architect's direction of 2026-12-01
([coherence](../context/architect-direction-2026-12-01-coherence.md),
section 1, "Activation authority").

### D-14 Which consumer integrates first

Which consumer of Charter is the first to be integrated automatically.
**Open.** The direction asks that it be assessed, not assumed: "Do not assume
that the first integration must target Legacy Core. Assess the appropriate
consumer against the emerging architecture, operational evidence and cost of
responsibility transfer." The
[composition experiment](./composition-experiment.md) is meant to supply
evidence for the choice.
*Arose in:* the Architect's direction of 2026-12-01
([composition](../context/architect-direction-2026-12-01-ecosystem-composition.md));
until now kept only in the
[dependencies page](./charter-integration-dependencies.md#3-what-obstructs-and-what-does-not).

Investigation Q18 (running a Mission without typing a git command) is candidate
scenario [AS-07](../architecture/acceptance-scenarios.md). Q20 (verdicts of the
first reconnaissance) concerns that evidence and needs no architectural
decision here.

### D-15 Human participants and Execution Providers

"Whether a human participant constitutes an Execution Provider, or whether
that abstraction represents the mechanism through which participation is
coordinated." Retained for architectural discussion by the Architect's
[direction of 2026-12-01](../context/architect-direction-2026-12-01-wayfinder-and-charter.md)
(section 6); not to be resolved through wording alone. *Arose in:* the review
of 2026-12-01; the two diagrams of coordination show a human participant
beside executors without saying which it is.

### D-16 What messaging means within Events

"What messaging means within the Events responsibility, including its
intended scope and boundaries." Retained for architectural discussion by the
same direction; not to be resolved through wording alone. *Arose in:* the
second picture of the logical architecture, which names "messaging" inside
Events, beside a separate candidate subdomain for message transport. The
direction of 11 December 2026 keeps event distribution apart from durable
history; where distribution and history belong is UK-67, left to a
capability assessment under
[domain placement and boundaries](../architecture/domain/untangled-kitty-reconciliation.md#domain-placement-and-boundaries).

## Decisions about Wayfinder

### D-02 Ratifying the founding baseline

Whether to accept [ADR-0002](../adr/0002-founding-logical-architecture.md), and
whether the [founding source records](../context/founding-sources.md) bind
sentence by sentence or as direction.
*Arose in:* founding direction; investigation Q2.

### D-04 Ratification of expectations

Within Wayfinder, the Architect approves pages and ADRs
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) §2);
approving single register entries is part of
[D-12](#d-12-approval-granularity-delegation-and-page-status). Open here: who
ratifies a Product Promise and a cross-component guarantee outside Wayfinder;
whether a user-observable guarantee is always a Product Promise; and what
becomes of the 41 inferred guarantees and the promise identifiers held outside
the promise store
([historical implementation evidence](../architecture/observed-implementation.md#the-41-inferred-guarantees)).
*Arose in:* investigation Q4 to Q6.

### D-05 Allocation and verification bindings

How an expectation is allocated to a component and bound to its verification:
identifier plus revision, which repository owes which check, whether an
allocation index is generated or hand-written, and how a public pointer resolves
to a promise in a private store. Any consistency check stays optional and
design-time. The Architect's rulings of 2026-11-29 reserve "allocation" for
this sense (C-06) and keep "detailed verification bindings" open here (C-07)
([response](../context/architect-response-2026-11-29-strategic-design.md),
section 3). *Arose in:* founding direction; investigation Q9, Q10.

### D-12 Approval granularity, delegation and page status

What [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
leaves open:

- whether single entries of a register page (a QA, INV or AS entry) can be
  approved while others on the page stay candidates, and how that is marked;
- whether the Architect can delegate approval, and how the role is handed over
  beyond a CODEOWNERS change;
- which pages that hold no architectural knowledge (observed implementation,
  operations, changelog, source records) may be `active`, and on what act;
- whether an explicit custom document status for approval is preferable to
  `active` with a `verified` stamp.

*Arose in:* the landing review of the inception pull request.

## Decided

### D-01 Approval act and accountable role

Which single act makes a Wayfinder item approved, and who performs it.
**Decided** by [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md),
accepted 2026-11-29: the Architect role, its holder in CODEOWNERS, and an approval
marker recorded in the item. What it leaves open is
[D-12](#d-12-approval-granularity-delegation-and-page-status).
*Arose in:* founding direction; investigation Q1.

### D-03 Scope of "approved current architecture"

Whether the approved current architecture includes descriptions of components as
built, or only responsibilities, authorities and decisions in force.
**Answered** by the Architect on 2026-11-29
([response](../context/architect-response-2026-11-29-strategic-design.md),
section 4):

> Wayfinder describes the intended architecture, its quality attributes,
> invariants, guarantees, and design direction.
>
> It is not a repository for comprehensive descriptions of existing
> implementations.

The response distinguishes "Ratified architectural intent currently in force",
"Candidate architectural intent under development" and "Historical observations
and implementation evidence"; the first two belong in Wayfinder, and the third
in "investigation records or the relevant component repositories", which
Wayfinder "may reference where useful for provenance or rationale". So no
investigation file moved here at that time. On 2026-12-01 the Architect
directed that pertinent research evidence be kept in this repository under
[research evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md), apart from guidance
([direction](../context/architect-direction-2026-12-01-research-placement.md));
the research index says
[how that sits with ADR-0003](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md#how-this-sits-with-adr-0003). Where accepted ADR-0001 needs a semantic
amendment, the response asks for a superseding decision:
[ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md), Accepted.

**Still open:** whether earlier architecture
material elsewhere in the ecosystem is marked historical when Wayfinder is
founded, which the response does not address.
*Arose in:* investigation Q3, Q7, Q8.

## Questions for the operator

These are not decisions about the system. Most concern how this repository
is run (labels, continuous validation, the branch ruleset); they were raised
by the inception where the founding direction was silent or two sources
differed. The operator answered Q-01 to Q-08 on 2026-11-29 during the
inception, and Q-09 to Q-14 the same day after the alignment review. Q-01 to
Q-08 and Q-14 settle how this repository is run. Q-09 to Q-13 are rulings of
the Architect on the knowledge base.

| # | Question | Operator's answer |
|---|---|---|
| Q-01 | Commit the inception dossier to Wayfinder? | Yes, as Markdown: [inception dossier](../context/inception-dossier.md). |
| Q-02 | Who holds approval authority, under which actor id? | A role, not a person: the **Architect**, with its holder listed in `.github/CODEOWNERS`. Decided in [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md), accepted 2026-11-29. |
| Q-03 | Label colours: one per family, or the dossier's split colours? | The dossier's split colours for `needs:` and `impact:` ([`.github/labels.yml`](https://github.com/spec-kitty/wayfinder/blob/main/.github/labels.yml)). |
| Q-04 | How to hold the six operator-experience principles? | As refinements of QA-11 to QA-13, and on the [principles](../context/principles.md#operator-experience) page, cross-referenced through `related`. |
| Q-05 | Keep or retire GitHub's default labels? | Retire them; the apply script removes them only with `--prune`, and only when unused. |
| Q-06 | Keep the dossier's two extra acceptance scenarios? | Keep AS-09; leave out the release-qualification scenario. |
| Q-07 | Run the Doc Kitty validators in CI? | Yes ([repository governance](../operations/repository-governance.md#continuous-validation)). |
| Q-08 | Apply a `main` ruleset? | Already applied as `main_protected`; documented in [repository governance](../operations/repository-governance.md#branch-ruleset). |
| Q-09 | Must other domains be expressible, or should they be? The brief says "must", the dossier and README "should". | **Must.** Given 2026-11-29, after the alignment review ([vision](../context/vision.md)). |
| Q-10 | ADR-0001's Context and Consequences say "four perspectives"; §4 defines three and an approval state. Editorial correction or superseding ADR? | Editorial. Corrected and recorded in [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)'s corrections table. |
| Q-11 | Operations, changelog and source-record pages fit none of ADR-0001's perspectives. May they say "not architectural knowledge"? | Yes. |
| Q-12 | Sentences recorded only in a steer filed with the investigation, used under QA-11, QA-12 and AS-07: ratify or drop? | "Ratify." The sentences are retained as intended direction; this does not approve their pages, which stay `draft` until approved under ADR-0001. There are two steer sentences, not three: QA-11 and AS-07 had paraphrased the same one, and both now quote it. |
| Q-13 | May restrictions on hierarchy, as policy, name Charter as their holder? | Yes ([coordination semantics](../architecture/coordination-semantics.md)). |
| Q-14 | Doc Kitty's convention says to split files over about 300 lines. Is that a limit here? | No. It is loosened to advice, not a restriction (2026-11-29). A page may be longer when splitting it would cost coherence. |
