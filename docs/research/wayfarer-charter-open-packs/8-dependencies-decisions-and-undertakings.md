---
title: "Wayfarer, page 8: dependencies, decisions and first undertakings"
description: "What depends on what, the consequential decisions restated against the intended collaborations, and recommended initial constructive engineering undertakings. Advice; nothing is authorised."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, wayfarer, charter, open-packs, referral, undertakings]
related:
  - research/wayfarer-charter-open-packs
  - plans/open-decisions
  - plans/roadmap
  - plans/charter-integration-dependencies
---

# Wayfarer, page 8: dependencies, decisions and first undertakings

> [!NOTE]
> **Advice by one agent session.** It closes the second pass
> ([pages 5](./5-intended-collaborations.md) to
> [7](./7-adoption-alternatives.md)). It authorises no undertaking,
> changes no plan and decides nothing. Each component plans its own work
> in its own repository; the recommendations below are offered to the
> Architect and, through the dispatcher, to the specialists.

> **Amended after the specialists replied.** See [page 9](./9-specialists-replies.md): D-C is amended, D-K widened and D-M added (thirteen decisions in all); U-1, U-6 and U-7 are adjusted and U-8 added; item 4 of section 5 is superseded.

## 1. Dependencies

What needs what. An arrow reads "is needed by". Boxes with a double
border are the Architect's decisions; the letters are those of
[page 3](./3-decisions-for-the-architect.md) and
[page 4](./4-alignment-with-peer-findings.md).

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

## 2. Decisions, restated against the intended collaborations

The ten on [page 4](./4-alignment-with-peer-findings.md#one-consolidated-list)
stand. The second pass changes how four of them are best put, and adds
two. Each entry on pages 3 and 4 keeps its evidence, alternatives and
recommendation; only the differences are given here.

| | Decision | What the second pass changes | Blocks |
|---|---|---|---|
| D-A | What the intended Charter contract is | It can now be put concretely: are the contracts of [page 5](./5-intended-collaborations.md#5-seven-collaborations), once corrected by the Architect, the semantic contract, with Charter's published contract as the technical one? Page 6, section 1 is then the list of differences to examine | Transfer. Not first use |
| D-B | A recipe as the required address | Restated as W-1: the question states circumstances, and a recipe step is one of them | A consumer that follows no recipe |
| D-C | Where force comes from | Restated as R1 against R5: the author states designed adherence, adoption states force. Adds WG-5: a suggestion is never presented as a selection | Force in answers; the meaning of the field Open Packs is recalibrating |
| D-F | Selected, in force, whose decision | Restated as W-2 and W-3 | A shared service; transfer |
| D-I | Uptake | Restated as W-6 and W-7, with "at a stated boundary" as the place where the open question on recipes in flight can later be answered | Transfer |
| D-J | Standalone use as intended | Sharpened by page 6, A-16: a consumer's start-up arrangement is not part of the provider's contract | Charter's first slices |
| **D-K** (new) | **Consumer mechanisms named in the provider's contract** | See below | Nothing now; a 1.0 contract |
| **D-L** (new) | **The shape of adoption for existing work** | See below | Nothing now |

D-D, D-E, D-G and D-H are unchanged.

### D-K. Consumer mechanisms named in the provider's contract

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

### D-L. The shape of adoption for existing work

**Question.** For work that a consumer already governs with its own
ledger and resolution, is authority to move once, at a release boundary
(AA-5), or by kind of content (AA-4)? And is running two answers side by
side (AA-3) excluded as a standing arrangement?

**Why it matters.** It decides whether transitional machinery is built at
all, and where. It is the place where "release sequencing" and "transfer
of operational responsibility" meet.

**Evidence.** [Page 7](./7-adoption-alternatives.md), sections 3 and 4.
All of it is analysis; none of the alternatives has been tried. This
session has no current evidence about Core's consuming side.

**Alternatives.** AA-4; AA-5; decide later, with AA-3 excluded now.

**Recommendation.** Decide later. Exclude AA-3 as a standing arrangement
now, because it invites reconciling the provider to the consumer. Ask the
Legacy environment what its work does to the cost of AA-5.

**Blocked.** Nothing. The release planning assumption stands either way.

## 3. Recommended initial constructive engineering undertakings

Seven, each stated as an objective with its boundary, what it needs, and
what it would show. They are sized to be commissioned separately. None
requires a change to the release strategy, a cutover, a wholesale
restructuring of Open Packs or any change to the Legacy line. Names are
working labels.

### U-1. Honest material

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

### U-2. A standing start

**Objective.** A person or an agent with no other Spec Kitty component can
start the capability, load a named, paired release of content, and ask
what applies (the first threshold of page 7).

**In.** Charter's planned M1, M2 and M3. A named pair of releases.
**Out.** Anything in Core.

**Needs.** D-J, or the operator ruling it stands in for.
**Shows.** Whether independent utility is real for a first-time user, by
scenario.

### U-3. A Charter you can read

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

### U-4. A first Charter outside software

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

### U-5. The answer, stated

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

### U-6. What the answer says of each item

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

### U-7. Foundation means foundation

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

### Not recommended as first undertakings

- **Any work in Core's main line**, including recording a governance
  reference on Mission records (page 6, X-5). It is needed for transfer
  and can wait for the Legacy work and for D-L.
- **A side-by-side comparison of Core's and Charter's answers** (AA-3).
- **A resolver for expectations from outside the offering** (page 2,
  Q-3 c). One scenario is not enough to build on.
- **A mechanism for reconstructing earlier governance.** By direction.
- **Values and creeds.**

## 4. Order, if one is wanted

U-1 and U-6 (its first part) can begin on a specialist's word. U-2 waits
on one ruling. U-3 and U-4 follow them and produce the evidence. U-5 runs
beside them and needs the Architect's time more than anyone's
engineering. U-7 waits on the specialist. Nothing here waits on Core.

## 5. What remains unresolved after two passes

1. **Nothing was run.** Every reading of behaviour is from documents.
2. **The semantic contract this design assesses against is this
   session's own**, built on Candidate statements of the reference.
   Page 6 is only as good as page 5.
3. **Core was not read.** Its rows are dated and second-hand, and the
   effect of the Legacy and Decalcification work on them is unknown here.
4. **The specialists' second-pass findings had not arrived** when these
   pages were written. The allocation of section 7's concerns in page 5,
   section 2, was sent to them for challenge and has not yet been
   challenged.
5. **No scenario outside software has been carried out.** U-4 is the
   remedy proposed.
6. **Not reviewed.** No one other than this session has read these pages.
