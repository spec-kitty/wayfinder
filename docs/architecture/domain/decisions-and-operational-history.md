---
title: Operational history, evidence and decisions
description: Proportionate traceability, decisions and referrals, five things about history, historical evidence against current applicability, and authority over recorded meanings.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, traceability, decisions, operational-history, evidence, intended-architecture]
audience:
  - profile: architect
    guidance_text: Your direction on traceability, history and evidence, with the F7 case as the worked example. Candidate statements are marked; open matters link to the worklist.
  - profile: kitty-maintainer
    guidance_text: Nothing here describes what an existing product does. The F7 case is cited as evidence from one probe at one commit.
  - profile: software-engineer
    guidance_text: The information categories are not fields and the five things about history are not services. No event sourcing, ledger service or event catalogue is implied.
  - profile: innocent-bystander
    guidance_text: Start with the researcher whose hypothesis fails, then the proofread chapter. They carry the two main ideas.
related:
  - architecture/domain
  - architecture/domain/work-packages-and-execution
  - architecture/domain/organisational-domain
  - architecture/domain/operational-awareness
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/guarantees
  - architecture/domain/collaboration-catalogue
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/architect-direction-2026-12-11-untangled-kitty-reconciliation
  - context/untangled-kitty-acceptance-material-2026-12-11
---

# Operational history, evidence and decisions

*View: domain decomposition.*

What must be knowable about work afterwards is stated as information, not
as documents. A decision is made by someone entitled to make it, and a
finding or a referral is not a decision. A record of what happened is
evidence about the past. Whether it still describes the present is a
separate question, answered by looking at the present.

Statements are marked **Decided** or **Candidate** as the
[hub](./README.md#standing-of-statements) defines. Nothing on this page is
an entity, a record format, a service or an event.

## Proportionate traceability

**Decided.** Enough is preserved to know the intent of the work, who was
responsible, the consequential decisions, the work done, its results and
what remains outstanding. No universal set of artefacts follows. An
information need is not a prescribed document
([direction of 11 December 2026](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)).

The benefit sought is intelligible accountability, not the production of
records. Useful information is captured through ordinary execution where
that is practicable. Administrative work is not created to show that an
administrative requirement was met.

Two kinds of information are kept apart. **Prospective** information is
what a performer needs before starting. **Retrospective** information is
what someone needs afterwards to understand what happened. The categories
below are information categories. They are not fields, and a category that
is empty is not a gap. The two columns are illustrations of a range, not
minimums.

| Knowable afterwards | Six misprints corrected in a catalogue | A regulated release |
|---|---|---|
| Who requested the work | Evident from the request | The requester and the authority for the release |
| Who actually performed it | The person or agent asked | Each actor that performed, assessed or authorised a part |
| Applicable context and guidance | What the request said to respect | The governance in force, with the assessments it required |
| What occurred | Six corrections, in these places | The sequence of work, assessments and authorisations |
| Where results were produced | The corrected catalogue | The released artefacts and where each result is kept |
| Significant decisions and who made them | Usually none | Each authorisation, deviation and acceptance of risk |
| Outcomes, interruptions, exceptions, limits | Done; or one page could not be changed, and why | Outcome, repeated steps, exceptions, what was not covered |

Three things follow.

- In the light case the request, the change and the report already answer
  every category. Nothing is written for the sake of having been written.
- The difference between the columns comes from the stakes and from the
  governance that applies, not from the
  [coordination arrangement](./undertakings-and-coordination.md#coordination-arrangements).
  Directly invoked work under strict governance may need more than
  elaborately coordinated work under light governance.
- Proportion is not permission to drop a record that applicable governance
  makes an obligation. It concerns what is asked of all work by default.

Limits, each **Candidate**:

- **Light records fail silently.** A missing record is found only when
  someone needs it. Work whose by-products are transient, such as a
  conversation nobody kept, has no safety net. The categories are checked
  against the arrangement in use, not assumed.
- **Something durable must identify the work.** Saying afterwards who
  performed which
  [Work Package](./work-packages-and-execution.md#work-package) in which
  [Execution attempt](./work-packages-and-execution.md#execution-attempt)
  needs a way of referring to each that still means the same later. For a
  simple invocation one lightweight record is enough.
- **Which decisions are significant is a judgement.** A usable test: a
  decision is significant when it changes what is pursued, changes who is
  responsible, departs from applicable guidance or would be costly to
  reverse. Who judges proportion in a given context is left to the actors
  and the governance that applies; no rule is stated here.

## Decisions and referrals

A researcher, working on one Work Package of a writing Undertaking, finds
that the evidence does not support the hypothesis the piece was to argue.
What follows involves seven different things.

| Thing | In the example | What it authorises |
|---|---|---|
| A finding | The hypothesis is unsupported | Nothing beyond itself. A finding does not authorise a change of objective |
| An assessment of its implications | Two chapters no longer hold | Nothing. It informs whoever decides |
| Authority to adapt the work | Commission more research, reorder, drop a section | Changes to how the work proceeds, within what was delegated |
| Authority to alter the Objective | Decide the piece will argue something else, or stop | Amending the Undertaking, establishing another, or ending it |
| A referral | The question is put to someone entitled to answer | Nothing. A referral is not approval |
| The decision | The author decides: examine why the hypothesis fails | What it says, within its scope. Relaying it does not make it the relayer's |
| Adaptation that follows | Work is reallocated; dependent packages are revisited | Carrying out the decision, bounded by its scope |

```mermaid
flowchart TD
    F["Finding"] --> Q{"May this actor decide?"}
    Q -- "yes: within its delegation" --> A["The actor decides"]
    Q -- "no" --> R["Refer to someone who may"]
    Q -- "not established" --> R
    R --> W["Pending: not approval"]
    W --> D["The authority holder decides"]
    A --> P["Keep the decision and its provenance,<br/>in proportion"]
    D --> P
    P --> U["Adapt the work within the decision's scope"]
```

*A finding is not authorisation. The diagram shows meanings, not steps,
states or components. The question is asked of each decision: one finding
can lead down two branches.*

Who may decide what, how authority is delegated and where a matter is
referred are stated on the
[organisational domain](./organisational-domain.md#decision-authority)
page. Asked who may decide, the answer is a holder, no one, or not
established, and the three stay distinguishable. This page adds what
bears on coordination:

- **Asking to be told is not asking to be permitted.** A question about
  who may decide, or what a rule means, waits on no decision, and its
  answer authorises nothing.
- **Pending is not approved.** Work the question does not touch may
  continue. Who judges what is untouched, and what follows when no answer
  comes, is an
  [open matter](../../plans/open-decisions.md#refusal-lapse-and-concurrent-attempts).
- **A decision is tied to its context.** A material change in that context
  calls for a fresh look at whether the decision still applies.
- **Selecting is not assessing, and deciding is not producing.** A
  contribution may be judged acceptable and not chosen. Whoever made a
  proposal does not thereby decide between proposals.
- **A disagreement is not a failure.** Two findings that contradict each
  other are two results. No decision is owed merely because they differ.
- **Ending is a decision with a reason**, and the reason stays
  intelligible.

**Decided.** An Undertaking's Objective and scope may change through
legitimate operations. Authorised actors determine whether to amend the
Undertaking or establish another
([Objective and Undertaking](./undertakings-and-coordination.md#objective-and-undertaking)).
Authority to adapt the work does not include it. The line is not always
sharp: dropping the chapter that carried the argument may alter the
Objective in effect, so an actor that suspects it is doing so refers.

What is kept about a significant decision, in proportion: the decision;
who actually made it, as distinct from who relayed it; its scope; the
evidence it rested on; and what changed in consequence. Scope and evidence
are what let someone judge later whether it still applies. For a light
piece of work this may be one sentence in the report.

The journeys that probe this section are UJ-05, UJ-06, UJ-10 and UJ-11
([index](./scenarios.md#the-journeys-uj-01-to-uj-17)); scenario 5 on the
scenario page walks through a referral.

## Five things about history

**Decided.** Five things are kept apart, and none is inferred from
another. A bus or a ledger does not establish completeness or
authoritative reconstruction.

| Thing | The question it answers | What it does not establish |
|---|---|---|
| **Told** (distribution) | Who has been told what happened? | That anything is kept; that everyone interested heard, once and in order |
| **Kept** (durable history) | What was kept, and can it be inspected later? | That it is complete; that a gap would be noticed |
| **Current state** | Where does the work stand now? | That the answer was derived from the history, agrees with it or is current |
| **Reconstruction** | Can where things stood be worked out again from what was kept? | That it can be done at all |
| **Present applicability** | Does what was found or decided then still hold now? | Anything about the record. It is a judgement, made by someone |

```mermaid
flowchart LR
    H["What happened"] --> D["Told"]
    H --> K["Kept"]
    H --> S["Current state"]
    K -.->|"only if complete, ordered,<br/>correlated and interpreted"| R["Reconstruction"]
    K --> A["Present applicability"]
    C["Current circumstances"] --> A
```

*The five are meanings, not components. No edge runs from told to kept,
or from kept to current state, because neither may be assumed.*

Four consequences.

- **A mechanism is not a guarantee.** That something distributes or keeps
  records says nothing about whether what it keeps is complete, ordered or
  enough to rebuild state. Each property has to be established. State
  machines and event-mediated exchange are candidate mechanisms for doing
  so, not assumptions of the domain.
- **Reconstruction has conditions.** It needs facts that are sufficient,
  complete, ordered and correlated, and a defined way of reading them. A
  history can be durable and incomplete, or complete with no agreed
  interpretation.
- **Recording and legitimacy are different.** Establishing that a change
  in the standing of work is legitimate belongs to
  [operational coordination](./operational-coordination.md). A recorded
  fact is not thereby legitimate. Light work may legitimately leave little
  record where nothing required one.
- **Authoritative means that the record prevails about the facts it
  holds.** It does not mean the record is sufficient, or that it can
  detect its own gaps. The practicable guarantee is
  [history integrity](./guarantees.md#history-integrity); what a history
  is authoritative for in a given arrangement is an
  [open matter](../../plans/open-decisions.md#what-operational-history-is-authoritative-for).

History and current state come apart most plainly on
[partial success](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery):
a contribution is kept and the record of it is not. Making the current
state intelligible is the concern of
[operational awareness](./operational-awareness.md).

## Historical evidence and current applicability

**Decided.** A record that work was completed or accepted at an earlier
point does not establish that its contribution remains present or
applicable in the current result. Accurate historical evidence is
preserved, and a representation of the current state makes no unsupported
claim about continuing validity or availability
([disposition, 3.4](../../context/architect-disposition-2026-12-11-hidden-treasure.md)).
The same holds of findings, decisions and assurance: historical evidence
does not establish present applicability (I-06).

### Recorded as done, no longer present

A case observed in one existing product, cited as evidence and not as
intended architecture (finding F7; see [Sources](#sources)).

Two Work Packages ran in parallel, each with a declared scope of files.
The attempt on the second also changed a file in the first one's scope.
Each was reviewed within its own scope and accepted. Incorporation of the
second was refused because the two overlapped. The stated remedy was
followed, and the overlap was resolved in favour of the second one's
version. At the end:

- the result held the second Work Package's version of the file;
- the first Work Package's reviewed change was not in the result;
- both Work Packages were recorded as done, and validation passed.

Every entry in the record is true as history. The first Work Package was
performed, reviewed and accepted. The record does not establish that the
reviewed contribution is in the current result, and here it was not.

The landing may itself have been legitimate: the resolution that replaced
the change was reviewed too. What was missing is that nothing connected it
back to the standing of the first Work Package. No one was told that an
accepted contribution had been superseded.

A non-software case has the same shape. A chapter is proofread and marked
done. A later merge of the manuscript restores an older draft of that
chapter. The proofreading record is true. The book in hand does not
contain the corrections.

### What an actor does differently

- **The history is kept as it is.** "Accepted on that date, by that
  reviewer, in that form" stays true and is not rewritten to match the
  present.
- **A current-state answer says what it rests on.** "Recorded as accepted"
  and "present in the current result" are different answers. Where only
  the first is known, only the first is claimed.
- **Presence is established from the result.** The contribution itself is
  the witness. Whether it is still there is found by looking at the
  result, not by reading the record again.
- **A divergence is surfaced, not settled silently.** Restoring the
  contribution, accepting that later work supersedes it, or reopening the
  Work Package is a decision for whoever may
  [decide its disposition](./work-packages-and-execution.md#contribution-and-disposition).
  The record of acceptance is not that decision.
- **Reassessment is proportionate.** A changed expectation or a changed
  result does not automatically invalidate unrelated work. What is
  reassessed is what the change touches.

Who notices that a recorded decision or assurance has lapsed is not
settled by this. **Candidate:** whoever relies on it for a present claim
checks it against present circumstances, and the party that changes a
result reports what it replaced
([protection against silent overwrite](./guarantees.md#protection-against-silent-overwrite)).
What an [assurance claim](./organisational-domain.md#assurance-claims)
establishes, and for how long, is stated with the claim.

## Authority over recorded meanings

**Decided.** Authority over a meaning or a contract follows domain
responsibility, not repository boundaries or ownership of an
implementation. Owning an event envelope or a delivery mechanism does not
establish ownership of the meaning an event conveys
([disposition, Decision 2](../../context/architect-disposition-2026-12-11-hidden-treasure.md)).

For a recorded fact, six things are told apart. The example column is an
illustration.

| Kept apart | For the fact "this contribution was accepted" |
|---|---|
| Architectural meaning and intended guarantees | What acceptance means and what it does not establish |
| Semantic collaboration contract | Who may say it, to whom, and what the receiver may rely on |
| Technical interface and transport contract | The message format and how it is delivered |
| Authoritative operational information | The record that prevails about whether it was said |
| Derived representations | A board, a summary or a status view built from it |
| Implementations | The product that realises any of these |

**Candidate.** The meaning of a recorded fact belongs to the domain in
which it came to be true: acceptance to whoever holds the authority to
accept, the standing of a Work Package to operational coordination, what
governance applied to the context that set it. Keeping the record is a
[generic capability](./README.md#generic-capabilities), used in the
measure governance and the work require. Whoever keeps or carries a record
does not thereby define what it means.

A consumer may keep a derived representation where that is useful,
provided it does not become a competing authority on the meaning. Which
repository, package or service is responsible for each contract is a
solution-design decision where it is not already established. No party is
required to conform to an intended contract that has not been sufficiently
described
([the contracts Core adapts to](../../plans/open-decisions.md#the-contracts-core-adapts-to)).

For exchanges between domains, the same distinctions are applied on the
[collaboration view](./collaboration-catalogue.md#what-a-contract-states).

## Sources

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decision 2 and section 3.4, recorded in
  [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md).
- [Reconciliation direction](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  and
  [baseline direction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  of 11 December 2026: proportionate traceability, operational history
  and evidence, and the decision on Undertaking.
- [First commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
  and [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
  of 11 December 2026: the information categories, the researcher example
  and the conditions for reconstruction.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  D-07, D-13, D-19; I-06, I-07; journeys UJ-05, UJ-06, UJ-10, UJ-11,
  UJ-12 and UJ-17.
- [Purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md),
  8 December 2026: the same concern stated for engineering practice.
- Evidence for the F7 case:
  [Hidden Treasure, operational evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/hidden-treasure/operational-evidence.md),
  finding F7 and probe P-5, reproduced by execution against
  `spec-kitty/spec-kitty` at commit
  `b7b31eceeb1a84342a4707726191bd95f5b69356`. One implementation, one
  commit, mechanical reviews; the probe did not test a stray change that
  causes no conflict.
- [Hidden Treasure, architectural review](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/hidden-treasure/architectural-review.md):
  the reading of "authoritative" as precedence for what is recorded.
- Earlier text of this page: revision `173498b` of this repository. The
  questions it listed are in the
  [reconciliation record](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/untangled-kitty/untangled-kitty-reconciliation.md)
  and, where still open, on the
  [worklist](../../plans/open-decisions.md).
