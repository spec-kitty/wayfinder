---
title: Glossary
description: Terms used across the Wayfinder knowledge base, for coordination, execution, assurance and architectural knowledge.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Glossary
tags: [glossary, terminology]
related:
  - architecture/coordination-semantics
  - context/architect-response-2026-11-29-strategic-design
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - context/architect-interview-2026-12-01
---

# Glossary

One meaning for each term these pages use. Each entry gives the definition
first, then how settled it is, then at most one link.

| Tag | Means |
|---|---|
| *Confirmed* | The Architect said so. It is not yet in an accepted decision record. |
| *Candidate* | Proposed, by the founding sources or by an adviser. |
| **Open:** | Not settled. The entry names what is unsettled. |

An entry with no tag follows the [founding sources](./founding-sources.md).

## Coordination

| Term | Meaning |
|---|---|
| **Mission** | A particular undertaking in pursuit of an objective. *Confirmed, 2026-11-30.* It is carried out under a Mission definition (founding wording). A stated goal is not yet a Mission, and one goal may be pursued through one Mission or several. **Open:** the founding wording was "an intent pursued under an applicable Mission definition", which makes the intent and the Mission one thing; the two wordings are not reconciled. See [distinctions](../handbook/distinctions.md). |
| **Objective** | What is sought. *Confirmed, 2026-11-30.* An objective does not by itself determine how many Missions pursue it (design guidance, 2026-12-01). **Open:** where "Objective" sits among the candidate subdomains; the [domain language](../architecture/domain-language.md) page lists it under Work definition, following the strategic domain proposal. |
| **Goal** | A stated aim, such as "write a book about architectural decision-making", not yet allocated to a Mission type. It is not automatically a commissioned Mission. *Confirmed, 2026-11-30.* **Open:** whether "goal" and "objective" are one concept, and how allocation and commissioning work. See [the clarification](../handbook/distinctions.md#what-the-architect-has-since-clarified). |
| **Mission type** | A reusable definition of how an undertaking may be conducted: Charter's *recipe*, for example software development, research or writing, with its lifecycle definitions, guards and assets. It is introduced by configuration. A Mission is one undertaking, not the reusable definition. *Confirmed, 2026-11-30.* **Open:** how "Mission type" and "Mission definition" relate. Charter's own [glossary](https://github.com/spec-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md) describes Mission types as activated recipes whose steps request roles. |
| **Mission definition** | The applicable configuration for a Mission: lifecycle definitions, transition requirements, guards and assets, as determined by Charter. **Open:** how a running Mission binds to a revision of its definition ([D-07](../plans/open-decisions.md#d-07-definition-revision-binding)). |
| **Active Charter** | The governance in force for one project. Charter's own glossary records one Active Charter per project, not one per Mission (reported from Charter, not decided here). Governance is live: when a pack is updated, work in flight sees the change. *Confirmed, 2026-12-01* ([the Architect's answers](./architect-interview-2026-12-01.md), answer 5). Being able to reconstruct what applied to earlier work is a complementary capability, with no mechanism chosen; see [Charter](../architecture/charter.md#live-governance-and-historical-provenance). |
| **Lifecycle** | A configuration-defined state machine that the Mission Engine interprets. State names and phases belong to the definition, never to the engine. Ruling C-25: "Declared lifecycle states and their meanings belong to work definition. The current state of a running Mission belongs semantically to coordination. This does not establish physical data ownership or persistence arrangements." ([response](./architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)) |
| **Reference configuration** | A configuration that serves as a reference, such as the nine-state software work-package lifecycle. It is not an engine property or a universal vocabulary. |
| **Work package** | A unit of work inside a Mission: at base a collection of tasks to carry out. Its granularity is not predefined, and it may delegate fulfilment to another Mission. *Confirmed, 2026-11-29.* See [recursive composition](../architecture/coordination-semantics.md#recursive-composition). |
| **Campaign** | A name some give to a large undertaking whose work packages are complete Mission executions; others say meta-Mission or epic. It is not a separate engine entity and not a required layer. The name is presentation. *Confirmed, 2026-11-29.* |
| **Child Mission** | A Mission to which a work package delegates its fulfilment. Its outcome is evidence for the parent. |
| **Transition** | A move between lifecycle states, subject to the definition's requirements and guards. |
| **Pending transition execution** | A requested transition whose required actions or evidence are not yet complete. Distinct from lifecycle state. |
| **Guard** | A condition a transition requires, defined by Charter and evaluated against evidence. |
| **Progression** | The authoritative sequence of a Mission's transitions, recorded in the event model. |
| **Fulfilment** | Whether a Mission or work package achieved its intent. Reaching a terminal lifecycle state does not establish it: a terminal state can be unfulfilled. **Open:** the design guidance of 2026-12-01 labels fulfilment "What was accomplished"; how that relates to "achieved its intent" is not settled. See [distinctions](../handbook/distinctions.md). |
| **Semantic floor** | The smallest set of meanings the engine fixes without knowing any state name. *Candidate* ([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)). |

## Charter and its content

| Term | Meaning |
|---|---|
| **Charter** | The logical responsibility that determines which guidance and governance apply to a piece of work. In plans, "Charter" also names the repository and service that implement it today (`spec-kitty-charter`); a page says which sense it means when that matters. See [logical architecture](../architecture/logical-architecture.md). |
| **Pack** | Charter's term; [Charter's glossary](https://github.com/spec-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md) defines it under "Charter Pack": "A distributable bundle of charter components (artifacts and their CRG edges) together with optional activation presets". Wayfinder does not define it separately. |
| **Open Packs** | The repository of published pack sources (`spec-kitty-open-packs`). |
| **Offering** | Charter's term ("Charter offering"): "Everything a project could adopt: the buffet. It is made of Charter Packs". See [Charter's glossary](https://github.com/spec-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md). |
| **Activation** | Charter's term for a project choosing what is in force from the offering; the chosen set is the Active Charter. Charter's glossary defines the related terms (activation context, activation preset, activated pack); see [Charter's glossary](https://github.com/spec-kitty/spec-kitty-charter/blob/main/docs/glossary/charter/README.md). Wayfinder does not define it separately. On which copy is authoritative, see [Charter](../architecture/charter.md#authority-and-local-copies). |

## Execution

| Term | Meaning |
|---|---|
| **Asset** | A Charter-defined executable definition: a prompt, a command or another supported form. |
| **Execution request** | A request for delegated work, mediated through Events. |
| **Outcome** | A correlated report of an execution, with origin and attribution. An outcome is evidence, not authority to advance state. |
| **Evidence** | What the engine evaluates when it decides on progression, such as execution outcomes and child Mission outcomes. |
| **Execution provider** | A participant that performs delegated work within its capabilities and authorisation. |
| **Harness** | An environment in which agents or tools execute, such as a coding assistant. |
| **Harness adaptation** | Translating applicable guidance into a harness-native form: capability negotiation, translation, materialisation and validation. *Candidate:* the four activities come from the dossier (section 06), and the advisers' collection records them as an adviser's proposal. |

## Persistence and presentation

| Term | Meaning |
|---|---|
| **Events** | The logical responsibility that holds the authoritative event history, its communication contracts, and the projections and readouts derived from it. In plans, "Events" also names the repository and service that implement it today (`spec-kitty-events`); a page says which sense it means when that matters. See [logical architecture](../architecture/logical-architecture.md). |
| **Event model** | The authoritative history of progression, its communication contracts, and the projections and readouts derived from it. |
| **Projection, readout** | A view derived from events. Never a competing authoritative state store. |
| **Workspace provider** | An implementation of workspace infrastructure: persistence, isolation, versioning and integration. Git is the reference provider. |
| **Presentation surface** | A place where people or programs see context, intent, progress and decisions and interact with Missions: a CLI, a dashboard, a chat. It chooses terminology and visible hierarchy. |

## Implementations, releases and investigations

| Term | Meaning |
|---|---|
| **Core** | The existing `spec-kitty` implementation. Today it carries several responsibilities at once. It is not a logical responsibility, and architecture pages do not use the name. The "core" in "core subdomain" is an unrelated classification. See [ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md). |
| **Legacy** | The 4.0 release line of the existing implementation. "rc9" is its ninth release candidate. See [strategic direction](../plans/strategic-direction.md). |
| **Successor** | The ecosystem built to the intended architecture, developed on a separate track from Legacy. See the [inception dossier](./inception-dossier.md#10-two-independent-development-tracks). |
| **Catfooding** | Using Spec Kitty to build Spec Kitty. |
| **Operation Rosetta** | Research of 2026-11-30 into what the existing Charter ecosystem can express, where its boundaries are and what it guarantees. It did not run the Charter service. See [Operation Rosetta](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/README.md). |
| **Operation First Light** | An assessment of 2026-12-01 that ran the Charter service on its own, without Core. Its record is kept in the Charter repository. See [dated reports](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md#dated-reports-not-current-facts). |
| **Operation Dung Heap** | A historical investigation, kept under its name. Its consolidated findings, verification qualifications and supporting evidence are to be incorporated or referenced when made available; none is held here yet, and nothing about it is reconstructed from recollection. |

## People and ways of working

| Term | Meaning |
|---|---|
| **Kira** | The external assistant that works with the Architect on the design and reviews this work. |
| **The advisers' collection** | The collection prepared by the Architect's advisers and handed over on 2026-12-01. It is not committed here. See the [reconciliation direction](./architect-direction-2026-12-01-reconciliation.md). |
| **Dispatcher** | A coordinating agent session for a line of work. |
| **Squad** | A small group of reviewing or researching agents. |

## Exploratory (not ratified)

Positions from a design conversation with an adviser, taken from the
advisers' collection, which calls them "exploratory positions, not ratified
definitions". They change no entry above. Questions about them are in the
[design session companion](../plans/design-sessions.md#session-7-context-boundaries).

| Term | Exploratory position |
|---|---|
| **Mission** (exploratory wording) | An undertaking towards an objective under applicable governance. Its coordination and its operational account are independent of the execution environment. |
| **Workspace** (exploratory) | The context and resources for execution, isolation and collaboration. A Git worktree is one technical realisation of it, not the responsibility itself. Compare "Workspace provider" above. |
| **Contribution** (exploratory) | An identifiable output intended to advance an undertaking, independent of the environment that produced it. To be explored without mandating a first-class entity too early. |
| **Consolidation** (exploratory) | Possibly not one concept. The word may conflate contribution integration, record reconciliation, acceptance evidence, dependency settlement, infrastructure retirement, recovery and Mission finalisation. **Open:** whether a domain-independent consolidation concept exists at all. An adviser's hypothesis: it is domain-specific, and a Mission definition may prescribe integration, selection, reconciliation or another treatment of outputs. A procurement may select one of several valid contributions; a research study may retain contradictory findings. |

## Authority and architectural knowledge

| Term | Meaning |
|---|---|
| **Human in Charge** | The principle that humans hold authority over objectives, governance, delegation and architectural decisions. Authority, not a mandatory approval step in every lifecycle. |
| **Architect** | The role that holds architectural decision authority for Wayfinder: the human in charge of its architecture. The holder is listed in `.github/CODEOWNERS`. Defined in [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md). |
| **Direction** | What the Architect has stated should guide the work. It applies from the moment it is given; an accepted decision record is the durable form that follows ([the Architect's answers](./architect-interview-2026-12-01.md), answer 7). |
| **Intended architecture** | The desired structure and its planned evolution, distinct from observed reality. It is the one scope of Wayfinder ([ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md)). |
| **Approved current architecture** | A term of ADR-0001 that ADR-0003 replaced. It now reads as ratified intent: intended architecture that the Architect has approved. |
| **Observed implementation** | Evidence of how the system is built and behaves. It is not a kind of Wayfinder page. Such evidence is kept apart from guidance, under [research evidence](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/README.md#how-this-sits-with-adr-0003), or in the component repositories. |
| **Proposal** | A candidate change awaiting evaluation and explicit approval. |
| **Expectation** | A quality attribute, invariant or acceptance criterion, with a stable identifier, allocated to the responsibilities that must uphold it. |
| **Deviation** | A difference between an approved expectation and observed implementation. Not automatically a defect. |
| **Product Promise** | A documented usage scenario and behavioural expectation, owned outside Wayfinder, often expressed in Gherkin. |
| **Airlock Problem** | The failure in which the person in charge is asked to consent without an intelligible choice, so that a recorded approval proves no informed judgement. *Candidate.* See [architectural assurance](../architecture/assurance.md#the-airlock-problem). |

## Strategic design (proposed)

These terms come from the
[strategic domain decomposition proposal](./strategic-domain-proposal.md) of
the Architect and Kira and from the Architect's terminology rulings of
2026-11-29 ([response](./architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)). Ruling numbers such as C-01 refer to that
response. Concepts the proposal names without defining are on the
[domain language](../architecture/domain-language.md) page, not here.

| Term | Meaning |
|---|---|
| **Architectural view** | A way of representing the intended architecture. There are three so far: domain decomposition, bounded contexts and logical architecture. Ruling C-01 chose "view"; the proposal says "perspectives", a word that keeps its ADR-0001 meaning. |
| **Domain decomposition** | The view of the problem space: "concerns existing independently of implementation." ([proposal, section 1](./strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Bounded context** | A semantic boundary: "where particular concepts, rules and models apply." The bounded contexts together form one view. "The seven logical responsibilities are not automatically seven bounded contexts", and ruling C-07 says not to treat the two as interchangeable. ([proposal, section 1](./strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Logical architecture** | The view of the solution space: "responsibilities fulfilling those concerns." ([proposal, section 1](./strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Subdomain** | A subdivision of collaborative work coordination (ruling C-22). The proposal's subdomains are candidates, "not established bounded contexts"; its section 2 calls the same rows "Candidate domain". ([proposal, section 3](./strategic-domain-proposal.md#3-candidate-domain-responsibilities)) |
| **Domain concern** | A concern of the problem space, as distinct from a logical solution responsibility (ruling C-19). No further definition is given. |
| **Domain-to-responsibility mapping** | The relationship between problem-space concerns and logical responsibilities (ruling C-06). Its arrows "indicate contributions to addressing a domain, not runtime dependencies or data ownership." ([proposal, section 4](./strategic-domain-proposal.md#4-domain-to-responsibility-mapping)) |
| **Allocation** | Assigning architectural expectations to responsible solution elements (ruling C-06). Ruling C-07 keeps semantic ownership, logical responsibility and concrete component allocation apart. **Open:** the verification bindings ([D-05](../plans/open-decisions.md#d-05-allocation-and-verification-bindings)). |
| **Application domain** | The domain of the work being coordinated, such as software development (ruling C-22). "None is intrinsic to collaborative work coordination." ([proposal, section 2](./strategic-domain-proposal.md#2-candidate-domain-map)) |
| **Solution mechanism** | Examples only, no definition: "Git, CLI, harnesses, event buses and services are solution mechanisms". ([proposal, section 2](./strategic-domain-proposal.md#2-candidate-domain-map)) |
| **Bounded context canvas** | A page that describes one bounded context in fixed sections. The proposal gives an instruction, not a definition: "Adapt the DDD Crew canvas with explicit decision authority, exclusions and candidate guarantees." ([proposal, section 5](./strategic-domain-proposal.md#5-wayfinder-bounded-context-canvas)) |
