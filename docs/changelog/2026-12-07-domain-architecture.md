---
title: Domain architecture elaboration (Operation Cartography)
description: A candidate domain-level view with a page per domain, a collaboration catalogue, the Chain of Accountability correlation, glossary updates and questions.
doc_status: draft
updated: 2026-12-07T00:00:00Z
type: Changelog
kind: Changelog
tags: [domain-architecture, operation-cartography, glossary]
related:
  - architecture/domain
  - context/architect-direction-2026-12-07-operation-cartography
  - context/glossary
---

# 2026-12-07 — Domain architecture elaboration (Operation Cartography)

> [!NOTE]
> **Not architectural knowledge.** A record of what changed. It approves
> nothing. Every new or changed page is `draft`. No accepted ADR, quality
> attribute, invariant or acceptance scenario is changed or added, and no
> question is resolved on the Architect's behalf.

## Added

- **Source record:** the Architect's
  [commission and design handover](../context/architect-direction-2026-12-07-operation-cartography.md),
  with Kira as design contributor, and the candidate structural diagram the
  Architect sent in the same session (capture metadata removed).
- **[Domain architecture](../architecture/domain/README.md)**, a new folder
  under Architecture:
  - the candidate structural view, recreated as editable Mermaid;
  - a [reconciliation](../architecture/domain/reconciliation.md) with the ten
    candidate subdomains of 2026-11-29: retained, refined, relocated and
    unresolved;
  - one breakdown page each for strategic coordination, operational
    coordination, the organisational domain, the Charter domain,
    collaborative execution, work context, operational awareness and the
    generic capabilities, in a common section order;
  - a [collaboration catalogue](../architecture/domain/collaboration-catalogue.md)
    of candidate exchanges `X-01` to `X-35`, each with producer, consumers,
    meaning, kind and certainty;
  - the [Chain of Accountability correlation](../architecture/domain/chain-of-accountability.md),
    with its source attributed and summarised;
  - two [cross-domain scenarios](../architecture/domain/scenarios.md): the
    Charter extraction undertaking and a workplace-safety example;
  - [questions for the Architect](../architecture/domain/questions.md),
    `DA-01` onwards.
- **Source record:** the Architect's
  [architectural clarification](../context/architect-direction-2026-12-07-cartography-clarification.md)
  of the same day, given after the first draft was reported.
- Following the clarification, four further pages in the same folder:
  - [interaction semantics](../architecture/domain/interaction-semantics.md):
    eight principal interactions, each with purpose, inputs and outputs,
    provenance, authority, guarantees, failure semantics and retained
    autonomy;
  - [capabilities and realisations](../architecture/domain/capabilities-and-realisations.md):
    seed capabilities per domain with candidate realisations and an
    illustrative assessment, proposing no new software;
  - [guides, signposts, signals and guards](../architecture/domain/behavioural-influence.md);
  - [complementary perspectives](../architecture/domain/perspectives.md):
    how the pages are prepared for a capability map, event flows, behavioural
    influence and systems thinking.

## Changed

- [Glossary](../context/glossary.md): Goal, Objective, Mission and Fulfilment
  give the wording confirmed on 2026-12-07 and keep the earlier wording; new
  entries Mission Proposal and Commissioning (candidate vocabulary); a new
  section for the domains of the problem space and the Chain of
  Accountability; new entries Guide, Signpost, Signal and Guard under behavioural influence;
  the earlier wording of Guard is kept as an entry for the transition case.
- [Domain architecture hub](../architecture/domain/README.md): a section
  "Domains are not components", from the clarification. The
  [collaboration catalogue](../architecture/domain/collaboration-catalogue.md)
  relates its kinds to the four forms of influence. The
  [Chain of Accountability correlation](../architecture/domain/chain-of-accountability.md)
  records that its quotations were checked and names the source's licence.
- [Domain language](../architecture/domain-language.md): a note pointing to
  the later view, and two rows for words with several senses, "coordination"
  and "goal".
- [Strategic domain decomposition](../architecture/domain-decomposition.md): a
  note pointing to the later view. The ten subdomains are unchanged.
- [Architecture](../architecture/README.md) and [Plans](../plans/README.md)
  indexes, [source records](../context/founding-sources.md) and the
  [context index](../context/README.md): list the new pages.
