---
title: "Wayfarer, page 5: intended collaborations"
description: "Second pass, from the problem domain: the responsibilities around ways of working, seven representative collaborations with their semantic contracts, failure and interruption semantics, guarantees and sequence diagrams. Candidate design."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, wayfarer, charter, open-packs, collaboration, candidate-design]
related:
  - research/wayfarer-charter-open-packs
  - architecture/domain/charter-domain
  - architecture/domain/contextual-governance
  - architecture/domain/collaboration-catalogue
  - architecture/domain/information-ownership
  - architecture/logical-architecture
---

# Wayfarer, page 5: intended collaborations

> [!NOTE]
> **Candidate design by one agent session, kept as research.** This page
> begins the second pass, commissioned by the Architect's supplementary
> commission of 12 December 2026 (carried on Wayfinder branch
> `claude/confident-sagan-5q30br` at `a312dd0`,
> `dispatch/2026-12-12-supplementary-commission-charter-open-packs.md`,
> section 5; it is not yet a committed source record on `main`). The
> commission asks that design start from the problem domains and from
> representative collaborations, and that existing software be assessed
> only afterwards. So this page mentions no existing component. Pages 1
> to 4 are inputs to it, not its frame. Everything here is **Candidate**
> unless a statement is marked **Decided** with its source in the
> reference. Nothing here was run.

> **Amended after the specialists replied.** See [page 9](./9-specialists-replies.md): the allocation of section 2 was challenged and stands with three amendments (the author also states importance and rationale; provenance travels with the practice; a requester has a third statement about strictness), and workflow definitions are told apart from recipes.

## 1. What the problem is

People who work together hold knowledge about how to do it well. For any
piece of work someone needs to know which of it applies here, and how
strongly ([Charter domain](../../architecture/domain/charter-domain.md#purpose-and-scope)).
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

## 2. Responsibilities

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
| R5 | **Establishing and activating** | That a selection is in force in a context; the force of each item there; what may relax it; which revision is taken up and when | *What is in force where*, with the decision and its basis | Who holds the authority to decide: the [organisational domain](../../architecture/domain/organisational-domain.md) locates that | The director signs the handbook into effect from Monday |
| R6 | **Resolving what applies** | Nothing about the work. How items combine, within the stated rules | The answer for this work, here, now, and its reference | Content (R1). Force (R5). Compliance. Enforcement | Someone who knows the handbook answers "does this apply to me?" |
| R7 | **Keeping history intelligible** | Nothing | Three different things, with three keepers: see [section 3](#3-who-is-the-authority-for-what) | Judging past work | The archive keeps old editions; the minute book says when each took effect; the job file notes which edition was used |
| R8 | **Consuming during work** | How to do the work; whether to report a deviation; when to ask again | Its own account of what it asked, what it was told and what it did | The answer. Any copy that competes with it | A worker who asks, is told, and says honestly what they did |

Three observations about the table.

- **R1 and R5 both say something about strength, and they say different
  things.** The author says what a practice is designed for. The adopter
  says what it is here. Only the second is force
  ([rules of combination](../../architecture/domain/contextual-governance.md#rules-of-combination):
  "Force is a property of the item and of the authority behind it").
- **R4 and R5 are different acts and may be different people.**
  **Decided:** selecting puts nothing in force.
- **R6 answers; it never decides.** It is the only one of the eight that a
  machine could carry alone, and it is also the one a well-informed person
  carries most often.

## 3. Who is the authority for what

The reference tells four parties to a fact apart: its author, its holder,
its keeper and its witness
([information ownership](../../architecture/domain/information-ownership.md#author-holder-keeper-witness)).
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

## 4. The exchanges

The collaborations use the reference's exchanges
([asking what applies](../../architecture/domain/collaboration-catalogue.md#2-asking-what-applies),
[changing what applies](../../architecture/domain/collaboration-catalogue.md#3-changing-what-applies-while-work-is-under-way),
[composition exchanges](../../architecture/domain/charter-domain.md#charter-composition-exchanges)),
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

## 5. Seven collaborations

Each states its purpose, who takes part, what holds before and after, how
it fails or is interrupted, and what a technical contract may vary. The
participants in the diagrams are responsibilities and people. No arrow is
a call, a transport or a process boundary.

### K-1. Reading what is on offer, with nothing but the material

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

### K-2. Establishing a Charter for a context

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

### K-3. Asking what applies to a piece of work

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
[applicable expectations](../../architecture/domain/guarantees.md#applicable-expectations),
unchanged. This design adds one clause: an item that is in the answer only
because another item suggests it says so, and is never presented as
selected.

*May vary.* Depth; whether text travels with the answer or is fetched;
caching; how the reference is computed; whether the asker is a person
reading a page.

### K-4. Competing expectations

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
([information ownership](../../architecture/domain/information-ownership.md#who-is-the-authority-for-what)).

*Guarantee asked.* No performer is left bound by two expectations it
cannot both meet without the conflict having been stated to someone who
may judge it.

*Limit.* This rests on the reference's one scenario. Whether an
Undertaking's own terms bind, and whether law, a contract or a client are
contexts of the same kind, are open there and are not answered here.

### K-5. What applies changes while work is under way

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

### K-6. Reading an old decision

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

### K-7. An operational coordinator consuming what applies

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
([work progression](../../architecture/logical-architecture.md#authority-over-meanings-and-contracts)).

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
([INV-03](../../architecture/invariants.md)), and it is never the
coordinator's copy.

*May vary.* Whether delivery is carried with resolution or apart from it;
whether the coordinator and the performer are one actor, in which case
one question serves; every technical matter.

## 6. Guarantees, gathered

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

## 7. What this design deliberately leaves out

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
