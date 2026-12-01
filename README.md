![Wayfinder — A compass for architectural evolution](assets/wayfinder-banner.png)

# Spec Kitty — Wayfinder

**A compass for architectural evolution.**

Wayfinder is the architectural knowledge repository of the Spec Kitty ecosystem. It establishes and maintains a coherent understanding of the system, its intended evolution, and the guarantees that its constituent components collectively uphold.

Its purpose is to guide architectural decisions without unnecessarily constraining implementation.

> Coordinate through contracts. Collaborate through events. Specialise through configuration.

## Vision

Spec Kitty is a domain-agnostic system for effective work coordination and execution, enabling humans and artificial intelligence to collaborate towards shared objectives under explicit governance.

Its architecture should accommodate different domains, organisational structures, execution environments, and ways of working without requiring fundamental changes to its coordination mechanics.

Wayfinder supports the independent evolution of the ecosystem's components while preserving the integrity and coherence of the system as a whole.

## Purpose and responsibilities

Wayfinder maintains ecosystem-level architectural knowledge, including:

- **Architectural vision:** the system's purpose, guiding principles, and design direction.
- **System boundaries:** logical responsibilities, bounded contexts, and their relationships.
- **Approved current architecture:** the architectural baseline against which the system is understood and evaluated.
- **Intended architecture:** the desired future structure and its planned evolution.
- **Quality attributes:** the properties that determine architectural fitness.
- **Architectural invariants and acceptance criteria:** the guarantees that must survive implementation changes.
- **Responsibility allocation:** the architectural expectations assigned to individual components.

Architectural knowledge is maintained using Doc Kitty conventions.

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

Wayfinder develops the intended architecture of the Spec Kitty ecosystem through progressive elaboration of its semantics, responsibilities, contracts, and guarantees.

Architectural development begins with understanding the problem and establishing the meaning of coordination. Responsibility allocation and implementation decisions follow from that understanding, rather than defining it.

The following model illustrates the primary direction of architectural elaboration:

```mermaid
flowchart TD
    DOM["Domain decomposition<br/>Concerns and ubiquitous language"]
    DEF["Mission definition<br/>Configurable lifecycles and contracts"]
    SEM["Coordination semantics<br/>Transitions, guards, actions and evidence"]
    EXE["Execution and outcomes<br/>Delegation, events and recovery"]
    CTX["Context boundaries<br/>Models, authority and collaboration"]
    LOG["Responsibility allocation<br/>Logical architecture and contracts"]
    ASS["Architectural assurance<br/>Invariants and observable acceptance"]
    DOM --> DEF
    DOM --> CTX
    DEF --> SEM
    SEM --> EXE
    SEM --> CTX
    EXE --> CTX
    CTX --> LOG
    LOG --> ASS
    ASS -. Refine .-> DOM
    ASS -. Refine .-> SEM
```

This is a model of design dependencies and priorities, not a mandatory phase-gated development process.

Assurance informs earlier design; it is not postponed until the end.

Architectural development is iterative. Discoveries concerning execution, responsibility allocation, or assurance may inform and refine earlier design considerations. Quality attributes, architectural principles, and established invariants inform the entire process.

Wayfinder favours progressive elaboration over premature completeness. Draft architectural knowledge is expected to evolve as understanding develops.

Incompleteness is permissible. False claims of completeness are not.

The purpose of Wayfinder is to provide sufficient architectural direction for coherent, independent evolution without unnecessarily constraining how that evolution takes place.

## Architectural knowledge and evolution

Wayfinder distinguishes between:

| | Meaning |
|---|---|
| Architectural scope | What Wayfinder describes: the intended architecture, its quality attributes, invariants, guarantees and design direction. |
| Architectural authority | Whether a description binds: candidate intent (proposed) or ratified intent (approved). |
| Architectural view | How the intended architecture is represented: domain decomposition, bounded contexts, logical architecture and others. |

Historical observations and implementation evidence may be referenced as sources and rationale; they belong in investigation records or the relevant component repositories. Differences between sources are made explicit rather than silently reconciled. This model is set by the accepted [ADR-0003](docs/adr/0003-wayfinder-scope-authority-and-views.md), which supersedes the perspectives first listed here; see also [How to read a page](docs/README.md#how-to-read-a-page).

Historical decisions and investigation findings remain valuable reference material. They do not acquire architectural authority merely through inclusion in the repository.

## Architectural assurance

Wayfinder connects architectural intent to verifiable expectations.

```mermaid
flowchart LR
    V[Vision and objectives] --> Q[Quality attributes]
    Q --> I[Architectural invariants]
    I --> A[Acceptance criteria]
    A --> C[Component responsibilities]
    C --> E[Verification evidence]
    E -. informs .-> V
```

Architectural expectations may be distributed to component repositories with source and revision provenance.

The components remain responsible for their own implementation, contracts, and appropriate verification mechanisms.

## Scope

Wayfinder does not aim to become:

- A centralised implementation repository.
- A runtime coordination or orchestration service.
- A replacement for component-owned documentation.
- A duplicate issue tracker or operational state store.
- An exhaustive catalogue of historical implementation constraints.

It exists to provide direction, not to centralise control.

## Repository status

Wayfinder is in architectural inception.

The initial architectural baseline, knowledge lifecycle, quality attributes, invariants, and acceptance criteria will be established through explicit architectural review and approval.

## Navigating Wayfinder

Everything below is a proposal awaiting approval by the Architect, except ADR-0001 and ADR-0003, both accepted on 2026-11-29. The design handbook, the source records, the research evidence and the operations pages are not architectural knowledge and approve nothing.

| To find | Go to |
|---|---|
| The knowledge base and how to read it | [docs/README.md](docs/README.md) |
| How we design: the design handbook | [docs/handbook/](docs/handbook/) |
| Vision, principles and terminology | [docs/context/](docs/context/) |
| What we have designed (candidate): the seven logical responsibilities | [docs/architecture/logical-architecture.md](docs/architecture/logical-architecture.md) |
| What we have designed (candidate): quality attributes, invariants and acceptance scenarios | [docs/architecture/](docs/architecture/) |
| What we have observed: research evidence, kept apart from guidance | [docs/research/](docs/research/) |
| Decisions needed next | [docs/plans/open-decisions.md](docs/plans/open-decisions.md) |
| What we have decided: accepted decision records | [docs/adr/](docs/adr/) |
| How approval works (accepted) | [docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md](docs/adr/0001-architectural-authority-and-knowledge-lifecycle.md) |
| How to raise an issue or propose a change | [CONTRIBUTING.md](CONTRIBUTING.md) |

---

*A compass, not a railway track.*
