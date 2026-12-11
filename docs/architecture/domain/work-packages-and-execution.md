---
title: Work Packages, attempts and contributions
description: Intended work, the attempts to perform it and what they produce, kept apart under every arrangement; endings, dependencies, decomposition and delegation to specialists.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, work-package, execution-attempt, contribution, disposition, dependencies, intended-architecture]
audience:
  - profile: architect
    guidance_text: Decision 3 of the disposition is stated in the first section. Candidate statements are marked. Open matters link to the worklist.
  - profile: kitty-maintainer
    guidance_text: Nothing here describes existing code. The three parts are meanings shared by every arrangement, not a lifecycle, a set of records or a review process.
  - profile: software-engineer
    guidance_text: A Work Package is intended work, not a session, a branch or a record. No diagram on this page is a state machine or a component design.
  - profile: innocent-bystander
    guidance_text: A job to be done stays the same job when the person doing it is interrupted or replaced, and a finished job is not yet an accepted one.
related:
  - architecture/domain
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/operational-coordination
  - architecture/domain/collaborative-execution
  - architecture/domain/organisational-domain
  - architecture/domain/work-context
  - architecture/domain/contextual-governance
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/guarantees
  - architecture/domain/scenarios
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Decision 3, shared work semantics, is the source of the three parts and of the cautions; section 3.3 for authority and assurance.
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: Section 2, the established direction on Work Packages, attempts and the things not inferred from one another.
  - ref: context/untangled-kitty-acceptance-material-2026-12-11
    note: Design qualities, invariants and journeys cited by identifier.
---

# Work Packages, attempts and contributions

*View: domain decomposition.*

Work that is intended, an occasion of doing it, and what the doing produced
are three different things. This page keeps them apart, says what each
holds, and describes how work ends, what it may depend on, how it is
divided and how it is handed to specialists. The meanings are the same
whether work is invoked directly or coordinated elaborately
([coordination arrangements](./undertakings-and-coordination.md#coordination-arrangements)).

The marks **Decided** and **Candidate** are explained on the
[hub](./README.md#standing-of-statements).

## Three things kept apart

**Decided** ([disposition of 11 December 2026, Decision 3](../../context/architect-disposition-2026-12-11-hidden-treasure.md#decision-3--shared-work-semantics)).
Direct governed invocation and more elaborate coordination arrangements
share the same work semantics. Three things are distinguished:

| | What it is | Sufficient information about |
|---|---|---|
| [**Work Package**](#work-package) | A coherent unit of intended work. | Its intent, expected outcome, relevant inputs, constraints and applicable expectations. |
| [**Execution attempt**](#execution-attempt) | An occurrence of performing that work. | The participating actor or actors, the applicable operational and governance context, progression, outcome and relevant evidence. |
| [**Contribution and disposition**](#contribution-and-disposition) | The results of performing work, with the decisions taken about them. | Any applicable assessment, acceptance, incorporation, publication or preservation decision. |

```mermaid
flowchart TD
    WP["Work Package: intended work"] --> A["Attempt A: interrupted"]
    WP --> B["Attempt B: finished"]
    A -. "partial result, context for recovery" .-> B
    B --> C["Contribution"]
    C --> D["Disposition: assessed, accepted, incorporated, published or preserved, as applicable"]
```

*One Work Package, two attempts, one contribution. The identity of the work
survives interruption and reassignment. The boxes are meanings; they are
not records that must exist, and the picture is not a sequence every piece
of work follows.*

The decision carries these further points. They are part of it, and each
limits how the three parts may be read.

- **A Work Package outlives its attempts.** It may exist before it is
  allocated or begun. It may survive interruption, reassignment and
  subsequent attempts.
- **Shared meaning, not shared procedure.** The arrangements share these
  semantics without requiring identical administrative procedures, records
  or lifecycle machinery.
- **A simple invocation may be one lightweight record.** It may represent
  everything relevant in a single place. More elaborate coordination may
  establish additional information, as dependencies, collaboration,
  governance and operational complexity require.
- **Progressive formalisation.** It must remain possible without
  unnecessarily restarting the Undertaking or duplicating its history
  ([progressive formalisation](./undertakings-and-coordination.md#progressive-formalisation)).
- **No universal procedure.** No universal allocation cardinality, no
  mandatory review stage and no compulsory artefact is prescribed where the
  context does not require it.
- **A starting minimum for traceability.** Identity, actor, start, ending
  with outcome, and governance context are a useful starting point for
  tracing an execution. They describe an attempt. They must not be taken
  for the intended work.

Two consequences. A Work Package does not need to know which arrangement
encloses it. And "not a compulsory record" is a different claim from "no
durable identity": work whose identity survives a change of performer needs
something by which it can be referred to, and nothing here says what form
that takes.

## Work Package

A Work Package states work that is meant to be done. It holds enough about
five things for someone to take the work up and for someone to judge the
outcome:

- **Intent:** what the work is for.
- **Expected outcome:** what should exist or be true when it is done.
- **Relevant inputs:** what the work starts from or needs.
- **Constraints:** what limits how it may be done.
- **Applicable expectations:** what governs it in its context
  ([establishing what applies](./contextual-governance.md#establishing-what-applies)).

"Enough" is contextual. For a handful of corrections to a text, the request
itself is the Work Package.

**Coherent, not transactional.** A Work Package is a coherent, viable
increment of valuable work: its result makes sense and can be assessed when
it arrives, without waiting for a sibling (D-21, among the
[design qualities](./guarantees.md#design-qualities-d-01-to-d-27)). Where
earlier material says "atomic" it means this. It does not mean that the
work either happens entirely or leaves no trace.

**No universal size.** Size trades coordination overhead against feedback
delay, duration, interference and the cost of bringing results together.
Packages that are too small multiply administration. Packages that are too
large delay feedback and raise the risk of incorporation. Work is not
divided into the smallest executable activities, and how a performer
organises its own activity inside a Work Package is the performer's affair.

**Concerns and acceptance criteria.** An expected outcome may be stated
through both. A concern guides attention and asks for judgement: *keep the
author's voice*. An acceptance criterion states a condition that can be
checked: *every figure has a caption*. Not every concern should be turned
into a criterion; doing so with the first example would miss the point or
bind the editor to a proxy. Neither is required for every Work Package.

**Allocation is an act, not a property.** A Work Package may be allocated
by someone entitled to give it, offered and taken up, or held jointly. A
translation team may share one document. A two-person control requires two
parties on purpose. Work on a volunteer rota exists before anyone holds it.
One actor per Work Package is a common pattern and not the definition.
Who is to see the work done, who answers for it, who takes part and who may
decide about it are distinct, and their one home is
[who answers, who decides, who acts](./organisational-domain.md#who-answers-who-decides-who-acts).

## Execution attempt

An Execution attempt is one occurrence of performing a Work Package. It
establishes who took part, in which operational and governance context, how
far it got, how it ended and what evidence it left.

- **Several attempts may serve one Work Package.** An interrupted attempt
  does not end the intended work. An actor may be replaced, a session
  restarted, or useful partial results carried into another attempt, and
  none of these creates a new Work Package. The history of the attempts is
  kept in the measure the work requires
  ([proportionate traceability](./decisions-and-operational-history.md#proportionate-traceability)).
- **Who performed is not who was allocated.** An attempt records who in
  fact did the work. If the allocated inspector is called away and a second
  inspector completes the inspection, a report that "the inspector checked
  it" must not rest on the allocation.
- **The actor is not the profile.** Two sessions may be loaded with the
  same reusable specialist guidance. An account that says only "the editor"
  cannot say which of them made a change.
- **The work's progress is not the session's.** A session that ends has not
  finished the work. Work that waits for a decision does not need a session
  kept alive.
- **Partial results are not accepted results.** They may be incoherent.
  Whether a later attempt may rely on them is a judgement for whoever may
  decide about the work, not something the transfer establishes
  (**Candidate**).

**Progression.** Where work stands can be said in the same terms under
every arrangement, where the meanings coincide: not begun, under way,
ended, and how it ended. These are ordinary words, not a state model. A
configured lifecycle, such as one a Mission Type supplies, is one way to
elaborate them, and a state machine is a candidate mechanism for it. Work
that no recipe informs needs neither.

What the performer of an attempt owes is on
[collaborative execution](./collaborative-execution.md#responsibilities).
Whether two attempts at one Work Package may run at the same time, and what
follows for work that cannot be undone, is
[not yet decided](../../plans/open-decisions.md#refusal-lapse-and-concurrent-attempts).

## Contribution and disposition

A Contribution is what performing work produces, as something identifiable
apart from the environment that produced it: an artefact, a finding, a
decision or another result. Its disposition is what is decided about it.
Five kinds of decision are named, each only where the context makes it
applicable:

- **Assessment:** is it what was asked for, and is it sound?
- **Acceptance:** does someone entitled judge it acceptable?
- **Incorporation:** is it placed where it belongs?
- **Publication:** is it made available to others?
- **Preservation:** is it kept, where, and for how long?

For a direct correction, one actor may perform the work, incorporate the
change and report the outcome. No separate assessment or acceptance is
needed unless the context requires one. That is the meaning of "no
mandatory review stage".

**None is inferred from another.** **Decided** ([established direction of 11 December 2026](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#2-established-architectural-direction)):
completion, acceptance, incorporation, persistence, publication, retirement
and continuing dependency are distinct, and none is inferred solely from
another. Three steps of that chain belong to disposition:

- Producing a contribution does not establish that it is accepted (I-02). A
  performer's report that the work is done is evidence about the work, not
  a judgement of it.
- Accepting it does not establish that it is incorporated (I-03). An
  accepted correction may not be in the published text.
- Incorporating it does not establish that what produced it may be retired
  (I-04). Other work may still read from the working copy.

The invariants are listed with the other
[semantic invariants](./guarantees.md#semantic-invariants-i-01-to-i-08).
Custody, persistence, publication and retirement are on
[placement, custody and recovery](./placement-and-lifetimes.md#custody-and-continued-availability).

**Dispositions that are not failures.** A contribution may satisfy its
Work Package and not be selected: three proposals were asked for and one is
used. Two contradictory findings may both be valid contributions;
unresolved disagreement is not unsuccessful execution.

**Who decides.** Acceptance belongs to whoever holds the authority for it,
which is established apart from having produced the contribution
([decision authority](./organisational-domain.md#decision-authority)). A
different reviewer label does not by itself establish independence
([assurance claims](./organisational-domain.md#assurance-claims)). Whether
one actor may both perform and accept, and under what conditions, is
[not yet decided](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).

**Then and now.** A record that a contribution was accepted or incorporated
at some point does not establish that it is still present or applicable in
the current result
([historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability)).

## Endings and what follows

Endings are told apart by what ended. Each changes what an actor does next.

| What ended | How it may end | What that does not establish |
|---|---|---|
| An Execution attempt | *Interrupted:* it stopped for a reason that says nothing about the work. *Unsuccessful:* it ran and did not produce what was intended. *Finished as reported:* the performer says the work was done. | That the Work Package has ended, or that anything is accepted. |
| A contribution's disposition | *Accepted*, *not accepted*, or *not selected*. | That it is incorporated, published or kept. Not selected is not a failure of the contributor. |
| A Work Package | *Complete:* the intended work has been performed. *Abandoned:* it is deliberately no longer pursued. | That the Undertaking has ended. Completing one Work Package ends no other. |
| An Undertaking | *Fulfilled:* the Objective and the applicable acceptance conditions are met. *Ended unfulfilled.* | Ending does not establish fulfilment (I-01). |

These are meanings to keep apart. They are not states, the table is not a
lifecycle, and no row needs a record or an event of its own; several may be
established by one act. Whether an ending is final, whether it is an
acceptable one, and who established it are three separate questions
(**Candidate**, from existing practice).

**Refusal** is none of the above: no attempt began. An actor who cannot or
may not take the work says so explicitly, with the reason. Refusal by an
operation is the same honesty at another level: an operation that cannot
safely continue stops and says so, and does not claim success
([partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery)).
A useful refusal names the reason and a next step that works as stated
(**Candidate**, a convention found in existing practice). A refusal does
not imply that earlier effects were undone.

What follows an ending is a decision, not a rule:

- **After interruption:** resume, reassign, change the Work Package, or
  abandon it. The performer leaves the attempt intelligible; operational
  coordination decides
  ([operational coordination](./operational-coordination.md#responsibilities)).
- **After non-acceptance:** a further attempt at the same Work Package, a
  changed Work Package, or abandonment (**Candidate**). Rework is a further
  attempt, not a new piece of work, unless what is intended has changed.
- **After refusal:** the Work Package stands as it was, and may be offered
  or allocated again.
- **After an Undertaking ends unfulfilled:** useful partial results may be
  kept, and outstanding obligations stay visible.

[Who assesses fulfilment](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result),
and what follows when an actor stays silent, a referral goes unanswered or
an allocation lapses, are
[not yet decided](../../plans/open-decisions.md#refusal-lapse-and-concurrent-attempts).

## Dependencies

A dependency has one of two meanings. Each makes someone wait or check.

- **Ordering:** this work waits for that work. The editorial pass follows
  drafting, because editing an unfinished draft wastes the editor's effort.
- **Availability:** this work needs something to exist and to stay
  available: a contribution, a decision or a condition. Synthesis needs the
  research findings to be readable. Drafting waits until someone entitled
  has chosen between two contradictory findings. Layout begins once the
  text is frozen.

```mermaid
flowchart TD
    RA["Research A"] --> FA["Findings A"]
    RB["Research B"] --> FB["Findings B"]
    FA -- "needed by" --> S["Synthesis"]
    FB -- "needed by" --> S
```

*Synthesis depends on the findings, not on the research Work Packages
having completed.*

The two differ in practice. What is needed may already exist. It may become
available before its producer has finished. An acceptable substitute may
serve. And a producer may complete while its contribution is no longer
reachable: completing the research does not establish that its findings
remain available. Ordering is kept as a meaning of its own wherever
sequence itself matters.

- **A dependency may cross Undertakings.** Another Undertaking may need a
  contribution of this one.
- **What is depended on is wider than a contribution:** capabilities and
  information as well (D-10, dependency continuity).
- **The dependent's side.** Whoever depends can find out which dependency
  is no longer satisfied, and can tell temporary unavailability from
  permanent impossibility. A substitute may serve where it is permitted.
  A change in expectations or risk is referred to whoever may decide.
  Unaffected work continues.
- **Not dependencies:** working two things in turn so that they do not
  interfere, and the plain fact that several pieces of work feed one
  result. Nobody waits because of either.

Whether what is depended on is still valid is the question of
[current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability),
not a third meaning. No general vocabulary of dependency types is
introduced.

Operational coordination establishes, changes and discharges a dependency.
An established dependency is kept available until it is discharged,
transferred, substituted or otherwise resolved
([continued availability](./guarantees.md#continued-availability);
[custody](./placement-and-lifetimes.md#custody-and-continued-availability)).
A need that was never established is not protected. Who keeps an
established dependency available is
[not yet decided](../../plans/open-decisions.md#who-keeps-an-established-dependency-available).

## Decomposition and execution arrangement

Decomposition says what pieces of intended work there are. Execution
arrangement says how their performance is organised: what follows what,
what runs side by side, and where. Dividing the work does not settle the
second (D-22). Sequence and parallel working are chosen for expected
benefit, dependencies and interference (D-23): that work could run side by
side is not a reason to run it so.

- **Grouping is optional.** Related pieces of work may be grouped into a
  sequence, and sequences may run in parallel and converge. Such a grouping
  (a "lane" in existing practice) is an arrangement. It is not a unit of
  work identity, of contribution ownership, of environment lifetime or of
  authority to retire.
- **Shared work is legitimate.** Two or more contributors may develop one
  result together: joint editing, pairing, collaborative modelling.
  Separate environments are not mandatory, protections against interference
  are applied where needed, and the shared result is assessed as shared,
  without manufacturing one artefact per person for coordination's sake.
- **Isolation is available, not default.** A simple Undertaking may use one
  shared place. Parallel participants may use separate ones. The meanings
  on this page stay the same across these arrangements, and participants
  can find out what an arrangement protects against and what it does not
  ([co-located and separated arrangements](./placement-and-lifetimes.md#co-located-and-separated-arrangements)).
- **A Work Package may be fulfilled through a further Undertaking.** The
  outcome of that Undertaking is evidence for the Work Package, not its
  fulfilment. How far such nesting is part of the architecture is on the
  [worklist](../../plans/open-decisions.md#left-to-solution-design).

## Delegation to specialists

One useful arrangement separates coordination from performance. A
coordinating actor (a dispatcher) holds the Objective, the relevant
context, the allocation decisions, the dependencies, the progression and
the synthesis. Specialists each perform bounded work, with the profile and
the expectations that fit it.

```mermaid
flowchart TD
    O["Operator: Objective and authority"] --> D["Dispatcher: purpose, coordination, synthesis"]
    D <--> R["Researcher"]
    D <--> E["Engineer"]
    D <--> V["Reviewer"]
```

*The three specialists are examples. Separate contexts do not imply
separate places.*

The Architect reports that this often improves focus and reduces the loss
of context, including when work is done in sequence. That is one
practitioner's experience, not a measured finding. The arrangement has
costs:

- **Handover loss:** something the dispatcher knew does not reach the
  specialist, or the reverse.
- **Repeated grounding:** each specialist has to learn again what the work
  is about.
- **Latency and expense:** more sessions, more waiting.
- **Coordination complexity:** allocations, dependencies and reports to
  keep straight.
- **Incomplete or misleading reports:** the dispatcher synthesises from
  what it is told, not from what happened. This is why a report is not
  acceptance.

Three distinctions keep the arrangement honest:

- **Separate contexts are not separate places.** A researcher and an editor
  can each work with a clear head on the same shelf of documents. Whether
  they need separate copies is decided by interference and placement, not
  by their being separate sessions (D-27).
- **Sophisticated is not heavy.** A dispatcher with several specialists is
  sophisticated orchestration. It does not follow that plans, records or
  ceremony are needed in proportion (D-24).
- **Capability is not authority.** Being able to start a specialist does
  not establish authority to delegate arbitrary work or to establish
  further Objectives (I-07). A dispatcher delegates within what was
  delegated to it
  ([decision authority](./organisational-domain.md#decision-authority)).

A dispatcher that hands the whole of an allocated Work Package to a
specialist stays responsible for it; the specialist performs an attempt
(**Candidate**).

## Sources

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decision 3 (shared work semantics) and section 3.3
  (authority and assurance).
- [Established direction of 11 December 2026](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md),
  section 2; the [first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
  (Work Package coherence and size, attempts, the endings, dependency
  meanings, decomposition, dispatcher and specialists) and the
  [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
  of the same day, from which the diagrams are redrawn.
- [Acceptance material of 11 December 2026](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  D-10, D-21 to D-24, D-27; I-01 to I-04, I-07; journeys UJ-01 to UJ-03,
  UJ-05, UJ-06, UJ-09, UJ-11 and UJ-15
  ([index of journeys](./scenarios.md#the-journeys-uj-01-to-uj-17)).
- [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md)
  records the four decisions of the disposition.
- Evidence, not intended architecture: Operation Hidden Treasure's
  [architectural feedback](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/hidden-treasure/architectural-feedback.md),
  section 2 (non-acceptance and rework; three questions about an ending;
  refusal with a named remedy), and the
  [Independent Lives synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md)
  (the meanings bundled in "dependency" and in a lane).
- Historical record: the page as it stood before this rewrite is at
  revision `173498b`. The questions and reviews it carried are in the
  [reconciliation record](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md)
  and the
  [critical review](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-critical-review.md).
