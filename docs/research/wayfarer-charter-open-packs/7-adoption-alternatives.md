---
title: "Wayfarer, page 7: evolutionary adoption alternatives"
description: "How the intended collaborations could come into use: six things kept apart, five adoption alternatives with trade-offs, what a first useful collaboration needs against what a full transfer of operational responsibility needs, and how superseded mechanisms would be retired."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, wayfarer, charter, open-packs, adoption, candidate-design]
related:
  - research/wayfarer-charter-open-packs
  - plans/strategic-direction
  - plans/roadmap
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0006-component-contracts-and-semantic-authority
---

# Wayfarer, page 7: evolutionary adoption alternatives

> [!NOTE]
> **Alternatives prepared by one agent session. Nothing here is a plan, a
> schedule or an authorisation.** The release planning assumption is held
> as given: a stabilised Core 4.0 after Legacy qualification, and a later
> 5.0 that incorporates Charter. No change to it is proposed. No cutover,
> no production change and no withdrawal of a supported capability is
> proposed. Identifiers refer to [page 5](./5-intended-collaborations.md)
> (K-, W-, WG-) and [page 6](./6-assessment-of-existing-realisations.md)
> (A-, B-, X-).

> **Amended after the specialists replied.** See [page 9](./9-specialists-replies.md): a sixth alternative, AA-6 (by responsibility), replaces AA-4 in the comparison, on relayed evidence about Core's consuming side.

## 1. Six things that need not coincide

The commission asks that these be kept apart. For this subject they are:

| | What it is, here | Whose | Tied to a release? |
|---|---|---|---|
| **Architectural evolution** | Settling the meanings: what an answer carries, what an activation records, who is the authority for what (page 5; the decisions on [page 8](./8-dependencies-decisions-and-undertakings.md)) | The Architect, in Wayfinder | No |
| **Engineering dependencies** | What must exist before something else can be built or shown: content that loads, a paired release, a standalone start | Each component | To that component's own releases only |
| **Incremental capability adoption** | A consumer starting to use one collaboration (say K-3) for some of its work | Each consumer | Not necessarily |
| **Transfer of operational responsibility** | The moment at which, for given work, what is in force and what applies are no longer answered by the consumer's own ledger and resolution | The Architect authorises; the reference reserves it to "an authorised transition" | Plausibly, for existing work |
| **Retirement of superseded mechanisms** | Removing a consumer-side copy once nothing relies on it | The consumer's maintainers | After transfer; later is acceptable |
| **Release sequencing** | Which numbered release carries what | The Architect | By definition |

**Interpretation.** Only the fourth is the thing the 4.0/5.0 separation
most naturally protects: existing users' existing work should not change
its governing authority inside a stabilisation release. The first three
can proceed without touching it. The fifth cannot precede it.

## 2. Two thresholds

The commission asks that the prerequisites for an initial useful
collaboration be told apart from those of a complete transfer.

### What a first useful collaboration needs

"Useful" in the reference's sense: someone reaches a goal of their own.
One consumer, one kind of work, K-3 only.

| Needed | State, as far as known |
|---|---|
| Content that the resolver can read | Reported fixed in December; a paired release is planned (page 1, P-11; Charter's M3) |
| A way to start and reach the capability without another component | Charter's M1 and M2; waits on an operator ruling (page 4, N-5, D-J) |
| A consumer that can state its circumstances, or work that follows a recipe | Any recipe-following work today. Other work needs A-4 or accepts a wide answer |
| The consumer keeps the reference with its record of the work | A matter for the consumer. A direct-operation record in Core already has the place (X-4) |
| Force either honest or visibly absent | Absent today (A-5), which is acceptable if the consumer treats every item as advice. It becomes unacceptable when anything depends on "binds" |

Nothing in this list needs an architectural decision. It needs D-J and
the engineering already planned.

### What a complete transfer of operational responsibility needs

For given work, the consumer's ledger and resolution stop being the
authority.

| Needed | Why | Rests on |
|---|---|---|
| The intended contract is identified | Otherwise "adapt" has two readings | D-A |
| An answer carries adopted force, and a suggestion is not a selection | A consumer that gates work on "binds" must be able to trust it | D-C; A-5, A-6 |
| An activation records a decider and a basis | Otherwise authority moves to a store that cannot say who decided | D-F; A-8 |
| Nothing is silently switched or held | Work in flight under a consumer's users | D-I; A-11 |
| A change says what changed | Coordinators must decide what it means for work in flight | A-12 |
| "Could not answer" is as narrow as the fault, and its consequence is stated | A shared failure must not stop unrelated work, or pass as "nothing applies" | A-19; governance for the context |
| Offline and recovery behaviour of a copy is defined | The guarantee the local ledger gives today must survive | WG-10; X-1, X-2 |
| The reference is kept by the consumer's records, for all its arrangements | Otherwise earlier work becomes unintelligible at the moment of transfer | X-5 |
| Existing activations are carried over, or deliberately re-established | A transfer is itself a change in what is in force unless shown otherwise | Not designed |
| The Architect authorises it | **Decided**: "The current authority remains in effect until an authorised transition establishes its successor and preserves the applicable guarantees" | — |

**Interpretation.** The distance between the two thresholds is large, and
almost all of it is meaning and guarantees, not integration code. That is
an argument for doing the first early and the second deliberately.

## 3. Adoption alternatives

Five ways a consumer could come to use the intended collaborations. They
are described for any consumer; Core is the example where one is needed.
They are not exclusive.

### AA-1. Content first, with no resolution

People and agents use the material directly: a page per pack, and a page
per selected Charter (B-15). No capability is asked what applies.

| | |
|---|---|
| **Gives** | Immediate utility to anyone, with no service. Exercises K-1 and the reading half of K-2. Forces the material to be intelligible on its own (WG-1), which every other alternative also needs |
| **Costs** | No narrowing, no force, no change notice. A page can go stale |
| **Touches** | Open Packs content and rendering. Nothing in Core. Nothing that a release strategy governs |
| **Transitional mechanism** | None |
| **Exit** | None needed. It remains useful afterwards as the human-readable form |

### AA-2. New work first

The capability is used only by work that has no existing governance
mechanism to displace: an Undertaking coordinated by hand, the manual
composition experiment, Wayfinder's own ways of working, a directly
invoked operation, work outside software.

| | |
|---|---|
| **Gives** | Real use of K-2, K-3 and K-5 with no coexistence: for any piece of work there is exactly one authority. Tests the question that a Mission-shaped consumer would not (D-B). Evidence of generality |
| **Costs** | Says little about the hard case, existing Mission work. Needs a consumer that is not Core, or a part of Core that today has no governance resolution of its own |
| **Touches** | Charter's standalone use; a first Charter outside software. Whether any Core surface is involved is a separate, later choice |
| **Transitional mechanism** | None |
| **Exit** | Not applicable: nothing is superseded |

### AA-3. Read beside

A consumer asks what applies and records the reference beside its
existing resolution. Its behaviour still follows its own engine.

| | |
|---|---|
| **Gives** | The reference appears in the consumer's records early (X-5), which K-6 needs anyway. Differences between the two answers become visible as evidence |
| **Costs** | Two answers for the same work, one of them ignored. The differences are evidence about two implementations, which the commission says is not the measure of either. It invites reconciling the provider to the consumer. A transitional mechanism with no natural end |
| **Touches** | The consumer's main line |
| **Transitional mechanism** | The comparison itself |
| **Exit** | Must be stated in advance: a date or a question answered, after which it is removed. Without that it is the kind of mechanism "whose continued necessity cannot be established" |

### AA-4. By kind of content

A consumer takes some kinds of content from the capability and keeps
others on its own ledger: for instance vocabulary and style guidance
first, binding rules and recipes later.

| | |
|---|---|
| **Gives** | Early real dependence with low stakes. Each fact still has one authority, because the split is by kind |
| **Costs** | "What applies" is then assembled from two sources by the consumer, which is combination done outside the Charter problem space. The boundary between kinds becomes a compatibility surface to maintain. Advisory kinds are also where an un-narrowed answer costs most |
| **Touches** | The consumer's resolution, in its main line |
| **Transitional mechanism** | The split and its assembler |
| **Exit** | Transfer of the remaining kinds. Retirement of the assembler |

### AA-5. One transfer

For a consumer's existing work, authority moves once, for everything,
after the capability and its content have been proven independently and
the second threshold is met.

| | |
|---|---|
| **Gives** | No coexistence and no transitional machinery. One moment at which guarantees are checked. Fits the release planning assumption without strain |
| **Costs** | Late feedback about the consumer's own adaptation. Risk concentrated in one change. Everything in the second threshold must be true at once |
| **Touches** | The consumer, at one release boundary |
| **Transitional mechanism** | A carried-over or re-established set of activations; a local copy for recovery |
| **Exit** | Retirement of the consumer-side engine and ledger as authority (section 5) |

## 4. How the alternatives combine

| | AA-1 content first | AA-2 new work first | AA-3 read beside | AA-4 by kind | AA-5 one transfer |
|---|---|---|---|---|---|
| Needs an architectural decision first | No | D-J; D-B to be tested by it | No | D-A, D-C | All of the second threshold |
| Changes Core's main line | No | Not necessarily | Yes | Yes | Yes, once |
| Coexistence of two authorities for the same work | No | No | In appearance | No, by kind | No |
| Transitional machinery | None | None | Yes | Yes | Little |
| Informs the meanings still open | A little | Most | Misleadingly | Some | Too late to |
| Fits the 4.0/5.0 assumption | Independent of it | Independent of it | Needs a view | Needs a view | Yes |

**Interpretation.** AA-1 and AA-2 are independent of the release
strategy, need no transitional mechanism and produce the evidence the
open decisions lack. They are compatible with either AA-4 or AA-5 later.
AA-5 is the natural reading of the present planning assumption for
existing Mission work. AA-3 is the one alternative that works against the
commission's own direction of reasoning, and would need a strong and
bounded reason.

**Recommendation (advice).** AA-1 and AA-2 now. Hold the choice between
AA-4 and AA-5 for existing work until the second threshold is nearer and
the Legacy and Decalcification work has shown what Core's consuming side
then looks like. Do not adopt AA-3 as a standing arrangement.

**On Legacy and Decalcification.** This session has no evidence of how
far that work has changed Core's consuming side since the revisions
Hidden Treasure read. If it separates Core's resolution of guidance from
the rest behind one boundary, AA-5 becomes cheaper and AA-4 loses most of
its appeal. If it does not, AA-4 may be the only incremental route. That
is a question for the Legacy environment, through the dispatcher.

## 5. Retirement

What would be superseded after a transfer, the guarantee each carries
today, and where that guarantee would then live. Dated evidence; see
page 6, section 3. None of this is proposed for any release.

| Superseded, as authority | Guarantee it carries today | Where the guarantee would live | Can be retired when |
|---|---|---|---|
| The consumer's own resolution of guidance (X-1) | An answer where the work is, offline; refusal when governance cannot be read | The capability's answer, with a copy that names its revision | No work of that consumer asks it |
| The consumer's activation ledger (X-2) | What is in force survives the loss of any service; recovery | The record of activations; the local copy for recovery and comparison | Existing activations are carried over or re-established, and a recovery has been shown |
| Duplicate kind and relation vocabularies, and a second pack format | Content is checked near its author | The checker, called where needed (A-14) | No reader of the old form remains |
| A consumer-side default of "everything applies" (X-6) | A useful start with no decisions | A named starting selection (B-7), once the policy point is decided | The reference's open point is settled |

Retirement can lag transfer without harm, as long as the retired-to-be
copy is plainly a copy. What must not lag is the removal of any
comparison or assembly mechanism introduced by AA-3 or AA-4.

## 6. What this page does not settle

- **Which consumer integrates first.** The Architect's (D-G; the
  worklist's D-14).
- **When.** Nothing here has a date.
- **How existing activations would be carried over.** Not designed.
- **Anything about Events.** No collaboration on page 5 needed general
  distribution of events; a change fact has a named addressee.
