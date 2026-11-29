---
title: Acceptance scenarios
description: Candidate architectural acceptance scenarios for Spec Kitty, proposed as review inputs rather than approved requirements or claims of conformance.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Architecture
kind: Reference
tags: [acceptance, scenarios, register, proposal]
related:
  - architecture/quality-attributes
  - architecture/invariants
  - architecture/observed-implementation
---

# Acceptance scenarios

> [!IMPORTANT]
> **Proposed, not satisfied.** These scenarios are review inputs. They are not
> Product Promises, not approved requirements, and not claims that the existing
> implementation conforms. Known obstacles in the existing implementation are
> listed separately, on the
> [observed implementation](./observed-implementation.md#obstacles-by-scenario)
> page.

AS-01 to AS-08 come from the founding direction's candidate list. AS-09 and
AS-10 are the two further candidates in the inception dossier of 2026-11-29.

| Id | Scenario | Responsibilities | Exercises |
|---|---|---|---|
| AS-01 | A non-software Mission type is added by configuration, without modifying the engine. | Charter, Mission Engine | INV-01, INV-02; QA-01, QA-09, QA-12 |
| AS-02 | A Mission lifecycle changes without altering engine semantics. | Charter, Mission Engine | INV-01, INV-02; QA-02, QA-09 |
| AS-03 | A work package delegates its fulfilment recursively to a child Mission. | Mission Engine, Events | INV-08, INV-09; QA-08 |
| AS-04 | Pending progression is recovered from authoritative events after an interruption. | Events, Mission Engine | INV-03; QA-05, QA-06 |
| AS-05 | A different presentation surface is introduced without a new authoritative state model. | Presentation, Events | INV-04; QA-04, QA-07 |
| AS-06 | The workspace storage arrangement changes without changing coordination semantics. | Workspace Infrastructure, Mission Engine | INV-05; QA-01, QA-02, QA-09 |
| AS-07 | A straightforward Mission runs on the reference Git provider without the operator manipulating Git directly. | Workspace Infrastructure, Presentation | INV-05; QA-11, QA-12 |
| AS-08 | Unsupported or unauthorised execution semantics are refused explicitly instead of silently degraded. | Harness Adaptation, Execution Providers, Mission Engine | INV-06, INV-07; QA-04 |
| AS-09 | Components remain independently buildable and operable without Wayfinder being available. | Every component | INV-10, INV-11; QA-03 |
| AS-10 | A qualified release preserves work and Mission integrity across supported coordination and integration workflows. | Mission Engine, Events, Workspace Infrastructure | INV-03, INV-09; QA-05 |

## Scenario notes

**AS-01.** The test is that the new type works with an unchanged engine. A
writing, research or cooking Mission is a fair candidate. Fulfilment, not mere
terminality, is what the scenario checks.

**AS-03.** The parent's lifecycle and governance decide what the child's outcome
means. Cycle prevention and the exact fulfilment semantics are open
([D-06](../plans/open-decisions.md#d-06-semantic-floor-and-recursive-fulfilment)).

**AS-04.** "Recovered" means no duplicated and no lost transition, and a pending
execution remains distinguishable from lifecycle state.

**AS-07.** The operator does not need to understand branches, worktrees or event
persistence to commission straightforward work. Deliberate stops that
governance requires still apply (QA-11).

**AS-08.** A refusal names what was not supported or not authorised. A
capability a contract can express but no provider supports is refused, not
approximated.

**AS-10.** Depends on what "supported workflows" means for the successor (5.0);
that is set when the scenario is accepted.

## Refinement

When the human in charge accepts a scenario, it is refined with:

1. **Stimulus** — what happens.
2. **Context** — the configuration and state it happens in.
3. **Expected response** — what must be true afterwards.
4. **Measurable criterion** — how pass or fail is decided.
5. **Responsible boundaries** — which responsibilities owe the response.
6. **Verification evidence** — what each responsible component provides, at
   which revision.

A refinement does not prescribe a mechanism unless the guarantee genuinely
requires one. It keeps explicit human authority apart from mandatory manual
approval at every transition.
