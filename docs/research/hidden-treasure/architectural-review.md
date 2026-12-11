---
title: "Hidden Treasure: architectural review of Wayfinder"
description: A critical review of Wayfinder's intended architecture, judged on its own coherence and on the operational experience it records. Evidence, not guidance.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, hidden-treasure, architectural-review, domain-model, proportionality]
related:
  - research
  - context/architect-direction-2026-12-11-hidden-treasure
---

# Hidden Treasure: architectural review of Wayfinder

> [!WARNING]
> **Research evidence. Not guidance, not architecture, not a decision.**
> This is the architectural-review line of Operation Hidden Treasure,
> commissioned by the Architect
> ([direction of 11 December 2026](../../context/architect-direction-2026-12-11-hidden-treasure.md)).
> It was briefed to read only Wayfinder, at revision `a9d6475`, and reports
> that it did. It was briefed not to read
> Core, Kitty Events, Charter, the open packs or
> [Operation Switchyard](../operation-switchyard.md), so nothing here says
> what any implementation does. It shares commissioning context with the
> other lines of the investigation and with Wayfinder's own
> [critical review][cr]; where it agrees with them, that is not independent
> corroboration. Nothing on this page is ratified or decided. Its
> alternatives and recommendations stay recommendations. "Draft" above means
> unapproved.

This page is deliverable B of the commission. The executive debrief and the
index of the investigation are on [the investigation's front page](./README.md).
The comparison of what Wayfinder intends with what exists is on the
[capability assessment](./capability-assessment.md). What this review asks
of the reference is gathered with the other lines' feedback on
[architectural feedback](./architectural-feedback.md).

## How to read this page

**Stance.** A domain-modelling and architecture review. Wayfinder is judged
on its own coherence and on the operational experience that Wayfinder itself
records.

**Evidence labels.**

| Label | Meaning |
| --- | --- |
| **[O]** | Observed at the pin. On this page: observed in Wayfinder at `a9d6475`. |
| **[X]** | Reproduced by execution. On this page: a count obtained by a command ([how the figures were obtained](#how-the-figures-were-obtained)). |
| **[H]** | Historical evidence, relayed from a dated Wayfinder research page. It may no longer hold. |
| **[I]** | Interpretation by this line. |
| **[?]** | Hypothesis. |
| **[Rec]** | Recommendation. |

**Identifiers.** Items worth keeping are K-1 to K-16. Challenges are AR-1 to
AR-10. Both are local to this page. Other identifiers (UK, DA, D, C, UJ, AC,
I, INV, QA, UC, UCap, X) are Wayfinder's own and mean what they mean there.
In particular, C-nn on this page always means Wayfinder's rulings.

**References.** Wayfinder pages are linked. Line numbers are left out
because they drift; every reference is to the page as it stood at the pin.

**Each challenge is typed.** *(a)* means evidence can resolve it. *(b)*
means it needs an Architect judgement.

## What was read

**Read in full or in substantial part [O].** The
[documentation front page](../../README.md); the
[architecture overview][arch]; the [domain overview][dom];
[undertakings and coordination][uc]; [Work Packages and execution][wp];
[placement and lifetimes][pl]; [decisions and operational history][dh];
[contextual governance][cg]; the
[capability and collaboration views][ccv]; the [logical architecture][la];
the [invariants][inv]; the [quality attributes][qa] register;
[coordination semantics][cs]; the [Mission Coordination canvas][mc]; the
[reconciliation page][rec] (current understanding and the entries UK-10,
UK-57, UK-60, UK-63, UK-67 and UK-68); the [critical review][cr] (summary
matrix, strongest objections, alternative models); the
[acceptance material][am]; [design from the problem][dfp]; ADR-0004 Part A;
and the status lines of the ADRs.

**Read by outline or sample only.** The eight older domain pages (strategic
and operational coordination, organisational, Charter, collaborative
execution, work context, operational awareness, generic capabilities); the
[collaboration catalogue](../../architecture/domain/collaboration-catalogue.md)
(the 50 X-rows, first 260 characters each);
[interaction semantics](../../architecture/domain/interaction-semantics.md);
[capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md);
the [Charter domain](../../architecture/domain/charter-domain.md);
the [chain of accountability](../../architecture/domain/chain-of-accountability.md);
[coordination scenarios](../../architecture/domain/coordination-scenarios.md);
[failure patterns](../../handbook/failure-patterns.md); and the
[evolutionary assessment](../../handbook/evolutionary-assessment.md)
(headings only).

**Read only as dated operational experience [H].** The
[Independent Lives synthesis][il] (sections 2, 9 and 10 in part) and the
[architectural coherence synthesis][ac] (section 1).

**Constraints respected.** The Undertaking definition is treated as settled.
No governance obligation is inferred from the names Mission or Governed
Operation.

## Interpretations assumed for the open topics

Five topics are open in Wayfinder. This line had to assume a reading of each
to proceed. Each finding that depends on one says so.

| Open topic | Interpretation assumed | Why this one |
| --- | --- | --- |
| Accountability placement (UK-57) | Whoever establishes an Undertaking answers for it until an authorised transfer. Delegating coordination or work does not move answerability. The organisational domain says who *may* hold it, not who *does* in a given case. | It is the only reading under which the UJ-10 and UJ-11 criteria have an addressee. It is the governance reviewer's principle in the [critical review][cr], not adopted by Wayfinder. |
| Authoritative history (UK-10) | *Precedence for what is recorded, no claim of sufficiency or completeness.* A record prevails over a derived view about the facts it holds. Absence of a record establishes nothing. | Sufficiency and gap detection cannot be established under Wayfinder's own placement and proportionality arrangements (AR-2). |
| Guarantee fulfilment (UK-68) | No obligor is stated anywhere. Each candidate guarantee is tested by asking whether *any* party could discharge it under the stated collaboration arrangements. | Wayfinder says the same of itself ([decisions and operational history][dh]). |
| Work Package equivalence (UK-55) | Equivalence holds for *intrinsic* properties only: intended-work identity across attempts, completion distinct from acceptance, result attribution. Dependencies, ordering, named lifecycle and who accepts are properties of the arrangement. | The domain reviewer's "intrinsic and relational" split ([critical review][cr]). Wayfinder's own table shows the relational cells are "not stated" ([Work Packages and execution][wp]). |
| Governance failure (UK-60) | A failure is an obligation breached, or authority exercised without entitlement, that is not surfaced to someone able to act. Silence is neither approval nor breach. | Matches AC-10.4 and AC-08.5. Anything stricter would add machinery the direction forbids. |

## What the current direction consists of

**[O]** Standing, as Wayfinder states it:

- Accepted decision records: ADR-0001 (approval model), ADR-0003 (Wayfinder
  scope) and [ADR-0004][adr4] (Core adapts to intended Charter and Events
  contracts). [ADR-0002][adr2] (founding logical architecture) is "Proposed.
  Not approved." **None of the three accepted records decides anything about
  the problem domain.**
- One Architect decision on a domain concept: the Undertaking definition
  ([undertakings and coordination][uc]).
- "Direction, 11 December 2026": roughly ten rows on the
  [reconciliation page][rec].
- "Agreed design direction and candidate criteria": D-01 to D-27, I-01 to
  I-08, and UJ-01 to UJ-17 with 85 criteria ([acceptance material][am]).
- Every other architecture and domain page is draft, most of it marked "Candidate" or
  "Proposed here". The baseline is an accepted *documentation* baseline.

**[I]** The substantive architecture is therefore small: one definition, ten
direction rows, eight semantic invariants, 27 one-line desiderata and 17
journeys. The remaining 1.4 MB or so of domain pages is elaboration,
provenance and question-keeping around that core
([proportion](#proportion-of-the-model)).

**[O]** There are two layers, of different date and different character.

| Layer | Dated | Content | Where |
| --- | --- | --- | --- |
| Solution space | 29 Nov to 1 Dec | Seven logical responsibilities; the Mission Engine as "a generic interpreter" of "configuration-defined state machines"; lifecycles "defined in Charter's Mission types"; event-mediated execution; recursion by child Mission; INV-01 to INV-13; QA-01 to QA-13; the Mission Coordination canvas | [Logical architecture][la]; [coordination semantics][cs]; [invariants][inv]; [canvas][mc] |
| Problem space | 7 to 11 Dec | Four domains plus "additional concerns"; Undertaking independent of arrangement, Mission Type, workflow and storage; proportionate traceability; "a bus or ledger does not establish completeness" | [Domain overview][dom]; the five "coordinating and carrying out" pages |

This two-layer structure drives the first and most consequential challenge
(AR-1).

## Headline findings

1. **[I] The problem-space direction of 11 December is largely sound and is
   the part worth keeping.** Undertaking independent of arrangement;
   intended work distinct from attempt; the chain of non-inferences I-01 to
   I-07; guidance, obligation, authority, permission and enforcement kept
   apart; proportionate traceability; "semantic independence does not
   require mechanical separation". Each passes the test "what would an actor
   do differently?" ([distinctions tested](#distinctions-tested)).
2. **[O][I] The solution-space layer contradicts it and has not been
   reconciled.** A generic state-machine interpreter whose lifecycles come
   from Mission Types, with every request routed through Events and
   progression "derivable from the authoritative event record", is a
   prescribed mechanism. It is built on the Mission, recipe and event-log
   assumptions that the later direction relaxes (AR-1).
3. **[I] Three stated or implied guarantees cannot be established under
   Wayfinder's own collaboration arrangements:** history sufficiency and
   completeness when placement roles are distributed and light work may
   record nothing; gap detection by the record itself; and continuity of
   required availability across independent lifetimes without declared needs
   (AR-2).
4. **[O] No guarantee has an obligor.** Wayfinder says so itself, three
   times. Until it does, the reference contains distinctions and intentions,
   not contracts. An assessment can only report "allows, prevents or forces"
   (AR-2, AR-7).
5. **[I] The model is over-distinguished.** This line counts about twenty
   named sets of distinctions. Roughly a third have no operational
   consequence as stated: Mission against Governed Operation; several of the
   ten characteristics; two of the six dependency meanings; Task; and four
   separate marks for one day's Architect statements (AR-3).
6. **[O][I] The domain decomposition does not house the central concepts.**
   Undertaking has no stated domain. Four capabilities (event distribution,
   durable history, acceptance and incorporation, assessing historical
   evidence) are "not placed". Retirement and recovery have no capability
   row and no interaction, yet that is where the recorded incident evidence
   concentrates (AR-4; [omissions](#omissions-against-recorded-experience)).
7. **[I] Charter combines responsibilities with incompatible authority and
   lifetime:** binding governance, advisory reusable recipes, executable
   guards and assets, and a selection-advice service (AR-6).
8. **[I] Git-shaped and Mission-shaped assumptions survive in generalised
   form.** The three placement roles generalise a branch triple.
   "Incorporation" and "retirement" generalise merge and the deletion of a
   branch or worktree. UJ-13, UJ-16 and UJ-17 are product-feature criteria
   in journey form. Recursion, invariants and the canvas are still phrased
   on Mission (AR-9).
9. **[X][I] The documentation volume is disproportionate to its decided
   content and to its own "modelling restraint" guidance.** 1.37 MB in 29
   domain pages; a 348 KB reconciliation page; 70 UK questions cited 1,409
   times; four parallel question registers; "Proposed here" 207 times. This
   line judges about nine of the seventy UK questions to be consequential
   ([proportion](#proportion-of-the-model)).
10. **[O] [ADR-0004][adr4] (accepted) directs Core to adapt to "the intended
    Charter and Events contracts", while "The intended Events contract is
    not yet described in Wayfinder."** ([Logical architecture][la].) A
    direction of adaptation exists without the thing to adapt to (AR-1,
    AR-5).
11. **[I] Rejection and rework, concurrent attempts, and the boundary
    between Undertakings sharing a place are missing or open.** Recorded
    experience shows each matters
    ([omissions](#omissions-against-recorded-experience)).
12. **[I] Wayfinder's own critical review already found much of this.** Its
    reviewers' objections were recorded and deliberately not adopted
    ([reconciliation page][rec]). Where this line concurs, it says so. It
    adds AR-1, the feasibility argument of AR-2, AR-4, AR-6, AR-9 and the
    proportion analysis.

## What is sound

Each item passes two tests. It describes the problem and not a mechanism.
And an actor would behave differently because of it.

| # | Keep | Evidence [O] | Why it is sound [I] |
| --- | --- | --- | --- |
| K-1 | **Undertaking independent of coordination arrangement, recipe, topology, storage and formality.** "Additional coordination structure need not change its identity." | [Undertakings and coordination][uc] | It removes the forced choice of "mode" before work begins and makes progressive elaboration (UJ-01 to UJ-02) a non-event. Nobody restarts or re-records work when a second contributor is added. |
| K-2 | **Intended work is distinct from an attempt at it.** Retry, interruption and reassignment need not create new work. | [Work Packages and execution][wp] | The distinction with the clearest incident lineage: a crashed session is neither lost work nor a second package. Actors act differently (resume, not re-plan). |
| K-3 | **The non-inference chain I-01 to I-07.** Termination does not imply fulfilment; production does not imply acceptance; acceptance does not imply incorporation; incorporation does not imply permission to retire; retirement does not imply the end of dependency; history does not imply present applicability; capability does not imply authority. | [Acceptance material][am], "Candidate operational invariants" | Each forbids a specific shortcut an automated actor would otherwise take. They cost nothing where facts coincide ("several of these facts will legitimately become established through one action"). |
| K-4 | **"Semantic independence does not necessarily require mechanical separation."** Fault lies only where one fact is *inferred* from another that does not imply it. | [Modelling restraint][mr]; [reconciliation page][rec] | The most useful single assessment rule in the repository. It stops the invariants being read as eight state machines. |
| K-5 | **Guidance, obligation, decision authority, delegated discretion, technical permission and mechanical enforcement kept apart.** | [Contextual governance][cg] | All six have distinct actors and distinct failure modes (a bypassed mechanism leaves the obligation standing). Directly relevant to agents holding credentials. |
| K-6 | **Charter says what applies and what *kind* of authority is needed; the organisation says who holds it; coordination allocates and accommodates.** "Do not relocate all these responsibilities into Charter." | [Contextual governance][cg] | Three parties with different authority and rate of change. The split is sound; Charter's *internal* breadth is not (AR-6). |
| K-7 | **Proportionate traceability stated as information, not artefacts.** "Capture useful information through ordinary execution"; "Do not manufacture administrative work solely to demonstrate that administrative requirements were satisfied." | [Decisions and operational history][dh] | Leaves judgement with actors and context. Consistent with Purpose before proxy. |
| K-8 | **Distribution, durable history, current state, reconstruction and assessment of applicability are five different things; a bus or ledger establishes none of the others.** | [Decisions and operational history][dh] | Correctly refuses to assume guarantees from the presence of a mechanism. It then needs to be carried into INV-03 (AR-2). |
| K-9 | **Dependency on a contribution's availability is distinct from dependency on a producer's completion; ordinary ordering dependencies are kept.** | [Work Packages and execution][wp] | A real operational difference: dependent work can start early, or be blocked after "done". |
| K-10 | **Decomposition is distinct from execution arrangement; lanes are optional grouping, not identity, ownership, environment lifetime or retirement authority; isolation is available, not mandatory.** | [Work Packages and execution][wp]; UJ-03, UJ-15 | Unbundles the one construct that recorded experience found carrying four meanings **[H]** ([Independent Lives synthesis][il], as quoted on the Work Packages page). |
| K-11 | **Partial success must be intelligible; refusal is a legitimate outcome; "No distributed transaction, saga or reconciliation daemon is prescribed."** | [Placement and lifetimes][pl]; AC-08.5, AC-17.1 to AC-17.6 | Asks for honesty about effects, not a mechanism that promises atomicity. Feasible under any storage arrangement. |
| K-12 | **Uncertainty about authority is distinct from absence of authority** ("holder", "no one", "not established"). | [Organisational domain][od] | A three-valued answer changes what an agent may do next. Cheap and precise. |
| K-13 | **The second half of desideratum D-16: "guarantees available through particular arrangements remain explicit."** | [Acceptance material][am], D-16; [placement and lifetimes][pl] | The correct general form for every guarantee in the model: relative to an arrangement, and declared. Under-used (AR-2). |
| K-14 | **Outcomes are evidence, not authority (INV-09); unsupported or unauthorised semantics are refused explicitly (INV-06); presentation holds no authoritative state (INV-04); storage arrangement does not change coordination semantics (INV-05).** | [Invariants][inv] | The four solution-layer invariants that are mechanism-neutral and survive the 11 December direction unchanged. |
| K-15 | **The reference is itself under assessment; open questions make findings conditional, not blocked.** | [Reconciliation page][rec] | A healthy epistemic stance. The conditional-findings table there is a compact, usable instrument. |
| K-16 | **Explicit candour about what is not stated.** The pages repeatedly record "not stated", "the defence is thin", "asserted at a level where little could contradict it". | [Work Packages and execution][wp]; [capability and collaboration views][ccv] | The self-criticism is accurate and saved this review time. The problem is that it is recorded and not acted on ([proportion](#proportion-of-the-model)). |

## Distinctions tested

The test is "what would an actor do differently?". The verdicts are **[I]**
throughout; the source of each set is **[O]**.

| Distinction set | Source | Verdict | Reason |
| --- | --- | --- | --- |
| Objective / Undertaking | [Undertakings][uc] | **Keep** | One states an outcome; the other is a pursuit that can end unfulfilled (I-01, UJ-11). |
| Undertaking / coordination arrangement | [Undertakings][uc] | **Keep** | K-1. |
| Mission / Governed Operation (as domain terms) | [Undertakings][uc] | **No operational consequence** | Wayfinder's own words: "Nothing turns on naming the moment it 'became a Mission'"; "none [of the journeys] distinguishes a Mission from a Governed Operation". All four internal reviewers could not tell a single-package human-led Mission from a Governed Operation ([critical review][cr]). |
| Four arrangements A to D | [Undertakings][uc] | **Illustration only** | Declared "illustrative combinations". Harmless as examples; harmful if they recur as columns. They do, in [coordination scenarios](../../architecture/domain/coordination-scenarios.md), "The four arrangements compared". |
| Ten characteristics that "vary independently" | [Undertakings][uc] | **Reduce to about five** | *Durability* and *traceability* are one decision ("what must remain knowable, for how long"). *Planning depth* and *coordination knowledge* both answer "how much is settled beforehand and from where". *Orchestration* against *decomposition* is real (D-22). *Concurrency* against *isolation* is real (UJ-03 against UJ-02). *Administrative formality* is real (D-24). *Coordinating actor* is real. The page itself reads "vary independently" as "not determined by one another", not as "every combination is useful". |
| Work Package / Execution Attempt | [Work Packages][wp] | **Keep** | K-2. Caveat: irreversible work breaks "attempt again" (UK-63, point 3). |
| Work Package / Task | [Undertakings][uc] | **No consequence at this level** | "An activity contributing to a Work Package result" is the performer's own business. Inherited from the earlier "collection of tasks" entry. |
| Responsibility / accountability / allocation / participation / decision authority / actual attempts | [Work Packages][wp] | **Reduce to three questions** | Actors need: *who answers* (accountability), *who may decide or accept* (authority), *who actually did it* (attempt attribution). "Allocation" is the act that sets the first for a piece of work. "Participation" is the fact recorded by the third. "Responsibility" as "who is to see it gets done" is not separable from allocation in any example given, and the word is used in opposite senses on two pages ([critical review][cr]). |
| Six endings (interruption, unsuccessful, abandonment, completion, acceptance, fulfilment) | [Work Packages][wp] | **Keep, add one** | Each changes the next action (retry, rethink, stop, hand over, use, close). Missing: *not accepted*, a result judged unacceptable, and what becomes of the work. |
| Eight "distinctions to preserve" | [Work Packages][wp] | **Keep five, fold three** | The last three duplicate I-02 to I-04. The page spends a table explaining that "the number is a coincidence". |
| Six dependency meanings | [Work Packages][wp] | **Reduce to two** | "Practical grouping to reduce interference" and "relationships arising from a common intended result" are not dependencies: nobody waits on anything. "Availability of a contribution, decision or condition" is one relation with three kinds of object. That leaves *must come after* and *needs X available (substitutable where permitted)*. The research's own reading is "ordering, need for availability and need for validity". |
| Completion / acceptance / incorporation / persistence / publication / retirement / continuing dependency | [Placement and lifetimes][pl] | **Keep four, park two** | Persistence and publication have no invariant, no journey criterion and no example of harm (the page's own comparison table marks both "None"). Keep them as vocabulary. |
| Target / contribution / coordination destination roles | [Placement and lifetimes][pl] | **Keep as optional roles; do not treat as universal** | A real consequence where results are incorporated somewhere. Absent in UJ-05 and UJ-06 (research, selection), where there may be no "target" (AR-9). |
| Five lifetimes (undertaking, environment, contribution, evidence, dependency) | [Placement and lifetimes][pl] | **Keep as caution, not as model** | **[H]** The research that proposed it lists it under "What should not be formalised yet" ([Independent Lives synthesis][il]). |
| Five things about history; five Events responsibilities | [Decisions and operational history][dh] | **Keep one list** | Two overlapping five-item lists with a mapping column between them. The first (direction) is sufficient; "reconstruction" is a use of history, as the page says. |
| Six governance kinds | [Contextual governance][cg] | **Keep** | K-5. |
| Six governance scopes plus role and profile | [Contextual governance][cg] | **Reduce** | No composition rule, so listing six sources changes nothing an actor does (AR-8). "Repository" is a realisation term in a scope position; "Undertaking" is the governed thing. |
| Semantic invariant / candidate guarantee / existing guarantee / hypothesis | [Placement and lifetimes][pl] | **Keep** | Correctly stops a research hypothesis being promoted by adoption. |
| Marks: "Decision (Architect)", "Direction, 11 December 2026", "Approved direction (Architect, 2026-12-11)", "Architect's direction (2026-12-11)", "Agreed design direction…", "Candidate", "Supported consequence", "Candidate interpretation", "Proposed here" | [Reconciliation page][rec] | **Reduce to three** | Decided, direction, proposal. A reader does nothing differently between four flavours of same-day Architect statement. |

## What warrants refinement

Each challenge gives evidence, rationale, consequences, at least one
alternative with its trade-offs, and its type: *(a)* resolvable by evidence
or *(b)* an Architect judgement.

| Id | Challenge | Type |
| --- | --- | --- |
| AR-1 | The solution-space layer prescribes a mechanism the problem-space direction no longer supports | (b); (a) in part |
| AR-2 | Guarantees that cannot be established under Wayfinder's own collaboration arrangements | (b) mostly; (a) for two parts |
| AR-3 | Distinctions with no operational consequence | (b) |
| AR-4 | The domain decomposition and the central concepts do not line up | (b), informed by (a) |
| AR-5 | "Events" combines responsibilities of different purpose and lifetime, and is given a dispatch role | (b); (a) in part |
| AR-6 | Charter combines responsibilities with incompatible authority and lifetime | (b) |
| AR-7 | No one answers above the Work Package; acceptance under self-performance is unstated | (b) |
| AR-8 | Governance scopes: six sources, no composition, one realisation term | (b) |
| AR-9 | Historical assumptions reproduced in generalised form | mostly (b); (a) in part |
| AR-10 | The Work Package equivalence proposition constrains nothing as stated | (b); (a) in part |

### AR-1. The solution-space layer prescribes a mechanism that the problem-space direction no longer supports

**Evidence [O].**

- "The Mission Engine interprets configuration-defined state machines.
  Mission lifecycles and work-package lifecycles are both configuration."
  ([Coordination semantics][cs].)
- "The state machine requests execution through Events and waits *logically*
  for a correlated outcome before it acknowledges that a transition is
  valid." (The same page; confirmed 2026-11-29.)
- INV-02: "Lifecycle definitions, transition requirements, guards and assets
  that apply to a Mission come from Charter." INV-03: "Mission progression
  is derivable from the authoritative event record. Every other view is
  reconstructed from it." INV-08: "A child Mission fulfils a work package…"
  ([Invariants][inv].) QA-06: "pending progression is recovered from
  authoritative events." QA-08: "Missions compose recursively through one
  mechanism." ([Quality attributes][qa].)
- Against this, 11 December: an Undertaking is "independent of coordination
  arrangement, Mission Type, workflow…"; Mission Types are "not mandatory
  prerequisites"; "the illustrative progression of to do, doing and done is
  not a proposed replacement state machine"; "A bus or ledger does not
  establish completeness or authoritative reconstruction"; "Do not prescribe
  event sourcing".
- Wayfinder records the collision as a "Tension" and leaves it: "If a
  lifecycle comes from a Mission Type, a directly invoked package has no
  Mission Type to supply one." ([Work Packages and execution][wp].) INV-03
  "is not edited". The canvas "predates Undertaking"
  ([architecture overview][arch], "Semantic boundaries").
- The collaboration catalogue records "Do not assume all information
  exchanges require asynchronous events" (quoted on the
  [capability and collaboration views][ccv]), while the logical architecture
  says Events "records authoritative progression and mediates
  execution requests and outcomes" ([logical architecture][la]).

**Rationale [I].** A configurable state-machine interpreter, event-mediated
dispatch and event-derived state are *mechanisms*. They fit one corner of
the 11 December space well: recipe-informed coordination of work that
warrants durable, replayable history. They fit direct invocation, human-led
coordination and jointly held work poorly, and the same direction says those
must be first-class. The seven responsibilities also carry the historical
nouns (Mission Engine, Mission Type) as structure, not as labels.

**Consequences.** (i) An assessor has two targets and will get opposite
verdicts on the same implementation feature. State derived from an event log
is "required" by INV-03 and "not to be assumed" by the direction. (ii)
[ADR-0004][adr4] obliges Core to adapt toward Events and Charter contracts
that the earlier layer shapes and that are not yet described. (iii) The
engine-centric layer would make *every* piece of work pay for lifecycle
definition and event mediation, contradicting D-01 and AC-01.4.

**Alternatives.**

1. *Demote.* Mark the solution-space pages as "one candidate realisation for
   recipe-informed, durably recorded coordination" and re-derive the logical
   responsibilities from the 19 capability rows. Trade-off: loses the
   confirmed "generic governed mission engine" framing of 29 November, and
   needs an Architect statement that 11 December supersedes it where they
   differ.
2. *Layer.* Keep the interpreter as an optional capability ("follow a recipe
   mechanically") used by some arrangements. State a small
   arrangement-independent floor for work (K-2, completion distinct from
   acceptance, result attribution) that needs no lifecycle definition.
   Trade-off: two ways to progress work must be shown to mean the same where
   they overlap (UK-55).
3. *Status quo with a banner.* Keep both and rely on UK-09, UK-10 and UK-03.
   Trade-off: cheapest, and it leaves the assessment conditional on the most
   consequential architectural choice.

**Type.** (b): an Architect judgement on which layer leads. (a): evidence
can show whether a lifecycle-free floor already exists in practice for
directly invoked work.

### AR-2. Guarantees that cannot be established under Wayfinder's own collaboration arrangements

#### AR-2a. History sufficiency and completeness

**Evidence [O].** INV-03, and QA-05 ("Work and Mission records are never
silently lost, corrupted or contradicted"). Placement roles "may coincide
physically or be distributed across different locations and mechanisms"
([placement and lifetimes][pl]). AC-13.1: "Coordination records may reside
independently of product artefacts". UJ-17: "a contribution persists but its
associated coordination update fails". "No distributed transaction, saga or
reconciliation daemon is prescribed". "A transition can be legitimate and
unrecorded" ([decisions and operational history][dh]). In direct invocation,
attempt and progression facts reach Events only "Where the work warrants it"
([capability and collaboration views][ccv]).

**Rationale [I].** With two independently failing destinations and no atomic
commit across them, the coordination record and the contribution *will*
diverge. With proportionate recording, some legitimate transitions leave no
record by design. A record cannot know what was never written to it. So
"every other view is reconstructed from it" (sufficiency) and self-detected
gaps are unattainable in principle, not merely unverified. Wayfinder sees
the first half ("Partial success is the plain case of history and state
coming apart") but leaves INV-03 standing.

**Feasible form.** Precedence for recorded facts. Divergence detectable *on
comparison with the contribution itself*, the only other witness.
Recordedness as an obligation that governance may impose per context.

**Alternative.** Require coordination records and contributions to be
co-located, so that one commit covers both. That restores atomicity at the
cost of D-19 and UJ-13 (review signal) and D-15. **[?]** This is the trade
the existing branch-based arrangement appears to have been making.

**Type.** (b). The infeasibility argument itself is logic, not evidence.

#### AR-2b. Continuity of required availability across independent lifetimes

**Evidence [O].** "The intended guarantee is continuity of required
availability" ([placement and lifetimes][pl]). AC-07.1: "Outstanding needs
are considered before resource retirement". AC-07.5: "Unresolved
preservation obligations prevent unsafe retirement". Dependencies "may cross
undertakings" ([Work Packages and execution][wp]). Who owes it: "Not
stated"; "how a need comes to be known is not stated"
([placement and lifetimes][pl]). **[H]** The research that originated it
lists it under "What should not be formalised yet… as a concern of the
domain with an owner" ([Independent Lives synthesis][il]).

**Rationale [I].** Whoever retires a resource can only honour needs it can
see. Independent lifetimes, plus cross-undertaking dependency, plus "no
record required", mean that needs are in general invisible to the retirer.
AC-07.5 presupposes that preservation obligations can be enumerated at the
moment of retirement.

**Feasible form.** "Declared needs are honoured or explicitly renegotiated
before retirement; undeclared needs are unprotected; retirement is reported
so that a dependent can find out."

**Alternative.** Make contributions self-sufficient on production (copy out
or publish at completion), so that retiring an environment never threatens
them. Simpler; shifts cost to every producer; may not suit large or mutable
contributions.

**Type.** (a): evidence can show which needs were in fact declared in past
incidents. (b): who owes it.

#### AR-2c. "Participants can establish which expectations apply" (AC-12.1)

**Evidence [O].** Six contributing contexts, "not an order of precedence"
([contextual governance][cg]). Composition between scopes has "no rule now"
(UK-23, as summarised on the [reconciliation page][rec]). External scopes
are absent (UK-61).

**Rationale [I].** Where two contexts conflict, "which apply" has no answer
a participant can derive. The guarantee holds only when contexts agree.

**Feasible form.** Conflict is itself an answer ("not established"), to be
referred. This is the K-12 pattern applied to governance.

**Type.** (b).

#### AR-2d. No silent duplicate or overwrite on retry (AC-17.4, I-08) across arbitrary storage

**Rationale [I].** Achievable only where the destination can detect prior
effect or concurrent change. Under UJ-14 ("suitable existing storage") that
capability may be absent. K-13 already supplies the fix: the guarantee is
relative to an arrangement and must be declared per arrangement (AC-15.5).
Wayfinder has the ingredients but states the criterion unconditionally.

**Type.** (a), per storage arrangement.

#### Consequence of AR-2 as a whole

**[I]** If these are assessed as stated, every realisation fails them, and
the failure will be attributed to the realisation and not to the criterion.

### AR-3. Distinctions with no operational consequence

**Evidence and rationale.** See [distinctions tested](#distinctions-tested).

**Consequence [I].** Each surplus distinction generates open questions.
UK-01, UK-02, UK-21 and UK-27 all follow from treating arrangement names as
kinds, which is the domain reviewer's point in the [critical review][cr].
None was probed by the operational line. Each should be probed by a future assessment as if something depended on it.

**Alternative.** The practice reviewer's vocabulary: Objective, Undertaking,
Work Package, Result, Recipe, with coordination as an ordinary word
qualified by adjectives ([critical review][cr]). Trade-off: "Mission"
survives in product and component names and would need to be declared a
presentation term (option (c) of UK-01).

**Type.** (b). The constraint "do not infer governance obligations from the
names" is, in effect, a decision that the names carry no architectural
weight. The model can follow it through.

### AR-4. The domain decomposition and the central concepts do not line up

**Evidence [O].** UCap-01 "Establish an Undertaking": domain "Not stated".
Four capabilities are "Not placed by the sources". Placement resolution sits
in work context only "by reading". "Retiring resources and recovering from
failure have no row". "No interaction is listed for stating a dependency or
learning that a contribution is no longer available". The page calls this "a
finding about the domain model" and leaves it "for the assessment" (UK-67).
All of these are on the [capability and collaboration views][ccv]. The four
older concerns' "relationships to the four boxes above are not yet
elaborated" ([domain overview][dom], structural view). The placement page
(79 KB) sits outside any domain; work context, its nominal home, is 9.8 KB.

**Rationale [I].** The 7 December picture divides by *who steers*:
strategic, operational, organisational, Charter. The 11 December direction
is mostly about *what happens to work and its results*: attempts,
contributions, incorporation, availability, retirement, records. The second
subject has no home in the first picture. Leaving the question to an
assessment of existing software invites the implementation anchoring that
the handbook warns against ([design from the problem][dfp], habit 5).

**Alternative decomposition [Rec], for discussion.** Group by
responsibilities that differ in purpose, authority and lifetime.

| Concern | Holds | Authority | Lifetime |
| --- | --- | --- | --- |
| Intent and commitment | Objective, Undertaking, fulfilment, ending | Whoever establishes or answers | The pursuit |
| Work coordination | Work Packages, allocation or offer, ordering and needs, adaptation | Coordinator within delegation | The arrangement |
| Performance | Attempts, results, findings, refusal | The performer | One occasion |
| Custody of results | Contributions, availability, incorporation, placement, retirement | Whoever holds the destination | Outlives all of the above |
| Operational record | What was told, what was kept, what is the case now | Whoever must be able to give an account | Set by governance |
| Applicable expectations | What binds and advises, and what kind of authority is required | Whoever adopts governance | Slow |
| Authority | Who holds which decision rights | The organisation | Slow |

Trade-offs: "custody of results" and "operational record" become nameable,
which makes it easier to mistake them for components (Wayfinder's stated
fear). Strategic coordination shrinks to an external collaborator of "intent
and commitment". Benefit: the incident-bearing concerns get an owner-shaped
place, and the lifetime mismatch (results outlive arrangements) is visible
in the structure.

**Type.** (b), informed by (a).

### AR-5. "Events" combines responsibilities with different purpose and lifetime, and is given a dispatch role

**Evidence [O].** Events "Provides the authoritative event history,
communication contracts, projections and state readouts" and "mediates
execution requests and outcomes" ([logical architecture][la]). The
collaboration view admits "Events as a participant is the riskiest word on
the page… It stands for up to four separable responsibilities"
([capability and collaboration views][ccv]). Open decision D-16 ("what
messaging means within Events") is open.

**Rationale [I].** Four things differ in every dimension that matters for a
contract: notification (best-effort, ephemeral, many readers); durable
record (retention set by governance; an account-giver's concern);
current-state answer (derived, replaceable); and work dispatch (a command
channel with delivery and exclusion requirements). Bundling dispatch with
history is what makes INV-03 look attainable: if all requests pass through
the log, the log is complete. Remove mandatory mediation, as direct
invocation does, and completeness goes with it (AR-2a).

**Alternative.** Treat "request work, report result" as a direct
collaboration between coordinator and performer, as UC-06 and UC-11 already
draw it. Treat recording as a separate obligation, scaled by governance, of
whoever must later account. Trade-off: loses the uniform recovery story of
QA-06; gains proportionality and removes a single point that every
interaction must traverse.

**Type.** (b) for the split. (a) for what existing event handling actually
guarantees.

### AR-6. Charter combines responsibilities with incompatible authority and lifetime

**Evidence [O].** Charter "Defines the applicable governance, doctrine,
mission types, lifecycle definitions, guards and executable assets"
([logical architecture][la]). The Charter domain box lists "Ways of working
· Work definitions · Applicable governance" ([domain overview][dom]).
UCap-18 places "holding and offering a Mission Type" in Charter. The
catalogue gives Charter interview definitions, candidate Charters, approach
recommendations, tension explanations and reassessment notices (X-36 to
X-40), besides applicable guidance (X-16) and definition revision (X-17).
"Mission Types represent reusable coordination knowledge, not mandatory
prerequisites… Whether a Mission Type is available, recommended or required
in a context is a matter of applicable governance"
([undertakings and coordination][uc]). Open decisions D-07 ("definition
revision binding") and D-13 ("authority over the Active Charter") are open.

**Limit.** This line read the
[Charter domain](../../architecture/domain/charter-domain.md) page by
outline only. The challenge rests on the logical architecture's one-row
description of Charter and on the catalogue rows. It may already be answered
on the Charter domain page.

**Rationale [I].** Four different things: (i) binding governance, adopted by
an authority, slow, where breach matters; (ii) reusable recipes, advisory
know-how evolved by practitioners through the "learning loop", fast; (iii)
executable guards and assets, which are code, versioned and tested; (iv)
selection advice, a service. The 11 December sentence quoted above already
separates (i) from (ii): governance *refers to* a recipe. Keeping them in
one responsibility couples recipe evolution to governance activation
authority. It also creates the D-07 problem (what a revised lifecycle means
for work in flight) for content that is merely advisory.

**Alternative.** A "coordination knowledge" library (recipes, practices)
distinct from "applicable governance", with governance able to recommend or
require an entry. Trade-off: contradicts the confirmation of 2026-11-29 that
lifecycles are "defined in Charter's Mission types", and gives two
distribution paths where there is one pack mechanism. In exchange,
governance stays small and recipes can evolve without an approval act.

**Type.** (b).

### AR-7. No one answers above the Work Package, and acceptance under self-performance is unstated

**Evidence [O].** "Neither names a party who answers for an Undertaking as a
whole" ([reconciliation page][rec]). Who may accept a result: "Not stated"
for both direct and coordinated work ([Work Packages and execution][wp]).
The kind of UC-19 is "Not settled"
([capability and collaboration views][ccv]). UK-57 ends "No recommendation."

**Rationale [I].** The model leaves judgement with actors, correctly. But
judgement without an answerable party is discretion without accountability.
Under autonomous dispatch (arrangement C), delegation chains form. I-07
forbids inferring authority from capability, but nothing says where
authority *does* come from in a given undertaking. This line concurs with
the governance reviewer.

**Alternative (assumed in this review).** A default rule: the establisher
answers; delegation does not move answerability; acceptance is the
requester's unless governance places it elsewhere; the chain ends at a human
(INV-12 already implies the last). Trade-off: the practice reviewer notes
that in volunteer or emergent work commitment "cannot be dated". The rule
then yields "not established", which K-12 already makes a legitimate answer.

**Type.** (b).

### AR-8. Governance scopes: six sources, no composition, and one realisation term

**Evidence [O].** The scopes are on [contextual governance][cg].
"Repository… Whether repository is a scope of the domain or a term of one
realisation is open" (UK-61). "Undertaking as a scope" has four open
sub-questions. UK-60 lists six failure paths, each open, "No
recommendation".

**Rationale [I].** A list of sources without a rule for disagreement gives
an actor nothing to act on. With every failure path open, governance is
specified only for the case where it works. "Repository" as a scope
reproduces a Git-shaped assumption in the problem domain.

**Alternative.** Two layers only. *Standing governance*: any number of
sources, adopted by an authority, applicable by context. *Terms of the
undertaking*: set by the establisher, able to select and tighten within
standing governance, not able to relax it. Disagreement between standing
sources is "not established" and is referred. Derogation only by, or under,
whoever made the expectation binding. Trade-off: these are the governance
reviewer's "statements of principle", and Wayfinder records the worry that
they could be read as "new mandatory governance mechanisms"
([UK-60][uk60], "Positions"). They are rules of meaning, not mechanisms.

**Type.** (b).

### AR-9. Historical assumptions reproduced in generalised form

| Assumption | Evidence [O] | Assessment [I] |
| --- | --- | --- |
| **Mission as structure** | Mission Engine, Mission Type, the Mission Coordination canvas, "Mission progression" (INV-03), "A child Mission fulfils a work package" (INV-08), QA-08. The capability table's "Across arrangements" column still speaks of "Mission allocation" ([Work Packages and execution][wp]). | The 11 December direction demotes Mission to a name; the structure still stands on it. Recursion in particular should be restated on Undertaking and Work Package (UK-06, open). Not justified, only not yet revisited. |
| **Git-shaped placement** | The three roles are traced to Core's "three *branch* destinations, lane, coordination and target"; generalising them is "new design intent, not lost intent" ([placement and lifetimes][pl]). | Honest about its lineage. Works for work that is incorporated into a shared product. For research, procurement or selection (UJ-05, UJ-06), "target" and "incorporation" may have no referent. Treat as optional roles of one family of arrangements. |
| **Product-feature criteria in journey form** | UJ-13 (separate product and coordination records); UJ-16 ("Automated relocation and historical storage migration are not required capabilities"); UJ-17 (contribution persists, coordination update fails). | These are acceptance criteria for a specific placement feature, expressed as domain journeys. They are useful for assessing that feature. They should not be read as evidence that the *domain* has three destinations. |
| **Lane** | Retained as "optional grouping of sequential work" ([Work Packages and execution][wp]). | Correctly demoted (K-10). Whether a problem-domain page needs the word at all is doubtful; "sequence" would do. Minor. |
| **Work Package as pushed to one actor** | First commission: "allocated to a responsible actor"; relaxed the same day ([Work Packages and execution][wp]). UC-06 still reads "This intended work is now yours to answer for". | Half-revised. Offered and jointly held work (UJ-03) remain open (UK-64). |
| **Review cycle** | Not reproduced as a domain concept; acceptance replaces it. | Good. But the path of *rework after non-acceptance* that review cycles served is now missing ([omissions](#omissions-against-recorded-experience)). |
| **Event log as authority** | INV-03, QA-06. | See AR-1 and AR-2a. |
| **Nine-state lifecycle** | "a reference configuration, not engine vocabulary" ([coordination semantics][cs]). | Correctly demoted. |

**Type.** Mostly (b). The Git-shaped claims are (a): testable against UJ-05,
UJ-06 and UJ-14.

### AR-10. The Work Package equivalence proposition constrains nothing as stated

**Evidence [O].** "Most cells read *not stated*. The proposition is so far
asserted at a level where little could contradict it."
([Work Packages and execution][wp].) "'Intended the same' appears in ten
rows and is verified nowhere" ([capability and collaboration views][ccv]).

**Rationale [I].** As a slogan it will be either trivially confirmed or
trivially refuted by an assessment, depending on which properties the
assessor picks.

**Alternative (assumed here).** Claim equivalence only for intrinsic
properties; let arrangements own relational ones. Trade-off: "direct
operation equivalence" becomes a narrower claim than the first commission's
"share the same underlying work execution semantics".

**Type.** (b) for which properties. (a) for whether they hold.

## Proportion of the model

### Measured

**[X]** Counts at the pin
([how the figures were obtained](#how-the-figures-were-obtained)).

| Measure | Value |
| --- | --- |
| `docs/architecture/` | 44 Markdown files, 1.52 MB |
| `docs/architecture/domain/` | 29 files, 1.37 MB |
| Reconciliation page | 348 KB, 3,602 lines |
| Critical review page | 100 KB |
| `docs/context/` (sources, glossary, methodology) | 55 files, 0.76 MB; glossary 94 KB |
| `docs/plans/` | 23 files, 0.37 MB |
| UK questions | 70 distinct, 1,409 mentions |
| DA questions / D open decisions / C rulings | 33 / 16 / 25 |
| UKR discrepancy entries | 63 |
| X catalogue rows / UC / UCap | 50 / 21 / 19 |
| INV / QA / AS registers | 13 / 13 / 10 |
| Acceptance material | 27 desiderata, 8 invariants, 17 journeys, 85 criteria |
| "Proposed here" in `docs/architecture/` | 207 occurrences |
| "not stated" in `docs/architecture/domain/` | 96 occurrences |
| Accepted decisions about the problem domain | 0 ADRs; 1 Architect decision (Undertaking) |

### The guidance being applied

**[O]** "Retain explanatory knowledge where useful, but avoid introducing
entities, lifecycle mechanisms or governance machinery solely to achieve
conceptual completeness" ([modelling restraint][mr]). "Do not… introduce
additional administrative requirements" ([acceptance material][am],
instruction). "do not expand the scenario catalogue merely to achieve
complete coverage" (quoted on the [reconciliation page][rec]). And the
engineering directive Purpose before proxy.

### Assessment

**[I]** The documentation avoids introducing software entities. It
introduces *documentary* ones in their place: identifiers, registers, marks,
cross-reference tables and tables that compare lists. These are proxies for
rigour. Specific instances:

- **The same content in three or four forms.** Capabilities: seed
  capabilities per domain
  ([capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md))
  and UCap-01 to UCap-19. Interactions: 50 catalogue rows, eight principal
  interactions, 21 UC rows, plus Charter's collaboration contracts.
  Scenarios: AS-01 to AS-10, cross-domain scenarios, twelve Charter
  scenarios, N1 to N9, UJ-01 to UJ-17. "Guarantees to establish" on three
  pages, repeated as a UCap column, repeated as acceptance criteria, each
  list stating that it "is not a second set and adds nothing".
- **Tables whose subject is other tables.** "These eight and the eight
  candidate invariants are different lists. The number is a coincidence."
  ([Work Packages and execution][wp].) The same exercise appears on
  [placement and lifetimes][pl] and on
  [decisions and operational history][dh]. The [reconciliation page][rec]
  has a table comparing the arrows of two versions of one diagram.
- **A current page carrying its own archaeology.** The reconciliation page's
  current understanding is about 80 lines. The remaining 3,500 are question
  register and "record of the first pass".
- **Closed or non-architectural items kept on an architectural worklist.**
  UK-52 and UK-12 ("Closed"); UK-40 to UK-51 (twelve questions on the
  methodology).
- **Four registers of open questions** (UK, DA, D, C) with "the same as,
  does not replace" cross-references.
- **Pages that mostly quote and decline.** Large stretches have the form:
  quotation; "a reading, proposed here"; "Open (UK-nn)"; "No
  recommendation". The hedging is honest. The result is that the reader must
  reconstruct the model from quotations.

**[H]** Wayfinder's own research records this tendency in its own production
process: "Proceduralisation — Recent — one or two demonstrated… Draft
planning pages of 2026-12-01 turned open questions into preconditions and
sign-offs in five places"; and "a coordination model commissioned by the
coordinating agent went beyond its sources: a 560-line page, edits to eleven
other pages and fifteen proposals" ([architectural coherence synthesis][ac],
section 1). **[I]** The 11 December material is larger than what that review
found excessive.

**Consequence [I].** The practical risk is not wasted words. It is (i) that
an assessor or an implementing agent treats registers as requirements, which
is the worry the [capability and collaboration views][ccv] page records
itself; (ii) that the cost of changing any concept is now hundreds of
cross-references (UK identifiers are cited 1,409 times); and (iii) that
provenance fidelity substitutes for deciding.

### Which open questions matter

The test: would any actor, or any assessment finding, change pending the
answer?

**Questions that look unnecessary now [I].** UK-01 and UK-02 (definitions of
names that carry no obligation); UK-54; UK-33; UK-70 and UK-08 (vocabulary);
UK-21 and UK-22 (the decision already lets authorised actors amend an
Undertaking or establish another); UK-07; UK-59 (where a deadline sits);
UK-39; UK-69; UK-37; UK-28 ("authority" against "authorisation"); UK-40 to
UK-51; DA-13 (meaning of dashed lines); open decision D-16.

**Questions that are consequential [I]**, about nine of seventy:

| Question | Subject |
| --- | --- |
| UK-57 | Who answers |
| UK-10 | Which sense of "authoritative" |
| UK-68 with UK-11 | Obligor and release condition |
| UK-55 with UK-09 | The arrangement-independent floor |
| UK-60 with UK-36 and UK-66 | Silence, refusal, conflict |
| UK-65 | Self-acceptance |
| UK-15 | Whose act incorporation is |
| UK-63 | Concurrent attempts, irreversible work |
| UK-67 | A home for record and custody |

**[Rec]** A reference that an assessment can use would fit on one page: the
decision; the ten direction rows; I-01 to I-08; a floor for work (K-2,
completion distinct from acceptance, attribution); the five
[interpretations](#interpretations-assumed-for-the-open-topics) stated as
choices; and the nine consequential questions.

## Evaluation against the ten criteria

| # | Criterion | Verdict [I] | Basis |
| --- | --- | --- | --- |
| 1 | Represents actual problem domains, not reorganised implementation concepts | **Partly.** The 11 December concepts do. The seven logical responsibilities, the canvas, INV-01 to INV-08 and the placement roles are reorganised implementation concepts. | K-1 to K-12; AR-1, AR-9 |
| 2 | Assigns responsibilities coherently at an appropriate abstraction level | **Not yet.** The split between Charter, organisation and coordination is coherent. Four capabilities and the Undertaking itself are unplaced. No guarantee has an obligor. | K-6; AR-4, AR-7 |
| 3 | Meaningful boundaries without unnecessary fragmentation | **Mixed.** Too few boundaries where lifetime differs (custody of results; the four roles of Events; the four contents of Charter). Too many distinctions where nothing differs. | AR-3, AR-5, AR-6 |
| 4 | Enables independent evolution and useful composition | **Intended, not shown.** D-12 is the right test ("which can be had alone"). The solution layer couples every arrangement to lifecycle definition and event mediation. | [Capability and collaboration views][ccv]; AR-1 |
| 5 | Preserves necessary guarantees across collaborations | **No.** Invariants forbid inferences but bind no one. Three guarantees are unattainable as worded. | AR-2 |
| 6 | Accommodates simple and elaborate undertakings proportionately | **In principle yes** (K-1, K-7, UJ-01). **In the solution layer no.** The practice reviewer's objection stands: "The model does not collapse in the small case; it only promises not to make anyone fill it in." | [Critical review][cr] |
| 7 | Leaves appropriate judgement with actors | **Yes, to a fault.** Discretion is preserved everywhere. Answerability for its use is not stated. | K-5, K-7; AR-7 |
| 8 | Avoids prescribing unnecessary implementation mechanisms | **Problem space yes** (repeated, explicit guardrails). **Solution space no** (state-machine interpreter, event-mediated execution, event-derived state). | AR-1 |
| 9 | Accounts for legitimate operational variation and failure | **Variation yes; failure mostly open.** Interruption, partial success and refusal of an operation have criteria. Refusal by an actor, unanswered referral, scope conflict, non-acceptance and concurrent attempts are open. | K-11; UK-60, UK-36, UK-63, UK-66 |
| 10 | Omits what experience shows is necessary | **Yes, several.** | [Omissions](#omissions-against-recorded-experience) |

## Omissions against recorded experience

Quotations marked **[H]** are from the [Independent Lives synthesis][il]
unless another page is named.

| Omission | Recorded experience | Wayfinder's coverage [O] | Assessment [I] |
| --- | --- | --- | --- |
| **Boundary between Undertakings sharing a place** | **[H]** "work on one Mission changed the records of another… No report examined what [the pages] say about two undertakings that share a place where records are kept" | A Project "provides a context"; nothing on ownership of records between Undertakings. The guarantees reviewer flags "several Undertakings in a Project with no boundary" ([critical review][cr]). | A necessary relationship, absent. The research cautions that it rests on one implementation. At minimum the reference should say whose records a coordination destination holds. |
| **Concurrent writers during incorporation** | **[H]** "#7300 and #7940 need a second writer while a landing runs… These failures need no entanglement" | I-08, D-08 and UJ-08 state the outcome wanted. "No interaction covers integration" was the research's finding, and the actor of UC-20 is still "Whoever incorporates". | Outcome stated, responsibility absent. This is a consistency limit, not a modelling gap. The reference should say so and make the guarantee relative to the arrangement (AR-2d). |
| **Retirement and recovery** | **[H]** The incident family that the lifetime hypothesis does explain | "No capability and no interaction is listed" ([capability and collaboration views][ccv]) | The area with the most evidence has the least model. |
| **Stating and withdrawing a need** | **[H]** "No statement of who keeps required things available was found" | "No interaction is listed for stating a dependency" ([capability and collaboration views][ccv]) | A prerequisite for the feasible form of AR-2b. |
| **Non-acceptance and rework** | Implicit in any review practice; the earlier model had it as lifecycle states | The six endings have no "not accepted". **[X]** "Rework" appears only on Charter-scenario and governance-change pages. | A result judged unacceptable is the commonest non-happy path in practice. Whether it is a further attempt on the same Work Package, a changed Work Package or a new one is unstated. |
| **Concurrent attempts and exclusion; what a presumed-dead attempt may still do** | Agent sessions that resume after reassignment | UK-63, open, "No recommendation" | Needed before "several attempts serve one package" is safe. |
| **Irreversible work** | Raised by three internal reviewers | UK-63, point 3 | The attempt-and-retry model silently assumes repeatability. Proportion follows reversibility and stakes, not size (the practice reviewer's fourth point). |
| **How a directly invoked actor learns what binds** | "The lightest arrangement has the least room to carry governance" ([contextual governance][cg]) | UK-26, open | The most frequent path (direct invocation of an agent by a person) has the least-specified governance delivery. |
| **Guarantees stated *before* incidents** | **[H]** "Most violated guarantees were not stated before the incident; two were stated non-guarantees" | "existing supported upgrade, integrity and recovery guarantees" stay binding, but "which guarantees are meant is not recorded" ([placement and lifetimes][pl]) | The reference inherits an unnamed set of binding guarantees. An inventory of what is actually promised today is a precondition for "preserve the guarantees". |
| **Orientation of the acting agent** (where am I, which Undertaking, what applies) | **[H]** The architectural-coherence stream on agent behaviour ([synthesis][ac]) | Work context: "Make what the work needs findable"; AC-13.3, AC-16.2, AC-16.3 | Present as criteria, thin as model. Adequate for now. |

**Not omitted, contrary to what one might expect [I]:** non-software work
(UJ-05, UJ-06 and UJ-14 are genuine counter-probes); operator experience
(QA-11 to QA-13); refusal as a first-class outcome; deliberate human
friction (INV-12).

## What is on other pages

**Capabilities and collaboration contracts.** This line listed forty
capabilities and collaboration contracts that Wayfinder intends, with the
guarantee each is meant to carry, for later comparison. None names an
obligor. The list is not repeated here. The comparison with what exists is
on the [capability assessment](./capability-assessment.md).

**Journeys that would best reveal boundary problems or guarantee limits
[I].** A shortlist, for whoever tests the reference against an
implementation.

| Journey | Why it is revealing |
| --- | --- |
| **UJ-17** Partial success across destinations | The sharpest probe of AR-2a: two destinations, one operation, no atomicity. Shows whether "authoritative history" means precedence, sufficiency or gap detection, and who notices the gap. |
| **UJ-07** Continued work after resource retirement | Tests AR-2b: can the retirer know outstanding needs? Separates retirement authority from acceptance authority (AC-07.3). The incident-bearing journey. |
| **UJ-08** Interrupted incorporation and concurrent modification | Tests non-interference (I-08) under a second writer. Reveals whose act incorporation is (UK-15) and whether refusal is honest (AC-08.5). |
| **UJ-01** A simple individual undertaking | The D-01 control. Reveals what the solution layer forces on the smallest case, and whether Undertaking, Work Package and attempt can all be established by one act. |
| **UJ-03** Collaborative work in a shared environment | Counter-example to one actor per package and to isolation as default. Reveals allocation cardinality (UK-64) and concurrent attempts (UK-63). |
| **UJ-10** Asynchronous decision referral | Crosses Charter, organisation and coordination. Reveals the answerability gap (AR-7) and the unanswered-referral path (UK-36). |
| **UJ-14** Coordination without version-control infrastructure | Tests whether placement roles, incorporation and the event-record assumptions are domain concepts or Git concepts (AR-9), and whether guarantees are stated per storage arrangement (K-13). |

Runners-up: **UJ-12** (changed expectations in flight; governance
versioning, D-07) and **UJ-05** (contradictory findings; no target, no
incorporation).

## Bearing on the two working hypotheses

From this line's sources only. Neither hypothesis can be settled from
Wayfinder alone; the other lines carry the evidence from the
implementations ([executive debrief](./README.md)).

**Hypothesis 1: substantial capital exists, obscured by entanglement.**

- *Corroborating* **[H]**. The Independent Lives research read Core as
  already keeping six pairs of lifetimes apart, and as already holding
  several of the distinctions Wayfinder now names: outcome as evidence;
  approval distinct from integration; claiming separate from workspace
  creation ([Independent Lives synthesis][il]).
- *Contrary* **[H]**. "Most violated guarantees were not stated before the
  incident". Two of three incident families are explained by an ownership
  boundary and by concurrent writers, and "need no entanglement". The
  "indivisible package" diagnosis is "relayed and not verified here"
  ([capability and collaboration views][ccv]).
- *Alternative explanation* **[I]**. Part of what looks like entanglement is
  the price of a guarantee: co-locating records and product gives
  single-commit atomicity (AR-2a). Unbundling would then remove a guarantee,
  not merely an obstruction.

**Hypothesis 2: Wayfinder's direction and the remediation work may
converge.**

- *Corroborating* **[O]**. D-01; D-12; "preserve the intended guarantees
  rather than reproduce the existing recovery machinery" (UJ-08); "no saga
  or reconciliation daemon"; AC-16.5 (no migration machinery required); and
  modelling restraint. All point toward fewer mandatory mechanisms.
- *Contrary* **[O][I]**. The solution-space layer points the other way. A
  generic interpreter, event-mediated execution and event-derived state are
  *more* general machinery than a bounded simplification would aim at
  (AR-1). [ADR-0004][adr4] fixes the direction of adaptation toward
  contracts not yet described. With about nine consequential questions open,
  there is not yet a stable target for anything to converge on. Convergence
  could be claimed with either layer and mean opposite things.

The relationship to the remediation work is examined on its own page
([remediation relationship](./remediation-relationship.md)).

## Limits

- This line did not read the other repositories or
  [Operation Switchyard](../operation-switchyard.md). Nothing here says what
  any implementation does. Every statement about Core is relayed **[H]**
  from Wayfinder research pages dated before the pin, and may no longer
  hold.
- These pages were read by outline or not at all: the
  [Charter domain](../../architecture/domain/charter-domain.md),
  [Charter collaboration](../../architecture/domain/charter-collaboration.md),
  [Charter scenarios](../../architecture/domain/charter-scenarios.md),
  [interaction semantics](../../architecture/domain/interaction-semantics.md),
  [capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md),
  [coordination scenarios](../../architecture/domain/coordination-scenarios.md),
  the [organisational domain][od] (beyond one section), the
  [chain of accountability](../../architecture/domain/chain-of-accountability.md),
  the [glossary](../../context/glossary.md) and `docs/plans/`. AR-6 in
  particular may already be answered on the Charter domain page.
- Of the 70 UK entries, six were read in full. The sort into "unnecessary"
  and "consequential" uses the worklist table and the entry titles for the
  rest, and may misjudge individual entries.
- The feasibility arguments in AR-2 are reasoning from Wayfinder's own
  stated arrangements. They are not tested. AR-2a assumes that no atomic
  mechanism across destinations is available; where destinations coincide,
  the argument does not apply.
- This line shares commissioning context with the other lines and with
  Wayfinder's own critical review, whose four reviewers were agent sessions
  under one coordinator ([reconciliation page][rec]). Agreement with them is
  not independent corroboration.
- The proportion finding is a judgement about fitness for use as an
  assessment reference. The provenance apparatus may serve other purposes,
  such as auditability of how the direction was reached, which this line did
  not weigh.

## How the figures were obtained

The **[X]** figures were counted in the `docs/` directory of Wayfinder at
`a9d6475`.

- **Files and bytes per directory.** A count of `*.md` files and of their
  concatenated bytes, for `architecture` (44; 1,515,396),
  `architecture/domain` (29; 1,365,665), `context` (55; 764,756) and `plans`
  (23; 370,738).
- **Identifiers.** Matches of the pattern `\bUK-[0-9]+\b` across
  `architecture`, `plans`, `context` and `handbook`, distinct and total:
  70 and 1,409. The same pattern for the others, as distinct and total:
  UKR 63 and 196; DA 33 and 282; UCap 19 and 58; UC 21 and 111; X 50 and
  409; INV 13 and 273; QA 13 and 161; AS 10 and 91; AC-nn.n 85 and 354;
  C 25 and 180.
- **Registers.** Headings of the form `### D-` in
  [open decisions](../../plans/open-decisions.md): 16. Headings of the form
  `### DA-` in the [domain questions](../../architecture/domain/questions.md):
  33.
- **Phrases.** "Proposed here" (either case of the first letter) in
  `architecture`: 207. "not stated" (any case) in `architecture/domain`: 96.
- **Length.** Line count of the reconciliation page: 3,602.
- **"Rework".** A search of the domain pages and coordination semantics,
  leaving out the review and reconciliation pages, finds the word only in
  Charter scenarios, in contextual governance and in the domain questions.
  It finds none in Work Packages and execution.
- **ADR status.** The "Status" sections of ADR-0001 to ADR-0004: 0001, 0003
  and 0004 are Accepted; 0002 is "Proposed. Not approved."

[arch]: ../../architecture/README.md
[dom]: ../../architecture/domain/README.md
[uc]: ../../architecture/domain/undertakings-and-coordination.md
[wp]: ../../architecture/domain/work-packages-and-execution.md
[pl]: ../../architecture/domain/placement-and-lifetimes.md
[dh]: ../../architecture/domain/decisions-and-operational-history.md
[cg]: ../../architecture/domain/contextual-governance.md
[ccv]: ../../architecture/domain/capability-and-collaboration-views.md
[od]: ../../architecture/domain/organisational-domain.md
[rec]: ../../architecture/domain/untangled-kitty-reconciliation.md
[uk60]: ../../architecture/domain/untangled-kitty-reconciliation.md#uk-60-governance-failure-paths-and-derogation
[cr]: ../../architecture/domain/untangled-kitty-critical-review.md
[la]: ../../architecture/logical-architecture.md
[inv]: ../../architecture/invariants.md
[qa]: ../../architecture/quality-attributes.md
[cs]: ../../architecture/coordination-semantics.md
[mc]: ../../architecture/contexts/mission-coordination.md
[am]: ../../context/untangled-kitty-acceptance-material-2026-12-11.md
[dfp]: ../../handbook/design-from-the-problem.md
[mr]: ../../handbook/design-from-the-problem.md#modelling-restraint
[il]: ../independent-lives/00-synthesis.md
[ac]: ../architectural-coherence/00-synthesis.md
[adr2]: ../../adr/0002-founding-logical-architecture.md
[adr4]: ../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md
