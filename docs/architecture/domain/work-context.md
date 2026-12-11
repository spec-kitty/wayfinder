---
title: Work context
description: The domain of the information and resources that work needs - artefacts, resources, context and references.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, work-context, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Retained from the proposal of 2026-11-29, with your direction of 11 December on placement and lifetimes where it bears. The page is deliberately thin and says where it is thin.
  - profile: software-engineer
    guidance_text: A Git worktree is one realisation of this concern. The concern itself is what work needs, not where files live.
related:
  - architecture/domain
  - architecture/domain/collaborative-execution
  - architecture/domain/collaboration-catalogue
  - architecture/domain/placement-and-lifetimes
  - context/glossary
  - context/architect-direction-2026-12-07-operation-cartography
sidebar:
  order: 7
---

# Work context

Work context is the concern of what work needs in order to be done: the
information, materials and resources, and the things the work produces.

*View: domain decomposition.*

Standing: **Retained** from the
[proposal of 2026-11-29](../../context/strategic-domain-proposal.md), where it
is a candidate subdomain classified Supporting. The handover adds its
candidate exchanges. The Architect's **Direction, 11 December 2026** on
placement and lifetimes bears on it and is set out on
[placement and lifetimes](./placement-and-lifetimes.md); where it applies
here it is stated below. Much of this page is still "named, not defined".

## Purpose and scope

Nobody works from nothing. A piece of work needs to know what came before it,
needs materials and tools, and leaves things behind that later work depends
on. The proposal's question is "What information and resources are needed?"
Its concern is "Resources, artefacts, knowledge".

## Boundaries

| | |
|---|---|
| **Included** | What a piece of work needs to know and to use; what it produces; references between these; whether a needed thing is available. |
| **Excluded** | Guidance on how to work ([Charter domain](./charter-domain.md)), although the proposal's mapping draws an arrow from Work context to Charter. The state of the undertaking ([operational coordination](./operational-coordination.md)): "Mission planning artefacts are not operational state." The mechanics of storing and versioning ([generic capabilities](./generic-capabilities.md)). |
| **Neighbours** | Collaborative execution (uses and produces); operational coordination (asks for resources, learns of changes); the generic capabilities (persistence and versioning). |

Unresolved boundaries:

- **Knowledge and guidance.** Knowledge that work needs (what the system looks
  like, what was decided) is context. Know-how for doing the work is
  Charter's. Wayfinder itself draws this line as "knowledge" and "know-how"
  ([Charter](../charter.md#what-charter-is-for)). Where a glossary or a lexicon
  falls is not settled: the handover lists "lexicons" under Charter.
  **Proposed here** as an observation.
- **Workspace.** The exploratory term Workspace is "the context and resources
  for execution, isolation and collaboration". Whether it names this domain,
  part of it or a solution element is not stated.
- **Three meanings kept apart.** "What an artefact means, where it is stored
  and how the workspace isolates and integrates it are separate concerns"
  ([logical architecture](../logical-architecture.md#separations-the-boundaries-protect)).
  The direction of 11 December says the same of a wider set: topology,
  placement and storage are independent concerns.
- **Placement roles.** Where incorporated work belongs (target), where work is
  performed and recorded (contribution) and where coordination records are
  kept (coordination) are logical destination roles that may coincide or be
  distributed (**Direction, 11 December 2026**). Which domain resolves them is
  not stated; this page is the nearest reading
  ([capability view](./capability-and-collaboration-views.md#capabilities-by-domain-concern), UCap-15).

## Ubiquitous language

Meanings are in the [glossary](../../context/glossary.md) only.

| Concept | Standing | In the glossary |
|---|---|---|
| Workspace, Contribution | Exploratory | [Exploratory](../../context/glossary.md#exploratory-not-ratified) |
| Workspace provider | Founding sources; a solution-space term | [Persistence and presentation](../../context/glossary.md#persistence-and-presentation) |
| Artefact, resource, context, reference | Named in the proposal | Named, not defined. Each carries several senses, listed on [domain language](../domain-language.md#words-with-more-than-one-sense). |

## Roles

No source names a role for this domain. One is **proposed here**, in
descriptive words, and the section is otherwise left empty on purpose.

| Role | Meaning |
|---|---|
| Whoever provides a resource | Makes information or a resource available to the work: a librarian, a records keeper, a system that holds documents. |

## Responsibilities

What the domain must accomplish (semantic responsibility; nothing here says
where anything is stored):

- Make what the work needs findable and usable by those doing it.
- Keep what the work produces, so that later work and later judgement can
  rely on it. Keeping it (persistence) is not incorporating it, publishing it
  or accepting it, and none of these follows from another
  (**Direction, 11 December 2026**). Coordination need not use Git, and
  coordination records need not sit beside product artefacts. In a
  Git-backed realisation records are committed and pushed, and "a
  configurable location never means untracked local files"
  ([coordination semantics](../coordination-semantics.md#workspace)).
- Say whether a needed thing is available, and, where work depends on it,
  whether it remains available. A producer finishing, or a resource being
  retired, does not end someone else's need of it. Who owes continued
  availability, and when that obligation is discharged, needs contractual
  elaboration and is **Open**
  ([UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)).

Decisions it concerns: none identified.

Relevant expectations:
[INV-05](../invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement).
None is added.

## Incoming events and notifications

Identifiers refer to the [collaboration catalogue](./collaboration-catalogue.md).

| Exchange | Candidate origin | Why it matters here | Resulting obligation or decision |
|---|---|---|---|
| X-11 Resource requirement | Operational coordination (reading; no producer is named) | Work needs something. | Provide it, or say it is not available. |
| X-21 Contribution | Collaborative execution | Work produced something to keep. The handover says "contribution references". | Keep it findable. |
| Contextual change | Not identified | Something the work relies on changed. | Uncertain. The handover lists it; nothing says who produces it, so it has no catalogue row of its own. |

## Outgoing events and notifications

| Exchange | Potential consumers | Meaning | Authority it represents |
|---|---|---|---|
| X-23 Resource availability | Operational coordination; collaborative execution | A needed thing is, or is not, there. | None. |
| X-24 Contextual information | Collaborative execution; any participant | What the work needs to know. | None. Information is not instruction. |
| X-25 Artefact change | Operational coordination; operational awareness | Something was created or changed. | None. |

## Collaboration and decision boundaries

- **With collaborative execution.** Participants draw on context and add to
  it.
- **With operational coordination.** An artefact may be evidence for a guard.
  The artefact is context; weighing it is coordination.
- **With the Charter domain.** Guidance may say which context a kind of work
  needs. It does not hold that context.

## Examples and scenarios

- **Workplace safety.** The machine manuals, last year's incident reports and
  the floor plan are context for the retraining. The attendance sheets and
  the revised procedure are what the work leaves behind.
- **Writing.** The research notes, the style sheet's examples and the earlier
  chapters are context for chapter 5.
- **Software.** The repository, the issue history and the architecture pages.

## Open questions

No question is raised for the Architect from this page alone. The thin spots
are the ones listed under Boundaries, and they are already with
[session 7](../../plans/design-sessions.md#session-7-context-boundaries) and
[D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage).
Continued availability and its owner are
[UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)
and [UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee);
evidence and the three placement roles are
[UK-39](./untangled-kitty-reconciliation.md#uk-39-evidence-and-the-three-placement-roles).

## Traceability

- [Proposal of 2026-11-29](../../context/strategic-domain-proposal.md), sections 2 and 3.
- [Handover](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 5 and 8.
- [Coordination semantics](../coordination-semantics.md#workspace).
- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#independent-lifetimes-and-placement): placement roles, independent concerns and lifetimes, set out on [placement and lifetimes](./placement-and-lifetimes.md).
- [Reconciliation](./reconciliation.md).
