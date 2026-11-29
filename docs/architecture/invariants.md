---
title: Architectural invariants
description: Candidate register of the architectural invariants that must survive any implementation of Spec Kitty, with their source and owning responsibilities.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Reference
tags: [invariants, register, proposal]
related:
  - architecture/quality-attributes
  - architecture/acceptance-scenarios
  - architecture/logical-architecture
---

# Architectural invariants

> [!IMPORTANT]
> **Candidate register, not ratified.** Each invariant restates the founding
> direction of 2026-11-29 as a property that must hold whatever the
> implementation. None is derived from existing tests or code. The 41
> guarantees the investigation inferred from tests are not imported; see
> [observed implementation](./observed-implementation.md#the-41-inferred-guarantees).

An invariant says *what must hold*, not *how*. "Upheld by" names the logical
responsibilities that would carry it; allocation to repositories is open
([D-05](../plans/open-decisions.md#d-05-allocation-and-verification-bindings)).

## Coordination

### INV-01 The engine holds no domain knowledge

The Mission Engine contains no mission-type names, lifecycle state names, phases
or fixed organisational hierarchy. *Upheld by:* Mission Engine. *Serves:* QA-01, QA-09.

### INV-02 Charter determines what applies

Lifecycle definitions, transition requirements, guards and assets that apply to a
Mission come from Charter. No other responsibility introduces a competing
definition format or governance mechanism. *Upheld by:* Charter, Mission Engine. *Serves:* QA-02, QA-09.

### INV-03 Progression is authoritative in the event model

Mission progression is derivable from the authoritative event record. Every
other view is reconstructed from it and never treated as a competing authority.
*Upheld by:* Events, Mission Engine. *Serves:* QA-05, QA-06.

### INV-08 Recursion uses the same semantics at every level

A child Mission fulfils a work package through the same coordination semantics
as any Mission. Its outcome is evidence for the parent, whose own lifecycle and
governance decide. *Upheld by:* Mission Engine. *Serves:* QA-08.

### INV-09 Outcomes are evidence, not authority

An execution outcome, correlated to its request and attributed to its origin, is
evidence for evaluating progression. It does not advance state by itself.
*Upheld by:* Mission Engine, Events, Execution Providers. *Serves:* QA-05.

## Execution and adaptation

### INV-06 Unsupported or unauthorised semantics are refused explicitly

When a provider, harness or deployment cannot support a requested semantic, or
governance does not authorise it, the request is refused with a reason. It is
never silently weakened or dropped. *Upheld by:* Harness Adaptation, Execution
Providers, Mission Engine. *Serves:* QA-04.

### INV-07 Four separate questions about execution

What an asset contract can express, what a provider supports, what a deployment
permits and what governance authorises are answered independently. A yes to one
implies nothing about the others. *Upheld by:* Charter, Harness Adaptation,
Execution Providers. *Serves:* QA-02.

## Persistence and presentation

### INV-04 Presentation holds no authoritative state

A presentation surface reads state from readouts and submits intent through the
engine. It creates no domain model or state store of its own, and different
surfaces share operations and authority rather than implement competing control
logic. *Upheld by:* Presentation, Events. *Serves:* QA-07.

### INV-05 Coordination does not depend on Git

Coordination semantics hold for any conforming workspace provider. Git is the
reference provider; its guarantees are kept for it, not elevated into engine
semantics. *Upheld by:* Workspace Infrastructure, Mission Engine. *Serves:* QA-09.

## Ecosystem and authority

### INV-10 Wayfinder is design-time only

No component needs Wayfinder at build time or run time, or as a code dependency.
*Upheld by:* every component. *Serves:* QA-03.

### INV-11 Components own their contracts

A component repository is authoritative for its own contracts and internal
design. Wayfinder records expectations of a component, not its contracts.
*Upheld by:* every component, Wayfinder. *Serves:* QA-01, QA-03.

### INV-12 Human in Charge is authority, not a mandatory step

Humans set objectives, governance and delegated authority. Within that authority
a lifecycle may be wholly automated. Explicit human approval is required where
governance demands it, and governance can always demand it.
*Upheld by:* Charter, Mission Engine. *Serves:* QA-11.

### INV-13 Distribution confers no authority

Distributing an expectation to a component, merging a pull request, closing an
issue or applying a label does not make architectural knowledge approved. Only
the explicit approval act does
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
*Upheld by:* Wayfinder.

## Not yet stated

The founding direction leaves these without an invariant. Each is recorded as a
decision, not filled in:

- the semantic floor the engine fixes ([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment));
- whether a running Mission keeps the definition it started with ([D-07](../plans/open-decisions.md#d-07-definition-revision-binding));
- what makes an executor's report count as evidence ([D-08](../plans/open-decisions.md#d-08-transition-request-and-outcome-contract)).
