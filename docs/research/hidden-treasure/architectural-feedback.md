---
title: "Hidden Treasure: architectural feedback"
description: What the investigation returns to Wayfinder - proposed refinements, responsibilities found, open decisions the evidence narrows, and questions that look unnecessary.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, hidden-treasure, architectural-feedback, worklist]
related:
  - research
  - context/architect-direction-2026-12-11-hidden-treasure
  - architecture/domain/untangled-kitty-reconciliation
  - architecture/domain/capability-and-collaboration-views
---

# Hidden Treasure: architectural feedback

> [!WARNING]
> **Research evidence and recommendations. Not guidance, not architecture,
> not a decision.** This page returns findings to the reference, as the
> baseline instruction anticipates ("identifying omissions or weaknesses in
> the reference itself"). It changes no architecture page. Every item is a
> proposal for the Architect, and items marked *Architect judgement* cannot
> be settled by evidence. Nothing here is ratified.

This is deliverable F of the
[commission](../../context/architect-direction-2026-12-11-hidden-treasure.md).
The reasoning behind each refinement is on the
[architectural review](./architectural-review.md) (`AR-n`, `K-n`); the
implementation evidence is on the
[capability assessment](./capability-assessment.md) and the pages it links.

One pointer paragraph was added to
[domain questions](../../architecture/domain/questions.md) and one entry to
the [research programme](../../plans/research-programme.md), so the
findings can be found from the existing lists. No other architecture page
was changed.

## 1. Proposed corrections and refinements

Ordered by consequence for an assessor or an implementer, not by size.

| # | Refinement | Why | Kind |
|---|---|---|---|
| F-01 | **Say which layer leads.** The solution-space pages of 29 November to 1 December (Mission Engine as an interpreter of configured state machines, execution mediated through Events, INV-02, INV-03, INV-08, QA-06, QA-08, the Mission Coordination canvas) and the direction of 11 December give opposite verdicts on the same feature. State derived from an event log is required by one and "not to be assumed" by the other. Either demote the earlier layer to "one candidate realisation for recipe-informed, durably recorded coordination", or keep the interpreter as an optional capability above a small arrangement-independent floor. | `AR-1`. The capability evidence adds: Core's lane machine and event fold are adequate *within Missions* and absent for direct work, whose records are the more numerous. An engine-first reading would make all work pay for what coordinated work uses. | Architect judgement |
| F-02 | **Reword four guarantees to forms that can be established.** History: precedence for what is recorded, divergence detectable by comparison with the contribution, recordedness an obligation governance may impose. Availability: declared needs are honoured or renegotiated before retirement; undeclared needs are unprotected; retirement is reported. Applicable expectations: a conflict between contexts is itself an answer ("not established") and is referred. No silent overwrite on retry: relative to an arrangement that can detect prior effect, declared per arrangement. | `AR-2`. The review argues [I, untested] that as worded a realisation with distributed destinations would fail them, and the failure would be charged to the realisation. The history argument does not apply where destinations coincide, which is the existing arrangement. The existing ecosystem appears to meet the weaker forms in several places [I] (replay of 860 logs; proof obligations before removal; compare-and-swap). | The review's argument for the infeasibility; Architect judgement for the wording |
| F-03 | **Give every guarantee the form the existing decision records already use.** Core's destructive-operation record states eight numbered obligations, the caller they bind now, and the callers still to adopt them. That is a guarantee with an obligor, a beneficiary, an applicability and a known gap. | Answers the open question on the form of a guarantee (UK-68) with an existing practice instead of a new schema. The second half of desideratum D-16 ("guarantees available through particular arrangements remain explicit") is the same idea and is under-used. | Evidence supports; Architect to adopt |
| F-04 | **Describe ADR-0004's target or qualify it.** The accepted record has Core adapt to "the intended Charter and Events contracts". The logical architecture says the intended Events contract is not yet described. In the repositories, Events mirrors Core's lane machine at a named Core commit, and the Charter service differs from the running Python in 111 recorded, deliberate ways. | An accepted decision points at a target the review reads as not yet described, and at the pins the components differ from it in both directions. The review read only part of that record. | Architect judgement |
| F-05 | **Give retirement, recovery and custody of results a place.** The capability view has no row for either, and no interaction for stating a need or learning that a contribution is gone. This is where the recorded incidents concentrate and where the existing ecosystem has its densest, most hard-won capability. | `AR-4` and the omissions table. One alternative decomposition, by purpose, authority and lifetime, is on the review. | Architect judgement, informed by evidence |
| F-06 | **Separate what "Events" is asked to be.** Notification, durable record, current-state answer and work dispatch differ in every property a contract would state. Kitty Events already separates three durability classes (journal, volatile, durable live work) by purpose and lifetime, enforced by type sets. | `AR-5`. An existing design the reference has not used. | Evidence supports; Architect to decide the split |
| F-07 | **Separate binding governance from advisory recipes inside Charter.** The direction already says governance *refers to* a Mission Type. In the packs, one update rule ("applies at once") covers a style hint and a running Mission's step definition, and a Charter decision record has had to carve the second out as an open question. | `AR-6`, with a matching observation from the implementation side made without knowledge of the review. The review read the Charter domain page by outline only; the point may already be answered there. | Architect judgement |
| F-08 | **State a default for who answers.** The model leaves judgement with actors and names no one who answers for an Undertaking or who may accept a result. The implementation has the same hole: every approver, acceptor and resolver is an asserted string. | `AR-7`. Reference and implementation agree in what they lack, which is weak evidence that the gap is real and not an artefact of either. | Architect judgement |
| F-09 | **Demote the placement roles to roles of one family of arrangements.** Target, Contribution and Coordination generalise a branch triple. They have referents where results are incorporated into a shared product, and may have none for research or selection work. UJ-13, UJ-16 and UJ-17 read as acceptance criteria for a placement feature in journey form. | `AR-9`. Useful for assessing that feature; not evidence that the domain has three destinations. | Evidence can test against UJ-05, UJ-06, UJ-14 |
| F-10 | **Shrink the reference to what an assessor uses.** The decision; the ten direction rows; I-01 to I-08; a floor for work; the assumed interpretations stated as choices; about nine consequential questions. | Section 5 below. | Architect judgement |

## 2. Responsibilities and relationships the investigation found

Things the existing ecosystem does, or operational experience shows are
needed, that the reference does not yet name.

| Found | Where | Proposed standing |
|---|---|---|
| **Override as a recorded exception.** A transition may be forced with an actor and a reason; a force cannot waive a required review reference or invent a starting state. About one transition in eight is forced, falling over time. | [Core](./existing-capabilities-core.md), `CC-04` | An existing answer to derogation (UK-60): legitimate exception is recorded and bounded, and its rate is evidence about the rule. Worth stating as a pattern. |
| **Three predicates about an ending.** Terminal, acceptable and provenance are separate: a cancelled package is terminal, and an acceptable ending only with operator-authored provenance. | `CC-04` | A sharper statement of "endings are distinct" than the reference has. |
| **Non-acceptance and rework.** The implementation has edges back from review to work; the reference's six endings have no "not accepted". | `CC-04`; review omissions | Missing ending. Whether rework is a further attempt, a changed Work Package or a new one is unstated. |
| **Qualification as a property of a guarantee.** The same mechanism is qualified for one caller and merely available to four others. | `CC-16` | The reference distinguishes invariant, candidate guarantee and hypothesis. It needs "qualified on which path". |
| **Layered composition with a tighten-only rule and provenance per layer.** Organisation, project and Mission layers compose; a lower layer may tighten and not relax; each item records its source. | [Governance and events](./existing-capabilities-governance-and-events.md), `G-03`, `G-20` | An existing composition rule for governance scopes, which the reference says it lacks (UK-23). Two vocabularies exist for it; the idea is one. |
| **Which copy is the record.** For a meaning held in more than one component, someone must say which copy is authoritative today. | `G-03`, `G-04`, `G-18`, `G-19`, `E-05` | A collaboration relationship between components that the reference does not have: authority over a shared meaning during a transition. |
| **Unrealised capital.** Designs that are built, tested and run by nothing. | `G-17`, `G-18`, `E-04`, `E-11` | A category beside the commission's six. Their value is prospective. |
| **Boundary between undertakings sharing a place.** Work on one Mission has changed another's records. | [Independent Lives](../independent-lives/00-synthesis.md) [H]; isolation work in flight | Necessary relationship, absent from the reference. |
| **Elaboration as an operation.** Turning direct work into coordinated work without restarting. | `CC-02`; [assessment](./capability-assessment.md) `UCap-02` | The reference states the intention. Nothing exists to compare it with, so the intention is untested. |
| **Refusal with a named remedy, and "the printed recovery runs as printed".** A refusal carries a code, a reason and a next step, and the release work treats a remedy that does not work as a defect. | `CC-25`; [remediation](./remediation-relationship.md) | An existing collaboration convention between tool and actor. It realises D-09 and D-13 better than any mechanism the reference proposes. |
| **Query never mutates.** Asking what to do next does not change state. | `CC-09` | Small, sound interface rule. |

## 3. Open decisions the evidence helps with

By topic of the
[architectural worklist](../../architecture/domain/untangled-kitty-reconciliation.md#architectural-worklist).
"Helps" means narrows; none of these is decided by evidence.

| Topic | What the evidence adds |
|---|---|
| Arrangement semantics | The existing ecosystem *is* a binary partition: a piece of work is a Mission or an Op from its first command, and nothing changes one into the other. The direction's "names, not a partition" is therefore a real change with a real beneficiary, not a restatement. Conversely, defining the two names precisely (UK-01, UK-02) would import the partition back. |
| Shared Work Package properties | No work semantics are shared today. The properties both existing arrangements already record are identity, the actor, a start, an ending with an outcome, and a governance context. That is a candidate floor found in practice. Review, dependency and acceptance are on one side only. |
| Allocation and participation | Allocation in practice is self-selection by claim, to one claimant, with a typed conflict. Offered work exists implicitly; jointly held work does not exist. A single-claimant rule is what the tool enforces, not what the domain requires. |
| Guarantees and independent lifetimes | Guarantees in practice are owed by the tool, to whoever holds unlanded work, on a named path. In earlier research the lifetime hypothesis explains three of sixteen incident rows, partly explains three and does not explain seven; six lifetime pairs were read, not run, as already kept apart [H]. It is a useful caution and, on that evidence, a weak organising principle. The narrower finding holds better: harm follows *one rule applied to a mixed group*. |
| History authority | Replay of real records is consistent with sufficiency for recorded lane state (a self-consistency check); precedence is by design. Completeness and gap detection are not established, and the review argues [I] they cannot be in general. "Authoritative" can safely mean precedence. |
| Governance contexts | A composition rule exists (layers, tighten-only, provenance). A governance *change signal* exists only in a contract nothing consumes. Reconstructing the governance that applied to past work is recorded upstream as an open gap. |
| Governance failure and exceptions | The force contract is a worked model of bounded, recorded exception. Pending is not approval holds mechanically for decisions. Silence and refusal by an actor have no representation. |
| Domain placement | The adequate capabilities are the ones indifferent to where files live; the fragmented ones are tied to workspace shape. That supports a boundary between *custody of results and records* and *coordination of work*, and does not by itself say where the boundary goes. |
| Vocabulary | "Op" in the tool is a directly invoked, governed, recorded act. It will be matched to Governed Operation by sound. The match is close enough to mislead: an Op has no work semantics, and the reference's Governed Operation is meant to share them. |

## 4. Decisions that remain the Architect's

| Decision | Options in brief | Where discussed |
|---|---|---|
| Which layer leads where 29 November and 11 December differ | Demote the earlier layer; layer it as optional; keep both with a banner | `AR-1`; F-01 |
| Atomicity or separation for coordination records | Co-locate with the product (one commit, review noise) or separate (clean review, partial success is normal) | [Options](./evolutionary-options.md#2-coordination-records-live-on-the-branches-that-carry-the-product); Switchyard AD-2, AD-3 |
| The floor for work under any arrangement | Intrinsic properties only; or the first commission's wider "same execution semantics" | `AR-10`; options, slice E |
| Who answers for an Undertaking, and who may accept | Establisher by default; or left to governance per context | `AR-7`; F-08 |
| Which copy is the record for each multiply-held meaning | Per meaning: lane machine, Mission Type, ordering, activation, override permission | Options, slice B |
| Whether direct work should carry review, independence or acceptance | Nothing by default with the ability to add; or a minimum | `CC-02`; options 3 |
| Whether coordination without version control (UJ-14) is a requirement or a counter-probe | Requirement; design constraint only; drop | [Assessment](./capability-assessment.md#selected-journeys) |
| Whether decision authority is to be represented at all, or left to the organisation outside the system | Represent; record assertions honestly; leave out | Options 4 |
| The standing of the Charter service | Target contract; recorded design knowledge; parallel product | F-04; `G-18`, `G-19` |

## 5. Questions that look unnecessary or disproportionate

The architectural review tested each open question with "would an actor, or
an assessment finding, change pending the answer?". It read six of the
seventy entries in full, so its sorting is a judgement [I]. This synthesis
then looked, as its own reading [I], for any question the review dismissed
that the implementation shows to matter. It found one with a practical
edge: vocabulary, because the tool's "Op" will be matched to Governed
Operation by sound (section 3).

**Consequential, by the review's judgement (about nine of seventy):** who answers
(UK-57); which sense of authoritative (UK-10); obligor and release condition
(UK-68 with UK-11); the arrangement-independent floor (UK-55 with UK-09);
silence, refusal and conflict (UK-60 with UK-36 and UK-66); self-acceptance
(UK-65); whose act incorporation is (UK-15); concurrent attempts and
irreversible work (UK-63); a home for record and custody (UK-67).

**Candidates for removal, by the review's judgement (six of seventy read in full):** the definitions of Mission and Governed Operation
(UK-01, UK-02), since the names carry no obligation; UK-54, UK-33, UK-70,
UK-08, UK-21, UK-22, UK-07, UK-59, UK-39, UK-69, UK-37, UK-28; the twelve
questions on the methodology (UK-40 to UK-51) as items on an *architectural*
worklist; DA-13; open decision D-16.

**Disproportionate in form.** The review measured the reference: 29 domain
pages and 1.37 MB; one reconciliation page of 3,602 lines of which about
eighty state the current understanding; seventy questions cited 1,409 times;
four registers of open questions; the same capabilities, interactions and
scenarios each held in three or four forms; "Proposed here" 207 times; no
accepted decision record about the problem domain. The risk is practical:
an assessor or an implementing agent treats a register as a requirement;
changing a concept costs hundreds of cross-references; fidelity of
provenance stands in for deciding. This is the Purpose-before-proxy
directive applied to the reference itself.

Two qualifications. The review judged fitness as an assessment reference
and did not weigh the audit value of the provenance apparatus. And this
investigation adds nine pages of its own; they are kept under research,
outside the architecture, for that reason.

## 6. What the investigation did not find

Stated so that absence is not read as agreement.

- No evidence that any adequate existing capability should be replaced.
- No evidence, within the four repositories, of demand for storage
  independence or for coordination without version control.
- No evidence that the solution-space layer's engine is needed for direct
  work.
- No case where the reference's intended direction was contradicted by a
  guarantee the existing ecosystem relies on. The conflicts found are
  between the reference's two layers, and between its wording and what any
  arrangement can establish.
- No independent corroboration. The reviewers of the reference, the earlier
  research and this investigation share sources and a commissioning context.
