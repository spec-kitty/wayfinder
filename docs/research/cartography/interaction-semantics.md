---
title: Interaction semantics
description: Eight principal collaborations between the domains, each set out by purpose, inputs and outputs, meaning, authority, guarantees, failure and retained autonomy, with its standing.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [research, historical-record, domain-architecture, collaboration, semantic-contract]
audience:
  - profile: architect
    guidance_text: Read the Standing column first. The rows that say nothing is stated in any source are the findings, and the open questions at the foot collect them.
  - profile: software-engineer
    guidance_text: These are meanings and responsibilities, not interfaces. Nothing here is a message, an event name, a schema or an API.
  - profile: kitty-maintainer
    guidance_text: Find the interactions your component takes part in, and check what is confirmed against what is only proposed here before relying on it.
  - profile: innocent-bystander
    guidance_text: Each section says in plain words what two parties ask of each other, who decides, and what nobody has yet said.
related:
  - research
  - architecture/domain
  - architecture/domain/collaboration-catalogue
  - research/cartography/questions
  - research/founding-solution-architecture/coordination-semantics
  - architecture/invariants
  - context/architect-direction-2026-12-07-cartography-clarification
---

# Interaction semantics

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> the [collaboration view and
> catalogue](../../architecture/domain/collaboration-catalogue.md). Only this
> note, the frontmatter and link targets have changed, and the pages it links
> to have been rewritten since.

The [collaboration catalogue](../../architecture/domain/collaboration-catalogue.md) lists single
exchanges. This page groups them into eight collaborations that mean something
as a whole, and says for each what is established and what is not.

The eight are a selection made here (**Proposed here**); no source names
them. Between them they take in every catalogue row except X-32, a change in
organisational responsibility. That row originates with the organisation
itself and is taken in by the organisational domain, so it has no counterpart
interaction between domains. The handover also lists "contextual changes" as
incoming to work context; that has no catalogue row and so appears in none.

*View: domain decomposition.*

> [!NOTE]
> **Semantic contracts, not technical ones.** The Architect's
> [clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md#architectural-emphasis)
> says: "Distinguish semantic contracts from their eventual technical
> representations." A semantic contract says what is asked, what the answer
> means, who decides and what may be relied on. It says nothing about
> transport, format, storage, timing or which component takes part. Any
> interaction below may turn out to be a conversation, a document that is read
> or a human practice: "Do not assume all information exchanges require
> asynchronous events." The identifiers `X-nn` point at catalogue rows and
> name nothing built.

**What is committed to, and what coordinates it.** An Undertaking is the
pursuit of an Objective within an established scope, independent of the
arrangement that coordinates it; Mission and Governed Operation are names
for recognisable arrangements, not a partition and not the commitment itself
(**Decision (Architect)** and **Direction, 11 December 2026**;
[baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking);
[undertakings and coordination](../../architecture/domain/undertakings-and-coordination.md)). The
interactions below are described accordingly. Where an earlier source said
"Mission" for what is now the Undertaking, its words are quoted and the
current reading is given beside them. The eight have been re-read for this
change of terms; they have not been re-examined against the rest of the
direction, which is set out on the
[capability and collaboration views](../untangled-kitty/capability-and-collaboration-views.md#collaboration-view).

## How to read the tables

Each interaction has the same seven rows, in the order the clarification
gives. The third column gives the standing, using the marks defined on the
[hub](../../architecture/domain/README.md): **Confirmed**, **Candidate**, **Proposed here** and
**Open**. Where a cell says that something is not stated in any source, it
means exactly that. It is a finding, not an omission, and nothing is filled in
to hide it.

The guarantees row cites existing expectations by identifier. Invariants
(`INV-nn`) and quality attributes (`QA-nn`) are candidates in their registers,
so citing one never makes a statement **Confirmed**; a statement is marked
**Confirmed** only where a record of the Architect's direction says it. No
expectation is added or changed on this page.

Terms are not defined here. See the glossary for
[coordination](../../context/glossary.md#coordination),
[execution](../../context/glossary.md#execution),
[the domains](../../context/glossary.md#domains-of-the-problem-space),
[Charter and its content](../../context/glossary.md#charter-and-its-content),
[authority](../../context/glossary.md#authority-and-architectural-knowledge)
and [Guide, Signpost, Signal and Guard](../../context/glossary.md#behavioural-influence).
Capabilities are treated separately, on
[capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md).

## 1. Commissioning an undertaking

Strategic coordination to operational coordination. Rows X-02, with X-01 and
X-03 for later changes to what was commissioned.

| Aspect | What is established | Standing |
|---|---|---|
| Purpose and contribution | Turns work that was only considered into a committed Undertaking. The handover said it of the Mission: "A Mission comes into existence through commitment to pursuing its objective, not merely through considering possible work." That commitment is now what makes an Undertaking. | The handover's statement **Confirmed** (3.1). Its subject read as the Undertaking: **Direction, 11 December 2026**. Commissioning as the word for it is **Candidate** (3.2). |
| Semantic inputs and outputs | In: an Objective and a decision to commit to pursuing it. Out: an Undertaking that operational coordination now carries, under whatever arrangement suits it, from direct invocation to elaborate coordination. Later: a revised Objective or a changed priority. | The Objective preceding the undertaking is **Confirmed** (3.1). That the output is the entry to operational coordination is **Candidate** (3.5). That the arrangement is not fixed by the commitment: **Direction, 11 December 2026**. |
| Meaning and provenance | The decision means that a commitment exists, not that work has started: "Commissioning and commencement need not coincide." It comes from whoever is entitled to commit. Whether the Objective must be stated with it is not settled. | First part **Confirmed**. Provenance and the stated Objective are **Open** ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)). |
| Responsibility and decision authority | Humans hold authority over objectives. "Deciding which undertakings to commission" is a concern of strategic coordination. Who commissions, and whether strategic coordination is always involved, is not settled. A reading: operational coordination does not commission the undertakings it is given; work that a coordinating actor spawns within an undertaking may complicate that. | Human authority **Candidate** ([INV-12](../../architecture/invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step)). The concern **Confirmed** (3.4). Who commissions **Open** (DA-08): "The precise collaboration contract and allocation of commissioning responsibilities remain open." The reading is **Proposed here**. |
| Applicable guarantees | INV-12 and [QA-11](../../architecture/quality-attributes.md#qa-11-usability). No guarantee specific to commissioning exists. | **Candidate** (registers). |
| Failure and uncertainty | "A declined proposal is not a cancelled Mission, and a deferred one is not a suspended Mission": a proposal not taken up is not an Undertaking ended. What happens when a commitment cannot be taken up, or when an Objective or priority changes under an Undertaking in flight: not stated in any source. | First sentence **Confirmed** (3.2). The rest **Open**. |
| Autonomy retained | Operational coordination decomposes the work and decides progression. The hypothesis is that commitment can exist before anyone is assigned. How much latitude the commissioned side has over scope and timing: not stated in any source. | Decomposition **Confirmed** (3.5). Hypothesis **Candidate** (3.2). Latitude **Open**. |

## 2. Asking what applies

Any participant and the Charter domain. Rows X-29, X-16 and X-19.

| Aspect | What is established | Standing |
|---|---|---|
| Purpose and contribution | Lets anyone find out which ways of working, governance and definitions apply to a piece of work, without needing a particular tool or the Mission Engine. | **Confirmed** (handover, 3.7; [Charter](../founding-solution-architecture/charter.md#what-usable-on-its-own-means)). |
| Semantic inputs and outputs | In: a question about a piece of work in its context. Out: what applies, here and now; and an account of why it resolved as it did, or why it could not. | The three exchanges are named in the handover (section 8). What the context of a question consists of is **Open** (the [composition questions](../../plans/charter-composition/questions-and-approaches.md)). |
| Meaning and provenance | The answer states applicability. It is not a finding that work complies, and it is not a decision. It is read here as a [Guide](../../context/glossary.md#behavioural-influence). That reading does not settle whether a given answer advises or binds, which no source states (see the last row). That each item can be traced to where it came from is a responsibility the Charter domain page proposes. | Applicability is not compliance: [handbook distinction](../../handbook/distinctions.md). Reading the answer as a Guide: **Proposed here**; the four forms of influence themselves are **Confirmed** ([clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md#behavioural-influence)). Tracing each item: **Proposed here**. |
| Responsibility and decision authority | The Charter domain determines what applies. Who holds an authority that a rule names is the organisational domain's to say. The asker keeps responsibility for what they then do. | Charter determining the applicable Mission definition is **Confirmed** ([coordination semantics](../founding-solution-architecture/coordination-semantics.md#a-generic-interpreter): "The Architect has confirmed all of this"); as a general expectation it is **Candidate** ([INV-02](../../architecture/invariants.md#inv-02-charter-determines-what-applies)). Who holds a named authority: **Candidate** (handover 3.7, "Candidate collaboration distinction"). The last is **Proposed here**. |
| Applicable guarantees | INV-02 and [INV-07](../../architecture/invariants.md#inv-07-four-separate-questions-about-execution). The composition material's candidate guarantees stay outside the registers. | **Candidate** (registers). |
| Failure and uncertainty | Resolution diagnostics exist as a candidate exchange. What an asker may or must do when no answer can be resolved, or when the answer is ambiguous or conflicting: not stated in any source. | Diagnostics **Candidate** (section 8). The rest **Open**. |
| Autonomy retained | Guidance informs judgement and does not replace it. Whether a given item binds or only advises depends on what it is; the handover names rules, guidelines and practices without saying how they differ in force. | First sentence: [handbook distinction](../../handbook/distinctions.md). Difference in force: not stated in any source; see [behavioural influence](./behavioural-influence.md). |

*One realisation.* The Architect's direction that "The Charter service is
authoritative", with what it says about local copies and discrepancies, is
about one realisation of interactions 2 and 3, not about their semantics; see
[Charter](../founding-solution-architecture/charter.md#authority-and-local-copies).

*Elaborated elsewhere.* Contextual guidance resolution and operational
selection are elaborated on [Charter's collaboration contracts](./charter-collaboration.md#contextual-guidance-resolution).

## 3. Governance and definitions changing under work in flight

The Charter domain to operational coordination, collaborative execution and
operational awareness. Rows X-17 and X-18, caused by X-30 and X-31.

| Aspect | What is established | Standing |
|---|---|---|
| Purpose and contribution | Keeps work in flight under the governance that applies now, while still letting what applied earlier be known. | **Confirmed** ([Charter](../founding-solution-architecture/charter.md#live-governance-and-historical-provenance)). |
| Semantic inputs and outputs | In: a decision to adopt or change governance; a revision of what could be adopted. Out: the fact that the governance in force changed; the fact that a reusable definition changed. | Named in the handover (section 8). Producers of the inputs are readings in the catalogue. |
| Meaning and provenance | A governance change is a fact about a decision already made by whoever adopted. A definition revision is a different thing: "Changing applicable governance is not necessarily equivalent to changing the lifecycle of an undertaking already in progress". What applied at an earlier moment should be reconstructable; no means is chosen. Whether something that applied then still applies now is a separate assessment. | **Confirmed** (Charter page, as above). Whether a definition that work in flight follows changes under it is **Open** ([D-07](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter), stated for a running Mission). The last sentence: **Direction, 11 December 2026**. |
| Responsibility and decision authority | Adoption needs someone entitled to adopt; who that is has not been settled. Declared lifecycle states and their meanings belong to work definition, and the current state of work in progress belongs semantically to coordination. Coordination interprets what Charter defines. | That adoption is an authorised decision is the catalogue's reading of X-30, **Proposed here**; entitlement is **Open** ([D-13](../../plans/open-decisions.md#settled-earlier)). The split of lifecycle states is **Confirmed** (ruling C-25, among the [rulings](../../plans/strategic-design-conflicts.md)). Interpretation is **Confirmed** of the Mission Engine ([coordination semantics](../founding-solution-architecture/coordination-semantics.md#a-generic-interpreter)) and **Candidate** as an expectation (INV-02). |
| Applicable guarantees | INV-02. "Historical reproducibility and live governance are complementary capabilities, not mutually exclusive alternatives" is direction, not a registered expectation. | INV-02 **Candidate** (register). The direction **Confirmed** (Charter page, as above). |
| Failure and uncertainty | Not stated in any source: what work under way must do when governance changes; what happens to work that complied before the change and would not after it; whether those who adopted an earlier revision of an offering must be told. | **Open**. |
| Autonomy retained | Not stated in any source. A reading: a participant who learns of a change keeps the same latitude as in interaction 2, since the change is a fact and carries no instruction. | **Proposed here**, on the catalogue's reading of X-18 as a fact. |

*Elaborated elsewhere.* Governance or activation revision during ongoing
work is elaborated on [Charter's collaboration contracts](./charter-collaboration.md#governance-or-activation-revision-during-ongoing-work).

## 4. Requesting work and reporting what happened

Operational coordination and collaborative execution. Rows X-08, X-09, X-20,
X-21 and X-22.

| Aspect | What is established | Standing |
|---|---|---|
| Purpose and contribution | Gets work done by participants, and returns an account of it that coordination can weigh. | **Confirmed** ([coordination semantics](../founding-solution-architecture/coordination-semantics.md#event-mediated-execution)). |
| Semantic inputs and outputs | Out from coordination: an allocation of responsibility for a Work Package; a request for delegated work. Back: an outcome; a contribution; an observation. | Request and outcome **Confirmed** (coordination semantics, as above). Assignment's line with commissioning is **Open** (DA-08). Whether allocation is always to one actor, and how offered or jointly held work is described, is **Open** ([UK-64](../untangled-kitty/untangled-kitty-reconciliation.md#uk-64-jointly-held-and-self-selected-work)). Contribution is an exploratory term, not ratified. |
| Meaning and provenance | An outcome is correlated to its request and attributed to its origin. It is evidence. Principal and agent attribution are preserved. An observation is read here as a [Signal](../../context/glossary.md#behavioural-influence): "Signals do not inherently prescribe responses." | Correlation **Confirmed** (coordination semantics, as above). Attribution and evidence **Candidate** ([INV-09](../../architecture/invariants.md#inv-09-outcomes-are-evidence-not-authority); the dossier, on [coordination semantics](../founding-solution-architecture/coordination-semantics.md#a-generic-interpreter)). The quotation **Confirmed** (clarification). Reading an observation as a Signal is **Proposed here**. |
| Responsibility and decision authority | Coordination decides whether the undertaking progresses. Executors perform the work and report; they do not advance state. Whether a human who performs work is an execution provider is not settled. | **Confirmed** (coordination semantics, as above); the last point **Open** ([D-15](../../plans/open-decisions.md#left-to-solution-design)). |
| Applicable guarantees | INV-09, [INV-06](../../architecture/invariants.md#inv-06-unsupported-or-unauthorised-semantics-are-refused-explicitly), INV-07 and [INV-03](../../architecture/invariants.md#inv-03-derived-representations-do-not-compete-with-authoritative-information). | **Candidate** (registers). |
| Failure and uncertainty | A failed verification is not an infrastructure failure. Refusal does not imply that earlier side effects are undone. While work is pending, nothing has to be held idle waiting for it. Everything else is open: an outcome that never comes, one that comes twice, concurrent requests, cancellation, and what makes a report count as evidence. | First three **Confirmed** (recorded on [coordination semantics](../founding-solution-architecture/coordination-semantics.md#a-generic-interpreter) as agreed with the Architect). The rest **Open** ([D-08](../../plans/open-decisions.md#left-to-solution-design)). |
| Autonomy retained | "A guard requiring a particular consequence need not prescribe the manner of its fulfilment." "Autonomy is not authority." That the participant decides how to carry out the work, within what was delegated, is the collaborative execution page's reading. Whether a participant may decline an assignment: not stated in any source. | Quotations **Confirmed** (clarification; handover 3.6). The reading is **Proposed here**. Declining is **Open**. |

## 5. Referring a decision to an authority holder

Operational coordination, or any participant, to whoever holds the authority.
Rows X-10 and X-33 out; X-15 back; X-34, which need not be a reply; X-12 to
X-14 say who holds what.

| Aspect | What is established | Standing |
|---|---|---|
| Purpose and contribution | Brings a decision to someone entitled to make it, when the work reaches a point where the party doing or coordinating it may not decide. | **Candidate** (handover 3.7, "Candidate collaboration distinction"). |
| Semantic inputs and outputs | Out: a request for a decision. Back: an authorised decision in answer. An authorised intervention also changes the course of an undertaking; the catalogue does not make it a reply, and it may come unasked. Standing background: who is responsible, who may decide, what has been delegated and within which limits. | Named in the handover (section 8). Whether X-10 and X-33 are one exchange is **Open**. Placing the intervention in this interaction is **Proposed here**. |
| Meaning and provenance | The request decides nothing. The answer carries the authority of the person who gave it, not of whatever relayed it. Charter may say that a kind of decision needs a kind of authority; the organisational domain says who holds it. | First two are the catalogue's reading, **Proposed here**. The third is **Candidate** (3.7). |
| Responsibility and decision authority | The authority holder decides. The organisational domain makes the holder known and does not decide. Coordination meets the moment and owns neither the rule nor the authority. "Neither operational independence nor close supervision determines the extent of legitimate decision authority." | The division between the three is **Candidate** (handover 3.7, as in interaction 2). That some decisions require referral to a human authority holder is a concern the handover lists (3.6), **Confirmed**. The quotation is **Confirmed**: the Architect's [four dimensions](../../plans/charter-composition/participation-and-authority.md#four-things-kept-apart) of 2026-12-05. |
| Applicable guarantees | INV-12. Authorisation integrity is a separate candidate and is not registered ([assurance](../../architecture/assurance.md#human-authority-and-authorisation-integrity)). | **Candidate** (register). |
| Failure and uncertainty | Not stated in any source: what happens when no holder can be identified, when the holder does not answer, when two holders disagree, or when the answer goes beyond what was asked. The [Airlock Problem](../../architecture/assurance.md#the-airlock-problem) names a related failure: consent asked without an intelligible choice. | **Open**. The Airlock Problem is a **Candidate** concern. |
| Autonomy retained | The handover lists "The scope and limitations of delegated decision rights" among the organisational domain's concerns. A reading: a delegate decides alone within stated limits and refers outside them. "Assistance is not a transfer of authority." Whether work may continue on other fronts while a referral waits: not stated in any source. | The concern and the quotation **Confirmed** (3.6). The reading is **Proposed here**. Continuing meanwhile is **Open**. |

## 6. Returning outcomes and assessing fulfilment

Operational coordination to strategic coordination, and a nested undertaking
to the work package it serves. Rows X-06, X-07 and X-35.

| Aspect | What is established | Standing |
|---|---|---|
| Purpose and contribution | Tells those who committed to an undertaking what it produced, so they can judge whether the Objective was reached and the Goal advanced. | **Confirmed** (handover 3.4, 3.5 and section 5). |
| Semantic inputs and outputs | Back to strategic coordination: the outcome of a coordination arrangement (X-06, "Mission outcome"); an assessment of fulfilment; later, realised effects and changed constraints. | Named as candidate exchanges in the handover (section 8). The assessment's kind and producer are **Open** ([DA-10](./questions.md#da-10-who-assesses-fulfilment)). Realised effects have no identified producer ([DA-11](./questions.md#da-11-value-realisation)). |
| Meaning and provenance | An outcome says that an arrangement, or the pursuit, ended and with what. It does not say the Objective was met: termination belongs to the lifecycle, fulfilment to the Undertaking. "A terminal child Mission does not automatically establish fulfilment of its parent work package", and the same holds whatever coordinated the child. | **Confirmed** (3.5; [direction of 2026-12-01](../../context/architect-direction-2026-12-01-final-wording.md)). How the evidence is weighed is **Open** ([D-06](../../plans/open-decisions.md#left-to-solution-design)). |
| Responsibility and decision authority | Of the handover's research scenario: "The research outcome informs strategic coordination without automatically commissioning implementation." A reading: no returning outcome by itself commits anyone to further work. Who judges fulfilment is not settled. | The quotation **Confirmed** for that case only (section 9). The general reading is **Proposed here**. The judge is **Open** (DA-10). |
| Applicable guarantees | [INV-08](../../architecture/invariants.md#inv-08-delegated-fulfilment-uses-the-same-work-semantics-at-every-level) and INV-03. | **Candidate** (registers). |
| Failure and uncertainty | An Undertaking can end unfulfilled, and a research undertaking can fulfil its own objective by showing the contemplated course is unsuitable (the handover's statements, made of Missions). Not stated in any source: what an assessment means when the acceptance conditions were never stated; whether it may be revised later; how an unfulfilled child affects its parent. | First sentence **Confirmed** (3.3, 3.5). The rest **Open** (DA-10, D-06). |
| Autonomy retained | "Establishing and revising Goals and Objectives" and "Deciding which undertakings to commission" are concerns of strategic coordination. A reading: after an outcome returns it stays free to revise the Objective, commission more, or do nothing. "Completing work, delivering results, realising value, and sustaining value are distinct concerns." | The concerns **Confirmed** (3.4). The last quotation **Confirmed** (section 4). The reading is **Proposed here**. |

## 7. Making work intelligible and asking for attention

Operational coordination and collaborative execution to operational
awareness, and from there to people. Rows X-04 and X-05 in, with X-20 and
X-22 as they reach awareness; X-26 to X-28 out.

| Aspect | What is established | Standing |
|---|---|---|
| Purpose and contribution | Lets people see what is happening and where they are needed, in their own terms. | **Candidate** as an expectation ([QA-07](../../architecture/quality-attributes.md#qa-07-observability)). The handover says it of its scenario (section 9), **Confirmed** for that case: awareness "makes progress and relevant evidence intelligible". |
| Semantic inputs and outputs | In: progression facts and impediments, with outcomes and observations. Out: readouts, notifications that concern someone, and requests for attention. | Named in the handover (section 8). |
| Meaning and provenance | Everything going out is derived from what happened and is never a competing authoritative state. An attention request is read here as a Signal, or at most a [Signpost](../../context/glossary.md#behavioural-influence); it prescribes no response. | First sentence **Confirmed** ([authoritative record](../founding-solution-architecture/coordination-semantics.md#authoritative-record): "confirmed by the Architect on 2026-11-29"); [INV-04](../../architecture/invariants.md#inv-04-presentation-holds-no-authoritative-state) is **Candidate**. The reading is **Proposed here**. |
| Responsibility and decision authority | Awareness decides nothing. "Notifications do not themselves confer decision authority." A reading: who needs to know, and who can act, follows from what the organisational domain establishes. Whether an attention request is ever a request for a decision is not settled. | First sentence is the catalogue's reading, **Proposed here**. Quotation **Confirmed** (section 8). The reading is **Proposed here**. The last point **Open** ([DA-14](./questions.md#da-14-requests-for-information), [DA-16](./questions.md#da-16-the-canvas-and-operational-coordination)). |
| Applicable guarantees | INV-03, INV-04, QA-07 and QA-11. | **Candidate** (registers). |
| Failure and uncertainty | Not stated in any source: how a reader tells that a readout is stale or incomplete; whether an impediment obliges anyone; what follows when a notification is not seen or an attention request is not answered. What a neutral readout contains is open. | **Open** ([D-10](../../plans/open-decisions.md#left-to-solution-design)). |
| Autonomy retained | The recipient chooses what to do with what they are shown. Presentation chooses its own terminology and visible hierarchy. | First sentence **Proposed here**, from the clarification's statement on signals. Second **Candidate**: stated on coordination semantics (as above), where the recorded confirmation is attached to the sentence before it. |

## 8. Providing what the work needs

Operational coordination and collaborative execution, and work context. Row
X-11 in; X-23, X-24 and X-25 out. The sources are thin here: the
[work context](../../architecture/domain/work-context.md) page calls much of itself "named, not
defined".

| Aspect | What is established | Standing |
|---|---|---|
| Purpose and contribution | Lets those doing and coordinating work obtain the information and resources it needs, and learn what the work has produced or changed. | Work context is a concern the handover asks to "Retain and reconcile" (section 5); as a domain it is **Candidate**. This wording of the purpose is **Proposed here**, from the work context page. |
| Semantic inputs and outputs | In: what the undertaking needs. Out: whether a needed thing is available; the information the work needs; the fact that an artefact was created or changed. | Named as candidate exchanges in the handover (section 8), **Candidate**. The producer of X-11 is the catalogue's reading; the handover names none. |
| Meaning and provenance | Availability and artefact change are facts. Contextual information is information, not instruction. Where a piece of information came from, and how current it is: not stated in any source. | The kinds are the catalogue's readings, **Proposed here**. The rest **Open**. |
| Responsibility and decision authority | The work context page identifies no decision this concern makes, and none of the three replies carries authority. Who is responsible for providing a resource, and who decides when a need cannot be met: not stated in any source. | First sentence **Proposed here** (work context page). The rest **Open**. |
| Applicable guarantees | [INV-05](../../architecture/invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement). No guarantee specific to this interaction exists. | **Candidate** (register). The Architect's direction on where records are kept ([coordination semantics](../founding-solution-architecture/coordination-semantics.md#workspace)) concerns a realisation and is not restated here. |
| Failure and uncertainty | A needed thing can be reported as not available. Not stated in any source: what follows when it is unavailable, out of date or contradictory; who is told; whether the work may proceed without it; what an artefact change obliges anyone to do. | First sentence is the catalogue's reading of X-23, **Proposed here**. The rest **Open**. |
| Autonomy retained | Not stated in any source. A reading: the participant decides what use to make of what it is given, since information is not instruction. | **Proposed here**. |

## What recurs across the eight

Each count below is taken from the Standing columns above.

- **Failure and uncertainty are the least-stated aspect.** Three of the eight
  failure rows carry a **Confirmed** statement (interactions 1, 4 and 6), two
  carry only a **Candidate** one (2 and 5), one only a reading proposed here
  (8), and two carry nothing (3 and 7). What is stated says what a failure is
  or is not: a declined proposal is not a cancelled Mission, a failed
  verification is not an infrastructure failure, an undertaking can end
  unfulfilled. What happens next (who is told, who may proceed, who decides)
  is stated for none of the eight, except negatively in interaction 4, where
  refusal does not imply that earlier side effects are undone. This is a
  finding. It is not repaired here.
- **Autonomy is stated mostly by negation.** The sources say what autonomy is
  not ("Autonomy is not authority") and what guidance does not do. They rarely
  say how much latitude a participant positively has.
- **Purpose is the best-stated aspect; decision authority is not.** Purpose is
  **Confirmed** for five of the eight (interactions 1, 2, 3, 4 and 6) and
  **Candidate** for three (5, 7 and 8). Who decides is **Confirmed** without
  qualification only in interaction 4: coordination decides progression and
  executors do not. Elsewhere it is **Candidate** (who holds an authority that
  a rule names, interactions 2 and 5), **Open** (who commissions, DA-08; who
  may adopt governance, D-13; who judges fulfilment, DA-10), a reading
  proposed here (7) or not stated (8). Who it is in a given case is left to
  the organisational domain, for which the handover prescribes no
  representation.
- **Guarantees are borrowed, not specific.** Every guarantee cited is an
  existing candidate invariant or quality attribute written for the logical
  architecture. No interaction has a guarantee stated for it as a
  collaboration. None is proposed here.
- **Facts and decisions stay apart.** Wherever something is reported back
  (interactions 2, 3, 4, 6, 7 and 8) it is evidence or information, and the
  decision stays with whoever is entitled to it. In interactions 1 and 5 what
  travels is the decision itself, made by someone entitled to make it. The
  statements behind this pattern are of mixed standing, and stating it as a
  general rule would be **Proposed here**.
- **No interaction is tied to a mechanism on this page** (**Proposed here**).
  Each table is written without naming one, and several interactions can be
  read as a conversation between people. That does not show that none needs
  a mechanism: an outcome has to be correlated with its request (interaction
  4), and INV-03 expects a record from which progression can be derived. The
  [clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md#review-emphasis)
  asks that mechanisms can be substituted "wherever their collaboration
  semantics allow it".

## Open questions

Gaps this page found. They are not numbered here and none is answered.

- **Commissioning that cannot be taken up.** What happens, and who is told,
  when a commitment exists but operational coordination cannot carry it, for
  example because no applicable definition exists?
- **Change under an undertaking in flight.** What does a revised Objective, a
  changed priority or a governance change oblige an Undertaking under way to
  do, and who decides that?
- **Unresolvable or conflicting guidance.** When the question of what applies
  has no answer, or two, what may the asker do: proceed, stop or refer?
- **Force of guidance.** How does a participant tell guidance that binds from
  guidance that advises, and where is that difference carried? A proposal,
  not settled: expected adherence and enforcement type, on the
  [Charter domain](../../architecture/domain/charter-domain.md#proportionate-enforcement); guidance
  and obligation are kept apart on
  [contextual governance](../../architecture/domain/contextual-governance.md#kinds-of-influence).
- **Declining and withdrawing.** May a participant decline an assignment or an
  execution request for reasons other than those of INV-06, and may the
  requester withdraw one?
- **Unanswered referral.** What happens when no authority holder can be
  identified, the holder does not answer, or holders disagree? May other work
  continue meanwhile?
- **Scope of an answer.** Does an authorised decision given in answer to a
  referral extend beyond the case referred? This touches the unregistered
  candidate on authorisation integrity.
- **Revising a fulfilment assessment.** May an assessment be revised after it
  is given, and by whom? This extends DA-10.
- **Unfulfilled child.** What does a nested undertaking that ends unfulfilled
  mean for the work package it serves? This extends D-06.
- **Trusting a readout.** How does a reader know that a readout is current
  and complete enough to act on?
- **Unheeded attention request.** Does an impediment or an attention request
  ever oblige anyone, and what follows if it goes unanswered?
- **Unmet need.** What follows when something the work needs is unavailable,
  out of date or contradictory: who is told, and may the work proceed without
  it?
- **Guarantees for collaborations.** Should any interaction carry a guarantee
  of its own, or are the existing expectations enough?

## Traceability

- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#objective-and-undertaking): Objective, Undertaking and arrangements, applied to the descriptions above. How this changed: the interactions were first written with the Mission as the committed undertaking; the re-reading was first proposed as UKR-33 in the [reconciliation register](../untangled-kitty/untangled-kitty-reconciliation.md#governance-and-collaboration).
- [Clarification of 2026-12-07](../../context/architect-direction-2026-12-07-cartography-clarification.md): architectural emphasis, behavioural influence and review emphasis.
- [Handover of 2026-12-07](../../context/architect-direction-2026-12-07-operation-cartography.md): sections 3.1 to 3.7, 4, 8 and 9.
- [Collaboration catalogue](../../architecture/domain/collaboration-catalogue.md): rows X-01 to X-35; all but X-32 are grouped here.
- [Work context](../../architecture/domain/work-context.md): the source for interaction 8.
- [Rulings on the strategic design](../../plans/strategic-design-conflicts.md): ruling C-25.
- [Coordination semantics](../founding-solution-architecture/coordination-semantics.md) and [Charter](../founding-solution-architecture/charter.md): the semantics confirmed between 2026-11-29 and 2026-12-01.
- [Invariants](../../architecture/invariants.md) and [quality attributes](../../architecture/quality-attributes.md): the expectations cited. None is added or changed.
- [Assurance](../../architecture/assurance.md): the Airlock Problem and authorisation integrity.
- [Participation and delegated authority](../../plans/charter-composition/participation-and-authority.md): the four dimensions of 2026-12-05.
- [Open decisions](../../plans/open-decisions.md) D-06, D-07, D-08, D-10, D-13 and D-15, and the [questions](./questions.md) DA-08, DA-10, DA-11, DA-14 and DA-16.
- Companion pages: [capabilities and realisations](../../architecture/domain/capabilities-and-realisations.md), [behavioural influence](./behavioural-influence.md) and [perspectives](./perspectives.md).
