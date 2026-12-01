![Wayfinder — A compass for architectural evolution](assets/wayfinder-banner.png)

# Spec Kitty — Wayfinder

**A compass for architectural evolution.**

Wayfinder is where the Spec Kitty ecosystem keeps its architecture: what the system is meant to be, how we intend to get there, and what must stay true along the way. It guides design decisions. It does not dictate implementation.

> Coordinate through contracts. Collaborate through events. Specialise through configuration.

## Vision

Spec Kitty is a domain-agnostic system for effective work coordination and execution. It lets humans and artificial intelligence work together towards shared objectives under explicit governance.

Its architecture should accommodate different domains, organisational structures, execution environments, and ways of working without requiring fundamental changes to its coordination mechanics.

Wayfinder supports the independent evolution of the ecosystem's components while preserving the integrity and coherence of the system as a whole.

## Purpose and responsibilities

Wayfinder maintains ecosystem-level architectural knowledge, including:

- **Architectural vision:** the system's purpose, guiding principles, and design direction.
- **Intended architecture:** the desired structure and its planned evolution, shown in three views: domain decomposition, bounded contexts and logical architecture.
- **Quality attributes:** the properties that determine architectural fitness.
- **Architectural invariants and acceptance criteria:** the guarantees that must survive implementation changes.
- **Responsibility allocation:** the architectural expectations assigned to individual components.

The pages follow the documentation conventions of [Doc Kitty](https://github.com/spec-kitty/doc-kitty).

## A compass as well as a map

Wayfinder says where we intend to go and how we intend to get there. It keeps
architectural knowledge and strategic direction in one place. Each component
keeps responsibility for its own engineering. Wayfinder communicates
direction; it does not prescribe how contributors work, and it approves no
operational work.

The [knowledge base index](docs/README.md#a-compass-as-well-as-a-map) shows
which concern lives where.

## Architectural principles

### Intent precedes implementation

Architectural decisions are derived from purpose, requirements, quality attributes, and deliberate trade-offs. Existing implementation choices provide context and evidence, but do not automatically establish requirements.

### Preserve guarantees, not mechanisms

Implementation mechanisms may be replaced, consolidated, or retired provided the relevant guarantees remain adequately assured.

Architectural acceptance criteria establish what must hold. They should not unnecessarily prescribe how it is achieved.

### Independent evolution

Components should remain independently buildable, operable, and evolvable within their defined responsibilities and contracts.

Wayfinder is a design-time coordination capability. It is not a runtime dependency of the systems it describes.

### Explicit authority

Architectural authority is established through explicit approval, not through the existence, repetition, or distribution of documentation.

Component-owned contracts and internal designs remain authoritative within their respective repositories.

### Human in Charge

Humans retain authority over objectives, architectural direction, governance, and delegated responsibilities. Automation and collaborative intelligence support informed decision-making without displacing that authority.

### Operator experience matters

A capable system must also be usable, understandable, and practical to adopt.

The complexity exposed to an operator should reflect the complexity of their work, not the incidental complexity of its implementation.

## Architectural elaboration

Design starts from the problem: what coordination means comes first. Who is responsible for what, and how it is built, follow from that understanding.

The [elaboration model](docs/plans/architectural-elaboration.md) shows which parts of the design depend on which. It shows dependencies and priorities. It is not a sequence of mandatory phases, and a later discovery may send the design back to an earlier step.

Wayfinder favours progressive elaboration over premature completeness. Draft architectural knowledge is expected to evolve as understanding develops.

Incompleteness is permissible. False claims of completeness are not.

## Architectural knowledge and evolution

Wayfinder distinguishes between:

| | Meaning |
|---|---|
| Architectural scope | What Wayfinder describes: the intended architecture, its quality attributes, invariants, guarantees and design direction. |
| Architectural authority | Whether a description binds: candidate intent (proposed) or ratified intent (approved). |
| Architectural view | How the intended architecture is represented: domain decomposition, bounded contexts, logical architecture and others. |

The accepted [ADR-0003](docs/adr/0003-wayfinder-scope-authority-and-views.md) sets this model; [How to read a page](docs/README.md#how-to-read-a-page) explains it.

Evidence about existing implementations is kept apart from guidance, under [docs/research/](https://github.com/spec-kitty/wayfinder/tree/main/docs/research/). It can explain a decision. It does not become architecture by being kept here. Where two sources differ, the pages say so.

## Architectural assurance

Wayfinder connects architectural intent to expectations that can be checked: from the vision, through quality attributes and invariants, to acceptance criteria and the evidence that they hold. [Architectural assurance](docs/architecture/assurance.md) describes the chain.

Each component stays responsible for its own implementation, contracts and verification.

## Scope

Wayfinder does not aim to become:

- A centralised implementation repository.
- A runtime coordination or orchestration service.
- A replacement for component-owned documentation.
- A duplicate issue tracker or operational state store.
- An exhaustive catalogue of historical implementation constraints.

It exists to provide direction, not to centralise control.

## Repository status

Wayfinder is moving from architectural preparation to composing the ecosystem: Charter becomes stable and usable on its own first, and integration follows as a near-term objective. See [Status](docs/README.md#status) for what is accepted and what is still a draft.

## Navigating Wayfinder

| To find | Go to |
|---|---|
| The knowledge base and how to read it | [docs/README.md](docs/README.md) |
| Where we are heading and how: strategic direction and roadmap | [docs/plans/strategic-direction.md](docs/plans/strategic-direction.md), [docs/plans/roadmap.md](docs/plans/roadmap.md) |
| How we design: the design handbook | [docs/handbook/](docs/handbook/) |
| Vision, principles and terminology | [docs/context/](docs/context/) |
| What we have designed: the seven logical responsibilities | [docs/architecture/logical-architecture.md](docs/architecture/logical-architecture.md) |
| What we have designed: quality attributes, invariants and acceptance scenarios | [docs/architecture/](docs/architecture/) |
| What we have observed: research evidence, kept apart from guidance | [docs/research/](https://github.com/spec-kitty/wayfinder/tree/main/docs/research/) |
| Decisions needed next | [docs/plans/open-decisions.md](docs/plans/open-decisions.md) |
| Decision records, accepted and proposed | [docs/adr/](docs/adr/) |
| How approval works (accepted) | [docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md](docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md) |
| How to raise an issue or propose a change | [CONTRIBUTING.md](CONTRIBUTING.md) |

---

*A compass, not a railway track.*
