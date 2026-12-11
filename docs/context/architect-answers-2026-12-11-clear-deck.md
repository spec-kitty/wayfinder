---
title: Architect's answers to the Clear Deck referral
description: The Architect's four answers of 2026-12-11 on ADR-0005, the Charter half of ADR-0004, the term Governed Operation and the candidate home of custody.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Context
kind: Reference
tags: [rulings, source-record, clear-deck, adr-0005, decision]
authors:
  - The Architect
related:
  - context/founding-sources
  - context/architect-direction-2026-12-11-clear-deck
  - context/architect-disposition-2026-12-11-hidden-treasure
  - adr/0005-problem-space-direction-and-authority-over-meanings
---

# Architect's answers to the Clear Deck referral

On 11 December 2026 the agent session running
[Operation Clear Deck](./architect-direction-2026-12-11-clear-deck.md) put
four questions to the Architect, each with options and a recommendation. The
questions and the option chosen are given below as they were put and
answered. This page is a source record and is not edited to track later
decisions.

## 1. ADR-0005

**Question.** "Clear Deck: your disposition approves four decisions, and
Decision 2 conflicts with part of accepted ADR-0004 (Core adapting to an
Events contract not yet described). I will draft ADR-0005 recording the four
decisions. How should its status and the older records be handled in the
PR?"

**Options offered.**

- *Record as Accepted (Recommended).* "ADR-0005 is marked Accepted, citing
  your disposition and this instruction. ADR-0002 (still only Proposed) is
  withdrawn in its favour. ADR-0004 gets a dated pointer note saying Part A
  is qualified by ADR-0005; its text is otherwise untouched."
- *Keep Proposed for review.*
- *No new ADR.*

**Answer.** "Record as Accepted (Recommended)".

## 2. The Charter half of ADR-0004

**Question.** "ADR-0004 has Core adapt to the intended Charter contract as
well as the Events contract. Your disposition lifts the obligation for an
Events contract that is not sufficiently described. Does the same rule apply
to the Charter contract?"

**Options offered.**

- *Same rule for both (Recommended).*
- *Events only.* "The Charter obligation in ADR-0004 stands as written; only
  the Events half is qualified."
- *Leave on the worklist.*

**Answer.** "Events only".

## 3. The term Governed Operation

**Question.** "The reference currently uses 'Governed Operation' as the name
for directly invoked work; your disposition says 'direct governed
invocation'. The existing tool's 'Op' is matched to 'Governed Operation' by
sound and has none of the shared work semantics. Which term should the
reconciled reference use?"

**Options offered.**

- *Direct governed invocation (Recommended).*
- *Keep Governed Operation.* "Keep it as the arrangement's name alongside
  Mission; define 'direct governed invocation' as what it means."
- *Both, as synonyms.*

**Answer.** "Keep Governed Operation".

## 4. The candidate home of custody

**Question.** "Custody of contributions, continued availability, retirement,
deletion and recovery need a place in the architecture (disposition 3.1)
without necessarily a component. Where should the reconciled reference seat
them, as a candidate?"

**Options offered.**

- *In work context (Recommended).* "Seat them in the existing work-context
  concern, as a candidate, with stated relationships to coordination,
  organisation, execution and awareness. No domain is added. The alternative
  stays on the worklist."
- *Two named concerns.*
- *Unplaced, on the worklist.*

**Answer.** "In work context (Recommended)".

## How the answers were applied

- [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)
  is recorded as accepted; ADR-0002 is withdrawn; ADR-0004 carries a pointer
  note and is otherwise unchanged.
- The qualification of ADR-0004 covers the Events contract only.
- Governed Operation remains the name of the arrangement of direct governed
  invocation.
- Custody is described as a candidate within the work-context concern, and
  the alternative is kept on the
  [worklist](../plans/open-decisions.md#a-home-for-custody-of-results-and-the-operational-record).
