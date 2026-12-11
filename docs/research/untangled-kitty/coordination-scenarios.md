---
title: Coordination scenarios and behavioural view
description: Nine scenarios that test Undertaking, coordination arrangements, Work Packages, attempts and referral, with six sequence diagrams and outcomes that do not go well.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, untangled-kitty, domain-architecture, scenarios, behavioural-view, validation]
audience:
  - profile: architect
    guidance_text: The nine titles are yours. Every situation, diagram and table cell is an illustration proposed here. The arrangements are read as recognisable points, not a binary classification.
  - profile: innocent-bystander
    guidance_text: Eight of the nine stories have no software in them. Start with the museum catalogue and the fire-safety inspection.
  - profile: software-engineer
    guidance_text: The diagrams show roles and concerns talking, not services. A message is a description of what passes, not an event name or an interface.
  - profile: kitty-maintainer
    guidance_text: Nothing here describes or assesses existing code, and no scenario is a feature request or an acceptance scenario.
related:
  - research
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/placement-and-lifetimes
  - research/untangled-kitty/capability-and-collaboration-views
  - research/untangled-kitty/untangled-kitty-critical-review
  - research/untangled-kitty/untangled-kitty-reconciliation
  - architecture/domain/scenarios
  - research/cartography/charter-scenarios
  - context/methodology-in-practice
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The commission; section 15 lists the nine scenarios and section 16 asks for the behavioural view.
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: The reconciliation commission, section 2, by which the scenarios are read.
  - ref: context/design-debrief-2026-12-11-untangled-kitty
    note: The design debrief; sections 4, 5, 7, 9 and 12.
  - ref: context/untangled-kitty-acceptance-material-2026-12-11
    note: The acceptance material; the journeys UJ-01 to UJ-17 and their criteria, to which the scenarios are related at the end of the page.
---

# Coordination scenarios and behavioural view

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> the [representative scenarios](../../architecture/domain/scenarios.md). Only
> this note, the frontmatter and link targets have changed, and the pages it
> links to have been rewritten since.

Nine situations, each told far enough to see whether the concepts of
11 December 2026 hold when something does not go to plan, and six sequence
diagrams of who says what to whom.

*View: domain decomposition.*

Standing. The list of nine scenarios and the request for diagrams are
**Architect's direction (2026-12-11)**
([commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#15-design-desiderata-invariants-and-scenarios),
sections 15 and 16). Every situation, every sequence of events, every diagram
and every table cell on this page is an illustration, **proposed here**,
unless it is in quotation marks. The marks are defined in the
[legend on the reconciliation page](./untangled-kitty-reconciliation.md#marks).

The stories are read by the Architect's direction of 11 December 2026
([reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#2-established-architectural-direction),
section 2). Mission and Governed Operation are names for recognisable
arrangements, "not an exhaustive or necessarily mutually exclusive
partition", and the characteristics of coordination vary independently. The
letters A to D mark which illustrative arrangement a story is closest to.
They do not sort the stories into two kinds, and no story turns on whether
its arrangement is called a Mission.

> [!NOTE]
> **What these are, and are not.** The commission: "Treat the desiderata and
> scenarios as architectural reasoning and validation aids, not a mandatory
> inventory of implementation features." The scenarios are not features, not
> acceptance scenarios (none is added to the
> [register](../../architecture/acceptance-scenarios.md)) and not prescribed procedures.
> They are also not the journeys UJ-01 to UJ-17 of the acceptance material,
> which have their own criteria;
> [how the two sets relate](#relation-to-the-journeys-uj-01-to-uj-17) is set
> out near the end. In
> the diagrams a participant is a role or a concern, not a service, a
> component or a record: "Do not infer a service from a box in a diagram"
> (debrief, section 13). A message is a description of what passes between
> them, not an event name, a command or an interface. Nothing drawn is a
> state machine, a transition catalogue or an event catalogue. A step that
> appears in a diagram is not thereby required.

## How to read a scenario

Each has the same six parts.

- **Situation.** Short and concrete. Eight are set outside software
  development, and none depends on Git or on any version-control system.
- **Concepts exercised.** Which concepts of the
  [operational context](../../architecture/domain/undertakings-and-coordination.md)
  the story uses.
- **What happens.**
- **What it tests.** The distinction put under load, and where it is stated.
- **When it does not go well.** An unsuccessful, interrupted or uncertain
  outcome, and what stays intelligible when it happens. The commission asks
  for these: "Include representative unsuccessful, interrupted and uncertain
  outcomes."
- **Left open.** What the story needed and the sources do not say, by `UK`
  identifier. The questions themselves are on the
  [reconciliation page](./untangled-kitty-reconciliation.md#questions-for-the-architect).

The identifiers N1 to N9 are those of the reconciliation page's
[table of new candidate scenarios](./untangled-kitty-reconciliation.md#new-candidate-scenarios),
whose challenges this page takes up. The commission's order and the
debrief's are the same.

[Methodology in practice](../../context/methodology-in-practice.md#six-scenarios)
has six scenarios that illustrate the methodology: what is proportionate,
what governance plausibly applies, what is recorded. The scenarios here ask
a different question, whether the concepts stay distinct, and point to that
page where the story is the same.

| | Scenario (commission, section 15) | Setting | Diagram | Same story on methodology in practice |
|---|---|---|---|---|
| N1 | "Direct editorial correction without Mission scaffolding." | A museum catalogue | Direct invocation (A) | [1](../../context/methodology-in-practice.md#1-direct-editorial-correction) |
| N2 | "Structured writing using a reusable coordination recipe." | A policy briefing paper | Recipe-driven coordination (D) | |
| N3 | "Human-led orchestration of the same Work Packages." | The same paper | Human-led coordination (B) | [2](../../context/methodology-in-practice.md#2-collaborative-writing) |
| N4 | "Autonomous dispatcher coordination without a predefined recipe." | A billing defect (software) | Autonomous coordination (C) | [3](../../context/methodology-in-practice.md#3-autonomous-architectural-investigation), a different story under the same arrangement |
| N5 | "Progressive elaboration of a small undertaking." | A public lecture | | |
| N6 | "Interrupted execution followed by reassignment." | A fire-safety inspection | Interrupted execution | |
| N7 | "Contextual governance affecting both direct invocation and Mission coordination." | A hospital patient leaflet | | [5](../../context/methodology-in-practice.md#5-regulated-release), a related case |
| N8 | "Research findings requiring an authorised change of direction." | A charity's research report | Decision referral | |
| N9 | "Repeated useful practice formalised into a reusable Mission Type." | The lecture series again | | [6](../../context/methodology-in-practice.md#6-repeated-collaboration-formalised-into-a-recipe) |

## N1. Direct editorial correction without Mission scaffolding

**Situation.** A museum is about to print an exhibition catalogue. The
curator has marked six misprints on the proofs and asks a copy-editor to
correct them.

**Concepts exercised.** Undertaking, direct invocation (Governed Operation),
one Work Package, one Execution Attempt, Result, applicable governance.

**What happens.** The curator hands over the proofs, the six marks and the
expectation that nothing else changes. The editor corrects five. The sixth,
an odd spelling, sits inside a quotation from an eighteenth-century letter.
The editor leaves it, says why, and returns the proofs. The curator checks
the letter, decides the spelling stays, and sends the proofs to print.

```mermaid
sequenceDiagram
    participant Op as Operator
    participant Ch as Charter
    participant Sp as Specialist actor
    participant Ev as Events
    Op->>Ch: what applies to a correction of these proofs
    Ch-->>Op: house style advised, change only what was asked
    Note over Op,Sp: How a directly invoked actor comes to know what binds is open, UK-26
    Op->>Sp: six marked corrections, the proofs, the expectations
    Sp->>Ev: work taken on
    Sp->>Sp: corrects five
    Sp-->>Op: five corrected, the sixth left, with the reason
    Sp->>Ev: what was done and what was left
    Op->>Op: decides the sixth is a quotation and stays
    Op->>Ev: result accepted, with the decision on the sixth
    Note over Sp,Ev: What is kept, and for how long, is not assumed, UK-20
```

*Direct invocation (A), illustrative. It does not prescribe that Charter is
consulted as a separate step, that the operator is the one who consults it,
that anything is written anywhere other than the proofs and the editor's
note, or that acceptance is a distinct act: here it is the curator sending
the proofs to print.*

**What it tests.** That work this small needs no "heavyweight specification,
planning or Mission scaffolding"
([arrangement A](../../architecture/domain/undertakings-and-coordination.md#coordination-arrangements)),
and that it is still governed
([direct invocation is governed too](../../architecture/domain/contextual-governance.md#establishing-what-applies))
and still accountable through what ordinary execution leaves
([the typo example](../../architecture/domain/decisions-and-operational-history.md)).

**When it does not go well.** *Uncertain.* The Work Package was six
corrections and the result is five. Whether that is completion with a stated
limitation or an unsuccessful attempt cannot be read from the sources. What
stays intelligible: who asked, who did the work, what was changed, what was
left and why, and that the decision on the sixth was the curator's and not
the editor's. A second outcome: had the editor changed the quotation,
nothing in the arrangement would have stopped it. The safeguard was the
expectation and the editor's judgement, not a mechanism.

**Left open.**
[UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor)
(how the editor comes to know what binds);
[UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work)
(who establishes completion);
[UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking) and
[UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning)
(whether the curator's request establishes an Undertaking at all, and by
what act).

## N2. Structured writing using a reusable coordination recipe

**Situation.** A policy institute is commissioned to write a briefing paper
on rural bus services. The institute has a Structured Writing Mission Type,
which its ways of working recommend for papers of this kind. The
commissioning editor gives the paper to a coordinating actor with delegated
authority to organise the work.

**Concepts exercised.** Undertaking, Mission, Mission Type, seven Work
Packages, Execution Attempts, dependencies on findings, applicable
governance, coordinating actor.

**What happens.** The coordinating actor selects the recipe and adapts it:
the paper will be issued as plain text, so layout is folded into the
editorial pass. That leaves the packages of the debrief's Figure 4: research
to corroborate, research for counterpoints, research for alternatives,
synthesis and drafting, an editorial pass, and a consistency review. The
recipe says why there are three research strands (a paper that has not
looked for counterpoints is weaker) and leaves it to the coordinator what to
do if a strand finds nothing.

```mermaid
sequenceDiagram
    participant Op as Requester
    participant Co as Coordinating actor
    participant Ch as Charter
    participant Sp as Specialist actors
    participant Ev as Events
    Op->>Co: objective, the commission, delegated authority
    Co->>Ch: which approaches apply to a briefing paper
    Ch-->>Co: Structured Writing recipe recommended, evidence standard binding
    Co->>Co: selects the recipe, adapts it, layout folded into editing
    Co->>Sp: three research packages allocated
    Sp-->>Co: two sets of findings, counterpoints search found nothing usable
    Co->>Ev: counterpoints attempt unsuccessful, package still open
    Co->>Sp: counterpoints package, a second attempt by another researcher
    Sp-->>Co: still nothing usable
    Co->>Co: uses the discretion the recipe leaves, proceeds and states the gap
    Co->>Sp: synthesis and drafting, editorial pass, consistency review
    Sp-->>Co: draft, editorial report, review findings
    Co-->>Op: the paper, with the limitation stated
    Note over Op,Co: Whether the paper is accepted is the requester's judgement, not the coordinator's report
```

*Recipe-driven coordination (D), illustrative. It does not prescribe that a
recipe fixes the packages, their number or their order, that the
coordinating actor is an agent and not a person, that the three later
packages are allocated in one message, or that a recipe is selected by
asking Charter in a single exchange.*

**What it tests.** That a recipe "informs the organisation of work" and
"may also deliberately permit contextual discretion"
([Mission Types as reusable coordination knowledge](../../architecture/domain/undertakings-and-coordination.md#mission-types)),
and that the recipe is recommended here and not required: the binding thing
is the evidence standard, which would apply with or without it.

**When it does not go well.** *Unsuccessful.* The counterpoints research
returns nothing usable, twice. Two attempts served one Work Package and
neither succeeded. The coordinator does not record the package as done. It
uses the discretion the recipe leaves, proceeds with two strands and has the
paper say that no counter-evidence was found and how hard it was looked for.
What stays intelligible: the package was attempted twice, by whom, and with
what result; the decision to proceed was the coordinator's, within its
delegation; the paper carries the limitation. What does not: whether a
Work Package that was never completed and never abandoned has any ending at
all.

**Left open.**
[UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe)
(how a recipe's advisory parts are told from its enforceable parts);
[UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work);
[UK-13](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)
(synthesis depended on findings, and proceeded without one set).

## N3. Human-led orchestration of the same Work Packages

**Situation.** The same paper, told again with one thing changed: the
institute has no recipe. The commissioning editor coordinates the work
personally, "without first defining a reusable Mission Type".

**Concepts exercised.** The same Undertaking and the same Work Packages as
N2, under arrangement B. The coordinating actor is the operator.

**What is the same and what differs.** The commission's title says "the same
Work Packages". Read here, as a **Candidate**, that means the same intended
work: N3 is N2 with the arrangement changed and the work held still.

| | N2, recipe-driven (D) | N3, human-led (B) |
|---|---|---|
| The Undertaking and its Objective | The same | The same |
| Each Work Package: the intended work, its expectations, what would count as its result | The same six | The same six |
| The responsible actor for each package | The same researchers, writer, editor and reviewer | The same |
| What applies to each package | The evidence standard, binding | The same |
| What performing a package means: an attempt, a report, a result | The same | The same |
| Who holds the relationships between packages | A coordinating actor with delegated authority | The commissioning editor |
| Where the approach comes from | The recipe, adapted | The editor's own judgement, package by package |
| How much is worked out beforehand | The shape is known from the recipe before the first allocation | The next request is decided when the last report arrives |
| Where coordination information lives | With the coordinating actor, as far as the recipe or governance asks | In the editor's head and correspondence, unless the editor chooses otherwise |
| Who decided to proceed without counterpoints | The coordinator, using discretion the recipe leaves | The editor, on their own authority |

The upper five rows are what the proposition of
[shared Work Package semantics](../../architecture/domain/work-packages-and-execution.md)
claims. The lower five are four of the
[characteristics that vary independently](../../architecture/domain/undertakings-and-coordination.md#characteristics-that-vary-independently)
(coordinating actors, coordination knowledge, planning depth, durability),
and one consequence of them. Whether "the same" holds property by property is
**Open**
([UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property)):
the table asserts the upper rows and cannot demonstrate them.

A stronger reading of "the same" is one paper that changes hands half-way:
the coordinating actor of N2 becomes unavailable and the editor carries on by
hand with the very packages already allocated. The approved separation of
undertaking identity from arrangement permits it; no source describes it
([UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements)).

**What happens.**

```mermaid
sequenceDiagram
    participant Op as Operator
    participant Ch as Charter
    participant Re as Researchers
    participant Wr as Writer and editor
    participant Ev as Events
    Op->>Ch: what applies to this paper
    Ch-->>Op: evidence standard binding, no recipe on offer
    Op->>Re: three research requests, one package each
    Re-->>Op: findings from two, as each is ready
    Op->>Wr: synthesis and drafting, with the findings so far
    Note over Op: Operator absent for a week. What is outstanding is known only to the operator
    Re-->>Op: third set of findings, unread
    Wr-->>Op: draft, built on two strands, waiting
    Op->>Wr: on return, third findings passed on, redraft and editorial pass
    Wr-->>Op: revised draft and editorial report
    Op->>Re: consistency review of the draft
    Re-->>Op: review findings
    Op->>Ev: what was asked of whom and what came back
    Note over Op,Ev: Kept only if the operator chooses. No floor is stated, UK-20
```

*Human-led coordination (B), illustrative. It does not prescribe that the
operator records anything, that requests are made one package at a time, or
that a human-led arrangement has no recipe: an operator may follow a recipe
by hand, which is D with a human coordinating actor.*

**What it tests.** That coordinating actors, coordination knowledge and
planning depth vary independently while the work beneath them does not
change
([what the arrangements share](../../architecture/domain/undertakings-and-coordination.md#coordination-arrangements)).

**When it does not go well.** *Interrupted, at the level of coordination.*
The editor is away for a week. No Work Package is interrupted: every
researcher and the writer finish what they were asked. What stops is the
coordination. The third set of findings arrives and nobody passes it on, and
the writer cannot tell whether to wait. What stays intelligible: each package
and its result, to its own actor. What does not: the relationships between
them, which were never anywhere but with the editor. The scenario shows why
"Required durability of coordination information" is a concern of its own,
and that an interruption can befall the coordinating actor as well as an
attempt.

**Left open.**
[UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property);
[UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements);
[UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)
(minimum durable information). The debrief calls B a "Human-led Mission"
and the first commission "Human-led coordination". Under the direction of
11 December nothing in the story depends on which name is used.

## N4. Autonomous dispatcher coordination without a predefined recipe

**Situation.** The one software story. Customers of a utility report that
some invoices are a penny out. Nobody knows why. The operations lead gives a
coordinating agent the objective (establish the cause and what would put it
right), the applicable governance and a delegation: it may read, run and
commission specialists, and it may not change live data or anything a
customer sees.

**Concepts exercised.** Undertaking, coordinating actor (dispatcher),
delegated authority, Work Packages decided as knowledge emerges, specialist
actors, organisational authority, referral.

**What happens.** The dispatcher allocates one package, reproduce the fault.
The report decides the next: trace the cause. The second specialist reports
a rounding rule applied per line and not per invoice. The two reports
disagree on which invoices are affected. The dispatcher allocates a third
package to check, and learns that the first specialist reproduced the fault
against last month's tariff table and did not say so.

```mermaid
sequenceDiagram
    participant Op as Requester
    participant Co as Coordinating actor
    participant Ch as Charter
    participant Org as Organisational authority
    participant Sp as Specialist actors
    participant Ev as Events
    Op->>Co: objective, applicable governance, delegated authority
    Co->>Ch: what applies to diagnosing a billing fault
    Ch-->>Co: live data read-only, customer-facing change needs product authority
    Co->>Sp: first package, reproduce the fault
    Sp-->>Co: reproduced, report silent on which tariff table
    Co->>Sp: second package, decided from the first report, trace the cause
    Sp-->>Co: cause found in a rounding rule
    Co->>Co: the two reports disagree on which invoices
    Co->>Sp: third package, check both reports
    Sp-->>Co: first report rested on an old tariff table
    Co->>Org: who may decide a change to how invoices round
    Org-->>Co: the product owner, outside this delegation
    Co-->>Op: diagnosis, its limits, and a decision that is not the coordinator's
    Co->>Ev: allocations, reports, the disagreement, the referral
```

*Autonomous coordination (C), illustrative. It does not prescribe that
specialists are separate sessions in separate environments, that packages
run one after another, that the dispatcher reports to Events only once, or
that the question of who may decide is put to the organisational domain by
the dispatcher and not by the requester.*

**What it tests.** Three things. "The complete execution graph need not be
known before execution commences." A specialist's report is evidence and not
a judgement
([dispatcher and specialists](../../architecture/domain/work-packages-and-execution.md#delegation-to-specialists)).
"The technical ability to spawn a specialist does not establish authority to
delegate arbitrary work or commission additional objectives."
The dispatcher could have commissioned a fourth specialist to change the
rounding rule. It may not.

**When it does not go well.** *Unsuccessful in part, then uncertain.* A
misleading report was built on for one step. It was caught because two
reports disagreed, not because anything guaranteed it would be. The
undertaking then stops short of its objective: the cause is established and
the remedy is not the dispatcher's to choose. What stays intelligible: what
each specialist was asked and what each reported, which report was found
wanting and how, where the dispatcher's authority stopped, and to whom the
remaining decision belongs. Whether the objective is fulfilled is not for
the dispatcher to say.

**Left open.**
[UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment)
(whether each specialist holds a Work Package of its own or performs an
attempt on the dispatcher's);
[UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion);
[UK-14](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)
(who determines fulfilment).

## N5. Progressive elaboration of a small undertaking

**Situation.** A university department decides to hold a public lecture.
The administrator asks the facilities office to book a hall for the evening:
one request, one actor, one bounded piece of work.

**Concepts exercised.** Undertaking, direct invocation, then added
coordination; Work Package identity; retrospective information.

**What happens.** The hall is booked by an exchange of two emails. A week
later the speaker asks about travel, the accessibility officer asks about
step-free access, and the press office asks who is doing publicity. The
administrator now holds four pieces of work and the relationships between
them: publicity cannot go out until the accessibility arrangements are
known. A month later a colleague takes over the coordination and writes the
four pieces down on one page.

| | Under the first request | After coordination was added |
|---|---|---|
| The Undertaking | The department's commitment to hold the lecture | The same one |
| The hall booking | One Work Package, done | The same Work Package, still done, with the same result. It is not redone, re-requested or re-described |
| Coordination | None beyond the request | Four packages and one ordering between two of them |
| What exists about the booking | Two emails | The same two emails, and one line on the colleague's page pointing to them |

**What it tests.** That an undertaking "may acquire additional coordination
as its needs become apparent" without "restarting the undertaking,
duplicating records or changing the identity of already established work"
([progressive elaboration](../../architecture/domain/undertakings-and-coordination.md#progressive-formalisation)).

**When it does not go well.** *Uncertain.* The caterer's invoice arrives
and the finance office asks who authorised the larger hall. The answer is in
the two emails, which name the administrator and say nothing of why the
larger hall was chosen. Under the first arrangement that was a proportionate
trace. Under the later one it is thinner than the rest. The commission does
not ask that earlier work be brought up to a later standard, and "duplicating
records" is what it says to avoid. What stays intelligible: who asked, who
booked, when. What does not: the reason. This is the case the reconciliation
page calls
[traceability that was too thin](./untangled-kitty-reconciliation.md#what-the-set-lacks),
and nothing in the sources says whose judgement it was to keep so little.
Nobody can name the moment the lecture stopped being a direct invocation.
That is not a failure: the arrangements are not a partition, and nothing in
the story needs the moment named.

**Left open.**
[UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements)
(whether coordination can also be shed, or several arrangements serve one
Undertaking at once);
[UK-35](./untangled-kitty-reconciliation.md#uk-35-who-judges-proportion)
(who judges proportion, and who may add coordination);
[UK-24](./untangled-kitty-reconciliation.md#uk-24-the-undertaking-as-a-scope-of-governance)
(whether expectations stated under one arrangement carry to the next);
[UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning)
(whether the Undertaking began with the department's decision or with the
first request).

## N6. Interrupted execution followed by reassignment

**Situation.** A facilities manager asks an inspector to carry out the
annual fire-safety inspection of a five-storey office building. That is one
Work Package: its result is one inspection of one building.

**Concepts exercised.** Work Package, two Execution Attempts, allocation and
reassignment, partial results, interruption as distinct from unsuccessful
execution.

**What happens.** The first inspector finishes two floors and is called
away to an emergency elsewhere. The notes for the first floor are complete.
The notes for the second are a half-filled checklist. The manager gives the
same inspection to a second inspector, with the notes and the reason for the
handover.

```mermaid
sequenceDiagram
    participant Op as Operator
    participant A as First inspector
    participant B as Second inspector
    participant Ev as Events
    Op->>A: inspect the building, five floors, one Work Package
    A->>Ev: attempt begun
    A-->>Op: called away, floor one complete, floor two partly noted
    Note over A: Attempt A interrupted. The Work Package is not finished and not abandoned
    Op->>Ev: attempt interrupted, the reason, what exists
    Op->>B: the same Work Package, the notes, the reason for the handover
    Note over Op,B: Whether this is a new allocation of the same package is open, UK-29
    B->>Ev: second attempt begun
    B->>B: judges floor one usable, floor two not, inspects floor two again
    Note over B: Who may say a partial result can be relied on is open, UK-32
    B-->>Op: five floors inspected, floor one on the first inspector's notes
    B->>Ev: what was done and what was relied on
    Op->>Ev: completion reported, acceptance a separate judgement
```

*Interrupted execution followed by reassignment, illustrative. It does not
prescribe that an interruption is announced by the interrupted actor, that
partial results always pass through the operator, that the second attempt is
by a different actor (the first inspector could have returned), or that
*attempt begun* and *attempt interrupted* are events of any catalogue.*

**What it tests.** "An interrupted execution attempt does not
inherently terminate the intended work." Also that the Work Package "remains
meaningful across interruption, retry, reassignment", and that the history of
both attempts is kept "without requiring higher-level coordination to treat
every retry as a new Work Package"
([execution attempts](../../architecture/domain/work-packages-and-execution.md#execution-attempt);
[six endings](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows)).

**When it does not go well.** *Interrupted, with a partial result that
cannot be transferred.* Floor two has to be inspected again, because a
half-filled checklist does not say what was not looked at. A further
uncertainty remains after completion: the report is signed by the second
inspector and rests, for one floor, on what the first one saw. What stays
intelligible: there was one inspection, two attempts, who made each, why the
first stopped, and which part of the result came from which. Without the
distinction, the record would show either two inspections or one inspector.

**Left open.**
[UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment)
(who is the responsible actor between the two attempts, and who may
reassign);
[UK-32](./untangled-kitty-reconciliation.md#uk-32-reliance-on-partial-results);
[UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work)
(who establishes that an attempt was interrupted and not unsuccessful).

## N7. Contextual governance affecting both direct invocation and Mission coordination

**Situation.** A hospital publishes leaflets for patients. Its rules say
two things. Any text that states a dose is checked by a pharmacist before it
is issued: binding, whatever the size of the change. A new leaflet follows
the hospital's leaflet recipe, which includes a plain-language review:
required for new leaflets, not for corrections.

**Concepts exercised.** Applicable governance at organisational and role
scope, direct invocation, Mission, Mission Type required by governance,
decision authority, refusal.

**What happens.** Two pieces of work in the same month.

| | A correction (direct invocation) | A new leaflet (Mission, recipe required) |
|---|---|---|
| The request | A ward sister asks an editor to fix a misprinted dose in an existing leaflet | The communications lead commissions a new leaflet on the same medicine |
| What governance says about the arrangement | Direct invocation is permitted for a correction | The leaflet recipe is required |
| What governance says about the work | The pharmacist's check binds | The same check binds, on the same grounds |
| What the organisation says | Which pharmacist may sign for this ward | The same |
| How the check is arranged | Nobody arranges it unless the ward sister or the editor does | The recipe has a place for it and the coordinator allocates it |

The rule about doses has the work as its subject, so it applies under both
arrangements. The rule about the recipe has the coordination knowledge to
be used as its subject: it applies to new leaflets, whoever coordinates
them and however they are named. The commission: governance may influence "Which
coordination arrangements are appropriate or permitted." and "Which Mission
Types are available, recommended or required."

**What it tests.** That governance is "not restricted to the guidance
supplied to individual actors", that it bears on directly invoked work as it
does on Mission-allocated work
([direct invocation is governed too](../../architecture/domain/contextual-governance.md#establishing-what-applies)),
and that Charter, the organisational domain and coordination each answer a
different question
([three responsibilities](../../architecture/domain/contextual-governance.md#three-responsibilities)).

**When it does not go well.** Two outcomes.

- *Refusal.* The ward sister's request says nothing of a pharmacist. The
  editor knows the rule and declines to issue the corrected leaflet until a
  check is arranged. The correction waits. What stays intelligible: the
  request, the reason for declining, and that the editor's being able to
  issue the leaflet was never authority to do so. What the sources do not
  say: whether declining leaves the Work Package as it was, and who must now
  act ([refusal](../../architecture/domain/work-packages-and-execution.md#endings-and-what-follows)).
- *Uncertain.* A different editor does not know the rule, makes the
  correction and issues it. The corrected dose is right. Nothing in the
  direct invocation carried the constraint to the actor. Nobody can say
  afterwards whether the requester, the editor or whoever maintains the
  editor's guidance answers for the omission. The lightest arrangement had
  the least room to carry governance.

A third case is not told because the sources give it no ending: the
communications lead would rather have the new leaflet written by one direct
request, and governance requires the recipe.

**Left open.**
[UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor);
[UK-27](./untangled-kitty-reconciliation.md#uk-27-an-arrangement-that-governance-does-not-permit)
(the third case);
[UK-66](./untangled-kitty-reconciliation.md#uk-66-refusal-and-work-silently-dropped)
(refusal);
[UK-23](./untangled-kitty-reconciliation.md#uk-23-composition-and-relaxation-between-scopes)
(how the hospital's rule and a ward's own practice compose).

## N8. Research findings requiring an authorised change of direction

**Situation.** A charity commissions a report to show that its mentoring
programme reduces school exclusions. The director who commissioned it holds
authority over what the report is to establish. A coordinating actor
organises the work. A researcher analyses three years of records.

**Concepts exercised.** Finding, assessment, authority to adapt the work,
authority to alter the objective, referral, decision, adaptation; Charter
and organisational authority; Undertaking identity.

**What happens.** The researcher finds no difference in exclusions between
mentored pupils and others. That is a research conclusion, and establishing
it is within the researcher's allocation. The coordinating actor assesses
what it means: two planned chapters no longer hold. It may reorder and
reallocate packages. It may not decide that the report will now argue
something else.

```mermaid
sequenceDiagram
    participant Op as Requester
    participant Co as Coordinating actor
    participant Ch as Charter
    participant Org as Organisational authority
    participant Sp as Specialist actor
    participant Ev as Events
    Sp-->>Co: finding, the records do not support the hypothesis
    Co->>Co: assessment, two chapters no longer hold
    Co->>Ch: what kind of authority a change of objective needs
    Ch-->>Co: authority over the objective, named as a kind
    Co->>Org: who holds it, and does this delegation cover it
    Org-->>Co: the commissioning director, not delegated
    Co->>Op: referral, with the finding and the assessment
    Co->>Ev: finding established, referral made, nothing decided
    Note over Op,Co: Ten days without an answer. A referral is not approval
    Note over Co,Sp: What may continue meanwhile is open, UK-36
    Op-->>Co: decision, the report will examine why no effect was found
    Co->>Ev: the decision, who made it, on what evidence, its scope
    Co->>Sp: adaptation, chapters reallocated within the decision
    Note over Op,Ev: Amend this Undertaking or establish another, for authorised actors, UK-53
```

*Decision referral, illustrative. It follows the seven distinctions of the
commission's section 12 in order. It does not prescribe that Charter and the
organisational domain are asked on every referral, that the coordinating
actor is the one who refers (the researcher could), that a referral has a
form, or that a decision arrives as a single message.*

**What it tests.** "A finding does not automatically authorise a change of
objective. A referral is not approval." And: "An actor may possess authority
to establish a research conclusion without possessing authority to redefine
the undertaking."
([decisions](../../architecture/domain/decisions-and-operational-history.md#decisions-and-referrals)).

**When it does not go well.** *Uncertain, then decided otherwise than
hoped.* For ten days the director does not answer. The finding stands
throughout: it does not wait on the decision. The writer has a half-drafted
chapter arguing the original case and no one entitled to say stop. Two
further endings are as likely as the one drawn. The director may decide to
end the pursuit: the Undertaking then ends without fulfilment, and the
finding is still a result. Or the director may never answer. What stays
intelligible in each: what was found and by whom, that it was referred and
when, that nothing was decided by the referral, and, once there is a
decision, whose it was and what it covered.

**Left open.**
[UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral);
[UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking),
since sufficiently resolved (the charity committed to showing an effect, and
the report now explains its absence: the Objective may evolve through
legitimate operations, and authorised actors determine whether this amends
the Undertaking or establishes another);
[UK-34](./untangled-kitty-reconciliation.md#uk-34-what-makes-a-decision-operationally-significant);
[UK-28](./untangled-kitty-reconciliation.md#uk-28-authority-and-authorisation).

## N9. Repeated useful practice formalised into a reusable Mission Type

**Situation.** The department of N5 has now held three public lectures. The
colleague who took over the first has coordinated all three in much the same
way, and writes the arrangement down as a Public Lecture Mission Type.

**Concepts exercised.** The learning loop, Mission Type, recipe content,
applicable governance over recipes, a new Undertaking to codify.

**What happens.** The colleague does not copy the page from the first
lecture. The recipe says which pieces of work relate (hall, access, speaker,
publicity), the one ordering that mattered (publicity waits for access) and
why, when it fits (one speaker, one evening, a hall the university owns),
and what is left to whoever coordinates (everything about catering). The
head of department makes it available to other departments as a
recommendation. Writing it down was itself a small piece of work, with its
own objective, and changed nothing about the three lectures already held.

**What it tests.** The
[learning loop](../../architecture/domain/undertakings-and-coordination.md#mission-types), and
the sentence "A reusable recipe should capture useful collaboration logic,
conditions, rationale and discretion rather than blindly reproducing one
historical execution trace."
([what a recipe should and should not capture](../../architecture/domain/undertakings-and-coordination.md#mission-types)).

**When it does not go well.** Three outcomes, each *unsuccessful* or
*uncertain* in a different way.

- *It does not transfer.* Another department uses the recipe for a three-day
  symposium with forty speakers. The one ordering it records is not the one
  that matters there. The recipe stated its conditions, so the failure is
  one of selection, and can be seen to be.
- *It becomes required by habit.* Two years on, a small reading-group talk
  is held up because nobody has done *the access package*. No one with
  authority made the recipe binding. "Repeated use alone does not establish
  effectiveness, general applicability or normative authority."
- *It was never the arrangement.* The three lectures went well because the
  same experienced person coordinated them. Reflection cannot tell this
  apart from the arrangement having helped, with three cases and no
  comparison. The honest outcome may be no recipe.

What stays intelligible in each: that the recipe is a recommendation and who
made it one, what conditions it claimed for itself, and that the three
lectures remain what they were.

**Left open.**
[UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe);
[UK-35](./untangled-kitty-reconciliation.md#uk-35-who-judges-proportion);
[UK-48](./untangled-kitty-reconciliation.md#uk-48-the-arrangement-wayfinder-keeps-reusing)
(the same question asked of Wayfinder's own practice).

## The four arrangements compared

**Illustrative.** The rows are the characteristics that the reconciliation
commission says vary independently
([section 2](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#independently-varying-characteristics)),
grouped where the stories do not separate them. They refine the six concerns
of the first commission's
[section 6](../../context/architect-direction-2026-12-11-untangled-kitty.md#6-alternative-coordination-arrangements).
Each cell is filled from one scenario above and describes that story, not
the arrangement in general. The arrangements are "illustrative combinations
of independently varying concerns, not necessarily four distinct execution
engines or mandatory product modes", so another story under the same letter
could fill a column differently. The table is not a rule for choosing an
arrangement.

| Concern | A: N1, the catalogue | B: N3, the paper by hand | C: N4, the billing fault | D: N2, the paper by recipe |
|---|---|---|---|---|
| Decomposition | One Work Package, invoked directly | Several packages | Several packages, decided as reports arrive | Several packages, shaped by a Mission Type |
| Coordinating actors | None beyond the operator who asked | The operator | A coordinating agent with delegated authority | A coordinating actor with delegated authority. It could as well be a person |
| Coordination knowledge | The request itself | The operator's judgement, package by package | The agent's judgement, as reports arrive | A reusable recipe, selected and adapted |
| Planning depth | None beyond the six marks | Shallow: the next request is decided when the last report arrives | Shallow at the start, by necessity: the graph is not known | Deeper: the shape is known before the first allocation, with discretion left |
| Orchestration and concurrency | None | Three research packages at once, then a sequence | A sequence that grows, with one check across two reports | Three packages at once, a retry, convergence on a draft, a review |
| Administrative formality | None: a request and a note | Light: correspondence | Light: a stated delegation and the reports | Moderate: the recipe, its adaptation and a recorded decision to proceed |
| Durability and traceability | Low: the proofs and the editor's note are enough | Not stated by anyone, and the story shows the cost: one absence | Higher: the requester has to be able to see what was allocated and reported, since they were not there | As far as the recipe or governance asks. In this story, the adaptation and the decision to proceed |

Three things the table shows that a list of arrangements does not:

- **B and D differ in two characteristics, not one.** Between N3 and N2
  both the coordinating actor and the coordination knowledge change. A human
  following the recipe by hand would change only the second.
- **C is not the most planned.** The autonomous arrangement has the least
  known beforehand and needs the most kept afterwards.
- **Durability does not follow size.** N3 has more packages than N4 and
  kept less. What must be kept is set by who needs to rely on it later, and
  in N7 by governance.
- **Isolation is not exercised.** No story needs separate places for its
  packages; the stories say nothing about that characteristic.

## What the scenarios show and do not show

**Proposed here.**

**What they show.** In every story the Work Package, the attempt and the
result could be told apart, and what went wrong could be said in those
words: an attempt that failed twice (N2), an attempt that was interrupted
(N6), a result short of the request (N1), a coordinator that was interrupted
while no work was (N3). In no story did adding or changing coordination
require the work to be described again (N3, N5).

**Where a story needed something the sources do not define.**

| Needed by | What was needed | Where it is asked |
|---|---|---|
| N7, and N6 implicitly | **Refusal.** What declining an allocation is, what becomes of the Work Package, who must act. The acceptance material's review aid asks that "Failure, interruption, refusal and recovery have meaningful semantics", and AC-08.5 lets an operation "refuse to continue without falsely claiming successful recovery". That is an operation refusing to go on, not an actor declining work; the second is still undefined. | UK-66 |
| N8 | **Identity of the Undertaking when the Objective changes.** The story could not say whether one Undertaking continued or one ended and another began. Since decided: either may be so, and authorised actors determine which. Who is authorised here is the remaining question. | UK-53 (sufficiently resolved), UK-57 |
| N2 and N3 | **What "the same Work Package" means across arrangements.** The comparison asserts it. Allocation, responsibility and acceptance are described relative to whoever coordinates, and they differ between the two tellings. | UK-55 |
| N1, N5 | **Whether small, directly invoked work is an Undertaking at all,** and what act commits it. The debrief's Figure 1 places direct invocation beneath an Undertaking; no source says that every request establishes one. | UK-58; UK-04 |
| N1, N2 | **An ending for work that is neither completed nor abandoned.** Five corrections of six, and a research package attempted twice without success, fit none of the six endings cleanly. | UK-31 |
| N4, N6 | **Who is responsible between attempts, and whether a specialist's bounded work is a Work Package or an attempt.** | UK-63; UK-29 |
| N3 | **What becomes of the account of coordination when the coordinator, not an attempt, is interrupted.** | UK-63 |
| N5 | **Whether earlier work is brought up to a later standard** once an undertaking has been elaborated. | UK-21, UK-24, UK-35 |
| Every story | **Who consults Charter and the organisational domain** in each arrangement, and **who tells Events**. | UK-62 |
| N3, N5 | **A floor for what is kept,** and whose judgement sets it. | UK-20, UK-35 |
| Every diagram | **What a message to Events establishes.** The diagrams draw what happened being told to Events. Whether that makes it durable, queryable or authoritative is not assumed: "Do not assume that event distribution guarantees durable history." | UK-10, UK-19 |

**What no scenario stresses.**

- **Task.** No story needed the level between Work Package and attempt.
- **Lanes, and execution arrangement as distinct from decomposition.** N2
  and N3 have three research packages at once and nothing turns on how they
  are grouped, and no story has people working together on one shared
  result (UJ-03, UJ-15).
- **The dependency meanings.** N2 touches a dependency on findings as
  distinct from package completion. Substitution, a condition and a decision
  as dependencies are not exercised (UK-13; UJ-09).
- **Placement roles and independent lifetimes.** No story has work that
  outlives the place it was done in, or results that become unavailable
  after their producer finished. Those are the concern of
  [placement and lifetimes](../../architecture/domain/placement-and-lifetimes.md) and of the
  journeys UJ-07, UJ-13, UJ-16 and UJ-17.
- **Acceptance, incorporation and retirement as three things.** Acceptance
  appears; the other two do not (UJ-04, UJ-07, UJ-08).
- **Concurrent work that interferes,** contradictory findings that are
  both valid (UJ-05), and a choice among several acceptable results
  (UJ-06).
- **Recursion.** No Work Package becomes an undertaking of its own (UK-06).
- **Delegation beyond authority that is not caught.** In N4 the dispatcher
  stops at the edge of its delegation. No story has one that does not.
- **Several scopes of governance pulling apart.** N7 has one rule from one
  scope for each subject (UK-23).
- **A setting with neither documents nor software as its product** is
  represented only by N5, N6 and N9. Five of the nine are about writing.

### Relation to the journeys UJ-01 to UJ-17

Standing: the journeys and their 85 criteria are **agreed design direction
and candidate criteria (acceptance material, 11 December 2026)**. They are
held in full, with their identifiers, in the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md#5-user-journeys),
which is their one home; no criterion is copied here. The source calls them
"design probes" and says: "They deliberately include software and
non-software collaboration. If our model works only for Git repositories, we
have probably modelled the wrong domain." The relation drawn below is
**proposed here**.

The nine scenarios do not replace the journeys and were not derived from
them. They were written from the commission's nine titles before the
journeys were held. A scenario *exercises* a journey when its story puts
that journey's intent under load. It *touches* one when a criterion or two
can be seen in it and the journey's own situation is absent.

| Journey, with its intent or title as the source gives it | Scenarios | What is reached and what is not |
|---|---|---|
| [UJ-01](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-01--a-simple-individual-undertaking): "Perform a small, well-understood task and communicate its outcome." | **N1 exercises it.** N5's first request touches it. | The editor uses the proofs as they are (AC-01.1), nothing is decomposed or delegated (AC-01.2), and the note on the sixth mark keeps the outcome intelligible to another (AC-01.3). The diagram's exchanges with Charter and Events are drawn as illustration and its caption says none is required, which is what AC-01.4 asks. The journey names the desiderata it exercises: D-01, D-03, D-05 and D-13. It is the only journey that does. |
| [UJ-02](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-02--parallel-independent-contributions): "Obtain several contributions without requiring contributors to work synchronously or interfere with one another." | **N2 and N3 exercise it in part.** | Three researchers work at once and none waits on another (AC-02.1, AC-02.4); each set of findings is known by who produced it (AC-02.3). N3's week without a coordinator is AC-02.2 failing: the writer cannot tell which inputs are still to come. Availability of a contribution apart from its incorporation (AC-02.5) is not put under load. |
| [UJ-03](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-03--collaborative-work-in-a-shared-environment): "Develop a shared result without unnecessarily isolating each participant." | **None.** | Every story gives each piece of work to one actor. The source calls this journey "an important counterexample to treating lanes as a universal abstraction". The scenarios neither support nor test that. |
| [UJ-04](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-04--incorporating-concurrent-contributions): "Incorporate independently produced contributions into a coherent result." | **None.** | N2's synthesis draws on findings, but no story has two contributions that must be made into one result, a conflict between them, or unrelated work at risk (AC-04.3, AC-04.4). The source's diagram is "One possible incorporation journey, not a mandatory acceptance sequence." |
| [UJ-05](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-05--contradictory-research-findings): "Retain and assess competing interpretations of a problem." | **None.** N4 shows the opposite case. | In N4 two reports disagree because one rested on an old tariff table: a deficient report, found out. AC-05.4 asks that "Unresolved disagreement remains distinguishable from failed execution"; N4 has only the second. No story ends with two findings that both stand (AC-05.1, AC-05.5). |
| [UJ-06](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-06--selecting-one-of-several-valid-alternatives): "Select an appropriate solution from several acceptable proposals." | **None.** | No story has a result that satisfies its assignment and is not chosen (AC-06.1, AC-06.5). |
| [UJ-07](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-07--continued-work-after-resource-retirement): "Retire an execution resource without disrupting continuing work." | **None.** | No story retires anything. |
| [UJ-08](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-08--interrupted-incorporation-and-concurrent-modification): "Recover from interrupted incorporation without losing independently produced work." | **None.** N6 touches two criteria. | N6 interrupts an attempt, not an incorporation, and nobody else is changing the same thing. Its half-filled checklist is AC-08.1 partly failing: what was done on floor two is not intelligible, so it is done again. The manager's choice to hand the work on is one of the courses AC-08.6 lists. |
| [UJ-09](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-09--dependency-failure-and-substitution): "Continue an undertaking when a required contribution or capability becomes unavailable." | **N2 touches it.** | The counterpoints findings never arrive; which dependency is unmet is clear (AC-09.1) and the other strands continue (AC-09.5). A second researcher is a second attempt at the same package, not a substitute for the dependency (AC-09.3), and the coordinator decides to proceed within its own discretion; nothing is referred (AC-09.4). |
| [UJ-10](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-10--asynchronous-decision-referral): "Obtain a decision without requiring unnecessary interruption of unrelated work." | **N8 exercises it.** N4 ends in one; N1 has a small one. | The decision needed, its scope and who may take it are established (AC-10.1, AC-10.2), and ten days of silence are not approval (AC-10.4). In N8 the questions to Charter and to the organisational authority are requests for information and the referral to the director is a request for a decision. The story draws both and does not test the difference (AC-10.3). What may continue meanwhile (AC-10.5) is the story's open point, UK-36. A change to the context while the decision is pending (AC-10.6) does not occur. |
| [UJ-11](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-11--ending-an-undertaking-without-fulfilment): "Stop pursuing an undertaking that is no longer appropriate." | **None told.** N8 names it as one of two further endings. | N8 says that if the director ends the pursuit, "the finding is still a result" (AC-11.1, AC-11.2). Outstanding commitments, cleanup and the stated reason (AC-11.3 to AC-11.5) are not told. N4 stops short of its objective without anyone ending it, which is a different thing. |
| [UJ-12](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-12--changing-expectations-during-ongoing-work): "Adapt to changed ways of working or governance without unnecessary reconstruction of completed work." | **None.** N5 touches it. | The journey is about expectations that change, not an Objective that changes, so N8 is not an instance. N5's unsuccessful outcome is nearest: the hall booking is thinner than the later standard and is not redone (AC-12.3, AC-12.4), but there the coordination grew; no expectation was revised. |
| [UJ-13](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-13--separate-product-and-coordination-records): "Maintain versioned traceability without including coordination bookkeeping in product changes." | **None.** | N5's "one line on the colleague's page pointing to" the two emails is a logical association across two places (AC-13.2) and nothing more. |
| [UJ-14](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-14--coordination-without-version-control-infrastructure): "Coordinate research, procurement or authoring using suitable existing storage." | **Eight of the nine, by their setting.** | None of the eight uses version control or a version-control idea (AC-14.1, AC-14.4). That is a property of how the stories are set, not a test: no story asks whether "provenance and preservation guarantees remain achievable" (AC-14.3). |
| [UJ-15](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-15--alternative-execution-arrangements) | **None.** | The criteria concern shared and separate *destinations* and whether isolation is mandatory (AC-15.1, AC-15.2, AC-15.4). The four arrangements A to D vary who coordinates and from what knowledge; they do not vary where work is done. See the correction below. |
| [UJ-16](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-16--user-managed-placement-reconfiguration) | **None.** | No story moves or reconfigures where anything is kept. |
| [UJ-17](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-17--partial-success-across-destinations): "establish an intelligible operational situation when a contribution persists but its associated coordination update fails." | **None.** | N1 (five of six) and N6 (one floor of five) report a partial result as partial, which is the spirit of AC-17.2. Neither has two destinations, or a result that was kept while its coordination record was not. |

**What the full journeys corrected.** An earlier version of this section was
written from the debrief's one-line summaries
([section 12](../../context/design-debrief-2026-12-11-untangled-kitty.md#12-scenario-coverage)),
and said so. Three of its readings do not survive the journeys' own text.

- **UJ-15 is not about the arrangements A to D.** From "alternative
  execution arrangements" the earlier table inferred that N3 and N4
  overlapped it. The criteria are about destinations and isolation:
  "A simple undertaking may use one shared destination", "Isolation is
  available without becoming universally mandatory". The page's own
  comparison says "Isolation is not exercised". No scenario reaches UJ-15,
  and neither set absorbs the other.
- **UJ-12 is not N8.** N8 changes what the report is to establish. UJ-12
  changes the "ways of working or governance" that apply while the work
  goes on, and asks that "Historical evidence remains distinguishable from
  current assurance applicability" (AC-12.2).
- **UJ-02 is reached in part.** The earlier table listed it as not reached.
  Its criteria are met or visibly missed by N2 and N3.

The summaries also shortened two titles in ways that changed their sense:
UJ-10 is "Asynchronous decision referral" (the summary added "authorised";
in the journey it is the decision-maker who is authorised), and UJ-11 ends
"an undertaking", not an arrangement.

**What follows.** Two journeys are exercised by a scenario (UJ-01, UJ-10),
one in part (UJ-02) and one by setting only (UJ-14). Five are touched.
Eight are not reached at all: UJ-03 to UJ-07, UJ-13, UJ-15 and UJ-16, with
UJ-17 touched only in spirit. Those are the journeys about shared work,
incorporation, valid disagreement, selection, retirement, records and
placement. In the other direction, the journeys have nothing on a reusable
recipe (N2, N9), on coordination that grows (N5), on an autonomous
coordinator (N4) or on governance bearing on directly invoked work (N7);
the source says its later desiderata D-21 to D-27 came from "subsequent
coordination discussions", and no journey states those cases. The two
sets are complements. Neither should be read as covering the design, and no
new scenario is written here to close the difference: the journeys already
state those cases, with criteria.

No journey showed an existing scenario to be wrong. Each story is consistent
with the criteria it touches.

Two cautions on reading the journeys now. They were written before the
direction of 11 December and use "lane", "Charter authority" and
"incorporation" in the sense of the conversation they came from; they are
read under the
[current direction](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#2-established-architectural-direction).
And the source's review aid speaks of "twelve journeys" where the set has
seventeen; the source's own editorial note says to "Apply the intent to the
expanded set, without introducing a new gate."

## Open questions

Pointers only. Each question is stated once, on the
[reconciliation page](./untangled-kitty-reconciliation.md#questions-for-the-architect).

| Id | Raised by |
|---|---|
| [UK-01](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission), [UK-02](./untangled-kitty-reconciliation.md#uk-02-governed-operation) | N7: whether any governance attaches to the name of an arrangement, and not to its characteristics |
| [UK-04](./untangled-kitty-reconciliation.md#uk-04-mission-proposal-and-commissioning) | N1, N5 |
| [UK-05](./untangled-kitty-reconciliation.md#uk-05-mission-type-mission-definition-and-work-without-a-recipe) | N2, N9 |
| [UK-06](./untangled-kitty-reconciliation.md#uk-06-recursion) | N4; not exercised |
| [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities), [UK-19](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | Every diagram |
| [UK-13](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [UK-14](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), [UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | N2; N4; N1, N3, N5 |
| [UK-21](./untangled-kitty-reconciliation.md#uk-21-one-undertaking-under-several-arrangements) | N3, N5; N5 also for earlier work and a later standard |
| [UK-23](./untangled-kitty-reconciliation.md#uk-23-composition-and-relaxation-between-scopes), [UK-24](./untangled-kitty-reconciliation.md#uk-24-the-undertaking-as-a-scope-of-governance) | N7; N5 |
| [UK-26](./untangled-kitty-reconciliation.md#uk-26-what-binds-a-directly-invoked-actor), [UK-27](./untangled-kitty-reconciliation.md#uk-27-an-arrangement-that-governance-does-not-permit) | N1, N7 |
| [UK-28](./untangled-kitty-reconciliation.md#uk-28-authority-and-authorisation) | N8 |
| [UK-29](./untangled-kitty-reconciliation.md#uk-29-responsible-actor-delegation-and-reassignment) | N4, N6 |
| [UK-31](./untangled-kitty-reconciliation.md#uk-31-who-establishes-the-endings-of-work) | N1, N2, N6, N7 |
| [UK-32](./untangled-kitty-reconciliation.md#uk-32-reliance-on-partial-results) | N6 |
| [UK-34](./untangled-kitty-reconciliation.md#uk-34-what-makes-a-decision-operationally-significant), [UK-35](./untangled-kitty-reconciliation.md#uk-35-who-judges-proportion), [UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral) | N8; N5, N9; N8 |
| [UK-48](./untangled-kitty-reconciliation.md#uk-48-the-arrangement-wayfinder-keeps-reusing) | N9 |
| [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking) | N8 |
| [UK-58](./untangled-kitty-reconciliation.md#uk-58-what-is-and-is-not-an-undertaking) | N1, N5 |
| [UK-62](./untangled-kitty-reconciliation.md#uk-62-who-consults-charter-and-the-organisational-domain-and-who-tells-events) | Every story; every diagram |
| [UK-63](./untangled-kitty-reconciliation.md#uk-63-concurrent-attempts-and-who-holds-work-between-attempts) | N3, N4, N6 |
| [UK-66](./untangled-kitty-reconciliation.md#uk-66-refusal-and-work-silently-dropped) | N7; N6 implicitly |
| [UK-55](./untangled-kitty-reconciliation.md#uk-55-shared-work-package-semantics-property-by-property) | N2 and N3 |

## Traceability

| Source | What this page takes from it |
|---|---|
| [Commission](../../context/architect-direction-2026-12-11-untangled-kitty.md), section 15 | The nine scenarios and their order; "Include representative unsuccessful, interrupted and uncertain outcomes."; "Ensure that the scenarios remain intelligible outside software development."; their standing as reasoning and validation aids. |
| Commission, section 16, "Behavioural view" | "Provide representative sequence or interaction diagrams covering direct invocation, human-led coordination, autonomous coordination and recipe-driven coordination. Include decision referral and interrupted execution where useful." Also: diagrams "do not accidentally prescribe implementation structures". |
| Commission, section 6 | Arrangements A to D, and the six concerns that the comparison table's characteristics refine. |
| [Reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md), section 2 | Mission and Governed Operation as names for recognisable arrangements, not a partition; the characteristics that vary independently. The second pass of 11 December corrected the readings of N3, N5 and N7 and the comparison table that had relied on a binary classification; the first-pass wording is kept in the [question entries](./untangled-kitty-reconciliation.md#uk-01-what-makes-an-arrangement-a-mission) it fed. |
| Commission, sections 5, 7 to 12 | The quoted statements each scenario tests. |
| [Design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md), sections 4, 5, 7, 9 | The arrangements table, Figure 4 (the packages of N2 and N3), Figure 5, the dispatcher arrangement, Figure 11. |
| Design debrief, section 12 | The nine "New candidate scenarios from today"; "Include failure and uncertainty, not merely happy paths." Its one-line summaries of the journeys are superseded as a source by the journeys themselves. |
| [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md), sections 5 and 10 | The journeys UJ-01 to UJ-17 and their criteria, cited by identifier; the review aid's criterion on failure, interruption, refusal and recovery. Standing: agreed design direction and candidate criteria, "not blanket ratification of implementation consequences". |
| Design debrief, section 13 | "Do not infer a service from a box in a diagram."; the criterion "interruption/refusal/recovery are intelligible". |
| [Reconciliation page](./untangled-kitty-reconciliation.md#scenario-coverage) | The identifiers N1 to N9, the challenge to each, and the list of what the set lacks. |
| [Cross-domain scenarios](../../architecture/domain/scenarios.md), [Charter scenarios](../cartography/charter-scenarios.md) | The form: a common set of parts, non-software examples, and a closing section on where the stories strained the model. |

How this changed: the section on the journeys was first written from the
debrief's summaries, because the journeys were not held. It was rewritten on
11 December 2026 when the acceptance material was recovered
([UK-12](./untangled-kitty-reconciliation.md#uk-12-material-not-received)).
