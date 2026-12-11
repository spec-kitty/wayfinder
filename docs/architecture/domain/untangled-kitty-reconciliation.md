---
title: Untangled Kitty reconciliation
description: Hub and discrepancy register of Operation Untangled Kitty - what the design of 2026-12-11 changes in existing pages, scenario coverage, review and questions for the Architect.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Reference
tags: [untangled-kitty, reconciliation, undertaking, operational-coordination, open-questions, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Start with the questions UK-01 onwards, then the register rows marked as referred. Every proposed reconciliation is a proposal and decides nothing.
  - profile: kitty-maintainer
    guidance_text: Use the register to see which earlier wording still holds in which context before relying on an older page. Nothing here assesses an existing repository.
  - profile: software-engineer
    guidance_text: The concepts are semantic levels, not entities, services or states. Read the register for meaning and the review table for what is deliberately left open.
  - profile: innocent-bystander
    guidance_text: The reading map says which page explains what. The register shows how a design changes without rewriting its own history.
related:
  - architecture/domain
  - architecture/domain/reconciliation
  - architecture/domain/questions
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/contextual-governance
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/placement-and-lifetimes
  - context/methodology
  - context/glossary
  - plans/open-decisions
  - handbook/evolutionary-assessment
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The commission whose section 3 asks for this reconciliation.
  - ref: context/design-debrief-2026-12-11-untangled-kitty
    note: The design debrief the commission names as its source.
---

# Untangled Kitty reconciliation

This page is the hub of the pages written for Operation Untangled Kitty and
the register of where the design of 11 December 2026 differs from what
Wayfinder already held.

*View: domain decomposition.*

Standing: nothing on this page is approved. The register rows are readings
and proposals by the preparing agent, offered for the Architect's judgement.
Only two things in the whole undertaking carry **Approved direction
(Architect, 2026-12-11)**; the [marks](#marks) say which.

## What the undertaking is

The Architect's
[commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#1-objective)
asks Wayfinder to "incorporate the emerging architectural design concerning
operational coordination, contextual governance, work execution,
accountability and their relationships to neighbouring problem domains", and
to reconcile it with what is already here. Its source is the
[design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
of the same day. The debrief's executive finding: "The missing abstraction is
Undertaking: committed pursuit of an objective, independent of the
arrangement used to coordinate it."

What it is not:

| Not this | In the sources' words |
|---|---|
| Implementation | "This is a documentation and architectural design undertaking. It is not an implementation commission." (commission, section 1) |
| An assessment of existing repositories | "Hidden Treasure is deliberately not commissioned by this debrief." (debrief, section 14). No existing repository or code is assessed on these pages. |
| A test of whether the original architecture was sound | "It is possible that much of the original architectural thinking was sound, but that its implementation progressively obscured the intended boundaries" and then: "This remains a hypothesis." "Do not attempt to establish its truth as part of this commission." (commission, section 2) |
| A reuse mandate | "This is a hypothesis, not a reuse mandate." (debrief, executive finding) |
| A new set of components | "The introduction of a concept does not automatically require the introduction of a corresponding software component or persistent entity." (commission, section 4). "Do not infer a service from a box in a diagram." (debrief, section 13) |

## Reading map

| Page | What it holds |
|---|---|
| [Undertakings and coordination](./undertakings-and-coordination.md) | Project, Objective, Undertaking, operational coordination, Governed Operation, Mission and Mission Type; the four illustrative arrangements; reusable coordination knowledge and the learning loop. |
| [Contextual governance](./contextual-governance.md) | Governance over the whole operational context; the scopes that contribute; what Charter, the organisational domain and operational coordination each do. |
| [Work Packages and execution](./work-packages-and-execution.md) | Work Package, Task, Execution Attempt and Results; progression; dispatcher and specialists; dependencies and lanes. |
| [Decisions and operational history](./decisions-and-operational-history.md) | Proportionate traceability, decisions and referral, the responsibilities around operational events, and the guarantees to establish later. |
| [Placement and lifetimes](./placement-and-lifetimes.md) | Placement roles, independent lifetimes, the design desiderata and the semantic invariants, as the debrief summarises them. |
| This page | The discrepancy register (`UKR-nn`), scenario coverage, the review against the debrief's criteria, and the questions for the Architect (`UK-nn`). |
| [Methodology](../../context/methodology.md) and [methodology in practice](../../context/methodology-in-practice.md) | Objective & Collaboration-Driven Development; how the initiatives relate; convergence as a possibility. |
| [Glossary](../../context/glossary.md) | The reconciled entries. Earlier wordings stay, dated. |

How the initiatives (Wayfinder, Untangled Kitty, Legacy and Switchyard,
Hidden Treasure, Common Ground) relate is on
[methodology](../../context/methodology.md#collaboration-between-initiatives),
from sections 6 and 7 of the
[supplementary commission](../../context/architect-direction-2026-12-11-ocdd.md).
It is not repeated here.

### Marks

| Mark | Used for |
|---|---|
| **Approved direction (Architect, 2026-12-11)** | Only two things: the introduction of Undertaking with the separation between undertaking identity and coordination arrangement (commission, section 4), and OCDD as the name and principal methodology of Wayfinder. Approved direction is not page approval. |
| **Architect's direction (2026-12-11)** | Other things the commission or debrief state as the design to capture. |
| **Architect's report (not verified)** | What the Architect reports about existing implementations. Never a fact about code. |
| **Candidate** | A refinement the sources leave as a working description. |
| **Proposed here** | The preparing agent's suggestion. |
| **Open** | Unresolved. Where it needs the Architect it has an id `UK-nn` [below](#questions-for-the-architect). |

## What was received and what was not

| Material | State | Consequence |
|---|---|---|
| The commission | Cut off in the first sentence of section 14, at "Incorporate the relevant Switchyard findi". | Section 14 and anything after it (for example deliverables, review and boundaries) is unknown. [Placement and lifetimes](./placement-and-lifetimes.md) rests on the debrief's sections 10 and 11 only ([UK-12](#uk-12-material-not-received)). |
| The design debrief | Received whole, fifteen pages. | Transcribed as a [source record](../../context/design-debrief-2026-12-11-untangled-kitty.md). |
| Operation Switchyard findings | Not in Wayfinder. A search of the repository for "Switchyard" finds only the two commissions of 11 December and the pages written from them. | Only what the debrief's section 10 relays is used, marked as relayed. The commission's own qualifier is "where available". |
| User journeys UJ01–UJ17 | Not in Wayfinder. A search for `UJ` followed by two digits finds nothing outside this undertaking's records. Outside research probe files, "user journey" occurs twice, both about the Charter service's own journeys. | The debrief gives six rows of summaries. They are [reproduced below](#scenario-coverage) and nothing is reconstructed. |
| Design desiderata D01–D27 and invariants I01–I08 | Not in Wayfinder. A search for `D01` to `D27` and `I01` to `I08` finds only unrelated identifiers in research pages (decision numbers of other records). The open decisions here are `D-01` to `D-16`, a different list. | The debrief's summaries are on [placement and lifetimes](./placement-and-lifetimes.md). |

The debrief says "Preserve full existing journey acceptance criteria in
Wayfinder; this summary is not a replacement for them." There are none here
to preserve: the journeys were never committed to this repository. The
sentence is recorded as an instruction that cannot yet be followed
([UK-12](#uk-12-material-not-received)).

### Where the two sources differ from each other

| Point | Commission | Debrief | How these pages treat it |
|---|---|---|---|
| What counts as a Mission | Arrangements B, C and D are "Human-led coordination", "Autonomous coordination" and "Recipe-driven coordination". No arrangement is called a Mission. | The table in section 4 names them "Human-led Mission", "Autonomous Mission" and "Recipe-driven Mission". | Open ([UK-01](#uk-01-what-makes-an-arrangement-a-mission)). |
| Governed Operation | "represents direct invocation of work under applicable governance" | "Direct invocation arrangement under applicable governance." | One reads as an occurrence, the other as an arrangement ([UK-02](#uk-02-governed-operation)). |
| Work Package | "a coherent, valuable increment of intended work allocated to a responsible actor" | "Coherent viable valuable increment"; and "One responsible actor per allocation". | The commission's wording is used; the debrief's additions are **Candidate**. |
| What the Events capability is reported to provide | "an event bus, formalised operational events and historical inspection capabilities" | "Operator reports existing event bus and ledger; guarantees remain to be verified." | Both are **Architect's report (not verified)**. Neither is a finding. |
| Number of new scenarios | Not stated. | The list under "New candidate scenarios from today" has nine items. | All nine are listed [below](#new-candidate-scenarios). |

## Discrepancy register

The commission's method (section 3): "Identify the discrepancy", "Establish
whether it is historical, conceptual, terminological or normative", "Propose
an appropriate reconciliation", "Preserve provenance and relevant rationale",
"Refer consequential unresolved design decisions to the Architect." And: "Do
not indiscriminately replace established terminology throughout the
repository without considering its contextual meaning."

| Kind | Means here |
|---|---|
| Historical | The earlier statement is a dated record or rests on one. It stays as written; a later statement now governs. |
| Conceptual | The two statements carve the subject differently. |
| Terminological | The same word carries two meanings, or two words carry one. |
| Normative | The earlier statement is an expectation, an invariant or a proposed decision, so a change would need the approval act of [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md). |

No source record, research page, decision record, invariant or acceptance
scenario is edited by this undertaking. The reconciliations below propose
dated additions to the glossary and short notes on domain pages; another
writer applies those that are agreed. Each row says whether the old word
stays in its context.

### Mission, Undertaking and coordination

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred |
|---|---|---|---|---|---|
| UKR-01 | [Glossary, Coordination](../../context/glossary.md#coordination): Mission is "An undertaking to which we have committed in pursuit of an Objective." *Confirmed, 2026-12-07.* Earlier, 2026-11-30: "A particular undertaking in pursuit of an objective." | "An Undertaking represents the committed pursuit of an Objective." "A Mission represents an arrangement supporting coordinated pursuit of an Objective." "Earlier working definitions in which Mission represented every committed pursuit of an objective should be reconciled with this refinement." (commission, section 4) | Conceptual; the earlier wordings become historical | **Approved direction.** The glossary gains Undertaking and gives Mission the new meaning; both earlier wordings stay in the entry with their dates. **Old word:** "Mission" stays wherever a page means the arrangement, and in every dated record. It is not replaced by "Undertaking" mechanically; each use is read for which of the two it means. | [UK-01](#uk-01-what-makes-an-arrangement-a-mission) |
| UKR-02 | [Distinctions](../../handbook/distinctions.md): "A Mission is a particular undertaking in pursuit of an objective", and a diagram in which Objective "motivates" Mission and Mission type "structures" it. | As UKR-01; and "A Mission Type represents a reusable approach to organising work, rather than a prerequisite for the existence of an Undertaking." (section 7) | Historical (the wording of 2026-11-30) | A dated note above the table and diagram saying that the 11 December direction refines them, with a link here. The diagram is not redrawn on that page; the current picture is on [undertakings and coordination](./undertakings-and-coordination.md). **Old word:** stays, as a record of the 2026-12-01 guidance. | No |
| UKR-03 | [Glossary, Domains](../../context/glossary.md#domains-of-the-problem-space): operational coordination is "The concern of carrying committed undertakings through". The [domain page](./operational-coordination.md) opens the same way. | "Operational coordination describes the arrangement through which that Undertaking is organised and its progression managed." (section 4) | Terminological: one phrase, two senses | Keep both and name them. The **domain** is the concern, across all undertakings. An **arrangement** is how one Undertaking is coordinated: one instance of the concern. The 7 December wording already said "committed undertakings", so it needs no change. The same pattern was used for the phrase's 2026-12-01 sense. **Old word:** stays. | No |
| UKR-04 | Glossary, the domain page, [capabilities and realisations](./capabilities-and-realisations.md) and [reconciliation](./reconciliation.md) quote the handover: "The Mission Engine is principally concerned with operational coordination." [ADR-0002](../../adr/0002-founding-logical-architecture.md) (Proposed): "A generic Mission Engine that interprets configuration-defined state machines". | Operational coordination now spans "Direct invocation", "Mission coordination" and a possible "Future arrangement", over "Shared work capabilities" (debrief, Figure 3: "Shared semantic contract, not a prescribed plugin system."). | Conceptual; normative where ADR-0002 is concerned | The handover sentence stays as a dated quotation. A note says that it was written when Mission meant every committed pursuit, and that whether the logical responsibility covers direct invocation and the shared work semantics is open. The logical architecture is not redrawn: the debrief's criterion is that "existing capability mapping is not presumed". **Old word:** "Mission Engine" stays as the name of the logical responsibility. | [UK-03](#uk-03-the-mission-engine-and-the-canvas) |
| UKR-05 | Glossary: Mission Proposal, "A proposed undertaking in pursuit of an Objective, without an established commitment to undertake it"; Commissioning, "Establishing an authorised commitment to undertake a Mission." *Candidate vocabulary, 2026-12-07.* | "Commitment establishes the undertaking." (debrief, section 1) | Terminological, following from UKR-01 | Commissioning is read as establishing the commitment that makes an Undertaking; choosing an arrangement is a separate matter. The definition of Mission Proposal already says "proposed undertaking"; only its name carries the old sense. "A declined proposal is not a cancelled Mission" keeps its point with either word. **Old word:** both names stay as candidate vocabulary until the Architect chooses. | [UK-04](#uk-04-mission-proposal-and-commissioning) |
| UKR-06 | Glossary: Mission type, "A reusable definition of how an undertaking may be conducted: Charter's *recipe* … with its lifecycle definitions, guards and assets. It is introduced by configuration." *Confirmed, 2026-11-30.* | "A Mission Type represents a reusable recipe for coordinating work." It is "optional unless governance requires it" (debrief, section 2), may be "designed prospectively or derived from operational experience", and "should capture useful collaboration logic, conditions, rationale and discretion" (commission, section 7). | Conceptual refinement; largely consistent | The 2026-11-30 wording stays. Added: a Mission Type is not a prerequisite for an Undertaking; it may come from practice; repetition alone gives it no authority. The response to DA-09 of 7 December already said "Mission type describes a reusable recipe or approach." What is new and unsettled is whether a recipe of "collaboration logic … and discretion" is the same thing as a set of lifecycle definitions, guards and assets. **Old word:** "Mission type" and "Mission Type" are one term; the capital is the commission's. | [UK-05](#uk-05-mission-type-mission-definition-and-work-without-a-recipe) |
| UKR-07 | Glossary: Mission definition, "The applicable configuration for a Mission". [INV-02](../invariants.md#inv-02-charter-determines-what-applies): "Lifecycle definitions, transition requirements, guards and assets that apply to a Mission come from Charter." | Arrangements A, B and C proceed with no Mission Type. "No heavyweight specification, planning or Mission scaffolding is inherently necessary." "The complete execution graph need not be known before execution commences." (section 6) | Normative (a candidate invariant) | No change to INV-02. Its point, that Charter determines what applies, is widened by the commission (section 5), not contradicted. What it does not cover is work that has no Mission and no definition: which definition, if any, applies to a directly invoked Work Package is unstated. Recorded as a gap. **Old word:** stays. | [UK-05](#uk-05-mission-type-mission-definition-and-work-without-a-recipe) |
| UKR-08 | Glossary, Exploratory: Mission (exploratory wording), "An undertaking towards an objective under applicable governance. Its coordination and its operational account are independent of the execution environment." | The Undertaking, "independently of the mechanism used to coordinate its pursuit" (section 1). | Historical | The exploratory entry is kept as it is, with one sentence noting that the 11 December direction gives this ground to Undertaking. It is not rewritten to look like a forerunner. **Old word:** stays as an exploratory record. | No |
| UKR-09 | The [structural view](./README.md#the-structural-view) labels the arrow from strategic to operational coordination "Commissioned undertakings" and the operational box "Missions · Dependencies · Progression". Many pages say "undertaking" in its ordinary sense ("the Charter undertaking", "each undertaking leaves its commission"). | Undertaking is now a named concept. | Terminological | The diagram recreates the Architect's picture of 7 December and is not redrawn. A note under it points here. On new pages the concept is written "Undertaking" with a capital and the ordinary word stays lower-case. Existing lower-case uses are left alone: most already mean what the concept means, and the rest are ordinary English. **Old word:** stays. | No |
| UKR-10 | [Operational coordination, Roles](./operational-coordination.md#roles): "Whoever coordinates the undertaking … Whether this is a role people hold or only something the Mission Engine does is open." | The coordinating actor is an operator (arrangement B) or "A coordinating agent" that "receives an objective, applicable governance and delegated authority" (arrangement C). | Conceptual; the new statement settles an open point | A note on the role row: by the 11 December direction coordinating is something an actor does, human or agent, and "Coordinating actor" varies independently of the arrangement. | No |
| UKR-11 | [Coordination semantics](../coordination-semantics.md#recursive-composition): "A work package may delegate its fulfilment to a child Mission." Also [INV-08](../invariants.md#inv-08-recursion-uses-the-same-semantics-at-every-level), AS-03, the glossary entries Child Mission and Campaign, and ADR-0002, point 4. | Silent on recursion. "These are semantic levels, not compulsory records, phases or one-to-one containment relationships." (debrief, section 1) | Conceptual; normative for INV-08 and ADR-0002 | No change. **Proposed here** as a reading only: what a Work Package delegates to is a further Undertaking, whose arrangement is its own matter and need not be a Mission. The sources do not say so. **Old word:** "child Mission" stays where it is confirmed. | [UK-06](#uk-06-recursion) |
| UKR-12 | The [Mission Coordination canvas](../contexts/mission-coordination.md): "Enable participants to progress towards a shared objective according to a defined lifecycle"; owned concepts "Mission instance", "Lifecycle state", "Progression". | "Mission coordination" is one arrangement beside direct invocation. The Architect reports that the existing Core distinguishes "Mission coordination state from Work Package progression" (section 9; not verified). | Conceptual | The canvas transcribes the proposal of 2026-11-29 and stays unchanged. Whether its boundary is Mission coordination only, or all work coordination, was already open as [DA-16](./questions.md#da-16-the-canvas-and-operational-coordination) and is now sharper. No second canvas is drawn. **Old word:** the canvas keeps its name. | [UK-03](#uk-03-the-mission-engine-and-the-canvas) |
| UKR-13 | Goal: "A statement of desired direction." *Confirmed, 2026-12-07.* Objective: "A more tangible, measurable target to reach." No entry for Project; the word is used for a scope ("The governance in force for one project") and coordination semantics says the engine does not know "a predetermined hierarchy of projects, epics and tasks". | "A Project provides a context in which related Objectives and Undertakings are situated." "An Objective describes an intended, verifiable outcome." Goal does not appear. | Terminological; a gap for Goal | Glossary: add Project at the commission's wording and nothing more; add "intended, verifiable outcome" to Objective beside the 7 December wording. "Verifiable" agrees with the candidate reading under [DA-07](./questions.md#da-07-what-measurable-means). Goal is kept: nothing withdraws it. Project as a context does not conflict with the engine knowing no fixed hierarchy, given "Do not interpret the conceptual hierarchy as a mandatory persistence hierarchy". | [UK-07](#uk-07-goal-and-project) |

### Work, execution and results

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred |
|---|---|---|---|---|---|
| UKR-14 | Glossary: Work package, "A unit of work inside a Mission: at base a collection of tasks to carry out. Its granularity is not predefined". *Confirmed, 2026-11-29.* | "A Work Package represents a coherent, valuable increment of intended work allocated to a responsible actor." Directly invoked work and Mission-allocated work "share the same underlying work execution semantics" (section 8). | Conceptual | The glossary gives the 11 December meaning and keeps the earlier one, dated. "inside a Mission" no longer holds in general; "Its granularity is not predefined" agrees with "Do not prescribe universal package sizes". **Old word:** one term; "work package" in lower case stays in earlier pages. | No |
| UKR-15 | Coordination semantics: "Mission, work package, execution attempt and session are distinct identities." (the dossier's). [Elaboration inputs](../../plans/elaboration-inputs.md) records that "execution attempt" and "session" are used and not defined. Glossary has no entry for Task. | "An Execution Attempt represents a particular occurrence of performing intended work." "A Task represents an activity contributing to a Work Package result." "multiple execution attempts may serve the same Work Package" (section 9). | None: the new statements fill a recorded gap | Glossary entries for Execution Attempt and Task. The founding sentence is confirmed in substance, not changed. | No |
| UKR-16 | Glossary, Execution: Outcome, "A correlated report of an execution, with origin and attribution. An outcome is evidence, not authority to advance state." Exploratory: Contribution, "An identifiable output intended to advance an undertaking, independent of the environment that produced it." | "Results represent the outcomes or contributions produced through execution." "Results may be artefacts, findings, decisions or other outcomes." (debrief, section 1). "Preserve contribution identity and provenance independently of environment" (section 8). | Terminological: three near words | **Proposed here:** Result is the general word for what execution produces. Outcome keeps its glossary sense, a report about an execution, which is evidence ([INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority)). Contribution is a result offered for incorporation somewhere. Contribution stays under Exploratory until the Architect moves it. **Old words:** all three stay. | [UK-08](#uk-08-result-outcome-contribution-and-acceptance) |
| UKR-17 | The response of 7 December to DA-08: "Commissioning, allocation and acceptance of work are candidate distinct acts." There, acceptance means taking work on. Independent Lives asks whether "acceptance" should be kept for one of its two directions. | "Work completion versus result acceptance." "Result acceptance versus incorporation." (section 8). Here acceptance is of a result. | Terminological | New pages say "result acceptance" for the second sense and "taking on work" for the first. No existing page is changed. **Old word:** stays in the response, which is a source record. | [UK-08](#uk-08-result-outcome-contribution-and-acceptance) |
| UKR-18 | Glossary: Fulfilment, "A property of the undertaking relative to its objective and applicable acceptance conditions." Termination "is a property of the lifecycle". Earlier: "Whether a Mission or work package achieved its intent." | "Fulfilment of objective differs from termination of pursuit." (debrief, section 8). "preserve the semantic differences between interruption, unsuccessful execution, abandonment, completion, acceptance and fulfilment" (section 9). "I01 termination is not fulfilment". | Terminological, in the new design's favour | The 7 December wording already says "the undertaking" and now reads literally. Added: an arrangement can change or end while the Undertaking continues, so termination has more than one subject (an attempt, a Work Package, an arrangement, the pursuit). For a Work Package the 11 December words are completion and result acceptance. **Old word:** stays. Who determines fulfilment remains [DA-10](./questions.md#da-10-who-assesses-fulfilment). | [UK-14](#retained-open-as-the-debrief-asks) |
| UKR-19 | [D-06](../../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment): the candidate semantic floor. Glossary: the nine-state software work-package lifecycle is a "Reference configuration". [INV-01](../invariants.md#inv-01-the-engine-holds-no-domain-knowledge): no state names in the engine. | "The design direction is to share progression semantics between direct invocation and Mission-allocated work where their meanings coincide." "The illustrative progression of to do, doing and done is not a proposed replacement state machine." (section 9) | None; a link between two open matters | No change. Which progression meanings are shared across arrangements is the semantic-floor question asked of Work Packages. It is recorded with D-06, not as a new decision. | [UK-09](#uk-09-shared-progression-and-the-semantic-floor) |
| UKR-20 | Glossary, People: Dispatcher, "A coordinating agent session for a line of work." | "The coordinating actor maintains the objective, relevant context, allocation decisions, dependencies, progression and synthesis." "Work progression versus actor-session progression." (sections 10 and 8) | Terminological | The glossary entry describes Wayfinder's own practice and stays. A second sentence gives the architectural sense: a coordinating actor, which may outlast any one session. **Old word:** stays. | No |
| UKR-21 | Glossary: Operator, "A position, not an accountability role; it confers no authority by itself." | Debrief, Figure 8: "Operator: objective and authority". Commission: "An operator invokes a single specialist". | Terminological; apparent only | No change. In the figure the operator holds authority because the organisational domain gives that person decision rights, not because they are at the wheel. The glossary's sentence and "Technical permission is not legitimate authority" say the same thing. | No |
| UKR-22 | The second picture on [logical architecture](../logical-architecture.md#a-second-picture-the-engine-and-five-neighbours) (2026-11-29) lists "governed operations" inside the Mission Engine. Coordination semantics cites the existing implementation's pages on Ops and governed profile invocation as informing "lineage and compatibility analysis only". The Charter composition trial records an agent opening unrequested Ops; the [brief](../../context/charter-composition-brief.md) says "Do not open an Op merely to satisfy an inferred procedural obligation." | "A Governed Operation represents direct invocation of work under applicable governance." | Terminological and historical | Glossary entry for Governed Operation at the commission's wording, with a sentence that it is a concept and is not presumed to be the existing tool's Op or its records. The trial's lesson and section 11 ("Do not manufacture administrative work solely to demonstrate that administrative requirements were satisfied") point the same way. **Old word:** "Op" stays in the trial records, where it names what the tool did. | [UK-02](#uk-02-governed-operation) |
| UKR-23 | "Lane" has no entry. It appears as an implementation term in evidence: "a lane is a state of a work package in Core's status model" ([discussion agenda](../../plans/discussion-agenda.md)), and as a branch or environment in the incidents Independent Lives read. | "Lane: Optional grouping of sequential work in an execution arrangement." (debrief, section 2). Lanes "are not necessarily fundamental units of work identity, contribution ownership, environment lifetime or retirement authority" (section 13). | Terminological: at least three senses | Glossary entry for the 11 December sense, naming the other two as reported implementation senses. No research page is touched. **Old word:** stays in evidence. | No |
| UKR-24 | Glossary: Execution request, "A request for delegated work, mediated through Events." ADR-0002, point 3: "requests and correlated outcomes are recorded or communicated through Events". | "A suitable actor is invoked with the relevant profile, supplied with the files and expectations, performs the corrections, incorporates the changes and reports the result." "Capture useful information through ordinary execution where practicable." (section 11) | Normative (a proposed decision) | No change. Whether every direct invocation is to be mediated through Events is not stated on 11 December. The commission asks only that shared event semantics be reused "wherever their meanings coincide". Recorded with UKR-28. | [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities) |

### Dependencies, lifetimes and placement

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred |
|---|---|---|---|---|---|
| UKR-25 | [Operational coordination](./operational-coordination.md#purpose-and-scope): "Dependencies between units of work." Dependency is "Named, not defined". Independent Lives asks what "dependency" means on Wayfinder's pages: ordering, need for availability, need for validity. | Six "potential dependency meanings" (section 13), with "The dependency semantics remain partially elaborated" and "Do not prematurely collapse every dependency into one generic relationship or introduce an elaborate dependency ontology." | Conceptual; open on both sides | No definition is added to the glossary. The six meanings are listed on [work packages and execution](./work-packages-and-execution.md) as distinctions, not as types. **Old word:** stays undefined. | [UK-13](#retained-open-as-the-debrief-asks) |
| UKR-26 | Glossary, Lifetimes: Independent lifetimes is a *Research hypothesis*, "exploratory model, not universal ontology". The [Independent Lives synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md) lists, under what should not be formalised yet, the five-part model and "Continuity of required availability as a concern of the domain with an owner". Its first question for the Architect is whether continued need is a concern of the domain at all. | "Earlier Independent Lives findings motivate continuity of required availability, not indefinite retention of original resources." "Preserve independent lifetimes of undertaking, environment, contribution, evidence and dependencies." (debrief, sections 8 and 10). Review criterion: "dependency continuity is preserved". | Historical and conceptual: the debrief states more firmly what the research left as a hypothesis | The research entry and the synthesis are not changed. The new pages state independent lifetimes and dependency continuity as **Architect's direction (2026-12-11)**: design aids ("not compulsory implementation features or compliance checklists"), not research findings. The glossary notes both standings side by side. Whether the direction answers the synthesis's question is for the Architect. **Old word:** stays, with its research standing. | [UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity) |
| UKR-27 | Glossary, Exploratory: Consolidation "may conflate contribution integration, record reconciliation, acceptance evidence, dependency settlement, infrastructure retirement, recovery and Mission finalisation." | "Production, integration, verification, acceptance and retirement are distinguishable concerns, not a universal sequence. Persistence, incorporation and publication are also distinct." (debrief, section 8) | None; the new statement agrees | Glossary entry for Incorporation, cross-referred from Consolidation. The debrief says "integration" once and "incorporation" elsewhere; they are read as one. **Old word:** "consolidation" stays exploratory and stays in evidence about the existing tool. | [UK-15](#retained-open-as-the-debrief-asks) |
| UKR-28 | Glossary: Events, "The logical responsibility that holds the authoritative event history"; Progression, "The authoritative sequence of a Mission's transitions, recorded in the event model." [INV-03](../invariants.md#inv-03-progression-is-authoritative-in-the-event-model): "Mission progression is derivable from the authoritative event record. Every other view is reconstructed from it". ADR-0002, point 5. | Five logical responsibilities kept apart: "Establishing legitimate state transitions", "Distributing relevant operational events", "Preserving durable operational history", "Providing intelligible current-state queries", "Supporting interested participants in coordinating subsequent work". "Do not assume that event distribution guarantees durable history. Do not assume that durable history guarantees complete authoritative state reconstruction. Do not prescribe event sourcing, a dedicated ledger service or a new event catalogue as part of this commission." (section 12) | Normative (a candidate invariant and a proposed decision) | No change to INV-03 or ADR-0002. They state an intended guarantee; the commission warns against assuming that a capability provides it. The two are compatible as long as INV-03 is read as something to be established, not as a description. Two points are not compatible by silence: INV-03's subject is "Mission progression", and "Every other view is reconstructed from it" is close to prescribing a mechanism. The first responsibility already sits outside Events on [logical architecture](../logical-architecture.md#the-seven-responsibilities) ("Deciding whether progression is allowed"). **Old word:** stays. | [UK-10](#uk-10-authoritative-history-and-the-five-responsibilities) |
| UKR-29 | Coordination semantics, [Workspace](../coordination-semantics.md#workspace): the storage location of records is configurable; [D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage) asks "whether the record and Mission artefacts are located by separate rules". Glossary: Workspace (exploratory), Workspace provider. | "Switchyard distinguishes target, contribution and coordination destinations. A single branch may serve all roles". "Execution topology, placement and storage mechanism vary independently." (debrief, section 10; relayed, the findings themselves are not in Wayfinder). "Separate agent sessions do not inherently require separate repositories, branches, worktrees, lanes or contribution destinations." (commission, section 10) | None; consistent, with one caution | No change. The three placement roles bear on D-09 without settling it. Caution, from the Architect's own note of 7 December quoted in the synthesis: "We must not accidentally design a distributed worktree manager and call it a domain architecture". The placement vocabulary comes from one storage arrangement and is marked so on [placement and lifetimes](./placement-and-lifetimes.md). | [UK-12](#uk-12-material-not-received) |

### Governance and collaboration

| Id | Existing statement | 11 December statement | Kind | Proposed reconciliation | Referred |
|---|---|---|---|---|---|
| UKR-30 | Glossary: Active Charter, "The governance in force for one project", with one per project "not one per Mission" as the service's record; cardinality open as [DA-22](./questions.md#da-22-selection-activation-and-their-cardinality). The [Charter domain](./charter-domain.md) leaves open whether a context narrower than a project carries an activation. | "Organisational, project, repository, undertaking and role-specific scopes may contribute to the applicable governance. Do not presume a rigid inheritance hierarchy or a last-writer-wins override mechanism." (section 5) | Conceptual; consistent with the direction of 2026-12-08 | No change to the entry. The 11 December direction names undertaking, repository and role scopes as possible contributors, which narrows DA-22 without closing it: "may contribute" is not a statement of cardinality. | No (DA-22 stands) |
| UKR-31 | Handover of 7 December, quoted on [operational coordination](./operational-coordination.md#collaboration-and-decision-boundaries): "Charter may prescribe that a particular decision requires architectural approval. The organisational domain determines who holds the applicable architectural authority. Operational coordination encounters situations requiring the exercise of that authority". | "Charter establishes applicable expectations and may describe the kind of authority required for a decision. The organisational domain establishes actual decision rights … Operational coordination allocates work and accommodates the consequences of authorised decisions." (section 5) | None | The same three-way split, restated. Recorded so that a reader does not look for a change. | No |
| UKR-32 | [Collaboration catalogue](./collaboration-catalogue.md): X-02 "A commitment to undertake a Mission has been established"; X-01 "Missions pursuing the Objective may no longer serve it"; X-04 "A Mission or work package moved, or was refused a move"; X-06 Mission outcome, "A Mission ended, with what it produced"; X-08 Assignment; X-09 Execution request; X-20 Execution outcome; X-21 Contribution. | Commitment establishes the Undertaking; allocation is distinct from execution; an attempt is distinct from the intended work; results, acceptance and incorporation are distinct. | Terminological for X-01, X-02, X-03; conceptual for X-04, X-06, X-08, X-09, X-20 | The identifiers and rows stay. A dated note at the head of the catalogue gives the reading: in X-01, X-02 and X-03 the subject is the Undertaking. X-04 applies to a Work Package under any arrangement. X-06 is ambiguous between the end of an arrangement and the end of the pursuit. X-08 is allocation; X-09 and X-20 attach to an Execution Attempt. No row covers an interrupted attempt and its reassignment, or incorporation; the synthesis found the second gap independently. No row is added here: "Do not prescribe … a new event catalogue". **Old word:** "Mission" stays in the rows. | [UK-16](#retained-open-as-the-debrief-asks) |
| UKR-33 | [Cross-domain scenarios](./scenarios.md): "Coordinates a commissioned research Mission"; "It was never a Mission". [Interaction semantics](./interaction-semantics.md), interaction 1: "Out: a Mission that operational coordination now carries." AS-07: "A straightforward Mission runs on the reference Git provider without the operator manipulating Git directly." [Strategic coordination](./strategic-coordination.md) asks whether a Mission can exist for small ad hoc work with no stated Objective. | "No heavyweight specification, planning or Mission scaffolding is inherently necessary." (section 6). The typographical-corrections example (section 11). | Conceptual | The scenario pages are illustrations and stay as written; a dated note says that each "Mission" in them can be read as an Undertaking and that the stories do not depend on which arrangement coordinates it. AS-07 is a registered candidate from the founding sources and is not edited; its intent ("merely to commission straightforward work") is served more directly by arrangement A. The strategic page's open question is partly answered: small work is an Undertaking under direct invocation. Whether it has a stated Objective is still open. **Old word:** stays. | No |
| UKR-34 | The response to DA-08: "Do not assume that a dedicated strategic coordination system must participate." | Arrangement A: an operator invokes a specialist directly. | None | Consistent. In direct invocation the commitment and the allocation can be one act by one person. Whether that act is "commissioning" is part of UKR-05. | [UK-04](#uk-04-mission-proposal-and-commissioning) |
| UKR-35 | [Evolutionary assessment](../../handbook/evolutionary-assessment.md#seven-alternatives): retain, adapt, compose, extract, replace, introduce, retire. | "retention, adaptation, composition, extraction, replacement, introduction or retirement" (section 2). | None | The same seven. See [what comes next](#what-comes-next). | No |

### Checked and found consistent

Looked at for conflict and found none; listed so that the absence is a
finding and not an omission.

- [INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority), outcomes are evidence, against "Incomplete or misleading specialist reports" and "Work completion versus result acceptance".
- [INV-12](../invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step) against arrangement C and "Autonomous does not mean ungoverned."
- [INV-13](../invariants.md#inv-13-distribution-confers-no-authority) and "Technical permission does not confer legitimate authority" against "The technical ability to spawn a specialist does not establish authority to delegate arbitrary work or commission additional objectives."
- The handover's "Research and planning are genuine undertakings with objectives of their own" against the research example of section 12.
- The Charter Cartography distinctions (availability and selection, recommendation and binding expectation, guidance and enforcement), which the commission lists in section 5 to be preserved.
- [INV-05](../invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement) against the debrief's criterion "Git is not the purpose".
- [Behavioural influence](./behavioural-influence.md): nothing on 11 December redefines guide, signpost, signal or guard.

## Scenario coverage

The debrief asks: "Challenge whether each scenario is necessary, sufficient
and technology-neutral. Include failure and uncertainty, not merely happy
paths." Wayfinder's existing scenarios are the two
[cross-domain walks](./scenarios.md) (S1 extracting Charter, S2 a safer
packing line), the twelve [Charter scenarios](./charter-scenarios.md) (C1 to
C12) and the candidate [acceptance scenarios](../acceptance-scenarios.md)
(AS-01 to AS-10).

Only the debrief's one-line summaries of the journeys exist here, so the
challenge below is of the summaries. It cannot say whether a full journey
handles failure well.

### The journeys UJ01–UJ17

The debrief groups them in six rows. The split into single journeys follows
the order of the phrases in each row and is a reading.

| Journey | Essential behaviour (debrief, section 12) | Existing coverage | Challenge |
|---|---|---|---|
| UJ01 | Simple individual work without scaffolding | **Partly.** AS-07 and [QA-11](../quality-attributes.md#qa-11-usability) state the intent; both assume a Mission. | Necessary: it is the base case of proportionate coordination. A happy path as summarised; the failure worth adding is small work that turns out not to be small. |
| UJ02 | Parallel contributions | **Not covered.** | Necessary. Neutral. The summary does not say what happens when two contributions conflict. |
| UJ03 | Shared collaboration without mandatory isolation | **Not covered.** | Necessary as a counterweight to assuming isolation. "Isolation" needs a meaning outside version control to be neutral; two editors on one manuscript would do. |
| UJ04 | Concurrent incorporation protects unrelated work | **Not covered** as a scenario. [QA-05](../quality-attributes.md#qa-05-integrity) states the property. | Necessary; a failure-shaped journey. Evidence for it is from one implementation only (the synthesis, question B2). |
| UJ05 | Contradictory research can both be valid | **Not covered** as a scenario. The glossary's Consolidation entry mentions it. | Necessary: it stops incorporation being read as merging. Neutral. |
| UJ06 | Alternative selection distinct from successful assignment | **Not covered.** The glossary mentions a procurement that selects one of several valid contributions. | Necessary. The synthesis warns that selection rests "on constructed scenarios and unsourced illustrations only"; the journey should say what evidence it has. |
| UJ07 | Continue after resource retirement | **Not covered.** | Necessary if dependency continuity is a design concern ([UK-11](#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)). Technology-neutrality is the risk: the cases known are retired Git references. |
| UJ08 | Interrupted incorporation and recovery | **Partly.** AS-04 recovers pending *progression* after an interruption, not an incorporation. | Necessary; a failure path by nature. Not sufficient unless it says who is told and who may proceed ([DA-20](./questions.md#da-20-failure-and-uncertainty-in-the-interactions)). |
| UJ09 | Dependency disruption and permitted substitution | **Not covered.** | Necessary. Depends on the open meaning of dependency ([UK-13](#retained-open-as-the-debrief-asks)): who permits the substitution is an authority question the summary does not show. |
| UJ10 | Asynchronous authorised decision referral | **Partly.** S1 and S2 show the three-way split; interaction 5 on [interaction semantics](./interaction-semantics.md) lists the unanswered-referral gap; AS-10 covers deliberating without authorising. | Necessary. Sufficient only if it includes the referral nobody answers. |
| UJ11 | End without fulfilment | **Partly.** S2 ("Termination and fulfilment come apart") and S1 (a research undertaking that shows the course unsuitable). | Necessary; an uncertainty path. Should also cover ending by abandonment, which the commission lists apart from unsuccessful execution. |
| UJ12 | Changed expectations with proportionate reassessment | **Partly.** C10 (a governance revision during an ongoing undertaking) and C11. | Necessary. Covered for changed governance; not for a changed Objective. |
| UJ13 | Separate product and coordination records | **Partly.** AS-06 and coordination semantics on where records are kept. | Useful. Check neutrality: stated for the packing line it is "the attendance sheets are not kept in the machine manual", which is trivially true. It may be a property of one realisation. |
| UJ14 | Non-VCS coordination | **Partly.** AS-06, INV-05; S2 has no software in it. | Necessary as a neutrality test. Defined by negation; a positive example (a shared document, a wall board) would make it a scenario. |
| UJ15 | Alternative execution arrangements | **Not covered.** | Necessary. Overlaps the new scenarios N3 and N4 below; one set should absorb the other. |
| UJ16 | User-managed placement reconfiguration | **Not covered.** | Possibly not necessary at this level: it reads as an operating procedure of one storage arrangement. Keep it if a non-software case exists. |
| UJ17 | Intelligible partial success across destinations | **Not covered.** | Necessary; failure-shaped. "Destinations" needs a neutral meaning. |

### New candidate scenarios

The debrief lists nine under "New candidate scenarios from today". The ids
N1 to N9 are local to this page.

| Id | Scenario | Existing coverage | Challenge |
|---|---|---|---|
| N1 | Direct editorial correction without Mission scaffolding | **Partly** (AS-07, as UJ01). | Necessary. Overlaps UJ01. Add the uncertainty: the editor finds a correction that changes meaning, which is not theirs to decide. |
| N2 | Structured writing with recipe | **Partly.** AS-01 adds a non-software Mission type by configuration. | Necessary as the reference case for arrangement D. Sufficient only with the recipe's discretion exercised at least once. |
| N3 | Human-led orchestration of same packages | **Not covered.** | Necessary: it shows the same Work Packages under a different arrangement, which is the test of shared semantics. |
| N4 | Autonomous dispatcher without predefined recipe | **Not covered.** | Necessary. The failure paths matter most here: a specialist's report that is incomplete or misleading, and a dispatcher that reaches the edge of its delegated authority. |
| N5 | Progressive elaboration without restart | **Not covered.** | Necessary: it is the direct test of the approved separation. Must show what is *not* duplicated or re-identified. |
| N6 | Interrupted attempt followed by reassignment | **Partly.** AS-04 concerns progression, not an attempt. | Necessary; a failure path. Should include partial results that cannot be transferred. |
| N7 | Contextual governance constraining recipe and direct invocation | **Partly.** C9 (a binding restriction that overrides a desirable approach). | Necessary. Should include the case where governance requires a Mission Type and the operator wanted direct invocation, and a refusal. |
| N8 | Research finding triggering authorised decision or referral | **Partly.** S1; interaction 5. | Necessary. Covered in outline; the new part is the finding that undermines the Objective itself. |
| N9 | Repeated practice codified as reusable recipe | **Not covered.** | Necessary for the learning loop. As summarised it is a happy path; the counter-case is a recipe that does not transfer, since "Repeated use alone does not establish effectiveness, general applicability or normative authority." |

### What the set lacks

**Proposed here**, from reading the two tables against the commission. None
is added as a scenario by this page.

- **Refusal.** The debrief's criterion names "interruption/refusal/recovery". Interruption and recovery have journeys; refusal has none, apart from AS-08, which is about unsupported semantics.
- **An unanswered or contested referral.** Already a recorded gap ([DA-20](./questions.md#da-20-failure-and-uncertainty-in-the-interactions)).
- **Delegation beyond authority.** A specialist that can spawn further work and may not.
- **Traceability that was too thin.** Every proportionality example shows less record being enough. None shows the case where the retrospective account was needed and was missing.
- **A non-software, non-document case.** Every 11 December example is writing or software. S2 remains the only walk with neither.
- **Recursion.** No journey has a Work Package that becomes an undertaking of its own ([UK-06](#uk-06-recursion)).

Whether any of the journeys or new scenarios becomes a registered acceptance
scenario is the Architect's decision; none is added to the
[register](../acceptance-scenarios.md) by this undertaking.

## Review against the debrief's criteria

The ten criteria are those of the debrief's section 13. The second column is
written from the sources, before the sibling pages were read; the last
column records that.

| Criterion | How the pages are meant to meet it | Residual risk | Checked against the finished pages |
|---|---|---|---|
| "Git is not the purpose" | Concepts are defined without a storage term. Placement is described as roles ("Logical roles may coincide or be distributed"). | The placement roles, lanes and several journeys come from experience with one Git-hosted realisation (UKR-29). They may be realisation properties presented as domain concepts. | To be confirmed against the finished pages |
| "boundaries and lifetimes are independent" | Undertaking identity is separate from the arrangement; Work Package from attempt; attempt from session and environment; the five lifetimes are kept apart. | The five-part lifetime model was found incomplete by the research (UKR-26). Stating independence is easier than saying who answers for continuity. | To be confirmed against the finished pages |
| "scenarios avoid irrelevant mandatory machinery" | Arrangement A and the typographical example need no specification, plan or approval artefact. Information categories are "not mandatory fields or documents". | The opposite error has no scenario: too little record when an account is needed. A reader may also take the eleven concepts as eleven required records. | To be confirmed against the finished pages |
| "facts, assessments, decisions and outcomes remain distinct" | The research example separates the finding, the assessment of its implications, the authority to adapt, the referral and the decision. "A referral is not approval." | Result, outcome and contribution are near-synonyms (UKR-16). Fulfilment is still either a fact or a decision (DA-10). | To be confirmed against the finished pages |
| "dependency continuity is preserved" | Dependency meanings are distinguished; a dependency may be on findings and not on a package's completion; substitution or renegotiation may suffice. | Its standing: a research hypothesis stated as a criterion (UKR-26). No party is named who owes the continuity. | To be confirmed against the finished pages |
| "interruption/refusal/recovery are intelligible" | Interruption does not end the intended work; partial results may transfer; partial success across destinations "must be intelligible". | Refusal is not elaborated on 11 December at all. What happens next after a failure is the least-stated aspect of the existing interactions too. | To be confirmed against the finished pages |
| "Charter and organisation authority are explicit" | The three-way split of section 5; "Technical permission is not legitimate authority"; spawning a specialist confers no authority to delegate. | The split is stated, not operationalised: how a coordinating agent learns the limits of its delegated authority is not described anywhere. | To be confirmed against the finished pages |
| "contracts specify intent, responsibility, guarantees and uncertainty" | The pages list guarantees "to establish in later capability assessment" and do not claim them. | No collaboration contract is written on 11 December in the form [interaction semantics](./interaction-semantics.md) uses. The eight existing interactions are not yet re-read for Undertaking (UKR-32, UKR-33). | To be confirmed against the finished pages |
| "existing capability mapping is not presumed" | Statements about Core and Kitty Events carry **Architect's report (not verified)**. No page maps a concept to a repository. | Familiar names (Mission, Work Package, lane, Events, Governed Operation) invite the mapping. UKR-22 and UKR-23 exist to resist it. | To be confirmed against the finished pages |
| "open questions do not become speculative implementation" | Open items are listed as questions with options; no state machine, event catalogue, dependency ontology or lifecycle is introduced. | A recommendation marked **Proposed here** can be read as a decision. Each is labelled and none is applied to a normative page. | To be confirmed against the finished pages |

## Questions for the Architect

`UK-01` onwards are local to this undertaking. They are separate from the
domain questions (`DA-`) and the open decisions (`D-`); where a question is
the same as one of those, it says so and does not replace it. A line
beginning **Recommendation** is **Proposed here** and nothing more.

### Decisions the reconciliation needs

#### UK-01 What makes an arrangement a Mission

The commission defines a Mission as "an arrangement supporting coordinated
pursuit of an Objective"; the debrief adds "not necessarily recipe-driven or
multi-actor" and calls arrangements B, C and D Missions. The commission's own
headings for B, C and D do not. What distinguishes a Mission from other
coordination?

- (a) Any arrangement that coordinates more than one Work Package is a Mission; only direct invocation is not.
- (b) A Mission is an arrangement whose coordination is itself kept as something identifiable (who coordinates, what was allocated, what depends on what), whatever the number of packages.
- (c) No threshold: "Mission" is a name people may give to an arrangement, as Campaign is for a large one.

**Recommendation:** (b), without a rule for when it applies. It follows
"Required durability of coordination information" as an independently varying
concern, and it lets an undertaking "acquire additional coordination" without
a change of kind.

#### UK-02 Governed Operation

Is a Governed Operation an arrangement (the debrief) or one occurrence of
directly invoked work (the commission)? And is "direct invocation" a synonym
or the wider term? The existing tool's "Op" is not presumed to be either
(UKR-22).

**Recommendation:** direct invocation names the arrangement; a Governed
Operation is one use of it. Confirming this changes only glossary wording.

#### UK-03 The Mission Engine and the canvas

Does the logical responsibility named Mission Engine cover all operational
coordination, including direct invocation and the shared work semantics, or
Mission coordination only? The same question applies to the Mission
Coordination canvas ([DA-16](./questions.md#da-16-the-canvas-and-operational-coordination),
which this sharpens). It bears on ADR-0002, which is Proposed, and on INV-01,
INV-02, INV-03 and INV-08, all of which name the engine or a Mission.

- (a) The responsibility covers all of it and keeps its name. The Architect's picture of 2026-11-29 already lists "work-package lifecycle" and "governed operations" inside it.
- (b) The responsibility is Mission coordination; the shared work semantics are a responsibility of their own.
- (c) Not decided before the capability assessment.

**Recommendation:** (c), with (a) as the working reading. Redrawing the
logical architecture now would presume a mapping, against the debrief's
criterion. ADR-0002 should be re-read against the 11 December direction
before it is put for approval.

#### UK-04 Mission Proposal and Commissioning

If commitment establishes the Undertaking, is Commissioning the act that
establishes an Undertaking, and does a direct invocation by an operator count
as one? Does the candidate name Mission Proposal stay for a proposed
undertaking? This continues [DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits);
it does not replace it.

**Recommendation:** Commissioning attaches to the Undertaking. New pages say
"proposed undertaking" in prose and leave the candidate name unchanged until
chosen.

#### UK-05 Mission Type, Mission definition and work without a recipe

Three connected points, the first being [DA-09](./questions.md#da-09-mission-type-mission-definition-and-the-founding-wording)
unchanged:

1. How Mission Type, Mission definition and applicable Charter revisions relate.
2. Whether a recipe of "collaboration logic, conditions, rationale and discretion" and a set of "lifecycle definitions, guards and assets" are one thing described twice, or two.
3. What applies to work that has no Mission Type: is there still a definition in INV-02's sense for a directly invoked Work Package?

No recommendation. The pages assume only that Charter determines what
applies in every arrangement.

#### UK-06 Recursion

A Work Package "may delegate fulfilment to another Mission" (confirmed
2026-11-29). With Undertaking introduced, does it delegate to a further
Undertaking, coordinated however suits it, or specifically to a Mission? This
is inside [D-06](../../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment).

**Recommendation:** a further Undertaking. It keeps "The recursive mechanics
are identical at every level" and avoids requiring Mission scaffolding one
level down when none was required above.

#### UK-07 Goal and Project

Goal, confirmed on 7 December, is absent from the 11 December hierarchy. Is
it retained beside Project? And what is a Project beyond "a context": how
does it relate to an organisation, a repository and the "project" at which
the Charter service records an Active Charter? The debrief's Figure 1 titles
the context "organisation / project / repository".

**Recommendation:** Goal is retained. Project is entered in the glossary at
the commission's wording only, with its relations left open.

#### UK-08 Result, Outcome, Contribution and acceptance

Are the readings in UKR-16 and UKR-17 acceptable: Result as the general
word, Outcome as a report that is evidence, Contribution as a result offered
for incorporation, and "result acceptance" kept apart from taking on work?
Should Contribution leave the Exploratory section of the glossary?

**Recommendation:** adopt the readings as working vocabulary; leave
Contribution exploratory until [UK-14](#retained-open-as-the-debrief-asks)
and [UK-15](#retained-open-as-the-debrief-asks) are further on.

#### UK-09 Shared progression and the semantic floor

Is "share progression semantics between direct invocation and
Mission-allocated work where their meanings coincide" the same question as
the candidate semantic floor of D-06, asked of Work Packages? If so it
belongs with D-06 and needs no decision of its own.

**Recommendation:** treat it as D-06, widened. No floor is proposed here.

#### UK-10 Authoritative history and the five responsibilities

Does INV-03 stand as an intended guarantee to be established later, given the
commission's cautions (UKR-28)? Does it extend to directly invoked work? Are
the five responsibilities of section 12 to be reflected in how the Events
responsibility is described? Related and not replaced:
[D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage),
[D-10](../../plans/open-decisions.md#d-10-neutral-state-readout) and
[D-16](../../plans/open-decisions.md#d-16-what-messaging-means-within-events).

**Recommendation:** leave INV-03 and the Events entry as they are; carry the
five responsibilities and the guarantees to establish on
[decisions and operational history](./decisions-and-operational-history.md);
decide after the capability assessment.

#### UK-11 Standing of independent lifetimes and dependency continuity

The research left independent lifetimes as a hypothesis and advised against
formalising continuity of required availability as a domain concern with an
owner. The debrief asks that both be preserved and makes dependency
continuity a review criterion (UKR-26). Does the 11 December direction answer
the synthesis's first question, that continued need *is* a concern of the
domain?

- (a) Yes: a design desideratum by direction, with the research standing unchanged and no owner or mechanism implied.
- (b) No: it stays a hypothesis, and the pages should say "candidate".

**Recommendation:** (a), worded exactly so. The pages currently follow it.

#### UK-12 Material not received

The commission after the first words of section 14; the Switchyard findings;
the full journeys UJ01–UJ17 with their acceptance criteria; the full
statements of D01–D27 and I01–I08. Can they be supplied, or are the debrief's
summaries the intended basis? Until then the pages that rest on summaries say
so.

### Retained open, as the debrief asks

"Formalise known design now while retaining these as open." Each is listed
with the existing question it coincides with. None is answered here.

| Id | Debrief's outstanding question | Same as, or related to | What the 11 December sources add |
|---|---|---|---|
| UK-13 | Dependency meaning and substitution | The synthesis's question on what "dependency" means; "dependency satisfaction" inside D-06. Related: UK-11. | Six meanings to distinguish; no ontology. Who may permit a substitution is unstated. |
| UK-14 | Fulfilment determination and authority | **The same question as** [DA-10](./questions.md#da-10-who-assesses-fulfilment). | Fulfilment now clearly belongs to the Undertaking, not to an arrangement (UKR-18). |
| UK-15 | Incorporation and reconciliation | The synthesis's question whether integration is an interaction between domains at all; the glossary's Consolidation entry. | Acceptance, incorporation and retirement permission are distinct; unrelated work is protected during incorporation. |
| UK-16 | Semantic commands, queries, responses, events and notifications | The elaboration the Architect reserved on 7 December ([response](../../context/architect-response-2026-12-07-cartography-and-independent-lives.md), section 7); [DA-14](./questions.md#da-14-requests-for-information); [D-08](../../plans/open-decisions.md#d-08-transition-request-and-outcome-contract). | Shared event semantics "wherever their meanings coincide"; no new catalogue now (UKR-32). |
| UK-17 | Contribution identity and external references | The glossary's exploratory Contribution; D-09. | Identity and provenance independent of environment. "External references" is not explained in what was received. |
| UK-18 | Disposition and recovery | The synthesis's question whether a recovery statement is a guarantee someone answers for; D-08 (recovery); the response to [DA-20](./questions.md#da-20-failure-and-uncertainty-in-the-interactions). | "Existing supported upgrade and recovery guarantees remain binding until explicitly changed." |
| UK-19 | Current-state and history guarantees | INV-03, D-09, D-10. Related: UK-10. | The two "Do not assume" sentences of section 12. |
| UK-20 | Minimum durable information under applicable governance | New. Nearest: [DA-27](./questions.md#da-27-waiving-obligations-and-recording-deviations) on recording deviations. | The retrospective categories of section 11, which are "semantic information categories, not mandatory fields or documents". |

### Raised by the other pages

`UK-21` onwards are reserved for questions from the sibling pages, added by
the coordinator of this undertaking. Each sibling page lists its own open
points under its Open questions section until then.

## What comes next

```mermaid
flowchart TD
    UK["Untangled Kitty: formalise and challenge design"] --> REF["Reviewed Wayfinder reference"]
    REF --> HT["Hidden Treasure: bounded capability assessment"]
    HT -. "counterevidence / refinements" .-> REF
    HT --> SL["Evidence-informed evolutionary slices"]
```

Figure 14 of the debrief, redrawn. Its caption: "Sequential authorisation,
iterative learning." The boxes are undertakings and their results, not
stages of one lifecycle, and the second is not authorised by the first.

- **Hidden Treasure is held.** "Hidden Treasure is deliberately not commissioned by this debrief." The supplement lists "Commencement of Operation Hidden Treasure" among the things it does not authorise. Nothing on these pages begins it.
- **What it would do, when commissioned.** "Once the design is captured and reviewed, assess pinned Core, Charter, Events and related repositories against it. Reuse Independent Lives, Crime Scene, Excavation and Switchyard evidence; avoid duplicating active Legacy work."
- **What it would look for.** "Seek corroboration and counterexamples, genuine missing capabilities and design omissions. Distinguish missing interface from missing capability, semantic duplication from implementation similarity, existing mechanism from qualified guarantee."
- **Its limits.** "No reuse quota, deletion target, rewrite presumption, release interference or new broad forensic programme."
- **Convergence.** "Legacy and successor may converge, but convergence is an evidence-informed possibility, not a mandate." More on [methodology](../../context/methodology.md#potential-evolutionary-convergence).

### The classification vocabulary

The debrief: "Classify alternatives retain, adapt, compose, extract, replace,
introduce or retire." These are the
[seven alternatives](../../handbook/evolutionary-assessment.md#seven-alternatives)
of the direction of 8 December, in the same order.

| | Evolutionary assessment (8 December) | 11 December | Agreement |
|---|---|---|---|
| The seven words | Retain, adapt, compose, extract, replace, introduce, retire | The same | Agree. The handbook's meanings for each word are **proposed** there and are not confirmed by the new sources. |
| Presumption | "Neither preservation nor replacement is presumed" | "No reuse quota, deletion target, rewrite presumption" | Agree. |
| What is preserved | "Historical expenditure is sunk; reusable knowledge and capabilities have prospective value" | "Preserve knowledge and guarantees, not code volume." "The amount of code previously produced is not, in itself, a reason to preserve that code." | Agree. |
| The alignment hypothesis | 7 December: "Treat this as a hypothesis to test, not an adequacy conclusion." | "This remains a hypothesis." | Agree. The 11 December wording is more hopeful in tone ("much original conceptual thinking and many mechanics are already useful"), which is where the handbook's caution about confirmation bias applies. |
| Unit of assessment | Each capability, "at each relevant architectural boundary", against six criteria | Whether existing capabilities "can satisfy those responsibilities" of the formalised reference | Compatible. The reference these pages give is what the handbook's "contract" would be assessed against. |
| Three discriminations | Not stated | Missing interface or missing capability; semantic duplication or implementation similarity; existing mechanism or qualified guarantee | An addition, not a difference. **Proposed here:** add them to the handbook page when Hidden Treasure is commissioned, not before. |

## Open questions

All open questions of this page are in
[Questions for the Architect](#questions-for-the-architect). Three concern
the page itself:

- The review table's last column is unfilled until the sibling pages are checked against it.
- The split of the six journey rows into seventeen single journeys is a reading of phrase order.
- The register covers the pages named in the commission's section 3 that exist here. It does not cover Switchyard, and it reads the Independent Lives synthesis only, not its seven underlying reports.

## Traceability

- [Commission](../../context/architect-direction-2026-12-11-untangled-kitty.md), sections 1 to 3 (objective, intent, reconciliation method), and sections 4 to 13 for the statements set against existing pages. Section 14 was not received.
- [Design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md): executive finding; sections 2, 4, 8 and 10 for the statements quoted in the register; section 12 (scenario coverage); section 13 (review criteria, outstanding questions); section 14 (what comes next, Figure 14).
- [Supplementary commission](../../context/architect-direction-2026-12-11-ocdd.md), sections 6, 7 and 11, by reference to [methodology](../../context/methodology.md).
- Existing pages read for the register: the [glossary](../../context/glossary.md); the [domain pages](./README.md), their [reconciliation](./reconciliation.md), [questions](./questions.md), [catalogue](./collaboration-catalogue.md), [interaction semantics](./interaction-semantics.md), [capabilities](./capabilities-and-realisations.md) and [scenarios](./scenarios.md); [coordination semantics](../coordination-semantics.md); [logical architecture](../logical-architecture.md); the [Mission Coordination canvas](../contexts/mission-coordination.md); [invariants](../invariants.md); [acceptance scenarios](../acceptance-scenarios.md); the [decision records](../../adr/README.md); [open decisions](../../plans/open-decisions.md); [distinctions](../../handbook/distinctions.md); [evolutionary assessment](../../handbook/evolutionary-assessment.md).
- The handover of [7 December](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 3.1 to 3.7, and the [response](../../context/architect-response-2026-12-07-cartography-and-independent-lives.md) of the same day, for the earlier confirmed wordings.
- Research evidence, cited and not relied on as guidance: the [Independent Lives synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md), sections 9 and 10.
- Repository searches behind "not in Wayfinder", run on 2026-12-11 over all Markdown files: `UJ` followed by two digits; `D01` to `D27`; `I01` to `I08`; "Switchyard"; "Hidden Treasure"; "user journey"; "desiderat".
