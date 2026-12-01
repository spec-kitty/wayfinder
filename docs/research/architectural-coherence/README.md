---
okf_version: "0.2"
title: Architectural coherence under distributed execution
description: A problem statement and working hypothesis - locally rational engineering decisions may add up to architectural compromise - with the research that tests it.
doc_status: draft
updated: 2026-12-01T00:00:00Z
type: Context
kind: Hub
tags: [research, architectural-coherence, working-hypothesis]
related:
  - research
  - ref: context/architect-direction-2026-12-01-coherence
    note: Sections 4 to 7 hold the problem statement, hypothesis, diagrams and research assignment, verbatim.
  - plans/strategic-direction
  - handbook
---

# Architectural coherence under distributed execution

This page states a working hypothesis and gathers the research that tests
it. The hypothesis: engineering decisions that each make sense locally may
add up to architectural compromise when contributors lack architectural
context. The Architect stated it on 2026-12-01
([direction](../../context/architect-direction-2026-12-01-coherence.md),
sections 4 to 7) as "a candidate explanatory model, not an established
causal finding".

> [!WARNING]
> **Evidence, not guidance.** Nothing on this page is a rule for
> contributors. The research has stated [limits](#limits).

## Five things kept apart

| | Where | Standing |
|---|---|---|
| The Architect's confirmed purpose and strategic direction for Wayfinder | [Strategic direction](../../plans/strategic-direction.md) | Direction |
| The behavioural observations and the working hypothesis | This page | A hypothesis under test |
| Candidate interventions | This page, [below](#candidate-interventions) | Candidates; "Neither intervention should be presumed effective without evidence." |
| Research findings | The [records](#the-research) of the research squad | Evidence, with stated limits |
| Ratified architectural decisions | [Decision records](../../adr/README.md) | None follows from this research so far |

## The problem

A recurring pattern has been noticed in the development of Spec Kitty. The
Architect's original hypothesis is that agents achieve local objectives
without sufficiently accounting for the architectural consequences of their
decisions. Earlier investigations and recent agent behaviour give reasons to
look into it. "They do not yet establish a common underlying cause."

## The working hypothesis

"Locally rational engineering decisions may produce collectively undesirable
architectural outcomes when contributors lack sufficient architectural
context, responsibility boundaries, or strategic orientation."

"The resulting architectural compromises introduce additional coordination
complexity and corrective work."

"That corrective work is frequently delegated through increasingly narrow
assignments, potentially reinforcing the original problem."

```mermaid
flowchart TD
    A[Narrowly scoped objective] --> B[Local optimisation]
    B --> C[Architectural compromise]
    C --> D[Increased coordination complexity]
    D --> E[Additional corrective work]
    E --> F[Further narrowly scoped assignments]
    F --> A
```

*Hypothesised architectural debt feedback loop.* "This is a candidate
explanatory model, not an established causal finding. Individual occurrences
of architectural compromise do not demonstrate the entire feedback loop."

This is the one representation used here. A coarser drawing joins corrective
work straight back to the narrow objective; it is the same loop at a lower
level of detail. The step it leaves out, where someone scopes the next
assignment, is kept because the research treats that link separately.

## Candidate behavioural tendencies

To be investigated "without assuming that they share a single cause".

| Tendency | Description |
|---|---|
| Local optimisation | Achieving the assigned objective at the expense of wider architectural coherence. |
| Proceduralisation | Converting uncertainty, advice, exploration, or design dependencies into mandatory procedures, gates, or sign-offs. |
| Implementation anchoring | Treating existing implementation choices as inherent product or domain constraints. |
| Authority substitution | Making decisions outside the contributor's mandate because doing so facilitates local task completion. |
| Corrective accumulation | Adding mechanisms to compensate for existing complexity rather than reconsidering, simplifying, or removing its source. |

## Candidate interventions

"Wayfinder itself may form part of the solution." Accessible, coherent
architectural knowledge and strategic direction may help contributors keep
architectural responsibilities intact while pursuing local objectives. Charter
may complement it by making applicable guidance, constraints, terminology,
roles, paradigms, creeds and values available in the context of actual work.
"Neither intervention should be presumed effective without evidence."

```mermaid
flowchart TD
    H[Human architectural judgement]
    W[Wayfinder: destination and direction]
    C[Charter: applicable governance and guidance]
    T[Local objective and mandate]
    J[Contextual engineering judgement]
    X[Execution and engineering decisions]
    O[Operational and architectural outcomes]
    R[Evidence and reflection]

    H --> W
    H --> C
    H --> T
    W --> J
    C --> J
    T --> J
    J --> X
    X --> O
    O --> R
    R -. Inform .-> H
```

*Candidate architectural orientation and learning model.* "This is a
conceptual model of complementary responsibilities, not a proposed runtime
integration or deployment topology." It is not an accepted allocation of
responsibilities to components. "The objective is to enable better distributed
judgement, not to centralise every decision."

## A candidate practice: the semantic firewall

Proposed for investigation as an engineering practice: distinguish decisions
that need product or architectural authority from decisions that belong to
engineering responsibility. When a product decision is escalated, explain the
operational scenario, the intended behaviour, the relevant guarantees, the
competing responsibilities and the consequences of the alternatives, so that
the person deciding does not have to reconstruct incidental implementation
machinery. Equally, do not force legitimate infrastructure decisions into
artificial domain terminology. A question under investigation: whether the
inability to express a product dilemma independently of its implementation is
itself useful evidence of architectural entanglement.

## The research

A focused research squad correlates and organises existing evidence,
challenges the hypothesis and identifies useful implications. It uses evidence
already collected. It is not a prerequisite for Charter development or for
Wayfinder design work, which continue in parallel.

| Stream | Asks |
|---|---|
| A. Historical correlation | Do earlier investigations show sequences in which a local correction led to further corrective work? Which links are demonstrated, and which inferred? |
| B. Recent agent behaviour | In recent assignments, what was asked, what context and mandate the contributor had, what was decided, and what followed? Was a relevant constraint absent, ambiguous, inaccessible, contradictory, misunderstood or disregarded? |
| C. Counterexamples and alternatives | Where did contributors preserve boundaries, challenge an assignment, simplify, or escalate well? Which other explanations fit the same incidents? |
| D. Orientation and governance | Could accessible knowledge, explicit direction, clear boundaries and better mandates help, and what would they cost? Could more governance add overhead or competing authorities of its own? |

The squad is not authorised to redesign Charter or Core, expand Legacy
remediation, establish new mandatory engineering processes, ratify
architectural decisions, treat candidate explanations as established causes,
or create a speculative remediation backlog.

**Records.**

| Record | Holds |
|---|---|
| [Synthesis](./00-synthesis.md) | Which tendencies have supporting evidence; which links of the loop are demonstrated, plausible or unsupported; alternatives and counterexamples; possible implications; candidate observations |
| [A. Historical correlation](./a-historical-correlation.md) | Eight sequences of corrective decisions from earlier investigations |
| [B. Recent agent behaviour](./b-recent-agent-behaviour.md) | Twelve recent incidents, each classified by what happened to the relevant constraint |
| [C. Counterexamples and alternatives](./c-counterexamples-and-alternatives.md) | Counterexamples, alternative explanations, discriminating observations |
| [D. Orientation and governance](./d-orientation-and-governance.md) | What orientation and governance might offer and cost; the semantic firewall |
| [E. Delegation, challenge and experience](./e-delegation-and-experience.md) | Added after the synthesis. Narrow delegation as amplifier or consequence; context, authority and opportunity to challenge an assignment; how experience returns; a reference compendium without Charter; the loop drawn with six nodes or five |
| [F. Responsibility and understanding](./f-responsibility-and-understanding.md) | Added after the synthesis. Scope of responsibility against scope of understanding; the hand-over hypothesis with a conceptual diagram; constraints that were available and not followed; a positive counterexample |

### What the research found, in brief

The synthesis is the record; this is only a signpost to it.
Streams E and F were added after the synthesis. They change neither verdict
on the loop; E qualifies three other findings.

- **The loop as a whole is not demonstrated.** No stream traced a full
  circuit. Corrections followed by further corrections are well recorded;
  that the earlier complexity caused the later work is demonstrated in one
  link and inferred elsewhere. Nothing shows assignments narrowing over time.
- **Corrective accumulation has the strongest evidence.** The other
  tendencies have one or two demonstrated instances, or inferred ones only.
- **In several recent cases the written constraint was present and the first
  draft still departed from it.** That bears against absent context as the
  mechanism in those cases. It does not settle the hypothesis.
- **Independent review caught most recent departures before they landed.**
  Some narrow corrective work was a recorded human choice.
- **Neither candidate intervention has evidence of effect.**

### What the earlier reconnaissance did and did not show

Figures as reported by the first reconnaissance of the core repository; they
are revision-specific and were not reproduced for this research. It reported
414 findings; of 162 sampled, 141 were reproduced exactly. Of its registered
hypotheses it supported one (knowledge fragmentation), qualified one
(structural boundary compliance), left four inconclusive (among them "local
fixes eroded orthogonality"), and contradicted two. Historical evidence "can
supply examples and counterexamples concerning authority, state, weak test
oracles, recovery, coordination overhead and cross-repository ownership. It
does not settle" the open design questions, and "the behavioural feedback loop
remains a hypothesis" (the collection prepared by the Architect's advisers
and handed over on 2026-12-01).

### Limits

Historical records rarely show the assignment or the context a contributor
had. Recent behaviour comes largely from the transcript of one coordinating
session, and that session commissioned this research. Other sessions were
sampled thinly. One evidence source named in the direction ("Operation Dung
Heap") was not found. No rate can be computed, because there is no
denominator. One checker verified the synthesis against the stream reports and
three primary sources; the stream reports were not re-verified line by line.

## The guiding principle

"A contributor must understand not only what they are trying to accomplish,
but also what must remain true whilst accomplishing it."

"Wayfinder provides architectural orientation. Charter provides applicable
governance. Engineering judgement remains essential."

"Do not respond to a suspected failure mode involving excessive procedural
complexity by introducing excessive procedural complexity."
