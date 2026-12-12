---
title: "Wayfarer, page 2: design alternatives"
description: "Ten design questions for the evolution of Charter and Open Packs, each with alternatives and trade-offs, and three routes that combine them. Advice, not a decision."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, wayfarer, charter, open-packs, design-alternatives]
related:
  - research/wayfarer-charter-open-packs
  - plans/open-decisions
  - plans/charter-composition
  - architecture/domain/contextual-governance
---

# Wayfarer, page 2: design alternatives

> [!NOTE]
> **Design preparation, kept as research.** Every alternative here is a
> proposal by one agent session. None is preferred by the reference, none
> is authorised, and each component keeps authority over its own technical
> contract and internal design
> ([ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)).
> Nothing here was built or tried. Identifiers such as C-4 and P-3 point
> to the observations on [page 1](./1-baseline-and-implications.md).

Each question states what the reference asks, then the alternatives. "No
change" is listed where it is credible. Costs are estimates from reading,
not from measurement.

## The questions

### Q-1. How is "what applies" asked for work that follows no recipe?

The reference: a Mission Type is not a prerequisite (B-7); work is
governed whatever coordinates it (B-3); a realisation can be asked "what
applies without invoking work". As built the question names a Mission
Type and an action (C-4).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Keep the key; add a recipe for direct work.** Open Packs ships a small Mission Type whose one action stands for "work invoked directly". | No contract change. Usable at once. | A recipe becomes the address of every question, which is the thing B-7 says it is not. Authors must scope practices to a recipe that describes no real way of working. |
| b | **A read keyed by the work's stated circumstances.** The asker states facets it knows (kind of work, role, place, optionally recipe and action); the answer says through which facet each item applies. Recipe and action become one facet among others. | Meets B-3 and B-7. Additive: the present read stays as the case where recipe and action are the facets. `appliesThrough` already has the right shape. | Practices need structured applicability; today a directive's `scope` is prose and scope edges start only from an action or a Mission Type (P-6). Which facets exist is a vocabulary that someone must own. |
| c | **Charter answers for the context only; the asker narrows.** The activation-wide answer is the answer; choosing what suits the work in hand is operational selection (B-2), done by the performer. | Simplest. How a person works with a page. No new vocabulary. | Returns everything in force. Open Packs names this as the problem it exists to solve ("floods every LLM session's context"). Fails where a narrow, binding answer is needed. |

*Depends on:* Q-7 (authors must state applicability for b to help).
*Reversibility:* a and c need nothing undone later; b is a commitment to a
facet vocabulary.

### Q-2. Where does force come from, and how does it reach the answer?

The reference: an item carries its source and its force; force belongs to
whoever adopted the item (B-13). As built: an author's `enforcement` that
resolution does not use, and `required` meaning "may not be dropped"
(C-6, C-7); 50 of 63 directives declare `required` (P-3).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Pass the authored value through.** Each item of the answer carries the directive's `enforcement`. | Small and additive. The asker sees something. | Presents an author's default as the force in this context. With today's content nearly everything reads as binding. Only directives have the field. |
| b | **Two statements, kept apart.** The pack states the adherence a practice is *designed for*. Adoption states its *force here*, per item or per preset, with the layer and the basis that made it so. The answer carries the adopted force and its source, and the author's intent beside it. | What B-13 asks. Makes rule 6 (only whoever made it binding relaxes it) checkable. An honest answer to "what binds and what advises". | A change to the activation document and to presets. Needs the basis of an adoption to be recordable (Q-4). Every existing activation needs a reading of "nothing stated". |
| c | **Force is what adoption already says.** `required` (a preset's must-have or a lock) is the binding force; everything else advises. `enforcement` leaves the semantic role and becomes descriptive text. | No new concept. Uses what resolution already computes. | Fuses "cannot be deselected" with "binds the work"; a practice may be mandatory to *have in view* and advisory to *follow*. Locks are a pack author's, not an adopter's. |

*Depends on:* Q-7 for content. Alternative a before recalibration misleads
(page 1, section 5.2).

### Q-3. Which contexts does Charter combine?

The reference: governance is contextual; combination belongs within the
Charter problem space; layers "presume an order of layers, which the
direction does not" (B-3, B-4). As built: three ordered levels (C-9).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Keep the three levels; say what was considered.** The answer names the contexts it combined. Anything else (the terms of an Undertaking, a repository's rules, a contract) is combined by the asker. | Nothing new to build. Honest about its limit. Matches First Assembly's "retain". | Combination across the contexts that Charter does not hold is done ad hoc, by each asker, which B-4 places in the Charter problem space. |
| b | **Named contexts in place of fixed levels.** An activation lists the contexts it draws on, in the order that applies to it; a narrower activation (for an Undertaking, say) may build on a wider one. | Removes the fixed class. Lets "the Undertaking is itself a context" be tried. | Still an order. Activation per context is open in the reference. "One Active Charter per project" (C-13) is given up. More to explain to a first adopter. |
| c | **Charter combines what it is handed.** The asker may supply expectations from elsewhere, each with source and force. Charter returns one combined answer and says *not established* where binding items cannot both be met. | Realises B-4 and B-12 fully, including the third answer. Charter stays ignorant of where the extra items came from. | The largest step. The rules it would implement rest on one scenario, one of them never exercised. Trust in supplied force is a new question. |

*Reversibility:* a forecloses nothing. b and c are best decided after a
second scenario exists.

### Q-4. How are "selected" and "in force" told apart, and whose decision is recorded?

The reference: three things, and activation is an authorised decision
(B-2, X-30, X-44). As built: one write, no actor (C-10, C-11).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **A dry run is the candidate; a basis is recorded on the write.** Selection is a document a client holds and validates by dry run. Each write that puts something in force may carry who decided and how that authority is established, as the asker states it. | Small. Uses what exists. Keeps Charter out of modelling the organisation: it records a statement, as the reference says the record does. | The candidate lives with the client; two people cannot inspect the same candidate through Charter. The basis is asserted, not verified, which is the reference's present position on identity in general. |
| b | **A selected Charter as a resource of its own.** It can be read, discussed and compared; an activation refers to it. | B-2 as written. Shared inspection. A natural place for a tension explanation and a candidate rationale (X-37, X-39). | New resource, new lifecycle, new questions (can two activations share one?). The composition design ([approach A](../../plans/charter-composition/questions-and-approaches.md)) already weighs this. |
| c | **Leave it to the place of work.** A proposed change to a file, reviewed and merged, is the selection; applying it is the activation. | Zero work in Charter. Familiar where the place is a repository. | Only where the place of work reviews changes. Says nothing for a hosted or shared service. |

### Q-5. What makes an earlier answer knowable later?

The reference: a reference is kept, not the text; a fingerprint is not
enough unless what it names stays retrievable; no mechanism is to be
chosen prematurely (B-9, B-14). As built: a reference that cannot be
resolved after an update (C-12). **This question is for observation, not
decision**; the alternatives are stated so that an experiment knows what
to watch.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Charter retains.** Earlier pack versions and activation revisions stay readable by their reference. | One place to ask. | Storage and retention policy in the service; conflicts with "one version of each pack" (ADR-0081). |
| b | **The sources retain; the answer names them.** The answer lists each pack's source reference and digest and the activation revision. An earlier answer is re-derived from the sources. | Uses the witness that already exists (P-11; First Assembly "retain"). No history in the service. Gives the local copy a stated purpose: "recovery, comparison". | Needs the resolution to be repeatable outside the live service (the hypothesis on page 1, section 5.1). Someone must keep the activation document's history. Breaks if a source is rewritten. |
| c | **The asker keeps the answer.** The attempt keeps the text it was given. | Robust and trivially simple. Proportionate for light work. | Against the Candidate "the reference, not the text". Copies of governance multiply. |

### Q-6. Recipes and binding governance

Already on the
[worklist](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter)
with three alternatives and a recommendation ("one responsibility, a rule
per kind"). **Observation** that adds to it: in Open Packs the recipes
`software-dev`, `plan` and `research` sit in the `foundation` pack with 35
directives (P-7), so adopting foundation's rules brings its recipes and
their guards.

| | Addition | Gives | Costs |
|---|---|---|---|
| d | **Separate in content, not in the model.** Recipes move to packs of their own; the kind model and the contract stay as they are. | Much of the benefit of the worklist's "separate library" with no contract change. A Charter can adopt rules without recipes. Makes "a rule per kind" easier to see. | A reorganisation of `foundation` and of every preset that names it. Does not by itself give recipes a different update rule. |

### Q-7. How does content come to state its force and applicability honestly?

Follows from Q-1 and Q-2. As built: P-3 to P-6.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Recalibrate in place.** Each directive's `enforcement` is reviewed against what its author means; preferences become `advisory`; applicability is stated as scope edges. | No schema change. Open Packs can start now. | The three-value vocabulary stays ("one enforcement vocabulary is defined once" is an open exit criterion in Open Packs' roadmap). Review of 63 directives by people who know their intent. |
| b | **A carrier for the kind of statement.** A practice says whether it is a rule, a guideline or a preference, apart from how strongly it is adopted. | Matches the reference's "practice, rule, guideline, procedure, paradigm, recipe" and the composition design's kinds of statement. | A schema change in Charter's packs contract. A second classification beside kind. |
| c | **Packs advise; presets bind.** Shipped practices state design intent only. Presets ("strict", "default", "minimal") are where a set of practices is made binding, and an adopter's own preset is where an organisation does it. | Force sits with adoption, as B-13 asks. Makes the difference between presets meaningful. Uses `must_have`, which exists. | Depends on Q-2 b or c. Shipped presets become an authority of a kind: whose? The `default` preset would need to stop meaning "everything". |

### Q-8. How is generality beyond software shown?

The reference: domain-agnostic by vision; generality "is still a
requirement, not a result". As built: P-8, C-18.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **One real Charter outside software.** The undertaking pack of Charter's M4 slice and the manual composition experiment (an article) are composed as the first. Its strains are recorded. | Evidence in place of argument. Already planned; waits on content from the Architect (C-20). | One case. It tests the model more than the catalogue. |
| b | **Divide `foundation`.** What holds for any collaborative work is separated from what holds for software development. | A catalogue a non-software adopter can start from. Smaller default context for everyone. | Judgement calls on 279 files; churn for every consumer of `foundation`. Premature without a. |
| c | **Nothing until asked.** | No cost. | The software fixtures in the packs contract (C-18) harden as 1.0 approaches. |

### Q-9. What does a client that only wants the answer have to take?

The reference: establishing and delivering may be carried together; the
neutral answer exists without its native form (B-15); where one stops and
the other starts is to be shown by experiment. As built: C-14.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **As now: one contract.** | Nothing to do. One version to track. | A client that wants "what applies" adopts a 71-path contract with prompts, profiles and model routing in it. |
| b | **Contract sets by purpose.** A governance set (offering, activation, what applies, diagnostics) that stands alone, and an execution-assistance set (prompts, profile selection, model recommendation) that builds on it. | A small stable core for independent use and for a first integration. Draws no boundary between responsibilities, only between things a client may ignore. Charter already has additive contract sets. | A second thing to version. Decisions about which reads belong where. |
| c | **Move execution assistance out** to whatever delivers guidance to a performer. | A clean Charter. | Decides a boundary the Architect has left to experiment. Work with no demonstrated need. |

### Q-10. In what forms can Charter be used on its own?

The reference: usable by a person with no tooling; a hosted service is one
arrangement, not a prerequisite. As built: page 1, section 5.1.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **The service only**, made easy to start (Charter's M1 and M2). | Already planned. | A daemon, a token and a registration for one question. |
| b | **Also a resolver that needs no service.** Given packs and an activation document, answer what applies. | The same answer for a script, a CI job or an offline reader. Enables Q-5 b. The checker shows the packaging is routine. | Rests on an unverified hypothesis. Two ways to get an answer must be kept the same; Charter's "one answer on every surface" (ADR-0083) is the rule that would govern it. |
| c | **Also a Charter as a page.** A selected Charter is rendered as a document a person reads, with each item's source and force. | The reference's own example (Wayfinder's ways of working) becomes producible. Serves the transition the ways-of-working page anticipates. Cheap beside the per-pack pages. | A projection that can go stale; it must say its revision and age. Not narrowed to a piece of work (Q-1 c). |

## Three routes

The questions are not independent. Three coherent combinations follow.
They differ in what is treated as the centre. They are not exclusive, and
none replaces anything.

| | A. Sharpen in place | B. Answer-first | C. Catalogue-first |
|---|---|---|---|
| **Centre** | The service and its resource model, as built | The neutral answer on what applies, as the semantic contract both components serve | The offering as something people read and choose from |
| Q-1 | a (a recipe for direct work) | b (facets; recipe as one) | c (context-wide; asker narrows) |
| Q-2 | a (pass through) | b (author's intent and adopted force apart) | c (presets bind) |
| Q-3 | a | a, then c when a second scenario exists | a |
| Q-4 | a | a, with b open | c |
| Q-5 | watch c | watch b | watch c |
| Q-6 | worklist recommendation | worklist recommendation, with d | d |
| Q-7 | a | a now, c with Q-2 b | c |
| Q-8 | a | a | a, then b |
| Q-9 | a | b | a |
| Q-10 | a | a and b | a and c |
| **Charter changes** | Few, additive | Moderate, additive: a keyed read, force and basis on the activation, contract sets, a resolver | Few |
| **Open Packs changes** | A recipe for direct work; recalibration | Recalibration; structured applicability; recipes apart; presets that mean something | Large: reorganised catalogue, presets, rendering |
| **Serves best** | A first automated integration soon, with a consumer that already thinks in Missions | Any consumer, including directly invoked work and a person with a script; the reference's Candidate model | People and teams adopting ways of working with no tooling |
| **Main risk** | Hardens the recipe-shaped question and an inflated force into a 1.0 contract | Builds toward Candidate semantics that rest on one scenario; more design before use | Weak for automated consumers; narrowing and binding answers stay unsolved |
| **Relation to the reference** | Leaves four gaps of page 1 open or papered over | Closes them, in steps | Closes the "no tooling" gap; leaves the others |

**Interpretation.** A and C are each cheap and each leave the other's
reader unserved. B is the only one in which the answer means the same for
a Mission, a directly invoked operation and a person, which is what the
reference's shared work semantics ask of everything else. B's cost is
mostly in deciding meanings, and those decisions are owed anyway (page 3).

**A sequence that keeps options open** (advice): the steps of A and C that
B does not undo can go first. They are recalibrating declared force
(Q-7 a), separating recipes in content (Q-6 d), a first Charter outside
software (Q-8 a), a Charter as a page (Q-10 c) and a recorded basis on
activation (Q-4 a). The one step of A that B would have to undo is the
recipe for direct work (Q-1 a), and passing today's `enforcement` through
(Q-2 a) is the one that misleads if taken before recalibration.

## What this page does not do

- It allocates nothing. Which repository carries a change is each
  component's to propose.
- It designs no schema, path or file. Those are technical contracts.
- It does not say which consumer integrates first, or when.
- It tests nothing. Each alternative's cost is a reading.
