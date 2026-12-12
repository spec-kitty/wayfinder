---
okf_version: "0.2"
title: Operation First Assembly
description: "Debrief and record of the first constructive solution design: four design lines and a synthesis, what entered the reference, what was decided and what stays Candidate."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Hub
tags: [research, first-assembly, solution-design, executive-debrief, historical-record]
related:
  - research
  - context/architect-disposition-2026-12-11-clear-deck
  - context/architect-answers-2026-12-12-first-assembly
  - architecture/domain/information-ownership
  - architecture/arrangement-statements
  - architecture/logical-architecture
  - plans/open-decisions
---

# Operation First Assembly

> [!WARNING]
> **An undertaking record. Not an authoritative reference, not guidance,
> not a decision.** This page reports what a design undertaking did. The
> architecture is described on the
> [architecture pages](../../architecture/README.md), decisions are in the
> [decision records](../../adr/README.md) and the source records, and open
> matters are on the [worklist](../../plans/open-decisions.md). Where this
> page and those differ, those are right. Every page it mentions is a
> draft. Statements about existing software are evidence at pinned
> revisions, never intended architecture.

## The objective as commissioned

The Architect commissioned it in the
[disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
sections 6 and 7: "Establish a coherent, actionable solution architecture
through representative end-to-end collaborations, grounded in the
reconciled Wayfinder architectural reference and informed by existing
engineering capabilities." It is constructive design: "an architecture from
which we can build, not another catalogue of reasons why building is
difficult". It authorises no production implementation, service cutover,
withdrawal of support or wholesale replacement.

## How it was run

- **Four design lines from one common brief**, on 11 December 2026:
  [a directly invoked Governed Operation](./1-governed-operation.md),
  [a coordinated Mission](./2-coordinated-mission.md),
  [interruption and recovery](./3-interruption-and-recovery.md), and
  [guarantees and arrangements](./4-guarantees-and-arrangements.md).
- **One [synthesis](./5-synthesis.md)** assembled them into one model and
  merged their eighteen referrals into nine.
- **Agent sessions, not independent.** One coordinating session started
  every line, the synthesis and the writers of the pages. They share a
  model, the brief and that session's reading of the sources. Agreement
  between them is not independent corroboration.
- **Nothing was executed or implemented.** No probe was run and no other
  repository was changed. Evidence about existing software comes from the
  [Hidden Treasure record](../hidden-treasure/README.md) and from code read
  at Core `b7b31eceeb`, Events `86df42496c`, Charter `3c2d7f6a6e` and open
  packs `f3349a75a4`.

## The assembled design in brief

The design changed meanings where they already lived and added two pages.

| What | Its home in the reference |
|---|---|
| Ten responsibilities, cut differently: what each decides, is authoritative for and does not own; what may be carried together and what must not be fused | [Logical architecture](../../architecture/logical-architecture.md) |
| One authority per operational fact; author, holder, keeper and witness told apart; three worked collaborations as sequence diagrams | [Information ownership and worked collaborations](../../architecture/domain/information-ownership.md) (new) |
| What an arrangement declares, the faults in scope, the existing Git arrangement as evidence, and existing guarantees by purpose | [Arrangement statements](../../architecture/arrangement-statements.md) (new) |
| Sixteen capability rows sharpened; one added, on attempt standing and explicit replacement | [Capability view](../../architecture/domain/capabilities-and-realisations.md) |
| Contracts with their conditions and refusals; eleven exchanges added under the existing ten interactions | [Collaboration catalogue](../../architecture/domain/collaboration-catalogue.md) |
| Two identities for work and attempt; what every attempt states; taking on, giving back, withdrawing; need and hold | [Work Packages, attempts and contributions](../../architecture/domain/work-packages-and-execution.md) |
| Incorporation as decision, operation and effect; where an operation's intent lives; recovery by witness | [Placement, custody and recovery](../../architecture/domain/placement-and-lifetimes.md) |
| The four guarantees reworded, each with a breach test, and one condition common to all four | [Qualities, invariants and guarantees](../../architecture/domain/guarantees.md) |
| The referrals not yet decided, each with its alternative | [Open decisions](../../plans/open-decisions.md) |

Most disagreements between the lines went once four parties to an
operational fact were told apart: its author, its holder, its keeper and
its witness.

## What the Architect decided, and what stays Candidate

Three of the nine referrals had to be settled before the design could be
written in. The
[Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md)
are the source record.

- **Decided: silence, takeover and exclusivity.** Silence establishes
  nothing. Whether a second taker can be refused is declared by the
  arrangement. Ending someone else's attempt is an explicit, attributed
  decision by whoever allocated it, else the accountable party. A
  taken-over attempt's late effects are refused or arrive as conflict,
  never as progress. Work that cannot be repeated needs enforceable
  exclusivity.
- **Decided: silent overwrite and undo.** A supported operation includes
  any reconciliation it asked for, and reports what it replaced to whoever
  holds that work's disposition. Restoring everything after a failed
  landing is a guarantee of the Git arrangement, where it keeps its force,
  and not of the domain. Withdrawing an already-published effect is a
  decision, not an automatic undo.
- **Candidate, both readings: custody and the operational record.** The
  Architect answered "Leave both as Candidate". The three-way split and
  the alternative, custody over all three places, are both written; the
  question stays on the
  [worklist](../../plans/open-decisions.md#custody-the-operational-record-and-the-coordination-destination)
  for the first implementation to test. That custody is seated in work
  context, distinct from recording operational facts, was already Decided.
- **Candidate: everything else**, the whole assembled model included. The
  six referrals R-4 to R-9 of the
  [synthesis](./5-synthesis.md#3-decisions-for-the-architect) are recorded
  with their alternatives and wait for a first consumer.

## How the cross-line conflicts were resolved

Fourteen places where two lines answered one question differently. The
reasoning and the cost of each are in the
[synthesis, section 1](./5-synthesis.md#1-conflicts-and-joins).

| | Conflict | Resolution |
|---|---|---|
| J-1 | One identifier or two for work and attempt | Two identities; one value may serve both when every reference names the role it uses. |
| J-2 | One attempt record under every arrangement | One meaning and one minimum of facts, not one record; an attempt is referable across arrangements without copying. |
| J-3 | Where an operation's intent lives | A hand-in is covered by the attempt's opening and a contribution that names its work; an operation on other places keeps an explicit intent first. |
| J-4 | Who ends a silent attempt | Anyone observes; only an entitled party ends; coordination decides what becomes of the work. |
| J-5 | Who holds an obligation when a coordinator goes | A role, whoever coordinates now; last, the accountable party. Ending discharges nothing. |
| J-6 | Custody and the Coordination destination | Meaning with the author, facts with the operational record, the place with work context. Candidate, with its alternative. |
| J-7 | Incorporation: decision or act | Three parts: coordination decides, an incorporating party performs, custody of the Target applies or refuses. |
| J-8 | The edge of a supported operation | Drawn by how a change reaches the destination; a reconciliation the operation asked for is inside; that part since Decided. |
| J-9 | Exclusivity: constraint or declaration | Both: whether a second taker can be refused is declared by the arrangement, and unrepeatable work needs enforceable exclusivity: since Decided. Where the constraint comes from stays Candidate. |
| J-10 | Acceptance across reconciliation | An acceptance names an identity; a reconciled result is a new one. |
| J-11 | One dependency, two records | Two facts: the dependent's need and the custodian's hold. The guarantee attaches to the hold. |
| J-12 | A second close or a late report | One ending; a later report is evidence. |
| J-13 | When "what applies" is asked | When work is stated and when each attempt starts; the reference is kept, not the text. |
| J-14 | Awareness and presentation | Keeping facts is apart from telling; telling is joined with presentation and addressed to someone named. |

## The realisation reading

The synthesis reads each existing capability as retain, adapt, compose,
extract, introduce or retire, on the Hidden Treasure evidence
([section 2h](./5-synthesis.md#2h-realisation-and-alternatives)). Most are
retained or adapted and nothing is replaced. Four small things are
introduced: an attempt identity, a disposition statement for direct work,
a replacement report and one fact for a fulfilment judgement.

This reading is evidence-based advice for the roadmap undertaking. It is
kept here and not in the reference, which it would date. It proposes no
cutover: existing mechanisms keep their operational authority, which is
distinct from intended architectural authority
([ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)).

## What the design still does not answer

From the [synthesis, section 4](./5-synthesis.md#4-what-the-design-still-does-not-answer).

1. **Nothing is allocated to a repository.** It is the first thing a
   builder will ask.
2. **The separated arrangement is designed and unobserved.**
3. **Identity is asserted.** Nothing verifies who performed or accepted.
4. **Combining expectations rests on one scenario.**
5. **Work that cannot be repeated gets one sentence.**
6. **The replacement report needs attribution** a destination may lack.
7. **Nobody is compelled to look** for a stray change.
8. **The Events contract is no nearer**, nor the Charter service's.
9. **No scenario was run outside software.** Generality is still a
   requirement, not a result.
10. **No technical contract.** Two engineers will still choose differently.
11. **No order of adoption and no first consumer**, by remit.

### Review

Two reviewers read the written result before the pull request. Both
were agents working for the coordinating session, so this was not an
independent review.

- **Fidelity of marks.** Twenty-four findings. Most concerned Candidate
  detail fused into a Decided sentence, or a Decided rule paraphrased so
  that its meaning shifted. Examples: silence applied to unanswered
  referrals, takeover defined as including reassignment, two of the five
  rules shortened. Four placed the custody question on the side of the
  three-way split, among them diagrams that drew only that reading. The
  reviewer found no leaks, no approval stamps and no generalisation of
  the Events-only qualification of ADR-0004.
- **Coherence, buildability and size.** Twenty-two findings and thirteen
  proposed cuts. The main buildability gap was that the coordinated
  Mission was drawn only from acceptance onwards. The diagram now runs
  end to end, and its messages carry the exchange ids. The main defect
  was that the same rules were stated in four to seven places; each now
  has one home.

All findings were applied; none was rejected. One fix departs from the
proposed wording: the third diagram gains a step in which the
coordinator gives the work to a successor, because takeover no longer
includes reassignment. After the fixes the architecture pages are about
541 KB, against 436 KB before this undertaking and 600 KB before the
review.

Checked mechanically: relative links and anchors, the full GitHub links
into the repository, frontmatter parsing and the parsing of all 27
Mermaid diagrams in the changed pages. Not checked: the site build,
which runs only in CI; how the diagrams look; and whether an engineer
can actually build the three collaborations from the pages. No one has
tried.

### Where the reference departs from the synthesis

The synthesis, J-10 ([synthesis](./5-synthesis.md)), makes a governance
exception part of the rule on reconciled results: the acceptance of the old
identity does not carry over unless governance lets the incorporating party
judge the difference, and when governance is silent the difference is put
to the disposition holder. The reference page states only that a reconciled
result is a new identity, so the earlier acceptance does not name it, with
the incorporating party judging the difference as the alternative
([information ownership](../../architecture/domain/information-ownership.md#incorporation-in-a-coordinated-mission-under-separated-placement)).
It carries neither the governance exception nor the default to the
disposition holder. The difference is recorded here and the rule is not
changed.

## Next step

The disposition names what follows: "Develop the evolutionary roadmap and
repository-specific adoption routes", then a representative
implementation. Neither is part of this undertaking. The five working
documents linked above are kept as written, each with a note; the
[changelog entry](../../changelog/2026-12-12-operation-first-assembly.md)
lists what changed in the reference.
