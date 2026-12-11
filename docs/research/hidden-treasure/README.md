---
title: Operation Hidden Treasure
description: Executive debrief and index of the capability assessment of the existing Spec Kitty ecosystem and the critical review of Wayfinder's intended architecture.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Hub
tags: [research, hidden-treasure, capability-assessment, evolutionary-assessment, executive-debrief]
related:
  - research
  - context/architect-direction-2026-12-11-hidden-treasure
  - architecture/domain/untangled-kitty-reconciliation
  - handbook/evolutionary-assessment
  - plans/research-programme
---

# Operation Hidden Treasure

> [!WARNING]
> **Research evidence and recommendations. Not guidance, not architecture,
> not a decision.** This is the record of an investigation commissioned by
> the Architect on 11 December 2026
> ([commission](../../context/architect-direction-2026-12-11-hidden-treasure.md)).
> It assesses the existing ecosystem at pinned revisions and reviews
> Wayfinder's own reference. Nothing here is ratified. Recommendations stay
> recommendations until the Architect decides. Code in other repositories is
> cited as **evidence**, never as intended architecture. Implementation
> facts are true of the pinned revisions on the stated date and may not hold
> later.

This page is the executive debrief (deliverable A) and the index.

## The question

How can the existing Spec Kitty ecosystem contribute to realising
Wayfinder's intended architecture: what is worth carrying forward, where do
current arrangements compromise it, and where should the intended
architecture itself be reconsidered?

Two working hypotheses were under test, neither assumed:

1. Substantial intellectual and engineering capital exists, with some of its
   utility obscured by implementation entanglement and accumulated
   adaptations.
2. The direction emerging from Wayfinder and the remediation direction
   emerging from Operation Legacy may converge.

## Answer in brief

- **The capital is real, and most of it is not hidden.** It is knowledge and
  guarantees, written down in the components' own decision records and
  pinned by tests. What is missing is a decision about the arrangement that
  carries them, not their discovery.
- **The capabilities that work share a property: each owns one guarantee and
  does not care where files live.** The ones that are fragmented or
  entangled are almost all tied to workspace shape and to coordination
  records living on the branches that carry the product.
- **Three things are absent and cannot be reached by simplification:** any
  representation of who may decide; shared work semantics between directly
  invoked and coordinated work; and an Objective above a Mission. Direct
  invocation is the main path in practice and has none of the semantics the
  Mission machinery protects.
- **A fourth category is neither treasure nor waste:** designs that are
  built, tested and run by nothing (the Charter service, parts of Kitty
  Events, a glossary integrity gate). They are unrealised, not obscured.
- **Wayfinder's direction of 11 December is sound. Its reference is not yet
  usable as one target.** An earlier solution-space layer contradicts the
  direction and is unreconciled; four guarantees cannot be established as
  worded; no guarantee names who owes it; and the volume of the reference is
  out of proportion to what is decided.
- **Convergence with remediation is partial.** It is real in the assurance
  estate and at the edges of the migration mechanism. It is absent from
  placement, topology and resolution, where correct fixes accumulate in the
  current shape and every simplification that would change the shape came
  back as "needs a decision".

## Baseline

| Subject | Repository | Revision examined | Date of revision |
|---|---|---|---|
| Architectural reference | `spec-kitty/wayfinder` | `a9d6475` | 2026-12-11 |
| Spec Kitty Core | `spec-kitty/spec-kitty` | `b7b31eceeb1a84342a4707726191bd95f5b69356` (4.0.0rc9 line) | 2026-12-11 |
| Kitty Events | `spec-kitty/spec-kitty-events` | `86df42496c945afbc9cf9c55063edcb431db72ed` | 2026-12-10 |
| Charter | `spec-kitty/spec-kitty-charter` | `3c2d7f6a6e7f6c8757601fc64f15a26921a82d8c` | 2026-12-11 |
| Reusable governance, profile, skill and Mission Type assets | `spec-kitty/spec-kitty-open-packs` | `f3349a75a4c345549d981d55514cd5baa2a82f6c`; and the packs Core pins and runs (built-in `a79c36318b7a`, internal `ecda7b00c789`) | 2026-12-10 |
| Comparison pin | Core `7b376ae019` | [Operation Switchyard](../operation-switchyard.md)'s pin | 2026-12-10 |

Core's two pins are 33 commits and one day apart. Every file that carries
Switchyard's structural findings is byte-identical between them, so those
findings are current for structure at this pin
([remediation](./remediation-relationship.md)). Hosted services and other
clients of these components were not inspectable.

## How the investigation was organised

Five lines of inquiry, each a separately briefed agent session started by
one coordinating session:

| Line | Read | Did not read | Page |
|---|---|---|---|
| Architecture review | Wayfinder only | Any implementation | [Architectural review](./architectural-review.md) |
| Core capabilities | Core only | Wayfinder | [Existing capabilities in Core](./existing-capabilities-core.md) |
| Governance, events and packs | Charter, Events, open packs, Core's in-tree charter | Wayfinder | [Existing governance, events and pack capabilities](./existing-capabilities-governance-and-events.md) |
| Operational behaviour | The real CLI in throwaway repositories | — | [Operational evidence](./operational-evidence.md) |
| Remediation | Switchyard's synthesis, earlier research, Core's history between the pins | Wayfinder's domain architecture | [Remediation and its relationship to the research](./remediation-relationship.md) |

The synthesis is on three pages:
[capability assessment](./capability-assessment.md),
[evolutionary options](./evolutionary-options.md) and
[architectural feedback](./architectural-feedback.md).

**Against anchoring.** The architecture reviewer saw no implementation
findings. The two capability lines did not read Wayfinder, so their maps
follow what the code does. Each brief stated both hypotheses as unproven and
asked for counter-evidence and for adequate, stable things with the same
effort as for defects.

**Independence, stated plainly.** The lines are not independent
corroboration of one another or of the earlier research. They share a
commissioning context, a coordinating session and several sources. Where two
lines reached the same reading without sharing material, the page says so;
that is weaker than independent replication. No person took part in the
analysis.

**Evidence labels**, used on every page: [O] observed at the pin, [X]
reproduced by execution, [H] historical evidence, [R] relayed and not
re-verified, [I] interpretation, [?] hypothesis, [Rec] recommendation.
Authorised decisions are quoted from their source records and are never
inferred.

## Most consequential findings

1. **The adequate capabilities are placement-indifferent; the troubled ones
   are placement-bound.** Transition legality, replayable history,
   exact-path commits, compare-and-swap rollback, proof before destruction,
   the Op trail, pack pins and the kernel are adequate. Placement, the
   status source, incorporation, attempts and decomposition are fragmented or
   entangled, and each touches workspace shape. [O][I]
2. **History works on real records.** Replaying 860 committed logs (58,935
   rows) produced no errors and one differing lane. That establishes
   precedence and sufficiency for recorded lane state. It does not establish
   completeness or gap detection. [X]
3. **Direct work is the main path and shares nothing with coordinated
   work.** 4,045 direct operations against 864 Missions in Core's own
   records; none of 4,032 started operations refers to a Mission or Work
   Package. A directly invoked act has no review, dependency or acceptance,
   and cannot grow into coordinated work. [X]
4. **Authority is absent; identity is asserted.** Reviewer independence
   compares caller-supplied strings. Approval, acceptance, decision
   resolution and governance activation record an asserted name or nothing.
   The code keeps technical permission apart from authority and has only the
   first. [O][X]
5. **Guards are overridden often, and the override is itself well designed.**
   13.4% of 31,925 lane transitions were forced, falling from 19% to 7%
   over seven months. A force needs an actor and a reason and cannot waive a
   review reference. The rate says the guard set does not match practice;
   the mechanism is a worked model of bounded, recorded exception. [X]
6. **Incorporation holds the most valuable guarantees in the most expensive
   arrangement.** An approval names the commit review saw; gate, then mutate,
   with rollback. It is 64 modules because the status record lives in the
   trees being merged, and a second executor behind the external API has no
   rollback. [O]
7. **Governance resolution exists and does not narrow by default.** A fresh
   project receives 35 of 38 directives for `implement` where the graph
   scopes 12. The running governance engine is Core's in-tree Python; the
   Charter service is on no Core runtime path and differs from it in 111
   recorded ways; open packs has moved to a shape Core refuses. [X][O]
8. **Grouping by mechanism recurs, and hurts only under one condition.** It
   is found in migrations, `doctor`, `meta.json`, pack artefact kinds and
   directives. It is harmless or helpful in the kernel, the relation graph,
   the pin shape and one event vocabulary. The harm appears where *one rule
   about lifetime, authority or mutability is applied to the whole group*.
   [O][I]
9. **Wayfinder has two targets.** The solution-space pages of late November
   prescribe a state-machine interpreter, event-mediated execution and
   event-derived state. The direction of 11 December says not to assume any
   of them. An accepted decision record has Core adapt to an Events contract
   the reference has not yet described. [O]
10. **Bounded simplification stops at a diverged pair.** Remediation
    reliably removes what has no consumer and converges duplicates inside a
    module. Every duplicate whose two members had acquired different
    meanings came back as "needs a Mission" or "needs a decision". [O][H]

The operational probes are summarised on
[operational evidence](./operational-evidence.md).

## Capital worth carrying forward

The value is stated as knowledge or guarantee first. Where the
implementation is also worth keeping, the table says so.

| Capital | Value lies in | Evidence |
|---|---|---|
| Intended work is distinct from an attempt; recovery never advances past "in progress" and acts as a named system actor | Knowledge | `CC-06` |
| A lane state machine with one owner; a pure preparation step; a force contract; terminal, acceptable and provenance as separate predicates | Knowledge (the lane set is a reference configuration) and implementation | `CC-04` |
| Append-only history, deterministic fold, derived snapshot, reads that do not write | Both; real records replay | `CC-14`, `E-01` |
| An approval names the commit review saw | Knowledge | `CC-19` |
| Proof obligations before destruction, stated as numbered obligations with the callers they bind | Knowledge; implementation for one caller | `CC-16` |
| Exact-path commit to a declared destination; compare-and-swap rollback from a pre-mutation record | Both | `CC-18` |
| One pure decision for protected destinations, with capability as an explicit parameter | Both | `CC-13` |
| The Op record: one immutable file per act | Both; heavy real use | `CC-02` |
| Refuse, name the code, name the remedy; a printed recovery must run as printed | Knowledge (a collaboration convention) | `CC-25` |
| Callers name an artefact kind, never a path | Knowledge | `CC-17` |
| A decision as a durable, addressable record that blocks until answered | Knowledge | `CC-12` |
| Pack pins with two digests and refusal; authored descriptor apart from generated manifest; typed relation graph; layered composition that may tighten and not relax | Both | `G-01`, `G-02`, `G-03` |
| The agent profile model and its hashed projection into tool-native agents | Both | `G-12`, `G-13` |
| The Events diary contract, fixtures and compatibility record; three durability classes by purpose and lifetime | Both | `E-01`, `E-02`, `E-12` |
| The kernel: one lock door, atomic write, clock | Both | `CC-24` |
| Decision records that state guarantees as numbered obligations with residuals; self-critical current-state maps | Knowledge | `CC-26` |
| Architectural tests with shrink-only allowlists and planted-violation arms | Method. Each test needs sorting into "guards a guarantee" or "guards an arrangement" before reuse | `CC-26` |

Counterexamples to a broad-deterioration reading: the kernel, the
transition pipeline, the event log and reducer, the migration ledger as the
authority for what has run, topology settled once, and a refusal culture
that since mid-November has chosen precondition and refusal over added
behaviour. Earlier research also shrank on review: every review round
withdrew causal or motive readings, and the lifetime hypothesis explained
three of sixteen incident rows.

## Gaps and boundary problems

| Kind | What |
|---|---|
| **Absent** | Decision authority and verified identity. Shared work semantics across arrangements. Elaborating direct work into coordinated work. Objective and fulfilment. Reconstructing the governance that applied to past work. Event distribution to any other consumer. |
| **Not qualified** | Reviewer independence. Continued availability beyond one removal path. Governance narrowing by default. Step-contract gates shipped fail-open. Completeness and gap detection in history. |
| **Fragmented** | Placement and the status source (about forty resolvers, three read doors). Attempts (three stores). Decisions (two logs). Mission Type definition (eight surfaces and a table in code). Profile selection (four mechanisms). Ordering (five keys). |
| **Entangled** | Incorporation. Decomposition with topology settlement. The external orchestrator contract with internal payloads. `doctor`. Migrations. The charter activation package. |
| **Genuine boundary conflicts** | Placement determining domain semantics (which place is Coordination varies by topology). Coordination decisions inside execution mechanics (decomposition settles workspace shape). Lifetimes coupled through one carrier (lane branch, coordination branch, migration). A second landing executor with weaker guarantees. |
| **Harmless similarities** | One log with fifteen row kinds. One directory per Mission. One events package. One relation graph. Protection policy inside the commit primitive. |

Detail and evidence: [capability assessment](./capability-assessment.md).

## Challenges to Wayfinder's intended architecture

What is sound and should be kept: the Undertaking independent of its
arrangement; intended work distinct from an attempt; the non-inference chain
I-01 to I-07; guidance, obligation, authority, discretion, permission and
enforcement kept apart; proportionate traceability stated as information;
the rule that semantic independence does not require mechanical separation;
refusal and intelligible partial success in place of a promised
transaction.

What warrants reconsideration, in order of consequence:

1. Two unreconciled layers; say which leads.
2. Four guarantees worded so that no arrangement can establish them.
3. No guarantee has an obligor. Core's own decision records show a form
   that does.
4. An accepted decision record that points at an undescribed contract.
5. Retirement, recovery and custody of results have no place, though the
   incidents and the existing capability concentrate there.
6. "Events" and "Charter" each combine responsibilities with different
   authority and lifetime.
7. About a third of the named distinctions change nothing an actor does.
8. Historical assumptions survive in general form: Mission as structure,
   and a branch triple as three universal placement roles.
9. Roughly nine of seventy open questions are consequential.

Each has alternatives and trade-offs on the
[architectural review](./architectural-review.md); what the investigation
returns to the reference is on
[architectural feedback](./architectural-feedback.md).

## The working hypotheses

**Hypothesis 1: capital exists, obscured by entanglement.**

| | Evidence |
|---|---|
| Supports | Five of eight candidate invariants are kept apart by existing mechanisms. Named guarantees and reproductions exist for the hardest properties. Action-scoped governance exists and is masked by a default. Mission Type knowledge is spread over eight surfaces. |
| Contradicts | Much of the capital is not obscured: it is documented, cited and tested, and Core's own documents name most of the entanglements. Where utility is missing, the shown cause is more often a default or a missing connection than entanglement. A large part of the visible capital is unrealised. Some adaptations *are* the capital: an earlier assessment found 7 of 36 proposed removals would bring back a recorded failure [H]. The override rate suggests the guards are not adequate as they stand. |
| Alternative explanation | Duplication ahead of adoption (two charters, three lane machines, five orders) is a different condition from calcification, and calls for deciding which copy is the record. |

**Reading [I].** Half right. Capital: yes. Obscured: less than supposed.
The better statement is that the capital is *bound to one arrangement* and
that the things most needed next are absent, not buried.

**Hypothesis 2: Wayfinder's direction and remediation may converge.**

| | Evidence |
|---|---|
| Supports | Gates judged by purpose and proxies retired, at scale. The ledger, not a version label, as upgrade authority. First install separated from refresh. Two declined simplifications defended the boundary between resolving and authorising. Fixes leave reproductions and named guarantees that carry forward. |
| Contradicts | No file carrying the role, topology or resolver structure changed. The upgrade floor, where the lifetimes finding was stated, is being implemented without regrouping. Per-topology mechanisms keep growing. Wayfinder's own solution layer is more machinery, not less. With the consequential questions open there is no single target to converge on. The shared vocabulary comes from one authority, so agreement in words is not independent evidence. |

**Reading [I].** Convergence is available, not under way. It is real in the
assurance estate. In the product core it waits on decisions that bounded
simplification cannot make.

## Recommended next architectural decisions

In the order that most unblocks the others. All are the Architect's.

1. **Which layer leads** where the pages of late November and the direction
   of 11 December differ. Until then the reference gives opposite verdicts.
2. **Which copy is the record** for each meaning held more than once: lane
   machine, Mission Type, ordering, activation, override permission. Five
   decisions, no code, and the precondition for applying ADR-0004.
3. **The floor for work under any arrangement.** The evidence offers a
   candidate found in practice: identity, actor, start, ending with outcome,
   governance context.
4. **Atomicity or separation for coordination records.** Co-location buys
   one commit for contribution and record. Separation buys clean review and
   real placement roles. Switchyard's AD-1 to AD-4 are the same decision
   seen from the code.
5. **Who answers for an Undertaking and who may accept a result**, at least
   as a default.
6. **Whether the existing guarantees should be named in Wayfinder**, as a
   short list with an admission rule and not as a register.

None of these waits on the release work, and none asks it to wait.
Options, slices and dependencies:
[evolutionary options](./evolutionary-options.md).

## Sources reviewed and sources not available

| Source | Use |
|---|---|
| Wayfinder at `a9d6475`, including the [Untangled Kitty reconciliation](../../architecture/domain/untangled-kitty-reconciliation.md) and the [acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md) | The reference under review and the expectations used as probes |
| [Operation Switchyard](../operation-switchyard.md) and its synthesis in the version of 11 December | Historical evidence; structure re-checked and found current |
| [Operation Independent Lives](../independent-lives/README.md), [Operation Crime Scene](../crime-scene/README.md), [architectural coherence](../architectural-coherence/README.md) | Historical evidence, read at synthesis and corrections level |
| Operation Legacy, levels L0 to L2 | **Relayed** by the Legacy researcher as a summary with its standing; the reports themselves are not held in this repository and were not read |
| Current Decalcification and release-candidate work | Read from Core's history between the pins and from unmerged branch heads; statuses of open pull requests are relayed |
| Operation Cartography | Read only as carried by Wayfinder's own pages; no separate material was available |
| Operation Excavation | **Not available.** No report was located by this or any earlier investigation |
| Core's history before May 2026; telemetry or download data; organisation rulesets; hosted services | **Not available** |

## Limits

- One day of implementation evidence and four days of history for anything
  described as a trend.
- Record statistics describe one repository: the tool building itself.
- The capability lines read landing, rollback and the destructive guard and
  did not exercise them; the probe line exercised a small number of paths.
- Charter's Java source, model routing, pack content quality and concurrent
  agents were not examined.
- Class and verdict assignments are judgements. The pages give the evidence
  so that a reader can disagree.
- The investigation changed no code, opened nothing in any other repository
  and asked no active work to change.
- Seventeen journeys and eighty-five criteria were available. Seven journeys
  were walked. That is deliberate: the commission asks for representative
  probes, not coverage.

## Pages

| Deliverable | Page |
|---|---|
| A. Executive debrief | This page |
| B. Architectural review | [Architectural review of Wayfinder](./architectural-review.md) |
| C. Capability assessment | [Capability assessment](./capability-assessment.md), with [Core](./existing-capabilities-core.md) and [governance, events and packs](./existing-capabilities-governance-and-events.md) |
| D. Representative operational evidence | [Operational evidence](./operational-evidence.md) |
| E. Evolutionary options | [Evolutionary options](./evolutionary-options.md), with [remediation and its relationship to the research](./remediation-relationship.md) |
| F. Architectural feedback | [Architectural feedback](./architectural-feedback.md) |
| G. Diagrams | Inline, where they aid understanding: capability groups (assessment); slice dependencies and the remediation relationship (options); the pin chain (governance and events); the convergence reading (remediation); executed traces (operational evidence) |
