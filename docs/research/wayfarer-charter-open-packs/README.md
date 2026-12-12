---
okf_version: "0.2"
title: "Wayfarer: the evolution of Charter and Open Packs"
description: "Design preparation, not a decision: what the reconciled reference and the First Assembly design imply for Charter and Open Packs, with design alternatives and the decisions that need the Architect."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Hub
tags: [research, wayfarer, charter, open-packs, design-preparation]
related:
  - research
  - research/first-assembly
  - research/hidden-treasure
  - research/operation-rosetta
  - architecture/domain/charter-domain
  - architecture/domain/contextual-governance
  - architecture/logical-architecture
  - plans/open-decisions
  - plans/charter-integration-dependencies
---

# Wayfarer: the evolution of Charter and Open Packs

> [!WARNING]
> **Design preparation. Not an authoritative reference, not guidance, not a
> decision.** These pages were written by one agent session ("Wayfarer")
> commissioned through a dispatcher session. They prepare design
> alternatives and questions for the Architect. Nothing here is approved,
> nothing changes the reference, and nothing authorises a change to any
> repository. Statements about existing software are evidence at pinned
> revisions, never intended architecture. Where these pages and the
> [architecture pages](../../architecture/README.md) differ, the
> architecture pages are right.

## The commission

Architectural research and design preparation on the evolution of Charter
(`spec-kitty/spec-kitty-charter`) and Open Packs
(`spec-kitty/spec-kitty-open-packs`) in the light of the current Wayfinder
architecture. Four objectives:

1. take the reconciled reference and the First Assembly design as the
   baseline;
2. identify what they imply for the two components: independent utility,
   collaborative responsibilities, capability boundaries, semantic
   contracts, evolutionary opportunities;
3. prepare constructive design alternatives with their trade-offs, without
   presuming wholesale replacement;
4. identify the consequential decisions that need the Architect.

The commission came as a relayed brief from the dispatcher session on
12 December 2026. It is not a committed source record, and the Architect's
own wording of it is not available to this session. Research and design
preparation only: no production change, no merge, no pull request.

## Revisions used

| Repository | Revision | How it was read |
|---|---|---|
| `spec-kitty/wayfinder` | `main` at `5722e8f` (12 December 2026) | In full for the entry pages, the logical architecture, the Charter domain, contextual governance and the worklist entries that bear on Charter; the rest by targeted reading |
| `spec-kitty/spec-kitty-charter` | `main` at `914d0e6` | Shallow, read-only clone. Contract files read directly; the rest through a briefed survey with paths |
| `spec-kitty/spec-kitty-open-packs` | `main` at `f3349a7` | Shallow, read-only clone. A briefed survey with paths, and direct counts |

## Pages

| Page | Holds |
|---|---|
| [1. Baseline and implications](./1-baseline-and-implications.md) | What the reference asks; what the two components are at the pinned revisions; where they meet and where they do not; what follows for each |
| [2. Design alternatives](./2-design-alternatives.md) | Ten design questions, each with alternatives and trade-offs, and three routes that combine them |
| [3. Decisions for the Architect](./3-decisions-for-the-architect.md) | Eight decisions, each with question, why it matters, evidence, alternatives, recommendation and whether anything is blocked; and referrals that are not the Architect's |
| [4. Alignment with the peer sessions' findings](./4-alignment-with-peer-findings.md) | An addendum: what the Charter triage and the Open Packs content review add, two further decisions, and one consolidated list of ten |
| [5. Intended collaborations](./5-intended-collaborations.md) | Second pass, from the problem domain: eight responsibilities, one authority per fact, seven collaborations with semantic contracts, failure and interruption semantics, guarantees and sequence diagrams |
| [6. Assessment of existing realisations](./6-assessment-of-existing-realisations.md) | Charter, Open Packs and Core as a prospective consumer, each against page 5 and not against one another; what must not be carried into Charter; evidence against the working concerns |
| [7. Evolutionary adoption alternatives](./7-adoption-alternatives.md) | Six things kept apart; two thresholds (first useful collaboration, full transfer); five adoption alternatives; retirement |
| [8. Dependencies, decisions and first undertakings](./8-dependencies-decisions-and-undertakings.md) | What needs what; the decisions restated, with two added; seven recommended initial undertakings |
| [9. The specialists' replies, folded in](./9-specialists-replies.md) | Amendments to pages 5 to 8 after the Charter and Open Packs specialists challenged them: force as three statements, workflow definitions against practices, a sixth adoption alternative, decisions D-C amended and D-M added |
| [10. Transfer section F](./10-transfer-section-F.md) | A self-contained copy of the decision support in pages 1 to 9 for a reader who cannot open this branch, with the status of each decision after the Architect's direction of 12 December 2026 and a mapping to the sense-making model and the deterministic boundary, including seven places where these pages conflict with that direction |

## Two passes

Pages 1 to 4 are the first pass, under the relayed brief above. They
start from the reference and compare the two components with it.

Pages 5 to 8 are a second pass, under the Architect's supplementary
commission of 12 December 2026, relayed by the dispatcher and read in
full on Wayfinder branch `claude/confident-sagan-5q30br` at `a312dd0`
(`dispatch/2026-12-12-supplementary-commission-charter-open-packs.md`,
sections 5, 7 and 9). That document is not yet a committed source record
on `main`. It asks that design begin from the problem domains and from
representative collaborations, that existing software be assessed only
afterwards and against the intended architecture, that Core be treated as
a prospective consumer and not as the specification, and that adoption
alternatives keep release sequencing, architectural evolution, engineering
dependencies, incremental adoption, transfer of operational responsibility
and retirement apart. The first pass is an input to the second, not its
frame. Where the two differ, the second pass is this session's later
view; neither is a decision.

**The second pass in brief.** The intended collaborations can be stated
with no reference to any existing component (page 5). Against them,
nothing existing needs replacing; seven small things are introduced, and
three places are found where a consumer's mechanism has reached into the
provider's design (page 6). A first useful collaboration needs no
decision about meaning; every decision about meaning lies on the way to
a transfer of operational responsibility (pages 7 and 8). Seven initial
undertakings are recommended, none of which touches Core or the release
strategy (page 8).

## The first pass in brief

**Observation.** At the pinned revisions the two components already
realise much of what the reference asks of *establishing what applies*: a
performer-neutral answer, each item with its pack, level and reason, a
revision and a fingerprint for the moment of the answer, tensions surfaced
without refusal, and a rendered form kept apart from the neutral answer.
Charter's accepted records (ADR-0084 and ADR-0085, 5 December 2026) follow
the Architect's direction on authority and live governance.

**Observation.** Four things the reference asks for have no carrier yet.

1. **The question is addressed to a recipe.** The read that says what
   governs a piece of work is keyed by activation, Mission Type and action.
   The reference says a Mission Type is not a prerequisite for work.
2. **Force does not reach the answer.** A directive declares an
   `enforcement`; the answer's items do not carry it. What the answer does
   carry, `required`, says that a selection cannot be dropped, which is a
   different thing. Meanwhile 50 of 63 directives in Open Packs declare
   `required`.
3. **Selected and in force are one write, by no one in particular.** An
   activation records what was chosen and not who chose it or on what
   authority, and there is no selected Charter apart from its activation.
4. **The reference names a revision that may no longer be retrievable.**
   Charter's own ADR-0085 names this as a gap.

**Interpretation.** None of the four calls for replacing anything. Each is
an addition to a contract that is still at version 0.x, or a recalibration
of content. The larger choice is one of emphasis: whether the *answer on
what applies* is the stable thing both components serve, with the service
as one way to obtain it, or whether the service and its resource model
remain the centre.

**Recommendation (advice, not a decision).** Treat the neutral answer as
the semantic contract and let it lead ("answer-first", route B on
[page 2](./2-design-alternatives.md#three-routes)), taking the cheap steps
of the in-place route first.

## How it was done, and its limits

- **One session, with three briefed sub-surveys.** A survey of each
  repository and an extraction of the existing Wayfinder research were
  delegated to sub-agents of this session. They share a model and this
  session's framing. Agreement between them is not independent
  corroboration. Nothing was reviewed by anyone else.
- **Nothing was executed.** No service was built or run, no pack was
  validated, no probe was written. Every statement about behaviour is read
  from a contract, a decision record, a plan or an earlier report.
- **Earlier research is used, not repeated.** Findings of Operation
  Rosetta, Hidden Treasure, Crime Scene and First Assembly are cited with
  the revision each used. Several of those revisions are older than the
  ones above; a finding carried forward from an older revision is marked
  *dated* unless it was re-checked here.
- **Re-checked here, directly:** the path and schema of the action-context
  read; the absence of `enforcement` from the effective-read schemas and
  from the service modules outside `service/packs`; the absence of an
  actor on the activation schemas; the status and sources of Charter
  ADR-0084 and ADR-0085; the count of `enforcement` values and of
  `explicit_allowances` in Open Packs; the two presets of the `built-in`
  pack.
- **Not read:** most of Charter's 85 decision records, its Java sources,
  its `resolution-model.md` and `composition-and-activation-rules.md`;
  Open Packs' decision records and `kitty-specs`; the issue trackers of
  both (this session has no API access to them).
- **Relayed, not verified:** two interim notes from concurrent sessions (a
  Charter triage and an Open Packs content review) reached this session
  through the dispatcher. They are cited as relayed.
- **Generality is argued, not shown.** No scenario outside software was
  run here either.

## Guidance applied

Wayfinder's [ways of working](../../operations/ways-of-working.md) and
`AGENTS.md`. The two other repositories were only read, so their
contributor rules (routing requests through a CLI, their commit
conventions) did not come into play. No material conflict between their
guidance and Wayfinder's was found; one rule that could be misread is
[noted](./3-decisions-for-the-architect.md#referrals-that-are-not-the-architects).
