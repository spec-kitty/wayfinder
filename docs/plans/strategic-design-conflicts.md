---
title: Strategic design conflicts
description: Where the strategic domain proposal of 2026-11-29 and the existing pages disagree, each stated with both sides and one neutral question for the Architect.
doc_status: draft
updated: 2026-11-29T00:00:00Z
type: Plan
kind: Planning
tags: [strategic-design, conflicts, candidate]
sidebar:
  order: 4
related:
  - ref: context/strategic-domain-proposal
    note: One side of every conflict on this page.
  - ref: context/strategic-domain-design-brief
    note: Asks that conflicts are identified, not silently reconciled.
  - context/founding-sources
  - context/glossary
  - plans/design-sessions
  - plans/architectural-elaboration
  - plans/strategic-design-validation
  - architecture/domain-decomposition
  - architecture/domain-language
  - architecture/contexts/mission-coordination
---

# Strategic design conflicts

> [!NOTE]
> **Not architectural knowledge.** A list of conflicts and tensions between the
> Architect and Kira's [proposal](../context/strategic-domain-proposal.md) of
> 2026-11-29 ("Draft — not ratified") and the pages that existed before it. The
> [assignment](../context/strategic-domain-design-brief.md) asks that each is
> identified and "presented for architectural resolution", not silently
> reconciled. Each entry quotes both sides, says why they differ, and asks one
> question. No entry recommends an answer, except where a founding source or the
> Architect's own instruction settles part of it, which the entry says. The page
> is `draft`.

**Where the quotes come from.** "Before" quotes are from `main` at commit
`25db82e`, before the strategic design pages were added. Some of those pages were
changed in the same change as this one (the README diagram, the founding sources
table); the [recorded facts](#recorded-facts-how-the-material-was-placed) say
which.

## Summary

| ID | Conflict | Settled in part? |
|---|---|---|
| [C-01](#c-01-perspective-names-two-different-triples) | "Perspective" names two different triples | No |
| [C-02](#c-02-the-shape-of-the-elaboration-model) | The shape of the elaboration model | Source used, yes; details, no |
| [C-03](#c-03-what-the-current-priority-is) | What the current priority is | No |
| [C-04](#c-04-the-readme-is-founding-source-1) | The README is founding source 1 | Edit instructed, yes; standing, no |
| [C-05](#c-05-the-standing-of-the-proposal) | The standing of the proposal | No |
| [C-06](#c-06-allocation-already-has-a-meaning) | "Allocation" already has a meaning | No |
| [C-07](#c-07-to-what-expectations-are-allocated) | To what expectations are allocated | No |
| [C-08](#c-08-governance-and-work-definition-both-mapped-to-charter) | Governance and work definition both mapped to Charter | No |
| [C-09](#c-09-what-the-canvas-owns-against-the-mission-engine-row) | What the canvas owns, against the Mission Engine row | No |
| [C-10](#c-10-candidate-guarantees-and-the-registers) | Candidate guarantees and the registers | No |
| [C-11](#c-11-concept-names-against-the-glossary) | Concept names against the glossary | No |
| [C-12](#c-12-the-glossary-defines-a-mission-through-the-system) | The glossary defines a Mission through the system | No |
| [C-13](#c-13-adr-0002-would-ratify-seven-responsibilities) | ADR-0002 would ratify seven responsibilities | No |
| [C-14](#c-14-decision-entries-for-the-new-steps) | Decision entries for the new steps | No |
| [C-15](#c-15-the-generic-capability-domains-are-unmapped) | The generic capability domains are unmapped | No |
| [C-16](#c-16-three-names-for-the-coordination-concern) | Three names for the coordination concern | No |
| [C-17](#c-17-where-the-domain-decomposition-sits) | Where the domain decomposition sits | No |
| [C-18](#c-18-elaboration-inputs-are-grouped-by-five-steps) | Elaboration inputs are grouped by five steps | No |
| [C-19](#c-19-candidate-domain-responsibilities) | "Candidate domain responsibilities" | No |
| [C-20](#c-20-mission-outcomes-and-outcome) | "Mission outcomes" and "Outcome" | No |
| [C-21](#c-21-mission-instance-and-mission) | "Mission instance" and "Mission" | No |
| [C-22](#c-22-domain-and-subdomain-inside-the-proposal) | "Domain" and "subdomain" inside the proposal | No |
| [C-23](#c-23-one-concept-several-names-for-a-pending-transition) | Several names for a pending transition | No |
| [C-24](#c-24-the-proposals-two-tables-list-different-concepts) | The proposal's two tables list different concepts | No |
| [C-25](#c-25-lifecycle-state-ownership) | Lifecycle state ownership | No |

25 conflicts. C-01 to C-19 come from the squad's structure analysis; C-20 to
C-24 from its language analysis and agenda; C-25 from the independent review of
the branch. The [design sessions](./design-sessions.md)
point to the entries that bear on a question.

## Conflicts

### C-01 "Perspective" names two different triples

- **Existing.** Accepted [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
  §4: a page's opening note states its perspective, one of "Approved current
  architecture", "Intended architecture", "Observed implementation". The
  [docs index](../README.md) has a table headed "Perspective | Meaning | Where".
- **Proposal** §1: "Distinguish three traceable perspectives without imposing a
  one-to-one relationship: Domain decomposition (problem space) … Bounded contexts
  (semantic boundaries) … Logical architecture (solution space)". **Assignment**,
  "Architectural direction": "Distinguish three architectural perspectives", and
  "These perspectives must be traceable to one another but need not correspond
  one-to-one." Both of the Architect's records of 2026-11-29 use the word.
- **Why they differ.** ADR-0001 uses the word for the standing of a page; the
  proposal uses it for a modelling view. Both count three. A new page says
  "Perspective: intended architecture" and then discusses "three perspectives".
  The new pages keep "perspectives" in headings and glossary entries that
  transcribe the proposal, and call the three "views" only in their own
  connective prose, citing this entry.
- **Question.** What are the proposal's three called in this tree, given that
  accepted ADR-0001 §4 holds "perspective"?

### C-02 The shape of the elaboration model

- **Existing.** [Rulings](../context/architect-rulings-2026-11-29.md) §4 and the
  README, earlier the same day: five steps, "Mission definition … Coordination
  semantics … Execution and outcomes … Responsibility allocation: ownership and
  boundary contracts … Architectural assurance". The plans page drew the rulings'
  extended diagram: a node "Architectural principles / Quality attributes /
  Established invariants" with dashed guidance to every step, and one feedback edge
  to Mission definition.
- **Proposal** §7: seven steps. It adds "Domain decomposition" first and "Context
  boundaries" (fed by domain decomposition, coordination semantics and execution
  and outcomes); it relabels the allocation step "Logical architecture and
  contracts"; its feedback edges go to domain decomposition and coordination
  semantics; it states the guidance in prose.
- **Settled.** The assignment says "Use the supplied Mermaid source" for the site
  and the README. The supplied source is used exactly
  ([architectural elaboration](./architectural-elaboration.md)).
- **Question.** Are three details intended: (a) the guidance node no longer drawn;
  (b) the subtitle "Ownership and boundary contracts" changed to "Logical
  architecture and contracts"; (c) no "Refine" edge to Mission definition?

### C-03 What the current priority is

- **Existing.** [Rulings](../context/architect-rulings-2026-11-29.md) §4:
  "Prioritise the resolution of the founding source ambiguity and the elaboration
  of coordination semantics." The plans page: "The current priority is
  coordination semantics."
- **Proposal** §8: "Begin the design discussion with: What exactly is a Mission,
  independently of the system that coordinates it?" §7 puts domain decomposition
  first.
- **Why they differ.** A new first step now comes before the step that was the
  priority. The plans page keeps its sentence and points here.
- **Question.** Does the priority stay with coordination semantics, move to domain
  decomposition, or name both in a stated order?

### C-04 The README is founding source 1

- **Existing.** [Founding sources](../context/founding-sources.md), row 1:
  "Repository README"; "A source record carries intent. It is kept as given and is
  not edited to follow later decisions."
- **Assignment** item 4: "Incorporate the revised architectural elaboration
  diagram into the documentation site and repository README."
- **Settled.** The edit is the Architect's explicit instruction, as the rulings'
  edit of the README was. It is made.
- **Question.** Does an edit to the README change the founding direction (it now
  names domain decomposition and context boundaries as elaboration steps), and
  should the founding sources table pin the README to a revision?

### C-05 The standing of the proposal

- **Existing.** [Founding sources](../context/founding-sources.md), before this
  change: "it means the four records below and nothing else"; "The set is finite";
  "A new source joins it only when the Architect supplies or names it and it is
  committed here as a source record, with this table updated in the same change."
  ADR-0002 and [open decisions](./open-decisions.md) count "the four" records.
- **Assignment:** the proposal "extends the founding architectural direction";
  "These are architectural proposals, not ratified decisions." **Proposal:**
  "Draft — not ratified", by the Architect and Kira.
- **Context.** The [dossier](../context/inception-dossier.md), founding source
  2, also came from discussions with Kira; it is a founding source because the
  owner selected it as the baseline. No such act is recorded for the proposal.
- **Why they differ.** The Architect supplied the proposal, which is one condition
  for joining, but has not said whether it is a founding source, a source of
  another kind, or input only. It is committed as a source record and listed under "Later
  records supplied by the Architect", outside the founding table (see the
  recorded facts).
- **Question.** Does the proposal join the founding set (every "four" changes), a
  separate category such as design sources, or neither; and does Kira's
  co-authorship need recording as the dossier records it?

### C-06 "Allocation" already has a meaning

- **Existing.** [README](https://github.com/spec-kitty/wayfinder/blob/main/README.md):
  "Responsibility allocation: the architectural expectations assigned to individual
  components." [D-05](./open-decisions.md#d-05-allocation-and-verification-bindings):
  how an expectation is allocated to a component. The [architecture
  index](../architecture/README.md) diagram: acceptance scenarios to
  "Responsibility allocation" to verification evidence.
- **Proposal** §6: `responsibility-allocation.md`, "Domain-to-solution
  traceability"; §7 step "Responsibility allocation / Logical architecture and
  contracts".
- **Why they differ.** Three things are "allocated": domains to responsibilities,
  expectations to components, ownership and contracts to responsibilities. The
  assignment wants the mapping shown "as illustrative, not as an approved
  allocation". The page is named
  [domain-responsibility-mapping](../architecture/domain-responsibility-mapping.md),
  the heading of proposal §4.
- **Question.** Which sense does "responsibility allocation" keep, and is the
  mapping page named "allocation" or "mapping"?

### C-07 To what expectations are allocated

- **Existing.** [Dossier 02](../context/inception-dossier.md#02-vision-and-design-principles):
  Wayfinder "allocates expectations across bounded contexts"; dossier 07:
  invariants allocated "to responsible bounded contexts".
  [Invariants](../architecture/invariants.md): "'Upheld by' names the logical
  responsibilities".
- **Proposal** §1: "The seven logical responsibilities are not automatically seven
  bounded contexts."
- **Why they differ.** The dossier wrote "bounded contexts" where the register uses
  logical responsibilities; with the proposal the two are no longer the same.
  [Elaboration inputs](./elaboration-inputs.md#4-responsibility-allocation) already
  notes "How the three differ is not stated."
- **Question.** Are invariants and scenarios upheld by logical responsibilities,
  bounded contexts or components, and does the answer differ per register?

### C-08 Governance and work definition both mapped to Charter

- **Existing.** [Logical architecture](../architecture/logical-architecture.md):
  Charter "Defines the applicable governance, doctrine, mission types, lifecycle
  definitions, guards and executable assets." [INV-12](../architecture/invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step):
  humans hold authority over objectives, governance, delegation and architectural
  decisions.
- **Proposal** §3: "Governance and work definition are distinct concerns but may
  legitimately share a coherent model in Charter." Governance concepts: "Authority,
  policy, guard, delegation". §4 maps governance to Charter and to the Mission
  Engine.
- **Why they differ.** The Charter row already holds both concerns, so the mapping
  agrees with it. Open: what "share a coherent model" means as a boundary claim,
  and where "Authority" as a governance concept sits, since Human in Charge places
  authority with humans.
- **Question.** Is "may share a coherent model in Charter" a candidate boundary to
  record as open; does "Authority" mean human authority, governance authority or
  both; and is "delegation" one concept across two domains?

### C-09 What the canvas owns, against the Mission Engine row

- **Existing.** [Logical architecture](../architecture/logical-architecture.md),
  Mission Engine: "evaluates progression and fulfilment"; it does not own "The
  authoritative record of progression". [Glossary](../context/glossary.md#coordination):
  "Progression: The authoritative sequence of a Mission's transitions, recorded in
  the event model."
- **Proposal** §5: Mission Coordination owns "Mission instance, lifecycle state,
  transition, pending transition, progression, child mission"; its boundary
  verification is "Introduce an entirely new mission type without modifying the
  Mission Engine."
- **Why they differ.** The canvas speaks of whose model defines "progression"; the
  logical page speaks of who holds its record. No page states the difference. The
  canvas does not list "fulfilment", which the engine evaluates. A context verifies
  itself against a component's name.
- **Question.** Does "owned concept" mean the meaning, the record or both; is
  fulfilment owned by Mission Coordination; and is Mission Coordination the context
  for the work coordination subdomain, the semantic boundary of the Mission Engine,
  or neither yet?

### C-10 Candidate guarantees and the registers

- **Existing.** [Architecture index](../architecture/README.md): "One page holds
  each kind; others link to it." [Invariants](../architecture/invariants.md) are
  not derived from code, and the 41 inferred guarantees are not imported.
- **Proposal** §5: "Candidate guarantees: Domain-independent progression;
  governing lifecycle respected; recoverable mission state; consistent transition
  decisions; no competing progression authority."
- **Why they differ.** A canvas that lists guarantees is a second place where
  guarantees are stated. The proposal relates them to no register entry, and no
  page says how a candidate guarantee becomes an invariant
  ([D-04](./open-decisions.md#d-04-ratification-of-expectations) covers who
  ratifies a cross-component guarantee).
- **Question.** Do canvas guarantees stay on the canvas, link to INV entries, or
  become INV candidates; how does a candidate guarantee become an invariant; and is
  "guarantee" a term to define?

### C-11 Concept names against the glossary

- **Existing.** The [glossary](../context/glossary.md) has no entry for task,
  activity, deliverable, participant, assignment, impediment, observation,
  progress, objective, artefact, resource, context, reference, state or dependency.
  It has "Work package: A unit of work inside a Mission", which the proposal does
  not name. Logical architecture uses "deliverables" for shippable units and
  "participants" for responsibilities.
- **Proposal** §3 names all of them as primary concepts.
- **Why they differ.** The proposal brings domain vocabulary; the glossary was
  written in solution vocabulary. The
  [domain language](../architecture/domain-language.md) page lists them as named,
  not defined.
- **Question.** How do task and activity relate to work package; which sense of
  "participant" and "deliverable" is the domain's; and are new terms defined only
  after the design sessions?

### C-12 The glossary defines a Mission through the system

- **Existing.** [Glossary](../context/glossary.md#coordination): "Mission: The
  domain object of coordination: an intent pursued under an applicable Mission
  definition." Mission definition is "as determined by Charter"; a lifecycle is
  what "the Mission Engine interprets".
- **Proposal** §8: "What exactly is a Mission, independently of the system that
  coordinates it?"
- **Why they differ.** The opening question asks for a definition free of Charter
  and the engine; the current one names both. "Intent" and the canvas's "shared
  objective" may or may not be one thing.
- **Question.** Does the glossary keep solution-level definitions and gain
  domain-level ones beside them, or is each rewritten after the session?

### C-13 ADR-0002 would ratify seven responsibilities

- **Existing.** [ADR-0002](../adr/0002-founding-logical-architecture.md)
  (Proposed): "Seven logical responsibilities … They are logical boundaries, not
  packages, repositories or deployment units." README: "System boundaries: logical
  responsibilities, bounded contexts, and their relationships."
- **Proposal** §1: not "automatically seven bounded contexts"; "A domain is not
  necessarily a component, repository or deployable service."
- **Why they differ.** Consistent in substance, but ADR-0002 is silent on bounded
  contexts and domains. The seven are preserved unchanged.
- **Question.** Should ADR-0002 also say that responsibilities are not bounded
  contexts, or is that a separate decision; and does the decomposition, once
  agreed, need an ADR of its own?

### C-14 Decision entries for the new steps

- **Existing.** [D-11](./open-decisions.md#d-11-packaging-and-deployment): "How the
  seven logical responsibilities are packaged and deployed, decided after the
  logical design." The plans page mapped the allocation step to D-05 and D-11.
- **Proposal:** no step for packaging; mapping arrows are "not runtime
  dependencies or data ownership". Its two new steps have no D-entry.
- **Why they differ.** Compatible, but a mapping or a canvas may be read as a
  packaging or allocation decision.
- **Question.** Do D-05 and D-11 stay on "Responsibility allocation", and do domain
  decomposition and context boundaries get decision entries or stay as open
  questions on their pages?

### C-15 The generic capability domains are unmapped

- **Existing.** [Logical architecture](../architecture/logical-architecture.md):
  Workspace Infrastructure covers persistence, isolation, versioning and
  integration; Events, communication contracts; Execution Providers, delegated work.
- **Proposal** §2 lists four generic capability domains (information persistence,
  message transport, version management, execution infrastructure); §4's diagram
  maps only the six others.
- **Why they differ.** The overlap is visible by name and not drawn.
- **Question.** Are the generic capability domains left out of the mapping on
  purpose?

### C-16 Three names for the coordination concern

- **Existing.** "Mission Engine" (a logical responsibility); "Mission" (the domain
  object).
- **Proposal:** "Work coordination" (a candidate domain) and "Mission
  Coordination" (a candidate context), whose purpose is "without prescribing the
  nature of their work".
- **Why they differ.** Distinct views are the proposal's point, but no page says
  which context addresses which subdomain.
- **Question.** Is the context-to-subdomain relation recorded on each canvas, or
  left to the context map?

### C-17 Where the domain decomposition sits

- **Existing.** Doc Kitty: `context/` holds "domain vocabulary"; "Architecture
  describes the present."
- **Proposal** §6: `docs/architecture/domain-decomposition.md`.
- **Why they differ.** Problem-space knowledge is arguably Context; strategic
  design is arguably Architecture. The repository already keeps intended
  architecture under `architecture/` with an opening note. The page follows the
  proposal.
- **Question.** Is that placement right, or does the decomposition belong in
  Context beside the vision?

### C-18 Elaboration inputs are grouped by five steps

- **Existing.** [Elaboration inputs](./elaboration-inputs.md): "grouped by its five
  steps", headings "1. Mission definition" to "5. Architectural assurance"; other
  pages link to those anchors.
- **Proposal** §7: seven steps.
- **Why they differ.** Regrouping would break anchors and re-sort a review record.
  The page is unchanged.
- **Question.** Keep the five groups, and say so, or regroup by seven?

### C-19 "Candidate domain responsibilities"

- **Existing.** [Logical architecture](../architecture/logical-architecture.md):
  "The seven responsibilities".
- **Proposal** §3 heading: "Candidate domain responsibilities".
- **Why they differ.** "Responsibility" now names a domain's concern and a logical
  component.
- **Question.** Is the §3 heading kept as given, or renamed?

### C-20 "Mission outcomes" and "Outcome"

- **Existing.** [Glossary](../context/glossary.md#execution): "Outcome: A
  correlated report of an execution, with origin and attribution. An outcome is
  evidence, not authority to advance state." Evidence includes "child Mission
  outcomes". [Elaboration inputs](./elaboration-inputs.md#2-coordination-semantics)
  notes a second sense, fulfilled versus unfulfilled.
- **Proposal** §5: "Mission outcomes" is an outbound message of Mission
  Coordination.
- **Why they differ.** An execution report comes in to coordination; a Mission
  outcome goes out of it. One word, at least two meanings.
- **Question.** Is a "Mission outcome" an execution report, a fulfilment verdict,
  or a deliverable, and which word names each?

### C-21 "Mission instance" and "Mission"

- **Existing.** The [glossary](../context/glossary.md#coordination) has Mission,
  Mission type and Mission definition. "Instance" appears on no page.
- **Proposal** §5: Mission Coordination owns "Mission instance".
- **Why they differ.** "Mission instance" suggests that "Mission" alone means
  something else, perhaps the definition or the type, which the glossary does not
  say.
- **Question.** Is "Mission instance" a term of its own, or is "Mission" already
  the running thing?

### C-22 "Domain" and "subdomain" inside the proposal

- **Proposal** §2: the column is "Candidate domain". §3: "These are candidate
  subdomains, not established bounded contexts." The same ten or six rows carry
  both words. "Domain" also names the overarching domain, an application domain
  ("software development is an application domain") and the canvas field "Domain
  role". [INV-01](../architecture/invariants.md#inv-01-the-engine-holds-no-domain-knowledge),
  "The engine holds no domain knowledge", uses the application sense, while the
  proposal classifies Mission Coordination as a Core domain.
- **Why they differ.** The proposal uses both words for one set of rows. The new
  pages quote each as given.
- **Question.** Are the rows domains or subdomains, and does "domain" keep its
  sense of application domain beside them?

### C-23 One concept, several names for a pending transition

- **Existing.** [Glossary](../context/glossary.md#coordination): "Pending
  transition execution: A requested transition whose required actions or evidence
  are not yet complete." [Acceptance scenarios](../architecture/acceptance-scenarios.md),
  note on AS-04: "A pending execution".
- **Proposal** §5: "pending transition" (owned concepts) and "pending execution
  semantics" (open design questions).
- **Why they differ.** Probably one concept with three names; the proposal does
  not say.
- **Question.** Which name does the concept keep?

### C-24 The proposal's two tables list different concepts

- **Proposal** §2 concerns and §3 primary concepts differ for every domain. For
  example, work coordination: "Progression, dependencies, delegation" against
  "Mission, state, transition, dependency"; governance: "Authority, constraints,
  permissions" against "Authority, policy, guard, delegation"; operational
  awareness: "intervention" against "impediment, observation". "Delegation" sits in
  two domains.
- **Existing.** No page decides it. The
  [domain language](../architecture/domain-language.md) page lists the concepts by
  candidate domain and notes that the two tables differ.
- **Why they differ.** Not stated. The canvas then adds "Authorised
  interventions", a concept table 3 does not list.
- **Question.** Is each domain's membership the union of the two lists, one of
  them, or still to be decided?

### C-25 Lifecycle state ownership

- **Existing.** [Glossary](../context/glossary.md#coordination): "Lifecycle: A
  configuration-defined state machine that the Mission Engine interprets. State
  names and phases belong to the definition, never to the engine."
  [Logical architecture](../architecture/logical-architecture.md), Mission Engine,
  "Does not own": "Domain knowledge: mission types, state names, phases or a fixed
  hierarchy."
- **Proposal** §5: Mission Coordination owns "Mission instance, lifecycle state,
  transition, pending transition, progression, child mission".
- **Why they differ.** The glossary and the Mission Engine row place state names
  with the definition. The canvas lists "lifecycle state" as a concept the
  coordination context owns. "State" may mean a state a definition declares or
  the state a running Mission is in; neither side says which. C-09 covers
  "progression" only. Design session question
  [2.3](./design-sessions.md#session-2-lifecycle-definitions) asks the same.
- **Question.** Does the canvas own the declared states, the current state of a
  running Mission, or both?

---

## Recorded facts: how the material was placed

These are not conflicts. They are decisions the coordinator of the squad took to
place the material, recorded here so that the Architect can overrule any of them.

1. **Two source records.** The proposal and the assignment are committed verbatim
   as the source records
   [strategic domain decomposition proposal](../context/strategic-domain-proposal.md)
   and [strategic domain design brief](../context/strategic-domain-design-brief.md);
   only heading levels and code fences may differ, and each page says so. Both
   were supplied by the Architect. The
   [founding sources](../context/founding-sources.md) page lists them as records 5
   and 6 under "Later records supplied by the Architect", outside the founding
   table, the proposal as "draft, not ratified", the brief as an assignment. Whether
   the proposal is a founding source or a design proposal stays open (C-05); no
   page claims it as founding intent. No PDF is committed.
2. **Two renames.** The proposal's `responsibility-allocation.md` is
   `domain-responsibility-mapping.md`, because "allocation" already means something
   else here (C-06). Its `_canvas-template.md` is `contexts/template.md`, because a
   leading underscore hides nothing in Doc Kitty 0.7.1. A domain-language page is
   created, as the assignment asks, and holds no definitions: definitions live only
   in the glossary.
3. **The README diagram drawn in place of the earlier one.** The
   [README](https://github.com/spec-kitty/wayfinder/blob/main/README.md) and
   [architectural elaboration](./architectural-elaboration.md) draw the seven-step
   model of proposal §7, from the supplied Mermaid source used exactly, in place
   of the five-step model of the rulings §4. The README is a founding source; the
   edit is made on the Architect's explicit instruction (assignment item 4).
   Whether the seven-step model supersedes the earlier ruling is for the Architect. The README's surrounding prose is kept, with the
   proposal's sentence "Assurance informs earlier design; it is not postponed until
   the end." added (C-02, C-04).
