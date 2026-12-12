---
title: "First Assembly, design line 1: a directly invoked Governed Operation"
description: "Working document of design line 1 of Operation First Assembly: a lightweight, directly invoked Governed Operation walked end to end. Kept as written."
doc_status: draft
updated: 2026-12-12T00:00:00Z
type: Context
kind: Reference
tags: [research, first-assembly]
related:
  - research/first-assembly
  - context/architect-disposition-2026-12-11-clear-deck
  - context/architect-answers-2026-12-12-first-assembly
---

# First Assembly, design line 1: a lightweight, directly invoked Governed Operation

> [!NOTE]
> **A design-line working document, kept as written.** This is
> design line 1 of four of [Operation First Assembly](./README.md), written on 11 December 2026
> from one common brief. Its proposals are **Candidate** unless the
> reference says otherwise: the
> [Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md)
> decided two of the referred matters, and the
> [architecture pages](../../architecture/README.md) say what stands.
> The assembled result is the [synthesis](./5-synthesis.md); what entered
> the reference is listed in the [undertaking record](./README.md#the-assembled-design-in-brief).
> Beside it: [line 2](./2-coordinated-mission.md), [line 3](./3-interruption-and-recovery.md), [line 4](./4-guarantees-and-arrangements.md), [the synthesis](./5-synthesis.md).
> Statements about existing software are evidence at the pins Core
> `b7b31eceeb`, Events `86df42496c`, Charter `3c2d7f6a6e` and open packs
> `f3349a75a4`; code paths are relative to those repositories. Nothing
> in the text was changed, except that semicolons inside diagram messages
> were replaced by commas so that the diagrams render.
> The text is as wide as it was written.

Standing of statements. **Decided** = taken from the reconciled reference or the Architect's dispositions.
**Candidate** = a design proposal of this line. *Alternative* = a credible other design. **Refer** = a decision for the
Architect. Statements about existing software are evidence (Hidden Treasure ids `CC-nn`, `G-nn`, `E-nn`, `P-n`, or a
code path in Core at `b7b31eceeb`), never intended architecture. Nothing here authorises implementation or cutover.

The design in one paragraph (**Candidate**). A Governed Operation is realised by **one record of one Execution
attempt, which may also be the first statement of the work it attempts**. The record is never amended to grow: later
things (a second attempt, an assessment, a disposition, a list of Work Packages, a Mission) **point at it**. The work is
identified by the record in which it was first stated; the Undertaking is identified by the act that established it,
until someone needs to name it apart. Everything else in the shared work semantics is present as a meaning and absent
as a record until some actor needs it.

## 1. The scenario, told twice

**In software.** A maintainer asks a coding agent: "Fix the off-by-one in pagination in `list.py`. Do not change the
public API." The repository has a contributing guide (advice) and a rule that nothing reaches the release branch
unreviewed (obligation); the maintainer is working on a topic branch. The agent is told what applies, makes the
change in the checked-out branch, commits it, and reports: fixed, one test added, and it noticed that a second
endpoint has the same fault and left it alone. The maintainer reads the diff and carries on. One request, one actor,
one sitting, one commit, one short record.

**Outside software.** A facilities manager asks an electrician to replace the failed emergency light fitting in
corridor B. Building rules apply: isolate the circuit first, enter the work in the fire-safety log. The electrician
replaces the fitting, writes one line in the log (who, when, what, "tested, working") and mentions that the cable in
the ceiling void looks perished. The manager walks past, sees the light on, and does nothing more. The log line is
the whole record; the corridor is target, workplace and record-keeping place at once.

Both have the two growth paths in them: the fire officer (or a second maintainer) must look at the result after all;
and the perished cable (or the second endpoint) turns one job into several that have to be coordinated.

## 2. The collaboration, step by step

Actors: **Requester** (R), **Performer** (P), later an **Assessor** and an **Acceptor**, who may all be one actor.
Responsibilities are the ten candidates of the logical architecture; "the invocation path" is whatever carries the
request to the performer (a conversation, a command), not a component.

### Step 0. The request is made

- **Who acts.** Requester.
- **Responsibility doing work.** *Establishing intent* and *coordinating work* coincide in one act: one sentence
  states the outcome wanted, takes up the pursuit and states the work (**Decided**: three meanings of one act; no
  record, lifecycle or containing structure is required for any of them).
- **Information created.** The **work statement**: intent, expected outcome, inputs, constraints ("do not change the
  public API"). Authority over its meaning: the requester. For work this small the request is the Work Package
  (**Decided**).
- **Attach or establish (Candidate).** Three cases, none with ceremony:
  1. *Nothing named.* The request establishes an Undertaking implicitly. Nothing is written about the Undertaking.
     It is referable as "the pursuit begun by this request" (step 1 gives that a durable handle).
  2. *Attach to an Undertaking that exists.* The request names it ("for the pagination rework"). The record carries
     one reference. No check that the Undertaking "accepts" the work: the requester's say-so is an assertion, read as
     one.
  3. *A further attempt at work that already exists.* The request names the work ("carry on with what was started
     yesterday"). Then no new Work Package comes into being; this is a further Execution attempt (**Decided**: a
     further attempt is not a new package).
- **Exchange.** Command: authorised decision (X-02, Undertaking established) fused with command: request to perform
  work (X-08/X-09). Authority: the requester's own, as far as it reaches. An Objective set by someone without the
  authority is a suggestion (**Decided**); the invocation path neither checks nor manufactures it.
- **Judgement.** Whether this is worth calling an Undertaking at all, and whether it belongs to an existing one, is
  the requester's. No rule sorts requests (**Decided**).

### Step 1. The invocation binds request, context and actor

- **Who acts.** The invocation path, on the requester's behalf.
- **Responsibilities doing work.** *Coordinating work* (gives the work a durable handle and gives it to an actor);
  *establishing what applies* (answers for this work, here, now); *adapting guidance to the performer* (puts the
  answer in the form this performer takes); *operational record* (keeps the opening of the record).
- **Information created.** The **operation record** is opened with: an identifier; the work statement or a reference
  to an existing one; the performer as far as known (who in fact acts, not a role or profile; **Decided**: the actor
  is not the role or profile); the start; and the **governance reference**. Authority: the record is the
  authoritative operational information for *that this attempt began, by whom, under which stated context*. It is
  not authoritative for what the expectations *say* (their source is) or for what the work *is worth*.
- **How what applies reaches the actor (Candidate; the worklist item "how applicable expectations reach an actor
  invoked directly").** The invocation path asks once, on the performer's behalf, and hands the answer over **with
  the request**, in the same delivery. The answer is one of three (**Candidate** in the reference, adopted here):
  *these apply* (each with source and force: advises or binds), *nothing applies*, *not established* (with the
  reason). The record keeps a **reference** to the answer, enough to tell later whether what applied has changed, and
  the three-valued result. It does not keep the guidance text. The requester's own terms are part of the same
  context and are carried in the work statement; a request cannot waive a binding constraint by asking for something
  else (**Candidate** in the reference).
- **Completeness for this performer (Candidate).** The answer delivered is complete for *this performer on this
  attempt*, or says what was left out and how to obtain it. "Someone here asked before" is not delivery.
- **Exchange.** Query and answer (X-29, X-16); diagnostics as notification (X-19). The answer carries the authority
  of the governance in force and no more; it is not a finding of compliance (**Decided**).
- **Guarantee exercised.** *Applicable expectations.* Enabling conditions: the contexts bearing on the work are
  identifiable from the place and the request; each expectation carries source and force. Limit: combination
  semantics are not yet stated (**Decided** as open); where two binding expectations collide the answer is "not
  established" and the performer does not choose between them.
- **Judgement.** None by the invocation path. Which actor to ask is the requester's; a router that picks a profile
  is advice.

### Step 2. The performer takes the work on, or refuses

- **Who acts.** Performer. **Responsibility.** *Performing work*.
- **Information.** Normally none: beginning is the taking-on (X-51 and X-59 collapse into the opened record; light
  work may report neither, **Decided**). A **refusal** is a fact (X-60) with reason and a next step; it is recorded
  as the ending of the record with *no attempt begun* in substance, and the work statement stands as it was
  (**Decided**: after refusal the Work Package may be offered again).
- **Judgement.** Whether it can and may do this work; whether "not established" governance touches the work enough
  to stop (it may refer; it may not answer the question by proceeding on an expectation it chose, **Decided**).

### Step 3. The attempt is performed

- **Who acts.** Performer, with discretion over how (**Decided**: how a performer organises its own activity inside
  a Work Package is the performer's affair).
- **Responsibilities.** *Performing work*. *Providing working environments* does nothing: the work is done in place.
- **Information.** Nothing is recorded of progress, steps or transcript (**Candidate**: these are not operational
  facts of this arrangement). Two things may arise and are facts if stated: a **finding** (X-22: "the second
  endpoint has the same fault"), which authorises nothing; and a **deviation account** (X-41) where the performer
  departed from an expectation, with its reason.
- **Decision authority and referral.** If the work turns out to need a decision that is not the performer's (the
  fix requires an API change the request forbade), the performer stops and refers to the requester (X-10). In this
  arrangement the referral is a sentence in the report; the requester is the route to anyone further. Who holds the
  authority is asked only now (X-52), and may be answered "not established".
- **Judgement.** Everything about how. Whether a finding is worth reporting. Whether a decision is its own.

### Step 4. The contribution is handed into custody

- **Who acts.** Performer hands over; whoever holds the place takes custody.
- **Responsibility.** *Custody of contributions and results* (work context). **Decided**: custody is seated in the
  work context and is distinct from recording operational facts.
- **Placement when the three roles coincide (Decided that one destination can play all three; the consequences are
  Candidate).** One place is Target, Contribution and Coordination destination. Then:
  - *Performing is incorporating.* The change is in the target the moment it is kept. Incorporation therefore
    precedes any acceptance. That is legitimate: I-03 forbids inferring incorporation from acceptance and says
    nothing about order. The honest standing "incorporated, acceptance not stated" must be sayable.
  - *Entitlement to change the place* is governed by what applies to the place (a protected branch, a locked
    cabinet), not by being able to write there (I-07). A guard may refuse; the refusal is X-60.
  - *The record shares the lifetime of the product* and sits beside it; that is the cost of co-location
    (**Decided**), accepted here because nothing in this scenario needs them apart.
- **Information.** The **contribution reference**: what was produced, identifiable apart from the environment that
  produced it (the commit, the fitting in corridor B). Authority: the custodian is authoritative for *what the place
  now holds*; the record's reference is derived, and says at the time of recording whether it resolved.
- **Exchange.** Fact with a reference (X-21); X-54 (incorporated) is the same act here.
- **Guarantee exercised.** *Protection against silent overwrite*: the kept change does not sweep up or overwrite
  independent work in the same place. Enabling condition: the place can detect prior effect or concurrent change
  and the keeping looks first. Where it cannot (a shared folder), the arrangement says the protection is absent.
- **Dependency continuity.** Nothing to establish: no one has stated a need, and an incorporated contribution is
  kept by the target itself. No dependency declaration is asked of a Governed Operation (**Decided**: no ceremony).

### Step 5. The attempt's outcome is reported and the record closed

- **Who acts.** Performer. **Responsibilities.** *Performing work* reports; *operational record* keeps.
- **Information.** The **attempt ending**: when, how (*finished as reported*, *unsuccessful*, *interrupted*), **who
  established the ending**, the contribution reference, findings and deviations in a sentence. Authority: the
  performer for its report. It is evidence, not a change in the standing of the work (INV-09) and not acceptance
  (I-02).
- **Exchange.** Fact (X-20). Told to the requester directly; nothing is distributed (*telling* as a duty of the
  operational record does no work in this scenario).
- **Guarantee exercised.** *History integrity*, in its light form. Expected evidence: one opened-and-closed record
  per invoked operation. Integrity witness: the contribution itself and the version history of the place that keeps
  the record. Limit: the absence of a record establishes nothing; work done without invoking leaves none and is
  outside the guarantee.
- **Partial success (Decided, section 4 of the disposition).** Contribution kept and record not closed is the
  ordinary half-done case even when co-located, because they are two acts. It stays discoverable without the
  performer if the open record is kept where others can read it: anyone can ask which operations are open (X-26) and
  compare with the place. Someone other than the performer may establish that the attempt ended (X-59); that ending
  names who established it and says nothing about the work.

### Step 6. Disposition, where there is one

No stage is mandatory (**Decided**). Four cases, and what is recorded in each (**Candidate**):

| Case | What happens | Operational fact recorded | What is not claimed |
|---|---|---|---|
| **A. The requester uses the result** | Reads the diff and carries on; sees the light on. | Nothing. Use is the requester's act, outside the record. | "Accepted". The record shows *finished as reported; no disposition stated*. |
| **B. Requester, performer and acceptor are one actor** | A person invokes their own work, or an agent acts within delegated discretion and keeps the result. | At most one sentence by that actor, attributed, worded as self-assessment. | Independence. Two labels on one actor do not create it (**Decided**). Whether this counts as acceptance *for others* depends on what applies to the work. |
| **C. Someone else is entitled and says so** | A later statement by the acceptor. Growth path (a). | A **disposition statement**: accepted, not accepted or not selected; by whom, in what capacity, identity asserted or established; pointing at the contribution in the state examined. | Incorporation (already a fact here), present applicability (I-06). |
| **D. Nobody is entitled: "not established"** | Someone asks who may accept (X-52) and the answer is *not established*. | The question and its answer, if anyone needs them kept. The record stays *no disposition stated*. | Acceptance by default, by the requester's having asked, by the performer's ability to merge, or by a tool closing the record (**Decided**: authority is not manufactured). |

Three conditions are kept distinct and never reported as one another (**Candidate**): *no disposition stated*
(nobody has said; the normal resting state of light work), *not accepted* (someone entitled said no), and
*acceptance authority not established* (asked, and it could not be told). Case D does not block the attempt's
ending and does not undo the incorporation. What follows is a referral to whoever answers for the Undertaking
(**Candidate** default in the reference: whoever established it), and if no accountable party can be identified
either, that too is "not established" and stays visible as an outstanding question, not as a failed operation.

### Step 7. Afterwards

- **Queries.** "What happened to this work, decided by whom?" (X-55) is answered from the record and the place.
  "Where does it stand?" (X-26) is answered in the shared ordinary words: ended, finished as reported, disposition
  stated or not. Answers are derived and must not claim continuing presence of the contribution (I-06).
- **Fulfilment.** Whether the Undertaking reached its Objective is the requester's judgement and is not recorded
  unless someone needs it. The record's closing does not establish it (I-01).
- **Retirement.** Nothing to retire. The record is not deleted because the work ended (I-04, I-05).

### What is and is not an operational fact here (Candidate)

| Recorded as operational fact | Not recorded |
|---|---|
| That work was requested, in these words, or in pursuit of that named work or Undertaking | An Undertaking or Objective record; a classification as Governed Operation or Mission |
| Who in fact performed, as far as known, marked as asserted | Role or profile as a substitute for the actor; who was "allocated" |
| What applied: a reference, and applies / nothing / not established | The guidance text; a claim that the actor read or complied |
| Start; ending with how it ended and who established the ending | Progress, steps, transcript, heartbeat |
| What was produced and where, and whether the reference resolved | A copy of the contribution; a claim that it is still present |
| A finding, deviation or referral, if the performer states one | Decision authority, unless a decision arose |
| A disposition, only when someone states one, attributed to its author | Acceptance inferred from closing, from use or from silence |

### The four guarantees in this arrangement (Git, one checkout playing all three roles; Candidate specification)

| Guarantee | Provided by | Enabling condition | Under interruption | Known limit (evidence) |
|---|---|---|---|---|
| Applicable expectations | Whoever resolves governance at invocation; the performer for acting on it | Governance findable from the checkout; answer delivered with the request | The reference in the opened record says what a resumed attempt was first told | A kept reference cannot yet be resolved back to the guidance it named (`G-06..G-09`); "unavailable" conflates *nothing applies* and *not established* |
| History integrity | The record keeper; the commit history as witness | The record is committed in the place | An open record is the visible trace of an unfinished attempt | Records are left untracked in a project whose primary branch does not already track them (`P-2`); commit and artefact links are not checked (`P-2`) |
| Protection against silent overwrite | Whoever keeps the change | Commit of exactly the named files; destination and HEAD checked first (`CC-18`) | Nothing half-kept: a commit is one act | Direct edits outside the supported operation are not covered |
| Continued availability | The repository, for an incorporated contribution | None needed while the contribution is in the target's history | n/a | A need on something *not* incorporated must be established to be protected |

## 3. Sequence diagrams

```mermaid
sequenceDiagram
    autonumber
    participant R as Requester
    participant I as Invocation path
    participant G as Establishing what applies
    participant P as Performer
    participant C as Place (target, contribution and coordination roles)
    participant H as Operational record
    R->>I: command: do this bounded work (states the work, may name an Undertaking or existing work)
    I->>G: query: what applies to this work, here, now?
    G-->>I: answer: these apply (source, force) / nothing applies / not established
    I->>H: fact: attempt opened (identifier, work statement or reference, performer, governance reference)
    I->>P: the request, with the answer on what applies, complete for this performer
    alt cannot or may not
        P-->>R: fact: refusal, with reason and next step
        P->>H: fact: ended, no attempt begun
    else performs
        P->>P: performs, by its own judgement
        P->>C: fact: contribution kept (in place this is also incorporation)
        C-->>P: kept, or refused with reason (guard, concurrent change)
        P->>H: fact: attempt ended, as reported, with contribution reference, findings
        P-->>R: report: what was done, what was left, what was noticed
    end
    opt only if someone states a disposition
        R->>H: fact or authorised decision: accepted / not accepted, by whom, in what capacity
    end
    Note over R,H: No disposition stated is a resting state, not a failure and not an acceptance
```

*Meanings exchanged, not messages. Steps 2 to 5 may be one synchronous call or one conversation. No exchange is an
asynchronous event.*

```mermaid
sequenceDiagram
    autonumber
    participant R as Requester, now also coordinating
    participant H as Operational record
    participant A as Assessor
    participant O as Who may decide (organisational domain)
    participant P2 as Second performer
    participant K as Coordination information
    Note over R,K: Record A1 exists: work W first stated, attempt 1 finished as reported, contribution C1
    rect rgb(238,238,238)
    Note over R,O: Growth (a): the result needs review by someone else
    R->>O: query: who may accept C1?
    O-->>R: a holder / no one / not established
    R->>A: command: assess C1 of work W (a new request that points at A1)
    A->>H: fact: assessment of C1 in the state examined, by whom, how related to the producer
    R->>H: authorised decision by the holder: not accepted, with reason (points at C1, cites the assessment)
    R->>P2: command: further attempt at W (points at A1, not a new Work Package)
    P2->>H: fact: attempt 2 of W ended, contribution C2
    end
    rect rgb(238,238,238)
    Note over R,K: Growth (b): a finding turns one job into several
    R->>K: the Undertaking is named, it points at A1 as the act that established it
    R->>K: work X stated (no attempt yet), X needs C2 to stay available
    R->>P2: command: attempt at X
    opt a recipe is adopted later
        R->>K: one adoption statement: W enters the Mission as it stands, on the evidence of A1 and the disposition
    end
    end
    Note over H,K: A1 is never rewritten. Everything later points at it.
```

## 4. Minimal information model

**Candidate.** Things represented, with identity, relationships and lifetime. "Represented" means a reader can
establish it from the record and the place; it does not mean a field, a file or an entity each.

| Thing | Identity | Relationships | Lifetime | Authority |
|---|---|---|---|---|
| **Operation record** (one Execution attempt) | An identifier minted when opened: unique beyond the place it is kept in, not a position in a container | *States* a work statement, or *serves* one stated earlier. May *concern* a contribution of other work (an assessment). May name an Undertaking. | Opened once, closed at most once, never amended. Outlives the sitting and the environment. | Record keeper preserves; performer answers for the report |
| **Work statement** (the Work Package) | The identifier of the record that first stated it. No second identifier is required. | Has one or more attempts: the stating record and every record that serves it | Outlives its attempts (**Decided**). Its ending (complete, abandoned) is a statement by whoever coordinates, separate from any attempt's ending | Requester for its content; whoever coordinates for where it stands |
| **Contribution reference** | Whatever identifies the result apart from its environment in this place (a commit; a location) | Produced by an attempt; kept by a custodian | Independent of the record and the environment | Custodian for what the place holds |
| **Governance reference** | Enough to tell "the same as then" from "changed since" | Applied to an attempt | As long as the record | The governance source for content; the record for "this was the answer given" |
| **Disposition statement** (only when made) | Its own author and time | Points at a contribution in a stated state; may cite an assessment | Independent of the attempt record | Its author, within the authority they hold or assert |
| **Undertaking** | Implicit: "the pursuit begun by record N". Named apart only when something needs to refer to it | Points at the records of its work; records need not point back | Independent of every arrangement (**Decided**) | Whoever established it, until an authorised transfer (**Candidate** in the reference) |

**The identity rule (Candidate, and the hinge of the design).** *One identifier, two roles.* The identifier of the
opening record identifies the attempt and, for work first stated there, the work. A second attempt is a new record
that says which work it serves. A reader asks "what did attempt N do?" of record N alone, and "what happened to work
N?" of record N and every record that serves it. The parts of a record that state the work are distinguishable from
the parts that account for the attempt, so that a further attempt can take over the statement without inheriting the
first attempt's ending.

*Alternative.* Two identifiers minted up front, one for the work and one for the attempt, in the same record. It
costs one value and removes any doubt about which thing an identifier names. It is compatible with the rule above
(the work identifier defaults to the record's) and can be added later without rewriting anything; the rule above is
needed in any case to read the records that already exist. A technical contract may choose either.

**The minimum that must be true of the lightweight record for growth to be possible (Candidate).**

1. **It can be pointed at.** Its identifier is durable, unique beyond its place, and still means the same later.
2. **It stays true as worded.** It is not amended; it says only what its author could know when it was written.
3. **It keeps the work apart from the attempt.** The statement of intended work is distinguishable from the account
   of the occasion, and the ending is worded as the ending *of the attempt, as reported, established by whom*.
4. **It says who in fact acted**, to the degree known, marked as asserted, not a role or a profile in the actor's
   place.
5. **It claims no disposition.** Closing it says nothing about acceptance. A disposition is someone's separate,
   attributable statement, which may come later from someone else.
6. **Its contribution is referable in the state it was produced**, apart from the environment, or the record says
   that no such reference exists or that it did not resolve.
7. **It says what applied**, by a reference that distinguishes applies, nothing applies and not established.
8. **It is kept where others than the performer can find it**, to the extent the arrangement promises durability;
   and the arrangement says what it promises.

**What must NOT be required of it (Candidate; each would break D-01 or D-12).**

- An Undertaking or Objective record, or an Undertaking identifier, at the start. Later structure points at the
  record; the record need not point up.
- A Work Package identifier distinct from the record's, or a Work Package document.
- Knowledge of the enclosing arrangement, a Mission, a Mission Type, a plan or a specification.
- A lifecycle position (lane or state), an allocation or claim, or an acceptance of allocation.
- A review, an assessment or an acceptance entry; an acceptor; a resolved answer to "who may decide".
- A separate environment, branch or copy; a Coordination destination distinct from the Target.
- A declared dependency; a retention commitment beyond the place's own.
- Emission or distribution of any event; a subscriber; an ordering among records beyond their own times.
- Verification of identity. Assertion, marked as such, is the floor.
- Being brought up to a later standard when coordination is added (**Decided**, scenario 2 of the reference).

**What the scenario explicitly does not need at all:** state machines; event mediation; a dependency register; a
decision-authority model in software; a fulfilment record; a current-state store other than the records themselves
(an index over them is a derived representation).

## 5. Semantic collaboration contracts used

Each is **Candidate**, stated in domain terms. Catalogue rows are cited where the contract realises them.

| Contract | Parties | Purpose | Precondition | Postcondition | Failure and refusal | A technical contract may vary |
|---|---|---|---|---|---|---|
| **Invoke governed work** (X-02, X-08, X-09 fused) | Requester → performer, through any path | Get one bounded piece of work begun under what applies | A work statement, or a reference to an existing one; an actor to ask | An attempt is open and referable; the performer holds the statement and the answer on what applies | Refused before opening where the place may not take the record or the work (X-60, with remedy). Ambiguity about whom to ask goes back to the requester | Synchronous or not; identifier form; whether a router suggests the actor; where the record is kept |
| **What applies** (X-29, X-16, X-19) | Anyone → establishing what applies | Know the expectations bearing on this work, with source and force | The contexts are identifiable | One of: these apply; nothing applies; not established, with reason. A reference by which the answer can be recognised later | "Not established" is an answer, not an error. A collision of binding expectations is surfaced, never settled by the asker | Form and depth of the answer; caching, provided completeness for this performer is kept or the omission is said |
| **Report an attempt** (X-20, X-21, X-22, X-41, X-59) | Performer → requester; record keeper; custodian | Return an account that others can weigh, and hand the result into custody | An open attempt | Ending known, with who established it; contribution referable or stated absent; findings and deviations stated if any | *Unsuccessful* and *interrupted* are reports, not errors. An ending established by someone else says so and claims nothing about the work. A second close is refused | One call or several; whether the reference is checked on the spot or marked unchecked |
| **State a disposition** (X-53, X-54) | Whoever may accept → the record; the performer; whoever coordinates | Settle what becomes of a contribution | A referable contribution in a stated state | Accepted, not accepted or not selected, attributed, with capacity and whether identity is established or asserted | If authority is not established, nothing is stated and that is surfaced. Not accepted leads to a decision (further attempt, changed work, abandon), not to an automatic step | Whether it is a line beside the attempt record or a record of its own; how identity is evidenced |
| **Who may decide** (X-52) | Anyone → organisational domain (possibly a person) | Find the holder of a decision right | A decision to be made | A holder with scope; no one; not established | The three answers stay distinct. The asker may refer; it may not proceed on its own answer | Entirely: a conversation is a valid realisation |
| **Serve, assess or adopt earlier work** | Whoever coordinates → the record | Relate a new act to work that already exists, without rewriting it | The earlier record can be pointed at | The new record or coordination entry names the earlier identifier and the relation: *serves* (further attempt), *concerns* (assessment of its contribution), *includes* (Undertaking or Mission takes the work in as it stands) | If the earlier record cannot be found, that is reported distinctly from "there was none"; no second authoritative record is started silently (**Decided**, placement) | Direction of storage of the pointer; naming |
| **Account and standing** (X-55, X-26) | Anyone → record keeper; custodian | Learn what happened and where it stands | none | An answer in the shared words, marked derived, saying what it could not check | Stale or partial answers are recognisable as such | Index, listing, readout format |

## 6. The ten candidate responsibilities, judged by the work they did here

| Responsibility | Did it work? | Finding |
|---|---|---|
| Establishing intent | **Nothing separable.** | The requester's sentence did it. Its named duty, assessing fulfilment, was the requester's unrecorded judgement. It earns existence only when an Objective outlives one request; this scenario cannot validate it. |
| Coordinating work | **Yes, thinly, and it is the part that grows.** | It gave the work a handle and an actor, and in growth it holds the pointers: further attempts, a second Work Package, adoption. Its irreducible content in the lightest case is *the identity of the work and the ordinary words for where it stands*. |
| Establishing what applies | **Yes.** | Real work at step 1, with a real three-valued answer. |
| Establishing who may decide | **Only on demand** (case D, growth a). | It earns existence as an *honest answer*, including "not established". Nothing here needs it in software. What the architecture asks of software is negative: do not manufacture the answer. |
| Performing work | **Yes.** | |
| Adapting guidance to the performer | **One small piece of work.** | Making the answer complete for this performer and naming what could not be expressed. In direct invocation it is not separable from delivering the request; the split from "what applies" is real as a duty and need not be a boundary. |
| Providing working environments | **Nothing.** | Work in place. Confirms that isolation is available, not default. |
| Custody of contributions and results | **Yes.** | It made the contribution referable apart from the sitting and answered what the place holds. It retired nothing. |
| Operational record and awareness | **Two of its three duties.** | *Keeping* and *answering where things stand* did work; *telling* did none. This supports reading the row as three duties and suggests that distribution should not be assumed by the other two. |
| Presentation and interaction | **Nothing of its own.** | The report and a listing. |

Merge, split, missing (**Candidate**):

- **No "invocation" responsibility is missing.** The act that binds request, context, actor and identity is one
  contract touching four responsibilities. Making it a responsibility would recreate the partition the direction
  removed.
- **Who establishes an ending that the performer did not report** is work nobody in the table clearly owns. It is a
  coordinating decision (what becomes of the work) preceded by a fact (the attempt is no longer running) that the
  record keeper or a bystander may establish. Proposed: the fact may be established by anyone and names its author;
  the decision belongs to coordinating work. Question for line 3.
- **Custody and the operational record are distinct duties realised by one thing** here, exactly as section 2.3 of
  the disposition allows. The scenario gives no reason to separate them physically and one reason to keep them
  distinct in meaning: the place prevails about what exists, the record about what was reported.
- **Establishing intent and coordinating work** cannot be told apart in this scenario. That is not a case for
  merging them; it is a reminder that their seam must cost nothing when one actor holds both.

## 7. Realisation against the existing ecosystem

How each step is done today (evidence), then the options.

| Step | Existing realisation | Evidence |
|---|---|---|
| Request, identity, opening | `dispatch` opens an Op: one append-only file per act, identity a ULID, exclusive create, locked append; fields for request text, action, profile, actor (the harness key), mode of work, start; optional Mission and Work Package references | `CC-02a`; `core:src/specify_cli/invocation/record.py` (`OpStartedEvent`) |
| What applies, and delivery | Governance context resolved live for the action and returned to the caller as text with the request; the record keeps a 16-hex hash and an availability flag, not the text | `G-06..G-09`; `P-2`, `P-8`; `core:.../invocation/executor.py` (`InvocationPayload`) |
| Performing in place | Whatever is checked out; no worktree, lane or branch is created | `P-2` |
| Custody of the contribution | An ordinary commit; a commit primitive that commits exactly the named files and checks the destination first | `CC-18` |
| Report and close | `completed` appended at most once, with outcome `done`, `failed` or `abandoned` and `closed_by` `agent` or `doctor_sweep`; optional commit and artefact links and an evidence copy | `CC-02a`; `P-2` |
| Record placement | The record is written in the checkout where the work was done and committed on that branch; a pre-write admission check refuses on a protected branch with a named code | `core:.../invocation/op_custody.py`; `CC-13a`, `CC-25` |
| Standing without the performer | Open Ops can be listed; a sweep closes stale ones as `abandoned`, attributed to the sweep | `CC-06` item 4; `P-2` |
| Disposition | None. No review, no acceptance, nothing another actor can attach | `CC-02b`; `P-2` |
| Growth | None. The optional Mission and Work Package references are never set by `dispatch` (0 of 4,032); a claim that cites a free-form Op is refused. A separate per-step record written by `next` does carry both references | `CC-02b`; `P-2`; `core:.../cli/commands/agent/workflow.py` (`_validate_op_claim_correlation`) |

**Retain as it is (recommended).** The Op record's shape and discipline are the lightweight record this design
asks for, and they already meet minimum conditions 1, 2, 4 (as an honest assertion), 7 (in part) and 8 (where
committed):

- one immutable, append-only record per act, with exclusive create and a single close;
- a ULID as identity: unique beyond its container, which a container-local handle such as `WP01` is not;
- `closed_by`, which already tells an ending reported by the performer from one established by someone else;
- the actor recorded as what is actually known, with no synthesised identity;
- the governance reference kept as a hash with availability, not as text;
- the record kept and committed with the checkout the work was done in, and the admission refusal with its remedy;
- the listing of open records as the performer-independent answer to "what is unfinished";
- the trail policy in which only the first tier is mandatory (proportionate traceability, already stated in code).

**Adapt (recommended; each is small and none changes stored records).**

| Gap | Adaptation | Why not something heavier |
|---|---|---|
| The record is read as "an Op", a thing with no work semantics | State its meaning: an Execution attempt record that may also first state a Work Package. `request_text` is the work statement; `outcome` and `closed_by` describe the attempt only | It is a reading of what exists; the 4,045 existing records need no change |
| `done` invites the reading "accepted"; `abandoned` by the sweep invites "the work was abandoned" | Readouts say *finished as reported* and *attempt presumed interrupted, ended by the sweep*. A Work Package is abandoned only by a coordinator's statement | Renaming stored values would be a migration with no beneficiary |
| Commit and artefact links are not checked; an unreachable commit is accepted (`P-2`) | At close, say whether each reference resolved in this place. Do not refuse | A refusal would be a new gate; links to commits that will exist after a push are legitimate |
| `governance_context_available: false` conflates *nothing applies* with *not established*; the hash cannot be resolved back to the guidance (`G-06..G-09`) | Keep the three answers apart in the record. Use a reference that resolves, where the governance source offers one (the Charter contract's revision and fingerprint are the nearest existing material) | Storing the guidance text in every record would duplicate governance into history |
| Delivery state is kept per checkout and action, so a second actor or a resumed sitting gets identifiers without bodies (`G-06..G-09`) | Completeness is owed to this performer on this attempt, or the omission is stated with how to fetch it | The alternative, always sending everything, is the "quantity instead of relevance" the evidence already criticises |
| Records are untracked in a project whose primary branch does not yet track them (`P-2`) | The arrangement states what it promises. Whether the default changes is a product decision already on the worklist (default placement) | See decision 4 |

**Compose (recommended): the growth paths are references between two adequate mechanisms, not a new model.**

- *A further attempt.* Introduce one relation on the record, "serves the work first stated in record N". The two
  optional reference fields already in the record model are the precedent; the relation generalises them so that
  work need not belong to a Mission to be served again.
- *Assessment.* A review is already invoked directly in practice (717 Ops carry the action `review`, `CC-02b`).
  Compose: that record says which contribution it concerns. Its ending is an assessment, not an acceptance.
- *Disposition.* Introduce the smallest new thing in this design: a disposition statement, attributable to someone
  other than the performer, that points at a contribution. Whether it is a further line kind beside the links or a
  record of its own is an engineer's choice. For a referral that must wait for a person, compose with the existing
  decision-referral mechanism (`CC-12`) instead of inventing one.
- *Adoption into a Mission.* Compose the Op trail with the Mission status log (`CC-04`, `CC-05`, `CC-14`): a
  Mission's Work Package may cite an existing record as the place where the work was first stated and attempted,
  and enters the Mission's lifecycle through **one attributable adoption statement** that cites the evidence. The
  existing audited override is the nearest mechanism. The recipe's history is not replayed for the adopted work, and
  the adoption says which of the recipe's assurances were therefore not exercised.
- *One attempt record under every arrangement.* Today an attempt is recorded in at least three unjoinable shapes
  (`CC-06`), and the per-step record that `next` writes is an Op-like record that does carry the work reference.
  **Candidate, for line 2 to test:** the Op record is the attempt record everywhere, and a Mission adds Work Package
  and coordination information around it. This is where "same semantics, different administration" becomes
  concrete. It is an *extract-and-converge* option; it should not be assumed before line 2 has walked a Mission.

**Not recommended.** *Retain two unrelated models*: simple work stays simple and work that outgrows a record
restarts, which the direction forbids. *Introduce a new work model*: discards two mechanisms in heavy real use with
no evidence that they are inadequate (evolutionary options, section 3). *Replace* and *retire*: nothing in this
scenario gives a reason. *Introduce an authority model in software*: this scenario needs only that the software not
claim authority; the open decision on assurance claims recommends the same.

## 8. Decisions for the Architect, and questions for the other lines

**Refer 1. What is the floor of the lightweight record?** The evidence names this as the open decision behind
composing. *Options.* (a) The eight conditions of section 4, with one identifier in two roles: the existing record
already meets most, nothing is migrated, and the cost is a reading rule that must be kept. (b) Distinct work and
attempt identifiers minted in every record: unambiguous, at the price of one value in every record and a default for
existing ones. (c) No floor in the architecture; each tool decides: keeps maximum freedom and leaves "elaborate
later" untestable. *Recommendation:* (a), with (b) permitted to a technical contract. *Consequence:* (a) is also a
ruling that a record's ending is always an attempt's ending and never a disposition.

**Refer 2. Is any record required of directly invoked work?** *Options.* (a) None by the architecture; one opened-
and-closed record is a guarantee of the tool-mediated arrangement, as the existing first trail tier already is, and
work done without invoking is outside it. (b) One record is required of all governed work. *Recommendation:* (a).
(b) would be a mandatory record, which the direction excludes, and it cannot be kept for work done in conversation.
This is the worklist question "whether any durable information is required of all work", answered for this
arrangement only.

**Refer 3. May having asked for the work be read as authority to accept it?** *Options.* (a) No presumption: a
disposition exists only when someone states one, with capacity; otherwise "no disposition stated", and "not
established" when asked and unanswerable. (b) The requester accepts unless governance places acceptance elsewhere.
(c) Whoever answers for the Undertaking accepts by default. *Recommendation:* (a) for what is *recorded*; it leaves
acceptance by use to the requester, unrecorded. (b) and (c) are convenient assumptions of exactly the kind section
2.2 rules out, though (c) is the natural *referral route*. *Consequence of (a):* most light work rests permanently
at "no disposition stated", and every readout must present that as ordinary.

**Refer 4. What may be relied on when directly performed work is adopted into coordination that binds more?** A
Mission's governance may require review of everything it lands. *Options.* (a) Adoption is one attributable act;
the stricter expectations apply to the contribution's disposition from then on (so growth path (a) is triggered),
never retroactively to the attempt. (b) Adoption is refused until the earlier work has been through the recipe from
its start: a restart, contrary to Decision 3. (c) Adoption silently confers the recipe's standing: an assurance
claim with nothing behind it. *Recommendation:* (a). It touches "the standing of a result produced under an
arrangement that was not permitted" and who may waive, both reserved under section 2.5.

*Not referred, noted:* whether Op records are tracked by default in a fresh project is the default-placement
product decision already on the worklist; this scenario adds that the answer decides whether an interrupted direct
operation is discoverable without its performer.

**Questions for line 2 (coordinated Mission).**

- Can a Mission's Work Package take the Op-shaped record as its attempt record, so that one attempt record serves
  every arrangement? What does the Mission then add, and what of today's claim and lane annotations is attempt
  information in disguise?
- Can a Mission adopt work first stated in an operation record with one adoption statement? What identifies a Work
  Package inside a Mission: a container-local handle, or an identifier that also means something outside it?
- Does a Work Package that exists before any attempt need a record of its own, and can that record be as light as a
  work statement with an identifier?

**Questions for line 3 (interruption and recovery).**

- Who may establish that an attempt ended when its performer is silent, and is `closed_by` (who established the
  ending) sufficient as the shared way of saying so?
- Is "further attempt = new record that serves the same work" sufficient for reassignment and for a resumed attempt
  presumed dead, and what does the earlier open record say once a later attempt exists?
- For a co-located operation interrupted between keeping the contribution and closing the record, is "the open
  record plus the place" enough to tell accomplished effects from outstanding obligations?
