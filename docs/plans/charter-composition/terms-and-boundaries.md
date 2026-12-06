---
title: Terms and semantic boundaries for Charter composition
description: Candidate terms and the seven semantic distinctions from offering discovery to contextual guidance resolution, with the proposal's illustrations adapted.
doc_status: draft
updated: 2026-12-03T00:00:00Z
type: Plan
kind: Reference
tags: [charter, composition, terminology, candidate]
related:
  - plans/charter-composition
  - context/charter-composition-proposal
  - context/glossary
  - handbook/distinctions
---

# Terms and semantic boundaries for Charter composition

*Plan.* Design-session material: [index](./README.md).

## Who owns these terms

The Architect has directed that Charter-owned terminology be aligned with
Charter's glossary, and that "Wayfinder may reference and contextualise these
concepts but should not establish competing definitions"
([direction](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
section 6). So the terms below fall into two groups:

- **Charter's terms**, used here in Charter's sense (`spec-kitty-charter@5999af1`,
  `docs/glossary/`): Charter offering, Pack, Pack level, Activation preset, Activation,
  Active charter, Requirement, Integrity level, Glossary context, Term,
  Paradigm, Value, Value impact, Creed, Tension, Soft recommendation (`suggests`),
  Activation context,
  Operator.
- **Candidate terms**, offered here for the session. If they are adopted, the
  ones that describe how Charter works would be Charter's to define. Wayfinder
  would keep only the architectural distinction and its rationale.

## The seven distinctions

The brief asks for these as **semantic distinctions, not necessarily mandatory
workflow stages, separate services or bounded contexts**. Several can happen in
one sitting, and some can be skipped. What matters is that one is never
mistaken for another.

| Distinction | Candidate meaning | Candidate authority | Mistaken for |
|---|---|---|---|
| **Offering discovery** | Learning what guidance exists, what intentions it supports, when it fits, what it assumes and what it costs | Nobody decides anything | Selection: browsing is not choosing |
| **Preference elicitation** | Capturing what a human wants, values and intends, and what they leave open | The human, for their own answers | Inference: an answer the system guessed is not an answer the human gave |
| **Recommendation** | A proposal of guidance that would serve the elicited preferences within the constraints, with rationale, alternatives, conflicts and open choices | Nobody yet; it is advice | A default: a recommendation that is silently applied becomes a decision |
| **Candidate Charter composition** | Assembling a complete, checkable Charter that could be adopted, without putting it in force | Nobody yet; it is a candidate | Activation: in the trial, composing *was* activating |
| **Human adoption** | The explicit, recorded act by which an authorised human accepts a specific candidate as the governance they intend | The human with authority over the project's Charter | Activation, or a merge, or "no objection" |
| **Operational activation** | Putting an adopted Charter in force, so that guidance resolution reads it | The operation that carries out an adoption | Adoption: activation without adoption is governance nobody chose |
| **Contextual guidance resolution** | At work time, determining what guidance applies to this action in this context | Charter determines what applies (INV-02); judgement stays with the participant | Compliance: establishing that governance applies does not establish that work complies ([distinctions](../../handbook/distinctions.md)) |

### Where today's model draws the lines

Against Charter `5999af1` (see the [reconciliation](./reconciliation.md)):

- Discovery and contextual resolution exist in part.
- Elicitation lives outside the service, in Core's interview prose.
- Recommendation exists only at artifact level, as suggestions with a
  condition and a reason.
- **Candidate composition, adoption and activation are one write.** There is no
  candidate state, and activation "records what was chosen, never who chose it"
  (Operation Rosetta R9).

## Candidate terms

| Candidate term | Candidate meaning | Builds on |
|---|---|---|
| **Self-description** (of a pack or a way of working) | Authored, structured statements of purpose, supported values, applicability, assumptions, technical considerations, trade-offs and composition | Pack README purpose; paradigm principles; value impacts |
| **Way of working** | A coherent approach a human can recognise and choose, such as "evidence-led architectural stewardship", realised by one or more paradigms and the guidance they gather | Paradigm |
| **Interview definition** | The set of questions relevant to a project, assembled from the offering, the project context and the organisational constraints, with their conditions, permitted answers and defaults | Decision moment; Core's charter interview |
| **Interview fragment** | Questions a pack contributes in its area, with stable semantic ids | Glossary term ids |
| **Answer record** | One answer with its kind, its source, when it was given, and the definition and version it answers | ADR-0014 D-4 weight provenance |
| **Answer kind** | One of the six kinds the brief distinguishes; see [kinds of answer](./discovery-and-elicitation.md#kinds-of-answer) | ADR-0014 D-4 (`operator`, `model-suggested-operator-confirmed`, `default`) |
| **Unanswered state** | An explicit state of a question that has no human answer: not asked, open, deferred, declined, "not decided yet", or asked for clarification | The Airlock implication "Asking for clarification, deferring and refusing are never read as assent" ([assurance](../../architecture/assurance.md)) |
| **Candidate Charter** | A complete composition that could be adopted, with its rationale, alternatives, conflicts and open choices, inspectable and not in force | Activation document; "admin proposes", which has no operation yet |
| **Adoption decision** | The recorded human act that accepts one specific candidate, bound to its content | ADR-0001's recorded act in Wayfinder; ADR-0033's "the project's update is the acknowledgement" |

## Kinds of statement

The proposal distinguishes five kinds of statement that must not be
collapsed. Mapped onto the existing model:

| Kind | Example from the proposal | Existing carrier | Can an interview change it? |
|---|---|---|---|
| Constraint | "Customer information must remain confidential." | Requirement (`must_have` preset), integrity level `locked`, guard | No. It is shown, and the interview works within it |
| Obligation | "Accepted architectural decisions must be recorded." | Directive. Rosetta found an "obligation marker" that did not reach the default path | Only where no requirement imposes it |
| Preference | "Prefer concise documentation." | None. Presets carry no settings | Yes. This is what elicitation is for |
| Value | "Intellectual honesty." | Value (charter), creed; representation open | Yes, as the human's own priorities, never decided for them |
| Contextual fact | "This repository contains architectural knowledge." | Activation context (in part); detected facts are absent | Detected facts are confirmed or corrected by the human |

## The illustrations, adapted

The supplied illustrations are kept unchanged in the
[source record](../../context/charter-composition-proposal.md). The adaptations
below keep their meaning and add only what this material needed to make
explicit.

### Composition and adoption flow

The original:

![Composition and adoption flow, as supplied](../../context/assets/charter-composition/composition.png)

Adapted: organisational constraints are shown as a separate input, and the only
way to operational activation runs through the human adoption decision.
Unanswered questions stay visible in the candidate.

```mermaid
flowchart TD
    O["Charter offering<br/>packs, values, applicability, trade-offs"]
    P["Project context<br/>purpose, technology; detected facts to confirm"]
    R["Organisational constraints<br/>requirements, integrity levels"]
    I["Interview definition<br/>relevant questions, permitted answers"]
    H["Human responses<br/>preferences, priorities, uncertainty;<br/>unanswered stays unanswered"]
    C["Candidate Charter<br/>recommendations, rationale,<br/>alternatives, conflicts, open choices<br/>(inspectable, not in force)"]
    A["Human adoption decision<br/>explicit authority, bound to this candidate"]
    X["Operational activation<br/>separate operation"]

    O --> I
    P --> I
    R --> I
    I --> H
    H --> C
    R --> C
    C --> A
    A --> X

    classDef offering fill:#ede3f7,stroke:#5a5a7a,color:#1a2333
    classDef context fill:#e2ecf7,stroke:#5a5a7a,color:#1a2333
    classDef human fill:#e0f0ea,stroke:#5a5a7a,color:#1a2333
    classDef candidate fill:#f7ebdc,stroke:#5a5a7a,color:#1a2333
    class O,I offering
    class P,R,X context
    class H,A human
    class C candidate
```

The arrows show dependencies of meaning, not a mandatory sequence. A person can
read the offering without starting an interview, revise answers after seeing
a candidate, or adopt nothing.

### Complementary capabilities

The original:

![Complementary Charter capabilities, as supplied](../../context/assets/charter-composition/capabilities.png)

Adapted: the seven distinctions placed in the three logical capabilities. These
are logical capabilities, not services or bounded contexts, as the proposal
says.

```mermaid
flowchart TB
    subgraph D["Offering discovery: available guidance, supported intentions, applicability"]
        d1["Offering discovery"]
    end
    subgraph C["Composition and recommendation: preferences, suitable guidance, relationships, candidates"]
        c1["Preference elicitation"]
        c2["Recommendation"]
        c3["Candidate Charter composition"]
    end
    subgraph A["Adoption and contextual resolution: legitimate governance and applicable guidance during work"]
        a1["Human adoption"]
        a2["Operational activation"]
        a3["Contextual guidance resolution"]
    end

    classDef disc fill:#ede3f7,stroke:#5a5a7a,color:#1a2333
    classDef comp fill:#e2ecf7,stroke:#5a5a7a,color:#1a2333
    classDef adopt fill:#e0f0ea,stroke:#5a5a7a,color:#1a2333
    class d1 disc
    class c1,c2,c3 comp
    class a1,a2,a3 adopt
```

Where preference elicitation sits is itself a question. Here it is grouped
with composition, as in the proposal. It could equally stand alone, so that
the same answers serve more than one composition
([CQ-6](./questions-and-approaches.md#questions)).

### Illustrative questionnaire

The original is kept as supplied in the
[source record](../../context/charter-composition-proposal.md#3-illustrative-questionnaire).
A textual rendering of the same semantics, with explicit answer states, is in
[discovery and elicitation](./discovery-and-elicitation.md#one-interview-three-presentations).
