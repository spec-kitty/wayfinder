---
title: Charter
description: One overview of the Charter responsibility - what it is for, what it holds, who uses it, where the selected governance lives, what research found and what is open.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Architecture
kind: Explanation
tags: [charter, governance, guidance, intended-architecture]
related:
  - architecture/logical-architecture
  - architecture/coordination-semantics
  - context/architect-interview-2026-12-01
  - plans/roadmap
  - plans/charter-integration-dependencies
  - plans/strategic-direction
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
sidebar:
  order: 4
---

# Charter

Charter determines what guidance and governance apply to a piece of work. It
is one of the seven
[logical responsibilities](./logical-architecture.md#the-seven-responsibilities).

*View: logical architecture.*

**Direction** marks what the Architect has stated; it applies now.
**Candidate** is proposed, **Open** is unanswered, **Evidence** is research.
Numbered answers are from the
[interview of 2026-12-01](../context/architect-interview-2026-12-01.md).

## What Charter is for

Charter provides applicable know-how: the practices, constraints and guidance
that apply to this work. Wayfinder gives knowledge about the architecture;
Charter gives know-how for doing work (Direction;
[strategic direction](../plans/strategic-direction.md#knowing-and-knowing-how)).

## What it holds

- Governance, doctrine, guards and executable assets (Candidate; the
  [founding table](./logical-architecture.md#the-seven-responsibilities)).
- Mission types and their definitions, including lifecycle definitions
  (Direction, 2026-11-29;
  [coordination semantics](./coordination-semantics.md#a-generic-interpreter)).
- Guidance and profiles (named in the
  [second picture](./logical-architecture.md#a-second-picture-the-engine-and-five-neighbours)).
- Policy on hierarchy: restrictions on how work may be composed may be
  policy, and the Architect permitted naming Charter as their home
  (Candidate;
  [recursive composition](./coordination-semantics.md#recursive-composition)).

An **Active Charter** is the governance in force for one project. A hierarchy
of packs expresses tiered governance, practices and constraints (the
Architect's clarification of 2026-12-01).

## What it does not do

It does not interpret lifecycles at run time; the Mission Engine does. It does
not execute work. It does not model the organisation: who does what, and why,
is outside Charter and its packs (Direction, 2026-12-01).

## Who uses it and how

```mermaid
flowchart LR
    CH["Charter<br/>what applies"]
    CH -- "applicable definitions" --> ME["Mission Engine"]
    CH -- "applicable guidance" --> HA["Harness Adaptation"]
    CH -- "guidance, read directly" --> CL["Any client<br/>agent or human"]
```

The diagram is conceptual: who reads from Charter and what passes. The Mission
Engine takes definitions and interprets them. Harness Adaptation takes
guidance and turns it into a tool's native form. Any client, agent or human,
may read Charter directly (Direction, answer 3). Whether guidance reaches
Harness Adaptation directly, as drawn, or through the Mission Engine is open
([logical architecture](./logical-architecture.md)).

Where Charter's serving stops and Harness Adaptation starts is not drawn yet
(Open). Answer 6 is "Let the experiment show": the
[composition experiment](../plans/composition-experiment.md) records where a
read tool needed knowledge of a specific tool.

## What "usable on its own" means

Asked who the first standalone user is, the Architect answered (answer 3):

> Any client, agent or human. Usability is determined by the scenario or "can
> this be used to achieve my goal/describe how to do it?"

The test is a scenario, not a list of features. The five parts of the route
are in the [roadmap](../plans/roadmap.md#now-charter-usable-on-its-own).

## Authority and local copies

"The Charter service is authoritative." A local copy "may serve discrepancy
detection, recovery, comparison, or offline availability. It does not
constitute a competing source of authority" (Direction;
[the Architect, 2026-12-01](../context/architect-direction-2026-12-01-wayfinder-and-charter.md)).

The Architect keeps four things apart:

| | |
|---|---|
| Authority over the applicable Charter | The Charter service |
| Responsibility for maintaining local copies | Not allocated |
| Responsibility for detecting and communicating discrepancies | Not allocated |
| Authority to decide how to respond to a discrepancy | The operator |

Deciding how to respond is not choosing which copy is authoritative: "The
operator deciding how to respond to a discrepancy does not imply that the
operator arbitrarily selects which copy is authoritative." Possible responses
"include investigating the discrepancy, accepting an intentional change,
restoring an earlier configuration through an authorised operation, or
suspending affected work".

Not every client has to keep a local copy. Standalone use and the composition
experiment are to show who should carry the two unallocated responsibilities,
and by what means.

Charter's own record, ADR-0033, is worded differently: the local file is "the
source of truth" and the service holds a "written-through copy"
(evidence: Charter ADR-0033 at `acb4b140b`, via the [activation authority records](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md)). The
Architect has asked the Charter team to examine that difference and others
like it, to tell genuine contradictions from differences of terminology or
implementation assumption, and to propose explicit supersession where it is
needed ([direction](../context/architect-direction-2026-12-01-wayfinder-and-charter.md), section 4). Accepted decisions are not silently reinterpreted. The passages are in
[the activation authority records](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md).

## Live governance and historical provenance

Governance is live: a pack update takes effect at once for every project that
uses the pack, and work in flight sees the change (Direction). Being able to
say what applied to earlier work is a second capability beside it, not an
alternative to it: "Historical reproducibility and live governance are
complementary capabilities, not mutually exclusive alternatives."

```mermaid
flowchart TD
    G["Live governance<br/>Applicable guidance now"]
    D["Decision or action<br/>At a particular moment"]
    E["Work evidence<br/>What happened"]
    P["Governance provenance<br/>What applied then"]

    G --> D
    D --> E
    D --> P

    classDef governance fill:#7953b0,color:#fff,stroke:#9971d0
    classDef work fill:#16877d,color:#fff,stroke:#12665f
    classDef provenance fill:#c18a32,color:#fff,stroke:#986c26

    class G governance
    class D,E work
    class P provenance
```

The Architect's diagram. It shows conceptual information relationships. "It
does not prescribe a persistence model, responsibility allocation, or
execution sequence."

Four things are distinct:

- the governance that applies now;
- the governance that applied when an earlier decision or action occurred;
- the evidence of that decision or action itself;
- the definition of the Mission being undertaken.

"We should be able to reconstruct the relevant governance that applied to
historical work without requiring that governance remain frozen throughout an
undertaking." A fingerprint is not enough for that: it "does not provide
reproducibility unless the referenced information remains retrievable". No
mechanism for reconstruction is chosen.

Open: whether, and under what circumstances, a running Mission's definition
can change. "Changing applicable governance is not necessarily equivalent to
changing the lifecycle of an undertaking already in progress"
([D-07](../plans/open-decisions.md#d-07-definition-revision-binding)).

Charter's own records point both ways, as Operation Rosetta read them on
2026-11-30 (Evidence). ADR-0033, decisions 6 (superseded in part) and 7,
decide version pins at project level and upgrades that a project opts into.
ADR-0011 makes service reads live by design. These are among the records the
Charter team has been asked to examine.

## The direction of adaptation

Charter publishes an intended, governed contract, and its consumers adapt to
it by default (Direction; recorded in ADR-0004, accepted 2026-12-01). Adaptation is not blind compliance: a consumer may show that
the contract has a real defect
([ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md)).

## What research found

Evidence, not guidance. The first two lines are from
[Operation Rosetta](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md#1-the-picture-in-one-page)
(2026-11-30), which did not run the service. The last two are from Operation
First Light (2026-12-01), one assessment in one session, as reported in the
[dependencies account](../plans/charter-integration-dependencies.md#1-a-stable-independently-usable-charter).

- The design documents describe a model, the published contract carries part
  of it, and the running consumer uses almost none of it.
- A Mission type is decided as a state machine and contracted as a linear
  list. Pack level is a closed class of three values, not a model of
  organisations.
- The service builds, starts and serves without the existing implementation.
  Each item of guidance names its pack, level and reason. No read tool exists.
- Current Open Packs content does not load until its directive codes are
  rewritten. Of eleven checks, seven were demonstrated, three met friction
  and one found a gap.

## What is still open

- **Reproducing past work**: whether a Mission can be tied to the definition
  it used ([D-07](../plans/open-decisions.md#d-07-definition-revision-binding)).
- **Where the intended contract is written.** Wayfinder does not hold or
  restate Charter's contract
  ([authority over contracts](./logical-architecture.md#authority-over-contracts)),
  and no Wayfinder page links to it yet.
- **What work records cite**, and **which consumer integrates first**
  ([dependencies account](../plans/charter-integration-dependencies.md#3-what-obstructs-and-what-does-not)).
- **The line to Harness Adaptation**, and the component records on the
  selected governance: both above.
