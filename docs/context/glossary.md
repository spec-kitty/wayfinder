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
  - ref: adr/0003-coordination-model
    note: The proposed coordination model, where the terms marked proposed come from.
  - adr/0001-architectural-authority-and-knowledge-lifecycle
---

# Glossary

> [!NOTE]
> **Perspective: intended architecture, proposed.** Terms follow the
> [founding sources](./founding-sources.md).
> Where a term's exact semantics are still open, the entry says so and links the
> open decision. An entry marked *(proposed)* comes from the proposed
> [coordination model](../architecture/coordination-semantics.md)
> ([ADR-0003](../adr/0003-coordination-model.md)), not from the sources.

## Coordination

| Term | Meaning |
|---|---|
| **Mission** | The domain object of coordination: an intent pursued under an applicable Mission definition. |
| **Mission type** | A Charter-defined kind of Mission (for example software development, research or writing) with its lifecycle definitions, guards and assets. Introduced by configuration. |
| **Mission definition** | The applicable configuration for a Mission, as determined by Charter: lifecycles, transition requirements, assets and policy. |
| **Definition revision** | One version of a Mission definition. How a running Mission binds to one is open ([D-07](../plans/open-decisions.md#d-07-definition-revision-binding)). |
| **Binding**, **rebinding** | *(proposed)* A Mission is bound to the definition revision it started with; rebinding is the explicit, recorded move to another revision. |
| **Lifecycle** | A configuration-defined state machine that the Mission Engine interprets. State names and phases belong to the definition, never to the engine. |
| **Reference configuration** | A configuration that serves as a reference, such as the nine-state software work-package lifecycle. It is not an engine property or a universal vocabulary. |
| **Work package** | A unit of work inside a Mission. |
| **Subject** | *(proposed)* A Mission or a work package, seen as the thing that follows a lifecycle and has a state. |
| **State** | Where a subject is in its lifecycle. A subject has one state at a time. |
| **Initial state** | The state a new subject is in. |
| **Terminal state**, **terminality** | A state in which a subject has ended. Terminality says the subject ended, not whether it achieved its intent. |
| **Fulfilment** | Whether a Mission or work package achieved its intent: fulfilled or unfulfilled. Distinct from terminality: a terminal state can be unfulfilled. |
| **Transition** | A move of a subject from one state to another, subject to the definition's requirements. |
| **Transition request** | An actor asking for one transition of one subject. A request can be refused. |
| **Pending transition** | A transition request that has been admitted and not yet decided. Distinct from lifecycle state. The dossier's phrase is "pending transition execution". |
| **Authorised**, **refused**, **withdrawn** | *(proposed)* The three ways a transition request ends. Only an authorised request changes the subject's state. A refusal is the engine's; a withdrawal is an authorised actor's. |
| **Guard** | A condition a transition requires, defined by Charter and evaluated against evidence. A guard does no work. |
| **Action** | Work a transition requires, described by an asset and performed by an execution provider. Its execution outcome is evidence. |
| **Progression** | The authoritative sequence of a subject's transitions, recorded in the event model. |
| **Semantic floor** | The smallest set of meanings the engine fixes without knowing any state name. Candidate only ([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)). |
| **Delegation** | A work package handing its fulfilment to a child Mission. |
| **Child Mission** | A Mission to which a work package delegates its fulfilment. Its fulfilment is evidence for the parent. |
| **Actor** | Whoever makes a request: a person or an AI agent, acting for a principal. |
| **Principal**, **agent** | *(proposed)* The principal is the party on whose authority something is asked or done; the agent is the party that asks or does it. They can be the same. |

## Execution

| Term | Meaning |
|---|---|
| **Asset** | A Charter-defined executable definition: a prompt, a command or another supported form. |
| **Asset contract** | What an asset expresses: what is to be done, what it needs and what it reports. Separate from what a provider supports, a deployment permits and governance authorises. |
| **Execution request** | A request for delegated work, mediated through Events. |
| **Execution attempt** | *(proposed)* One try at one execution request by one provider. |
| **Session** | *(proposed)* One continuous period of work by one actor or provider. Not a unit of coordination. |
| **Outcome**, **execution outcome** | A correlated report of an execution, with origin and attribution. An outcome is evidence, not authority to advance state. Whether a subject achieved its intent is its fulfilment, not its outcome. |
| **Evidence** | A recorded fact that the engine judges a guard on, such as an execution outcome or a child Mission's fulfilment. Evidence that a component meets an expectation is called verification evidence. |
| **Failed verification** | An action that ran and found a fault. It yields evidence. |
| **Infrastructure failure** | An action that did not run to a report. It yields no evidence. |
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
