---
title: "Wayfarer, page 4: alignment with the peer sessions' findings"
description: "Addendum: how the Charter triage and the Open Packs content review bear on pages 1 to 3, two further decisions for the Architect, and one consolidated decision list."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, wayfarer, charter, open-packs, referral]
related:
  - research/wayfarer-charter-open-packs
  - plans/open-decisions
  - architecture/domain/charter-domain
---

# Wayfarer, page 4: alignment with the peer sessions' findings

> [!NOTE]
> **An addendum, written after pages 1 to 3 were finished.** Two
> concurrent agent sessions reported while those pages were being
> written. Their findings reached this session as relays from the
> dispatcher. This page says what they change. Pages 1 to 3 are left as
> written. As before: advice by one agent session, nothing decided.

## Sources

| Source | Where | How it was used here |
|---|---|---|
| Charter service triage | `spec-kitty/spec-kitty-charter`, branch `claude/charter-service-triage` at `afec6f7`, `docs/plans/engineering-notes/charter-service-triage-2026-12-12.md` | Section 5 (nine alignment rows) read directly. The rest as relayed. Its findings T4 to T9 and its citations of First Light (A1, A2) were not re-checked |
| Open Packs content review | `spec-kitty/spec-kitty-open-packs`, branch `claude/open-packs-content-review` at `901c5c3`, `docs/research/open-packs-content-review-2026-12.md` | As relayed only. Not read |
| Doc Kitty triage | `spec-kitty/doc-kitty`, branch `claude/doc-kitty-triage` at `e9e10fa` | As relayed only. Not read |

All three are agent sessions started by the same dispatcher. Agreement
between them and this session is not independent corroboration.

## What the peer findings add

**Observation (relayed).** Facts this session did not have:

| | Finding | From | Bears on |
|---|---|---|---|
| N-1 | The cascade writes the target of a `suggests` edge as `selected`, so a suggestion arrives looking like a choice. An unmet `requires` is silent. An anti-pattern reads like guidance. | Charter triage, citing First Light A2 D1, D4, D9; consistent with [Crime Scene](../crime-scene/charter-addendum.md) at an earlier revision | D-C; Q-2 |
| N-2 | An activation that names no packs closes over every configured pack. | Charter triage, row 5.3 | D-E; the worklist's "what applies where nothing was selected" |
| N-3 | A pin to a version no longer held is dropped into `droppedPins` on the next write. The notice that a Charter is outdated is not built. | Charter triage; Charter ADR-0085 context (read directly on page 1) | D-I below |
| N-4 | The only structured applicability filter is `applies_to_languages`. An edge's `when` and `reason` are accepted and never served or evaluated. | Charter triage, citing First Light A1 G3, G9 | D-B; Q-1 b |
| N-5 | Charter's accepted ADR-0011 has one daemon per worktree, started by Core. Standalone, per-person running exists for First Light only; the operator decision that would make it a supported mode (O6) is unruled. | Charter triage, row 5.5 | D-J below |
| N-6 | Core does not consume the service, and Core's roadmap of 10 December moves integration to its 5.0 line. Charter's delivery slices M1 and M2 are not started and wait on unruled operator decisions. | Charter triage | D-G; the order of everything |
| N-7 | The pack format has no force field outside directives, no carrier for a preference and no applicability field. `required` needs no allowances. Anti-patterns have no remedy field. | Open Packs content review | D-C; Q-7 |
| N-8 | 71 of 279 files in `foundation` are specific to the Spec Kitty workflow. | Open Packs content review | Q-8 b |
| N-9 | No pack encodes the Doc Kitty documentation convention. Doc Kitty's own `_meta/charter.yaml`, a "documentation charter", uses the word in a fifth sense. | Doc Kitty triage | Q-8; a terminology referral |

**Interpretation.**

- N-1 strengthens D-C and widens it. Force is not only absent from the
  answer; the answer also turns a suggestion into a selection. The meaning
  to settle is the same (who states force), and the recommendation on
  page 3 stands. It adds one thing: an item that is in the answer only
  because something suggested it should say so.
- N-4 and N-7 support Q-1 b and Q-7 b over their cheaper neighbours. Both
  reviews found, separately, that applicability and the kind of statement
  have no carrier. Page 2 listed Q-7 b (a carrier for the kind of
  statement) as costing a schema change; that cost now looks owed.
- N-8 makes Q-8 b (dividing `foundation`) less premature than page 2
  judged. A quarter of the pack is about one tool's workflow.
- N-9: a documentation-convention pack is a concrete, small, non-Core
  content candidate, and a second case beside the undertaking pack of
  D-G. The word "charter" in Doc Kitty is terminology drift to raise, not
  to fix here.

## Where this session reads a "possible conflict" differently

The triage reports each row as "a report, not a choice". Two of its
possible conflicts look narrower on this session's reading.
**Interpretation**, offered for the Architect to confirm or correct.

- **Revision uptake (triage 5.2).** Charter's ADR-0085 makes live
  adoption the *default* and keeps a pin as an operator's choice. The
  reference's Candidate reading is: "Live adoption is the default. Which
  revision is in force, and whether it is taken up at once, at a boundary
  or only on adoption, is a governance decision by whoever holds the
  authority" ([evolution and applicability](../../architecture/domain/charter-domain.md#evolution-and-applicability)).
  A default with an explicit pin does not assume universal adoption or
  universal pinning. The records agree. What differs is the service as
  built: a pin is not honoured and is dropped without a decision (N-3),
  which is "silently switched". That is a gap Charter has already named,
  not a disagreement about meaning. What neither side has is uptake "at a
  boundary".
- **Rules of combination (triage 5.3).** Layer order with locks and
  required floors is, in the reference's own words, "one realisation …
  where contexts are in fact layered". No conflict there. The real
  difference is N-2: with nothing selected, everything applies. The
  reference holds that as a Candidate with two stated alternatives, and
  records the existing behaviour as "evidence of current behaviour, which
  stays in force operationally". So it is an open policy point, already
  on the worklist, and not a conflict.

## Two further decisions

### D-I. Revision uptake

**Question.** Is "live by default, or an explicit pin" (Charter ADR-0085)
an acceptable realisation of the direction that neither universal pinning
nor universal immediate adoption is assumed? And is a pin that cannot be
honoured to be refused or surfaced, never dropped?

**Why it matters.** A pin is a governance decision by whoever holds
authority. Dropping it replaces that decision with a default, without
anyone deciding. It also decides whether Charter needs a third mode,
uptake at a boundary, before 1.0.

**Evidence.** Charter ADR-0085, status and context, read directly: "The
service as built does not yet honor this"; a pin not held is "dropped into
`droppedPins` by any write other than a create". Triage row 5.2. The
Decided direction of 8 December and its Candidate reading, linked above.

**Alternatives.**

1. *The records agree; the gap is engineering.* Confirm the reading above.
   Charter closes the gap its own record names.
2. *The binary is too narrow.* Uptake at a boundary (of an Undertaking, of
   a piece of work) is part of the meaning, and the contract should be
   able to say it.
3. *Leave it to the first consumer.*

**Recommendation.** The first, with one sentence of direction added: a pin
that cannot be honoured is told to whoever set it, and nothing is taken
up in its place without a decision. The second is worth holding for the
entry on
[recipes and binding governance](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter),
where "work in flight keeps the recipe revision it started with" already
needs it.

**Blocked.** Nothing. If left, a shared service will switch governance
under people who believe they pinned it.

### D-J. Standalone use as an intended arrangement

**Question.** "Charter stays useful on its own, to any client" is
Decided. Charter's accepted ADR-0011 has its service started by Core, one
per worktree. Is a Charter that needs no other Spec Kitty component to
start it part of the intended contract, so that no reading of the
contract may presuppose Core as the launcher?

**Why it matters.** Deployment is Charter's to decide
([ADR-0006](../../adr/0006-component-contracts-and-semantic-authority.md)).
Independent utility is not. Until the two are told apart, the first
slices of Charter's delivery plan wait on an operator decision (O6) that
is really the application of a direction already given.

**Evidence.** N-5 and N-6, relayed. Page 1, C-3 and section 5.1. The
[dependencies page](../../plans/charter-integration-dependencies.md#1-a-stable-independently-usable-charter):
"Its defaults assume Core's launcher". Charter ADR-0011 was not read here.

**Alternatives.**

1. *Standalone is a supported arrangement of equal standing.* How it is
   packaged (per person, per worktree, hosted, or with no daemon at all,
   Q-10 b) is Charter's choice.
2. *Standalone is for experiments;* the intended arrangement is the
   daemon Core starts.
3. *No ruling;* O6 is decided inside Charter.

**Recommendation.** The first. It restates B-1 for deployment and takes
nothing from Charter's authority over how.

**Blocked.** By the triage's account, Charter's M1 and M2 slices, through
O6. Nothing in Open Packs.

## One consolidated list

The triage asks for five matters to go to the Architect. Page 3 prepared
eight. Together, without duplicates, ordered by what they block:

| | Decision | Charter triage row | Prepared on | Blocks |
|---|---|---|---|---|
| 1 | What the "intended Charter contract" is, and who settles Charter's meanings | 5.7 | [D-A](./3-decisions-for-the-architect.md#d-a-what-the-intended-charter-contract-is) | First automated integration; what a 1.0 contract mints |
| 2 | Standalone use as an intended arrangement | 5.5 | D-J above | Charter's first delivery slices |
| 3 | The first Charter outside software, and the first consumer | (its A1, A2) | [D-G](./3-decisions-for-the-architect.md#d-g-the-first-charter-outside-software-and-the-first-consumer) | Charter's M4 and M6 |
| 4 | Where force comes from; a suggestion is not a selection | 5.4 | [D-C](./3-decisions-for-the-architect.md#d-c-where-does-force-come-from), with N-1 | Force in answers; Open Packs' recalibration |
| 5 | Whether a recipe may be the required address of "what applies" | (not raised) | [D-B](./3-decisions-for-the-architect.md#d-b-may-a-recipe-be-the-required-address-of-what-applies) | A first consumer that is not a Mission |
| 6 | Selected, in force, and whose decision | 5.9 | [D-F](./3-decisions-for-the-architect.md#d-f-selected-in-force-and-whose-decision) | A shared service |
| 7 | Revision uptake | 5.2 | D-I above | Nothing |
| 8 | Which contexts Charter combines for now; what applies where nothing was selected | 5.3 | [D-E](./3-decisions-for-the-architect.md#d-e-which-contexts-does-charter-combine-for-now), with N-2; the [worklist entry](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine) | Nothing |
| 9 | Whether an item may declare its own precedence | (not raised) | [D-D](./3-decisions-for-the-architect.md#d-d-may-an-item-declare-its-own-precedence) | Nothing |
| 10 | Which is the centre: service, answer or catalogue | (not raised) | [D-H](./3-decisions-for-the-architect.md#d-h-which-is-the-centre) | Nothing; it orders the rest |

The first three are the ones on which other people's work waits. Number 1
comes first for a second reason, which the triage also gives: until it is
settled, it is not clear whether the remaining questions are the
Architect's to answer or Charter's.

Two of the triage's rows need no decision. Authority over the Active
Charter (5.1) is aligned, with documentation drift in Charter that the
triage and page 3 (R-2) both record. Change notices (5.6) are compatible
as long as carriage stays generic; that a notice does not say *what*
changed is a gap page 1 also found (section 4, X-17 and X-18).

## Further referrals

| | Matter | For |
|---|---|---|
| R-8 | "Charter" has a fifth sense in Doc Kitty (`_meta/charter.yaml`, a documentation charter), beside the four the [Charter domain page](../../architecture/domain/charter-domain.md) lists. Terminology drift, as relayed; not checked. | Wayfinder's curator; Doc Kitty |
| R-9 | A pack for the Doc Kitty documentation convention is a small, concrete content candidate outside the Spec Kitty workflow. | Open Packs |
| R-10 | Page 2 judged dividing `foundation` (Q-8 b) premature. With N-8 that judgement is weaker; it is not withdrawn, because the count was not checked here. | Open Packs content review |
