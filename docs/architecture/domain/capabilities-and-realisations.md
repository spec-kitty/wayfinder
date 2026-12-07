---
title: Capabilities and realisations
description: A seed list of ecosystem capabilities for each domain, the candidate ways each could be realised, and an illustrative, sourced assessment of what exists today.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Architecture
kind: Reference
tags: [domain-architecture, capabilities, realisation, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Every capability name and every assessment is proposed here. Adequacy is yours to judge; the rows only say what a source records.
  - profile: kitty-maintainer
    guidance_text: Nothing here allocates a capability to your component or asks for one to be built. Say where a realisation you know of is missing.
  - profile: software-engineer
    guidance_text: A capability is something the ecosystem must be able to do. A tracker, a review or a checklist may already do it.
  - profile: innocent-bystander
    guidance_text: Read the principle first. The tables show that much of this is already done by ordinary tools and working habits.
related:
  - architecture/domain
  - architecture/domain/behavioural-influence
  - architecture/domain/collaboration-catalogue
  - architecture/charter
  - operations/repository-governance
  - operations/ways-of-working
  - context/glossary
  - ref: context/architect-direction-2026-12-07-cartography-clarification
    note: The addendum that states the principle and the assessment categories.
sidebar:
  order: 15
---

# Capabilities and realisations

This page lists, for each domain, a few things the ecosystem must be able to
do, the ways each could be done, and what a source says about how it is done
today. It exists so that a later ecosystem capability map can be laid beside
the [domain pages](./README.md).

*View: domain decomposition.*

> [!NOTE]
> **Candidate material.** The capability names, the candidate realisations
> and every assessment are **Proposed here**: the weakest standing on the
> [hub](./README.md). Nothing on this page proposes software, allocates a
> capability to a component or a logical responsibility, or judges that
> anything is adequate. Terms are defined in the
> [glossary](../../context/glossary.md), not here.

## The principle

**Confirmed**, in the Architect's
[addendum of 2026-12-07](../../context/architect-direction-2026-12-07-cartography-clarification.md#ecosystem-coherence-over-implementation-completeness):

> Domain descriptions and ecosystem capabilities must remain independent of
> their technical realisations.
>
> Identifying a domain or capability does not imply a requirement to build a
> dedicated software component, service, subsystem or data model.

> Existing tools, external services, human practices, configuration and
> custom software are equally legitimate candidate realisations.

> Do not mistake the absence of a Spec Kitty implementation for the absence
> of an ecosystem capability.

So a capability can be real where no Spec Kitty component provides it. A
person, a tracker, a review or a rule in a repository may provide it. The
addendum adds: "Do not propose new software merely to make the architecture
diagram appear complete."

## How to read the tables

- **Capability.** Something the ecosystem must be able to do, as a verb
  phrase. Each is taken from the "Responsibilities" section of its domain
  page and adds nothing to it. The identifiers (`SC-1` and so on) exist only
  so that a conversation can point at a row.
- **Candidate realisations.** Ways the capability could be provided. The list
  is not complete and prefers none.
- **Assessment.** One of the addendum's six
  [categories](../../context/architect-direction-2026-12-07-cartography-clarification.md#realisation-assessment):
  Existing and adequate; Existing but potentially inadequate; Available
  through external tools or human practices; Not yet demonstrated; Genuinely
  missing; Unresolved. The addendum calls them "illustrative assessment
  categories, not a mandatory classification scheme".
- **Basis.** Every statement that something exists cites a page. A claim
  without a source is marked **Hypothesis**, or the row says Unresolved.

Three limits apply to every row:

- **Adequacy is not judged here.** "Adequate" belongs to the Architect. No
  row uses "Existing and adequate". Where the addendum itself says a
  realisation "may be adequately supported", the row quotes it.
- **Wayfinder's own practice is one small realisation, in Wayfinder.** It
  shows that a capability can be provided by people and existing tools in one
  repository with one Architect. It shows nothing about other scopes.
- **Research is evidence, not guidance.** Findings about the existing Charter
  service are repeated only as the [Charter overview](../charter.md#what-research-found)
  reports them. This page investigates no implementation.

"Unresolved" means that no source read for this page settles the matter. It
does not mean the capability is absent.

## Strategic coordination

Domain page: [strategic coordination](./strategic-coordination.md).

| Id | Capability | Candidate realisations | Assessment and basis |
|---|---|---|---|
| SC-1 | Keep Goals and Objectives stated | Epics and features in an issue tracker; planning and design documents; a direction page; a conversation that is written down | **Available through external tools or human practices.** The handover: "Existing realisations include epics and features in issue trackers, planning documents, and arguably parts of Wayfinder." The addendum: "Strategic coordination may be adequately supported through issue trackers and design documentation." In Wayfinder, the [strategic direction](../../plans/strategic-direction.md) is one small realisation. Whether it states Goals and Objectives in the newly confirmed senses is Unresolved. |
| SC-2 | Make alternatives and priorities visible enough to choose between | A roadmap; an ordered backlog; a comparison in a design document | **Available through external tools or human practices.** In Wayfinder, the [roadmap](../../plans/roadmap.md#the-order-of-work) shows an order of work and calls it "a candidate". How alternatives that were not chosen stay visible is Unresolved. |
| SC-3 | Make the commitment to an undertaking explicit | A recorded commission; an issue moved to a committed state; a signed-off plan | **Available through human practice, in one instance.** The [handover](../../context/architect-direction-2026-12-07-operation-cartography.md#1-objective) is itself a recorded commission: it names who commissioned the undertaking and its objective. Beyond that instance, Unresolved: who commits is open ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)). |
| SC-4 | Relate outcomes back to the Objective, and effects back to the Goal | A review meeting; a retrospective; a follow-up report; measurements read by a person | **Unresolved.** No producer of "realised effects" is identified ([X-35](./collaboration-catalogue.md#produced-outside-these-domains-or-by-a-producer-not-yet-identified)), and where rollout and follow-up belong is open ([DA-11](./questions.md#da-11-value-realisation)). |

The handover is explicit about the mechanisms: "These are mechanisms
supporting the concern, not its defining concepts", and "Strategic
coordination does not require a new portfolio management system."

## Organisational domain

Domain page: [organisational domain](./organisational-domain.md).

| Id | Capability | Candidate realisations | Assessment and basis |
|---|---|---|---|
| ORG-1 | Answer, for a given decision, who may make it | A decision record; a responsibility table; team topology; an organisational management tool | **Available through external tools or human practices.** The addendum: "Organisational governance may be supported through existing organisational management tools, team topology and responsibility allocations." In Wayfinder, [ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md) names who ratifies, and [repository governance](../../operations/repository-governance.md#authority-to-instruct-merges) records who may instruct a merge. The domain page calls this "one small, hand-written realisation of the concern". That record is knowingly incomplete: of authorised maintainers it says "None are recorded yet". |
| ORG-2 | Make the scope and limits of a delegation explicit | A written commission with guardrails; a mandate; a role description | **Available through human practice, in Wayfinder.** The ways of working keep four [modes of participation](../../operations/ways-of-working.md#authority-and-participation) apart, and the handover lists its own guardrails. For any other scope, Unresolved. |
| ORG-3 | Tell which decisions must go to a human, and give escalation somewhere to go | A stated reservation of decisions; a list of questions for the authority holder; an on-call or committee route | **Available through human practice, in Wayfinder, for the first half.** "In Wayfinder, ratification and the authorisation of merges are reserved to the designated human authorities" ([ways of working](../../operations/ways-of-working.md#authority-and-participation)). **Hypothesis:** the [questions for the Architect](./questions.md) act as an escalation route. Escalation in general is Unresolved. |
| ORG-4 | Keep allocated responsibility distinct from ability or permission | Recording authority separately from access rights; a review of the two side by side | **Available through human practice, in Wayfinder.** [Repository governance](../../operations/repository-governance.md#authority-to-instruct-merges) states "Authority, not permission." and lists the technical permissions in a separate table. How role holders are bound to roles elsewhere is open ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)). |

## Charter domain

Domain page: [Charter domain](./charter-domain.md). The existing Charter
service is assessed by a separate undertaking. The rows repeat what the
[Charter overview](../charter.md#what-research-found) already reports, as
evidence with its stated limits, and go no further.

| Id | Capability | Candidate realisations | Assessment and basis |
|---|---|---|---|
| CH-1 | Say what applies to a piece of work in its context | A page of agreed practices that people read; an instruction file that points to it; a service that resolves guidance | **Available through human practice, in Wayfinder:** the ratified [ways of working](../../operations/ways-of-working.md#charter), "authoritative and useful in its own right", with no tooling. **The service: existing but potentially inadequate** (evidence, one assessment in one session): "The service builds, starts and serves without the existing implementation", and "No read tool exists." |
| CH-2 | Say why it applies, and where each item came from | Citations on a page; a provenance field on each item of guidance | **Available through human practice, in Wayfinder:** the ways of working end with their [sources](../../operations/ways-of-working.md#sources). **The service: existing** (evidence, same limits): "Each item of guidance names its pack, level and reason." Whether that is enough is Unresolved. |
| CH-3 | Hold reusable definitions of how work may be conducted | A written procedure or template; a Mission type in a pack | **Existing but potentially inadequate** (evidence; [Operation Rosetta](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md#1-the-picture-in-one-page) read documents and did not run the service): "A Mission type is decided as a state machine and contracted as a linear list." Realisation by written procedures alone is Unresolved. |
| CH-4 | Compose governance from several sources that need not know each other | Pages that cite each other by hand; packs composed by a service | **Existing but potentially inadequate** (evidence, one assessment): the service "registered packs, composed and changed an Active Charter" ([strategic direction](../../plans/strategic-direction.md#the-evidence-behind-the-direction)), yet "Current Open Packs content does not load until its directive codes are rewritten." The [charter proposal trial](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/wayfinder-charter-proposal-trial.md) (evidence) used an older tool and its proposed charter was not adopted. |

## Operational coordination

Domain page: [operational coordination](./operational-coordination.md). The
handover says "The Mission Engine is principally concerned with operational
coordination." That names an intended responsibility. The existing
implementation is not assessed in Wayfinder
([historical implementation evidence](../observed-implementation.md)).

| Id | Capability | Candidate realisations | Assessment and basis |
|---|---|---|---|
| OC-1 | Know the current state of each committed undertaking and what may happen next | An issue tracker; pull request state; a task board; a Mission run by tooling | **Available through external tools or human practices.** "Each component plans and tracks its own work" ([roadmap](../../plans/roadmap.md)). "Wayfinder prescribes no execution harness or coordination mechanism" ([ways of working](../../operations/ways-of-working.md#tools-coordination-and-traceability)). What a tracker cannot do that the domain page requires is Unresolved. |
| OC-2 | Decide whether a requested progression is permitted, against the applicable definition and the evidence | Branch protection; required checks; human review; hooks and builds | **Existing in Wayfinder, for one progression: a change reaching `main`.** The [branch ruleset](../../operations/repository-governance.md#branch-ruleset) requires a pull request, one approving review, resolved review threads and the `docs-validate` check. The addendum: "Guards may be realised through hooks, builds, checks, branch protection, log analysis engines or human review." **Potentially inadequate in one recorded respect:** `docs-build` was decided as a required check and is "Not applied as of 2026-12-06". |
| OC-3 | Keep decomposition and dependencies coherent at every level | A roadmap that shows what builds on what; linked issues; parent and child undertakings | **Available through human practice, in Wayfinder, at one level:** the [roadmap](../../plans/roadmap.md#the-order-of-work) shows "what builds on what". The same semantics at every level of recursion: Unresolved. |
| OC-4 | Notice when a decision is needed that it may not make, and refer it | A rule that work stops and asks; a question list; a review request | **Available through human practice, in Wayfinder.** Agents never add an approval marker "unless the Architect explicitly instructs it", and "Permission to merge is not approval" ([ways of working](../../operations/ways-of-working.md#proposing-changes-and-merging)). Referral in general, and keeping termination and fulfilment apart, are Unresolved ([DA-10](./questions.md#da-10-who-assesses-fulfilment)). |

## Collaborative execution

Domain page: [collaborative execution](./collaborative-execution.md).

| Id | Capability | Candidate realisations | Assessment and basis |
|---|---|---|---|
| CE-1 | Do the work asked for, within capability and authorisation | People; teams; agents in a harness; machines; manual collaboration | **Available through external tools or human practices.** "Use Spec Kitty, another tool, or ordinary manual collaboration, as suits the work and the governance that applies to you" ([ways of working](../../operations/ways-of-working.md#tools-coordination-and-traceability)). How "within authorisation" is ensured is Unresolved. |
| CE-2 | Say what happened, attributably | Commit trailers; a signed report; a pull request description; a spoken report that is minuted | **Existing in Wayfinder, by practice and configuration.** The ways of working require contributors to "Identify the contributing agent" ([attribution](../../operations/ways-of-working.md#attributing-agent-contributions)), and the ruleset sets "Extra approval for unattributed changes" ([repository governance](../../operations/repository-governance.md#branch-ruleset)). Correlating an outcome with the request it answers is Unresolved. |
| CE-3 | Refuse explicitly what cannot or may not be done | A participant who says no and why; an explicit error from a tool | **Unresolved.** No source read for this page records how refusal is realised today. |

## Operational awareness

Domain page: [operational awareness](./operational-awareness.md).

| Id | Capability | Candidate realisations | Assessment and basis |
|---|---|---|---|
| OA-1 | Make the state of work intelligible to those who need it | A board; a dashboard; a weekly summary; status marks on pages | **Unresolved for work in general.** In Wayfinder one small realisation exists for the state of pages: "Drafts are published, marked as drafts" ([publication](../../operations/repository-governance.md#publication)), and the hub's marks give each statement its standing. **Hypothesis:** trackers and pull request lists serve this for work in progress. |
| OA-2 | Bring what matters to the people it matters to | A review request; a mention; a note to a named person | **Existing in Wayfinder, for one case, by configuration.** CODEOWNERS "requests the Architect's review on each pull request but blocks nothing" ([repository governance](../../operations/repository-governance.md#codeowners)). Doing so "without burying it" is Unresolved. |
| OA-3 | Make a choice intelligible before consent is asked | A question put with its alternatives and consequences; a briefing | **Unresolved.** The failure to avoid is described as the [Airlock Problem](../assurance.md#the-airlock-problem). No source records a realisation that has been shown to avoid it. |

## Work context

Domain page: [work context](./work-context.md).

| Id | Capability | Candidate realisations | Assessment and basis |
|---|---|---|---|
| WC-1 | Make what the work needs findable and usable | An index page; a glossary; a published site; a shared folder; a worktree | **Existing in Wayfinder, by documents and an existing tool.** The docs tree is rendered as a site, and "the Markdown reads the same on GitHub" ([publication](../../operations/repository-governance.md#publication)). The domain page notes that "A Git worktree is one realisation of this concern." For other kinds of resource, Unresolved. |
| WC-2 | Keep what the work produces, so that later work and judgement can rely on it | Version control; pull requests; source records; a filing system | **Existing in Wayfinder, by an existing tool and practice.** "Changes reach `main` through pull requests" ([ways of working](../../operations/ways-of-working.md#proposing-changes-and-merging)), and knowledge provenance is kept in "citations, source records, research evidence with its limits" ([traces](../../operations/ways-of-working.md#tools-coordination-and-traceability)). Where the event record and artefacts are stored in general is open ([D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage)). |
| WC-3 | Say whether a needed thing is available | A link check; a stated limit in a report; a person who answers | **Existing in Wayfinder, for one narrow case:** the `docs-validate` check that "Internal links resolve" ([continuous validation](../../operations/repository-governance.md#continuous-validation)). Otherwise Unresolved. |

## Generic capabilities

Domain page: [generic capabilities](./generic-capabilities.md). The Architect
ruled that mapping these "is unnecessary at this stage. Do not elaborate it
merely for completeness" (ruling C-15). The four rows below restate the four
named concerns and add none.

| Id | Capability | Candidate realisations | Assessment and basis |
|---|---|---|---|
| GC-1 | Keep information durably | A repository; a filing cabinet; a database | **Available through external tools or human practices.** The domain page's example: "A repository, a message queue or simply a shared file, version control, and a build machine." Wayfinder is kept in a Git repository ([repository governance](../../operations/repository-governance.md)). Storage for the event record is open (D-09). |
| GC-2 | Carry communication | Pull requests and issues; the internal post; a shared file; a queue | **Available through external tools or human practices** (same example). What "messaging" means within Events is open ([D-16](../../plans/open-decisions.md#d-16-what-messaging-means-within-events)). |
| GC-3 | Manage revisions | Version control; dated revisions of a document | **Available through external tools or human practices** (same example). In Wayfinder the ruleset blocks deletion and force-push on `main` ([branch ruleset](../../operations/repository-governance.md#branch-ruleset)). |
| GC-4 | Provide facilities to run work | A build machine; a hosted workflow runner; a training room | **Available through external tools or human practices** (same example). In Wayfinder, validation and publication run as hosted workflows ([continuous validation](../../operations/repository-governance.md#continuous-validation)). |

## What the assessment shows

- **Most capabilities have a realisation today that needs no new software.**
  Of the 29 rows, 26 cite at least one existing realisation by a person, a
  document, a tracker, a repository setting or a check. Most of those are
  cited in Wayfinder only, at the scale of one repository.
- **No row is "Genuinely missing", and none is "Not yet demonstrated".** No
  source read for this page supports either. That is a limit of the sources,
  not a finding that nothing is missing.
- **Three rows are wholly Unresolved:** relating outcomes and effects back
  (SC-4), explicit refusal (CE-3) and an intelligible choice before consent
  (OA-3). The first sits at the far end of strategic coordination; the other
  two concern how participants and people meet the work.
- **"Unresolved" also clusters in the second half of many rows:** what holds
  beyond Wayfinder, at more than one level of recursion, or for more than the
  one case cited.
- **"Existing but potentially inadequate" appears only where a source records
  a shortfall:** three Charter rows, on research evidence with stated limits,
  and one check that was decided and is not yet applied (OC-2).
- **Guards are already realised by ordinary means.** Branch protection,
  required checks and human review do, for one progression, what the
  [behavioural influence](./behavioural-influence.md) lens calls guarding
  ([glossary](../../context/glossary.md#behavioural-influence)).

The addendum's [review emphasis](../../context/architect-direction-2026-12-07-cartography-clarification.md#review-emphasis)
asks that "A proposed mechanism should be justified by the capability it
provides, the guarantees it supports, and the inadequacy of simpler
alternatives." This page records the simpler alternatives. It shows no
inadequacy that would justify a mechanism.

## Open questions

- **Grain and wording.** Are these verb phrases the right size and wording
  for an ecosystem capability map, or should a capability be coarser (one per
  domain) or finer?
- **Capabilities that cross domains.** Each row here belongs to one domain.
  Does the capability map need capabilities that no single domain holds, such
  as guarding or value realisation?
- **Judging adequacy.** Against what is a realisation judged adequate: the
  guarantees a domain page lists, a scenario, or the Architect's judgement
  case by case? And what counts as evidence of "the inadequacy of simpler
  alternatives"?
- **Scope of an assessment.** Is a capability assessed once for the
  ecosystem, or for each scope that uses it (a repository, a team, an
  organisation)? A practice that serves one repository with one Architect may
  not serve another scope.
- **Weight of Wayfinder's own practice.** How far may Wayfinder's practice be
  cited as evidence that a capability is realisable by people and existing
  tools?
- **What "demonstrated" means.** "Not yet demonstrated" needs a notion of
  demonstration: by whom, and in which scenario. Charter's usability is
  already judged by scenario. Does the same test apply here?
- **Assessments from other undertakings.** How do findings about existing
  implementations, such as the separate Charter undertaking's, enter this
  page, and who supplies them?
- **Generic capabilities.** Given ruling C-15, should the four generic rows
  stay, or be removed until mapping them is wanted?

## Traceability

- Addendum of 2026-12-07:
  [ecosystem coherence](../../context/architect-direction-2026-12-07-cartography-clarification.md#ecosystem-coherence-over-implementation-completeness),
  [realisation assessment](../../context/architect-direction-2026-12-07-cartography-clarification.md#realisation-assessment),
  [complementary perspectives](../../context/architect-direction-2026-12-07-cartography-clarification.md#complementary-architectural-perspectives)
  and [review emphasis](../../context/architect-direction-2026-12-07-cartography-clarification.md#review-emphasis).
- [Commission and design handover](../../context/architect-direction-2026-12-07-operation-cartography.md),
  sections 3.4 to 3.7.
- The "Responsibilities" section of each [domain page](./README.md#the-pages),
  from which every capability is taken.
- [Ways of working](../../operations/ways-of-working.md#evidence-and-intent),
  for the evidence discipline this page follows, and
  [repository governance](../../operations/repository-governance.md), for
  Wayfinder's recorded practice.
- [Charter overview](../charter.md#what-research-found) and
  [research evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md):
  evidence with stated limits, not guidance.
- Related lenses: [behavioural influence](./behavioural-influence.md),
  [interaction semantics](./interaction-semantics.md) and
  [perspectives](./perspectives.md).
