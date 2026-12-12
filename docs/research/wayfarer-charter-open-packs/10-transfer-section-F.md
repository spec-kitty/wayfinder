---
title: "Wayfarer, page 10: transfer section F — architectural alternatives and decision support"
description: "Self-contained transfer of Wayfarer's complete decision support for the consolidated research report: collaboration contracts, assessment, adoption alternatives, thirteen decisions with their status, undertakings and amendments, with a mapping to the sense-making model and the deterministic-boundary direction. Candidate design, not ratified."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, wayfarer, charter, open-packs, transfer, candidate-design]
related:
  - research/wayfarer-charter-open-packs
  - plans/open-decisions
  - architecture/domain/charter-domain
---

# Section F — Architectural alternatives and decision support (Wayfarer)

> [!WARNING]
> **Candidate design and advice by one agent session. Nothing in this
> section is ratified architecture, an authorised decision or a plan.**
> Recommended routes, adoption alternatives and undertakings are
> recommendations only. The single exception is stated in
> [F.1](#f1-direction-received-on-12-december-2026-and-the-status-of-each-decision):
> what the Architect directed on 12 December 2026, which is quoted and not
> interpreted. Statements about existing software are evidence at pinned
> revisions, never intended architecture. Nothing was executed.

## F.0 How to read this section

**Corrected after issue, 12 December 2026.** One relayed observation about
Core, and the cost of adoption alternative AA-6 that rested on it, are
corrected by dated notes in F.2.5 and F.9, section 5. The original text is
left as written.

**What it is.** A self-contained copy of the decision support prepared by
the session "Wayfarer" on Wayfinder branch
`claude/wayfarer-charter-openpacks` (pages 1 to 9 under
`docs/research/wayfarer-charter-open-packs/`), assembled for a reader who
cannot open that branch. It is section F of the consolidated research
transfer asked for in the operator instructions of 12 December 2026,
batch 2, Part 3, section 4. No new research was done for it.

**How it was assembled.** F.1 and F.2 are new. F.3 to F.11 reproduce the
earlier pages in full, with headings renumbered and links to sibling
pages turned into plain text. Links to Wayfinder's reference pages point
at `main` at `5722e8f`. Where a later page amended an earlier one, both
are kept and the amendment is in F.9; F.1 and F.2 say which reading is
current.

**Standing of statements.** As in the source pages: **Observation** (read
from a source that is named), **Interpretation** (this session's
reading), **Hypothesis** (untested), **Recommendation** (advice).
**Decided** marks the Architect's direction as the Wayfinder reference
records it; **Candidate** marks a proposal. Everything not marked Decided
is Candidate.

**Revisions.** Wayfinder `main` at `5722e8f`; `spec-kitty-charter` `main`
at `914d0e6`; `spec-kitty-open-packs` `main` at `f3349a7`. Core was not
read; rows about it rest on Hidden Treasure (Core `b7b31eceeb`) and on
relays (Core `c38b45f`).

**Limits of independence.** One agent session with three briefed
sub-surveys. The two specialist sessions that challenged it were started
by the same dispatcher. No human and no independent reviewer has read
these pages. Findings marked *relayed* reached this session as dispatcher
messages and were not read at their source.

**Where the reproduced text says "page n".** The pages are those of the
Wayfarer branch. Their content is here as follows.

| The text says | Find it in |
|---|---|
| page 1 | F.10 |
| page 2 | F.8 |
| page 3 | F.6.1 and F.6.2 |
| page 4 | F.6.3, and F.10 for its peer findings |
| page 5 | F.3 |
| page 6 | F.4 |
| page 7 | F.5 |
| page 8 | F.6.4 and F.7 |
| page 9 | F.9, F.6.5 and the end of F.7 |

**Identifiers used throughout.**

| Prefix | Means | Defined in |
|---|---|---|
| B- | A statement of the Wayfinder baseline | F.10 |
| C-, P- | An observation of Charter, of Open Packs, at the pinned revisions | F.10 |
| N- | A finding relayed from a peer session (first round) | F.10 |
| S- | A challenge from a specialist (second round) | F.9 |
| R1 to R8 | The eight responsibilities | F.3 |
| K-1 to K-7 | The seven collaborations | F.3 |
| W-1 to W-7 | Candidate exchanges added by this design | F.3 |
| WG-1 to WG-10 | Candidate guarantees | F.3 |
| X-nn | An exchange of the Wayfinder collaboration catalogue | The reference |
| A-, B-nn (assessment), X-n (Core rows) | Assessment rows for Charter, Open Packs, Core | F.4 |
| AA-1 to AA-6 | Adoption alternatives | F.5, F.9 |
| D-A to D-M | Decisions referred to the Architect | F.6 |
| U-1 to U-8 | Recommended undertakings | F.7 |
| Q-1 to Q-10; routes A, B, C | First-pass design questions and routes | F.8 |

Two prefixes are used twice in the source pages and are kept as written:
`B-` is a baseline statement in F.10 and an Open Packs assessment row in
F.4; `X-` followed by two digits is a catalogue exchange, and `X-1` to
`X-10` are the Core rows of F.4.

## F.1 Direction received on 12 December 2026, and the status of each decision

**Source.** Operator instructions of 12 December 2026 (batch 2), given by
the Architect via Kira in the dispatcher session; read by this session in
full on Wayfinder branch `claude/confident-sagan-5q30br` at `bfcd55e`,
`dispatch/2026-12-12-operator-instructions-batch-2.md`. Quotations below
are from that file. It is not yet a source record on `main`.

**What was directed that bears on this section** (quoted):

- "The Architect confirms that Charter shall remain a purely deterministic
  service. It shall not contain an AI or reasoning component responsible
  for interpreting environmental forces, determining practical suitability
  or exercising judgement."
- Charter "may provide: Intellectual offerings and their relationships.
  Deterministic graph traversal and resolution. Explicit applicability
  conditions. Established selections and obligations. Structured
  information supporting assessment. Deterministic calculations and
  constraint evaluation."
- "Actors, whether human or agent, remain responsible for interpreting the
  circumstances, assessing applicability and suitability where judgement
  is required, and deciding which approaches to use within their delegated
  authority."
- "Applicability and suitability are distinct concepts. Suitability does
  not imply obligation." Also: "Unfavourable circumstances do not
  automatically imply prohibition. Recommendations do not independently
  confer authority."
- "Independent Charter deployment is endorsed. The deployer should
  determine the service lifecycle. Core-managed startup may remain a
  supported deployment arrangement, but must not be an architectural
  prerequisite."
- "The following remain open for further design: D-A: semantic
  collaboration contracts. D-C: normative force, contextual preferences
  and requester discretion. D-M: ownership and portability of intellectual
  workflow artefacts. Selection of the initial integration responsibility
  and transitional activation arrangement. Selection of the first
  dedicated non-software consumer."
- "The COBOL-to-Java migration book discussed with Kira will serve as a
  representative mixed-domain collaboration scenario."
- "Do not assume that the tool consuming an intellectual artefact must own
  or publish that artefact."
- "Use environmental forces rather than the overloaded, unqualified term
  'context' in emerging domain designs."
- "Proceed with: U-1: Open-Packs intellectual content improvements" and
  "Charter #127: removal of incidental Core-specific request assumptions,
  subject to compatibility assessment". "For U-1, clarify purpose,
  intended importance, applicability and rationale. Do not introduce a new
  normative schema, mechanically downgrade existing requirements or
  silently change established obligations."
- "No change to the 4.0/5.0 release planning is authorised."

**Status of the thirteen decisions after that direction.** The second
column is this session's reading of the status and is not itself a
ruling.

| | Decision | Status on 12 December 2026 | Note |
|---|---|---|---|
| D-A | What the intended Charter contract is | **Open**, named as open ("semantic collaboration contracts") | |
| D-B | Whether a recipe may be the required address of "what applies" | **Open**; not addressed by name | Part of the contracts D-A concerns |
| D-C | Where force comes from (as amended: three statements) | **Open**, named as open ("normative force, contextual preferences and requester discretion") | The amended form in F.9 is the current one |
| D-D | Whether an item may declare its own precedence | **Open**; not addressed | |
| D-E | Which environmental forces Charter combines, for now | **Open**; not addressed | |
| D-F | Selected, in force, and whose decision | **Open**; not addressed by name | Bears on "transitional activation arrangement" |
| D-G | The first Charter outside software, and the first consumer | **Open in part.** The representative scenario is named (the COBOL-to-Java migration book, mixed-domain). "Selection of the first dedicated non-software consumer" remains open | This session's D-G spoke of a case "outside software"; the named scenario is mixed-domain, which is a different and legitimate choice |
| D-H | Which is the centre: service, answer or catalogue | **Open**; not addressed | |
| D-I | Revision uptake | **Open**; not addressed | |
| D-J | Standalone use as an intended arrangement | **Decided by the Architect**, in the words quoted above | Matches this session's recommendation and assessment row A-16. The deployer decides the lifecycle; core-managed startup is supported and is not a prerequisite |
| D-K | Consumer mechanisms named in the provider's contract | **Open** as a decision. Bounded engineering on one part is authorised (Charter #127, "subject to compatibility assessment") | |
| D-L | The shape of adoption for existing work | **Open**, named as open ("initial integration responsibility and transitional activation arrangement") | AA-6 in F.9 is the alternative closest to that wording |
| D-M | Workflow definitions and practices | **Open**, named as open ("ownership and portability of intellectual workflow artefacts") | This session's recommendation needs correcting: see F.2, conflict 3 |

Of the undertakings, **U-1 is authorised** in a narrower form than this
session wrote it (see F.2, conflict 4). No other undertaking in F.7 is
authorised by that instruction. The instruction also says: "Do not
initiate the proposed additional architectural research strands until
Kira has reviewed the consolidated report and selected the next
commissions."

## F.2 Mapping to the sense-making model and to the deterministic boundary

This subsection is new. It compares the design in F.3 to F.9 with three
things received on 12 December: the Architect's Sense-making meta model
(image `dispatch/assets/sense-making-meta-model-original.webp` on the
same branch), Kira's derived Charter assessment model (a screenshot,
captioned "candidate design, informed by the Architect's sense-making
meta model" and described by Kira as "a subordinate model explaining how
Charter can assist judgement"), and the direction quoted in F.1. The
descriptions of the two diagrams are this session's reading of the
images; the images are the source.

### F.2.1 The Architect's sense-making meta model, and where this design sits in it

As drawn: three primary drivers, **Current Context** (personal situation,
internal, external), **Values** (societal, organisational, personal;
mutable, learned, contextual) and **Axioms & Fundamental Laws**
(principles, forces; immutable, discovered, universal). Values and Axioms
are *reflected in* **Creeds** (concepts, tenets). Creeds *drive*
**Behaviours** (guidelines, practices, procedures); Values *drive* them,
Current Context *influences* them and Axioms *constrain* them. Behaviours
*influence* **Effects**; Current Context *drives* Effects and Axioms
*determine* them.

| Element of the model | In this design | Fit |
|---|---|---|
| Behaviours: guidelines, practices, procedures | The material (R1): what authors write and maintain | Direct. This is what an offering holds |
| Current Context | The statement W-1 that an asker makes about the work; the "context" in which something is in force (R5) | Present, under the wrong word. See terminology below |
| Values | Not modelled. Page 5 left values and creeds out because "no collaboration above needed them" | **A gap.** In the model Values are a primary driver of Behaviours. A design of establishment (K-2) that omits them omits one of three drivers |
| Creeds | Not modelled; Charter has them decided and unbuilt (C-16, A-20 "no verdict") | **A gap**, same cause |
| Axioms & Fundamental Laws (principles, forces) | Not distinguished. Paradigms and principles are treated as content like any other | **A gap.** The model separates what is immutable and discovered from what is learned and contextual; this design gives both the same standing and the same force model |
| Effects | A performer's report and evidence (R8); "intended benefit" as something an author states (K-1) | Partial. The design carries intended benefit; it has no place for observed effects feeding back, except "observed conduct as evidence for reassessment" |
| "influence", "constrain", "drive", "determine" as different relations | One relation: an item "applies", with a force | **A simplification to revisit.** The model distinguishes constraint from influence at its root; this design distinguishes them only by a force value |

### F.2.2 Kira's derived assessment model, and where this design sits in it

As drawn: **Environmental forces** (circumstances, enabling forces,
resisting forces), **Values** (desired qualities, preferences,
trade-offs) and **Artefact relationships** (dependencies,
complementarity, tensions) feed an **Informed assessment**
(applicability, suitability, benefits, costs). That feeds
**Establishment** ("What should we adopt?") and **Operational
resolution** ("How should we proceed?"), which together yield
**Established authority and obligations**.

| Element | In this design | Fit |
|---|---|---|
| Environmental forces | W-1, the statement of circumstances; authored applicability (B-4) | Present as *circumstances* only. **Enabling and resisting forces are absent** from W-1 and from what K-1 asks material to say |
| Values: desired qualities, preferences, trade-offs | The requester's strictness and the missing carrier for a preference (F.9, section 3); otherwise absent | Partial |
| Artefact relationships: dependencies, complementarity, tensions | Requires, suggests and tension relations; WG-5 | Present |
| Informed assessment: applicability, suitability, benefits, costs | Not a step in this design. Applicability is evaluated by resolution; suitability, benefits and costs appear only as things material should say (K-1) | **The main structural difference.** In the model, assessment is an actor's act that sits between the inputs and both establishment and resolution. This design has no such act and lets "resolution" stand in for part of it. See conflict 1 |
| Establishment: "What should we adopt?" | K-2; R4 and R5 | Direct |
| Operational resolution: "How should we proceed?" | K-3; R6; the reference's "operational selection" | Direct, with the qualification of conflict 1 |
| Established authority and obligations | The record of activations with W-2 (force, basis); WG-3 | Direct |

### F.2.3 Against the deterministic boundary: what conforms

**Interpretation.** Most of the design already keeps judgement with
actors.

- R6 "answers; it never decides" and "decides nothing about the work".
- R3 and R4 are actors' acts. R5 is an authority holder's decision.
- W-1: the asker states the circumstances. Nothing in the design has
  Charter observe or infer them.
- *Not established* (K-4) is a deterministic outcome of two binding items
  that cannot both be met; who resolves it is a person.
- The three statements about force (F.9, section 3) are all statements by
  people: author, adopter, requester.
- The Charter specialist's finding that resolution is a pure function of
  its inputs (F.9, section 2) is evidence that the existing realisation is
  deterministic in the sense directed.
- D-J and assessment row A-16 match the direction on deployment.

### F.2.4 Conflicts and corrections

Each is a place where the pages reproduced below say something the
direction of 12 December does not permit, or blur a distinction it asks
to be kept. The pages are left as written; these corrections are this
session's current view.

**Conflict 1. Charter appears to judge suitability in K-2, and in three
exchanges this design reused.** K-2's diagram has whoever selects ask
resolution "which ways of working suit this context?" and receive "a
candidate, alternatives, tensions" as advice. That uses the Wayfinder
reference's own Candidate exchanges X-42 ("Which ways of working suit
this context?"), X-37 (a candidate Charter "with rationale, alternatives,
conflicts") and X-38 ("Which applicable approaches suit the situation,
and why, with trade-offs"). As worded, each has the Charter domain
determining suitability.
*Correction.* Under the direction, Charter may return structured
information supporting assessment: the offering's artefacts, their
authored favourable and unfavourable circumstances, enabling and
resisting forces, benefits, costs and relationships; the deterministic
consequences of a proposed selection (W-3: what it would bring into
force, what it requires, which authored tensions it contains); and the
evaluation of explicit applicability conditions against circumstances
the actor states. The actor assesses suitability and proposes the
candidate. "Advice" in K-2 and R6's "decision support" should be read in
that sense only. The same reading is needed for X-37, X-38 and X-42 on
the reference's Charter domain page, which is a matter for Wayfinder's
curator and the Architect, not for this section.

**Conflict 2. Applicability and suitability are not kept apart.** The
pages use "applies", "applicability", "the circumstances it is written
for" and "when it fits" for two things. K-1 asks material to state "the
circumstances it is written for and those it is not"; B-4, Q-1 b, Q-7 and
W-1 then treat that as an input to narrowing the answer.
*Correction.* Two things, with different treatment.
*Applicability*: whether an artefact is relevant to this activity, by
explicit conditions that can be evaluated deterministically against
stated circumstances. It may narrow the answer.
*Suitability*: whether using it here is a good idea, given favourable and
unfavourable circumstances, enabling and resisting forces, benefits and
costs. It is authored as information, travels with the item, and is
judged by the actor. It never removes an item from an answer and never
adds force: "Suitability does not imply obligation", "Unfavourable
circumstances do not automatically imply prohibition". WG-4 should then
read: each item carries its source, its force here, why it is applicable,
and the authored suitability information, undecided.

**Conflict 3. D-M's recommendation assumes the consuming tool owns its
workflow artefacts.** F.9, section 4 says the definition by which one
tool follows a recipe "is authored by whoever maintains that capability",
and D-M's recommended alternative makes it "the coordinating
capability's". The direction says: "Do not assume that the tool consuming
an intellectual artefact must own or publish that artefact", and names
D-M as "ownership and portability of intellectual workflow artefacts".
*Correction.* D-M separates into three questions that the recommendation
ran together: (i) whose *meanings* the states, guards and steps are (the
recommendation that the Charter domain does not define one interpreter's
lifecycle can stand); (ii) who *authors and publishes* such an artefact
(open: it may be anyone, including a third party, and need not be the
consuming tool); (iii) whether it is *portable* between interpreters
(open, and not considered by this session at all). The recommendation
should be read as bearing on (i) only.

**Conflict 4. U-1 as written goes beyond what was authorised.** F.7's U-1
includes "reviewing declared adherence against what each author means",
and F.8's Q-7 a says "preferences become `advisory`". The authorisation
says: "clarify purpose, intended importance, applicability and rationale.
Do not introduce a new normative schema, mechanically downgrade existing
requirements or silently change established obligations."
*Correction.* U-1 is clarification of what each artefact says about
itself. Changing a declared value is a change to an established
obligation and is outside it unless separately decided. U-8 (provenance)
and the amendments to U-1 in F.9, section 7 remain within it as long as
they add no schema.

**Conflict 5. Terminology.** The pages use "context" unqualified
throughout (R5 "in force in a context", Q-3 "which contexts does Charter
combine", D-E, W-1 "the context", the three "levels").
*Correction.* In emerging design, read as follows. Existing technical
identifiers and the reference's own wording are left as they are.

| In the pages | Read as |
|---|---|
| "context" of work; "circumstances" (W-1) | The environmental forces bearing on the work, as an actor states them: circumstances, enabling forces, resisting forces |
| "a context" in which a Charter is in force (R5, K-2) | The environment for which something was established: an organisation, a project, an Undertaking |
| "contexts" that Charter combines (Q-3, D-E) | Sources of established selections and obligations, at different scopes |
| "applies", "applicability" | Applicability only; suitability separately (conflict 2) |
| "force" | Normative force. Distinct from enforcement, which this design already leaves with consumers and external controls |
| "preference", "strictness" | Values and preferences; an authorised contextual preference where an adopter left discretion |

**Conflict 6. Values and creeds were set aside.** F.3, section 7 leaves
them out as not needed. In both models they are a primary input to
establishment. This is a gap in the design, not a contradiction of the
direction, and it limits K-2 as a contract for establishment. The
existing prospective designs for values and creeds in Charter and in
Wayfinder's composition plans were not examined by this session beyond
noting that they are decided and unbuilt.

**Conflict 7. One relation where the model has several.** See F.2.1, last
row. Not a contradiction of the direction; a simplification that the
sense-making model suggests is too coarse.

**No conflict found** with: the 4.0/5.0 planning assumption; the
exclusion of cutover; the instruction not to assume Core as the
specification; D-J.

### F.2.5 What this suggests for the open decisions

**Interpretation**, offered as input to Kira's selection of commissions
and not as new recommendations.

- **D-A** now has a sharper boundary to be written against: each exchange
  in the semantic contract should say whether Charter's part is retrieval,
  deterministic evaluation of explicit conditions, or deterministic
  calculation, and which act of judgement is left to which actor. X-37,
  X-38 and X-42 are the first to restate.
- **D-C** fits the models as three inputs of different kinds: an author's
  account of importance, benefits and costs (information for assessment);
  an adopter's established obligation (normative force); a requester's
  preference (values and preferences). Only the second is "established
  authority and obligations".
- **The hypothesis in Part 3, section 5 of the instructions** (that
  favourable and unfavourable circumstances, enabling and resisting forces,
  benefits and trade-offs are absent or under-exposed in offerings) is
  supported by findings already here: applicability in prose that nothing
  reads (P-6, N-4, N-7), purpose and remedies kept in relation reasons
  (S-3, B-16), a directive's `scope` as free prose (P-6). It is challenged
  by one finding: authored tension, suggestion and requirement relations
  with reasons do exist in number (P-6). No pack artefact was examined
  here for forces as such.
- *Correction, 12 December 2026 (the bullet below is left as written):*
  AA-6 rested on a relayed reading of Core that the client-integration
  strand has since corrected. Core has no single boundary at which
  resolution could be asked of another party, and Charter has no read
  that resolves a supplied document without storing it. See the
  correction note in F.9, section 5.
- **D-L / AA-6** is the alternative in which Charter's part during
  transition is purely the deterministic function, applied to a document
  the consumer supplies. It is the adoption alternative that leans most
  directly on the deterministic boundary.

## F.3 Intended collaborations (page 5, in full)

Written before the direction of 12 December and before the specialists replied. Read with F.2 (conflicts 1, 2, 5 and 6) and F.9 (amendments S-1, S-3, S-4). The seven Mermaid sources are complete and editable.

### 1. What the problem is

People who work together hold knowledge about how to do it well. For any
piece of work someone needs to know which of it applies here, and how
strongly ([Charter domain](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#purpose-and-scope)).
Four things are involved, and the commission asks that they be kept
apart:

- **the material**: practices, rules, procedures, recipes, vocabulary,
  written by people who know the subject;
- **its representation and offering**: the form the material is written
  in, and the means by which it is made available;
- **the capability that selects, establishes, activates and resolves**:
  the Charter domain's part;
- **the consumers**: people and tools that use what applies while they
  pursue an objective.

Each has value without the others. Material can be read. A form can carry
anyone's material. A person can establish what applies with no tool. The
design below keeps each of those true.

### 2. Responsibilities

Eight concerns, from section 7 of the commission. They are logical
responsibilities. None is assumed to be a service, a repository or a
component, and one party may carry several. Under each: what it decides,
what it is the authority for, and what it does not own. The last column
shows that each can be done with no software.

| | Concern | Decides | Authority for | Does not own | With no software |
|---|---|---|---|---|---|
| R1 | **Authoring and maintaining** ways of working | What a practice says; its rationale; the adherence it is *designed for*; the circumstances it is *written for*; when it is revised or retired | The content and its revisions | Whether anyone adopts it. Its force in any context | A handbook and its editor |
| R2 | **Representing and offering** | Nothing about content. The form, and what a publisher must state for material to be offered | That a given revision of given material was offered, and by whom | The meaning of the kinds and relations (the Charter domain's). The material | A shelf of handbooks with a catalogue card each |
| R3 | **Discovering and assessing** | Nothing. It is a reader's act | Nothing | Selection | Browsing the shelf |
| R4 | **Selecting and composing** | Which ways of working make up a Charter for a context, and why | The selection, as a proposal: a candidate | Putting anything in force | A draft staff handbook, circulated for comment |
| R5 | **Establishing and activating** | That a selection is in force in a context; the force of each item there; what may relax it; which revision is taken up and when | *What is in force where*, with the decision and its basis | Who holds the authority to decide: the [organisational domain](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/organisational-domain.md) locates that | The director signs the handbook into effect from Monday |
| R6 | **Resolving what applies** | Nothing about the work. How items combine, within the stated rules | The answer for this work, here, now, and its reference | Content (R1). Force (R5). Compliance. Enforcement | Someone who knows the handbook answers "does this apply to me?" |
| R7 | **Keeping history intelligible** | Nothing | Three different things, with three keepers: see section 3 | Judging past work | The archive keeps old editions; the minute book says when each took effect; the job file notes which edition was used |
| R8 | **Consuming during work** | How to do the work; whether to report a deviation; when to ask again | Its own account of what it asked, what it was told and what it did | The answer. Any copy that competes with it | A worker who asks, is told, and says honestly what they did |

Three observations about the table.

- **R1 and R5 both say something about strength, and they say different
  things.** The author says what a practice is designed for. The adopter
  says what it is here. Only the second is force
  ([rules of combination](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#rules-of-combination):
  "Force is a property of the item and of the authority behind it").
- **R4 and R5 are different acts and may be different people.**
  **Decided:** selecting puts nothing in force.
- **R6 answers; it never decides.** It is the only one of the eight that a
  machine could carry alone, and it is also the one a well-informed person
  carries most often.

### 3. Who is the authority for what

The reference tells four parties to a fact apart: its author, its holder,
its keeper and its witness
([information ownership](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/information-ownership.md#author-holder-keeper-witness)).
Applied here:

| Fact | Author | Keeper | Witness | A copy elsewhere is |
|---|---|---|---|---|
| What a practice says, at a revision | Its author (R1) | Wherever the publisher keeps it | The revision's identity: a version and a digest of the content | A derived representation |
| That material was offered | The publisher (R2) | The offering | The published revision | — |
| A candidate Charter | Whoever selects (R4) | Whoever holds the draft | None needed; it binds no one | A draft |
| What is in force in a context, with each item's force | Whoever holds authority to activate (R5) | The record of activations | The revision of that record | Derived. It names the revision it was copied from and claims no currency (**Decided** as to authority: a local copy never competes) |
| The basis of an activation | The same authority holder, as their statement | With the activation | The organisational domain, if anyone asks | — |
| The answer on what applies | Resolution (R6); derived from the two facts above and the question | No one need keep it | It can be derived again from what its reference names | — |
| The reference to an answer | Resolution | **The record of the work**: with the attempt, and with any acceptance | The reference itself, if it still resolves | — |
| What was done, and any deviation | The performer (R8) | The record of the work | The work's results | — |

Two consequences carry most of the later design.

1. **The answer is derived, and only its reference is kept.** Whoever
   keeps the work's record keeps the reference. Whoever keeps the content
   and the activations keeps what the reference names. Neither keeps the
   other's.
2. **A consumer never becomes the keeper of what is in force.** A consumer
   may hold a copy for offline use, comparison or recovery. The copy says
   which revision it is.

### 4. The exchanges

The collaborations use the reference's exchanges
([asking what applies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/collaboration-catalogue.md#2-asking-what-applies),
[changing what applies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/collaboration-catalogue.md#3-changing-what-applies-while-work-is-under-way),
[composition exchanges](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#charter-composition-exchanges)),
and seven that this design adds or sharpens. The seven are **Candidate**
and carry a `W-` id so that they are not mistaken for catalogue entries.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| W-1 | Statement of circumstances | The asker → resolution | Part of the query X-29 | What the asker knows about the work: its context, the kind of work, the role of the performer, and a recipe and step *if one is being followed*. Unknown stays unknown. |
| W-2 | Adoption statement | Whoever may activate → the record of activations | Part of the command X-30 (an authorised decision) | For an item or a set: its force here (binds or advises), what may relax it, and the basis on which the decider holds authority, as they state it. |
| W-3 | Candidate preview | Resolution → whoever selects | Query: the answer, as advice (realises X-37) | What a selection would bring into force, and what would change against what is in force now. Puts nothing in force. |
| W-4 | Reference resolution | Anyone holding a reference → the keepers of content and activations | Query | "What did this reference name?" The answer is the content, or *no longer retrievable*, with the reason and what is still known. |
| W-5 | Change description | The record of activations → whoever asks; those affected | Fact (X-18), with content | Between two references: what entered, what left, what changed in force, and whose decision it was. |
| W-6 | Uptake decision | Whoever may activate → the record of activations | Command: authorised decision | For a published revision: taken up at once, at a stated boundary, or held. A held revision is held because someone decided. |
| W-7 | Uptake could not be honoured | The record of activations → whoever made the uptake decision | Notification; a request for a decision | A hold cannot be kept (the held revision is no longer available). Nothing is taken up in its place until someone decides. |

The reference's exchange for a performer's honest account of a deviation
goes to whoever coordinates and to the record of the work, not to
resolution. Resolution receives observed conduct only as evidence for
reassessment.

### 5. Seven collaborations

Each states its purpose, who takes part, what holds before and after, how
it fails or is interrupted, and what a technical contract may vary. The
participants in the diagrams are responsibilities and people. No arrow is
a call, a transport or a process boundary.

#### K-1. Reading what is on offer, with nothing but the material

*Purpose.* A person or an agent decides whether a collection of ways of
working is worth adopting, and learns from it, before anything is
installed, registered or selected.

*Takes part.* A reader (R3). An author and publisher (R1, R2), through
what they wrote.

*What the material must say for itself.* For each practice: what it asks;
why, and the benefit intended; the circumstances it is written for and
those it is not; the adherence it is designed for, in plain terms; how it
goes wrong; what it relates to. For each collection: what it is for, who
it is for, and what it presumes.

*Before and after.* Before: nothing. After: the reader can say which
practices are relevant, what adopting each would ask of them, and which
are meant as rules and which as advice.

*Fails when.* The reader cannot tell advice from obligation, or cannot
tell what a practice presumes, without a tool that interprets it. That is
a failure of R1 and R2. It is not repaired by R6.

*Guarantee asked.* The material is intelligible on its own. No exchange
with any service is needed to read it.

*May vary.* File form, site, index, search.

No diagram: there is one participant.

#### K-2. Establishing a Charter for a context

*Purpose.* Ways of working are chosen for a context, looked at, and put
in force by someone entitled to.

*Takes part.* Whoever selects (R4). Resolution, as decision support (R6).
Whoever may activate (R5), located by the organisational domain. Those
affected.

```mermaid
sequenceDiagram
    autonumber
    actor S as Whoever selects
    participant O as The offering
    participant R as Resolving what applies
    actor A as Whoever may activate
    participant K as Record of activations
    actor P as Those affected

    S->>O: query: what is on offer (K-1)
    S->>R: query X-42: which ways of working suit this context?
    R-->>S: advice X-37, X-39: a candidate, alternatives, tensions
    Note over S,R: A candidate is inspectable and binds no one
    S->>R: query W-3: what would this selection bring into force?
    R-->>S: preview, or "cannot be composed" with the reason
    S->>A: command: request for a decision, with the candidate and its trade-offs
    alt the holder decides to adopt
        A->>K: command X-30 with W-2: in force here, each item's force, my basis
        K-->>A: recorded, with its reference
        K-)P: fact X-18 with W-5: what is now in force and what changed
    else the holder declines or asks for changes
        A-->>S: decision: not adopted, with the reason
    else nobody can be identified who may decide
        S-->>S: "who may activate" is not established: nothing is in force
    end
```

*Before and after.* Before: an offering can be read. After: either a
Charter is in force in the context, with its decider and basis recorded
and those affected told, or nothing changed.

*Authority.* The selection carries none. The activation carries the
decider's. The record states the basis as the decider gave it; it does
not verify it.

*Fails or is interrupted when.*

- *The selection cannot be composed* (a required item is missing, two
  items exclude one another): the preview says so. Nothing is recorded.
- *The decider is not established*: nothing is in force. A pending request
  is not an approval.
- *The activation is interrupted while being recorded*: afterwards either
  the earlier state is in force or the new one is, with its reference.
  There is no third state, and the decider can find out which by asking.
- *Those affected were not told*: the activation stands; the failure is of
  telling, and whoever next asks what applies learns of the change from
  the answer's reference.

*Guarantees asked.* Selecting puts nothing in force (**Decided**). An
activation is attributable to a decider and a stated basis. A change in
what is in force says what changed.

*May vary.* Whether an interview is used; whether the candidate is a
document, a preview or a conversation; how those affected are told.

#### K-3. Asking what applies to a piece of work

*Purpose.* Anyone establishes which expectations bear on a piece of work,
and how strongly, without having to follow a recipe or invoke anything.

*Takes part.* An asker (R8): a coordinator when work is stated, a
performer when an attempt starts, or a person at any time. Resolution
(R6).

```mermaid
sequenceDiagram
    autonumber
    actor Q as The asker
    participant R as Resolving what applies
    participant K as Record of activations
    participant O as The offering

    Q->>R: query X-29 with W-1: what applies to this work, here, now?
    R->>K: what is in force in this context, with each item's force
    R->>O: the content at the revisions in force
    alt resolved, and something applies
        R-->>Q: X-16: these apply. Each item: source, force, why it applies. A reference.
    else resolved, and nothing applies
        R-->>Q: X-16: nothing applies. A reference.
    else binding items cannot both be met, or the context has no activation
        R-->>Q: X-16: not established, and why. X-19: what would settle it, and who may.
    else a source could not be read
        R-->>Q: could not answer, and why. Not "nothing applies".
    end
    Note over Q: The asker keeps the reference with the work or the attempt, not the text
```

*What the asker states (W-1).* The context. What kind of work it is. The
performer's role, if known. A recipe and a step, if one is being followed.
Each is optional except the context. A fuller statement gets a narrower
answer; an emptier one gets a wider answer, and never a wrong one.

*What each item of the answer carries.* Where it comes from (the material
and its revision). Its force here, and who made it so. Why it is in the
answer: through the context, the kind of work, the role, the recipe step,
or because something in the answer requires it or merely suggests it. The
adherence its author designed it for, beside the force and not in place of
it.

*Three answers and one failure.* *These apply*, *nothing applies* and
*not established* are answers. *Could not answer* is a failure and is
never reported as any of them (Candidate in the reference; kept here).

*Before and after.* Before: the context is identifiable. After: the asker
knows what applies, or knows why it is not established and who may settle
it, or knows that it could not ask.

*Fails or is interrupted when.*

- *Could not answer.* What the asker then does is not resolution's to
  say. For work on which binding expectations may bear, the cautious
  reading is to treat it as *not established* and refer it; for light work
  an asker may proceed on the last answer it holds, saying which revision
  that was. Which reading applies is governance, stated in the context.
- *The asker is interrupted after asking.* Nothing is owed. Asking changed
  nothing.
- *An attempt is taken over by another performer.* The successor asks
  again; that is a new attempt and a new answer. The earlier attempt keeps
  the reference it had.
- *The answer is a copy.* It names the revision it was copied from and
  claims no currency.

*Guarantee asked.* The reference's
[applicable expectations](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/guarantees.md#applicable-expectations),
unchanged. This design adds one clause: an item that is in the answer only
because another item suggests it says so, and is never presented as
selected.

*May vary.* Depth; whether text travels with the answer or is fetched;
caching; how the reference is computed; whether the asker is a person
reading a page.

#### K-4. Competing expectations

*Purpose.* Where two expectations that bind cannot both be met, the
conflict reaches someone who may judge it. It is not settled by the
performer, by a tool or by reading order (**Decided**).

*Takes part.* The asker. Resolution. Whoever coordinates. The
organisational domain. Whoever made each item binding.

```mermaid
sequenceDiagram
    autonumber
    actor P as Performer
    participant R as Resolving what applies
    actor C as Whoever coordinates
    participant G as Establishing who may decide
    actor H as Whoever made an item binding
    participant K as Record of activations

    P->>R: query X-29: what applies?
    R-->>P: not established: items A and B bind and cannot both be met
    P->>C: fact: I cannot establish what applies to this work, and here is why
    C->>G: query: who may relax A, and who may relax B?
    alt a holder is established
        G-->>C: a holder, with scope
        C->>H: command: request for a decision, with both items and what waits
        alt the holder decides
            H->>K: command X-30 with W-2: an exception for this case, or a change
            K-)C: fact X-18 with W-5
            C->>P: what may continue
            P->>R: query X-29, again
        else no answer
            Note over C,H: Silence establishes nothing. The work stays as it was.
        end
    else no one is established
        G-->>C: not established
        Note over C: The accountable party for the Undertaking holds the open question
    end
```

*Meaning.* An exception is a decision by someone with authority over the
expectation, for a stated case, with a reason. It is recorded where
activations are, because it changes what applies to that case. A
preference never produces this collaboration: a binding item holds over a
preference, and a deliberately selected preference holds over a default.

*What may continue meanwhile* is coordination's decision, not
resolution's. Work that neither A nor B touches is not held.

*Fails or is interrupted when.* The referral is not answered: authority
stays where it was (Candidate in the reference, by analogy with the
Decided rule that silence in an attempt establishes nothing). The
coordinator goes away: the open question is an outstanding obligation and
passes with the role
([information ownership](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/information-ownership.md#who-is-the-authority-for-what)).

*Guarantee asked.* No performer is left bound by two expectations it
cannot both meet without the conflict having been stated to someone who
may judge it.

*Limit.* This rests on the reference's one scenario. Whether an
Undertaking's own terms bind, and whether law, a contract or a client are
contexts of the same kind, are open there and are not answered here.

#### K-5. What applies changes while work is under way

*Purpose.* Work continues under what applies now, and what applied
earlier can still be told apart from it.

*Takes part.* An author and publisher. Whoever may activate. The record
of activations. Whoever coordinates. Performers.

```mermaid
sequenceDiagram
    autonumber
    actor Au as Author and publisher
    participant O as The offering
    participant K as Record of activations
    actor A as Whoever may activate
    actor C as Whoever coordinates
    actor P as Performer

    Au->>O: fact X-31: a new revision is offered, with what changed
    O-)A: notification X-40: a revision exists that your Charter draws on
    alt uptake was decided in advance as "at once" (the default)
        K-)C: fact X-18 with W-5: in force now, what changed, under whose standing decision
    else the holder decides for this revision
        A->>K: command W-6: at once, at a stated boundary, or held
        K-)C: fact X-18 with W-5, when it takes effect
    else a hold cannot be kept
        K-)A: notification W-7: the held revision is no longer available
        Note over K,A: Nothing is taken up in its place until someone decides
    end
    C->>C: decide what this means for work in flight
    C->>P: what continues, what is reassessed
    P->>K: (through resolution) query X-29 at the next attempt
```

*Meaning.* **Decided:** governance is live, and neither universal pinning
nor universal immediate adoption is assumed. Read here as: taking a
revision up at once is a standing decision that an authority holder may
make in advance, and it is the default. Holding is also a decision.
Neither happens by nobody deciding.

*A change has a scope.* The change description says what entered, left or
changed in force. Work the change does not touch is not reassessed.
Evidence gathered earlier remains evidence of what it showed.

*Recipes.* Whether work in flight keeps the recipe revision it began with
is open in the reference. This design needs only that the question has a
place to be answered: "at a stated boundary" in W-6 is that place.

*Fails or is interrupted when.*

- *Nobody was told.* The next answer on what applies carries a new
  reference. A consumer that compares references notices. That is the
  floor, not the design.
- *The change arrives mid-attempt.* The attempt keeps the reference it
  started with. What it does about the change is the coordinator's
  decision with the performer; the change does not decide for them.
- *An activation change is interrupted.* As in K-2: one state or the
  other.

*Guarantee asked.* Nothing is silently switched and nothing is silently
held (Candidate in the reference; kept).

#### K-6. Reading an old decision

*Purpose.* Someone looking at earlier work, a decision or a piece of
assurance evidence can tell what applied when it was done.

*Takes part.* A reader. The record of the work. The keepers of content
and of activations.

```mermaid
sequenceDiagram
    autonumber
    actor Rd as A later reader
    participant W as Record of the work
    participant K as Record of activations
    participant O as The offering, at earlier revisions

    Rd->>W: query: what was done, and under what?
    W-->>Rd: the attempt, its outcome, and the reference it kept
    Rd->>K: query W-4: what did this reference name?
    alt still retrievable
        K->>O: the content at those revisions
        K-->>Rd: what was in force then, each item with its force then
    else partly retrievable
        K-->>Rd: what is still known, and what is no longer retrievable, with the reason
    else not retrievable
        K-->>Rd: no longer retrievable. The reference is still a proof that something was named.
    end
    Note over Rd: Whether the old evidence assures anything now is a separate judgement
```

*Meaning.* Four things stay distinct (**Decided**): what applies now, what
applied then, the evidence of what was done, and the recipe the work
followed. This collaboration concerns the second.

*Proportion.* The reference asks that what applied "stays knowable in
proportion". A correction of six misprints needs a reference and nothing
more. A regulated release may need the content kept. How long, and by
whom, is governance for the context. **No mechanism is chosen here**, as
the Architect has directed. The collaboration requires one thing of any
mechanism: an honest answer to W-4, including "no longer retrievable".

*Fails when.* A reference is presented as reproducibility while what it
names is gone. The breach is the silence, not the loss.

#### K-7. An operational coordinator consuming what applies

*Purpose.* A capability that coordinates work, under any arrangement, uses
applicable governance without reproducing it.

*Takes part.* Whoever coordinates. Performers. Resolution. The record of
the work.

```mermaid
sequenceDiagram
    autonumber
    actor C as Whoever coordinates
    participant R as Resolving what applies
    participant D as Delivering guidance to the performer
    actor P as Performer
    participant W as Record of the work

    C->>R: query X-29 with W-1, when the work is stated
    R-->>C: the answer and its reference
    C->>W: the Work Package, with the reference
    C->>P: command: request to perform
    P->>R: query X-29 with W-1, when the attempt starts
    R-->>D: the answer
    D-->>P: the answer in this performer's form, complete, or saying what was left out
    P->>W: the attempt, with its reference
    P->>P: perform, using discretion where the answer leaves it
    P->>C: report, with any deviation stated honestly
    C->>W: what follows, and any acceptance names the reference it was judged under
```

*What a coordinator supplies.* The circumstances of the work (W-1). Its
own record of the reference. Its decisions on what a change means for
work in flight.

*What a coordinator relies on.* The answer, with source and force. The
change facts. Recipes, with the force governance gave them. That a
recipe's states say which shared fact each establishes
([work progression](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/logical-architecture.md#authority-over-meanings-and-contracts)).

*What a coordinator does not do.*

- It does not resolve. It may hold a copy; the copy names its revision.
- It does not turn applicability into compliance. Whether work met an
  expectation is judged by whoever is entitled, on evidence.
- It does not supply its own lifecycle, state names, storage layout or
  start-up arrangement as things the answer must be shaped around.
- It does not treat "could not ask" as "nothing applies".

*What resolution does not do.* It does not know the coordinator's
arrangement. It does not progress work, block it or record it. It does
not need the coordinator to exist.

*Guarantees asked.* Those of K-3 and K-5. One more, on the consumer: for
each kind of governance information the coordinator keeps, it can be told
which representation is authoritative
([INV-03](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/invariants.md)), and it is never the
coordinator's copy.

*May vary.* Whether delivery is carried with resolution or apart from it;
whether the coordinator and the performer are one actor, in which case
one question serves; every technical matter.

### 6. Guarantees, gathered

**Candidate**, each traceable to a collaboration above.

| | Guarantee | From | Provided by |
|---|---|---|---|
| WG-1 | The material is intelligible on its own. | K-1 | Authors and publishers |
| WG-2 | Selecting puts nothing in force. (**Decided**) | K-2 | Whoever keeps activations |
| WG-3 | What is in force in a context has one authority, an attributable decider and a stated basis. | K-2 | Whoever keeps activations; the decider for the basis |
| WG-4 | An answer says, for each item, its source, its force here and why it applies; and is one of three answers, never a disguised failure. | K-3 | Resolution |
| WG-5 | A suggestion is never presented as a selection, and an unmet requirement is never silent. | K-3 | Resolution |
| WG-6 | A binding conflict reaches someone who may judge it. (**Decided** as to surfacing) | K-4 | Resolution surfaces; coordination refers |
| WG-7 | Nothing is silently switched and nothing is silently held. | K-5 | Whoever keeps activations |
| WG-8 | A change says what changed and whose decision it was. | K-2, K-5 | Whoever keeps activations |
| WG-9 | A reference either resolves or says honestly that it no longer does. | K-6 | The keepers of content and activations |
| WG-10 | A consumer's copy never competes. (**Decided**) | K-7 | Each consumer |

### 7. What this design deliberately leaves out

- **Any allocation.** Which software, if any, carries R1 to R8.
- **Values and creeds.** The reference gives direction; no collaboration
  above needed them to be understood. They belong with K-2 when taken up.
- **Combining expectations that come from outside the offering.** K-4
  handles a conflict once found. How expectations from an Undertaking's
  terms, a place of work or a contract enter the answer is the open matter
  it already was.
- **Verification of who decided.** The basis is asserted, as everywhere
  else in the reference today.
- **A scenario outside software, run.** The examples in section 2 are
  illustrations.

## F.4 Assessment of existing realisations (page 6, in full)

Read with F.9, section 5, which adds rows A-23, A-24, B-16 and B-17, changes B-1 from retain to adapt, and adds evidence to section 5. Row A-16 is now settled by the direction quoted in F.1.

### How the assessment was made

- **Against the intended design only.** Each row asks: which collaboration
  (K-1 to K-7) or guarantee (WG-1 to WG-10) of page 5 does this serve, and
  how well? Charter is not measured by how well it fits Core, and Core is
  not measured by how well it fits Charter.
- **Verdicts** are the seven of the
  [evolutionary assessment](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/handbook/evolutionary-assessment.md):
  retain, adapt, compose, extract, replace, introduce, retire. *Retire*
  always names the guarantee that must survive and where it would then
  live.
- **Evidence** is cited by the identifiers of page 1
  (C-, P-) and page 4 (N-), with
  the same limits: Charter at `914d0e6`, Open Packs at `f3349a7`; most
  rows about Charter rest on its contract and decision records, not its
  sources. Rows about Core rest on
  [Hidden Treasure](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/hidden-treasure/existing-capabilities-governance-and-events.md)
  at Core `b7b31eceeb` and on the relayed Charter triage at Core
  `c38b45f`; Core was not read here. They are *dated* and second-hand.
- **Both directions were looked for.** The commission asks for evidence
  against the Architect's concerns as well as for them. Section 5 gathers
  it.

### 1. Charter

| | Existing thing | Serves | Verdict | Reason |
|---|---|---|---|---|
| A-1 | The published contract and its discipline: closed schemas, stated compatibility rules, two contracts versioned apart, a revision and a fingerprint on every effective read, conditional reads | K-3, K-6; WG-4, WG-9 | **Retain** | The nearest existing material for a referable answer. Its standing as *the* intended contract is the Architect's to settle (D-A) |
| A-2 | Two resource trees: what a pack says, and what holds under an activation | K-1, K-3 | **Retain** | It is the distinction between offered and in force, kept in the interface |
| A-3 | Resolution with each item's pack, level, state and reason, a skipped report and tensions that never refuse | K-3; WG-4 | **Retain**; adapt below | The diagnostic side of the answer is already the strongest part (page 1, section 4) |
| A-4 | The question keyed by Mission Type and action (C-4) | K-3 | **Adapt** | The question is addressed by the work's circumstances; a recipe step becomes one of them. The existing read is the special case and need not be withdrawn |
| A-5 | The item of the answer without force (C-6, C-7) | K-3; WG-4 | **Adapt** | Carry the force adopted here and who made it so; keep `required` and `policy` as the separate facts they are |
| A-6 | The cascade that records a suggestion's target as selected; an unmet requirement that is silent (N-1) | K-3; WG-5 | **Adapt** | An item says why it is in the answer. The existing reason and relation vocabulary can carry it |
| A-7 | The three ordered levels and the merge (C-9) | K-3, K-4 | **Retain** as one realisation | Valid where contexts are layered. The answer should name the contexts it considered. Not a universal rule (the reference; First Assembly) |
| A-8 | The activation write: one act, no decider (C-10, C-11) | K-2; WG-2, WG-3 | **Adapt** | Record a stated decider and basis. Do not model the organisation |
| A-9 | The dry run of a write (C-11) | K-2 | **Compose** | With the tension read it is most of a candidate preview (W-3) |
| A-10 | One Active Charter per project, no narrower activation (C-9, C-13) | K-3, K-4 | **Retain for now** | The reference leaves activation per context to solution design. Revisit when an Undertaking's own terms need a home |
| A-11 | Live update with a pin that is not honoured and is dropped (C-12, N-3) | K-5; WG-7 | **Adapt** | Charter's own ADR-0085 names the gap. A hold that cannot be kept is told to whoever set it (W-7) |
| A-12 | Change signals: fingerprint, ETag, affected activations on a registration (C-15) | K-5; WG-8 | **Retain**; **introduce** a change description | A change can be noticed. *What* changed, and whose decision, is not said (W-5) |
| A-13 | Whether an earlier reference can be resolved (C-12) | K-6; WG-9 | **Introduce**, minimally | Only the honest answer to W-4. No reconstruction mechanism is chosen, by direction |
| A-14 | The standalone pack checker (C-17) | K-1 | **Retain** | Independent utility for authors, already separate from the service |
| A-15 | Prompt rendering kept apart from the neutral answer; profile selection; model recommendation (C-14) | K-7 | **Retain**; **extract** at the level of the contract only | The separation the reference asks for is present. A client that wants only the answer should be able to take only that (page 2, Q-9 b) |
| A-16 | The daemon per worktree started by Core, as the recorded design (N-5) | K-3, K-7 | **Retire as a requirement**; retain as one arrangement | A consumer's start-up arrangement inside the provider's design. The guarantee that must survive: an answer is available where the work is, including offline. Any arrangement that gives it serves |
| A-17 | Fixed names from one tool in the packs contract: six `builtin:` guards, skills that expand to that tool's command line (C-18) | K-1, K-7 | **Extract** | These are a consumer's mechanisms named in the provider's contract. What must survive: a recipe can name a check and a consumer can bind it. Which checks exist is the consumer's or the content's to say |
| A-18 | `languages` as the one structured applicability filter (C-10, N-4) | K-3 | **Adapt** | A special case of stated circumstances (W-1), specific to software |
| A-19 | One unreadable pack makes the whole offering unreadable (C-19) | K-3 | **Adapt** | "Could not answer" should be as narrow as the fault. A question that does not touch the bad pack can still be answered, and the answer can say what it did not consider |
| A-20 | Values, creeds and impact annotations: decided, unbuilt (C-16) | K-2 | **No verdict** | No collaboration on page 5 needed them. Not a reason to build or to withdraw |
| A-21 | A conformance corpus that used Core's CLI as its oracle | — | **Retire** (Charter has already superseded it) | Measuring the provider by a consumer's behaviour is the thing the commission warns against. Charter's own records moved first (survey: ADR-0055, ADR-0059) |
| A-22 | Charter's status text and glossary that contradict its accepted records (C-2, C-13) | K-1 | **Adapt** | Documentation drift, recorded by the triage |

**Interpretation.** Of twenty-two rows, eight are retained as they are and
nothing is replaced. The adaptations cluster in two places: what the
question may state (A-4, A-18) and what the answer says of each item (A-5,
A-6). Three rows (A-16, A-17, A-21) are places where a consumer's
mechanism reached into the provider. Charter has already dealt with one
of them itself.

### 2. Open Packs

This section concerns Open Packs as a realisation of R1 and R2. Whether
its content has been preserved through its reorganisations is the Open
Packs specialist's question and is not assessed here.

| | Existing thing | Serves | Verdict | Reason |
|---|---|---|---|---|
| B-1 | The body of practices as plain, licensed, readable files with generated pages (P-9) | K-1; WG-1 | **Retain** | Independent utility as material exists today |
| B-2 | Content digests and source references per pack (P-2, P-11) | K-6; WG-9 | **Retain** | A witness for a revision that does not depend on any service (First Assembly: retain) |
| B-3 | `enforcement` as declared: `required` on 50 of 63 directives (P-3, P-4) | K-1, K-3 | **Adapt** | It is the author's statement of designed adherence (R1). It should say what the author means, and should not be read as force (R5) |
| B-4 | Applicability as prose `scope` and as edges from recipes and actions only (P-6, N-4, N-7) | K-1, K-3 | **Adapt** | A practice states the circumstances it is written for in a form both a reader and a resolver can use |
| B-5 | No carrier for a preference, or for the kind of statement (N-7) | K-1 | **Introduce** | Both reviews found the absence. The reference distinguishes practice, rule, guideline and preference; the form does not |
| B-6 | A practice that declares its own precedence (P-5) | K-4 | **Adapt** | Precedence is stated at adoption (W-2). The sentence stays as advice to adopters |
| B-7 | Presets, with must-have items (P-3; page 1, section 5.2) | K-2 | **Retain**; adapt their meaning | The existing place where adoption states force. A `default` that means "everything" (P-4) is the case to adapt |
| B-8 | Recipes, guards and lifecycles inside the `foundation` pack beside its rules (P-7) | K-2 | **Extract**, in content | So that a Charter can adopt rules without recipes. No change to the model (page 2, Q-6 d) |
| B-9 | Material specific to one tool's workflow inside `foundation`: 71 of 279 files, as relayed (N-8) | K-1 | **Extract**, subject to the specialist's review | "Foundation" then means what it says. The count was not checked here |
| B-10 | Mission Types that presume a software repository | K-2 | **Retain** as recipes for software | A recipe is specific by nature. What is missing is any recipe for other work (P-8) |
| B-11 | A project's own contributor governance kept as a pack beside the public ones (P-10) | K-2 | **Retain** | It is a worked example of an organisation's own layer. Worth describing as one |
| B-12 | A local schema check that repeats the checker's rules | — | **Retire** when the checker can be called | Open Packs' own roadmap says so (survey). The guarantee that survives: content is checked against the form before it is offered |
| B-13 | The two repositories pinned to each other's unreleased commits (P-11) | — | **Adapt** | A paired, named release. Already planned in Charter (its M3) |
| B-14 | Nothing for work outside software (P-8, N-9) | K-1, K-2 | **Introduce** one real case | Evidence of generality in place of argument |
| B-15 | A page per pack, none per selected Charter | K-1 | **Compose** | The same rendering applied to a selection (page 2, Q-10 c) |

**Interpretation.** Six of these fifteen (B-3, B-4, B-6, B-8, B-9, B-11)
are improvements to content that need no change to the form or to
Charter. That matches the commission's request to "identify opportunities
for improving content quality without waiting for changes to the offering
mechanism".

### 3. Core, as a prospective consumer

Core is assessed as one consumer in the sense of K-7: what it would
legitimately need, what it would supply, and which of its present
mechanisms carry a guarantee that must survive. **All rows are dated and
second-hand.** Core keeps full operational authority for everything it
does today; nothing here proposes a change to the Legacy line.

| | Existing thing in Core | In the intended collaboration it is | Verdict | What must survive |
|---|---|---|---|---|
| X-1 | Its own in-tree resolution of guidance, the live engine today | A consumer-side reproduction of R6 | **Retire, after an authorised transfer**; until then it is the operational authority | An answer where the work is, offline; refusal when governance cannot be read; an answer narrowed to the step |
| X-2 | Its activation ledger in project files | The operational record of what is in force (R5), today | **Retire as authority, after an authorised transfer**; a local copy may remain | Recovery, comparison and offline use, which the reference already gives a copy (**Decided**) |
| X-3 | A pin and digest on the built-in content it ships | A witness for a revision | **Retain** | The moment of an answer can be witnessed without a service |
| X-4 | The record of a directly invoked operation, which carries a governance reference (First Assembly, `CC-02a`) | The consumer-side keeper of the reference (K-3, K-6) | **Retain** | It is already the right shape: the work's record keeps a reference, not the text |
| X-5 | No governance identity on a Mission's records (ROS) | A missing reference | **Introduce**, on the consumer | K-6 cannot be answered for Mission work without it |
| X-6 | "Everything applies" when nothing was selected (N-2; HT-G) | A default for a context with no activation | **No verdict** | An open policy point in the reference. Not a behaviour to copy into the provider by default |
| X-7 | Lane and state names; behaviour keyed on the literal `software-dev` or `implement` (ROS) | One recipe's lifecycle, held in code | **Adapt, on the consumer** | "A recipe says, for each state, which shared fact it establishes." Not a vocabulary for the provider to adopt |
| X-8 | Its interview, with questions about software | Decision support for K-2, specific to one field | **Adapt, on the consumer**, or supply as content | That a Charter can be established with help. The questions are content |
| X-9 | Its launcher, which starts a service per worktree | A deployment arrangement | **Retain as the consumer's own** | See A-16 |
| X-10 | Its override with a named actor and a reason, which cannot dispense with a required review | A worked example of an exception (K-4) | **Retain** | The reference already cites it as such |

**What must not be carried into Charter**, gathered. Each is a consumer's
mechanism, and in each case a legitimate need lies behind it that can be
met another way.

| A consumer's mechanism | The legitimate need behind it | Met in the intended design by |
|---|---|---|
| The local file as the authority for what is in force | Offline work; recovery | A copy that names its revision (WG-10) |
| A service lifecycle owned by the consumer's launcher | An answer where the work is | Any arrangement that provides it (A-16) |
| The consumer's state names and step names as fixed vocabulary | A recipe the consumer can follow | The recipe states them as content (X-7) |
| Fixed guard names | A recipe can require a check | The recipe names a check; the consumer binds it (A-17) |
| "Activate everything" as the default | A useful start with no decisions | A named, deliberately small starting selection (B-7) |
| The consumer's file layout | Interchange | Content alignment, not file shape; Charter's own record already says this (survey) |
| A second copy of kind and relation vocabularies | Validation near the author | The checker, called by whoever needs it (A-14, B-12) |

### 4. What is introduced

Counted across the three: nothing is replaced. Seven things are
introduced, all small.

1. A statement of circumstances on the question (W-1).
2. Adopted force, with its source, on each item of the answer (W-2).
3. A decider and stated basis on an activation (W-2).
4. A description of what changed (W-5).
5. An honest answer to "what did this reference name?" (W-4).
6. A carrier for the kind of statement a practice is (B-5).
7. A governance reference on the records of coordinated work, on the
   consumer's side (X-5).

And one case, not a mechanism: a Charter for work outside software (B-14).

### 5. Evidence against the working concerns

The commission asks that the Architect's concerns be challenged as well
as supported.

- **That Charter avoided structural complexity.** *Against:* Hidden
  Treasure counted 85 decision records, about 56 of them amended, 118
  recorded divergences from Core's implementation, and one decision
  reversed twice (dated; HT-G). Crime Scene found its doctrine precise at
  the top and imprecise below it. Three rows above (A-16, A-17, A-21) show
  a consumer's assumptions inside the provider's design. *For:* nothing
  here needed replacing, the diagnostic design is coherent, and Charter
  corrected A-21 and its authority records itself. *Not assessed:* the
  sources.
- **That Charter's independence explains its manageability.** Not
  testable from this evidence. It remains the plausible explanation the
  Architect called it.
- **That integration would calcify Core's history into Charter.** *For:*
  A-16 and A-17 already exist, and the worklist's alternative "take the
  published contract as the intended one" would fix them. *Against:*
  Charter's own rule is that its model is canonical and Core aligns later
  through a generated client (page 3, R-3), and Open Packs' rule is to
  align to Charter and not to Core. The stated direction in both
  repositories already runs the right way.
- **That Open Packs has become structurally complex.** *For, in the
  form:* content, digests, manifests, source files, presets, graph shards
  and two layouts for graph data in one collection (survey). *Not
  assessed here:* whether that complexity is unnecessary, and anything
  about intellectual loss. Both are the Open Packs specialist's.

## F.5 Evolutionary adoption alternatives (page 7, in full)

Five alternatives, AA-1 to AA-5. The sixth, AA-6, is in F.9, section 5, and this session proposes that it replace AA-4 in the comparison. None is ratified; the choice for existing work is the open matter the Architect names as "initial integration responsibility and transitional activation arrangement".

### 1. Six things that need not coincide

The commission asks that these be kept apart. For this subject they are:

| | What it is, here | Whose | Tied to a release? |
|---|---|---|---|
| **Architectural evolution** | Settling the meanings: what an answer carries, what an activation records, who is the authority for what (page 5; the decisions on page 8) | The Architect, in Wayfinder | No |
| **Engineering dependencies** | What must exist before something else can be built or shown: content that loads, a paired release, a standalone start | Each component | To that component's own releases only |
| **Incremental capability adoption** | A consumer starting to use one collaboration (say K-3) for some of its work | Each consumer | Not necessarily |
| **Transfer of operational responsibility** | The moment at which, for given work, what is in force and what applies are no longer answered by the consumer's own ledger and resolution | The Architect authorises; the reference reserves it to "an authorised transition" | Plausibly, for existing work |
| **Retirement of superseded mechanisms** | Removing a consumer-side copy once nothing relies on it | The consumer's maintainers | After transfer; later is acceptable |
| **Release sequencing** | Which numbered release carries what | The Architect | By definition |

**Interpretation.** Only the fourth is the thing the 4.0/5.0 separation
most naturally protects: existing users' existing work should not change
its governing authority inside a stabilisation release. The first three
can proceed without touching it. The fifth cannot precede it.

### 2. Two thresholds

The commission asks that the prerequisites for an initial useful
collaboration be told apart from those of a complete transfer.

#### What a first useful collaboration needs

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

#### What a complete transfer of operational responsibility needs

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

### 3. Adoption alternatives

Five ways a consumer could come to use the intended collaborations. They
are described for any consumer; Core is the example where one is needed.
They are not exclusive.

#### AA-1. Content first, with no resolution

People and agents use the material directly: a page per pack, and a page
per selected Charter (B-15). No capability is asked what applies.

| | |
|---|---|
| **Gives** | Immediate utility to anyone, with no service. Exercises K-1 and the reading half of K-2. Forces the material to be intelligible on its own (WG-1), which every other alternative also needs |
| **Costs** | No narrowing, no force, no change notice. A page can go stale |
| **Touches** | Open Packs content and rendering. Nothing in Core. Nothing that a release strategy governs |
| **Transitional mechanism** | None |
| **Exit** | None needed. It remains useful afterwards as the human-readable form |

#### AA-2. New work first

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

#### AA-3. Read beside

A consumer asks what applies and records the reference beside its
existing resolution. Its behaviour still follows its own engine.

| | |
|---|---|
| **Gives** | The reference appears in the consumer's records early (X-5), which K-6 needs anyway. Differences between the two answers become visible as evidence |
| **Costs** | Two answers for the same work, one of them ignored. The differences are evidence about two implementations, which the commission says is not the measure of either. It invites reconciling the provider to the consumer. A transitional mechanism with no natural end |
| **Touches** | The consumer's main line |
| **Transitional mechanism** | The comparison itself |
| **Exit** | Must be stated in advance: a date or a question answered, after which it is removed. Without that it is the kind of mechanism "whose continued necessity cannot be established" |

#### AA-4. By kind of content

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

#### AA-5. One transfer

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

### 4. How the alternatives combine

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

### 5. Retirement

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

### 6. What this page does not settle

- **Which consumer integrates first.** The Architect's (D-G; the
  worklist's D-14).
- **When.** Nothing here has a date.
- **How existing activations would be carried over.** Not designed.
- **Anything about Events.** No collaboration on page 5 needed general
  distribution of events; a change fact has a named addressee.

## F.6 The thirteen decisions referred to the Architect

All thirteen, each with question, why it matters, evidence, alternatives, recommendation and what is blocked. They were written in four places and are reproduced in the order written: D-A to D-H (page 3), D-I and D-J (page 4), D-K and D-L with the restatement of the others (page 8), then D-C as amended, D-K as widened and D-M (page 9). **Current status of each is in F.1.** Where a decision cites Q-n, the alternatives are in F.8.

### F.6.1 D-A to D-H, as first written (page 3)

"Blocked" below means: work that cannot responsibly proceed until the
decision is taken. Where nothing is blocked the entry says what proceeds
meanwhile, and what the decision would otherwise be settled by.

#### Summary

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

#### D-A. What the "intended Charter contract" is

**Question.** The worklist asks whether the Charter service's design is
the intended contract that Core adapts to, and where that contract is
described
([entry](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#the-contracts-core-adapts-to)). In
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

#### D-B. May a recipe be the required address of "what applies"?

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
page 2.

**Recommendation.** No. The meaning to fix is: the question is addressed
by the work's stated circumstances, and a recipe with an action is one
such circumstance. How Charter realises that (Q-1 b or another way) is
Charter's design.

**Blocked.** A first consumer that is a direct operation or anything
without a recipe. A Mission-shaped consumer is not blocked. If left
undecided, the question is settled by whichever consumer integrates
first.

#### D-C. Where does force come from?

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
page 2.

**Recommendation.** Q-2 b as the meaning: the author states the adherence
a practice is designed for; adoption states its force here; the answer
carries the adopted force and where it came from. "May not be deselected"
stays a separate fact. Until adoption can state force, an answer should
not present an author's default as binding.

**Blocked.** Not the recalibration itself, which is worth doing under any
alternative. Blocked: carrying force in the answer, and so the
"guarantees are understood" condition for a first integration.

#### D-D. May an item declare its own precedence?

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
[rules of combination](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#rules-of-combination).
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

#### D-E. Which contexts does Charter combine, for now?

**Question.** The disposition places the combination of expectations
within the Charter problem space. For the next step, is it acceptable
that Charter combines only what its pack layers hold and says so, leaving
the terms of an Undertaking and anything outside packs to the asker?

**Why it matters.** The alternative is to build a combiner on six
Candidate rules that rest on one scenario. Deciding "not yet" explicitly
keeps a known limit from being read as the design.

**Evidence.** C-9. The reference's own caution on the rules
([what the design does not yet answer](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#what-the-design-does-not-yet-answer)).
First Assembly's "retain … not a universal rule".

**Alternatives.** Q-3 a, b and c on
page 2.

**Recommendation.** Q-3 a now, with the answer naming the contexts it
considered. Revisit when a second scenario exercises the rules. The two
policy points already on the worklist (whether an Undertaking's terms
bind; what applies where nothing was selected) are unaffected.

**Blocked.** Nothing.

#### D-F. Selected, in force, and whose decision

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
page 2.

**Recommendation.** Q-4 a now: a recorded, asserted basis on each change,
and the dry run as the candidate. Leave Q-4 b to the composition design,
where it is already weighed.

**Blocked.** Nothing for a single user. It should be settled before a
service is shared by people who do not all hold the same authority.

#### D-G. The first Charter outside software, and the first consumer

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
[roadmap](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/roadmap.md#next-a-manual-composition-experiment)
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

#### D-H. Which is the centre?

**Question.** As the two components evolve, which is treated as the
stable thing the rest serves: the service and its resource model, the
neutral answer on what applies, or the catalogue as something people
read?

**Why it matters.** It orders the other choices and says what "Charter
usable on its own" is measured against. It is a statement of direction,
not a design.

**Evidence.** The three routes
and their trade-offs. All of it is this session's analysis.

**Alternatives.** Routes A, B and C; or no stated centre, letting each
repository proceed.

**Recommendation.** B, the answer, as direction. The steps of A and C that
B does not undo can go first; they are listed at the end of page 2.

**Blocked.** Nothing.

### F.6.2 Matters not for decision now, and referrals to others (page 3)

#### Not for decision now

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

#### Referrals that are not the Architect's

Reported to the dispatcher. None was acted on here.

| | Matter | For |
|---|---|---|
| R-1 | **Wayfinder's plan pages are behind Charter's records.** [Strategic direction](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/strategic-direction.md#what-the-direction-says-about-charter) and [dependencies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-integration-dependencies.md#live-governance) still say Charter's ADR-0033 calls the local file "the source of truth" and that the Charter team "has been asked to examine" it. Charter accepted ADR-0084 and ADR-0085 on 5 December 2026, superseding those parts. The pages are plans with dated labels, so this is drift, not error. | Wayfinder's curator |
| R-2 | **Charter's glossary contradicts its own ADR-0084** on the Active Charter (C-13). The [cartography correlation](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/cartography/capabilities-and-realisations.md) already noted it at an earlier revision. | Charter triage |
| R-3 | **A rule that could be misread, noted and not judged a conflict.** Charter's `AGENTS.md` (line 22 on, read directly) says: "The charter's model is canonical. When a shape changes, define the rationalized shape and replace the old one outright: no deprecation window, no legacy reader beside the new one, no 'core first' ordering. `spec-kitty-open-packs` follows the model; core aligns later through the generated client." This session reads it as a rule about data shapes inside Charter's own model, which agrees with ADR-0004. It says nothing about moving operational authority from Core's ledger, which Wayfinder's Decided position reserves to an authorised transition. No material conflict between repository guidance and Wayfinder guidance was found. | The dispatcher, for information |
| R-4 | **Two counts of `required` directives differ**: 50 of 63 counted here over `packs/**/*.directive.yaml`; 47 of 63 in the relayed review note. Probably a difference of scope. | Open Packs content review |
| R-5 | **A hypothesis worth a quick check by someone who knows the sources**: that resolution is a function of packs, activation document and question, and could run without the register (page 1, section 5.1). Q-5 b and Q-10 b rest on it. | Charter triage |
| R-6 | **The two repositories pin each other at commits behind both heads, with no release tag** (P-11). Charter's plan already tracks a paired release candidate (M3). | Charter triage; Open Packs |
| R-7 | **Recalibrating declared force is worth doing under every alternative**, but passing today's values into answers before it is done would mislead (page 1, section 5.2). | Open Packs content review; Charter triage |

### F.6.3 Where this session read a "possible conflict" more narrowly; D-I and D-J; the consolidated list of ten (page 4)

#### Where this session reads a "possible conflict" differently

The triage reports each row as "a report, not a choice". Two of its
possible conflicts look narrower on this session's reading.
**Interpretation**, offered for the Architect to confirm or correct.

- **Revision uptake (triage 5.2).** Charter's ADR-0085 makes live
  adoption the *default* and keeps a pin as an operator's choice. The
  reference's Candidate reading is: "Live adoption is the default. Which
  revision is in force, and whether it is taken up at once, at a boundary
  or only on adoption, is a governance decision by whoever holds the
  authority" ([evolution and applicability](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#evolution-and-applicability)).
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

#### Two further decisions

#### D-I. Revision uptake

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
[recipes and binding governance](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter),
where "work in flight keeps the recipe revision it started with" already
needs it.

**Blocked.** Nothing. If left, a shared service will switch governance
under people who believe they pinned it.

#### D-J. Standalone use as an intended arrangement

**Question.** "Charter stays useful on its own, to any client" is
Decided. Charter's accepted ADR-0011 has its service started by Core, one
per worktree. Is a Charter that needs no other Spec Kitty component to
start it part of the intended contract, so that no reading of the
contract may presuppose Core as the launcher?

**Why it matters.** Deployment is Charter's to decide
([ADR-0006](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/adr/0006-component-contracts-and-semantic-authority.md)).
Independent utility is not. Until the two are told apart, the first
slices of Charter's delivery plan wait on an operator decision (O6) that
is really the application of a direction already given.

**Evidence.** N-5 and N-6, relayed. Page 1, C-3 and section 5.1. The
[dependencies page](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-integration-dependencies.md#1-a-stable-independently-usable-charter):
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

#### One consolidated list

The triage asks for five matters to go to the Architect. Page 3 prepared
eight. Together, without duplicates, ordered by what they block:

| | Decision | Charter triage row | Prepared on | Blocks |
|---|---|---|---|---|
| 1 | What the "intended Charter contract" is, and who settles Charter's meanings | 5.7 | D-A | First automated integration; what a 1.0 contract mints |
| 2 | Standalone use as an intended arrangement | 5.5 | D-J above | Charter's first delivery slices |
| 3 | The first Charter outside software, and the first consumer | (its A1, A2) | D-G | Charter's M4 and M6 |
| 4 | Where force comes from; a suggestion is not a selection | 5.4 | D-C, with N-1 | Force in answers; Open Packs' recalibration |
| 5 | Whether a recipe may be the required address of "what applies" | (not raised) | D-B | A first consumer that is not a Mission |
| 6 | Selected, in force, and whose decision | 5.9 | D-F | A shared service |
| 7 | Revision uptake | 5.2 | D-I above | Nothing |
| 8 | Which contexts Charter combines for now; what applies where nothing was selected | 5.3 | D-E, with N-2; the [worklist entry](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#how-expectations-from-several-contexts-combine) | Nothing |
| 9 | Whether an item may declare its own precedence | (not raised) | D-D | Nothing |
| 10 | Which is the centre: service, answer or catalogue | (not raised) | D-H | Nothing; it orders the rest |

The first three are the ones on which other people's work waits. Number 1
comes first for a second reason, which the triage also gives: until it is
settled, it is not clear whether the remaining questions are the
Architect's to answer or Charter's.

Two of the triage's rows need no decision. Authority over the Active
Charter (5.1) is aligned, with documentation drift in Charter that the
triage and page 3 (R-2) both record. Change notices (5.6) are compatible
as long as carriage stays generic; that a notice does not say *what*
changed is a gap page 1 also found (section 4, X-17 and X-18).

### F.6.4 The decisions restated against the intended collaborations; D-K and D-L (page 8)

The ten on page 4
stand. The second pass changes how four of them are best put, and adds
two. Each entry on pages 3 and 4 keeps its evidence, alternatives and
recommendation; only the differences are given here.

| | Decision | What the second pass changes | Blocks |
|---|---|---|---|
| D-A | What the intended Charter contract is | It can now be put concretely: are the contracts of page 5, once corrected by the Architect, the semantic contract, with Charter's published contract as the technical one? Page 6, section 1 is then the list of differences to examine | Transfer. Not first use |
| D-B | A recipe as the required address | Restated as W-1: the question states circumstances, and a recipe step is one of them | A consumer that follows no recipe |
| D-C | Where force comes from | Restated as R1 against R5: the author states designed adherence, adoption states force. Adds WG-5: a suggestion is never presented as a selection | Force in answers; the meaning of the field Open Packs is recalibrating |
| D-F | Selected, in force, whose decision | Restated as W-2 and W-3 | A shared service; transfer |
| D-I | Uptake | Restated as W-6 and W-7, with "at a stated boundary" as the place where the open question on recipes in flight can later be answered | Transfer |
| D-J | Standalone use as intended | Sharpened by page 6, A-16: a consumer's start-up arrangement is not part of the provider's contract | Charter's first slices |
| **D-K** (new) | **Consumer mechanisms named in the provider's contract** | See below | Nothing now; a 1.0 contract |
| **D-L** (new) | **The shape of adoption for existing work** | See below | Nothing now |

D-D, D-E, D-G and D-H are unchanged.

#### D-K. Consumer mechanisms named in the provider's contract

**Question.** Charter's packs contract fixes names that belong to one
consumer: six built-in guards, and skills that expand to that consumer's
command line. Should the intended contract be free of any one consumer's
mechanisms, so that a recipe names a check and each consumer binds it?

**Why it matters.** This is the commission's concern about calcification
in a place where it has already happened, in a small way. A 1.0 contract
would make it permanent. It also decides whether a second consumer can
use a recipe at all.

**Evidence.** Page 1, C-18, read directly from the schemas. Page 6, A-17
and the table of what must not be carried into Charter. *Limit:* the
decision records that introduced these names were not read; there may be
a reason this session has not seen.

**Alternatives.**

1. *Free of them.* The contract says that a recipe may require a named
   check; names are content, and binding is the consumer's.
2. *Keep them as a declared, closed list for one consumer*, in a contract
   set of its own.
3. *Leave them.* They work for the only consumer there is.

**Recommendation.** The first as the meaning; the second is an acceptable
way to get there. It is Charter's to say how.

**Blocked.** Nothing now. It should be settled before a contract is
called 1.0.

#### D-L. The shape of adoption for existing work

**Question.** For work that a consumer already governs with its own
ledger and resolution, is authority to move once, at a release boundary
(AA-5), or by kind of content (AA-4)? And is running two answers side by
side (AA-3) excluded as a standing arrangement?

**Why it matters.** It decides whether transitional machinery is built at
all, and where. It is the place where "release sequencing" and "transfer
of operational responsibility" meet.

**Evidence.** Page 7, sections 3 and 4.
All of it is analysis; none of the alternatives has been tried. This
session has no current evidence about Core's consuming side.

**Alternatives.** AA-4; AA-5; decide later, with AA-3 excluded now.

**Recommendation.** Decide later. Exclude AA-3 as a standing arrangement
now, because it invites reconciling the provider to the consumer. Ask the
Legacy environment what its work does to the cost of AA-5.

**Blocked.** Nothing. The release planning assumption stands either way.

### F.6.5 D-C as amended, D-K as widened, D-M (page 9)

#### D-C, as amended. Where force comes from

**Question, with its added clause.** When an answer says that a practice
binds or advises, whose statement is that? Three parties speak today
through one field: the author (how much it matters), whoever adopts it
(its force here) and whoever asks for the work (how strictly, for this
work). Are these three statements, each with its own carrier?

**Added evidence.** Section 3 above, relayed. The Charter specialist's
caution (S-2): for a public author's default this is a change of model.

**Alternatives.** Those of page 2, Q-2, and one more: *restore the
requester's setting only* as a preference stated with the work, and leave
the author's value as it is.

**Recommendation.** Three statements. The author's value is importance
and is never force by itself. Adoption states force. A requester's
strictness is a preference within the discretion adoption leaves. This is
a model change and should be decided as one, before anything is built on
the present value.

**Blocked.** As before: force in answers. Not Open Packs' review of what
each author means, which serves any outcome.

#### D-K, as widened

Page 8 asked whether the intended contract should be free of one
consumer's mechanisms, citing two. The specialists add: worktree identity
and consumer configuration on the wire (A-24), a vocabulary guard in Open
Packs that mirrors Core's tests, and the fields listed in section 4. The
question and the recommendation stand. The scope is wider than page 8
said, and part of it becomes D-M.

#### D-M (new). Workflow definitions and practices

**Question.** Is the configuration by which one coordinating tool follows
a recipe (states, guards, paths, prompts, templates) part of the
offering's form and of the Charter domain's meanings, or is it that
tool's own, which an offering may distribute without defining?

**Why it matters.** It decides what "a pack" is for a second consumer and
for a reader with no tool. It decides how much of the present form a 1.0
contract must freeze. It is the largest instance of the commission's
concern that a consumer's history enters the provider. It also bears on
the worklist's entry on recipes and binding governance, which asks how
Mission Type, Mission definition and Charter revisions relate.

**Evidence.** Section 4 above, relayed from the Open Packs specialist.
The reference's own distinction between a recipe and a Mission definition.
Page 1, P-7 and C-18, read directly. *Limit:* nobody has tried to write a
recipe in the reference's sense and derive a tool's definition from it.

**Alternatives.**

1. *All of it is offering.* As now. One form, one place. The form carries
   one tool's lifecycle.
2. *The recipe is offering; the interpreter's definition is the
   coordinating capability's.* The definition names the recipe it follows
   and the interpreter it is for. It may travel in a pack. The Charter
   domain defines neither its states nor its guards.
3. *All of it is the coordinating capability's.* Charter holds no
   recipes. Against the reference's Candidate that Charter holds and
   offers Mission Types.

**Recommendation.** The second. It is the reference's own distinction,
applied. It asks for no move of files now; it asks that the meaning be
settled before the form is frozen or `foundation` is reorganised.

**Blocked.** Page 8's U-7. Nothing else.

#### The consolidated list

Thirteen: the ten of page 4, D-K and D-L of page 8, and D-M. D-C is
amended and D-K widened. Order by what is blocked is unchanged at the
top: D-A, D-J, D-G.

## F.7 Dependencies and recommended initial undertakings (page 8)

U-1 to U-7 as written, with the dependency diagram. U-8 and the adjustments to U-1, U-6 and U-7 follow from page 9. Only U-1 is authorised, in the narrower form quoted in F.1; see F.2, conflict 4. In the diagram, D-J is now decided.

### Dependencies

What needs what. An arrow reads "is needed by". Boxes with a double
border are the Architect's decisions; the letters are those of
page 3 and
page 4.

```mermaid
flowchart LR
    DJ[["D-J standalone use is intended"]]
    DA[["D-A what the intended contract is"]]
    DC[["D-C where force comes from"]]
    DB[["D-B a recipe as the address"]]
    DG[["D-G first Charter outside software; first consumer"]]
    DF[["D-F decider and basis"]]
    DI[["D-I uptake"]]

    U1["U-1 Honest material"]
    U2["U-2 A standing start"]
    U3["U-3 A Charter you can read"]
    U4["U-4 A first Charter outside software"]
    U5["U-5 The answer, stated"]
    U6["U-6 What the answer says of each item"]
    U7["U-7 Foundation means foundation"]

    T1("First useful collaboration")
    T2("Transfer of operational responsibility")

    DJ --> U2
    DG --> U4
    U1 --> U3
    U1 --> U6
    U2 --> U4
    U3 --> U4
    U2 --> T1
    U4 --> T1
    DA --> U5
    DB --> U5
    DC --> U5
    DC --> U6
    U5 --> T2
    U6 --> T2
    DF --> T2
    DI --> T2
    T1 --> T2
    U1 -.-> U7
```

*Dependencies of meaning and of evidence. Not a schedule, and not a
sequence of phases. A dotted arrow is "informs".*

Three things the diagram shows.

- **Two undertakings need nothing from anyone**: honest material (U-1) and,
  once one ruling is given, a standing start (U-2).
- **The first useful collaboration needs no decision about meaning.** It
  needs D-J and D-G, which are rulings about arrangement and content.
- **Every decision about meaning lies on the way to transfer**, and none
  lies on the way to first use. There is time to decide them well, and
  first use is the evidence to decide them with.

### 3. Recommended initial constructive engineering undertakings

Seven, each stated as an objective with its boundary, what it needs, and
what it would show. They are sized to be commissioned separately. None
requires a change to the release strategy, a cutover, a wholesale
restructuring of Open Packs or any change to the Legacy line. Names are
working labels.

#### U-1. Honest material

**Objective.** A reader of the public collection can tell, for each
practice, what it asks, why, the circumstances it is written for and
whether its author means it as a rule or as advice, from the material
alone (K-1, WG-1).

**In.** Reviewing declared adherence against what each author means;
stating applicability; turning a practice's claim to prevail into advice
to adopters. Starting with `foundation`.
**Out.** Any change to the form or to Charter. Restoring historical
content, which is the specialist's separate question.

**Needs.** Nothing. The Open Packs specialist's review is its input.
**Shows.** Whether content improvement alone closes most of the gap
between declared and meant force (page 6, B-3, B-4, B-6).
**Caution.** It should not wait for D-C, and its result should not be
passed into answers as force before D-C (page 1, section 5.2).

#### U-2. A standing start

**Objective.** A person or an agent with no other Spec Kitty component can
start the capability, load a named, paired release of content, and ask
what applies (the first threshold of page 7).

**In.** Charter's planned M1, M2 and M3. A named pair of releases.
**Out.** Anything in Core.

**Needs.** D-J, or the operator ruling it stands in for.
**Shows.** Whether independent utility is real for a first-time user, by
scenario.

#### U-3. A Charter you can read

**Objective.** A selected Charter can be produced as one document a person
reads, with each item's source, and with its force where force is stated
(AA-1; page 2, Q-10 c).

**In.** Rendering from a selection. Stating the revision and date on the
page. Wayfinder's own ways of working as a first subject, as a comparison
and not a replacement.
**Out.** Activating anything. Replacing Wayfinder's ratified page, which
needs the Architect's explicit approval of a transition.

**Needs.** U-1 for the result to be worth reading.
**Shows.** Whether the material and a selection of it are intelligible
with no tool, and what the reference's "a page that people read realises
resolving what applies" asks of the material.

#### U-4. A first Charter outside software

**Objective.** One real Undertaking outside software is carried out under
a Charter established for it, by hand, with every exchange of K-2, K-3 and
K-5 that occurred written down (AA-2; Charter's M4; the manual composition
experiment).

**In.** Establishing the Charter with a decider and a stated basis.
Asking what applies when work is stated and when it starts. Recording
which reference was kept, and what was in fact relied on later to know
what applied (the observation page 3 asks for on reconstruction). Noting
each place the form or the answer strained.
**Out.** Automation. Qualification evidence.

**Needs.** D-G (the content and the choice of case). U-2. U-3 helps.
**Shows.** Generality as a result and not a requirement. Evidence for
D-B, D-C, D-E and D-F from use.

#### U-5. The answer, stated

**Objective.** The semantic contract for asking what applies and for
changing what applies is written to a state the Architect can decide, with
Charter's reading of how its technical contract stands against it.

**In.** Taking page 5, K-2 to K-6, the reference's contracts 2 and 3 and
the Charter specialist's assessment, and producing one statement with its
open points marked. A conformance reading by Charter of its own contract.
**Out.** Changing Charter's contract. Designing schemas.

**Needs.** D-A, D-B and D-C, at least as direction. The Charter
specialist.
**Shows.** Whether the differences found (page 6, section 1) are few and
additive, as this session reads them, or deeper.

#### U-6. What the answer says of each item

**Objective.** An answer says why each item is in it, never presents a
suggestion as a selection, never leaves an unmet requirement silent, and
tells whoever set a hold when it cannot be kept (WG-5, WG-7).

**In.** The gaps Charter's own records and reviews already name (page 4,
N-1, N-3). Additive changes to a 0.x contract.
**Out.** Force, until D-C. Reconstruction.

**Needs.** Nothing for provenance of suggestions, unmet requirements and
the hold notice. D-C for force.
**Shows.** Whether the diagnostic side, already the strongest, can carry
these without a new concept.

#### U-7. Foundation means foundation

**Objective.** Someone adopting the base collection gets what holds for
collaborative work in general, and can add recipes and one tool's
workflow separately.

**In.** Separating, in content, recipes and their checks from rules, and
material specific to one tool's workflow from the rest (page 6, B-8, B-9).
**Out.** Any change to the form. Anything the specialist's continuity
review says would lose meaning.

**Needs.** The Open Packs specialist's findings on continuity and on
which features exist only for one consumer. U-1 informs it.
**Shows.** Whether separation in content gives most of what a separate
library of recipes would, with no change to the model.
**Caution.** This is the one undertaking here that moves content between
packs. The commission does not authorise wholesale restructuring; this
should be commissioned only as a bounded move with its preservation
checked, or not at all.

#### Not recommended as first undertakings

- **Any work in Core's main line**, including recording a governance
  reference on Mission records (page 6, X-5). It is needed for transfer
  and can wait for the Legacy work and for D-L.
- **A side-by-side comparison of Core's and Charter's answers** (AA-3).
- **A resolver for expectations from outside the offering** (page 2,
  Q-3 c). One scenario is not enough to build on.
- **A mechanism for reconstructing earlier governance.** By direction.
- **Values and creeds.**

### 4. Order, if one is wanted

U-1 and U-6 (its first part) can begin on a specialist's word. U-2 waits
on one ruling. U-3 and U-4 follow them and produce the evidence. U-5 runs
beside them and needs the Architect's time more than anyone's
engineering. U-7 waits on the specialist. Nothing here waits on Core.

### Undertakings, adjusted after the specialists replied (page 9)

- **U-1 Honest material** gains two aims from S-1 and S-3: a practice
  states how much it matters and why, apart from what follows from not
  meeting it; and its purpose, applicability and remedies are in the
  practice, not only in relations. It still needs nothing from anyone.
- **U-6 What the answer says of each item** gains a first step that the
  Charter specialist's answer makes possible: a way to resolve without
  the register, since the property exists and only the entry point is
  missing. It also serves AA-6.
- **U-7 Foundation means foundation** waits on D-M as well as on the
  specialist. The specialist recommends folding at the level of content
  and no wholesale restructuring; U-7 should be read within that.
- **A new candidate, U-8: provenance with the practice.** Each practice
  carries where it came from and what it replaced (S-4), starting with
  what the specialist's continuity review has already traced. Content
  only; needs nothing.
- **U-5 The answer, stated** now has a second author available: the
  Charter specialist's decision-ownership table (its section 4.2), which
  this session has not read.

## F.8 First-pass design questions and the three routes (page 2, in full)

The first pass, written from the reference before the supplementary commission. Ten design questions Q-1 to Q-10 and routes A, B and C. They are inputs to the second pass (F.3 to F.7), not its frame. Route B was this session's recommendation as direction; it is not ratified. Read Q-1, Q-7 and Q-10 with F.2, conflicts 2 and 4.

### The questions

#### Q-1. How is "what applies" asked for work that follows no recipe?

The reference: a Mission Type is not a prerequisite (B-7); work is
governed whatever coordinates it (B-3); a realisation can be asked "what
applies without invoking work". As built the question names a Mission
Type and an action (C-4).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Keep the key; add a recipe for direct work.** Open Packs ships a small Mission Type whose one action stands for "work invoked directly". | No contract change. Usable at once. | A recipe becomes the address of every question, which is the thing B-7 says it is not. Authors must scope practices to a recipe that describes no real way of working. |
| b | **A read keyed by the work's stated circumstances.** The asker states facets it knows (kind of work, role, place, optionally recipe and action); the answer says through which facet each item applies. Recipe and action become one facet among others. | Meets B-3 and B-7. Additive: the present read stays as the case where recipe and action are the facets. `appliesThrough` already has the right shape. | Practices need structured applicability; today a directive's `scope` is prose and scope edges start only from an action or a Mission Type (P-6). Which facets exist is a vocabulary that someone must own. |
| c | **Charter answers for the context only; the asker narrows.** The activation-wide answer is the answer; choosing what suits the work in hand is operational selection (B-2), done by the performer. | Simplest. How a person works with a page. No new vocabulary. | Returns everything in force. Open Packs names this as the problem it exists to solve ("floods every LLM session's context"). Fails where a narrow, binding answer is needed. |

*Depends on:* Q-7 (authors must state applicability for b to help).
*Reversibility:* a and c need nothing undone later; b is a commitment to a
facet vocabulary.

#### Q-2. Where does force come from, and how does it reach the answer?

The reference: an item carries its source and its force; force belongs to
whoever adopted the item (B-13). As built: an author's `enforcement` that
resolution does not use, and `required` meaning "may not be dropped"
(C-6, C-7); 50 of 63 directives declare `required` (P-3).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Pass the authored value through.** Each item of the answer carries the directive's `enforcement`. | Small and additive. The asker sees something. | Presents an author's default as the force in this context. With today's content nearly everything reads as binding. Only directives have the field. |
| b | **Two statements, kept apart.** The pack states the adherence a practice is *designed for*. Adoption states its *force here*, per item or per preset, with the layer and the basis that made it so. The answer carries the adopted force and its source, and the author's intent beside it. | What B-13 asks. Makes rule 6 (only whoever made it binding relaxes it) checkable. An honest answer to "what binds and what advises". | A change to the activation document and to presets. Needs the basis of an adoption to be recordable (Q-4). Every existing activation needs a reading of "nothing stated". |
| c | **Force is what adoption already says.** `required` (a preset's must-have or a lock) is the binding force; everything else advises. `enforcement` leaves the semantic role and becomes descriptive text. | No new concept. Uses what resolution already computes. | Fuses "cannot be deselected" with "binds the work"; a practice may be mandatory to *have in view* and advisory to *follow*. Locks are a pack author's, not an adopter's. |

*Depends on:* Q-7 for content. Alternative a before recalibration misleads
(page 1, section 5.2).

#### Q-3. Which contexts does Charter combine?

The reference: governance is contextual; combination belongs within the
Charter problem space; layers "presume an order of layers, which the
direction does not" (B-3, B-4). As built: three ordered levels (C-9).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Keep the three levels; say what was considered.** The answer names the contexts it combined. Anything else (the terms of an Undertaking, a repository's rules, a contract) is combined by the asker. | Nothing new to build. Honest about its limit. Matches First Assembly's "retain". | Combination across the contexts that Charter does not hold is done ad hoc, by each asker, which B-4 places in the Charter problem space. |
| b | **Named contexts in place of fixed levels.** An activation lists the contexts it draws on, in the order that applies to it; a narrower activation (for an Undertaking, say) may build on a wider one. | Removes the fixed class. Lets "the Undertaking is itself a context" be tried. | Still an order. Activation per context is open in the reference. "One Active Charter per project" (C-13) is given up. More to explain to a first adopter. |
| c | **Charter combines what it is handed.** The asker may supply expectations from elsewhere, each with source and force. Charter returns one combined answer and says *not established* where binding items cannot both be met. | Realises B-4 and B-12 fully, including the third answer. Charter stays ignorant of where the extra items came from. | The largest step. The rules it would implement rest on one scenario, one of them never exercised. Trust in supplied force is a new question. |

*Reversibility:* a forecloses nothing. b and c are best decided after a
second scenario exists.

#### Q-4. How are "selected" and "in force" told apart, and whose decision is recorded?

The reference: three things, and activation is an authorised decision
(B-2, X-30, X-44). As built: one write, no actor (C-10, C-11).

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **A dry run is the candidate; a basis is recorded on the write.** Selection is a document a client holds and validates by dry run. Each write that puts something in force may carry who decided and how that authority is established, as the asker states it. | Small. Uses what exists. Keeps Charter out of modelling the organisation: it records a statement, as the reference says the record does. | The candidate lives with the client; two people cannot inspect the same candidate through Charter. The basis is asserted, not verified, which is the reference's present position on identity in general. |
| b | **A selected Charter as a resource of its own.** It can be read, discussed and compared; an activation refers to it. | B-2 as written. Shared inspection. A natural place for a tension explanation and a candidate rationale (X-37, X-39). | New resource, new lifecycle, new questions (can two activations share one?). The composition design ([approach A](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-composition/questions-and-approaches.md)) already weighs this. |
| c | **Leave it to the place of work.** A proposed change to a file, reviewed and merged, is the selection; applying it is the activation. | Zero work in Charter. Familiar where the place is a repository. | Only where the place of work reviews changes. Says nothing for a hosted or shared service. |

#### Q-5. What makes an earlier answer knowable later?

The reference: a reference is kept, not the text; a fingerprint is not
enough unless what it names stays retrievable; no mechanism is to be
chosen prematurely (B-9, B-14). As built: a reference that cannot be
resolved after an update (C-12). **This question is for observation, not
decision**; the alternatives are stated so that an experiment knows what
to watch.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Charter retains.** Earlier pack versions and activation revisions stay readable by their reference. | One place to ask. | Storage and retention policy in the service; conflicts with "one version of each pack" (ADR-0081). |
| b | **The sources retain; the answer names them.** The answer lists each pack's source reference and digest and the activation revision. An earlier answer is re-derived from the sources. | Uses the witness that already exists (P-11; First Assembly "retain"). No history in the service. Gives the local copy a stated purpose: "recovery, comparison". | Needs the resolution to be repeatable outside the live service (the hypothesis on page 1, section 5.1). Someone must keep the activation document's history. Breaks if a source is rewritten. |
| c | **The asker keeps the answer.** The attempt keeps the text it was given. | Robust and trivially simple. Proportionate for light work. | Against the Candidate "the reference, not the text". Copies of governance multiply. |

#### Q-6. Recipes and binding governance

Already on the
[worklist](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter)
with three alternatives and a recommendation ("one responsibility, a rule
per kind"). **Observation** that adds to it: in Open Packs the recipes
`software-dev`, `plan` and `research` sit in the `foundation` pack with 35
directives (P-7), so adopting foundation's rules brings its recipes and
their guards.

| | Addition | Gives | Costs |
|---|---|---|---|
| d | **Separate in content, not in the model.** Recipes move to packs of their own; the kind model and the contract stay as they are. | Much of the benefit of the worklist's "separate library" with no contract change. A Charter can adopt rules without recipes. Makes "a rule per kind" easier to see. | A reorganisation of `foundation` and of every preset that names it. Does not by itself give recipes a different update rule. |

#### Q-7. How does content come to state its force and applicability honestly?

Follows from Q-1 and Q-2. As built: P-3 to P-6.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **Recalibrate in place.** Each directive's `enforcement` is reviewed against what its author means; preferences become `advisory`; applicability is stated as scope edges. | No schema change. Open Packs can start now. | The three-value vocabulary stays ("one enforcement vocabulary is defined once" is an open exit criterion in Open Packs' roadmap). Review of 63 directives by people who know their intent. |
| b | **A carrier for the kind of statement.** A practice says whether it is a rule, a guideline or a preference, apart from how strongly it is adopted. | Matches the reference's "practice, rule, guideline, procedure, paradigm, recipe" and the composition design's kinds of statement. | A schema change in Charter's packs contract. A second classification beside kind. |
| c | **Packs advise; presets bind.** Shipped practices state design intent only. Presets ("strict", "default", "minimal") are where a set of practices is made binding, and an adopter's own preset is where an organisation does it. | Force sits with adoption, as B-13 asks. Makes the difference between presets meaningful. Uses `must_have`, which exists. | Depends on Q-2 b or c. Shipped presets become an authority of a kind: whose? The `default` preset would need to stop meaning "everything". |

#### Q-8. How is generality beyond software shown?

The reference: domain-agnostic by vision; generality "is still a
requirement, not a result". As built: P-8, C-18.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **One real Charter outside software.** The undertaking pack of Charter's M4 slice and the manual composition experiment (an article) are composed as the first. Its strains are recorded. | Evidence in place of argument. Already planned; waits on content from the Architect (C-20). | One case. It tests the model more than the catalogue. |
| b | **Divide `foundation`.** What holds for any collaborative work is separated from what holds for software development. | A catalogue a non-software adopter can start from. Smaller default context for everyone. | Judgement calls on 279 files; churn for every consumer of `foundation`. Premature without a. |
| c | **Nothing until asked.** | No cost. | The software fixtures in the packs contract (C-18) harden as 1.0 approaches. |

#### Q-9. What does a client that only wants the answer have to take?

The reference: establishing and delivering may be carried together; the
neutral answer exists without its native form (B-15); where one stops and
the other starts is to be shown by experiment. As built: C-14.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **As now: one contract.** | Nothing to do. One version to track. | A client that wants "what applies" adopts a 71-path contract with prompts, profiles and model routing in it. |
| b | **Contract sets by purpose.** A governance set (offering, activation, what applies, diagnostics) that stands alone, and an execution-assistance set (prompts, profile selection, model recommendation) that builds on it. | A small stable core for independent use and for a first integration. Draws no boundary between responsibilities, only between things a client may ignore. Charter already has additive contract sets. | A second thing to version. Decisions about which reads belong where. |
| c | **Move execution assistance out** to whatever delivers guidance to a performer. | A clean Charter. | Decides a boundary the Architect has left to experiment. Work with no demonstrated need. |

#### Q-10. In what forms can Charter be used on its own?

The reference: usable by a person with no tooling; a hosted service is one
arrangement, not a prerequisite. As built: page 1, section 5.1.

| | Alternative | Gives | Costs |
|---|---|---|---|
| a | **The service only**, made easy to start (Charter's M1 and M2). | Already planned. | A daemon, a token and a registration for one question. |
| b | **Also a resolver that needs no service.** Given packs and an activation document, answer what applies. | The same answer for a script, a CI job or an offline reader. Enables Q-5 b. The checker shows the packaging is routine. | Rests on an unverified hypothesis. Two ways to get an answer must be kept the same; Charter's "one answer on every surface" (ADR-0083) is the rule that would govern it. |
| c | **Also a Charter as a page.** A selected Charter is rendered as a document a person reads, with each item's source and force. | The reference's own example (Wayfinder's ways of working) becomes producible. Serves the transition the ways-of-working page anticipates. Cheap beside the per-pack pages. | A projection that can go stale; it must say its revision and age. Not narrowed to a piece of work (Q-1 c). |

### Three routes

The questions are not independent. Three coherent combinations follow.
They differ in what is treated as the centre. They are not exclusive, and
none replaces anything.

| | A. Sharpen in place | B. Answer-first | C. Catalogue-first |
|---|---|---|---|
| **Centre** | The service and its resource model, as built | The neutral answer on what applies, as the semantic contract both components serve | The offering as something people read and choose from |
| Q-1 | a (a recipe for direct work) | b (facets; recipe as one) | c (context-wide; asker narrows) |
| Q-2 | a (pass through) | b (author's intent and adopted force apart) | c (presets bind) |
| Q-3 | a | a, then c when a second scenario exists | a |
| Q-4 | a | a, with b open | c |
| Q-5 | watch c | watch b | watch c |
| Q-6 | worklist recommendation | worklist recommendation, with d | d |
| Q-7 | a | a now, c with Q-2 b | c |
| Q-8 | a | a | a, then b |
| Q-9 | a | b | a |
| Q-10 | a | a and b | a and c |
| **Charter changes** | Few, additive | Moderate, additive: a keyed read, force and basis on the activation, contract sets, a resolver | Few |
| **Open Packs changes** | A recipe for direct work; recalibration | Recalibration; structured applicability; recipes apart; presets that mean something | Large: reorganised catalogue, presets, rendering |
| **Serves best** | A first automated integration soon, with a consumer that already thinks in Missions | Any consumer, including directly invoked work and a person with a script; the reference's Candidate model | People and teams adopting ways of working with no tooling |
| **Main risk** | Hardens the recipe-shaped question and an inflated force into a 1.0 contract | Builds toward Candidate semantics that rest on one scenario; more design before use | Weak for automated consumers; narrowing and binding answers stay unsolved |
| **Relation to the reference** | Leaves four gaps of page 1 open or papered over | Closes them, in steps | Closes the "no tooling" gap; leaves the others |

**Interpretation.** A and C are each cheap and each leave the other's
reader unserved. B is the only one in which the answer means the same for
a Mission, a directly invoked operation and a person, which is what the
reference's shared work semantics ask of everything else. B's cost is
mostly in deciding meanings, and those decisions are owed anyway (page 3).

**A sequence that keeps options open** (advice): the steps of A and C that
B does not undo can go first. They are recalibrating declared force
(Q-7 a), separating recipes in content (Q-6 d), a first Charter outside
software (Q-8 a), a Charter as a page (Q-10 c) and a recorded basis on
activation (Q-4 a). The one step of A that B would have to undo is the
recipe for direct work (Q-1 a), and passing today's `enforcement` through
(Q-2 a) is the one that misleads if taken before recalibration.

### What this page does not do

- It allocates nothing. Which repository carries a change is each
  component's to propose.
- It designs no schema, path or file. Those are technical contracts.
- It does not say which consumer integrates first, or when.
- It tests nothing. Each alternative's cost is a reading.

## F.9 Amendments after the specialists replied (page 9)

Sections 1 to 5 and 8 of page 9. Its section 6 (decisions) is in F.6.5 and its section 7 (undertakings) in F.7. Everything here is from dispatcher relays and was not read at source. Read section 4 with F.2, conflict 3.

### Sources

All **relayed** by the dispatcher on 12 December 2026 and **not read
directly** by this session, except where stated.

| Source | Where |
|---|---|
| Charter specialist, extended pass and answers | `spec-kitty/spec-kitty-charter`, branch `claude/charter-service-triage` at `5a118c6` and `a23553d`, `docs/plans/engineering-notes/charter-service-triage-extended-2026-12-12.md`, sections 4.2, 7 and 8 |
| Open Packs specialist, continuity, structure and answers | `spec-kitty/spec-kitty-open-packs`, branch `claude/open-packs-content-review` at `39827ef`, `docs/research/open-packs-content-review-2026-12.md`, section 6 |
| Core's stated intent for its consuming side | The dispatcher's reading of Core `main` at `c38b45f`, `CLAUDE.md`. The dispatcher has no channel to the Legacy environment and has put the question to the Architect |

These are agent sessions started by one dispatcher. They challenged this
session's proposals, which is worth more than agreement; it is still not
independent review.

### 1. The allocation, as challenged

Page 5, section 2 proposed eight responsibilities. The Charter specialist
reports that it "largely survives". Both specialists raised differences.
Each is taken in turn.

| | Challenge | From | Effect |
|---|---|---|---|
| S-1 | The author should state **importance and rationale**, not only designed adherence. Today's single value conflates how much a practice matters with what follows from not meeting it. | Open Packs | **Accepted.** R1 is amended: the author states what a practice asks, why, how much it matters and for what; the adherence it is designed for is one part of that. See section 3 |
| S-2 | Moving force to the adopter turns `required` into a recommendation: **a change of model**, not an addition. | Charter | **Accepted as a fact about cost; the meaning is kept.** Page 2 called this "moderate, additive". It is a model change where an author's value is today applied as force. One qualification, an **interpretation**: where an organisation's own pack requires something through a preset, the publisher of that pack *is* the adopter for that organisation, so that path already is adoption stating force. The change bears on the public author's default |
| S-3 | Discovery on the content alone **fails today**: purpose, applicability and remedies sit in graph edge reasons and in prose that nothing reads. | Open Packs | **Accepted.** Page 6, B-1 ("independent utility as material exists today") is too generous. The files can be read; a practice cannot yet be understood from its own file. B-1 becomes *adapt* |
| S-4 | History with the publisher's source is not enough: **provenance must travel with the artefact**. Meaning was lost when content crossed repositories, and the import ledgers stayed behind. | Open Packs | **Accepted.** The fact table of page 5, section 3 gains a row: where a practice came from, and what it replaced or was folded from, is authored with the practice and kept with it |
| S-5 | Open Packs also publishes one tool's **workflow definitions** (recipes with steps, guards, a lifecycle, templates). That is a different category from practices. Do they belong with the coordination capability's own source? | Open Packs | **A new allocation point and a decision**: section 4 and D-M |
| S-6 | "Records the decision and its basis" is **not built**; "authoritative for what was in force when" is **not built and is the largest gap**: no activation history, version history by label only, a fingerprint that cannot be resolved. | Charter | **Accepted as assessment.** Page 6 gains A-23 below. The allocation stands: the gap is the provider's |
| S-7 | "The format's meaning is the Charter domain's": the **domain**, stated in Wayfinder, or the **component**? | Charter | **Clarified.** The domain. By ADR-0006 the meaning of kinds, relations, force and "in force" is the Charter domain's and is stated in Wayfinder; the component owns the technical contract that expresses it. The same question is D-A |
| S-8 | "Decision support" conflicts with the cascade that writes a suggestion as a selection. | Charter | Already page 6, A-6 and WG-5. No change |
| S-9 | Core's ledger is a competing copy today. | Charter | Already page 6, X-2. No change |

**The note on page 8, section 5, item 4 is superseded**: the allocation
has now been challenged, and stands with amendments S-1, S-3 and S-4.

### 2. Resolution as a function

Page 1 held as a **hypothesis** that resolution is a function of the
packs, the activation document and the question. The Charter specialist
answers from the sources at `914d0e6` (relayed): **yes at the core**. The
resolving and merging code reads only its arguments, and the register and
the pack store enter through two ports. There is no library or
command-line entry for resolution today. Four qualifications came with
the answer:

1. The input is the stored document *after* the cascade. A suggestion has
   by then been written in as a selection, so the function is pure over
   the document and not over what the adopter intended.
2. The store holds one version of each pack. A pin is in the question,
   and the answer still depends on what the register holds.
3. There are explicit refusals: an unreadable pack, and a work budget.
4. The fingerprint digests the closure's files as held, optionally with a
   consumer's configuration file. It is not a content-addressed name of
   the inputs.

**Effect.**

- Page 2, Q-10 b (a resolver that needs no service) and Q-5 b (the sources
  retain, the answer names them) rest on firmer ground: the packaging is
  missing, not the property.
- Qualification 4 weakens Q-5 b as it stands: today's reference cannot
  name its inputs so that they can be fetched again. A reference that
  could would be a change to how the reference is computed, which the
  reference's own contract lists under "may vary".
- Qualification 1 is a second reason for WG-5.

### 3. Force: three statements, not two

Page 5 told two statements apart: the author's and the adopter's. The
Open Packs specialist's history adds a third, and dates the present
state (relayed; not checked here).

**Observation (relayed).**

- The collection's upstream had **no force field**. Strength was graded in
  prose (must, may, should not) and in priority headings.
- It had a **requester-set dial**: for a given task, whoever asked for the
  work set a strictness from 0 to 4 for structural adherence (upstream
  directive 020).
- In one commit in Core (`623057f97`, 30 March 2026, the first
  `enforcement` schema) all three were collapsed into one value set by the
  author. "Lenient adherence" changed from a requester's setting to an
  author's level. No decision record was found for the change.
- `required` was **inflated at birth**: 17 of 19 at that commit. The share
  has since drifted slightly down through deliberate softenings.

**Interpretation.** Three parties each have something legitimate to say
about one practice, and one field cannot carry all three.

| Who | Says | In the intended design |
|---|---|---|
| The author | How much the practice matters and why; the adherence it is designed for | R1, as amended by S-1 |
| Whoever adopts it for a context | Its force here; what may relax it | R5; W-2 |
| Whoever asks for a piece of work | How strictly they want it followed for this work, within the discretion the adopter left | Part of the terms of the work, stated with it; it reaches resolution as part of the circumstances (W-1) |

The third is the reference's "the Undertaking is itself a context"
(Candidate) seen at the scale of one request. It can narrow or relax only
what is not binding: "a request cannot waive a binding constraint merely
by asking for something else"
([contexts that govern work](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#contexts-that-govern-work)).
It is also what a carrier for *preference* would hold, which both
specialists found missing.

**Effect on D-C.** The question gains a clause, and the evidence a
history. See section 6.

**Effect on the working concern about loss.** The specialist reports no
directive lost by identifier and every vanished artefact traced to a
stated fold. What was lost was this *mechanism*: a requester's preference
had a carrier, and has none now. That is evidence for the commission's
distinction between structural migration and intellectual preservation,
and against a general finding of loss.

### 4. Workflow definitions and practices

**Observation (relayed, Open Packs specialist).** The pack form carries
whole kinds and many fields that serve one tool's workflow and do not
carry a practice's meaning: guards with built-in names, a work-package
lifecycle with lane states, Mission Types with steps, path conventions and
expected artefacts, step prompts and document templates, routing by model
identifier, profile settings for concurrency and initialisation, and prose
that names the tool's commands and folders. A vocabulary guard in Open
Packs mirrors Core's tests. The meaning-bearing parts it lists are few:
intent, scope, integrity rules, validation criteria, allowances, a
tactic's steps and failure modes, a paradigm's principles, examples, the
glossary and the prose reasons on relations.

**What the reference already says.** A Mission Type is a reusable recipe,
and "A useful recipe captures four things, and not the trace of one past
run": collaboration logic, conditions, rationale and discretion
([Mission Types](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/undertakings-and-coordination.md#mission-types)).
It also says: "A 'Mission definition' handed to an interpreter is
configuration that a recipe supplies"
([logical architecture](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/logical-architecture.md#authority-over-meanings-and-contracts)).
Holding and offering recipes is the Charter domain's, as Candidate.

**Interpretation.** The reference distinguishes two things that the
existing form publishes as one:

- **a recipe**: how a kind of work may be conducted, readable and useful
  to someone coordinating by hand or with any tool;
- **a definition for one interpreter**: the states, guards, paths, prompts
  and templates by which one coordinating tool follows that recipe.

The first is a way of working and belongs in an offering (R1, R2). The
second is the configuration of a coordination capability. Under the
intended design it is authored by whoever maintains that capability. It
may be *distributed* through the same offering, as content that says
which interpreter it is for, without the form's meaning depending on it.

**Effect.** Page 6, A-17 and B-8 and page 8, D-K and U-7 were each a part
of this. It is put as one decision, D-M, below. Page 8's U-7 should not
be commissioned before it.

### 5. Changes to the assessment and to the adoption alternatives

#### Page 6, added or changed rows

| | Existing thing | Verdict | Reason |
|---|---|---|---|
| A-23 | No history of an activation: its earlier states, who changed it, when (S-6) | **Introduce** | The intended design makes the record of activations the authority for "what was in force when". This is the keeping of the record's own history. It is not the choice of a mechanism for reconstructing governance, which the Architect has deferred; it is the least that any such mechanism would need. The Charter specialist calls it the largest gap |
| A-24 | A consumer's identity and configuration on the provider's wire: worktree identity in the interface, a fingerprint taken over the consumer's configuration files (Charter specialist) | **Extract** | A third and fourth place, beside A-16 and A-17, where a consumer's arrangement is inside the provider. Charter has already ruled their removal (its issue 127, as relayed) |
| B-1 | The material as readable files | **Adapt** (was *retain*) | S-3 |
| B-16 | Remedies for anti-patterns kept only in the reasons on graph relations; 131 of 265 anti-patterns with no good example (Open Packs specialist) | **Adapt** | Content should not depend on its representation to be complete (the commission, section 6.4) |
| B-17 | Two representations of relations, four integrity layers, versions restamped in lock-step, mixed identifier schemes (Open Packs specialist) | **No verdict here** | The specialist recommends folding at the level of content and no wholesale restructuring. This session did not assess it |

#### Page 6, section 5, evidence against the working concerns

- **That Charter was designed independently.** The Charter specialist
  finds this holds only in part: the founding material is a plan to
  extract from Core, and independence came by operator rulings of October
  2026. The residue is bounded and at the edges (A-16, A-17, A-24).
- **That Open Packs lost content.** Against: no directive lost by
  identifier; folds keep substance in the samples read; several upstream
  softenings were deliberate improvements. For: one mechanism lost
  (section 3), one calibration never
  imported, and remedies that now depend on representation (B-16).

#### Page 7, a sixth adoption alternative

> [!WARNING]
> **Correction, 12 December 2026. The text below is left as written.** The
> observation that follows, that in Core the reading of the offering sits
> behind one internal boundary while the activation ledger does not, was a
> relayed reading and does not hold. The client-integration strand (E7)
> read Core at `main` `5db8b1c` and at `v4.0.0rc8` `1d1a0c0` and reports:
> the module named is, by its own text, "for the charter facades and the
> wheel, not as a runtime door"; the offering is reached through a set of
> facades and a number of direct reaches; writers of the activation ledger
> bypass their interface; and the calls that resolve governance for work
> are on no interface. AA-6 remains a coherent alternative, but it needs
> two things that do not exist: a single place on the consumer's side at
> which resolution is asked, and on the provider's side a read that
> resolves a supplied document and stores nothing (today a stored document
> becomes the record, by Charter's ADR-0084). It is dearer than this text
> says. E7's finding was relayed to this session and not read at source.

**Observation (relayed, dated).** In Core at `c38b45f` the reading of the
offering is reported to sit behind one internal boundary, and the
activation ledger is not: its switch is described there as work for the
successor architecture and not for the 4.0 line. This is evidence of
Core's current intent. It is not a constraint on this design.

**AA-6. By responsibility.** Resolution (R6) transfers before the record
of what is in force (R5). The consumer keeps its ledger as the
operational authority for what is in force, and asks the capability to
resolve against a document the consumer supplies.

| | |
|---|---|
| **Gives** | One authority per fact throughout: the ledger for what is in force, the capability for the answer. No second answer to compare. Uses a property the Charter specialist confirms (section 2). Matches a boundary reported to exist already on the consumer's side |
| **Costs** | The capability resolves against a document it does not keep, so WG-3 (a decider and basis) and WG-7 (nothing silently switched) stay with the consumer's ledger for the duration. The cascade qualification of section 2 applies: the document must be the adopter's, not a rewritten one. Needs a resolver that runs without the register, which does not exist |
| **Touches** | The consumer's offering boundary, in its main line |
| **Transitional mechanism** | The mapping of the consumer's ledger to the document. Charter's own description of that document already says: "Core keeps its own files and maps them to and from this document" (Charter `contracts/charter/schemas/ActivationConfig.yaml`, read directly) |
| **Exit** | Transfer of R5. The mapping is then retired or becomes the local copy's form |

**Interpretation.** AA-6 is a better-founded form of what page 7 called
AA-4 (by kind): it splits along a responsibility the design already
distinguishes, and not along kinds of content. It should replace AA-4 in
the comparison. The recommendation of page 7 is otherwise unchanged:
content first and new work first now; for existing work the choice is
later, and is now between AA-6 followed by a transfer of R5, and AA-5.

### 8. Still open

1. This session has not read either specialist's second report directly.
   Everything in this page is from relays.
2. The count of `required` directives is still given two ways (50 and 47
   of 63). The specialist's figure is its own to explain.
3. Whether Core's offering boundary is as reported is with the Architect,
   for the Legacy environment to confirm.

## F.10 Evidence the decisions cite (pages 1 and 4)

The baseline statements B-1 to B-17, the observations C-1 to C-20 (Charter) and P-1 to P-12 (Open Packs) with their sources, the first reading of the contract against the reference, what follows for each component, and the first-round peer findings N-1 to N-9. Sections D and E of the consolidated report hold the specialists' fuller evidence; this is only what Wayfarer's decision support rests on.

Short names for sources: *Charter* is `spec-kitty/spec-kitty-charter` at
`914d0e6`; *Open Packs* is `spec-kitty/spec-kitty-open-packs` at `f3349a7`;
paths under those names are in those repositories. *ROS* is
[Rosetta's synthesis](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/operation-rosetta/00-synthesis.md) (Charter at
`acb4b140b`, Open Packs at `f608be11b`). *HT-G* is
[Hidden Treasure's governance evidence](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/hidden-treasure/existing-capabilities-governance-and-events.md)
(Charter at `3c2d7f6a6e`, Open Packs at `f3349a75a4`). *FA5* is the
[First Assembly synthesis](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/first-assembly/5-synthesis.md). *CS-A* is
[Crime Scene's Charter addendum](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/crime-scene/charter-addendum.md)
(Charter at `174a07290`).

### 1. The baseline

What the reference at `5722e8f` asks, sorted by standing. This is a
reading aid; the pages linked are the reference.

#### Decided

| | Statement | Where |
|---|---|---|
| B-1 | Charter stays useful on its own, to "any client, agent or human", with the test a scenario and not a feature list. | [Charter domain](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#purpose-and-scope) |
| B-2 | Offering, Charter and Activation are three things. Selecting puts nothing in force. Selection is decision support. | [Offering, selection and activation](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#offering-selection-and-activation) |
| B-3 | Governance is contextual and not solely a property of a profile. Work is governed whatever coordinates it. | [Contexts that govern work](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#contexts-that-govern-work) |
| B-4 | Combining expectations from several contexts belongs within the Charter problem space. Five things are distinguished: applicability, normative strength, compatibility and conflict, authority to establish or relax, and resolution or referral. Neither "most restrictive wins" nor "most specific wins" is universal. An unresolved conflict is surfaced. | [Establishing what applies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#establishing-what-applies) |
| B-5 | Applicability is not compliance. Charter expresses expected adherence; others observe and respond. Desirability, obligation and enforcement are kept apart. | [Proportionate enforcement](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#proportionate-enforcement) |
| B-6 | Charter says the *kind* of authority a rule requires; the organisational domain says who holds it. | [Three responsibilities](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#three-responsibilities) |
| B-7 | A Mission Type is a reusable recipe, never a prerequisite for work; advisory unless governance requires it. | [Mission Types](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/undertakings-and-coordination.md#mission-types) |
| B-8 | The Charter service is the intended authority for what is in force; a local copy never competes. Intended authority transfers no operational authority until an authorised transition. | [Authority and local copies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#authority-and-local-copies) |
| B-9 | Governance is live. Being able to say what applied earlier is a second capability beside it; a fingerprint is not enough unless what it names stays retrievable. Revision selection is a governance concern. No reconstruction mechanism is to be chosen prematurely. | [Live governance and historical provenance](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#live-governance-and-historical-provenance) |
| B-10 | A component owns its technical contract; a domain responsibility owns the meaning the contract expresses. A consumer adapts to an intended, governed contract, and may show that the contract has a real defect. | [ADR-0006](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/adr/0006-component-contracts-and-semantic-authority.md), [ADR-0004](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md) |
| B-11 | Verification and enforcement may be provided by external actors and systems; a practice met elsewhere needs to be able to say so. | [External controls](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#external-controls) |

#### Candidate

| | Statement | Where |
|---|---|---|
| B-12 | "What applies here?" has three answers: *these apply*, *nothing applies*, *not established*. "Could not ask" is none of them. | [Rules of combination](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/contextual-governance.md#rules-of-combination) |
| B-13 | To be combined at all, an item carries its source and its force. Force belongs to the item and the authority behind it, not to its position among contexts. Six rules of combination, from one scenario. | Same |
| B-14 | The answer is obtained when work is stated and when each attempt starts. The attempt and any acceptance keep a reference that names the revision of the governing content, not the text. | Same; [asking what applies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/collaboration-catalogue.md#2-asking-what-applies) |
| B-15 | *Establishing what applies* and *delivering guidance to the performer* are two responsibilities that may be carried together; the neutral answer must exist without its native form. | [Logical architecture](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/logical-architecture.md#carried-together-and-not-fused) |
| B-16 | Charter holds and offers recipes; recipes and binding governance behave as one responsibility with a rule per kind. | [Charter domain](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#purpose-and-scope) |
| B-17 | The composition exchanges X-36 to X-46: interview definition, candidate Charter, recommendations, tension explanation, reassessment notice, selection decision, value declaration. | [Charter composition exchanges](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/domain/charter-domain.md#charter-composition-exchanges) |

#### Open on the worklist

- Whether the Charter service's design is the intended Charter contract,
  and where that contract is described
  ([the contracts Core adapts to](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#the-contracts-core-adapts-to)).
- Whether recipes and binding governance are one responsibility
  ([recipes and binding governance](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter)).
- Whether the rules of combination stand; whether the terms of an
  Undertaking bind; what applies where nothing was selected
  ([how expectations combine](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#how-expectations-from-several-contexts-combine)).
- Left to solution design: which repository carries which responsibility,
  which consumer integrates first, who maintains local copies, activation
  per context, how a practice says it is met elsewhere, how expectations
  reach an actor invoked directly.

#### What First Assembly added that bears here

**Observation.** First Assembly allocated nothing to a repository. Of the
existing governance capabilities it read: pack pin and digests *retain*;
layered composition *retain*, "not a universal rule"; resolution, delivery,
change and reconstruction *adapt* ("the answer carries a reference and
force per item; delivery per attempt; three answers kept apart; the
reference travels with the work"); the service's revision and fingerprint
*compose*, "as intended authority only"; recipe definitions and gates
*adapt* ("per state the shared fact it establishes; per guard its force").
It says of itself that "force per item is not carried by anything that
exists" and that the packs "get two requirements"
(FA5, [section 2h](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/first-assembly/5-synthesis.md#2h-realisation-and-alternatives)
and section 4). These verdicts are Candidate advice.

### 2. Charter at `914d0e6`

**Observation**, each with its source.

| | What is there | Source |
|---|---|---|
| C-1 | A Java service on an OpenAPI 3.1 contract, `0.2.0-SNAPSHOT`, 71 paths in two trees (`/packs/…` and `/activations/…`). Two contracts versioned apart (charter and packs). Only release candidates exist. | Charter `contracts/charter/openapi.yaml`, `contracts/charter/paths/`; `docs/api/compatibility.md` (survey) |
| C-2 | The repository's own status text is stale ("No code lives here yet"); its decision records and the delivery plan of 1 December are the as-built record. | Charter `docs/README.md` (survey); relayed by the Charter triage session |
| C-3 | Core is not a consumer: "Until the service is incorporated into core, core is not a consumer of the service or its contract". | Charter `.kittify/charter/charter.md` (survey); HT-G headline 1 |
| C-4 | **The read that says what governs work is keyed by Mission Type and action**: `GET /activations/{activationId}/missionTypes/{missionType}/actions/{action}/context`. Each item says through which part it applies: `action`, `mission_type` or `project`. An activation-wide artefact listing and a role-keyed profile selection also exist. No read takes a description of work that follows no recipe. | Charter `contracts/charter/paths/activations_activationId_missionTypes_missionType_actions_action_context.yaml`, `schemas/EffectiveActionContext.yaml` (read directly) |
| C-5 | **An item of the answer carries** kind, id, pack, level, state, `required`, `policy`, reason and `appliesThrough`. The answer carries the activation's `revision`, a `governanceFingerprint` over the packs of its closure, the tensions in force and a report of what was skipped. | Charter `contracts/charter/schemas/EffectiveContextArtifact.yaml`, `EffectiveActionContext.yaml` (read directly) |
| C-6 | **`enforcement` is not on the item.** It is on the directive's own schema, one further read away, and for directives only. In the service's main sources the word occurs only under `service/packs` (domain, storage, API), not in the activation or resolution modules. | Charter `contracts/charter/schemas/Directive.yaml`; search of `service/**/main` (done directly). Consistent with CS-A at `174a07290`: "stored, never read by resolution" |
| C-7 | `required` is true "when a governing preset requires it or a pack locks it": it says a selection may not be dropped. `policy` is the pack's mutability level (`open`, `extendable`, `locked`). Neither states how strongly the item bears on the work. | Charter `contracts/charter/schemas/EffectiveContextArtifact.yaml`, `ArtifactPolicy.yaml` (read directly) |
| C-8 | Failure and absence are told apart to a degree: unknown Mission Type or action is a 404; a Mission Type not in force answers an empty context and says so; an offering that cannot be read or a closure that cannot merge is a 500; a tension "never refuses a read or a write". | The same path file; `schemas/ActivationTensions.yaml` (read directly) |
| C-9 | Contexts are three fixed levels, `built-in`, `org`, `project`, merged in that order; the winning level's version is the one in force. One Active Charter per project. | Charter `contracts/charter/schemas/PackLevel.yaml`; `docs/glossary/charter/README.md` line 60 (read directly) |
| C-10 | The activation document holds `packs`, `selected`, `deactivated` and `languages` (programming languages). The activation schemas carry no actor, approver or basis of authority. Access is one bearer token per worktree. | Charter `contracts/charter/schemas/ActivationConfig.yaml`, `Activation*.yaml` (read directly); HT-G headline 7 |
| C-11 | There is no selected-but-not-in-force state. Writes have a dry run. | [Composition reconciliation](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-composition/reconciliation.md); Charter ADR-0081 (title and description read directly) |
| C-12 | ADR-0084 (accepted 5 December 2026): "The service's stored activation document is the authoritative active charter"; a local copy is optional. ADR-0085 (same day): governance is live; a deliberate version pin is an operator's choice; "The service as built does not yet honor this"; "what applied to earlier work can be cited but not reconstructed". Both cite the Architect's direction of 1 December. | Charter `docs/adr/0084-…md`, `0085-…md` (read directly) |
| C-13 | Charter's own glossary still defines the Active Charter as "The project's local `activation.yaml` is the source of truth". | Charter `docs/glossary/charter/README.md` line 60 (read directly) |
| C-14 | A separate read renders a step's prompt; others select a profile for a role or a step and recommend a model for a task type. | Charter `contracts/charter/paths/…_prompt.yaml`, `…_profile-selection.yaml`, `…_model-recommendation.yaml` (listed directly); ADR-0078, ADR-0080 (survey) |
| C-15 | The contract is not an event producer; a change is noticed by a changed fingerprint or ETag, and a pack registration reports the activations it affects. | Charter `README.md`, ADR-0085 context (read directly); survey |
| C-16 | Values, creeds and impact annotations are decided and not built; tension is built. | Charter first-light reconnaissance synthesis (survey); ROS section 1 item 10 |
| C-17 | A whole-pack checker runs as one jar "with no service to build or start". | Charter `docs/guides/check-packs.md` (survey) |
| C-18 | Software-specific fixtures in the packs contract: six `builtin:` guard names (among them `spec-kitty-pre-review`), skills that expand to a `spec-kitty` command line, `languages` as programming languages. | Charter `contracts/packs/schemas/guard.schema.json`, `skill.schema.json`, `contracts/charter/schemas/LanguageToken.yaml` (read directly) |
| C-19 | One malformed pack makes the whole offering unreadable; recorded as an open question in Charter. | [Dependencies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-integration-dependencies.md#a-known-limitation); Charter `docs/plans/open-questions.md` row 36 (survey) |
| C-20 | Charter's delivery plan has six slices. M4 "A composed charter for the undertaking" waits on the Architect for its content (decision A2); M6 "First automated integration" waits on the Architect for the first consumer (A1, Wayfinder's D-14). | Charter `docs/plans/charter-delivery-2026-12-01.md` sections 2, 3 and 6 (headings and decision table read directly) |

### 3. Open Packs at `f3349a7`

**Observation**, each with its source.

| | What is there | Source |
|---|---|---|
| P-1 | A stated division: content, presets and guides here; schemas, structure, validation, resolution, the relationship graph and activation in Charter. "This repository aligns to the charter (spec-kitty-charter), not to spec-kitty core." | Open Packs `docs/architecture/vision.md`, `AGENTS.md` (survey) |
| P-2 | Nineteen packs: seven at level `built-in` (a content-free distribution pack and six members), twelve at level `org`, none at `project`. No released version; "Nothing here is versioned for production use yet." | Open Packs `packs/*/pack.yaml`, `README.md` (survey) |
| P-3 | **Declared force**: 63 directive files; `enforcement: required` in 50, `lenient-adherence` in 10, `advisory` in 3; 19 carry `explicit_allowances`. | Counted directly over `packs/**/*.directive.yaml` |
| P-4 | A relayed interim finding of the content review: several `required` directives are preferences or personas; the `default` preset makes every built-in artefact effective. Its count (47 of 63) differs from P-3; the difference is not reconciled here. | Relayed by the dispatcher, 12 December 2026; not verified here |
| P-5 | The `minimal` preset activates directives 001, 010, 024, 028 and 030. It does not activate `DIRECTIVE_056`, whose own scope says "Where other doctrine contradicts it, this directive prevails." | Open Packs `packs/built-in/presets/minimal.yaml`, `packs/foundation/directives/056-purpose-before-proxy.directive.yaml` line 11 (read directly) |
| P-6 | Applicability is authored as graph edges: 331 `scope` edges, 646 `suggests`, 506 `requires`, 6 `tension`. A directive's own `scope` field is prose. | Counted by the survey over the graph files |
| P-7 | Mission Types are pack artefacts (`software-dev`, `plan`, `research`, `documentation`, `qa`, `cave-dev`); `foundation` also ships guards, lifecycles and routing catalogues. Other packs contribute steps to another pack's Mission Type. | Open Packs `packs/foundation/`, `packs/spdd/missions/software-dev` (survey) |
| P-8 | Content is software engineering throughout. `writing` and `planning-analysis` are the least specific and still sit in a software-project frame. No pack for work outside software exists or is proposed. | Survey, section 7; Open Packs `docs/packs/catalog-proposal.md` |
| P-9 | Packs are plain YAML and Markdown under a permissive licence. Generated pages per pack and a documentation site exist. Composition, activation and step-scoped context exist only through Charter or the CLI. | Open Packs `README.md`, `docs/packs/`, `docs/architecture/overview.md` (survey) |
| P-10 | `packs/internal` is the project's own governance for its contributors, "never shipped to consumers", kept beside the public packs and registered for this repository's own use. | Open Packs `packs/internal/README.md` (survey) |
| P-11 | The two repositories pin each other by commit, each behind the other's head: Open Packs proves its packs against Charter `acb4b140`, with no release tag; Charter fetches packs at Open Packs `1692a3b1`. | Open Packs `charter.lock.yaml` (read directly); Charter `packs/open-packs.lock.yaml` (survey) |
| P-12 | *Dated.* Core pins an older, monolithic `built-in` and cannot load the head content. | HT-G headline 3, at the same Open Packs revision; not re-checked |

### 4. Where the two meet the baseline

**Interpretation.** One row per collaboration the reference describes,
against what was observed.

| Exchange in the reference | Nearest thing as built | Fit |
|---|---|---|
| X-29 "What applies to this work, here, now?" | The action-context read (C-4) | The question can be asked without invoking work. It cannot be asked without naming a recipe and one of its actions. For work that follows no recipe the asker either borrows a Mission Type as an address or takes the activation-wide list, which is not narrowed to the work. |
| X-16 the answer, "with its source and its force" | Items with pack, level, reason and `appliesThrough` (C-5) | Source: carried. Force: not carried (C-6, C-7). An asker cannot tell from the answer what binds and what advises. |
| The three answers (B-12) | 200 with items; 200 empty with a named reason; 404; 500 (C-8) | *These apply* and *nothing applies* can be told apart, and "could not ask" is a failure, not an empty answer. *Not established* has no counterpart: an authored tension is reported and nothing is ever withheld on its account. |
| A reference naming the revision (B-14) | `revision` and `governanceFingerprint` (C-5) | The reference exists and ties the answer to the document and the packs. What it names is not retrievable after an update (C-12). |
| X-19 resolution diagnostics | `reason`, the skipped report, `appliesThrough`, tensions with their reconcilers | Strong. This is the most complete part. |
| X-30 change to governance in force, "an authorised decision" | A write of the activation document (C-10) | The change is recorded; whose decision it was, and on what basis, is not. |
| X-44 selection, apart from activation (B-2) | None; a dry run of a write (C-11) | No carrier for a Charter that is selected and inspectable but not in force. |
| X-31 offering revision | Pack registration, reporting affected activations (C-15) | Fits. |
| X-17, X-18 a definition or the governance in force changed | A changed fingerprint or ETag, seen by whoever asks again (C-15) | A change can be noticed. *What* changed is not said, and nobody is told. |
| X-36 to X-43, X-45, X-46 composing with values | Tension built; values, creeds, interview and candidate not (C-16) | Mostly absent, by Charter's own record. |
| Delivering guidance, apart from the neutral answer (B-15) | The context read and the prompt read are two reads (C-14) | Fits the separation. Whether profile selection and model recommendation belong with Charter is not settled by the reference. |
| Contexts and combination (B-3, B-4) | Three ordered levels and a winner (C-9) | One realisation of rules 2 and 6 where contexts are layered, as the reference already says. The Undertaking, the place of work and anything outside packs are not contexts here. |
| Recipes (B-7, B-16) | `mission_type` is one activatable kind among thirteen | Fits "one responsibility". The update rule is the same for a style hint and a running recipe (HT-G; [worklist](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/open-decisions.md#recipes-and-binding-governance-in-charter)). |

### 5. What follows

#### 5.1 Independent utility

**Interpretation.** The reference's test is a scenario: can a person or an
agent, with nothing else, reach a goal of their own or learn how to (B-1)?
Three separate utilities are present, and they are not equally reachable.

- *Checking a pack* is reachable today with one jar and no service (C-17).
- *Reading ways of working* is reachable today in Open Packs as files and
  generated pages (P-9), for a reader who can cope with nineteen packs of
  software doctrine and a declared force that is mostly `required` (P-3).
- *Asking what applies* needs a running service, a token, registered packs,
  an activation and a Mission Type to address (C-4, C-10;
  [dependencies](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/plans/charter-integration-dependencies.md#1-a-stable-independently-usable-charter)).

**Interpretation.** The reference also says that "establishing what applies
is not a component" and that a person who has read the rules has
established it. Read with the Wayfinder example on the Charter domain page,
a Charter that is *a page a person can read* is a legitimate realisation.
Neither component produces one: there is a page per pack and none per
selected Charter.

**Hypothesis.** The resolution that the service performs is a function of
three inputs: the packs, the activation document and the question. If that
is so, it could be offered without the register and without a daemon, in
the way the checker already is. This was not verified in the sources.

#### 5.2 Collaborative responsibilities

**Interpretation.** The reference puts force with "whoever adopted the
item" (B-13,
[logical architecture](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/architecture/logical-architecture.md#the-responsibilities)).
Three parties then have three different things to say about one practice:

| Party | Can say | Says it today through |
|---|---|---|
| The author of the practice (Open Packs) | What adherence the practice is designed for, when it applies, how it goes wrong | `enforcement`, `scope` prose, `scope` edges, `explicit_allowances` |
| Whoever adopts it for a context (an authority the organisation locates) | That it binds here, or advises here, and what may relax it | A preset's `must_have`, a pack lock, a selection; with no name attached |
| The domain that resolves (Charter) | What applies to this work, with each item's source and adopted force | The context read, without force |

Open Packs' own decision record is titled "directive enforcement is a
pack-supplied default" (Open Packs ADR `2026-11-18-1`, title only; the
body was not read). **Interpretation:** that title and the reference agree.
The author proposes; adoption decides. What is missing is the place where
adoption states force, and its arrival in the answer.

**Interpretation.** Until then two faults compound. The author's default is
inflated (P-3, P-4), and it is inert (C-6). Fixing either alone makes
things worse for a while: carrying today's values into the answer would
tell every asker that nearly everything binds.

**Observation.** `DIRECTIVE_056` claims in its own text to prevail over
other doctrine, and a shipped preset does not activate it (P-5).
**Interpretation:** precedence stated by an item about itself has no
standing under rule 6 of the Candidate rules, where only whoever made
something binding may relax it, and no carrier in the model. In Wayfinder
the same directive prevails because the Architect directed it
([source record](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/context/architect-direction-2026-12-08-purpose-before-proxy.md)),
which is adoption by an authority. The pack has only the sentence.

#### 5.3 Capability boundaries

**Interpretation**, against the exclusions on the Charter domain page.

- *Who holds authority.* Charter rightly models no organisation. But the
  reference asks it to name the *kind* of authority a rule requires (B-6),
  and to treat activation as an authorised decision. No carrier exists for
  either (C-10). The gap is small: a kind on a rule, and an attributable
  basis on a change.
- *Enforcement.* Guards and lifecycles ship as pack content and six guard
  names are fixed in the packs contract (C-18, P-7). As recipe
  configuration that a coordinating tool interprets, this sits within "a
  recipe supplies configuration". The fixed names tie the contract to one
  tool's mechanisms.
- *Delivery and execution.* Prompt assembly, profile selection and model
  recommendation (C-14) go beyond saying what applies. The reference
  allows establishing and delivering to be carried together and has not
  drawn the line ("let the experiment show"). No fault is claimed. It
  matters for independent utility: a client that only wants the answer
  should not need the rest.
- *Contexts.* "One active charter per project; there is no separate
  per-mission charter" (C-9, C-13) is a decision inside Charter that the
  reference leaves to solution design (activation per context) and that
  the Candidate "the Undertaking is itself a context" would press on.

#### 5.4 Semantic contracts

**Interpretation.** By ADR-0006 the OpenAPI contract is Charter's to own,
and the meaning of *what applies*, *force*, *in force* and *selected* is
the Charter domain's, stated in Wayfinder. The table in section 4 is in
effect a first conformance reading of the technical contract against the
semantic one. Two things about it:

- The semantic contract it was read against is itself mostly Candidate
  (B-12 to B-17). Charter cannot be said to fall short of something not
  yet decided.
- The worklist's alternative "take the Charter service's published
  contract as the intended one" would, read literally, make the recipe-keyed
  question, the absent force and the three fixed levels part of the
  intended contract, and every difference Core's to close.

#### 5.5 Evolutionary opportunities

**Interpretation.** Things that exist and could carry more than they do:

1. The contract is at 0.x with a stated rule for breaking changes, and
   Charter has "additive contract sets" (ADR-0009, title only). Additions
   to the answer are cheap now and dearer after 1.0.
2. `appliesThrough` already names the part of the rule that made an item
   apply. It is the natural place for further ways of applying.
3. The dry run of a write is most of a candidate Charter (C-11).
4. Packs are addressed by Git reference and tree digest (P-2, P-11;
   FA5 "retain"). That is a witness that survives the service.
5. Presets with `must_have` are an existing place where adoption states
   force (P-3, section 5.2).
6. The generated page per pack shows that rendering from source is
   routine in Open Packs; a page per selected Charter is the same
   technique on a different input.
7. Charter's M4 slice and the manual composition experiment are a ready
   occasion for a first Charter outside software (C-20, P-8).

### First-round peer findings (page 4)

#### Sources

| Source | Where | How it was used here |
|---|---|---|
| Charter service triage | `spec-kitty/spec-kitty-charter`, branch `claude/charter-service-triage` at `afec6f7`, `docs/plans/engineering-notes/charter-service-triage-2026-12-12.md` | Section 5 (nine alignment rows) read directly. The rest as relayed. Its findings T4 to T9 and its citations of First Light (A1, A2) were not re-checked |
| Open Packs content review | `spec-kitty/spec-kitty-open-packs`, branch `claude/open-packs-content-review` at `901c5c3`, `docs/research/open-packs-content-review-2026-12.md` | As relayed only. Not read |
| Doc Kitty triage | `spec-kitty/doc-kitty`, branch `claude/doc-kitty-triage` at `e9e10fa` | As relayed only. Not read |

All three are agent sessions started by the same dispatcher. Agreement
between them and this session is not independent corroboration.

#### What the peer findings add

**Observation (relayed).** Facts this session did not have:

| | Finding | From | Bears on |
|---|---|---|---|
| N-1 | The cascade writes the target of a `suggests` edge as `selected`, so a suggestion arrives looking like a choice. An unmet `requires` is silent. An anti-pattern reads like guidance. | Charter triage, citing First Light A2 D1, D4, D9; consistent with [Crime Scene](https://github.com/spec-kitty/wayfinder/blob/5722e8f/docs/research/crime-scene/charter-addendum.md) at an earlier revision | D-C; Q-2 |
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

## F.11 What remains unresolved, and what could not be included

1. **Nothing was run.** Every reading of behaviour is from contracts,
   decision records, plans and earlier reports.
2. **The semantic contract that F.4 assesses against is this session's
   own** (F.3), built on Candidate statements of the reference, and it now
   needs the corrections of F.2.
3. **Core was not read.** Its rows are dated and second-hand. Whether
   Core's reading of the offering sits behind one boundary while its
   activation ledger does not is a relayed reading awaiting confirmation
   from the Legacy undertaking.
4. **The specialists' second reports were not read at source** by this
   session; F.9 is from relays.
5. **Two counts of `required` directives** remain unreconciled (50 of 63
   counted here over all packs; 47 of 63 from the Open Packs specialist).
6. **Values, creeds, and enabling and resisting forces were not designed
   for** (F.2, conflict 6 and F.2.2).
7. **No scenario outside software, or mixed-domain, has been carried
   out.** The COBOL-to-Java migration book has not been examined by this
   session.
8. **Not included here:** the README of the Wayfarer pages (commission,
   method, limits; summarised in F.0), page 3's summary table and page
   4's list of sources (both superseded by F.1 and F.9), and the
   first-pass "finding in brief". Nothing substantive was omitted on
   purpose.
9. **Not reviewed.** No one other than this session has checked this
   section against the pages it reproduces, beyond the mechanical checks
   recorded in the commit.
