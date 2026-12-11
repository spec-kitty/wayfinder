---
title: "Hidden Treasure: capability assessment"
description: Wayfinder's intended capabilities set against what the existing ecosystem can do at the pinned revisions, with the assumption each conditional finding rests on.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, hidden-treasure, capability-assessment, evolutionary-assessment]
related:
  - research
  - context/architect-direction-2026-12-11-hidden-treasure
  - architecture/domain/capability-and-collaboration-views
  - context/untangled-kitty-acceptance-material-2026-12-11
---

# Hidden Treasure: capability assessment

> [!WARNING]
> **Research evidence. Not guidance, not architecture, not a decision.**
> This page compares the capabilities Wayfinder's reference says the design
> needs with what the existing ecosystem does at the pinned revisions. It is
> the synthesis of the investigation's lines and adds no implementation
> observation of its own; the verdicts, the invariant readings and the
> journey readings are this synthesis's judgement. Every implementation
> statement is carried from one of the evidence pages and keeps that page's
> label and limits. A classification here is a
> finding to weigh. It is not a defect list, a remediation obligation or a
> ratified position. Code is cited as evidence, never as intended
> architecture.

This is deliverable C of the
[commission](../../context/architect-direction-2026-12-11-hidden-treasure.md).
The [executive debrief](./README.md) gives the pins, the method and the
limits. The evidence is on
[existing capabilities in Core](./existing-capabilities-core.md) (`CC-nn`),
[existing governance, events and pack capabilities](./existing-capabilities-governance-and-events.md)
(`G-nn`, `E-nn`), [operational evidence](./operational-evidence.md)
and [remediation and its relationship to the research](./remediation-relationship.md).

## How to read this page

**The intended side** is the capability view on
[capability and collaboration views](../../architecture/domain/capability-and-collaboration-views.md#capabilities-the-design-needs):
rows `UCap-01` to `UCap-19`. That page is a draft and its rows are proposals.
The comparison is made against those rows and not in a parallel list.

**The existing side** was mapped by two lines that did not read Wayfinder,
so that the map follows what the implementation does and not what the
reference expects. Each existing capability carries one of the commission's
six classes:

| Class | Meaning |
|---|---|
| 1 | Does not exist |
| 2 | Exists but is not exposed usefully |
| 3 | Semantics fragmented across several mechanisms |
| 4 | Exists but entangled with unrelated responsibilities |
| 5 | A mechanism that appears able to provide a guarantee but is not qualified to |
| 6 | Already adequate for its purpose |

**The verdict column** uses the commission's interpretations: satisfied,
partially satisfied, not satisfied, not applicable, insufficient evidence,
expectation challenged. A verdict is given only where the evidence supports
one. The table is not a compliance matrix, and a row without a verdict is not
an omission.

**Evidence labels**, as on the evidence pages: [O] observed at the pin, including counts measured at the pin, [X]
reproduced by execution, [H] historical, [I] interpretation.

## Assumptions used where the reference is open

The reference leaves several topics open. Each conditional finding below
rests on one of these readings. They are assumptions of this assessment, not
proposals for the decision.

| Open concern | Assumption used here | Effect if the Architect decides otherwise |
|---|---|---|
| Accountability and responsibility placement | Whoever establishes an Undertaking answers for it; delegation does not move answerability; acceptance is the requester's unless governance places it elsewhere. | Findings on `UCap-04`, `UCap-05`, `UCap-13` and `UCap-16` say that identity and authority are *asserted, not established*. That holds under any allocation; only who is missing changes. |
| Authoritative history | Four questions are kept apart: **precedence** (which source wins when two disagree), **sufficiency** (can state be rebuilt from the record alone), **completeness** (is everything that happened in the record) and **gap detection** (can the record tell that something is missing). | The finding on `UCap-11` is consistent with sufficiency for *recorded lane state* and has precedence by design; completeness and gap detection are not established. A decision that "authoritative" means only precedence would make it satisfied. |
| Guarantee fulfilment | No obligor is assumed. A finding says what a mechanism allows or prevents, for whom, on which path. | None of the verdicts says a guarantee was "met" in the sense of an obligation discharged. |
| Work Package equivalence | Compared on intrinsic properties only: identity, statement of intended work, attempt attribution, ending, and whether a result was accepted. Relational properties (dependencies, allocation, isolation) are left to the arrangement. | A wider reading (the first commission's "same underlying work execution semantics") makes the `UCap-08` gap larger, not smaller. |
| Governance failure | A failure is a breach of a binding expectation that is not surfaced. A recorded override with actor and reason is treated as discretion or exception, not failure. Silence is neither approval nor breach. | The forced-transition figures under `UCap-09` are read as recorded exceptions. Under a stricter criterion they would count as failures. |
| Arrangement terminology | No obligation is inferred from the names Mission or Governed Operation. The existing "Mission" and "Op" are compared as two existing arrangements, not as realisations of the two names. | None. |

## Intended capabilities against existing ones

| Intended (Wayfinder) | Existing realisation | Class | Verdict and what limits it |
|---|---|---|---|
| **UCap-01** Establish an Undertaking | A Mission (a directory with `meta.json`, a ULID identity and human handles) and an Op (one record per directly invoked act). Nothing represents an Objective above a Mission, and Missions relate only through follow-up and reopen events. `CC-01`, `CC-02` [O] | 3 | **Partially satisfied.** Identity and referenceability exist and the ULID decision is sound. The pursuit is identified *through* its arrangement: a piece of work is either a Mission or an Op from the first command, which is the dependence the direction removes. |
| **UCap-02** Choose and elaborate a coordination arrangement | Two arrangements. The Op record model permits a Mission or Work Package reference; no committed Op carries one (0 of 4,032) [O], and a per-step record written by `next` does. Nothing elaborates an Op into a Mission. Inside a Mission, topology is settled once at the first finalize. `CC-02`, `CC-03` [O] | 2 for elaboration; 3 for selection | **Not satisfied.** The fields exist and are unused. Op records outnumber Missions (2,145 against 209 in October 2026) [O]. Reading direct invocation as the main path is interpretation [I]: one repository, the tool building itself; Missions hold 31,925 lane transitions; the code does not say whether light Ops are intended. An Op has no route to review, dependency or acceptance if the work turns out to need them. |
| **UCap-03** Resolve applicable governance for a context | Per-action resolution over a typed relation graph, with layered composition and presets. It works on a fresh project with diagnostics. By default it does not narrow: 35 of 38 directives reach `implement` where the graph scopes 12; after activating a minimal preset, 5. Guidance, obligation and enforcement share one artefact kind and one delivery. `G-03`, `G-04`, `G-06`, `G-07` [X] | 5 | **Partially satisfied.** The mechanism can answer "what applies here". It is not qualified to: the default answer is nearly the whole catalogue, and the answer does not tell an actor how strongly an item binds. A cheap experiment would show whether the graph's own scope makes a usable default (see [options](./evolutionary-options.md)). |
| **UCap-04** Establish who may decide | Nothing. Activation of governance is a file write with no actor and no event. Approval, acceptance and decision resolution record a caller-supplied string. The Events vocabulary for authority exists and no producer uses it. Technical permission is well separated: one pure function decides whether a commit may land on a protected destination. `G-05`, `CC-07`, `CC-13` [O][X] | 1 for decision authority; 6 for technical permission | **Not satisfied**, and the gap is honest: the code separates permission from review evidence and does not pretend that either is authority. I-07 ("technical capability does not confer legitimate authority") is respected in the negative sense only. There is no positive answer to "who may". |
| **UCap-05** Allocate a Work Package to a responsible actor | A claim: a lane move with actor and process annotations, through one function for the CLI and the orchestrator API. A Work Package names an agent profile; a router picks a profile for an Op. Profile selection has four mechanisms. `CC-06`, `CC-08`, `G-12`, `G-14` [O] | 3 | **Partially satisfied.** Who claimed and under which profile can be told. Allocation by a coordinator and self-selection are not distinguished, and the allocated party is a string. |
| **UCap-06** Perform work in an attempt | No attempt record. Liveness is inferred from commits and process ids. Three stores each hold part of an attempt (status log, landing state, the `next` run state) and cannot be joined. `CC-06` [O]. What a second actor sees is a matter for the [operational evidence](./operational-evidence.md) | 3 | **Partially satisfied.** An interruption cannot be told from abandonment except by an operator's judgement, which the design may well leave there. What is missing is a single answer to "is this being worked on". |
| **UCap-07** Preserve work identity across attempts | The Work Package keeps its identity through release, reclaim and recovery. Recovery acts as a named system actor and never advances past `in_progress`. A started package keeps its lane. `CC-06` [O] | 3 | **Partially satisfied.** Identity through release, reclaim and recovery was read, not exercised. Reassignment and a change of environment are not evidenced. Whether partial results of an ended attempt reach the next one depends on the workspace arrangement. |
| **UCap-08** Progress work with shared meanings | Inside Missions: a nine-lane state machine with one owner, guards and an audited override. Across arrangements: nothing shared. An Op has `started` and `completed` with an outcome, and none of claim, review, dependency or acceptance. `CC-04`, `CC-02` [O][X] | 6 within Missions; 1 across arrangements | **Not satisfied** across arrangements; **satisfied** within one. This is a wide gap between the direction and the ecosystem, and Op records are the more numerous. |
| **UCap-09** Establish legitimate transitions | A pure preparation step validates every move; refusals are reproduced. An override needs an actor and a reason and cannot waive a required review reference. In the records, 13.4% of 31,925 lane transitions are forced, falling from 19% in May to 7% in November, and the commonest forced edges are not in the graph (`planned → done`, 421 times). `CC-04` [O]; refusals reproduced [X] | 6 as a mechanism; 5 as a guarantee | **Partially satisfied.** Legality is established and exceptions are recorded, which is what the reference asks. The override rate says the guard set does not match practice; the forced edges show where. "Whoever asked may ask" is not established (`UCap-04`). |
| **UCap-10** Distribute operational events | A fan-out seam with no handler registered in open Core; a cursor tail over one log; a read service that no command starts. Git is the transport. `CC-15`, `E-09` [O] | 2 in Core; 1 as distribution | **Not satisfied** in open Core. **Insufficient evidence** on the need: no consumer in the four repositories waits for distribution, hosted consumers were not inspected, and the reference itself says not to assume every exchange needs asynchronous events. |
| **UCap-11** Preserve durable operational history, including decisions | An append-only log per Mission with a locked, atomic, verified append; a deterministic fold; a derived snapshot. Replaying 860 committed logs (58,935 rows) gave no errors; of 821 with a committed snapshot, 164 differ byte-wise and one differs in a lane, from a migration-synthesised row ordered by wall clock. Decisions: 956 opened and 983 resolved rows in the status logs, and a second log written by `next`. Ops: one immutable record per act. `CC-14`, `CC-12`, `CC-02`, `E-01` [X] | 6 for lane history and Op trail; 3 for decisions | **Consistent with sufficiency** for recorded lane state (self-consistency [X]: the replay compares the reducer with snapshots the same reducer family wrote, so it shows stability, not independent correctness). Precedence of the log is by design [O] and holds when executed (P-4) [X]. **Not satisfied** for completeness and gap detection inside the tool: a shortened log passes validation once the snapshot is rebuilt (P-4) [X]; git history is the only witness. Causation and correlation fields exist in the Events envelope and in no row Core writes. |
| **UCap-12** Answer current-state queries intelligibly | The status board is a fold of the log, and read-only commands do not write. Three ways to find the status source coexist, with 33 allowlisted legacy reads; one past defect showed two readers two different logs. Mission position is held twice (a clone-local run cursor and the board). `CC-17`, `CC-09` [O][H] | 3 | **Partially satisfied.** An answer exists and is usually right. A reader cannot always tell which source it came from or whether it is stale. |
| **UCap-13** Refer a decision and receive it | A decision is a durable, addressable record with open, resolve, defer and cancel, and it blocks a step until answered. A second mechanism in `next` records requested and answered input in its own log. Anyone may resolve. `CC-12`, `G-05` [O][X] | 3 | **Partially satisfied.** The record and the blocking are there (AC-10.4, pending is not approval, holds mechanically). Routing to someone entitled to answer is not, because entitlement is not represented. |
| **UCap-14** Express dependencies and learn whether what is depended on is available | Readiness is one predicate used as a guard on claim and start. Continued availability is protected by eight named proof obligations before a worktree or branch is removed, a hidden work-tip reference per lane, and frozen lane membership. The obligations bind one caller (`doctor workspaces --prune`); the other removal paths "adopt it in their own slices". Nothing relates availability across Missions. `CC-16`, `CC-21` [O] | 6 for readiness; 5 for continued availability | **Partially satisfied.** I-05 is protected where the full obligations apply and not qualified elsewhere. The confirmed fail-open path in the absorption proofs (tracked upstream, fix in flight at the pin) shows why "able" is not "qualified". |
| **UCap-15** Resolve placement destinations | A placement seam: callers name an artefact kind and get a surface, across four topologies. Switchyard counted about forty resolver entry points [H, not recounted], and which physical place plays the Coordination role differs by topology. `CC-17` [O]; [Operation Switchyard](../operation-switchyard.md) [H]; the files carrying that structure are unchanged at this pin ([remediation line](./remediation-relationship.md)) | 3 | **Partially satisfied.** "Name a kind, never a path" is the right contract and exists. The roles are not topology-transparent, and Switchyard found no configurable base location (its section 3.4) [H], so UJ-13 and UJ-16 are **not satisfied**. Whether those two journeys describe the domain or one product feature is itself challenged on the [architectural review](./architectural-review.md). |
| **UCap-16** Accept and incorporate results | Acceptance records who, when and from which commit. Incorporation (`consolidate`) bounds what lands by the commit the review saw, gates before it mutates, and rolls back by compare-and-swap from a pre-mutation record. It spans 64 modules; the Core line reads [I] its single-command coupling as following from the status record living in the trees being merged. A second executor behind the orchestrator API has no rollback. `CC-18`, `CC-19`, `CC-20` [O] | 6 for preservation; 4 for incorporation; 5 for acceptance authority | **Partially satisfied.** I-02 and I-03 are kept apart in the records and in the gates. The guarantees are the most valuable knowledge found. The arrangement that realises them is the most expensive thing found: 14 of 26 fix commits since 28 November name consolidation or landing. |
| **UCap-17** Assess fulfilment | Nothing separate from acceptance of a Mission. `CC-01` [O] | 1 | **Not satisfied**, with small practical consequence today: no Objective is represented for fulfilment to be assessed against. I-01 has nothing to bite on. |
| **UCap-18** Reflect, and codify reusable coordination knowledge | Mission Types and step contracts as pack content with pins, digests and a relation graph; retrospectives as Mission records. One Mission Type is spread over eight pack surfaces plus a table in code, and the literal `"software-dev"` occurs on 176 lines of Core. `CC-11`, `G-10`, `G-11`, `G-01` [O] | 3 for definition; 6 for distribution and integrity | **Partially satisfied.** Holding, versioning and offering recipes is solved well. Authoring one outside the built-in path is not, and nothing connects a retrospective to a recipe change. The reference asks for no mandatory loop, so the second point is an observation only. |
| **UCap-19** Assess historical evidence against current circumstances | Reopen is event-sourced; attestations cover three cases the gates cannot prove; the upgrade ledger records what has run. Nothing reconstructs the governance that applied to past work. `CC-21`, `CC-13`, `G-09` [O] | 1 to 3 | **Insufficient evidence** for a general verdict. One case is relayed [R]: a migration recorded as settled without having run for projects at the floor version. If it holds, it shows a record being taken for present applicability (I-06). |

Retirement and recovery have no row in Wayfinder's view. The existing
ecosystem has a great deal here: `CC-21`, `CC-22` and the proof obligations
under `CC-16`. That asymmetry is taken up under
[architectural feedback](./architectural-feedback.md).

### What the comparison shows

```mermaid
flowchart LR
    subgraph AD["Adequate today"]
        A1["Transition legality and audited override"]
        A2["Append-only history and deterministic fold"]
        A3["Exact-path commit, CAS rollback, proof before destruction"]
        A4["Op trail"]
        A5["Pack pins, digests, relation graph"]
        A6["Events diary contract and fixtures"]
        A7["Kernel: locks, atomic write"]
    end
    subgraph FR["Fragmented or entangled"]
        F1["Placement and status source"]
        F2["Incorporation"]
        F3["Attempts in three stores"]
        F4["Decomposition bound to topology"]
        F5["Mission Type over eight surfaces"]
    end
    subgraph NQ["Able but not qualified"]
        Q1["Reviewer independence"]
        Q2["Continued availability beyond prune"]
        Q3["Governance narrowing by default"]
    end
    subgraph AB["Absent"]
        X1["Decision authority"]
        X2["Shared work semantics across arrangements"]
        X3["Elaborating direct work into coordinated work"]
        X4["Objective and fulfilment"]
    end
    F1 --> F2
    F1 --> F3
    F1 --> F4
```

*Existing capabilities grouped by the commission's distinctions. The arrows
mark the Core line's reading [I] that three items are tied to where the
status record is placed. It is not a demonstrated cause. Proposed here.*

Four readings, each [I]:

1. **In Core, adequacy tends to go with indifference to placement.** The
   Core line reads, without reference to Wayfinder, that its adequate set
   (legality, history, the kernel, the commit primitive) is independent of
   where files live, and that nearly every fragmented or entangled Core
   capability touches workspace shape or git placement. Exceptions:
   decisions, the refusal contract, Mission Type definition, `doctor` and
   migrations are fragmented or entangled without being placement-bound;
   rollback and proof before destruction are adequate and specific to git.
2. **The entangled group may have one upstream cause more than many.** The status
   and planning records are tracked files on branches that also carry code.
   Four topologies, three read doors, two write shells and the size of
   incorporation are read as following from that. Core's own recovery assessment of
   November says the same [H], and the capability line agrees on the
   evidence it read. This is a plausible explanation with one lineage of
   sources, not a demonstrated cause.
3. **The absent group is not reachable by simplification.** Decision
   authority, shared semantics for direct work and an Objective are things
   the existing code does not contain. No amount of removal produces them.
4. **A fourth group does not fit the commission's hypothesis as worded.**
   The Charter service, the CloudEvents profile, the total-order contract,
   the write service and the glossary integrity gate are designed, tested
   and consumed by nothing in production at the pins. They are *unrealised*
   capital, not obscured capital. Their value is prospective and should not
   be counted as delivered.

## Where responsibilities cross the proposed boundaries

The commission lists seven kinds of crossing. For each: what was found, and
whether it is a genuine semantic conflict or a harmless similarity.

| Crossing | Found | Reading [I] |
|---|---|---|
| Coordination decisions embedded in execution mechanics | Decomposition (`finalize-tasks`) also settles topology, computes lanes and pins a commit. Lane membership is computed from owned files. `CC-03` [O] | **Genuine.** A planning fact is bound to a workspace choice, and a payload change there broke the external contract. |
| Governance interpretation embedded in unrelated operational paths | Protected-branch policy inside the commit primitive; a step-contract review gate shipped `fail_open`; glossary checks recorded on Op trails. `CC-13`, `G-11` [O] | **Mostly harmless.** The commit guard is defence in depth with a single pure decision behind it. The fail-open gate is a qualification gap, not a crossing. |
| Persistence or placement mechanisms determining domain semantics | Which place is Coordination depends on topology; a `lanes` Mission is refused on a protected target because writing status is writing to the Target; two "landed" signals disagree after a reopen. [Switchyard](../operation-switchyard.md) [H], structure confirmed current | **Genuine**, and the clearest case. It is the conflict the placement roles were written to name. |
| Technical permissions substituted for decision authority | Not found as substitution. Permission is checked; authority is absent; identity is asserted. A different tool string satisfies reviewer independence. `CC-07`, `CC-13` [O][X] | **Absence, not conflation.** The implementation keeps the two apart and has only one of them. |
| Multiple competing representations of the same operational fact | Lane state machine in three places (Core, the Events mirror, a pack lifecycle file); five ordering keys in the Events package; two landed signals; two decision logs; two activation models; two Mission Type files. `G-03`, `G-04`, `G-18`, `G-19`, `E-05`, `CC-12` [O] | **Genuine where the copies have diverged** (landed, ordering, override permission). **Duplication ahead of adoption** for Charter and Events: the second copy is a corrected design nobody runs yet. That needs a decision on which copy is the record, more than disentangling. |
| Resource lifetimes implicitly coupled to unrelated undertaking lifetimes | The lane branch stands for a group of work, a dependency node, an environment and a carrier of evidence; the coordination branch is the status store and a thing landing deletes; migrations hold five to eight responsibilities under one lifetime rule; `meta.json` holds six kinds of fact. `CC-21`, [remediation](./remediation-relationship.md#the-grouped-by-execution-mechanism-finding-verified-for-migrations) [O][H] | **Genuine for the lane and coordination branch and for migrations**, each with a recorded consequence. **Harmless** for fifteen row kinds in one log and for one directory per Mission. |
| Infrastructure responsibilities duplicated across actors, skills or orchestration mechanisms | Shipped skills still teach worktree paths and git commands the runtime owns; the orchestrator API has its own landing sequence. Switchyard [H]; `CC-10`, `CC-19` [O] | **Genuine for the second landing executor** (weaker guarantees than the first). **Stale text** for the skills; a fix is relayed as an open pull request [R] and was not seen on any fetched branch. |

Two cautions the commission asks for, applied:

- **Shared machinery that is not entanglement.** The kernel, the single
  relation graph, the uniform pin shape and one event vocabulary package are
  shared and beneficial. One log file with fifteen row kinds is shared and
  mostly harmless.
- **Separate components that are not independence.** Kitty Events installs
  alone and passes 1,360 of its own tests from a consumer's environment, yet
  its reducer was moved verbatim from Core and its lane graph follows Core
  at a named commit. Charter is a separate repository with a published
  contract, on no Core runtime path, with 111 recorded deliberate
  differences from the Python that runs. Open packs has moved to a
  descriptor shape Core refuses. Each is technically separable and
  semantically coupled in one direction.

## Grouping by mechanism instead of purpose and lifetime

The commission asks whether the Switchyard finding about migrations recurs,
and whether it matters. It recurs. It matters in some places and not in
others. The full tables are on the evidence pages; the verdicts are
gathered here.

| Grouping | Adverse consequence shown? |
|---|---|
| Migrations: data transformation, per-clone provisioning, repair shared with `doctor`, shared constants, execution evidence, asset refresh, one-time notification, the mechanism's own bootstrap | **Yes.** Twelve below-floor migrations have to stay for five different reasons; the "never edit a shipped migration" rule, right for evidence, is applied to live code and generates superseding pairs. The floor branch, unmerged at the pin, prunes and does not regroup. |
| `doctor`: diagnostics, garbage collection, destructive prune, record repair, closing abandoned attempts | **Partly.** The destructive member needed its own decision record after three defects in a week. |
| `meta.json`: identity, intent, recipe, workspace shape, landing facts, acceptance, retention | **Yes.** Two landing signals in one file; a squash landing rewrote other Missions' state [H]. |
| `finalize-tasks` and the `agent tasks` group | **Yes.** An external contract break. |
| Everything is a pack artefact kind | **Mixed.** Beneficial for distribution and integrity. Adverse for lifetime and authority: one update rule covers a style hint and a running Mission's step definition. |
| Everything is a directive | **Adverse by default**, harmless once a project activates a selection. |
| Charter activation package | **Yes** (119 files grouped by "touches the charter directory"). |
| One `actor` field for role, profile, tool, model and human name | **Adverse for authority**, harmless for display. |
| Fifteen row kinds in one status log | **Mostly harmless to mildly adverse**; a stated latent risk (a reducer change altered landing verdicts four times in two months [H]). |
| One events package for all families | **Harmless to beneficial.** |
| `tests/architectural` | **Beneficial as a mechanism**; guarantees and arrangements cannot be told apart by location. |
| Uniform pin shape; uniform relation graph | **Beneficial.** |
| Kernel | Counterexample: grouped by guarantee. |

The pattern is real and is not a general law. Where a grouping serves one
operational purpose (distribute, verify, run on every change), it helps.
Where one rule about lifetime, authority or mutability is applied to
everything in the group, it hurts. That is a usable test, and it is narrower
than "group by purpose and lifetime".

## What the executed probes add

Eight probes ran the real CLI in throwaway repositories
([operational evidence](./operational-evidence.md)). All used one topology
(`lanes`), one Mission Type, two Work Packages, one clone and no remote.
Each is [X] for what it shows and says nothing beyond that set-up. No probe lost
or corrupted data through a crash or a failed landing. One reviewed change
was overwritten silently by an out-of-scope edit that landed through a
reviewed conflict resolution (F7).

| Probe | What it shows | Bears on |
|---|---|---|
| P-1 Interruption and resumption | A second actor is refused while a claim stands. A claim never expires and a dead process id is recorded but not checked. Takeover needs a force. The departed actor's committed and uncommitted work survives in the reused worktree. After takeover the snapshot still names the first actor as implementer; the move-time gate let the second actor approve their own completion with a force, and the landing gate refused it. | `UCap-06`, `UCap-07`: identity and partial results survive an interruption on this path, so `UCap-07` is **satisfied here**. "Who implemented this" has two answers after a takeover. Independence is enforced at landing and can be forced past earlier. |
| P-2 Direct invocation and coordinated pursuit | Separate records, states and actors. A direct operation's close accepts a commit id and an artefact path that do not exist. A free-form operation cannot be correlated with a Work Package claim. Uncommitted operation records later blocked a Mission command with a dirty-tree refusal. | `UCap-02`, `UCap-08`: confirms by execution that the two arrangements share no work semantics, and that they interfere through the working tree. |
| P-3 Retirement while still needed | Force-cancelling an approved package that an approved dependant was built on proceeds. Deleting a lane branch out of band is invisible to the board and to `doctor`. Landing then refuses both, and the approval event's recorded commit was enough to recreate the branch. | `UCap-14`, I-05: the need is protected *at landing*, not when the retirement happens. A dependant learns late. |
| P-4 State reconstruction | Deleting or falsifying the snapshot changes no read; the log wins and the next write repairs the snapshot. Reordered or duplicated lines are harmless. A torn line is a located refusal. A deleted middle event or a truncated tail shows only as drift against a snapshot that still exists; after re-materialising, validation passes and the next command commits the shortened log. | `UCap-11`, `UCap-12`: **precedence is satisfied** by execution. **Completeness and gap detection are not satisfied in the tool**: git history is the only witness. This turns an "insufficient evidence" into a finding. |
| P-5 Concurrent contributions | Overlapping ownership between independent packages is refused at planning. Afterwards an out-of-scope edit draws a warning and commits. The printed review range is filtered to the package's own paths. At landing the conflict was refused with full rollback and a recipe that worked; after the reviewed resolution, the out-of-scope value landed and the owning package stayed `done` with its approved content absent from the target. | `UCap-16`, I-08, D-08: nothing was reversed *silently* in the sense that a reviewed commit carried it, yet no mechanism connected the outcome to the owning package. Ownership is a planning-time guarantee and a commit-time advisory. |
| P-6 Partial success across destinations | A target conflict, a stale lane and an abort after a kill each restored every reference, with a per-reference table. After a kill between the squash and the bookkeeping, resume was blocked by a lock with no owner; with the lock removed by hand, it rolled the target back and a further run landed correctly. Not tried with a published target. | `UCap-16`, UJ-08, UJ-17: rollback is real on this path. Recovery from the one mid-way state tried is rollback and redo, and needed knowledge of the lock file. |
| P-7 Refusals and remedies | Of seven printed remedies followed literally, five worked. The two that did not concerned where a conflict must be resolved and an automatic rebase that did not happen. | D-09, D-13: the convention holds most of the time and is checkable. |
| P-8 Governance under changing context | Governance is resolved live. Adopting a charter mid-Mission changed how an identical dispatch was routed, made the analysis report stale so that resuming an in-progress package was blocked, and grew that package's prompt from 182 to 619 lines. The status log records nothing about which governance applied; the operation record keeps a hash. | `UCap-03`, `UCap-19`, UJ-12: a change takes effect at once, with a freshness gate as the only signal, and what applied earlier cannot be reconstructed. |

Three readings [I]:

- **Enforcement is concentrated at landing.** Independence, dependency on a
  cancelled package, a destroyed lane and out-of-scope conflict were all
  caught there and not earlier. That keeps earlier steps light and makes
  landing the place where everything is learned late. It is a coherent
  design choice with a cost, not a defect.
- **The log is authoritative over the snapshot and unprotected against its
  own shortening.** Git is the integrity layer. That is adequate where the
  log is committed promptly and tells against any arrangement that moves the
  log away from git without replacing what git provides.
- **The heavy machinery did observable work.** Approval stamps, review
  windows and reconciliation each stopped something specific in P-3, P-5 and
  P-6. That is evidence against reading them as accumulated accommodation.

## Selected journeys

The journeys are used as probes, not as a checklist. Seven were read
against the evidence because they cross the boundaries above. The readings
are this synthesis's [I]. Executed evidence, where there is any, is on
[operational evidence](./operational-evidence.md).

| Journey | What the existing ecosystem allows, prevents or forces | Verdict |
|---|---|---|
| UJ-01 A simple individual undertaking | An Op: one record with a start and a completion and nothing else required (`CC-02`) [O], governance context attached. Nothing elaborates it if the work grows (`UCap-02`). | **Satisfied** for simplicity (D-01, AC-01.2). **Not satisfied** for growing without restart. |
| UJ-03 Collaborative work in a shared environment | The `single_branch` topology shares one checkout, one package at a time; Switchyard records a refusal while it is occupied (`WRITE_CHECKOUT_OCCUPIED`) [H]. Jointly held work has no representation. | **Partially satisfied.** Sharing is sequential. |
| UJ-07 Continued work after resource retirement | Proof obligations, work-tip references and a hold on a cancelled lane that a live lane depends on. Qualified for one removal path. | **Partially satisfied.** |
| UJ-08 Interrupted incorporation and concurrent modification | Gate, then mutate; compare-and-swap ref advance; one rollback authority that never moves a tip it did not write. A second executor without rollback. | **Partially satisfied**; a strong existing answer, on one of two paths. Read, not exercised. |
| UJ-10 Asynchronous decision referral | A durable decision record that blocks a step; pending is not approval. No entitlement. | **Partially satisfied.** |
| UJ-14 Coordination without version-control infrastructure | Not possible. Git is the store, the transport and the lock scope. A version-control abstraction with one backend had no consumer and was removed between the pins. | **Not satisfied.** Whether it should be is an Architect question: see [architectural feedback](./architectural-feedback.md). |
| UJ-17 Partial success across destinations | Status writes are lock, append, commit; settlement is compensated; landing has a rollback authority. Evidence relies on branches the tool never publishes. | **Partially satisfied** inside one repository; **not applicable** across independent stores, because there is only one. |

Journeys UJ-13 and UJ-16 (separate records, user-managed relocation) are
not satisfied and are discussed under `UCap-15`. UJ-05, UJ-06, UJ-09, UJ-11,
UJ-12 and UJ-15 were not read against it: the evidence gathered does not bear on them
enough to say more than "no evidence".

## Invariants

The eight candidate invariants are distinctions. The question for each is
whether the existing ecosystem keeps the two facts apart or infers one from
the other. The readings in this table are the synthesis's own [I]; no line
of the investigation made them.

| Invariant | Kept apart? |
|---|---|
| I-01 Termination does not establish fulfilment | Nothing represents fulfilment, so nothing infers it. Vacuous. |
| I-02 Production does not establish acceptance | **Kept apart.** Review evidence and acceptance are separate records and separate gates. |
| I-03 Acceptance does not establish incorporation | **Kept apart.** The approval stamp bounds what may land; landing is its own act. |
| I-04 Incorporation does not establish permission to retire | **Kept apart where the obligations bind.** Elsewhere teardown follows landing in one command, and the two "landed" signals show where the inference leaks. |
| I-05 Retirement does not extinguish dependencies | **Partly.** Protected within a Mission by tip references and the dependency hold; not across Missions. |
| I-06 Historical evidence does not establish present applicability | **One relayed case** in the upgrade ledger where it was not [R]. Elsewhere, no evidence. |
| I-07 Technical capability does not confer authority | **Kept apart, with one side empty.** |
| I-08 An operation must not silently reverse independent changes | **Kept**, and heavily defended in Core (read, not exercised): exact-path commits, compare-and-swap, a rollback that refuses foreign tips. One confirmed fail-open path, in flight. |

Three are kept apart, two partly, one not (one relayed case), and two are
vacuous or one-sided. That is some evidence for the first working
hypothesis. It is also evidence that the invariants were
largely abstracted from this implementation's hard-won distinctions, which
weakens them as an independent test of it.

## Limits

- The comparison inherits every limit of the evidence pages. In particular:
  the record statistics describe one repository, the tool building itself;
  landing, rollback and the destructive guard were read, not exercised, by
  the capability line; `src/charter` internals, the Java services and the
  prompt layer were sampled thinly.
- The class and verdict columns are this assessment's judgement. Two
  investigators classifying the same capability might differ by one class.
- "No consumer" and "absent" mean within the four repositories at the pins.
  Hosted services and other clients were not inspectable.
- The lines share sources and a commissioning context. Agreement between
  them, and with the earlier research they reuse, is not independent
  corroboration.
