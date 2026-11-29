---
title: Glossary
description: Terms used across the Wayfinder knowledge base, for coordination, execution, assurance and architectural knowledge.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Context
kind: Glossary
tags: [glossary, terminology]
related:
  - architecture/coordination-semantics
  - adr/0001-architectural-authority-and-knowledge-lifecycle
---

# Glossary

> [!NOTE]
> **Perspective: intended architecture, proposed.** Terms follow the
> [founding sources](./founding-sources.md).
> Where a term's exact semantics are still open, the entry says so and links the
> open decision.

## Coordination

| Term | Meaning |
|---|---|
| **Mission** | The domain object of coordination: an intent pursued under an applicable Mission definition. |
| **Mission type** | A Charter-defined kind of Mission (for example software development, research or writing) with its lifecycle definitions, guards and assets. Introduced by configuration. |
| **Mission definition** | The applicable configuration for a Mission: lifecycle definitions, transition requirements, guards and assets, as determined by Charter. How a running Mission binds to a definition revision is open ([D-07](../plans/open-decisions.md#d-07-definition-revision-binding)). |
| **Lifecycle** | A configuration-defined state machine that the Mission Engine interprets. State names and phases belong to the definition, never to the engine. |
| **Reference configuration** | A configuration that serves as a reference, such as the nine-state software work-package lifecycle. It is not an engine property or a universal vocabulary. |
| **Work package** | A unit of work inside a Mission. |
| **Child Mission** | A Mission to which a work package delegates its fulfilment. Its outcome is evidence for the parent. |
| **Transition** | A move between lifecycle states, subject to the definition's requirements and guards. |
| **Pending transition execution** | A requested transition whose required actions or evidence are not yet complete. Distinct from lifecycle state. |
| **Guard** | A condition a transition requires, defined by Charter and evaluated against evidence. |
| **Progression** | The authoritative sequence of a Mission's transitions, recorded in the event model. |
| **Fulfilment** | Whether a Mission or work package achieved its intent. Distinct from terminality: a terminal state can be unfulfilled. |
| **Semantic floor** | The smallest set of meanings the engine fixes without knowing any state name. Candidate only ([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)). |

## Execution

| Term | Meaning |
|---|---|
| **Asset** | A Charter-defined executable definition: a prompt, a command or another supported form. |
| **Execution request** | A request for delegated work, mediated through Events. |
| **Outcome** | A correlated report of an execution, with origin and attribution. An outcome is evidence, not authority to advance state. |
| **Evidence** | What the engine evaluates when it decides on progression, such as execution outcomes and child Mission outcomes. |
| **Execution provider** | A participant that performs delegated work within its capabilities and authorisation. |
| **Harness** | An environment in which agents or tools execute, such as a coding assistant. |
| **Harness adaptation** | Translating applicable guidance into a harness-native form: capability negotiation, translation, materialisation and validation. |

## Persistence and presentation

| Term | Meaning |
|---|---|
| **Event model** | The authoritative history of progression, its communication contracts, and the projections and readouts derived from it. |
| **Projection, readout** | A view derived from events. Never a competing authoritative state store. |
| **Workspace provider** | An implementation of workspace infrastructure: persistence, isolation, versioning and integration. Git is the reference provider. |
| **Presentation surface** | A place where people or programs see context, intent, progress and decisions and interact with Missions: a CLI, a dashboard, a chat. It chooses terminology and visible hierarchy. |

## Authority and architectural knowledge

| Term | Meaning |
|---|---|
| **Human in Charge** | The principle that humans hold authority over objectives, governance, delegation and architectural decisions. Authority, not a mandatory approval step in every lifecycle. |
| **Architect** | The role that holds architectural decision authority for Wayfinder: the human in charge of its architecture. The holder is listed in `.github/CODEOWNERS`. Defined in [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md). |
| **Approved current architecture** | The authorised description of the present baseline, supported by evidence. |
| **Intended architecture** | The desired structure and approved evolution, distinct from observed reality. |
| **Observed implementation** | Evidence of how the system is built and behaves. |
| **Proposal** | A candidate change awaiting evaluation and explicit approval. |
| **Expectation** | A quality attribute, invariant or acceptance criterion, with a stable identifier, allocated to the responsibilities that must uphold it. |
| **Deviation** | A difference between an approved expectation and observed implementation. Not automatically a defect. |
| **Product Promise** | A documented usage scenario and behavioural expectation, owned outside Wayfinder, often expressed in Gherkin. |

## Strategic design (proposed)

These entries quote the
[strategic domain decomposition proposal](./strategic-domain-proposal.md)
(draft, not ratified) and, where noted, the founding sources. Each is marked
"(proposed)": the proposal's standing is open (conflict C-05 on the
[conflicts page](../plans/strategic-design-conflicts.md)), and none of these
meanings has been decided. Where a source gives examples and no definition, the
entry says so. Concepts the proposal names without defining are listed as
"named, not defined" on the [domain language](../architecture/domain-language.md)
page, not here.

| Term | Meaning |
|---|---|
| **Domain decomposition** (proposed) | One of the proposal's three "perspectives" ([C-01](../plans/strategic-design-conflicts.md#c-01-perspective-names-two-different-triples)): "**Domain decomposition (problem space):** concerns existing independently of implementation." ([proposal, section 1](./strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Bounded context** (proposed) | One of the proposal's three "perspectives" ([C-01](../plans/strategic-design-conflicts.md#c-01-perspective-names-two-different-triples)): "**Bounded contexts (semantic boundaries):** where particular concepts, rules and models apply." The proposal adds: "The seven logical responsibilities are not automatically seven bounded contexts." ([proposal, section 1](./strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Logical architecture** (proposed) | One of the proposal's three "perspectives" ([C-01](../plans/strategic-design-conflicts.md#c-01-perspective-names-two-different-triples)): "**Logical architecture (solution space):** responsibilities fulfilling those concerns." ([proposal, section 1](./strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Application domain** (proposed) | The proposal: "software development is an application domain" and "None is intrinsic to collaborative work coordination." ([proposal, section 2](./strategic-domain-proposal.md#2-candidate-domain-map)). The inception brief: "Software development is a supported application, not the defining domain." ([brief](./inception-brief.md#vision)). Neither source defines the term further. |
| **Solution mechanism** (proposed) | Examples only, no definition: "Git, CLI, harnesses, event buses and services are solution mechanisms" and "None is intrinsic to collaborative work coordination." ([proposal, section 2](./strategic-domain-proposal.md#2-candidate-domain-map)) |
| **Bounded context canvas** (proposed) | The proposal's instruction, not a definition: "Adapt the DDD Crew canvas with explicit decision authority, exclusions and candidate guarantees. Use consistent Markdown sections; visual canvases should derive from the same source rather than introduce parallel authority." ([proposal, section 5](./strategic-domain-proposal.md#5-wayfinder-bounded-context-canvas)) |
