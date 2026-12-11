---
title: Operation Untangled Kitty and OCDD
description: The design of 11 December on Undertakings, coordination arrangements and Work Packages is formalised, and OCDD is introduced as Wayfinder's principal methodology.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Changelog
kind: Changelog
tags: [untangled-kitty, ocdd, methodology, undertaking, operational-coordination]
related:
  - context/architect-direction-2026-12-11-untangled-kitty
  - context/architect-direction-2026-12-11-ocdd
  - context/methodology
  - architecture/domain/untangled-kitty-reconciliation
---

# 2026-12-11 — Operation Untangled Kitty and OCDD

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every page touched is a draft. No address changes.

The Architect's
[commission of 11 December 2026](../context/architect-direction-2026-12-11-untangled-kitty.md)
asks Wayfinder to formalise and critically review the design on operational
coordination, contextual governance, work execution and accountability. A
[supplementary commission](../context/architect-direction-2026-12-11-ocdd.md)
approves Objective & Collaboration-Driven Development (OCDD) as the
principal methodology of Wayfinder.

## The Architect's direction

Two things are approved direction, in the commissions' own words:

- "The introduction of Undertaking and the separation between undertaking
  identity and coordination arrangement are explicitly approved
  architectural directions."
- "The Architect approves Objective & Collaboration-Driven Development
  (OCDD) as the principal methodology of Wayfinder."

Approved direction guides the work. It does not approve a page: every page
named here is a draft until the approval act of
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).

## Added

Source records, kept as given:

- [Operation Untangled Kitty commission](../context/architect-direction-2026-12-11-untangled-kitty.md),
  in full, with the two diagrams that came with it.
- [Untangled Kitty architectural design debrief](../context/design-debrief-2026-12-11-untangled-kitty.md),
  transcribed from the attached PDF, with its fourteen figures redrawn.
- [Untangled Kitty supplementary commission on OCDD](../context/architect-direction-2026-12-11-ocdd.md).
- [OCDD methodology debrief](../context/design-debrief-2026-12-11-ocdd.md),
  transcribed from the attached PDF, with its three diagrams redrawn.

Methodology:

- [Objective & Collaboration-Driven Development (OCDD)](../context/methodology.md):
  definition, principles, relationship to other approaches and to the
  architecture, Wayfinder's two purposes, the initiatives and the possible
  convergence, and limitations.
- [OCDD in practice](../context/methodology-in-practice.md): six scenarios,
  the application to Wayfinder itself and a critical challenge.

Architecture, beside the domain pages of 7 December:

- [Untangled Kitty reconciliation](../architecture/domain/untangled-kitty-reconciliation.md):
  the hub, the register of differences from the existing pages, scenario
  coverage and the questions for the Architect.
- [Undertakings and coordination arrangements](../architecture/domain/undertakings-and-coordination.md).
- [Governance of the operational context](../architecture/domain/contextual-governance.md).
- [Work Packages, attempts and execution arrangements](../architecture/domain/work-packages-and-execution.md).
- [Proportionate traceability, decisions and operational history](../architecture/domain/decisions-and-operational-history.md).
- [Placement, incorporation and independent lifetimes](../architecture/domain/placement-and-lifetimes.md).
- [Capability and collaboration views](../architecture/domain/capability-and-collaboration-views.md).
- [Coordination scenarios and behavioural view](../architecture/domain/coordination-scenarios.md).
- [Critical review](../architecture/domain/untangled-kitty-critical-review.md):
  four specialised reviewers on the commission's thirteen points, with
  their disagreements kept.

## Changed

- The repository README and the [knowledge base index](../README.md)
  introduce OCDD and Wayfinder's two purposes.
- The [glossary](../context/glossary.md) gains the terms of 11 December.
  Mission is refined: Undertaking now names the committed pursuit of an
  Objective, and the wording confirmed on 7 December stays in the entry,
  dated.
- The domain pages that the design touches carry a dated note pointing to
  the new pages. The page on operational coordination also gains two dated
  sentences, and the questions page a section pointing to the new
  questions. Nothing earlier is reworded; the reconciliation lists each
  difference.
- [Distinctions to preserve](../handbook/distinctions.md), the
  [open decisions](../plans/open-decisions.md) and the
  [vision](../context/vision.md) each carry a dated pointer.
- The site navigation, the Context hub, the source record registry and the
  architecture hubs list the new pages.

## Two rounds

The commission reached the session as pasted text that was cut off at the
start of section 14, twice. The first round of pages was written from
sections 1 to 13 and the debriefs, reviewed and corrected. The Architect
then supplied the full text. A second round took up sections 14 to 21:
placement was rebased on the Architect's own text, the nine scenarios and
the capability, collaboration and behavioural views were added, and the
design was challenged by specialised reviewers as section 17 asks.

## How it was made, and what review found

A coordinating agent session received the commissions and recorded them. It
wrote a common brief and gave each page to a separate writer session. A
further session folded the writers' reported differences and questions into
the reconciliation, and another applied the dated additions to the existing
pages.

Two reviewer sessions then checked the pages against the sources: one the
architecture pages, one the methodology pages and entry points. The
reviewers wrote none of the pages. They were started by the same
coordinating session, used the same kind of agent and read the same
sources, so the review is separate, not independent in a stronger sense.
No person reviewed the pages before the pull request.

The review of the methodology pages found no fabricated quotation among
those it checked. It found, and the pages were corrected for: three
sentences of the debrief attributed to initiatives where the debrief speaks
of advisers; the debriefs recorded with the Architect as author, where an
adviser wrote them; a statement in the register that the vision page had
been noted when it had not; open questions kept in three places; and
several unsupported remarks.

The review of the architecture pages compared the debrief transcription
with the PDF and checked the quotations mechanically; it found none
fabricated. It found, and the pages were corrected for: a reading of the
collaboration catalogue written onto an existing page as if it were the
Architect's direction; an open point described as settled; a sentence of
the commission on independent lifetimes that no page had quoted; register
rows that did not say which edits had been applied; and an earlier glossary
sentence that had been altered instead of added to. It also raised three
objections that the pages had not: an Undertaking has no stated criterion
of identity; the pages say no concept is a record while listing guarantees
that need something durable; and the claim that Work Packages mean the same
under every arrangement was restated, not tested. These are now questions
`UK-53` to `UK-55` in the
[reconciliation](../architecture/domain/untangled-kitty-reconciliation.md).
Both review reports are on the pull request.

## The critical review of the design

Commission section 17 asks for specialised reviewers to challenge the
design itself. Four reviewer sessions each took one lens: domain
modelling; governance, authority and accountability; practice outside
software; and operational guarantees and research evidence. They were
started by the same coordinating session, and no person was among them.
The [critical review](../architecture/domain/untangled-kitty-critical-review.md)
reports their verdicts on the commission's thirteen points and keeps their
disagreements.

Among what they found: two of the four say the distinction between Mission
and Governed Operation does not hold as drawn; accountability has no
stated holder above the Work Package; the eight semantic invariants say
what must not be inferred and bind no one to act; and one responsible
actor per allocation does not fit jointly held or self-selected work. The
design pages are not changed in response. The challenges stand as
questions for the Architect in the
[reconciliation](../architecture/domain/untangled-kitty-reconciliation.md).

## Not done

- No assessment of existing repositories. Operation Hidden Treasure is held
  until the Architect has reviewed these pages.
- No state machine, event catalogue, entity, service or lifecycle is
  introduced.
- Source records, research reports, decision records and approved pages
  are not edited.
- The Switchyard findings, the full user journeys (UJ01 to UJ17), the
  design desiderata (D01 to D27) and the semantic invariants (I01 to I08)
  are not in Wayfinder. The commission asks to preserve their acceptance
  criteria "where available"; the pages use the summaries the debrief
  gives and say so.
