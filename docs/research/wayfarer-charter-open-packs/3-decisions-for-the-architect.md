---
title: "Wayfarer, page 3: decisions for the Architect"
description: "Eight consequential decisions on the evolution of Charter and Open Packs, each with question, why it matters, evidence, alternatives, recommendation and what it blocks; matters not for decision now; and referrals to others."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, wayfarer, charter, open-packs, referral]
related:
  - research/wayfarer-charter-open-packs
  - plans/open-decisions
  - plans/charter-integration-dependencies
  - adr/0006-component-contracts-and-semantic-authority
---

# Wayfarer, page 3: decisions for the Architect

> [!NOTE]
> **A referral prepared by one agent session. It decides nothing.** The
> recommendations are this session's advice. They are not the
> dispatcher's, not an operator assistant's and not the Architect's. The
> [worklist](../../plans/open-decisions.md) remains the one list of open
> decisions; nothing here has been added to it. Identifiers such as C-4
> and Q-2 point to [page 1](./1-baseline-and-implications.md) and
> [page 2](./2-design-alternatives.md).

"Blocked" below means: work that cannot responsibly proceed until the
decision is taken. Where nothing is blocked the entry says what proceeds
meanwhile, and what the decision would otherwise be settled by.

## Summary

| | Decision | Recommendation in one line | Blocks |
|---|---|---|---|
| D-A | What the "intended Charter contract" is | Charter's published contract is its technical contract; the semantic contract is stated in Wayfinder; the differences are named and examined, not assumed to be Core's | The first automated integration. Not standalone use |
| D-B | Whether a recipe may be the required address of "what applies" | No: a recipe is one way to state the work's circumstances | A first consumer that is not a Mission. Not Mission consumers |
| D-C | Where force comes from | The author states design intent; adoption states force; the answer carries adopted force with its source | Honest answers; the direction of Open Packs' recalibration |
| D-D | Whether an item may declare its own precedence | No: precedence is stated by whoever adopts | Nothing |
| D-E | Which contexts Charter combines, for now | The pack layers only, said openly; revisit with a second scenario | Nothing |
| D-F | Selected, in force, and whose decision | A recorded, asserted basis on each activation now; a selected Charter as its own thing left open | Nothing |
| D-G | The first Charter outside software, and the first consumer | Give the undertaking pack its content, as a deliberate generality case; choose the consumer with D-B in view | Charter's M4 and M6 slices, by Charter's own plan |
| D-H | Which is the centre: service, answer or catalogue | The answer; cheap steps of the others first | Nothing; it orders everything else |

## D-A. What the "intended Charter contract" is

**Question.** The worklist asks whether the Charter service's design is
the intended contract that Core adapts to, and where that contract is
described
([entry](../../plans/open-decisions.md#the-contracts-core-adapts-to)). In
the terms of ADR-0006: is Charter's published OpenAPI contract the
*technical* contract only, with the *semantic* contract stated in
Wayfinder, and are the differences between them Charter's to examine?

**Why it matters.** ADR-0004 obliges the consumer to adapt. If the
published contract is taken whole as the intended one, the consumer must
adapt to a question addressed to a recipe, an answer without force and
three fixed levels (C-4, C-6, C-9), each of which differs from the
reference. "Adapt to the contract" would then pull against "a Mission Type
is not a prerequisite".

**Evidence.** Page 1, section 4: a first reading of the technical
contract against the semantic one. Charter has already moved its records
to the Architect's direction twice, by explicit supersession (C-12).
Limits: the semantic contract is mostly Candidate; the Java sources and
most decision records were not read.

**Alternatives.**

1. *The published contract is the intended contract.* Nothing to decide.
   Every difference is the consumer's.
2. *Technical and semantic contracts are told apart, and the differences
   are named.* Wayfinder's collaboration contracts 2 and 3 are the
   semantic contract. Charter's OpenAPI is the technical one. Differences
   are examined case by case, as ADR-0004 Part B already provides.
3. *The service is recorded design knowledge*, and the intended contract
   is written fresh.

**Recommendation.** The second. It is what ADR-0006 already says, applied.
It asks Charter to examine four named differences and does not ask Core to
adapt to them.

**Blocked.** The first automated integration relies on it. Standalone use,
the manual experiment and everything in Open Packs do not.

## D-B. May a recipe be the required address of "what applies"?

**Question.** Is it acceptable, as intended architecture, that asking
what governs a piece of work requires naming a Mission Type and one of
its actions?

**Why it matters.** It decides whether directly invoked work and a
Governed Operation can ask Charter anything narrower than "everything in
force", and whether "work is governed, whatever coordinates it" has a
realisation. It also shapes how every pack author states applicability.

**Evidence.** C-4, read directly from the contract. Decided statements
B-3 and B-7. *Dated:* Core delivered 35 of 38 directives where the graph
scopes 12 (HT-G headline 6), which shows what an un-narrowed answer costs.

**Alternatives.** Q-1 a, b and c on
[page 2](./2-design-alternatives.md#q-1-how-is-what-applies-asked-for-work-that-follows-no-recipe).

**Recommendation.** No. The meaning to fix is: the question is addressed
by the work's stated circumstances, and a recipe with an action is one
such circumstance. How Charter realises that (Q-1 b or another way) is
Charter's design.

**Blocked.** A first consumer that is a direct operation or anything
without a recipe. A Mission-shaped consumer is not blocked. If left
undecided, the question is settled by whichever consumer integrates
first.

## D-C. Where does force come from?

**Question.** When the answer says that a practice binds or advises,
whose statement is that: the practice's author, or whoever adopted it for
the context? And is "may not be deselected" the same as "binds the work"?

**Why it matters.** The reference makes force part of the answer and
places it with the adopter (B-13). Today an author's default is declared
on 50 of 63 directives as `required` and reaches no answer (P-3, C-6).
The two components will each repair their half; without a ruling the
halves may not meet. Open Packs' recalibration, now under review, needs
to know what the field it is recalibrating means.

**Evidence.** C-6 and C-7, read directly. P-3, counted directly. P-4,
relayed and unverified. FA5: "Force per item is not carried by anything
that exists." Open Packs' own decision title, "directive enforcement is a
pack-supplied default" (body not read).

**Alternatives.** Q-2 a, b and c on
[page 2](./2-design-alternatives.md#q-2-where-does-force-come-from-and-how-does-it-reach-the-answer).

**Recommendation.** Q-2 b as the meaning: the author states the adherence
a practice is designed for; adoption states its force here; the answer
carries the adopted force and where it came from. "May not be deselected"
stays a separate fact. Until adoption can state force, an answer should
not present an author's default as binding.

**Blocked.** Not the recalibration itself, which is worth doing under any
alternative. Blocked: carrying force in the answer, and so the
"guarantees are understood" condition for a first integration.

## D-D. May an item declare its own precedence?

**Question.** Does a practice's own text ("where other doctrine
contradicts it, this directive prevails") have standing when expectations
are combined?

**Why it matters.** `DIRECTIVE_056` is the Architect's engineering
directive and is applied in Wayfinder, Charter and Open Packs. In
Wayfinder it prevails by the Architect's direction. In the pack it
prevails by its own sentence, and a shipped preset omits it (P-5). If
self-declared precedence stands, any pack can ship an item that overrides
an adopter's choices. If it does not, 056's precedence needs a real
carrier.

**Evidence.** P-5, read directly. Candidate rule 6 of the
[rules of combination](../../architecture/domain/contextual-governance.md#rules-of-combination).
The relayed review note that contradictions in the packs "are arbitrated
… rather than removed" (unverified).

**Alternatives.**

1. *It stands*: precedence is content like any other.
2. *It does not*: precedence is stated only by whoever adopts, and an
   item's own claim is advice to the adopter.
3. *It stands only within the pack that makes it.*

**Recommendation.** The second. It follows from force belonging to the
adopter. For 056 it would mean that each context adopts it as binding,
which the three repositories already do in their own governance.

**Blocked.** Nothing. It bears on how Open Packs writes scope text.

## D-E. Which contexts does Charter combine, for now?

**Question.** The disposition places the combination of expectations
within the Charter problem space. For the next step, is it acceptable
that Charter combines only what its pack layers hold and says so, leaving
the terms of an Undertaking and anything outside packs to the asker?

**Why it matters.** The alternative is to build a combiner on six
Candidate rules that rest on one scenario. Deciding "not yet" explicitly
keeps a known limit from being read as the design.

**Evidence.** C-9. The reference's own caution on the rules
([what the design does not yet answer](../../plans/open-decisions.md#what-the-design-does-not-yet-answer)).
First Assembly's "retain … not a universal rule".

**Alternatives.** Q-3 a, b and c on
[page 2](./2-design-alternatives.md#q-3-which-contexts-does-charter-combine).

**Recommendation.** Q-3 a now, with the answer naming the contexts it
considered. Revisit when a second scenario exercises the rules. The two
policy points already on the worklist (whether an Undertaking's terms
bind; what applies where nothing was selected) are unaffected.

**Blocked.** Nothing.

## D-F. Selected, in force, and whose decision

**Question.** Must "a Charter that is selected and not in force" exist as
something two people can inspect through Charter? And should a change to
what is in force record whose decision it was and on what basis, as
asserted by whoever makes it?

**Why it matters.** The reference calls activation an authorised decision
and keeps selection apart "because a different party may have to act".
Today the record cannot say who activated anything (C-10). In a shared
service that is the difference between governance and configuration.

**Evidence.** C-10 and C-11. HT-G: "technical permission standing in for
organisational authority". The reference's position that identity is
asserted, not verified.

**Alternatives.** Q-4 a, b and c on
[page 2](./2-design-alternatives.md#q-4-how-are-selected-and-in-force-told-apart-and-whose-decision-is-recorded).

**Recommendation.** Q-4 a now: a recorded, asserted basis on each change,
and the dry run as the candidate. Leave Q-4 b to the composition design,
where it is already weighed.

**Blocked.** Nothing for a single user. It should be settled before a
service is shared by people who do not all hold the same authority.

## D-G. The first Charter outside software, and the first consumer

**Question.** Charter's delivery plan waits on the Architect twice: for
the content of the undertaking pack (its A2) and for the first consumer
(its A1, the worklist's D-14). Should the undertaking pack be given its
content as a deliberate first case outside software, and should the first
consumer be chosen with D-B in view?

**Why it matters.** Both are already the Architect's by Charter's plan,
and both shape evidence that is otherwise missing: no Charter outside
software exists (P-8), and the first consumer will settle D-B by default.

**Evidence.** C-20, read from the plan's headings and decision table; the
bodies of the slices were not read. P-8. The
[roadmap](../../plans/roadmap.md#next-a-manual-composition-experiment)
prefers an undertaking that is "not software".

**Alternatives.**

1. *Give A2 now; choose A1 when the experiment has a usable crossing*
   (Charter's plan as it stands).
2. *Give A2 with a stated second purpose*: record where the model strains
   outside software (Q-8 a), in addition to serving the experiment.
3. *Decide A1 first*, so that the pack is shaped for the consumer.

**Recommendation.** The second. It costs a paragraph in the brief. For A1,
no recommendation on which consumer; only that the choice is made knowing
that a Mission-shaped first consumer leaves D-B untested.

**Blocked.** By Charter's own plan, M4 waits on A2 and M6 on A1. Nothing
else waits.

## D-H. Which is the centre?

**Question.** As the two components evolve, which is treated as the
stable thing the rest serves: the service and its resource model, the
neutral answer on what applies, or the catalogue as something people
read?

**Why it matters.** It orders the other choices and says what "Charter
usable on its own" is measured against. It is a statement of direction,
not a design.

**Evidence.** The [three routes](./2-design-alternatives.md#three-routes)
and their trade-offs. All of it is this session's analysis.

**Alternatives.** Routes A, B and C; or no stated centre, letting each
repository proceed.

**Recommendation.** B, the answer, as direction. The steps of A and C that
B does not undo can go first; they are listed at the end of page 2.

**Blocked.** Nothing.

## Not for decision now

- **How an earlier answer is reconstructed** (Q-5). The Architect's
  direction is not to choose a mechanism prematurely, and Charter's
  ADR-0085 records it. The manual experiment could record which of three
  things it in fact relied on: asking Charter again, the sources, or a
  kept copy.
- **Where establishing stops and delivering starts** (Q-9 c). Left to the
  experiment by the Architect's answer. Q-9 b draws no such line and
  could be proposed by Charter at any time.
- **Recipes and binding governance** stays as the worklist has it; Q-6 d
  is an addition to its alternatives, for whoever takes that entry up.

## Referrals that are not the Architect's

Reported to the dispatcher. None was acted on here.

| | Matter | For |
|---|---|---|
| R-1 | **Wayfinder's plan pages are behind Charter's records.** [Strategic direction](../../plans/strategic-direction.md#what-the-direction-says-about-charter) and [dependencies](../../plans/charter-integration-dependencies.md#live-governance) still say Charter's ADR-0033 calls the local file "the source of truth" and that the Charter team "has been asked to examine" it. Charter accepted ADR-0084 and ADR-0085 on 5 December 2026, superseding those parts. The pages are plans with dated labels, so this is drift, not error. | Wayfinder's curator |
| R-2 | **Charter's glossary contradicts its own ADR-0084** on the Active Charter (C-13). The [cartography correlation](../cartography/capabilities-and-realisations.md) already noted it at an earlier revision. | Charter triage |
| R-3 | **A rule that could be misread, noted and not judged a conflict.** Charter's `AGENTS.md` (line 22 on, read directly) says: "The charter's model is canonical. When a shape changes, define the rationalized shape and replace the old one outright: no deprecation window, no legacy reader beside the new one, no 'core first' ordering. `spec-kitty-open-packs` follows the model; core aligns later through the generated client." This session reads it as a rule about data shapes inside Charter's own model, which agrees with ADR-0004. It says nothing about moving operational authority from Core's ledger, which Wayfinder's Decided position reserves to an authorised transition. No material conflict between repository guidance and Wayfinder guidance was found. | The dispatcher, for information |
| R-4 | **Two counts of `required` directives differ**: 50 of 63 counted here over `packs/**/*.directive.yaml`; 47 of 63 in the relayed review note. Probably a difference of scope. | Open Packs content review |
| R-5 | **A hypothesis worth a quick check by someone who knows the sources**: that resolution is a function of packs, activation document and question, and could run without the register (page 1, section 5.1). Q-5 b and Q-10 b rest on it. | Charter triage |
| R-6 | **The two repositories pin each other at commits behind both heads, with no release tag** (P-11). Charter's plan already tracks a paired release candidate (M3). | Charter triage; Open Packs |
| R-7 | **Recalibrating declared force is worth doing under every alternative**, but passing today's values into answers before it is done would mislead (page 1, section 5.2). | Open Packs content review; Charter triage |
