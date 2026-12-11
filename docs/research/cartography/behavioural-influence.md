---
title: Guides, signposts, signals and guards
description: Four ways in which the conduct of work is influenced, as the Architect distinguished them on 2026-12-07, with where each shows up in the domains and what stays open.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Context
kind: Explanation
tags: [research, historical-record, domain-architecture, behavioural-influence, guards, signals]
audience:
  - profile: architect
    guidance_text: The four definitions are yours. The placement across domains and the relation to the earlier meaning of Guard are readings to check.
  - profile: software-engineer
    guidance_text: A guard is a meaning, not a mechanism. A hook, a build check and a human review can all realise one.
  - profile: innocent-bystander
    guidance_text: Advice, a pointer, a reading on a dial and a locked gate are four different things. This page says why that matters.
related:
  - research
  - architecture/domain
  - architecture/domain/charter-domain
  - architecture/domain/collaboration-catalogue
  - architecture/domain/capabilities-and-realisations
  - context/glossary
  - ref: context/architect-direction-2026-12-07-cartography-clarification
    note: The clarification that sets out the four distinctions.
---

# Guides, signposts, signals and guards

> [!NOTE]
> **Historical record.** This page was part of the architectural reference
> until 11 December 2026 and is kept as written. It is not current
> architecture. The current reference is the [domain
> architecture](../../architecture/domain/README.md); what replaced this page:
> [contextual governance, kinds of
> influence](../../architecture/domain/contextual-governance.md#kinds-of-influence).
> Only this note, the frontmatter and link targets have changed, and the pages
> it links to have been rewritten since.

Four different ways in which the conduct of work is influenced: by advice, by
a pointer, by an indication that something is so, and by a mechanism that
enforces a consequence.

*View: domain decomposition.*

Standing: the four definitions and the statements quoted about them are
**Confirmed** as "semantic distinctions" to preserve
([clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md#behavioural-influence),
7 December 2026). Everything else on this page is a reading, **proposed
here**. How to read the marks is on the [hub](../../architecture/domain/README.md).

## The four

Meanings are in the [glossary](../../context/glossary.md#behavioural-influence).
The table adds what each leaves to the participant, which is a reading.

| | The Architect's definition | What it leaves to the participant |
|---|---|---|
| **Guide** | "Knowledge or advice assisting a participant in determining how to conduct work." | Everything. The participant decides how to conduct the work. |
| **Signpost** | "A contextual reference directing a participant towards potentially relevant knowledge, resources or courses of action." | Whether to follow it. A signpost says where something is, not that one must go there. |
| **Signal** | "An indication that something has occurred or that a condition has been observed or measured." | What to do about it. "Signals do not inherently prescribe responses." |
| **Guard** | "A governing mechanism that evaluates signals against established conditions and enforces a prescribed consequence." | How to meet the consequence, where the guard allows: "A guard requiring a particular consequence need not prescribe the manner of its fulfilment." |

Three further statements fix the reach of a guard:

- "Guards may prevent actions, require actions, or condition their
  permissibility."
- "They are not restricted to Mission lifecycle transitions."
- Guards "may be realised through hooks, builds, checks, branch protection,
  log analysis engines or human review."

And of signals: they "may originate from internal system events, external
measurements or human observations."

## An everyday case

A packing line, with no software in it.

| | On the packing line |
|---|---|
| Guide | The lockout procedure in the binder, and the trainer's advice on how to clear a jam safely. |
| Signpost | A notice on the machine: "Jam? See procedure 7, or call the shift supervisor." |
| Signal | The door sensor shows "open". An operator says the conveyor sounds wrong. |
| Guard | The interlock that stops the machine while the door is open. The rule that a supervisor must sign before the line restarts, which a person enforces. |

The interlock *prevents* an action. The sign-off rule *conditions* one. A rule
that a machine is inspected after any jam, with the line held until someone
records the inspection, *requires* one, and does not say how the inspection
is done. A rule that nothing enforces would be a guide, whatever it is
called.

## Five responsibilities, kept apart

"Distinguish measurement, signalling, governance, enforcement and execution.
Do not infer that these responsibilities require separate components."

The clarification names the five and does not define them. The second column
is a reading, **proposed here**, to make the difference discussable.

| Responsibility | A reading | On the packing line |
|---|---|---|
| Measurement | Finding out that something is so. | The sensor detects that the door is open. |
| Signalling | Making it known. | The lamp lights; the operator tells the supervisor. |
| Governance | Establishing the condition and the consequence. | The safety committee decides that an open door means a stopped machine. |
| Enforcement | Making the consequence happen. | The interlock cuts the power. |
| Execution | Doing the work the consequence calls for. | The operator clears the jam and closes the door. |

One thing can carry several of these: the interlock measures, signals and
enforces. One of them can be carried by several things: enforcement by an
interlock in one place and by a supervisor in another.

## Where each shows up in the domains

This placement is a reading, **proposed here**. It allocates nothing, and the
[questions](./questions.md#da-17-the-two-meanings-of-guard) record what it
assumes.

| | Closest domain concern | Why, and what is uncertain |
|---|---|---|
| Guide | [Charter domain](../../architecture/domain/charter-domain.md): "Rules, guidelines, practices, procedures and paradigms". | Knowledge about the subject matter, as distinct from how to work, is [work context](../../architecture/domain/work-context.md). The line between the two is already noted there. |
| Signpost | Not placed. | A signpost needs to know the participant's context. That suggests the Charter domain's "contextual resolution", or work context, or [operational awareness](../../architecture/domain/operational-awareness.md). No source says ([DA-18](./questions.md#da-18-where-signposts-and-signals-belong)). |
| Signal | Any domain can originate one. | A signal is close to what the [catalogue](../../architecture/domain/collaboration-catalogue.md) calls "a fact about something that has occurred", and to an Observation. Whether signal, fact, observation and evidence are one notion seen from different sides is open (DA-18). |
| Guard: governance | For a guard that Charter content defines, such as one on a lifecycle transition, the [Charter domain](../../architecture/domain/charter-domain.md). Who may establish a guard is for the [organisational domain](../../architecture/domain/organisational-domain.md). | For a guard an organisation sets up outside any Charter content, such as branch protection configured by hand, not placed. Placing every guard in Charter would widen Charter (DA-17). |
| Guard: enforcement | Not placed. | For a guard on a lifecycle transition, [operational coordination](../../architecture/domain/operational-coordination.md) evaluates evidence and permits or refuses. For a guard elsewhere, such as branch protection, something else enforces. The clarification says not to infer a separate component (DA-17). |

## How this relates to what Wayfinder already said about guards

Until 7 December 2026 Wayfinder's own
[glossary](../../context/glossary.md#coordination) carried a narrower entry:
"A condition a transition requires, defined by Charter and evaluated against
evidence." The founding sources name guards without defining them, so that
wording was Wayfinder's. The clarification is wider in three ways.

| | Earlier | 7 December 2026 |
|---|---|---|
| What a guard is | A condition | "A governing mechanism" that evaluates and enforces |
| Where it applies | A transition | "not restricted to Mission lifecycle transitions" |
| What it evaluates | Evidence | Signals |

**Reading:** the earlier entry describes one case of the later one, a guard
on a lifecycle transition, and nothing said about that case is withdrawn.
The glossary gives the Architect's definition as the meaning of Guard and
keeps the earlier wording as a separate entry for the transition case. Three
things are left for the Architect
([DA-17](./questions.md#da-17-the-two-meanings-of-guard)):

- whether the reading above is right;
- whether "defined by Charter" holds for every guard, including one that an
  organisation realises entirely outside any Charter content;
- whether a signal evaluated by a guard is what the existing pages call
  evidence. If so, the candidate invariant
  [INV-09](../../architecture/invariants.md#inv-09-outcomes-are-evidence-not-authority),
  that outcomes are evidence and not authority, would apply to signals too.

No invariant is changed, and none is proposed.

## What this lens is for

Used as a lens on any exchange or practice, it asks one question: does this
inform, point, indicate or enforce? It is one of the four
[complementary perspectives](./perspectives.md), which says what it may
reveal.

## Open questions

- The two meanings of Guard, and whether Charter defines every guard
  ([DA-17](./questions.md#da-17-the-two-meanings-of-guard)).
- Where signposts and signals belong, and how signal relates to fact,
  observation and evidence
  ([DA-18](./questions.md#da-18-where-signposts-and-signals-belong)).

## Traceability

- [Clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md) of 7 December 2026, sections "Ecosystem coherence over implementation completeness" and "Behavioural influence".
- [Distinctions to preserve](../../handbook/distinctions.md): guidance and judgement; governance applicability and compliance.
- [Coordination semantics](../founding-solution-architecture/coordination-semantics.md#event-mediated-execution): the earlier account of guards on transitions.
- [Principles](../../context/principles.md#deliberate-friction): deliberate friction, a related idea about where people exercise judgement.
