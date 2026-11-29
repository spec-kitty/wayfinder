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
  - context/architect-response-2026-11-29-strategic-design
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
| **Lifecycle** | A configuration-defined state machine that the Mission Engine interprets. State names and phases belong to the definition, never to the engine. Ruling C-25: "Declared lifecycle states and their meanings belong to work definition. The current state of a running Mission belongs semantically to coordination. This does not establish physical data ownership or persistence arrangements." ([response](./architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)) |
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
| **Observed implementation** | Evidence of how the system is built and behaves. Under the Architect's scope ruling, such evidence belongs in investigation records or component repositories, and Wayfinder may reference it for provenance or rationale ([response](./architect-response-2026-11-29-strategic-design.md#4-wayfinders-scope--d-03), section 4; [ADR-0003](../adr/0003-wayfinder-scope-and-knowledge-categories.md), proposed). |
| **Proposal** | A candidate change awaiting evaluation and explicit approval. |
| **Expectation** | A quality attribute, invariant or acceptance criterion, with a stable identifier, allocated to the responsibilities that must uphold it. |
| **Deviation** | A difference between an approved expectation and observed implementation. Not automatically a defect. |
| **Product Promise** | A documented usage scenario and behavioural expectation, owned outside Wayfinder, often expressed in Gherkin. |

## Strategic design (proposed)

These entries quote two sources: the
[strategic domain decomposition proposal](./strategic-domain-proposal.md) of the
Architect and Kira (draft, not ratified; an architectural design proposal), and
the terminology rulings in the Architect's
[response](./architect-response-2026-11-29-strategic-design.md) of 2026-11-29.
Each entry is marked "(proposed)": the page is `draft`, and no meaning is
ratified until the page is approved under
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).
Where a source gives examples and no definition, the entry says so. Concepts the
proposal names without defining are listed as "named, not defined" on the
[domain language](../architecture/domain-language.md) page, not here.

| Term | Meaning |
|---|---|
| **Architectural view** (proposed) | Ruling C-01: "Use architectural views for domain decomposition, bounded contexts, and logical architecture. Retain the existing governance meaning of perspective pending any formal revision of ADR-0001." ([response, section 3](./architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)). The proposal calls the three "perspectives" ([proposal, section 1](./strategic-domain-proposal.md#1-purpose-and-perspectives)). |
| **Domain decomposition** (proposed) | One of the three architectural views: "**Domain decomposition (problem space):** concerns existing independently of implementation." ([proposal, section 1](./strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Bounded context** (proposed) | A semantic boundary; the bounded contexts together form one of the three architectural views (C-01): "**Bounded contexts (semantic boundaries):** where particular concepts, rules and models apply." The proposal adds: "The seven logical responsibilities are not automatically seven bounded contexts." ([proposal, section 1](./strategic-domain-proposal.md#1-purpose-and-perspectives)). Ruling C-07: "Do not treat bounded contexts and logical responsibilities as interchangeable." ([response, section 3](./architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)) |
| **Logical architecture** (proposed) | One of the three architectural views: "**Logical architecture (solution space):** responsibilities fulfilling those concerns." ([proposal, section 1](./strategic-domain-proposal.md#1-purpose-and-perspectives)) |
| **Subdomain** (proposed) | Ruling C-22: "Use subdomain consistently for the subdivisions of collaborative work coordination." ([response, section 3](./architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)). The proposal: "These are candidate subdomains, not established bounded contexts." ([proposal, section 3](./strategic-domain-proposal.md#3-candidate-domain-responsibilities)). The proposal's section 2 calls the same rows "Candidate domain". |
| **Domain concern** (proposed) | Ruling C-19: "Use domain concerns when describing the problem space, distinguishing them from logical solution responsibilities." ([response, section 3](./architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)). No further definition is given. |
| **Domain-to-responsibility mapping** (proposed) | Ruling C-06: "Use domain-to-responsibility mapping for the relationship between problem-space concerns and logical responsibilities." ([response, section 3](./architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)). The proposal: "Arrows indicate contributions to addressing a domain, not runtime dependencies or data ownership." ([proposal, section 4](./strategic-domain-proposal.md#4-domain-to-responsibility-mapping)) |
| **Allocation** (proposed) | Ruling C-06: "Reserve allocation for assigning architectural expectations to responsible solution elements." ([response, section 3](./architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)). Ruling C-07 distinguishes "semantic ownership, logical responsibility, and concrete component allocation"; "Detailed verification bindings remain open under D-05" ([D-05](../plans/open-decisions.md#d-05-allocation-and-verification-bindings)). |
| **Application domain** (proposed) | The proposal: "software development is an application domain" and "None is intrinsic to collaborative work coordination." ([proposal, section 2](./strategic-domain-proposal.md#2-candidate-domain-map)). Ruling C-22: "Qualify application domain where necessary to distinguish the domain of the work being coordinated." ([response, section 3](./architect-response-2026-11-29-strategic-design.md#3-resolution-of-strategic-design-conflicts)). The inception brief: "Software development is a supported application, not the defining domain." ([brief](./inception-brief.md#vision)) |
| **Solution mechanism** (proposed) | Examples only, no definition: "Git, CLI, harnesses, event buses and services are solution mechanisms" and "None is intrinsic to collaborative work coordination." ([proposal, section 2](./strategic-domain-proposal.md#2-candidate-domain-map)) |
| **Bounded context canvas** (proposed) | The proposal's instruction, not a definition: "Adapt the DDD Crew canvas with explicit decision authority, exclusions and candidate guarantees. Use consistent Markdown sections; visual canvases should derive from the same source rather than introduce parallel authority." ([proposal, section 5](./strategic-domain-proposal.md#5-wayfinder-bounded-context-canvas)) |
