---
title: Work Packages, attempts and execution arrangements
description: A Work Package as intended work apart from its attempts; responsibility, allocation and participation; progression, specialists, dependencies and lanes.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [untangled-kitty, domain-architecture, work-package, execution-attempt, dependencies, lanes, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: The quoted statements are yours. Check the section on responsibility and participation, the narrowed critical review and the property table.
  - profile: kitty-maintainer
    guidance_text: Nothing here describes or assesses existing code. What is reported about Core and Kitty Events is marked as a report, and the guarantees to verify are listed for later.
  - profile: software-engineer
    guidance_text: A Work Package is intended work, not a session, a branch or a record. No diagram on this page is a state machine or a component design.
  - profile: innocent-bystander
    guidance_text: A job to be done stays the same job when the person doing it is interrupted or replaced. Most of this page follows from that.
related:
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/placement-and-lifetimes
  - architecture/domain/untangled-kitty-reconciliation
  - architecture/domain/operational-coordination
  - architecture/domain/collaborative-execution
  - architecture/domain/work-context
  - architecture/domain/organisational-domain
  - architecture/coordination-semantics
  - context/glossary
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: The reconciliation commission, section 2, "Work Packages and attempts" and "Proportionate traceability".
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The first commission; sections 8, 9, 10 and 13 are the source of this page.
  - ref: context/design-debrief-2026-12-11-untangled-kitty
    note: The design debrief; sections 6, 7 and 8 and Figures 6 to 10.
  - ref: context/untangled-kitty-acceptance-material-2026-12-11
    note: The acceptance material. Desiderata D-01, D-12 and D-21 to D-27, invariants I-01 to I-04 and journeys UJ-01 to UJ-03, UJ-09 and UJ-15 are cited from it by identifier.
---

# Work Packages, attempts and execution arrangements

A Work Package is a coherent unit of intended work. It is the same piece of
work however its coordination is arranged, and it stays the same piece of
work when whoever was doing it is interrupted, replaced or moved.

*View: domain decomposition.*

Standing: statements from section 2 of the Architect's
[reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#work-packages-and-attempts)
are marked **Direction, 11 December 2026**; where they refine the earlier
sources, this page follows them. Statements quoted from the
[first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
and the [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
of the same day are **Architect's direction (2026-12-11)** unless marked
otherwise; "commission" alone means the first commission. They are design to capture, not accepted decisions, and this page
is a draft. What the Architect says about existing software is marked
**Architect's report (not verified)**. Examples, readings and the critical
review are **Proposed here**. Concepts on this page are semantic levels. They
are not entities, records, services, states or events, and "The introduction
of a concept does not automatically require the introduction of a
corresponding software component or persistent entity" (commission, section 4).
The limit of that guardrail is discussed in the
[critical review](#critical-review), point 10. The Architect has since
stated it for the Undertaking (UK-54); for the Work Package the objection
stands.

Desiderata (D-nn), candidate invariants (I-nn) and journey criteria
(AC-nn.m) are **agreed design direction and candidate criteria (acceptance
material, 11 December 2026)**. They are cited by identifier from the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
which holds their wording, and are "not blanket ratification of
implementation consequences". Where its wording predates the direction, it
is read under the direction.

The marks are defined in the
[legend on the reconciliation page](./untangled-kitty-reconciliation.md#marks).
Statements from the debrief are marked Architect's direction because the
commission names the debrief as its source material and says to consult it
"in its entirety". The debrief was written by an adviser. Section 2 of the reconciliation commission states the established direction, marked **Direction, 11 December 2026**. Statements of the first commission or the debrief that it does not restate keep the mark **Architect's direction (2026-12-11)**, and inferred consequences remain unapproved (first commission, section 17). This settles [UK-52](./untangled-kitty-reconciliation.md#uk-52-how-far-the-approval-of-11-december-extends).

## The proposition

**Direction, 11 December 2026.** "Shared semantics should support direct and
elaborate coordination without requiring the package to know its enclosing
mechanism." The first commission put it as a proposition to formalise: that
directly invoked work and "Mission-allocated Work Packages share the same
underlying work execution semantics" (section 8).

Two sentences of the first commission carry most of the weight:

- "A Work Package represents intended work, not an execution session."
- "The coordinating mechanism should not unnecessarily influence the
  fundamental semantics of performing the work."

The direct case and the elaborately coordinated case are the two ends the
direction names. They are not two kinds that every package must be one of:
the arrangements are not a partition
([undertakings and coordination](./undertakings-and-coordination.md#coordination-arrangements)).
The first commission's section 8 calls the directly invoked work "Governed
Operations"; this page says *directly invoked Work Package*, and the
precise usage is part of
[UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation). The
proposition is tested, not only restated,
[below](#where-the-proposition-could-fail).

The journey for the direct end is
[UJ-01](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-01--a-simple-individual-undertaking):
the actor "can undertake the work without provisioning a dedicated
execution environment" (AC-01.1), and "No decomposition, delegation or
incorporation activity is required unless relevant" (AC-01.2). The second
criterion is the proposition seen from the small end: decomposition,
delegation and incorporation are things work may need, not things a Work
Package brings with it. That is D-12, composability, which the source sets
beside D-01 as its two points of emphasis
([undertakings and coordination](./undertakings-and-coordination.md#the-desiderata-behind-the-direction)).

What an Undertaking is, and the arrangements that coordinate it, are on
[undertakings and coordination](./undertakings-and-coordination.md). This
page starts where coordination hands work to someone.

## Work Package

**Direction, 11 December 2026.** "A Work Package is a coherent unit of
intended work, distinct from an execution attempt. Retry, interruption and
reassignment need not create a new package."

| Property | What the sources say | Source |
|---|---|---|
| Identity | "Its identity remains meaningful across interruption, retry, reassignment and changes in execution environment." | First commission, section 8 |
| Coherence | "A Work Package is intended to represent a coherent viable increment of valuable work." "The term atomic, where used in prior discussions, concerns incremental coherence rather than transactional atomicity." | First commission, section 8 |
| Size | "The appropriate size of a Work Package involves trade-offs between coordination overhead, feedback latency, execution duration, interference and integration cost." "Do not prescribe universal package sizes or require decomposition into the smallest technically executable activities." | First commission, section 8 |
| Size, both ways | "Too-small packages increase administration; too-large packages delay feedback and increase integration risk." | Debrief, section 7 |
| Independence from mechanism | The package need not know its enclosing mechanism. | Direction, 11 December 2026 |
| Responsibility and allocation | Not assumed to rest with one responsible individual: "Joint work, two-person controls and offered work challenge a universal single-responsible-individual assumption." Who answers for the work, who is allocated it and who takes part are distinct. Whether and how a package is allocated, and with what cardinality, is open. See [below](#responsibility-allocation-and-participation). | Direction, 11 December 2026; open: [UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work) |

"Atomic" is the word most likely to mislead. It does not promise that a
package either happens entirely or leaves no trace. It says that the package
is worth having as one piece: its result makes sense and has value when it
arrives, without waiting for a sibling. The desideratum is D-21,
incremental coherence: "meaningful assessable increments". "Assessable" adds
something to the commission's "viable" and "valuable": an increment is one
that someone can judge when it arrives.

**Open:** the shared properties of a Work Package, its lifecycle and the
cardinalities of allocation (Direction, 11 December 2026;
[UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property),
[UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)).

*How this changed.* The glossary entry of 29 November 2026 called a work
package "A unit of work inside a Mission: at base a collection of tasks". The
first commission of 11 December defined it as "a coherent, valuable increment
of intended work allocated to a responsible actor" (section 4). The
reconciliation commission of the same day keeps the coherence, drops
"inside a Mission", and does not carry the single responsible actor over as
universal. It leaves open whether and how a package is allocated: "Shared
properties, lifecycle and allocation cardinalities remain open" (section 2).
"Its granularity is not predefined" holds. The
earlier wordings are in their source records and the
[discrepancy register](./untangled-kitty-reconciliation.md#work-execution-and-results)
(UKR-14; [UK-33](./untangled-kitty-reconciliation.md#uk-33-the-earlier-work-package-entry)).

### Responsibility, allocation and participation

**Direction, 11 December 2026.** "Joint work, two-person controls and offered
work challenge a universal single-responsible-individual assumption.
Distinguish responsibility, accountability, allocation, participation,
decision authority and actual attempts."

The debrief's "One responsible actor per allocation" (section 6) is one
pattern, not the definition. The meanings and examples are **Proposed
here**. The organisational domain already keeps responsibility and
accountability apart: "Doing something, and answering for it, can rest with
different parties"
([organisational domain](./organisational-domain.md#ubiquitous-language)).

| Keep apart | What it answers | Example where it differs from the others |
|---|---|---|
| **Responsibility** | Who is to see that the work gets done. | A translation team shares responsibility for a document; no single member holds it. |
| **Accountability** | Who answers for the work and its result. | A head of department answers for a report that a colleague is responsible for producing. |
| **Allocation** | Who the work has been given to, by someone entitled to give it. | Work on a volunteer rota is offered and taken; nobody allocates it. |
| **Participation** | Who takes part in the work. | A reviewer and an assistant take part in a chapter without holding it. |
| **Decision authority** | Who may decide about the work or its result. | Under a two-person control, neither of the two who performed a payment release may alone decide that it stands. |
| **Actual attempts** | Who in fact performed each occurrence of the work, with which profile and where. | The allocated inspector is called away; a second inspector completes the inspection. |

Three patterns that a single responsible individual does not describe:

- **Joint work.** Two or more actors hold the work together, and neither
  holds a part of it.
- **Two-person controls.** Two parties are required on purpose, so that
  neither alone can perform or approve the work. The second is a control, not
  a helper.
- **Offered work.** The work exists before anyone holds it. It is offered,
  noticed or taken, not allocated.

**Open**, and not settled here: whether a group may hold a Work Package,
whether allocation is part of what a package is or something it may acquire
([UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work));
who holds work between attempts
([UK-63](./untangled-kitty-reconciliation.md#uk-63-concurrent-attempts-and-who-holds-work-between-attempts));
who stays responsible when a dispatcher hands a whole package on
([UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment));
and how the organisational domain and coordination divide accountability and
authority, which the Direction leaves open
([UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking),
[UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation),
UK-64). The organisational domain establishes who holds which authority;
this page only keeps the meanings apart.

## Eight distinctions to preserve

**Architect's direction (2026-12-11).** The left-hand column is the first
commission's list (section 8), in its order. The meanings are a reading of
the commission and debrief. The examples of harm and the last column are
**Proposed here**.

| Keep apart | What each side means | What goes wrong when they are confused | Where Wayfinder already draws it |
|---|---|---|---|
| Intended work and execution attempt | The work to be done; one occurrence of doing it. | A session crashes while editing chapter 3. If the crash ends the work, the chapter is either lost from the plan or reappears as a second package with no history. | Partly. [Coordination semantics](../coordination-semantics.md#a-generic-interpreter): "Mission, work package, execution attempt and session are distinct identities." Execution Attempt as a named concept is new here. |
| Work allocation and actual execution | Someone is given the work (allocation); someone actually performs it. | A report says *the reviewer checked it* because the review was allocated to the reviewer, when another session did the reading. | Partly. Assignment and execution request are separate exchanges on [collaborative execution](./collaborative-execution.md#incoming-events-and-notifications); the line at assignment is open ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)). |
| Actor identity and reusable profile | The participant that acted; the reusable specialist guidance it was loaded with. | Two sessions load the same editor profile. A record that says only *the editor* cannot say which of them made a change. | Partly. The [organisational domain](./organisational-domain.md#roles) says a role is not "a contributor or agent profile". Profile is not yet a glossary term. |
| Role and responsibility scope | The function played; the extent of what the holder answers for and may decide. | A session in the reviewer role is taken to be responsible for the whole release because it is the reviewer. | Partly. The [organisational domain](./organisational-domain.md#ubiquitous-language) keeps role and role holder apart and names delegated scope. The pairing as worded is new here. |
| Work progression and actor-session progression | How far the intended work has come; how far one session has come. | A session ends, so the work is shown as done. Or the work waits on a decision, so a session is kept alive for nothing. | Partly. Coordination semantics: "Pending work does not require a blocked thread." |
| Work completion and result acceptance | The performer reports the work finished; someone entitled judges the result acceptable. | A specialist reports *done*, and that report is treated as approval of the result. | Yes. [INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority); collaborative execution "does not decide that the work is accepted". |
| Result acceptance and incorporation | The result is judged acceptable; the result is placed where it belongs. | An accepted correction is assumed to be in the published document, and is not. | New here. See [placement and lifetimes](./placement-and-lifetimes.md). |
| Incorporation and retirement permission | The result is in place; the environment or material that produced it may be removed. | A working copy is removed once its result is incorporated, while dependent work still reads from it. | New here. See [placement and lifetimes](./placement-and-lifetimes.md). |

**These eight and the eight candidate invariants are different lists.** The
number is a coincidence. The eight above are the first commission's
distinctions about work and its performance. I-01 to I-08 are the
[candidate invariants](../../context/untangled-kitty-acceptance-material-2026-12-11.md#candidate-operational-invariants)
of the acceptance material. They meet in the last three rows only:

| Row above | Candidate invariant | How close |
|---|---|---|
| Work completion and result acceptance | I-02 "Production does not establish acceptance." | Near, not the same. I-02 speaks of something having been produced; the row speaks of work reported as finished. |
| Result acceptance and incorporation | I-03 "Acceptance does not establish incorporation." | The same distinction. |
| Incorporation and retirement permission | I-04 "Incorporation does not establish permission to retire resources." | The same distinction. I-04 names what is retired: resources. |
| The first five rows | None | Attempt, allocation, actor and profile, role and scope, and the two progressions have no I-number. |

I-01 is under [six endings](#six-endings-that-are-not-the-same); I-07 under
[dispatcher and specialists](#dispatcher-and-specialists); I-05, I-06 and
I-08 are on
[placement and lifetimes](./placement-and-lifetimes.md#candidate-invariants-i-01-to-i-08).
The source says of its eight: "They do not imply that each requires a
separate entity, event store, state machine or approval ceremony.
Sometimes several of these facts will legitimately become established
through one action." The same holds of the commission's eight. The debrief's
vocabulary describes role
as "function and responsibility", which sits close to the fourth row; the
commission asks for the two to be kept apart, and this page follows the
commission.

**Direction, 11 December 2026**, on the last rows: "Distinguish completion,
acceptance, incorporation, persistence, publication, retirement and
continuing dependencies. Do not infer one solely from another." Persistence,
publication and continuing dependencies are on
[placement and lifetimes](./placement-and-lifetimes.md).

## Tasks, concerns and acceptance criteria

**Architect's direction (2026-12-11).**

- "A Task represents an activity contributing to a Work Package result"
  (commission, section 4). "A package aggregates tasks into a coherent
  valuable increment" (debrief, section 7).
- "Distinguish implementation concerns from acceptance criteria. Concerns
  guide attention and judgement; acceptance criteria establish explicit
  verifiable conditions where useful" (commission, section 8).
- "Not every concern should be converted into a deterministic acceptance
  criterion."
- "Specifications, planning, concerns, acceptance criteria and tasks are
  useful when warranted" (debrief, section 7).

*Example, proposed here.* For an editorial pass, *keep the author's voice* is
a concern: it tells the editor where to look and asks for judgement. *Every
figure has a caption* is an acceptance criterion: it can be checked. Turning
the first into a rule that can be checked mechanically would either miss the
point or bind the editor to a proxy.

None of these is required for every package. The proportion argument, and
the example of a handful of typographical corrections, are on
[decisions and operational history](./decisions-and-operational-history.md).

## Execution attempts

**Architect's direction (2026-12-11).** "An Execution Attempt represents a
particular occurrence of performing intended work" (first commission,
section 4). "The Architect confirms that multiple execution attempts may
serve the same Work Package" (section 9). **Direction, 11 December 2026:**
the package is "distinct from an execution attempt", and "Retry,
interruption and reassignment need not create a new package."

```mermaid
flowchart TD
    WP["Stable Work Package"] --> A["Attempt A: interrupted"]
    WP --> B["Attempt B: completed"]
    A -. "partial result / recovery context" .-> B
    B --> R["Result"]
```

*Figure 6 of the debrief, redrawn. Caption: "Work identity survives
interruption and reassignment." The boxes are meanings. They are not records
that must exist, and the picture is not a sequence every package follows.*

What the commission says about attempts (section 9):

- "An interrupted execution attempt does not inherently terminate the
  intended work."
- "An actor may be replaced, a profile-loaded session may be restarted, or
  useful partial results may be transferred to another execution context."
- "Preserve the history of these occurrences without requiring higher-level
  coordination to treat every retry as a new Work Package."

The debrief (section 6) adds that "attempts can differ in actor and
environment" and that "Attempt termination does not imply package
termination."

**Results.** "Results represent the outcomes or contributions produced
through execution" (commission, section 4). "Results may be artefacts,
findings, decisions or other outcomes" (debrief, section 1).

### Six endings that are not the same

"In particular, preserve the semantic differences between interruption,
unsuccessful execution, abandonment, completion, acceptance and fulfilment"
(commission, section 9). The commission names the six and does not define
them.

Guardrail: the six are meanings to keep apart. They are not states, the
table is not a lifecycle or a transition catalogue, and no row needs a
record, an event or a status of its own ("Do not prematurely specify an
exhaustive transition catalogue"; "Do not turn each distinction into a
compulsory entity, event or state"). The second and third columns are a
reading, **Proposed here**. In particular the column *A property of* is this
page's reading of what each word is said about; no source assigns the
endings to subjects, apart from the quotations shown. The last column
records only what a source says, and who establishes each ending is **Open**
([UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work)).

| | A reading | A property of | Who can establish it |
|---|---|---|---|
| Interruption | The attempt stopped before it finished, for a reason that says nothing about the work. | An attempt | Open. No source says. |
| Unsuccessful execution | The attempt ran and did not produce what was intended. | An attempt | Open. [Coordination semantics](../coordination-semantics.md#a-generic-interpreter) has "A failed verification is not an infrastructure failure.", which suggests at least two kinds. |
| Abandonment | The work is deliberately no longer pursued. | Open: an attempt, a Work Package or an Undertaking could each be abandoned. | Open. |
| Completion | The intended work has been performed. | A Work Package ("Work completion versus result acceptance") | Open. A performer can report it; whether the report establishes it is not said. |
| Acceptance | The result is judged acceptable. | A result | Not the performer by its own report: an outcome "is evidence, not authority" ([INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority)). Who does is open. |
| Fulfilment | The objective and applicable acceptance conditions are met. | An undertaking: "Fulfilment is a property of the undertaking relative to its objective and applicable acceptance conditions" ([glossary](../../context/glossary.md#coordination)). | Open ([DA-10](./questions.md#da-10-who-assesses-fulfilment); [UK-14](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)). |

I-01, "Termination does not establish fulfilment", and the debrief's
sentence "Fulfilment of objective differs from termination of pursuit"
(section 8) keep the last row apart from all the others.

Three journeys add distinctions the six do not contain. They are candidate
criteria, read here and not turned into further endings:

- **Disagreement is not unsuccessful execution.**
  [UJ-05](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-05--contradictory-research-findings):
  "Unresolved disagreement remains distinguishable from failed execution"
  (AC-05.4), and "Contradictory contributions can both be considered valid
  research results" (AC-05.1).
- **Not being chosen is not failing.**
  [UJ-06](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-06--selecting-one-of-several-valid-alternatives):
  "A contribution can satisfy its assignment without being selected"
  (AC-06.1); "Non-selection does not automatically imply contributor
  failure" (AC-06.5). So a result may be acceptable, complete and unused.
- **One contributor finishing ends nothing else.**
  [UJ-02](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-02--parallel-independent-contributions):
  "Completion of one contribution does not implicitly terminate another"
  (AC-02.4).

### Refusal

**Open.** The acceptance material's
[review aid](../../context/untangled-kitty-acceptance-material-2026-12-11.md#10-proposed-design-acceptance-criteria)
asks that "Failure, interruption, refusal and recovery have meaningful
semantics"; the debrief shortens it to "interruption/refusal/recovery are
intelligible". One criterion gives refusal a meaning, for an operation and
not for an actor: "An operation may refuse to continue without falsely
claiming successful recovery" (AC-08.5). No source says what it is for an
actor to refuse work, who may, or what follows.

| | |
|---|---|
| **What the acceptance material gives** | An operation that cannot safely go on may stop and say so; stopping honestly is preferred to appearing to recover (AC-08.5). After it, participants "can determine whether to resume, compensate, abandon or pursue an alternative course" (AC-08.6). |
| **What can be said without adding to the sources** | An actor declining an allocation, or being unable to take it, is not one of the six endings above. It is not an interruption, since no attempt need have begun. It is not unsuccessful execution, since nothing was performed. Kept at this level it is a seventh meaning to keep apart, not a state. |
| **What Wayfinder already holds** | [Collaborative execution](./collaborative-execution.md#incoming-events-and-notifications) answers an assignment with "Take it on, or decline explicitly." and an execution request with "Perform it and report, or refuse explicitly." [INV-06](../invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly) has unsupported or unauthorised semantics refused explicitly and never silently weakened. [Interaction semantics, 4](./interaction-semantics.md#4-requesting-work-and-reporting-what-happened): "Refusal does not imply that earlier side effects are undone." These predate 11 December and are worded for Missions. |
| **What is not stated anywhere** | Whether an actor may decline for reasons other than those of INV-06 (the open point "Declining and withdrawing" on [interaction semantics](./interaction-semantics.md#open-questions)). Whether a refused allocation leaves the Work Package as it was. Who is told, and who may allocate again. Whether refusing differs between direct invocation and Mission allocation. |

No semantics are proposed here. The point is carried under
[UK-66](./untangled-kitty-reconciliation.md#uk-66-refusal-and-work-silently-dropped); neighbours are [UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work) and [UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment).

## Progression

**Architect's direction (2026-12-11).** "The design direction is to share
progression semantics between direct invocation and Mission-allocated work
where their meanings coincide" (commission, section 9).

```mermaid
flowchart TD
    MA["Mission allocation"] --> TODO["To do"]
    DI["Direct invocation"] --> TODO
    TODO --> DG["Doing"]
    DG --> DN["Done"]
    TODO -.-> OE["Operational events"]
    DG -.-> OE
    DN -.-> OE
```

*Figure 7 of the debrief, redrawn. Caption: "Illustrative shared progression,
not replacement state machine."*

The figure draws two routes in, Mission allocation and direct invocation,
because they are the two ends of the range. Work coordinated any other way
arrives the same way; the package does not need to know which route it came
by.

The guardrail is the commission's too: "The illustrative progression of to
do, doing and done is not a proposed replacement state machine. Do not
prematurely specify an exhaustive transition catalogue." This page defines
no states and no transitions. The figure says one thing: work that arrives
by either route can be talked about as progressing in the same way, and its
progression can be made known. The box "Operational events" is not a
service; what events are for is on
[decisions and operational history](./decisions-and-operational-history.md).

**Architect's report (not verified).** "The existing Core is reported to
distinguish Mission coordination state from Work Package progression, with
formalised transitions communicated through Kitty Events. This is
implementation knowledge supplied by the Architect. Its exact current
guarantees have not been independently established by this commission"
(commission, section 9). The debrief (section 6) puts it as: "Existing Core
reportedly already separates Mission coordination and package state; direct
operation equivalence requires verification." Wayfinder has not verified
either statement, and this undertaking does not.

### Beside the coordination semantics page

[Coordination semantics](../coordination-semantics.md) was written between
29 November and 1 December 2026 and is not changed by this page. Read
together, the two agree in places and pull apart in others. The readings
are **Proposed here**.

| Coordination semantics says | Beside this page |
|---|---|
| "Mission, work package, execution attempt and session are distinct identities." | Agrees. The commission gives Execution Attempt a meaning and confirms several attempts per package. |
| "Mission lifecycles and work-package lifecycles are both configuration." | Agrees with keeping Mission coordination state apart from Work Package progression. |
| "Executors perform the work and report outcomes. They do not advance lifecycle state themselves." | Agrees with completion not being acceptance. It leaves open what "Done" in Figure 7 stands for: the performer's report, or a judgement about it. |
| Work-package lifecycles are "defined in Charter's Mission types"; the "nine-state software work-package lifecycle is a reference configuration". | Tension. If a lifecycle comes from a Mission Type, a directly invoked package has no Mission Type to supply one. What is shared "where their meanings coincide" must then be something other than a configured lifecycle, or direct invocation needs a source for its definition. Open ([UK-09](./untangled-kitty-reconciliation.md#uk-09-shared-progression-and-the-semantic-floor); [UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)). |
| Progression was "The authoritative sequence of a Mission's transitions" in the [glossary](../../context/glossary.md#coordination) until 11 December 2026. | Terminological. The commission speaks of "Work Package progression" as distinct from Mission coordination state, and the glossary defines progression for both. Whether an event history is authoritative and complete is a separate question: "A bus or ledger does not establish completeness or authoritative reconstruction" (Direction, 11 December 2026). [INV-03](../invariants.md#inv-03-progression-is-authoritative-in-the-event-model) states Mission progression as derivable from "the authoritative event record"; that wording sits in tension with the Direction and is not changed here ([UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). |
| "Pending transition execution" is kept distinct from lifecycle state (candidate semantic floor). | Unclear. Whether an Execution Attempt is what a pending transition execution waits for, or a different thing, is not said. Open ([UK-30](./untangled-kitty-reconciliation.md#uk-30-where-execution-attempt-sits)). |

## Dispatcher and specialists

**Architect's direction (2026-12-11).** "The coordinating actor maintains
the objective, relevant context, allocation decisions, dependencies,
progression and synthesis. Dedicated specialist sessions perform bounded
work using appropriate profiles and applicable Charter guidance"
(commission, section 10).

```mermaid
flowchart TD
    O["Operator: objective and authority"] --> D["Dispatcher: purpose, coordination, synthesis"]
    D <--> R["Researcher context"]
    D <--> E["Engineer context"]
    D <--> V["Reviewer context"]
```

*Figure 8 of the debrief, redrawn. Caption: "Specialist context separation
does not imply separate branches or environments." The three specialists are
examples, not a fixed set.*

**Architect's report (experiential evidence).** "The Architect reports that
this arrangement often improves focus and reduces context degradation,
including in sequential execution scenarios. Record this as experiential
evidence rather than a universal empirical finding" (commission, section
10). The debrief describes the arrangement as a main runner delegating most
execution to profile-loaded, Charter-aligned specialist sessions, and says
of the report: "This is experiential evidence, not a universal benchmark."
It is one practitioner's experience. Wayfinder holds no measurement of it.

**Costs.** The commission lists them (section 10):

| Cost | What it looks like (reading, proposed here) |
|---|---|
| "Handover loss" | Something the dispatcher knew does not reach the specialist, or the reverse. |
| "Repeated contextual grounding" | Each specialist has to be told, or find out again, what the work is about. |
| "Additional latency and computational expenditure" | More sessions, more waiting, more spent. |
| "Coordination complexity" | The dispatcher now has allocations, dependencies and reports to keep straight. |
| "Incomplete or misleading specialist reports" | The dispatcher synthesises from what it is told, not from what happened. |

The last cost is the reason completion and acceptance are kept apart: a
specialist's report is evidence about its work, not a judgement of it.

**Two kinds of separation.** "Distinguish cognitive context separation from
physical execution isolation. Separate agent sessions do not inherently
require separate repositories, branches, worktrees, lanes or contribution
destinations" (commission, section 10). A researcher and an editor can each
work with a clear head on the same shelf of documents. Whether they need
separate copies is a different question, answered by interference and
placement ([placement and lifetimes](./placement-and-lifetimes.md)), not by
the fact that they are separate sessions. The desideratum is D-27: "Context
separation independent of physical topology." It is one of the three
recorded as short formulations only.

**Sophisticated is not the same as heavy.** D-24, proportionate
orchestration: "bounded activity without unnecessary Mission-level
administration", with the source's refinement, "distinguish orchestration
sophistication from administrative overhead". A dispatcher with several
specialists is sophisticated orchestration. It does not follow that it
needs plans, records or ceremonies in proportion. The costs in the table
above are costs of the orchestration itself; administration is a separate
cost and is judged separately. "Mission-level" is the source's wording from
before the direction; read it as the administration of a fuller
arrangement.

**Capability is not authority.** "The technical ability to spawn a
specialist does not establish authority to delegate arbitrary work or
commission additional objectives" (commission, section 10). This is the
[organisational domain](./organisational-domain.md#collaboration-guarantees)'s
condition applied to a dispatcher: "Technical permission, competency,
assignment and operational autonomy do not independently confer legitimate
decision authority." It is I-07: "Technical capability does not confer
legitimate authority." A dispatcher delegates within what was delegated to it.
What it may delegate is established in the organisational domain; what
practice applies is on [contextual governance](./contextual-governance.md).

## Dependencies and contributions

**Architect's direction (2026-12-11).** The commission asks to "Distinguish
potential dependency meanings" and lists six (section 13). The examples are
**Proposed here**, from a writing undertaking.

| Dependency meaning | Example |
|---|---|
| "Required ordering of work" | The editorial pass follows drafting, because editing an unfinished draft wastes the editor's effort. |
| "Availability of a contribution" | Synthesis needs the research findings to be readable when it starts. |
| "Satisfaction of a condition" | Layout begins once the text is frozen. |
| "Availability of a decision" | Drafting waits until someone entitled has decided which of two contradictory findings the piece will follow. |
| "Practical grouping to reduce interference" | Two chapters that share a glossary are worked one after the other so that their authors do not overwrite each other. |
| "Relationships arising from a common intended result" | The three research strands relate to one another only because all three feed the same article. |

```mermaid
flowchart TD
    RA["Research A"] --> FA["Findings A"]
    RB["Research B"] --> FB["Findings B"]
    FA -- "requires" --> S["Synthesis"]
    FB -- "requires" --> S
```

*Figure 10 of the debrief, redrawn. Caption: "Dependency on findings may
differ from dependency on package completion." The arrows labelled
"requires" are the debrief's and mean that Synthesis requires the findings.*

The commission's example (section 13): "synthesis may require findings
produced by research rather than completion of a particular research Work
Package. Those findings might already exist, become available before the
package concludes, or be replaceable by an acceptable alternative.
Conversely, successful completion of the research package does not establish
that its findings remain available to dependent work."

The debrief (section 8) states the same four cases and one caution:

| Case | In the debrief's words |
|---|---|
| Early | "A result may become available before producer completion" |
| Already there | "already exist" |
| Replaceable | "or be substitutable" |
| Finished, but gone | "A completed producer may leave its result inaccessible." |
| Ordering still matters | "Do not eliminate explicit work-order dependencies where sequencing itself matters." |

The commission's form of the caution: "Preserve ordinary sequencing
dependencies where ordering itself is meaningful."

**Agreed design direction and candidate criteria (acceptance material,
11 December 2026).** The desideratum is D-10, dependency continuity:
"Required capabilities, information and contributions remain available or
are appropriately substituted." The source's
[section 4](../../context/untangled-kitty-acceptance-material-2026-12-11.md#4-independent-lifetimes-and-relationships)
gives the test: "What matters is whether the dependency remains adequately
satisfied." Three things in it bear on this section.

- **A dependency may cross undertakings.** The source's diagram has another
  undertaking that "requires" a contribution. The examples above are all
  between packages of one undertaking. Nothing limits dependency to that.
- **What is depended on is wider than a contribution.** D-10 lists
  "capabilities, information and contributions". The commission's six
  meanings name a contribution, a condition and a decision; a capability is
  not among them.
- **The dependent's side has criteria.**
  [UJ-09](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-09--dependency-failure-and-substitution):
  the affected "can establish which dependency is no longer satisfied"
  (AC-09.1); "Unavailability is distinguishable from permanent
  impossibility" (AC-09.2); a substitute may satisfy the dependency "where
  permitted" (AC-09.3); "Changed expectations or risks are referred to
  legitimate decision authority" (AC-09.4); "Unaffected work can continue
  where appropriate" (AC-09.5). "Where permitted" and AC-09.4 make
  substitution a matter of authority as well as of fit. Who permits is not
  said (UK-13).

[UJ-02](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-02--parallel-independent-contributions)
adds: "Required inputs and relevant dependencies are intelligible"
(AC-02.2) and "Contributions can become available independently of their
incorporation" (AC-02.5). The second is the *early* case of the table
above, stated as a criterion.

**Open.** "The dependency semantics remain partially elaborated." The
commission sets a limit on both sides: "Do not prematurely collapse every
dependency into one generic relationship or introduce an elaborate dependency
ontology." The table above is therefore a list of meanings to keep in view.
It is not a set of dependency types, and nothing on this page says how a
dependency is expressed or checked. The debrief calls this an "Open design
question" and lists "Dependency meaning and substitution" among its
outstanding questions (section 13). It is retained open as [UK-13](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks).

**Research evidence.** The debrief (section 8) says the "Earlier Independent
Lives findings motivate continuity of required availability, not indefinite
retention of original resources. Substitution or renegotiation may suffice."
The [Independent Lives synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md)
(section 4) records, as interpretation, that the word dependency "bundles
ordering, need for availability and need for validity", and (section 9) that
"Dependencies between units of work" on
[operational coordination](./operational-coordination.md) "covers the
ordering sense only". That is evidence about one implementation and a set of
constructed scenarios. It supports the commission's distinction and does not
decide it. Lifetimes, retention and incorporation are on
[placement and lifetimes](./placement-and-lifetimes.md).

## Decomposition, execution arrangement and lanes

**Architect's direction (2026-12-11).** "Retain the distinction between work
decomposition and execution arrangement" (commission, section 13). "Work
decomposition is distinct from execution arrangement" (debrief, section 7).
Decomposition says what pieces of intended work there are. Execution
arrangement says how their performance is organised: what runs after what,
what runs side by side, and where.

Two desiderata state it
([acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md#subsequent-coordination-desiderata)).
D-22, decomposition independence: "decomposition does not unnecessarily
prescribe execution arrangements." D-23, selective concurrency: "sequencing
and parallelisation reflect expected benefits, dependencies and
interference." D-23 gives the grounds for running things side by side:
that it is expected to help. That it is possible is not among them.

```mermaid
flowchart LR
    A["WP A"] --> B["WP B"]
    C["WP C"] --> D["WP D"]
    B --> F["Finalisation"]
    D --> F
```

*Figure 9 of the debrief, redrawn. Caption: "Parallel lanes may contain
sequential packages; grouping is an arrangement, not work identity." The
figure shows two lanes, A then B and C then D, converging. It does not say
that a lane is a branch, an environment or a record.*

On lanes the commission says (section 13): "Lanes may represent useful
groupings of related sequential work, including parallel arrangements that
subsequently converge. They are not necessarily fundamental units of work
identity, contribution ownership, environment lifetime or retirement
authority." The debrief's vocabulary has Lane as "Optional grouping of
sequential work in an execution arrangement."

**Lanes are not universal.** The acceptance material makes the point with a
journey.
[UJ-03](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-03--collaborative-work-in-a-shared-environment)
has two or more contributors developing one shared result, as in "pair
programming, joint document editing and collaborative modelling". Its
criteria: "Separate execution environments are not mandatory" (AC-03.2);
"Appropriate interference protections can be applied where needed"
(AC-03.3); "The shared result can be assessed without manufacturing
individual artefacts merely for coordination purposes" (AC-03.4). The source
calls it "an important counterexample to treating lanes as a universal
abstraction". The last criterion also bears on
[joint work](#responsibility-allocation-and-participation): a jointly made
result need not be cut into one piece per person so that coordination has
something to count.

[UJ-15](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-15--alternative-execution-arrangements)
states the range: "A simple undertaking may use one shared destination";
"Parallel participants may use separate contribution environments where
appropriate"; "Isolation is available without becoming universally
mandatory"; and across all of them "Coordination semantics remain
consistent" (AC-15.1 to AC-15.4). "Participants can understand applicable
interference and preservation guarantees" (AC-15.5): what an arrangement
protects against is to be knowable, which is D-16's second half
([placement and lifetimes](./placement-and-lifetimes.md#placement-roles)).
[UJ-02](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-02--parallel-independent-contributions)
is the separate case: "Contributors can progress independently" (AC-02.1).

So isolation, concurrency and grouping are each chosen for a reason and
none is the default. UJ-15 is about execution arrangements. It is not about
the coordination arrangements A to D, though AC-15.3 is close kin to
[the proposition](#the-proposition).

**Research evidence (hypothesis, not conclusion).** The
[Independent Lives synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md)
(section 1) lists the lane branch as one of five candidate sites of
conflation in the implementation it read, at a pinned baseline of the Core
repository (`831a3271`): "One branch stands for a group of work, a dependency
node, an environment, a carrier of contribution and evidence". It also
reports that one record per lane "carries four of the five things"
(section 8). The synthesis marks each of these as the reporter's
interpretation of what was read, not run, and says that none of its answers
"says what the domain should contain". The commission's four "not
necessarily" items line up with what that reading found bundled together.
That is a correspondence worth noticing. It does not show that lanes caused
any difficulty, and it is not intended architecture.

## Critical review

Everything in this section is **Proposed here** or **Open**. Each open
point carries the identifier of its question under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)
on the reconciliation page.

1. **How many Work Packages does direct invocation involve?** The first
   commission's arrangement A has "a single specialist" performing "a bounded
   Work Package". An earlier version of this review asked whether a Governed
   Operation is *always exactly* one Work Package, as if the arrangement
   were a category with a fixed cardinality. Under the direction of 11
   December it is a recognisable arrangement, not a category, and the number
   of packages is one of the characteristics that vary. What remains is the
   usage question: an arrangement and a piece of work are different kinds of
   thing even when there is one of each ([UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation)).
2. **Who is responsible when a dispatcher delegates the whole package?**
   If a dispatcher is allocated a package and hands all of it to a
   specialist, either the dispatcher stays responsible and the specialist
   performs an attempt, or a second allocation has been made. The first
   reading keeps allocation and execution apart, as the commission asks.
   It also shows why responsibility, accountability and allocation must be
   kept apart ([above](#responsibility-allocation-and-participation)).
   **Open** ([UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment)).
3. **Does reassignment make a new allocation?** Identity survives
   "reassignment", and reassignment "need not create a new package". So a
   package can have several allocations over time. Whether an allocation is
   then something with its own history, beside the attempts, is not said.
   **Open** ([UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment)), and not to be answered by inventing a record.
4. **Result, Contribution and Outcome.** Wayfinder has three words near
   one another. Outcome: "A correlated report of an execution, with origin
   and attribution." Contribution (exploratory): "An identifiable output
   intended to advance an undertaking, independent of the environment that
   produced it." Results: "the outcomes or contributions produced through
   execution." The commission's wording suggests Result is the wider term
   and that a contribution is one kind of result. An Outcome in the existing
   sense is a report about an execution, which is not the thing produced.
   Independent Lives found that Contribution as defined "describes a result
   of publication, not a given". **Open** ([UK-08](./untangled-kitty-reconciliation.md#uk-08-result-outcome-contribution-and-acceptance)); the three should not be merged or
   ranked without the Architect.
5. **Where Execution Attempt sits.** Performing work is
   [collaborative execution](./collaborative-execution.md)'s concern, so an
   attempt looks at home there. But knowing that several attempts served one
   package, and that an interrupted attempt did not end the work, is
   [operational coordination](./operational-coordination.md)'s. A reading:
   the attempt is an occurrence in collaborative execution, and its relation
   to the package is known to coordination. That reading leans on the
   undrawn line at assignment
   ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)).
   **Open** ([UK-30](./untangled-kitty-reconciliation.md#uk-30-where-execution-attempt-sits)).
6. **What is shared, if lifecycles are configured?** See the fourth row of
   the comparison with coordination semantics. The qualifier "where their
   meanings coincide" admits that they may not always. Nothing yet says how one would
   tell. **Open** ([UK-09](./untangled-kitty-reconciliation.md#uk-09-shared-progression-and-the-semantic-floor); the lifecycle's source is also [UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)). The
   table [below](#where-the-proposition-could-fail) is a first attempt at
   telling.
7. **Is a Task anything more than an activity?** A Task is "an activity
   contributing to a Work Package result". The sources give it no identity,
   progression or allocation of its own, and this page gives it none. If
   tasks were later given their own progression, the argument against
   decomposing "into the smallest technically executable activities" would
   need to be made again one level down. **Candidate** reading: a Task is a
   way of describing the work inside a package, not a smaller package.
8. **Partial results.** "Useful partial results may be transferred to
   another execution context." A partial result has not been accepted, and
   may not be coherent. Whether the next attempt may rely on it, and who
   says so, is not addressed. **Open** ([UK-32](./untangled-kitty-reconciliation.md#uk-32-reliance-on-partial-results)).
9. **Recursion.** The 2026-11-29 confirmation lets a work package "delegate
   fulfilment to another Mission". Under the new vocabulary that would be a
   Work Package whose performance is itself coordinated. It is not clear
   whether that is a child Undertaking, a coordination arrangement for the
   same package, or a kind of attempt. **Open** ([UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion)); it touches
   open decision [D-06](../../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)
   (not the desideratum D-06).
10. **The guardrail against records and the guarantees pull against each
    other.** **Proposed here** as an objection. UK-54 is since sufficiently
    resolved for the Undertaking, which is identifiable and referenceable
    with no continuity mechanism required. For the Work Package the
    objection stands as written, read with the direction on
    [modelling restraint](../../handbook/design-from-the-problem.md#modelling-restraint). This page
    says that no level is an entity or a record. It also lists, as
    guarantees to establish, that a Work Package keeps one identity across
    interruption, retry, reassignment and a change of execution
    environment, that the history of attempts is kept, and that who was
    allocated the work and who performed each attempt can both be told.
    The commission asks for the same things: an identity that "remains
    meaningful" across those events, and "Preserve the history of these
    occurrences". Identity that outlasts a session, a history, and
    attribution after the fact each need something durable to hang on.
    Stated plainly, the limit of the guardrail is this:

    | The guardrail does say | The guardrail cannot mean |
    |---|---|
    | No concept automatically requires "a corresponding software component or persistent entity". The levels are "not compulsory records" (debrief, section 1). The retrospective categories are "not mandatory fields or documents" (commission, section 11). | That nothing durable identifies a Work Package, or relates an attempt to it, or says who performed it. If that were so the guarantees below could not be met by any realisation. |

    What the sources do not resolve: which minimum the guarantees
    themselves imply, for which levels (Work Package and Execution Attempt
    here; Undertaking on
    [undertakings and coordination](./undertakings-and-coordination.md#critical-review)),
    and how that differs from the minimum that applicable governance may
    set ([UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)). The first is implied by the design itself; the second
    varies with context. This page names no identifier, field or record,
    and does not choose between a durable identifier and some other
    carrier. It records that *not a mandatory record* and *no durable
    identity* are different claims, and that only the first is in the
    sources.

### Where the proposition could fail

**Proposed here**; **Open** (UK-55). The proposition is that a Work Package
means the same thing however it is coordinated. Restating it does not test
it. The table sets six properties of a Work Package against the two ends of
the range the sources describe: direct invocation (arrangement A) and
coordination of several packages (B to D, which the debrief calls
Missions). The two columns are not a partition of all arrangements; they
are where the sources say most. A cell holds only what a source says; where
no source says anything it reads *not stated*. Statements about existing
software are marked as reports.

| Property | Direct invocation (A) | Coordination of several packages (B to D) | Said by the sources? |
|---|---|---|---|
| Who allocates | "An operator invokes a single specialist to perform a bounded Work Package." (commission, section 6, A) The word allocation is not used of this case. | B: "An operator manually invokes multiple Work Packages and coordinates their relationships." C: a coordinating agent "determines which specialist actors to invoke". In the dispatcher arrangement the coordinating actor maintains "allocation decisions" (section 10). D: not stated. | Partly. Who invokes is said for A, B and C. Whether invoking under A is an allocation in the sense of "One responsible actor per allocation" is not stated. |
| Who may accept the result | Not stated. In the typo example the actor "performs the corrections, incorporates the changes and reports the result" (section 11); no acceptance is mentioned. | Not stated. | No. The sources say only that "Work completion versus result acceptance" are to be kept apart. |
| Where progression semantics come from | Not stated. | Not stated by the sources of 11 December. **Architect's report (not verified):** the existing Core "is reported to distinguish Mission coordination state from Work Package progression". Earlier, [coordination semantics](../coordination-semantics.md#a-generic-interpreter) has work-package lifecycles "defined in Charter's Mission types". | No. The direction is to share them "where their meanings coincide"; the debrief adds "direct operation equivalence requires verification". |
| How dependencies are expressed | Not stated. Arrangement A has a single package. | Not stated. B: the operator "coordinates their relationships". C: the agent determines "which dependencies matter". D: the recipe "may prescribe or recommend activities, collaboration relationships". | No. "The dependency semantics remain partially elaborated." |
| What must be durable | Not stated. For the typo case: "Capture requester, actual actor, work, outcome and relevant decisions through ordinary execution." (debrief, section 7) | Not stated. | No, for either. "Required durability of coordination information" is one of the six concerns that vary. Work Package identity is to remain "meaningful across interruption, retry, reassignment and changes in execution environment" whatever the arrangement. "minimum durable information under applicable governance" is an outstanding question of the debrief. |
| Whether governance may forbid the arrangement | Implied yes. "A typo correction may permit direct invocation" (debrief, section 3), so other work may not. | Not stated for coordination of several packages as such. Mission Types may be "available, recommended or required" (commission, section 5). | Yes, in general: governance may influence "Which coordination arrangements are appropriate or permitted." (commission, section 5). Not said per arrangement. |

What the table shows, **Proposed here**:

- Most cells read *not stated*. The proposition is so far asserted at a
  level where little could contradict it. That is the risk: it may be true
  only in a sense that constrains nothing.
- Four properties are defined relative to coordination: allocation,
  acceptance, the source of progression and dependencies. Under direct
  invocation the requester, the allocator, the coordinator and, perhaps,
  the acceptor are one party, and there are no sibling packages. The
  meanings may still coincide. Nothing in the sources shows that they do.
- The last row cuts the other way. If governance may permit or forbid an
  arrangement for a given piece of work, then the arrangement is part of
  what makes that work legitimate, and is not wholly outside "the
  fundamental semantics of performing the work".
- Cases in which the proposition would be false, offered so that it can be
  tested and not as findings: a directly invoked package whose result needs
  no acceptance by anyone but the requester, where one allocated within
  elaborate coordination does; a package whose progression means something only by reference to a
  Mission Type's lifecycle; a dependency that can be expressed only between
  packages of one Mission.

The acceptance material does not fill the cells. It has one criterion of
the same shape as the proposition, "Coordination semantics remain consistent
across supported arrangements" (AC-15.3), said of execution arrangements,
and it names parties without placing them: UJ-04 has a "relevant decision
authority" beside the integrator, and UJ-06 asks that "Decision authority
is established independently of contribution production" (AC-06.4). So who
may accept is still *not stated*, with one bound: not the producer merely
by having produced.

The question for the Architect is whether the proposition is meant property
by property, and for which properties (UK-55). No assessment of existing
software is made here.

## Guarantees to establish in later capability assessment

The commission reserves the assessment of existing capabilities for a later
undertaking. This list names what such an assessment would need to
establish about any realisation. It assesses nothing, and it describes no
existing software. Where a journey states the same property as a candidate
criterion (UJ-02, UJ-03, UJ-09, UJ-15), the criterion is the source and
this list adds nothing to it.

- That a Work Package keeps one identity across interruption, retry,
  reassignment and a change of execution environment.
- That several attempts can serve one package, and that their history is
  kept without each retry appearing to coordination as a new package.
- That a package progresses with the same meanings, where those meanings
  coincide, whatever arrangement coordinates it, without having to know that
  arrangement ("direct operation equivalence requires verification").
- That the state of an arrangement's coordination and the progression of
  each Work Package are kept apart, as reported of Mission coordination, and
  with what guarantees.
- That transitions are communicated through events, as reported, and what
  that communication guarantees.
- That who was allocated the work, who answers for it, who took part and
  who actually performed each attempt can be told apart, and told apart from
  the profile loaded, in proportion to what applicable governance and later
  reliance require. No universal set of records follows.
- That completion, acceptance, incorporation and retirement permission can
  be distinguished after the fact.
- That an interruption can be told from an unsuccessful execution and from
  an abandonment.
- That useful partial results of an ended attempt can reach a later attempt.
- That dependent work can rely on the availability of a contribution, not
  only on the completion of the package that produced it, and learns when
  that availability ends.
- That specialist sessions can be separated in context without requiring
  separate repositories, branches, worktrees, lanes or destinations.
- That a coordinating actor's ability to start a specialist is bounded by
  what it has authority to delegate.

## Open questions

Each question is stated in full under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)
on the reconciliation page.

| Id | Question, in short |
|---|---|
| [UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property) | The shared properties of a Work Package, property by property (the table above). |
| [UK-64](./untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work) | Joint work, two-person controls and offered work; whether allocation is part of what a package is; allocation cardinalities. |
| [UK-57](./untangled-kitty-reconciliation.md#uk-57-who-answers-for-an-undertaking), [UK-60](./untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation) | How the organisational domain and coordination divide accountability and authority. |
| [UK-63](./untangled-kitty-reconciliation.md#uk-63-concurrent-attempts-and-who-holds-work-between-attempts) | Concurrent attempts, and who holds work between attempts. |
| [UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation) | Whether "Governed Operation" names the arrangement or the work (review 1). |
| [UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment) | Responsibility under whole-package delegation, and whether reassignment makes a new allocation (review 2 and 3). |
| [UK-08](./untangled-kitty-reconciliation.md#uk-08-result-outcome-contribution-and-acceptance) | Result, Contribution and Outcome (review 4). |
| [UK-30](./untangled-kitty-reconciliation.md#uk-30-where-execution-attempt-sits) | Where Execution Attempt sits, and how it relates to pending transition execution (review 5). |
| [UK-09](./untangled-kitty-reconciliation.md#uk-09-shared-progression-and-the-semantic-floor) | What progression is shared when lifecycles are configured per Mission Type, and what Done stands for (review 6). The lifecycle's source is also [UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe). |
| [UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work) | Who establishes interruption, unsuccessful execution, abandonment, completion and acceptance. Fulfilment is [UK-14](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) and [DA-10](./questions.md#da-10-who-assesses-fulfilment). |
| [UK-13](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | Dependency meaning and substitution, retained open as the debrief asks. |
| [UK-33](./untangled-kitty-reconciliation.md#uk-33-the-earlier-work-package-entry) | Whether the earlier Work package entry in the glossary is narrowed, replaced or kept beside the new one. |
| [UK-32](./untangled-kitty-reconciliation.md#uk-32-reliance-on-partial-results) | Whether a later attempt may rely on partial results, and who says so (review 8). |
| [UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion) | Recursion: what a Work Package delegates to (review 9). |
| [UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity) | The limit of the guardrail against records (review 10). Sufficiently resolved for the Undertaking; for the Work Package it is carried by UK-55 and UK-68. |
| [UK-66](./untangled-kitty-reconciliation.md#uk-66-refusal-and-work-silently-dropped) | Refusal: an actor declining or unable to take an allocation (see [Refusal](#refusal)). |

## Traceability

- [Reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md) of 11 December 2026, section 2: "Work Packages and attempts", "Proportionate traceability" and "Independent lifetimes and placement".
- [First commission](../../context/architect-direction-2026-12-11-untangled-kitty.md) of 11 December 2026: section 4 (definitions of Work Package, Task, Execution Attempt and Results), section 8 (shared Work Package semantics), section 9 (execution attempts and progression), section 10 (dispatcher and specialist execution) and section 13 (dependencies, contributions and execution arrangements). The page was first written from sections 1 to 13, before the full text arrived; section 14 (placement and lifetimes) is on [placement and lifetimes](./placement-and-lifetimes.md), and section 18 lists the outstanding questions that this page's open points fall under.
- [Design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md) of 11 December 2026: section 2 (working vocabulary), section 6 (Figures 6 and 7), section 7 (Figures 8 and 9, and the decomposition paragraph), section 8 (Figure 10), and section 13 (outstanding questions). The debrief says its diagrams "are reconstructed conceptual views, not exact screenshots or verified implementation diagrams".
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md) of 11 December 2026: desiderata D-10, D-12, D-21 to D-24 and D-27; candidate invariants I-01 to I-04 and I-07; journeys UJ-01, UJ-02, UJ-03, UJ-05, UJ-06, UJ-08, UJ-09 and UJ-15 for the criteria cited; the review aid. Standing: agreed design direction and candidate criteria. The page first cited the debrief's short forms of the invariants, because the full material was not held.
- [Coordination semantics](../coordination-semantics.md): the generic interpreter and recursive composition, compared and not changed.
- [Glossary](../../context/glossary.md): Work package, Progression, Fulfilment, Outcome and the exploratory Contribution.
- How the page changed: it first took "allocated to a responsible actor" into the definition of a Work Package and set direct invocation against Mission coordination as two cases. The second pass of 11 December rewrote it to the reconciliation commission. The first-pass reading is kept in the [discrepancy register](./untangled-kitty-reconciliation.md#work-execution-and-results).
- [Organisational domain](./organisational-domain.md): the collaboration guarantees on authority.
- Research evidence, not intended architecture: the [Independent Lives synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md), sections 1, 4, 8 and 9.
