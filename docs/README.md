---
okf_version: "0.2"
title: Wayfinder — Architectural Knowledge
description: Root index of Wayfinder, the architectural knowledge base of the Spec Kitty ecosystem, in its inception state.
doc_status: draft
updated: 2026-12-01T00:00:00Z
kind: Hub
agent:
  priority: 1
---

# Wayfinder — Architectural Knowledge

Wayfinder holds the ecosystem-level architectural knowledge of Spec Kitty. Today
that is its vision, logical boundaries, and candidate quality attributes,
invariants and acceptance scenarios. Allocating expectations to components is
part of its purpose and is not done yet
([D-05](./plans/open-decisions.md#d-05-allocation-and-verification-bindings),
[D-11](./plans/open-decisions.md#d-11-packaging-and-deployment)). The repository
[README](https://github.com/spec-kitty/wayfinder/blob/main/README.md) states its public purpose.

## Four different things

| | Where |
|---|---|
| **How we design** | The [design handbook](./handbook/) |
| **What we have designed** | Candidate intended architecture: [Architecture](./architecture/), with the vision, principles and glossary in [Context](./context/) and the open decisions in [Plans](./plans/). All `draft`. Source records in Context are kept as given. Being there approves nothing; how the Architect's rulings sit among these kinds is not decided. |
| **What we have decided** | [Decision records](./adr/) with status *Accepted*, and any page carrying the approval marker of ADR-0001 §2 (none yet) |
| **What we have observed** | Historical records and investigation findings about existing implementations, kept apart from guidance: [research evidence](https://github.com/spec-kitty/wayfinder/tree/main/docs/research/) |

> [!IMPORTANT]
> **Inception state.** Every page in this tree except ADR-0001 and ADR-0003 is `draft`, and
> nothing here is approved architecture yet. How approval works is decided:
> [ADR-0001](./adr/0001-architectural-authority-and-knowledge-lifecycle.md),
> accepted 2026-11-29. ADR-0003 was accepted the same day. ADR-0002 is
> *Proposed*.
>
> The owner selected the description in the
> [inception dossier](./context/inception-dossier.md) as the founding baseline.
> That selects a source. It does not approve the pages that elaborate it: the
> dossier itself says detailed designs "remain subject to explicit approval".

## Sections

- [Context](./context/) — vision, principles and terminology. Start with the
  [vision](./context/vision.md).
- [Design handbook](./handbook/) — how the Architect and Kira develop the
  intended architecture: designing from the problem, reasoning with evidence,
  distinctions to preserve and design sessions.
- [Architecture](./architecture/) — the candidate domain decomposition and
  bounded contexts, the seven logical responsibilities and their illustrative
  mapping to the candidate subdomains, the coordination semantics, the
  candidate quality attribute, invariant and acceptance registers, and a
  reference page pointing to historical implementation evidence.
- [Decision Records](./adr/) — architectural decisions, accepted or proposed.
- [Plans](./plans/) — the elaboration model, the architectural decisions needed
  next, the discussion companion for the design sessions and the discussion
  agenda drawn from research.
- [Operations](./operations/) — how this repository is protected and validated.
- [Research evidence](https://github.com/spec-kitty/wayfinder/tree/main/docs/research/) — what we have observed: historical records
  and investigation findings. Evidence, not guidance.
- [Changelog](./changelog/) — dated record of notable changes.

## Strategic design views

Prepared by a squad from the Architect and Kira's proposal of 2026-11-29 (draft,
not ratified): an architectural design proposal, which "does not acquire authority merely through
inclusion in the repository" (ruling C-05). Every subdomain, boundary and
mapping in them is a candidate. The proposal's three "perspectives" are called
**architectural views** here (ruling C-01); "perspective" keeps the meaning of
ADR-0001 §4.

1. [Strategic domain decomposition](./architecture/domain-decomposition.md) —
   the candidate subdomains of collaborative work coordination.
2. [Domain language](./architecture/domain-language.md) — which concepts belong
   to which candidate subdomain.
3. [Bounded context canvases](./architecture/contexts/README.md) — the template
   and the candidate Mission Coordination canvas.
4. [Domain-to-responsibility mapping](./architecture/domain-responsibility-mapping.md)
   — illustrative, not an allocation.
5. [Architectural elaboration](./plans/architectural-elaboration.md) — the
   seven-step model of design dependencies, which supersedes the five-step model
   (ruling C-02).
6. [Design session companion](./plans/design-sessions.md) — the way of working
   the Architect set out, the first session ("What exactly is a Mission,
   independently of the system that coordinates it?") and the question catalogue
   to challenge an emerging model against.

The Architect's rulings on the strategic design, and the substantive
uncertainties that remain, are in
[strategic design rulings and remaining uncertainties](./plans/strategic-design-conflicts.md).

## How to read a page

**What belongs in Wayfinder.** The Architect ruled on Wayfinder's scope on
2026-11-29 ([response](./context/architect-response-2026-11-29-strategic-design.md),
section 4): "Wayfinder describes the intended architecture, its quality
attributes, invariants, guarantees, and design direction. It is not a repository
for comprehensive descriptions of existing implementations." Three kinds of
knowledge are distinguished:

| Kind | Belongs | Where |
|---|---|---|
| Ratified architectural intent currently in force | In Wayfinder | ADR-0001 and ADR-0003 only, so far |
| Candidate architectural intent under development | In Wayfinder | The `draft` knowledge pages of [Context](./context/), [Architecture](./architecture/) and [Plans](./plans/), and the *Proposed* [ADRs](./adr/) |
| Historical observations and implementation evidence | In investigation records or the component repositories; Wayfinder may reference them for provenance or rationale | The Operation Rosetta records are kept under [research evidence](https://github.com/spec-kitty/wayfinder/tree/main/docs/research/), apart from guidance, by the Architect's [direction of 2026-12-01](./context/architect-direction-2026-12-01-research-placement.md); the architecture recovery investigation is referenced from [historical implementation evidence](./architecture/observed-implementation.md) |

The Architect's rulings are listed in the [source records](./context/founding-sources.md);
where they sit among these three kinds is not decided.

**Opening note and metadata.** A page's opening note names its **view**, and
its metadata states its **authority**
([ADR-0003](./adr/0003-wayfinder-scope-authority-and-views.md), decision 3).
ADR-0001 §4 named three perspectives for the opening note: approved current
architecture, intended architecture, and observed implementation. They conflict
with the scope ruling, so
[ADR-0003](./adr/0003-wayfinder-scope-authority-and-views.md) (Accepted)
replaces them with a separate scope (the intended architecture), authority
(candidate or ratified intent) and architectural view. Revising the opening
notes to name a view is later editorial work; until then they keep ADR-0001's
words.

A **proposal** is not a fourth perspective here. It is the approval state of a
page with `doc_status: draft` or an ADR with status *Proposed*: every page and
ADR in this tree except ADR-0001 and ADR-0003.

Source records, [Operations](./operations/) and the [Changelog](./changelog/)
hold no architectural knowledge and carry no view or authority.

Differences between sources are stated, not silently reconciled, unless the
Architect has ruled on them.

## Sources

- The founding sources: four records, each pinned to a revision, listed with
  the Architect's later rulings and the design proposals in
  [source records](./context/founding-sources.md). They carry intent; they are
  not ratified knowledge.
- Convention: Doc Kitty
  [`docs/context/convention.md`](https://github.com/spec-kitty/doc-kitty/blob/1acc49fbe209436d3c1666a86e8b3960ee19e5ac/docs/context/convention.md)
  at commit `1acc49f`.
- Historical evidence: the architecture-recovery investigation in
  [`spec-kitty/spec-kitty`](https://github.com/spec-kitty/spec-kitty/tree/b77416b899be7699080ea99ea8eb425dc3bd036d/docs/reports/architecture-recovery-assessment/2026-11-28)
  at commit `b77416b`. It is evidence, not design, and it stays there.

## Contributing

See [CONTRIBUTING.md](https://github.com/spec-kitty/wayfinder/blob/main/CONTRIBUTING.md) for issues, proposals and approval.
