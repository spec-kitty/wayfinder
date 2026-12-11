---
okf_version: "0.2"
title: Plans
description: Intended evolution of the Spec Kitty architecture and the architectural decisions it still needs.
doc_status: draft
updated: 2026-12-08T00:00:00Z
type: Plan
kind: Hub
agent:
  priority: 0.8
---

# Plans

*Plan.*

Plans describe the future: what the ecosystem works on first, in what order,
and which architectural questions are still open.
[Architecture](../architecture/) describes the design; [ADRs](../adr/) record
decisions. The site's sidebar follows this page's four groups, in the same
order. A page that belongs to one group and is mentioned under another is in
the sidebar once.

## Direction and order of work

- [Strategic direction](./strategic-direction.md): the Architect's direction
  of 2026-12-01. Charter stability first, capability maturity before automated
  composition, integration as a near-term objective.
- [Roadmap](./roadmap.md): the order of work that follows. Charter usable on
  its own, a manual composition experiment, a first automated integration,
  with elaboration continuing throughout.
- [Dependencies for Charter stability and initial integration](./charter-integration-dependencies.md):
  what is known that bears on those objectives, what obstructs them, what is
  deferred, and where the Architect's involvement is needed.
- [Composition experiment](./composition-experiment.md): the plan for a
  manual experiment. A real undertaking, preferably not software, is done
  with guidance from Charter and coordinated by any suitable means.
- [Architectural elaboration](./architectural-elaboration.md): the seven-step
  model of design dependencies and priorities, and where each step lives
  today.
- [Research programme and hypotheses](./research-programme.md): the bodies of
  research, the mechanisms and candidate causal models they investigate, the
  evidence discipline, and the intervention horizons U0 to U4. Evidence and
  hypotheses, not guidance. Added 2026-12-08.

## Open questions

There is one worklist. The other pages here are older material for design
sessions. They decide nothing, and an entry on them that is still open is
on the worklist.

- [Open decisions](./open-decisions.md): the consequential architectural
  decisions not yet taken, grouped by whether they are needed before
  solution design, can wait for it or are left to it, with what was settled
  earlier. This is the list of record for what is undecided. It replaces
  the earlier registers (D-01 to D-16, the questions DA-01 onwards on the
  domain architecture, and the worklist of 11 December 2026), which are
  kept in the
  [record of the reconciliation](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md).
- [Design session companion](./design-sessions.md), **sessions 1 to 7**: the
  questions to challenge an emerging model against, grouped by design
  session. Written for the design of 29 November 2026.
- [Discussion agenda](./discussion-agenda.md), **C1 to C8** (no hyphen):
  eight design conversations drawn from the questions the Operation Rosetta
  research raised.
- [Strategic design rulings and remaining uncertainties](./strategic-design-conflicts.md),
  **C-01 to C-25** (with a hyphen): the Architect's rulings on conflicts found
  in the strategic design proposal, and the nine conflicts that stay open.
- [Charter composition: questions and alternative approaches](./charter-composition/questions-and-approaches.md),
  **CQ-1 to CQ-26**: design-session material on preference-driven Charter
  composition, with three alternative approaches. It is part of the
  [charter composition](./charter-composition/README.md) material and decides
  nothing.

"C5" and "C-05" are different things. C5 is the agenda conversation about
governance over time. C-05 is a ruling about how design proposals are kept
apart from founding source records.

## Charter composition

- [Preference-driven Charter composition](./charter-composition/README.md):
  design-session material on the composition proposal, in ten pages with their own reading order. It decides nothing.

## Records of how these pages were made

- [Strategic design validation](./strategic-design-validation.md): a record
  of how the strategic design pages were checked against their sources. Read
  it only to verify a transcription.
- [Elaboration inputs](./elaboration-inputs.md): observations from the
  inception review about design not yet done. Read an entry when you work on
  the topic it concerns; the grouping follows an older five-step model.

The [inception dossier](../context/inception-dossier.md#10-two-independent-development-tracks)
gave an earlier provisional sequence for successor development. It is kept as
a historical record; the [roadmap](./roadmap.md) follows the Architect's later
direction and says how the two relate.
