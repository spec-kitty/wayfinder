---
title: Architectural invariants
description: Candidate register of the architectural invariants that must survive any implementation of Spec Kitty, with their source and owning responsibilities.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Reference
tags: [research, historical-record, invariants, register]
related:
  - research
  - architecture/quality-attributes
  - architecture/acceptance-scenarios
  - architecture/logical-architecture
  - ref: architecture/assurance
    note: The traceability chain and the candidates on informed authority and on attestations.
---

# Architectural invariants

> [!NOTE]
> **Historical record.** This page is a copy, as at revision `173498b`, of a
> page of the architectural reference that was rewritten on 11 December 2026.
> It is kept as written. It is not current architecture. The current reference
> is the [architecture overview](../../architecture/README.md); what replaced
> this page: the rewritten [guarantees and
> invariants](../../architecture/invariants.md) and the [qualities, invariants
> and guarantees](../../architecture/domain/guarantees.md) of the domain. Only
> this note, the frontmatter and link targets have changed, and the pages it
> links to have been rewritten since.

An architectural invariant is a property that must hold whatever the
implementation. This page registers thirteen candidates, INV-01 to INV-13.

*View: logical architecture.*

Each invariant restates a statement of the
[founding sources](../../context/founding-sources.md). None is derived from
existing tests or code. The 41 guarantees that the architecture-recovery
investigation inferred from tests are not imported; see
[historical implementation evidence](../../architecture/observed-implementation.md#the-41-inferred-guarantees).

An invariant says *what must hold*, not *how*. "Upheld by" names the logical
responsibilities that would carry it; allocation to repositories is open
([D-05](../../plans/open-decisions.md#left-to-solution-design)).

The trace is incomplete. INV-13 has no "Serves" clause, and no scenario
exercises INV-13. No scenario from the founding sources exercises INV-12;
AS-10, a candidate added on 2026-12-01, has no trace drawn up. INV-10, INV-11 and INV-13 are "upheld by" parties
outside the seven responsibilities. These are kept as
[elaboration inputs](../../plans/elaboration-inputs.md#5-architectural-assurance),
not filled in here.

## Coordination

### INV-01 The engine holds no domain knowledge

Here "domain knowledge" means application-domain knowledge: knowledge of the
domain of the work being coordinated (ruling C-22).

The Mission Engine contains no mission-type names, lifecycle state names, phases
or fixed organisational hierarchy. *Upheld by:* Mission Engine. *Serves:* QA-01, QA-09.

### INV-02 Charter determines what applies

Lifecycle definitions, transition requirements, guards and assets that apply to a
Mission come from Charter. *Upheld by:* Charter, Mission Engine. *Serves:* QA-02, QA-09.

### INV-03 Progression is authoritative in the event model

Mission progression is derivable from the authoritative event record. Every
other view is reconstructed from it and never treated as a competing authority.
*Upheld by:* Events, Mission Engine. *Serves:* QA-05, QA-06.

### INV-08 Recursion uses the same semantics at every level

A child Mission fulfils a work package through the same coordination semantics
as any Mission, with no special engine entity for an organisational level. Its
outcome becomes evidence for the parent; how it does so is open
([D-06](../../plans/open-decisions.md#left-to-solution-design)). *Upheld by:* Mission Engine. *Serves:* QA-08.

### INV-09 Outcomes are evidence, not authority

An execution outcome, correlated to its request and attributed to its origin, is
evidence for evaluating progression. It does not advance state by itself.
*Upheld by:* Mission Engine, Events, Execution Providers. *Serves:* QA-05.

## Execution and adaptation

### INV-06 Unsupported or unauthorised semantics are refused explicitly

When a provider, harness or deployment cannot support a requested semantic, or
governance does not authorise it, the request is refused explicitly. It is never
silently weakened or degraded. *Upheld by:* Harness Adaptation, Execution
Providers, Mission Engine. *Serves:* QA-04.

### INV-07 Four separate questions about execution

What an asset contract can express, what a provider supports, what a deployment
permits and what governance authorises are kept separate. The four-way split is
the [inception brief](../../context/inception-brief.md#coordination-semantics)'s:
"the expressive capability of a contract", "provider support", "deployment
permissions" and "governance authority". The
[dossier](../../context/inception-dossier.md#05-event-mediated-execution) also
separates four: "the expressiveness of an asset contract from execution-provider
capability, permissions and deployment policy". It has "permissions" and
"deployment policy" where the brief has "deployment permissions" and "governance
authority". *Upheld by:* Charter, Harness Adaptation,
Execution Providers. *Serves:* QA-02.

## Persistence and presentation

### INV-04 Presentation holds no authoritative state

A presentation surface reads state from readouts and submits intent through the
engine. It creates no competing domain model or authoritative state store, and different
surfaces share operations and authority rather than implement competing control
logic. *Upheld by:* Presentation, Events. *Serves:* QA-07.

### INV-05 Coordination semantics do not depend on the storage arrangement

Coordination semantics do not change with the workspace storage arrangement.
Git is the reference provider, not an intrinsic domain requirement (the
[inception brief](../../context/inception-brief.md#logical-responsibilities)'s
wording). The [dossier](../../context/inception-dossier.md#06-persistence-harnesses-and-operator-experience)
calls Git "the tactical reference provider" and says storage arrangements
"should be configurable". *Upheld by:* Workspace Infrastructure, Mission Engine. *Serves:* QA-09.

## Ecosystem and authority

### INV-10 Wayfinder is design-time only

No component needs Wayfinder at build time or run time, or as a code dependency.
*Upheld by:* every component. *Serves:* QA-03.

### INV-11 Components own their contracts

A component repository is authoritative for its own contracts and internal
design. Wayfinder records expectations of a component, not its contracts.
*Upheld by:* every component, Wayfinder. *Serves:* QA-01, QA-03.

### INV-12 Human in Charge is authority, not a mandatory step

Humans retain authority over objectives, delegation, governance and
architectural decisions. Human participation in every operation is not
mandatory: explicit human authority is distinct from mandatory manual approval
at every transition.
*Upheld by:* Charter, Mission Engine. *Serves:* QA-11.

This wording says where authority sits. It does not say that an approval is
informed, nor what a given approval permits. The second is
[authorisation integrity](../../architecture/assurance.md#human-authority-and-authorisation-integrity),
which the Architect recommends keeping as a separate candidate invariant: "A
system can respect the first whilst violating the second." It is not part of
this invariant.

### INV-13 Distribution confers no authority

Distributing an expectation to a component, merging a pull request, closing an
issue or applying a label does not make architectural knowledge approved. Only
the explicit approval act does
([ADR-0001](../../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).
*Upheld by:* Wayfinder.

## Not yet stated

The founding direction leaves these without an invariant. Each is recorded as a
decision, not filled in:

- the semantic floor the engine fixes ([D-06](../../plans/open-decisions.md#left-to-solution-design));
- whether a running Mission keeps the definition it started with ([D-07](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter));
- what makes an executor's report count as evidence ([D-08](../../plans/open-decisions.md#left-to-solution-design)).

The collection prepared by the Architect's advisers and handed over on
2026-12-01 raises two further candidates. They do
not come from the founding sources and none is registered:

- **authorisation integrity**: an authorisation permits what was presented to
  the person and understood, and nothing wider; a tentative or accidental
  response authorises nothing. The Architect recommends keeping it separate
  from INV-12 (human authority) and says it "deserves explicit architectural
  attention"
  ([assurance](../../architecture/assurance.md#human-authority-and-authorisation-integrity)).
  The wording here is a candidate, not the Architect's;
- invalidating an attestation revokes its authority and does not erase the
  record of the attestation or of its invalidation (proposed by an adviser;
  [assurance](../../architecture/assurance.md#who-decides-what-and-what-evidence-keeps)).
