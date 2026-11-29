---
title: Strategic design validation
description: What was transcribed verbatim, what was adapted for the documentation convention, what remains unresolved, and what was and was not checked for the strategic design pages.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Plan
kind: Planning
tags: [strategic-design, validation, candidate]
sidebar:
  order: 6
related:
  - ref: context/strategic-domain-design-brief
    note: Deliverable 8 and "Validation and delivery" ask for this report.
  - context/strategic-domain-proposal
  - plans/strategic-design-conflicts
  - plans/design-sessions
  - plans/architectural-elaboration
  - architecture/contexts
---

# Strategic design validation

> [!NOTE]
> **Not architectural knowledge.** The validation report that item 8 of the
> [assignment](../context/strategic-domain-design-brief.md) asks for. It records
> how the strategic design pages were made and checked. It approves nothing, and
> every page it names stays `draft` until approved under
> [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md).

## Transcribed verbatim

| Source | Where it is | How it was checked |
|---|---|---|
| The [proposal](../context/strategic-domain-proposal.md), whole | Source record | Every non-blank line of the supplied proposal, with heading markers removed, was found in order in the page: 134 of 134. The page adds only its frontmatter, title and opening note. |
| The [assignment](../context/strategic-domain-design-brief.md), whole | Source record | The same check: 111 of 111 lines found in order. |
| Proposal section 7, the elaboration diagram | [README](https://github.com/spec-kitty/wayfinder/blob/main/README.md) (first diagram) and [architectural elaboration](./architectural-elaboration.md) | The Mermaid source was compared byte for byte with the proposal's: identical in both places. |
| Proposal section 4, the mapping diagram | [Domain-to-responsibility mapping](../architecture/domain-responsibility-mapping.md) | Byte for byte: identical. |
| Proposal sections 1 to 3 | [Strategic domain decomposition](../architecture/domain-decomposition.md) | Quoted as block quotes, word for word; the prose around them is the page's own. |
| Proposal section 5, the Mission Coordination example | [Mission Coordination canvas](../architecture/contexts/mission-coordination.md) | Field by field against the proposal. Wording kept; the exclusions are split into a list with "Does not" repeated; every field the proposal leaves empty says "Not yet stated in the proposal." |

## Adapted for the documentation convention

| Adaptation | Why |
|---|---|
| Heading levels and code fences of the two source records | Doc Kitty pages carry one title; the records' own opening notes say so. |
| `responsibility-allocation.md` named `domain-responsibility-mapping.md` | "Allocation" already means expectations allocated to components here (conflict [C-06](./strategic-design-conflicts.md#c-06-allocation-already-has-a-meaning)). The name is the proposal's section 4 heading. |
| `_canvas-template.md` named `contexts/template.md` | A leading underscore hides nothing in Doc Kitty 0.7.1. |
| A domain-language page that holds no definitions | The assignment asks for domain language; definitions stay only in the [glossary](../context/glossary.md), so there is no competing glossary. |
| The proposal's "perspectives" called "views" in the squad's own prose only | This site already uses "perspective" for a page's standing (ADR-0001 §4). Headings and glossary entries that transcribe the proposal keep its word ([C-01](./strategic-design-conflicts.md#c-01-perspective-names-two-different-triples)). |
| The canvas sections in the order of assignment item 3, with "Purpose and strategic classification" split in two | So that a canvas reads in the order the Architect listed. On wide screens the panels are placed as in the DDD Crew canvas; see [presentation and its limits](../architecture/contexts/README.md#presentation-and-its-limits). |
| The proposal's single inbound and outbound table split into two tables | So that each can be one panel. The proposal names no counterpart; each table says so in its last row. |
| The canvas laid out as panels by a stylesheet | The proposal asks that "visual canvases should derive from the same source rather than introduce parallel authority". The Markdown is the only copy. |
| The seven-step model drawn in place of the five-step model in the README | Assignment item 4. Whether that supersedes the earlier ruling is for the Architect ([C-02](./strategic-design-conflicts.md#c-02-the-shape-of-the-elaboration-model), [C-04](./strategic-design-conflicts.md#c-04-the-readme-is-founding-source-1)). |
| Records 5 and 6 listed outside the founding table | Their standing is open ([C-05](./strategic-design-conflicts.md#c-05-the-standing-of-the-proposal)). |

## Unresolved, for the Architect

The [conflicts page](./strategic-design-conflicts.md) lists **25 conflicts**,
each with both sides quoted and one question. None is answered here. Those that
need an Architect decision before the pages can stop saying "candidate":

- **Standing:** whether the proposal is a founding source (C-05), and whether
  the seven-step model supersedes the rulings' five-step model (C-02, C-04).
- **Words:** what the proposal's three perspectives are called (C-01); what
  "allocation" means (C-06); "Mission instance", "Mission outcome", "pending
  transition", "domain" or "subdomain" (C-20 to C-23).
- **Boundaries:** what the canvas owns against the Mission Engine row and the
  glossary (C-09, C-25); how candidate guarantees relate to the invariants
  (C-10); whether the generic capability domains are left out of the mapping on
  purpose (C-15).
- **Priority:** whether the current priority stays with coordination semantics
  (C-03).

The [design session agenda](./design-sessions.md) holds 45 questions, in the
order the Architect fixed for the first session and the assignment named for the
rest.

## Validated

Run on a local copy of this tree with the Doc Kitty 0.7.1 toolkit, drafts
published, diagrams rendered in the browser.

| Check | Result |
|---|---|
| Frontmatter (`dockitty-validate-frontmatter`) | 41 files valid; one warning that the template's `type: Template` is not what its path suggests, which is intended. |
| Internal references and related refs (`dockitty-check-links`) | 744 references resolve across 41 files. |
| Anchors | Every link with a fragment in the built site was matched against the ids of its target page: 1,118 checked, none broken. |
| ADR index | Regeneration-clean. |
| Site build (`astro build`) | Complete, no errors. |
| Links in the built site (`dockitty-assert-no-broken-links`) | OK. |
| Mermaid in a browser (Playwright, Chromium) | Every diagram renders, with no syntax error: architectural elaboration 1, domain language 2, domain-to-responsibility mapping 1, architecture index 1, the proposal source record 2. No page error. |
| Canvas, template and contexts hub at 1440 px and 390 px, light and dark | Screenshots inspected. At 1440 px the canvas and the template show panels in three columns; at 390 px the panels stack in page order. No horizontal overflow at either width. Both themes are legible. |

## Not validated

- **The README diagram as GitHub renders it.** The Mermaid source is identical to
  the proposal's and renders on this site; GitHub's own renderer was not opened.
- **Pages other than the canvas, the template and the contexts hub at phone
  width.**
- **The published site.** The GitHub Pages deploy was not run; only a local
  build was checked.
- **Screen readers and keyboard use** of the canvas panels.
