---
title: Capabilities and realisations
description: A seed list of ecosystem capabilities for each domain, candidate ways each could be realised, and what a cited source records about a realisation today.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Architecture
kind: Reference
tags: [domain-architecture, capabilities, realisation, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Every capability name and every label is proposed here. Adequacy is yours to judge; the rows only say what a source records.
  - profile: kitty-maintainer
    guidance_text: Nothing here allocates a capability to your component or asks for one to be built. Say where a realisation you know of is missing.
  - profile: software-engineer
    guidance_text: A capability is something the ecosystem must be able to do. A tracker, a review or a checklist may already do it.
  - profile: innocent-bystander
    guidance_text: Read the principle first. The tables cite narrow cases, mostly from this repository, and judge nothing.
related:
  - architecture/domain
  - architecture/domain/interaction-semantics
  - architecture/domain/questions
  - architecture/domain/generic-capabilities
  - operations/repository-governance
  - operations/ways-of-working
  - context/glossary
  - ref: context/architect-direction-2026-12-07-cartography-clarification
    note: The addendum that states the principle and the assessment categories.
sidebar:
  order: 15
---

# Capabilities and realisations

This page lists, for each domain, the things the ecosystem must be able to
do, some ways each could be done, and what a source records about how it is
done today. It exists so that a later ecosystem capability map can be laid
beside the [domain pages](./README.md).

*View: domain decomposition.*

> [!NOTE]
> **Candidate material.** The capability names, the candidate realisations
> and every label are **Proposed here**: the weakest standing on the
> [hub](./README.md). Nothing on this page proposes software, allocates a
> capability to a component or a logical responsibility, or judges that
> anything is adequate or inadequate. Terms are defined in the
> [glossary](../../context/glossary.md), not here.
>
> [!NOTE]
> **This page predates the Architect's responses of 7 December 2026 to
> [DA-19](./questions.md#da-19-which-perspective-first) and
> [DA-21](./questions.md#da-21-assessing-realisations).** They say not to
> begin with an exhaustive ecosystem-wide capability map and: "Do not
> populate exhaustive capability matrices without evidence." Rows without
> evidence may be cut.

## What this page does and does not do

The addendum asks seven things "For each capability and cross-domain
interaction", from purpose to retained autonomy
([architectural emphasis](../../context/architect-direction-2026-12-07-cartography-clarification.md#architectural-emphasis)).

- **For interactions,** the seven are set out on
  [interaction semantics](./interaction-semantics.md).
- **For capabilities,** this page gives two things only: purpose (the
  capability phrase and its domain) and realisations.
- **Not established for any capability:** semantic inputs and outputs,
  meaning and provenance, responsibility and decision authority, guarantees,
  failure and uncertainty semantics, and retained autonomy. This is an open
  point, carried by [DA-21](./questions.md#da-21-assessing-realisations).

## The principle

**Confirmed**, in the Architect's addendum: a capability stays independent of
how it is realised. "Do not mistake the absence of a Spec Kitty implementation
for the absence of an ecosystem capability." The hub gives the other
statements under [Domains are not components](./README.md#domains-are-not-components).

## How to read the tables

- **Capability.** A responsibility from the "Responsibilities" section of the
  domain page, shortened. Every listed responsibility has a row; ORG-3 joins
  two. Nothing is added. The identifiers (`SC-1` and so on) exist only so
  that a conversation can point at a row.
- **Candidate realisations.** Ways the capability could be provided. The list
  is not complete and prefers none.
- **Label and basis.** Each row opens with one label and then gives its
  source.

The addendum offers six
[categories](../../context/architect-direction-2026-12-07-cartography-clarification.md#realisation-assessment) and calls them "illustrative
assessment categories, not a mandatory classification scheme". This page
uses three labels:

| Label | Meaning here |
|---|---|
| **Realisation cited** | A cited page records at least one way the capability, or the named part of it, is provided today, in the case named. It stands in place of "Existing and adequate" and "Existing but potentially inadequate", which need a judgement of adequacy, and of "Available through external tools or human practices", since every realisation cited is of that kind. |
| **Hypothesis** | The preparing agent supposes a realisation. No source read for this page records it. |
| **Unresolved** | No source read for this page settles the matter. It does not mean the capability is absent. |

"Not yet demonstrated" and "Genuinely missing" are not used: no source read
supports either. A row may add that the rest of the capability is Unresolved.

Three limits apply to every row:

- **Adequacy is not judged here.** Whether a realisation is adequate or
  inadequate is the Architect's judgement. Where a source reports a
  shortfall, the row says "the source reports" and draws no verdict.
- **A cited realisation is a recorded rule, setting or document.** That it is
  followed, or works, is not claimed.
- **Wayfinder's own practice is one small case.** It shows that such a
  realisation is possible in one repository with one Architect. It does not
  show that the capability is realised across the ecosystem.

## Strategic coordination

Domain page: [strategic coordination](./strategic-coordination.md).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| SC-1 | Keep Goals and Objectives stated | Epics and features in an issue tracker; planning and design documents; a conversation that is written down | **Realisation cited**, in general terms. The handover: "Existing realisations include epics and features in issue trackers, planning documents, and arguably parts of Wayfinder." Whether any of them states Goals and Objectives in the newly confirmed senses is Unresolved. |
| SC-2 | Make alternatives and priorities visible enough to choose between | A roadmap; an ordered backlog; a comparison in a design document | **Realisation cited**, in Wayfinder, for an order of work. The [roadmap](../../plans/roadmap.md#the-order-of-work) shows one and calls it "a candidate". How alternatives that were not chosen stay visible is Unresolved. |
| SC-3 | Make the commitment to an undertaking explicit | A recorded commission; an issue moved to a committed state; a signed-off plan | **Realisation cited**, in one instance. The [handover](../../context/architect-direction-2026-12-07-operation-cartography.md) is a recorded commission: "Commissioned by: Architect". Who commits in general is open ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)). |
| SC-4 | Relate outcomes back to the Objective, and effects back to the Goal | A review meeting; a retrospective; a follow-up report; measurements read by a person | **Unresolved.** No producer of "realised effects" is identified ([X-35](./collaboration-catalogue.md#produced-outside-these-domains-or-by-a-producer-not-yet-identified)), and where rollout and follow-up belong is open ([DA-11](./questions.md#da-11-value-realisation)). |

The handover says of such mechanisms: "These are mechanisms supporting the
concern, not its defining concepts."

## Organisational domain

Domain page: [organisational domain](./organisational-domain.md).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| ORG-1 | Answer, for a given decision, who may make it | A decision record; a responsibility table; team topology; an organisational management tool | **Realisation cited**, in Wayfinder, for two decisions. [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md) names who ratifies, and [repository governance](../../operations/repository-governance.md#authority-to-instruct-merges) records who may instruct a merge. The source reports of authorised maintainers: "None are recorded yet". |
| ORG-2 | Make the scope and limits of a delegation explicit | A written commission with guardrails; a mandate; a role description | **Realisation cited**, in Wayfinder, in one instance. The handover states the limits of its own commission as [guardrails](../../context/architect-direction-2026-12-07-operation-cartography.md#10-guardrails). The ways of working ask that "what decision authority has been explicitly delegated" be kept apart from three other things ([authority and participation](../../operations/ways-of-working.md#authority-and-participation)). For any other scope, Unresolved. |
| ORG-3 | Tell which decisions must go to a human, and give escalation somewhere to go | A stated reservation of decisions; a list of questions for the authority holder; an on-call or committee route | **Realisation cited**, in Wayfinder, for the first half. "In Wayfinder, ratification and the authorisation of merges are reserved to the designated human authorities" ([ways of working](../../operations/ways-of-working.md#authority-and-participation)). For the second half, a **Hypothesis**: the [questions for the Architect](./questions.md) act as an escalation route. Escalation in general is Unresolved. |
| ORG-4 | Keep allocated responsibility distinct from ability or permission | Recording authority separately from access rights; a review of the two side by side | **Realisation cited**, in Wayfinder. [Repository governance](../../operations/repository-governance.md#authority-to-instruct-merges) states "Authority, not permission." and lists technical permissions in a separate table. How role holders are bound to roles elsewhere is open ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)). |

## Charter domain

Domain page: [Charter domain](./charter-domain.md).

The existing Charter service gets no label here: its assessment is **left to
the separate Charter undertaking**, whose investigations the handover says
not to duplicate. The [Charter overview](../charter.md#what-research-found)
reports what research found about the service, as evidence and not guidance,
with its limits: one reading that did not run the service, and one assessment
in one session. The rows below concern other means only.

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| CH-1 | Say what applies to a piece of work in its context | A page of agreed practices that people read; an instruction file that points to it | **Realisation cited**, in Wayfinder. The ratified [ways of working](../../operations/ways-of-working.md) state the practices that apply to work in Wayfinder, and [AGENTS.md](https://github.com/spec-kitty/wayfinder/blob/main/AGENTS.md) points to them. |
| CH-2 | Say why it applies, and where each item came from | Citations on a page; a table of sources | **Realisation cited**, in Wayfinder. The ways of working end with a table of [sources](../../operations/ways-of-working.md#sources) that names, for each section, the interview answer or governance it comes from. |
| CH-3 | Hold reusable definitions of how work may be conducted | A written procedure or template | **Unresolved.** No source read for this page records a realisation by means other than the service. |
| CH-4 | Compose governance from several sources that need not know each other | Pages that cite each other by hand | **Unresolved.** As CH-3. |
| CH-5 | Stay useful on its own, to a person with no tooling | A page that reads complete without any tool | **Realisation cited**, in Wayfinder. Of the ways of working: "Once ratified, this page is authoritative and useful in its own right", and "Nothing here requires activating or integrating any tooling" ([Charter](../../operations/ways-of-working.md#charter)). |

## Operational coordination

Domain page: [operational coordination](./operational-coordination.md). The
handover says "The Mission Engine is principally concerned with operational
coordination." That names an intended responsibility. The existing
implementation is not assessed in Wayfinder
([historical implementation evidence](../observed-implementation.md)).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| OC-1 | Know the current state of each committed undertaking and what may happen next | An issue tracker; pull request state; a task board | **Hypothesis:** issue trackers, pull request state or task boards provide this. No source read for this page records it. |
| OC-2 | Decide whether a requested progression is permitted, against the applicable definition and the evidence | Branch protection; required checks; human review; hooks and builds | **Realisation cited**, in Wayfinder, for one progression: a change reaching `main`. The [branch ruleset](../../operations/repository-governance.md#branch-ruleset) requires a pull request, one approving review, resolved review threads and the `docs-validate` check. The source reports that `docs-build` was decided as a required check and is "Not applied as of 2026-12-06". |
| OC-3 | Keep decomposition and dependencies coherent at every level | A roadmap that shows what builds on what; linked issues; parent and child undertakings | **Realisation cited**, in Wayfinder, at one level. The [roadmap](../../plans/roadmap.md#the-order-of-work) shows "what builds on what". The same semantics at every level of recursion: Unresolved. |
| OC-4 | Ask for work to be done and take its outcome as evidence, never as authority | A commission; a review request; a rule on what an outcome may confer | **Realisation cited**, in Wayfinder, for the second half and for architectural authority only. "Nothing else confers it: no merge, review, label, CI result, agent statement, record or signature" ([ways of working](../../operations/ways-of-working.md#authority-and-participation)). Otherwise Unresolved. |
| OC-5 | Notice when a decision is needed that it may not make, and refer it | A rule that work stops and asks; a question list; a review request | **Hypothesis:** the [questions for the Architect](./questions.md) are one instance of referral. No source read records a practice of noticing and referring. |
| OC-6 | Keep termination and fulfilment apart | A closing note that says whether the Objective was met | **Unresolved.** Who assesses fulfilment is open ([DA-10](./questions.md#da-10-who-assesses-fulfilment)). |

## Collaborative execution

Domain page: [collaborative execution](./collaborative-execution.md).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| CE-1 | Do the work asked for, within capability and authorisation | People; teams; agents in a harness; machines; manual collaboration | **Realisation cited**, in Wayfinder. "Agents may research, write, review, analyse and do other entrusted work, within the scope of their assignment and the applicable governance" ([ways of working](../../operations/ways-of-working.md#authority-and-participation)). How staying within authorisation is ensured is Unresolved. |
| CE-2 | Say what happened, attributably | Commit trailers; a signed report; a pull request description; a spoken report that is minuted | **Realisation cited**, in Wayfinder, for attribution. Contributors are to "Identify the contributing agent" ([attribution](../../operations/ways-of-working.md#attributing-agent-contributions)), and the ruleset sets "Extra approval for unattributed changes" ([repository governance](../../operations/repository-governance.md#branch-ruleset)). Correlating an outcome with the request it answers is Unresolved. |
| CE-3 | Refuse explicitly what cannot or may not be done | A participant who says no and why; an explicit error from a tool | **Unresolved.** No source read for this page records how refusal is realised today. |

## Operational awareness

Domain page: [operational awareness](./operational-awareness.md).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| OA-1 | Make the state of work intelligible to those who need it | A board; a dashboard; a weekly summary | **Hypothesis:** trackers and pull request lists serve this for work in progress. No source read for this page records it. |
| OA-2 | Bring what matters to the people it matters to | A review request; a mention; a note to a named person | **Realisation cited**, in Wayfinder, for one case. CODEOWNERS "requests the Architect's review on each pull request but blocks nothing" ([repository governance](../../operations/repository-governance.md#codeowners)). Doing so "without burying it" is Unresolved. |
| OA-3 | Make a choice intelligible before consent is asked | A question put with its alternatives and consequences; a briefing | **Unresolved.** The failure to avoid is described as the [Airlock Problem](../assurance.md#the-airlock-problem). No source read records a realisation shown to avoid it. |
| OA-4 | Never become a competing source of truth | A view that is rebuilt from the record and holds nothing of its own | **Realisation cited**, in Wayfinder, for one case. "The site is a rendering, not a dependency" ([publication](../../operations/repository-governance.md#publication)). Otherwise Unresolved. |

## Work context

Domain page: [work context](./work-context.md).

| Id | Capability | Candidate realisations | Label and basis |
|---|---|---|---|
| WC-1 | Make what the work needs findable and usable | An index page; a glossary; a published site; a shared folder; a worktree | **Realisation cited**, in Wayfinder, for documents. The docs tree is rendered as a site, and "the Markdown reads the same on GitHub" ([publication](../../operations/repository-governance.md#publication)). For other kinds of resource, Unresolved. |
| WC-2 | Keep what the work produces, so that later work and judgement can rely on it | Version control; pull requests; source records; a filing system | **Realisation cited**, in Wayfinder. "Changes reach `main` through pull requests" ([ways of working](../../operations/ways-of-working.md#proposing-changes-and-merging)), and knowledge provenance is kept in "citations, source records, research evidence with its limits" ([traces](../../operations/ways-of-working.md#tools-coordination-and-traceability)). Where the event record and artefacts are stored in general is open ([D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage)). |
| WC-3 | Say whether a needed thing is available | A link check; a stated limit in a report; a person who answers | **Realisation cited**, in Wayfinder, for one narrow case: the `docs-validate` check that "Internal links resolve" ([continuous validation](../../operations/repository-governance.md#continuous-validation)). Otherwise Unresolved. |

## Generic capabilities

No rows. The Architect ruled that mapping these "is unnecessary at this
stage. Do not elaborate it merely for completeness" (ruling C-15); the
[generic capabilities](./generic-capabilities.md) page keeps what is retained.

## What the rows show

- **Counts.** Of the 29 rows, 20 are labelled Realisation cited, 3 Hypothesis
  and 6 Unresolved.
- **For 20 rows, at least one realisation is cited that uses no new
  software.** Each is a document, a recorded rule or a repository setting.
  Nineteen come from Wayfinder's own records, each for a narrow case; SC-1
  rests on the handover's general statement. This shows that such a
  realisation is possible. It does not show that the capability is realised
  across the ecosystem.
- **Six rows are Unresolved:** SC-4, CH-3, CH-4, OC-6, CE-3 and OA-3. Many
  other rows end with an Unresolved remainder: what holds beyond Wayfinder,
  at more than one level of recursion, or beyond the one case cited.
- **One guard is cited, for one progression.** The branch ruleset in OC-2 is
  of the kinds the addendum lists: "Guards may be realised through hooks,
  builds, checks, branch protection, log analysis engines or human review."
  The [behavioural influence](./behavioural-influence.md) page holds that
  lens.

The rows judge nothing. Whether any realisation is adequate, and whether any
simpler alternative is inadequate, is the Architect's judgement.

## Open questions

Grain, capabilities that cross domains, how adequacy is judged, the scope of
an assessment, the weight of Wayfinder's own practice and the six aspects not
established above are carried by
[DA-21](./questions.md#da-21-assessing-realisations). Two further points:

- **What "demonstrated" means.** "Not yet demonstrated" needs a notion of
  demonstration: by whom, and in which scenario.
- **Findings from other undertakings.** How do findings about existing
  implementations, such as the separate Charter undertaking's, enter this
  page, and who supplies them?

## Traceability

- Addendum of 2026-12-07:
  [architectural emphasis](../../context/architect-direction-2026-12-07-cartography-clarification.md#architectural-emphasis),
  [realisation assessment](../../context/architect-direction-2026-12-07-cartography-clarification.md#realisation-assessment)
  and [review emphasis](../../context/architect-direction-2026-12-07-cartography-clarification.md#review-emphasis).
- [Commission and design handover](../../context/architect-direction-2026-12-07-operation-cartography.md),
  sections 3.4 to 3.7 and 10.
- The "Responsibilities" section of each [domain page](./README.md#the-pages),
  from which every capability is taken.
- [Ways of working](../../operations/ways-of-working.md#evidence-and-intent),
  for the evidence discipline this page follows, and
  [repository governance](../../operations/repository-governance.md), for
  Wayfinder's recorded practice.
- [Research evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md):
  evidence with stated limits, not guidance. This page repeats none of it.
- Related lenses: [behavioural influence](./behavioural-influence.md),
  [interaction semantics](./interaction-semantics.md) and
  [perspectives](./perspectives.md).
