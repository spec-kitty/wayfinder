---
title: "Wayfarer, page 9: the specialists' replies, folded in"
description: "Amendments to pages 5 to 8 after the Charter and Open Packs specialists answered: the allocation as challenged, the pure-function answer, force as three statements, workflow definitions against practices, a sixth adoption alternative, and two decisions changed or added."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, wayfarer, charter, open-packs, amendment]
related:
  - research/wayfarer-charter-open-packs
  - architecture/domain/undertakings-and-coordination
  - architecture/candidate-realisations
  - plans/open-decisions
---

# Wayfarer, page 9: the specialists' replies, folded in

> [!NOTE]
> **An amendment record by the same agent session.** Pages 5 to 8 were
> drafted before the two specialist sessions had answered. Their answers
> then arrived as relays from the dispatcher. This page says what they
> change. Pages 5 to 8 carry short pointers to it and are otherwise left
> as written, so that what was said before and after the challenge can be
> told apart. As before: advice, nothing decided, nothing run.

## Sources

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

## 1. The allocation, as challenged

Page 5, section 2 proposed eight responsibilities. The Charter specialist
reports that it "largely survives". Both specialists raised differences.
Each is taken in turn.

| | Challenge | From | Effect |
|---|---|---|---|
| S-1 | The author should state **importance and rationale**, not only designed adherence. Today's single value conflates how much a practice matters with what follows from not meeting it. | Open Packs | **Accepted.** R1 is amended: the author states what a practice asks, why, how much it matters and for what; the adherence it is designed for is one part of that. See [section 3](#3-force-three-statements-not-two) |
| S-2 | Moving force to the adopter turns `required` into a recommendation: **a change of model**, not an addition. | Charter | **Accepted as a fact about cost; the meaning is kept.** Page 2 called this "moderate, additive". It is a model change where an author's value is today applied as force. One qualification, an **interpretation**: where an organisation's own pack requires something through a preset, the publisher of that pack *is* the adopter for that organisation, so that path already is adoption stating force. The change bears on the public author's default |
| S-3 | Discovery on the content alone **fails today**: purpose, applicability and remedies sit in graph edge reasons and in prose that nothing reads. | Open Packs | **Accepted.** Page 6, B-1 ("independent utility as material exists today") is too generous. The files can be read; a practice cannot yet be understood from its own file. B-1 becomes *adapt* |
| S-4 | History with the publisher's source is not enough: **provenance must travel with the artefact**. Meaning was lost when content crossed repositories, and the import ledgers stayed behind. | Open Packs | **Accepted.** The fact table of page 5, section 3 gains a row: where a practice came from, and what it replaced or was folded from, is authored with the practice and kept with it |
| S-5 | Open Packs also publishes one tool's **workflow definitions** (recipes with steps, guards, a lifecycle, templates). That is a different category from practices. Do they belong with the coordination capability's own source? | Open Packs | **A new allocation point and a decision**: [section 4](#4-workflow-definitions-and-practices) and D-M |
| S-6 | "Records the decision and its basis" is **not built**; "authoritative for what was in force when" is **not built and is the largest gap**: no activation history, version history by label only, a fingerprint that cannot be resolved. | Charter | **Accepted as assessment.** Page 6 gains A-23 below. The allocation stands: the gap is the provider's |
| S-7 | "The format's meaning is the Charter domain's": the **domain**, stated in Wayfinder, or the **component**? | Charter | **Clarified.** The domain. By ADR-0006 the meaning of kinds, relations, force and "in force" is the Charter domain's and is stated in Wayfinder; the component owns the technical contract that expresses it. The same question is D-A |
| S-8 | "Decision support" conflicts with the cascade that writes a suggestion as a selection. | Charter | Already page 6, A-6 and WG-5. No change |
| S-9 | Core's ledger is a competing copy today. | Charter | Already page 6, X-2. No change |

**The note on page 8, section 5, item 4 is superseded**: the allocation
has now been challenged, and stands with amendments S-1, S-3 and S-4.

## 2. Resolution as a function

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

## 3. Force: three statements, not two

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
([contexts that govern work](../../architecture/domain/contextual-governance.md#contexts-that-govern-work)).
It is also what a carrier for *preference* would hold, which both
specialists found missing.

**Effect on D-C.** The question gains a clause, and the evidence a
history. See [section 6](#6-decisions-changed-or-added).

**Effect on the working concern about loss.** The specialist reports no
directive lost by identifier and every vanished artefact traced to a
stated fold. What was lost was this *mechanism*: a requester's preference
had a carrier, and has none now. That is evidence for the commission's
distinction between structural migration and intellectual preservation,
and against a general finding of loss.

## 4. Workflow definitions and practices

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
([Mission Types](../../architecture/domain/undertakings-and-coordination.md#mission-types)).
It also says: "A 'Mission definition' handed to an interpreter is
configuration that a recipe supplies"
([logical architecture](../../architecture/logical-architecture.md#authority-over-meanings-and-contracts)).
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

## 5. Changes to the assessment and to the adoption alternatives

### Page 6, added or changed rows

| | Existing thing | Verdict | Reason |
|---|---|---|---|
| A-23 | No history of an activation: its earlier states, who changed it, when (S-6) | **Introduce** | The intended design makes the record of activations the authority for "what was in force when". This is the keeping of the record's own history. It is not the choice of a mechanism for reconstructing governance, which the Architect has deferred; it is the least that any such mechanism would need. The Charter specialist calls it the largest gap |
| A-24 | A consumer's identity and configuration on the provider's wire: worktree identity in the interface, a fingerprint taken over the consumer's configuration files (Charter specialist) | **Extract** | A third and fourth place, beside A-16 and A-17, where a consumer's arrangement is inside the provider. Charter has already ruled their removal (its issue 127, as relayed) |
| B-1 | The material as readable files | **Adapt** (was *retain*) | S-3 |
| B-16 | Remedies for anti-patterns kept only in the reasons on graph relations; 131 of 265 anti-patterns with no good example (Open Packs specialist) | **Adapt** | Content should not depend on its representation to be complete (the commission, section 6.4) |
| B-17 | Two representations of relations, four integrity layers, versions restamped in lock-step, mixed identifier schemes (Open Packs specialist) | **No verdict here** | The specialist recommends folding at the level of content and no wholesale restructuring. This session did not assess it |

### Page 6, section 5, evidence against the working concerns

- **That Charter was designed independently.** The Charter specialist
  finds this holds only in part: the founding material is a plan to
  extract from Core, and independence came by operator rulings of October
  2026. The residue is bounded and at the edges (A-16, A-17, A-24).
- **That Open Packs lost content.** Against: no directive lost by
  identifier; folds keep substance in the samples read; several upstream
  softenings were deliberate improvements. For: one mechanism lost
  ([section 3](#3-force-three-statements-not-two)), one calibration never
  imported, and remedies that now depend on representation (B-16).

### Page 7, a sixth adoption alternative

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

## 6. Decisions changed or added

### D-C, as amended. Where force comes from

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

### D-K, as widened

Page 8 asked whether the intended contract should be free of one
consumer's mechanisms, citing two. The specialists add: worktree identity
and consumer configuration on the wire (A-24), a vocabulary guard in Open
Packs that mirrors Core's tests, and the fields listed in section 4. The
question and the recommendation stand. The scope is wider than page 8
said, and part of it becomes D-M.

### D-M (new). Workflow definitions and practices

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

### The consolidated list

Thirteen: the ten of page 4, D-K and D-L of page 8, and D-M. D-C is
amended and D-K widened. Order by what is blocked is unchanged at the
top: D-A, D-J, D-G.

## 7. Undertakings, adjusted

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

## 8. Still open

1. This session has not read either specialist's second report directly.
   Everything in this page is from relays.
2. The count of `required` directives is still given two ways (50 and 47
   of 63). The specialist's figure is its own to explain.
3. Whether Core's offering boundary is as reported is with the Architect,
   for the Legacy environment to confirm.
