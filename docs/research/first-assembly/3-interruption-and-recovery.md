---
title: "First Assembly, design line 3: interruption and recovery"
description: "Working document of design line 3 of Operation First Assembly: interruption, partial success and recovery walked end to end. Kept as written."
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

# First Assembly, design line 3 — interruption, partial success and recovery

> [!NOTE]
> **A design-line working document, kept as written.** This is
> design line 3 of four of [Operation First Assembly](./README.md), written on 11 December 2026
> from one common brief. Its proposals are **Candidate** unless the
> reference says otherwise: the
> [Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md)
> decided two of the referred matters, and the
> [architecture pages](../../architecture/README.md) say what stands.
> The assembled result is the [synthesis](./5-synthesis.md); what entered
> the reference is listed in the [undertaking record](./README.md#the-assembled-design-in-brief).
> Beside it: [line 1](./1-governed-operation.md), [line 2](./2-coordinated-mission.md), [line 4](./4-guarantees-and-arrangements.md), [the synthesis](./5-synthesis.md).
> Statements about existing software are evidence at the pins Core
> `b7b31eceeb`, Events `86df42496c`, Charter `3c2d7f6a6e` and open packs
> `f3349a75a4`; code paths are relative to those repositories. One path was
> turned into a link; nothing else was changed.
> The text is as wide as it was written.

Design phase 1. Scenario 3 of the disposition of Operation Clear Deck, section 6: "an interrupted or partially
successful execution requiring recovery, reassignment or resolution".

**Marks.** **[D]** taken from the reference as Decided. **[C]** this line's design proposal (Candidate).
**[A]** an alternative considered. **[R]** referred to the Architect (section 8). Evidence about existing software
is cited by research id (F-n, P-n, CC-nn of [`docs/research/hidden-treasure/`](../hidden-treasure/README.md)) or by code path in Core at
`b7b31eceeb`; it is evidence, never intended architecture. Nothing here is a cutover, a schema or a mandatory record.

**The design in six sentences. [C]**
1. An operation whose effects cannot be kept in one act leaves an **operation intent** where a successor will look,
   *before* its first effect; or each of its effects names the work it belongs to. The arrangement says which.
2. An intent is an outstanding obligation until it is **discharged** on the witness of the destinations. Operational
   coordination holds it as something to see resolved; the performer is not its only knower.
3. Whether an allocation is exclusive is declared by the arrangement. Replacing a performer is an explicit,
   attributed **takeover**; silence establishes nothing. Effects of an attempt that was ended by takeover are
   refused where the destination can tell, and otherwise arrive as evidence and a conflict, never as progress.
4. Recovery by anyone other than the performer **records only what the destinations witness**, as a named recovery
   actor, and never reports completion or acceptance on the performer's behalf.
5. Acceptance names what was accepted. A reconciliation that changes content someone else had accepted is inside the
   operation that asked for it, and produces a **replacement report** to that work's disposition holder.
6. "Present in the current result" is answered from the result, with its basis and moment, at five named moments of
   reliance. "Recorded as incorporated" is recorded per contribution on that witness, not per operation.

## 1. The scenario, told twice

One Undertaking, three Work Packages, three connected cases.

**In software.** Undertaking: *add a CSV export to the billing service*. WP-1 *exporter core* (accepted, awaiting
incorporation), WP-2 *currency formatting*, WP-3 *user guide*. Target: the service's main line. Contribution: a
working line per Work Package. Coordination: the record of where the work stands.
(a) An agent session, attempt A1 on WP-2, saves two changes and leaves a third unsaved, then ends. Nobody is told.
A second performer is asked to take WP-2 over, as attempt A2. Hours later the first session is resumed.
(b) A2 files its contribution; the write to the coordination record fails. Later the incorporation of WP-1 and WP-2
into the main line is killed after the main line moved and before anything was recorded.
(c) A2 had also changed a file that WP-1's accepted contribution changed. Incorporation refused the overlap; the
remedy was followed and resolved in favour of A2's version. WP-1 is recorded accepted; its content is not there.

**Outside software.** Undertaking: *revise the staff handbook for the new leave policy*. Target: the published
handbook. Contribution: each editor's working copy in a shared folder. Coordination: the editorial schedule.
(a) The editor revising chapter 4 falls ill mid-chapter; half the revisions are in the working copy, some on paper
on a desk. A colleague is asked to finish. The first editor returns and uploads "my chapter 4".
(b) The colleague files the finished chapter in the folder and is called away before marking the schedule. Later
the production editor has replaced three of five chapters in the published handbook when the print deadline hits.
(c) While merging, the production editor resolves a clash on the leave table by taking chapter 4's version; the
legal reviewer's accepted correction to that table in chapter 2 is gone. The schedule says "ch. 2: legal, done".

The semantics are the same in both tellings **[D]**; the orchestration and records are not.

## 2. The collaboration, step by step

Responsibility names are those of the logical architecture: *Coordinating work* (COO), *Performing work* (PER),
*Custody of contributions and results* (CUS), *Operational record and awareness* (REC), *Establishing who may
decide* (AUT). "Coordination destination" is a placement role; who keeps the place is custody, what the entry means
is coordination's. Exchange ids X-nn are those of the collaboration view; **new** marks one it lacks.

### Case (a): the performer disappears; another takes over

**a1. A1 starts.** *Actor:* performer 1. *PER* reports the start; *COO* holds that WP-2 is allocated and, per the
arrangement, exclusively. *Information:* attempt A1 (identity, actor, start, context): authoritative with COO,
kept by REC. *Exchange:* X-08 allocation (command); X-59 attempt started (fact). *Guarantee:* none yet; enabling
condition for everything below: **an attempt has an identity distinct from the Work Package and the actor** [C].
*Judgement:* none.

**a2. A1 stops without report.** Nothing happens in the architecture: **silence does not establish refusal,
completion or departure**, and **an allocation does not establish that anyone is working** [C] (two inference
prohibitions proposed beside I-01..I-08). Two saved changes sit in the Contribution destination, each naming
WP-2 and A1; one unsaved change sits in the working environment, unattributed.

**a3. Someone notices.** *Actor:* anyone: the coordinator reading the readout, a dependant waiting on WP-2, a
monitor. *REC* may raise it. *Exchange:* X-28 attention request (notification), or X-59 "attempt interrupted, as
observed by someone other than the performer" (fact, carrying who observed and on what grounds). *Authority:*
none; it decides nothing. Age and liveness signals are grounds for attention only. *Judgement:* whether to wait.

**a4. Who may end A1 and reallocate?** *Actor:* the coordinator. *AUT* answers. *Exchange:* X-52 who may decide
(query): a holder, no one, or not established. Default **[C]**: whoever allocated the Work Package may reallocate
it; failing that, the Undertaking's accountable party **[D: an Undertaking has one]**. *Not established:* see
section 2.4.

**a5. Takeover.** *Actor:* the entitled party; *COO* records it. *Information created:* one fact, **takeover**:
attempt A1 is ended *as interrupted, established by <who>, not by its performer*, with the reason; WP-2 is
allocated to performer 2; attempt A2 begins. Authority: COO (the decision); REC keeps it. *Exchange:* **new**,
"Takeover" (command: authorised decision; it is X-34/X-08 made specific). *Guarantee exercised:* protection
against silent overwrite, enabling condition: from here the arrangement can tell A1's effects from A2's.
*Judgement:* to take over at all; nothing else is automatic.

**a6. Inventory of what A1 left.** *Actor:* performer 2. *CUS* answers. *Exchange:* **new**, "What do the
destinations hold for this work?" (query): for WP-2, per destination: effects present, which attempt and operation
each names, open intents, and what could not be attributed. *Information:* derived, with its basis and moment.
*Guarantee:* continued custody: A1's saved work is identifiable apart from its environment **[D]**; the unsaved
change is preserved and marked *found, unattributed* before anything touches the environment **[C]**.
*Judgement* **[D/C]**: whether A2 may rely on A1's partial work belongs to whoever may decide about the work,
not to the transfer. Proportion: for a correction to a text, "I read what was there and carried on" is the decision.

**a7. A1's performer returns.** *Actor:* performer 1. *Exchange:* **new**, "Is my attempt current?" (query to
COO), owed **before any further effect** by a performer resuming after an interval [C]. Answer: *ended by
takeover on <date> by <who>*. Then:

| Late act of the ended attempt | Meaning [C] |
|---|---|
| A report (X-20: "finished", "gave up") | Evidence about A1. It changes the standing of nothing (INV-09 **[D]**). |
| A further contribution to the Contribution destination | Kept, attributed to A1, marked as arriving after the takeover. It is an unsolicited contribution: its disposition is a decision. It is never destroyed to tidy up. |
| A write to the coordination record that changes standing | Refused where the destination can tell (the write names A1, which is ended). Where it cannot tell, the arrangement says so and the reader-side check is the only protection. |
| An incorporation into the Target | Refused: incorporation rests on an acceptance, and none names this content. |
| An irreversible act in the world | Not preventable by a record. For work that cannot be repeated, exclusivity is a precondition and the arrangement says whether it provides it. |

### Case (b): an operation with two effects stops between them

**b1. A2 declares the operation.** *Actor:* performer 2 (PER). *Information created:* an **operation intent**
(section 4), authored by the performer, kept in the Coordination destination, held as an obligation by COO.
*Exchange:* **new**, "Operation begun" (fact), written before the first effect. *Guarantee:* partial success
discoverable without the performer **[D]**, enabling condition: this fact exists somewhere other than with the
performer, *or* the effect that follows names its work. If the Coordination destination cannot be written, the
operation does not start (X-60 refusal), unless the arrangement declared the self-identifying form.

**b2. First effect: the contribution is filed.** *Actor:* performer 2; *CUS* performs the write. *Exchange:* X-21
contribution, as a **conditional effect**: it states what it expects to find and carries the Work Package, attempt
and operation it belongs to. *Authority:* CUS for "it is held"; nothing about acceptance (I-02 **[D]**).

**b3. Second effect fails or the performer is gone.** If the performer survives: X-61 partial success (fact):
*filed: yes; recorded: no; outstanding: record the contribution, held by me until <handed over>*. If it does not:
nothing is sent, and nothing needs to be: the open intent is the report.

**b4. Someone else discovers it.** *Actor:* whoever next takes up WP-2, relies on its record, starts an operation
on the same destinations, records the Work Package complete, assesses fulfilment, or retires a place involved (the
**moments of looking**, section 4.3). *Exchange:* the a6 query. Answer: *intent open since <date> by performer 2;
effect 1 present in Contribution, naming WP-2/A2; effect 2 absent*.

**b5. Recovery by witness.** *Actor:* any participant entitled to write to the Coordination destination, acting
as a **named recovery actor** on behalf of no one. It records *contribution present, as witnessed on <date>* and
closes the intent *completed by recovery*. It does **not** record "A2 finished as reported" or anything about
acceptance: only the performer can report the first, only the disposition holder the second. *Guarantee:* recovery
does not duplicate (the effect is recognised by the identity it carries) **[D]**. *Judgement:* none here; this is
the mechanical half. If effect 1 were absent or ambiguous, it is a judgement: b7.

**b6. The second sub-case: incorporation half done.** The incorporating party (whose act it is, is open **[D]**)
declares an intent naming, for each place it will move, what it expects to find and what it will leave; moves the
Target; is killed before recording. A successor finds: Target at the recorded "will leave" state; record silent.
**Forward completion by witness [C]:** the successor establishes that the Target holds what the intent said it
would leave, then records, *per contribution*, what is present (step c5). **Undo** restores only what the
operation itself wrote, conditional on the place still being as the operation left it; a place changed by someone
else since is reported *not restored*, never overwritten **[D: I-08]**.

**b7. Where judgement enters.** Resume, compensate, abandon or another course **[D]**: *COO* decides for the Work
Package (X-15), after X-52 if it is unclear who may. Undoing an effect that others may already rely on (published,
fetched, printed) is not the operation's own business: it is reported and decided **[C; R-3]**.

### Case (c): a reconciliation replaces accepted work

**c1. Acceptance names its content.** *Actor:* WP-1's disposition holder. *Exchange:* X-53 (authorised decision),
carrying the identity of what was accepted (in the handbook: "the marked-up chapter 2 of 3 March"). This is the
witness every later step uses **[C]**; without it "is it still there" has no object.

**c2. Assessment of WP-2 sees everything A2 changed.** *Actor:* WP-2's assessor. The assessment is offered the
whole change of the attempt, with what lies outside the Work Package's stated inputs and constraints marked as
such. A change to content that another Work Package's accepted contribution covers is told to that Work Package's
disposition holder now (**new**, replacement report, in its *prospective* form). *Judgement:* the assessor's.
This is the earliest and cheapest point of detection; F7 passed it because the offered range was filtered.

**c3. Incorporation detects the overlap and refuses.** *CUS* (the Target) detects prior effect; the operation
refuses with reason and a next step (X-60) **[D]**; nothing moved.

**c4. The reconciliation is part of the operation.** *Actor:* performer 2, following the refusal's remedy. The
resolution it produces replaces WP-1's accepted version. **The boundary of an operation includes any
reconciliation the operation asked for [C; R-4]**, so the guarantee is engaged even though the resolution is made
by hand in a working copy. *Exchange:* **new**, **replacement report** (fact, told as a notification): what was
replaced, where, by what, in which operation, by whom, on whose decision, and whose the replaced content was *as
far as the reconciler can establish*. Addressed to the disposition holder of the replaced contribution; where the
reconciler cannot establish who that is, to COO of the Undertaking, which holds the relation from Work Package to
disposition holder; where even the Work Package cannot be established, it is kept against the Target, to be found
by the next reader. *Guarantee:* protection against silent overwrite: "the guarantee concerns the silence, not the
replacement" **[D]**.

**c5. Presence is checked when incorporation is recorded.** *Actor:* the incorporating party. For each
contribution the operation claims to have incorporated, and each already-accepted contribution of the Undertaking
whose content the operation's change touches, it asks CUS the presence question (section 4.4) and records
X-54 **per contribution**: WP-2 *incorporated*; WP-1 *accepted, not present in the result: replaced in
reconciliation <ref>, decision outstanding*. The record of WP-1's acceptance is untouched **[D]**.

**c6. The disposition holder decides.** *Exchange:* X-15: restore the contribution, accept that later work
supersedes it, or reopen WP-1 **[D]**. Until then the Work Package is not recorded complete, and every
current-state answer about it says what it rests on.

**c7. The case the operation cannot see.** A stray change that conflicts with nothing, or a change made directly on
storage. No operation detects it **[D: not covered]**. The remaining detector is a reader at a moment of looking;
fulfilment assessment (X-07) is the last of them, and it does not count as present what was only recorded.

### 2.4 Who may resolve, and what "not established" means [C]

| Case | The decision | Entitled | When the answer is "not established" |
|---|---|---|---|
| (a) | End another's attempt; reallocate | Whoever allocated; else the Undertaking's accountable party | No takeover of exclusively allocated or unrepeatable work. Anyone may preserve what is found and raise X-28/X-10. In an arrangement that declared allocations non-exclusive, a further attempt may begin *as a parallel attempt*, not as a takeover. |
| (a) | Rely on the partial work | Whoever may decide about the Work Package | The new attempt may read it; it may not present it as its own basis without saying so. The reliance is stated in A2's outcome. |
| (b) | Record what the destinations witness | Anyone entitled to write the coordination record, as recovery actor | Reported as an observation (X-22); the intent stays open. |
| (b) | Undo own effects nobody relies on | The performer; a successor under COO's decision | Nothing is undone. The intent stays open and visible: "outstanding, no one established to resolve". |
| (b) | Undo an effect others may rely on | Whoever may decide incorporation into that Target | As above. Leaving a true effect in place is the safe failure. |
| (c) | Restore, supersede or reopen | Disposition holder of the replaced contribution | The divergence stays on the record; the Work Package is not complete; fulfilment is assessed without it. Authority is not manufactured from having resolved the conflict or from write permission (I-07 **[D]**). |

## 3. Diagrams

```mermaid
sequenceDiagram
    autonumber
    participant P1 as Performer 1 (attempt A1)
    participant P2 as Performer 2 (attempt A2)
    participant COO as Coordinating work
    participant AUT as Who may decide
    participant K as Coordination destination
    participant C as Contribution destination
    P1->>C: partial contribution (names WP-2, A1)
    Note over P1: session ends, no report
    COO->>AUT: who may reallocate WP-2? (query)
    AUT-->>COO: holder / no one / not established
    COO->>K: takeover: A1 ended as interrupted by COO, A2 begins (authorised decision)
    P2->>C: what is held for WP-2? (query)
    C-->>P2: two saved changes of A1, one unattributed residue
    P2->>K: operation begun: file contribution, then record it (fact, before first effect)
    P2->>C: file contribution (conditional effect, names WP-2, A2, operation)
    Note over P2,K: second effect fails, P2 gone
    P1->>COO: is A1 current? (query)
    COO-->>P1: ended by takeover
    P1->>C: late contribution
    C-->>K: kept, attributed to A1, after takeover: disposition is a decision
    Note over COO: next actor takes up WP-2 (a moment of looking)
    COO->>K: open intents for WP-2? (query)
    K-->>COO: one, by P2: effect 1 unknown, effect 2 absent
    COO->>C: is P2's contribution present? (query)
    C-->>COO: present, names the operation
    COO->>K: recorded by recovery actor: contribution present, intent closed (fact)
```

```mermaid
sequenceDiagram
    autonumber
    participant INC as Incorporating party
    participant T as Target destination
    participant K as Coordination destination
    participant COO as Coordinating work
    participant DH as Disposition holder of WP-1
    participant RD as A later reader (fulfilment)
    DH->>K: WP-1 accepted, naming what was accepted (authorised decision)
    INC->>K: operation begun: incorporate WP-1, WP-2, expected-before and will-leave per place
    INC->>T: incorporate WP-2 (conditional effect)
    T-->>INC: refused, overlaps WP-1's content, remedy named
    Note over INC: reconciliation asked for by the operation, WP-2's version kept
    INC->>COO: replacement report: WP-1's accepted table replaced (fact)
    COO-)DH: notification with the report
    INC->>T: incorporate (conditional effect)
    T-->>INC: done, Target at will-leave state
    INC->>T: present? WP-1's accepted content, WP-2's (query)
    T-->>INC: WP-2 present, WP-1 changed since acceptance by this operation
    INC->>K: WP-2 incorporated. WP-1 accepted, not present, decision outstanding. Intent closed
    DH->>COO: decision: restore / superseded / reopen (authorised decision)
    RD->>T: is WP-1's contribution in the current result? (query)
    T-->>RD: answer with basis and moment, never from the record alone
```

## 4. Minimal information model

Things represented, not records that must exist. One line in a log, one row of a schedule or one field of an
existing file may carry several. **[C]** throughout unless marked.

| Thing | Identity | Relates to | Lifetime | Authority / kept by |
|---|---|---|---|---|
| Work Package **[D]** | Survives attempts and performers | Undertaking; attempts; contributions | Until complete or abandoned | COO |
| Execution attempt **[D]** | Distinct per occurrence; not the actor, not the role | One Work Package; actor(s) | Start to ending; the ending may be established by someone else, and then says so | COO; kept by REC |
| Allocation, with its **exclusivity as declared** | The Work Package plus holder(s) | Work Package; arrangement | Until given up, taken over or lapsed by decision; never by elapsed time alone | COO |
| Takeover | The fact itself | Ended attempt; new attempt; who decided; reason | Permanent as history | COO decides; REC keeps |
| Contribution **[D]**, *self-identifying* | Apart from its environment; names Work Package, attempt and, where one exists, operation | Work Package; attempt | Independent of attempt and environment | CUS holds; meaning with COO |
| **Operation intent** | Per operation | Work Package(s); performer and attempt; destinations | From before the first effect until discharged | Authored by the performer; obligation held by COO; kept in the Coordination destination |
| Effect witness | What the destination itself shows | One intended effect | As long as the destination holds it | CUS (a derived answer with basis) |
| Acceptance, **naming its content** | The decision | Contribution; content identity; who decided | Permanent as history **[D]** | Disposition holder; kept by REC |
| Replacement report | The fact itself | Replaced content; replacing content; operation; addressee | Until the divergence is decided, then history | The reconciler states it; COO holds the open decision |
| Presence answer | None: it is an answer | Accepted content; a result at a moment | The moment it names | CUS answers; the judgement is the asker's **[D]** |

### 4.1 The operation intent: minimal content

1. **Which operation, for which work:** in domain terms ("incorporate the contributions of WP-1 and WP-2 into the
   main line"), with the Work Package(s) and Undertaking.
2. **Who and on what basis:** the performer, its attempt where there is one, and the decision it rests on (an
   allocation, an acceptance, a request).
3. **The intended effects, in order, per destination role.** For each: *expected-before* (what the place must
   hold for the effect to be safe), *will-leave* (how a successor recognises the effect as accomplished), and
   whether it can be undone by the operation alone, only by decision, or not at all.
4. **When begun.** Nothing else. No progress field is required: progress is read from the destinations.

*Discharge* states, per effect, *accomplished* or *undone* (each on the witness of the destination) or *abandoned
with this residue*, and who established it: the performer, a recovery actor, or a decision. An intent is closed,
not deleted. It does not expire. An open intent blocks nothing by itself.

**When none is needed.** One effect; or several effects kept in one act; or a direct operation whose single record
opened at the start already says what was begun (the record *is* the intent). Light work stays light **[D: D-01]**.

### 4.2 Where the intent lives

- **L1.** Somewhere that survives the performer and its working environment, and that whoever next takes up the
  work necessarily consults: the place playing the **Coordination** role.
- **L2.** Before the first effect on any other place. If it cannot be written, the operation refuses to start.
- **L3 (the other form).** An arrangement may instead declare that effects are **self-identifying**: then the
  duty to discover falls on whoever takes up the Work Package, who asks each destination what it holds for it.
  An orphan contribution is attributable; an orphan coordination entry is already covered by I-06.
- **L4.** An intent kept only at the performer's place of work is sufficient only in an arrangement that
  declares a single place of work, and the arrangement statement says so.
- **Co-located:** the contribution and its record are one act, so that pair needs no intent; an operation moving
  several places (incorporation) still does. **Separated:** L1+L2 by default; L3 as the declared alternative; both
  for effects that cannot be undone.

### 4.3 Moments of looking (who checks, and when)

No background process **[D]**. Instead, five acts at which the actor owes a look for open intents and, where it
relies on a past acceptance or incorporation, a presence check:
(1) taking up a Work Package (a new attempt or a takeover); (2) starting an operation on a destination another
operation's intent names; (3) recording a Work Package complete, or a contribution incorporated; (4) assessing
fulfilment, or establishing a dependency on a result; (5) retiring a place or environment an open intent names.
Between these, REC may show open intents and their age as a readout and raise attention; that decides nothing.

### 4.4 "Is this still present in the current result?"

Asked of CUS for a named accepted content against a named result. Four answers, each with basis and moment:
*present as accepted*; *changed since acceptance* (by which operation, and whether a replacement report exists);
*absent*; *not established* (no witness, or the result could not be consulted; failure to find is not absence).
"Changed since" is not a loss: later work legitimately builds on earlier work. Whether a change supersedes or
destroys is the disposition holder's judgement, prompted by a replacement report, or by a "changed since" with none.

### 4.5 What the scenario does not need

No lease, heartbeat or expiry; no attempt state machine; no distributed transaction, compensating workflow or
background reconciler; no lock service (a lock is one realisation of "an open intent names this place"); no
registry of who owns which content; no event per effect; no global ordering of facts; no new entity for
"operation" (it has the semantics of an attempt: an occurrence, an actor, an ending, an outcome that is evidence).

## 5. Semantic collaboration contracts

| Contract | Parties; kind | Purpose | Pre → post, in domain terms | Failure and refusal | A technical contract may vary |
|---|---|---|---|---|---|
| **Operation begun** (new) | Performer → COO, kept in Coordination; fact | A successor can finish or undo | Pre: the effects cannot be one act. Post: the intent is consultable before any effect exists | Cannot be recorded: the operation does not start, or proceeds only in the declared self-identifying form | Form (log entry, state file, schedule note); whether one write carries it with the first effect |
| **Conditional effect** (X-21, X-54 made specific) | Performer → CUS; command | No silent overwrite | Pre: the place holds what the effect expects. Post: effect present, carrying its work, attempt and operation | *Refused: not as expected* (with what was found); *destination missing* (distinct from empty **[D]**) | Compare-and-swap, version check, a look and a declared window, a person checking the sheet |
| **What is held for this work** (new; UCap-19, 25) | Anyone → CUS; query | Tell accomplished from outstanding without the performer | Post: per destination, effects present with identities, open intents, unattributed residue; basis and moment | *Not established* per destination | Scan, index, the keeper's own knowledge |
| **Attempt standing** (new) | Performer → COO; query | A returning performer does no harm | Post: current; ended (how, by whom); not established | Not reachable: the performer makes no standing-changing or irreversible effect | Token, epoch, a look at the schedule |
| **Takeover** (new; X-34/X-08) | Entitled party → COO, performers; authorised decision | Replace a performer without inference | Pre: entitlement established; reason stated. Post: old attempt ended as interrupted *by another*; new attempt begun; old attempt's later effects distinguishable | *Not entitled*; *not established* → referral X-10 | Whether it is one command or a line in the schedule |
| **Partial success / discharge** (X-61) | Performer or recovery actor → COO, REC; fact | Honest outcome **[D]** | Post: per effect accomplished, undone or abandoned-with-residue, and who established it | A recovery actor that cannot witness an effect says *not established* and leaves the intent open | Granularity; whether discharge is the last effect's own act |
| **Replacement report** (new) | Reconciler → disposition holder, via COO; fact + notification | Accepted work is not left recorded for something gone | Pre: a reconciliation or incorporation changes content another contribution's acceptance names. Post: the holder can decide | Holder not established: kept with COO; Work Package not established: kept against the Target | How overlap with accepted content is computed; delivery |
| **Presence** (new; UCap-19) | Reader → CUS; query | I-06 made answerable | Pre: the acceptance names its content. Post: one of four answers with basis | *Not established* | The witness: digest, ancestry, a side-by-side reading |
| **Divergence decision** (X-15) | Disposition holder → COO; authorised decision | Resolve (c) | Post: restore, superseded, or reopen, with provenance | No holder: stays open and visible | None of meaning |

## 6. The ten candidate responsibilities, as this scenario used them

| Responsibility | Verdict | Work it performed here |
|---|---|---|
| Coordinating work | **Earned** | Holds allocation and its exclusivity, attempts, the takeover decision, open intents as obligations, the Work Package → disposition holder relation, the open divergence. The debtor for *seeing an obligation resolved*. |
| Performing work | **Earned** | Declares intent, makes effects self-identifying, asks its own standing before resuming, reports honestly. An operation on destinations is performed work with attempt semantics. |
| Custody of contributions and results | **Earned, and should be narrowed** | The witness: says what each destination holds, performs conditional effects, answers presence, keeps partial and late work. It does **not** decide, and it is not the natural owner of "reconciles and recovers": see below. |
| Operational record and awareness | **Earned, as two of its three duties** | Durable history (takeover, intent, discharge, replacement report) and current state (open intents). Telling participants mattered once (the replacement report). The duties did not imply one another. |
| Establishing who may decide | **Earned** | Three queries, each with a real "not established" branch. May be a person's answer. |
| Presentation and interaction | Marginal | Puts the three choices of c6 and the takeover to a person. Nothing scenario-specific. |
| Establishing what applies | Marginal | Only as the source of *expected evidence*: whether this work warrants intents and presence checks at all. |
| Establishing intent | Did nothing but one read | Fulfilment assessment is the last moment of looking. |
| Providing working environments | Did nothing | Its disappearance is the fault. The one property needed (work survives the environment) is custody's. |
| Adapting guidance to the performer | Did nothing | |

**Split [C].** The custody row's "reconciles and recovers after interruption or partial success" mixes three
things with three owners: *witnessing* (custody), *performing a recovery or reconciliation* (whoever performs the
operation, or its successor: performing work), *deciding what follows* (coordination, or the disposition holder).
**Merge [C].** For this scenario "providing working environments" and "custody" need not be told apart; the
distinction may be earned in other lines. **Missing [C].** Nothing new is missing, but two things have no home
today: *incorporation* (this design needs its performer to owe the intent, the replacement report and the
per-contribution record; it works whoever that is) and *the keeping of outstanding obligations across the end of
an Undertaking* (an intent open when the Undertaking ends: proposed to pass to the Undertaking's accountable party).

## 7. Realisation against the existing ecosystem

### 7.1 Step by step

| Design element | What exists (evidence) | Verdict |
|---|---|---|
| Exclusive allocation; second actor refused | Claim by name, typed conflict; one claim function for CLI and orchestrator API (P-1, F5, CC-06) | **Retain**, and name it as a guarantee *of this arrangement* (it is unnamed in the reference). |
| Takeover as an explicit, reasoned act | `move-task --force --note`, recorded as an `in_progress→in_progress` event with `force: true` (P-1) | **Adapt**: a takeover in its own right instead of a forced self-transition, ending the earlier attempt in so many words. Keep "never from silence": no lease or expiry (CC-06 "not present") is the right absence. |
| Attempt identity | "There is no attempt entity"; three attempt-like records that cannot be joined (CC-06); two answers to "who implemented" (F6) | **Introduce**, minimally: an identity per attempt carried on claim, on contributions and on the outcome. One derivation of "who performed" replaces the two. No lifecycle of its own. |
| Noticing | Stale detection from commit age and a recorded, unchecked process id (F5; `core/stale_detection.py`) | **Retain as attention only** (X-28). It must never decide. |
| Partial work preserved | Worktree reuse; committed work attributed, uncommitted not (P-1); hidden per-lane work-tip ref keeps a destroyed lane's commits reachable (CC-16, `lanes/lane_tip.py`) | **Retain** kept lane tips. **Adapt**: at takeover, residue is inventoried and marked unattributed before the environment is reused. |
| Recovery actor, bounded | `implement --recover`: system actor `recovery`, "never advances WP status past in_progress" (`lanes/recovery.py`) | **Retain and generalise**: the rule becomes "recovery records only what destinations witness". Strongest existing instance of sentence 4. |
| "Is my attempt current?" | Not present; a displaced actor's later claim for review was admitted (P-1) | **Introduce** as a query on the existing status read door. |
| Intent before effect | Landing writes `pre_mutation_refs` before mutating; `advance_intents` prove which tips the run wrote; `restore_targets`; sufficient after SIGKILL (P-6 b, c; CC-18; `consolidation/state.py`, `rollback.py`) | **Retain as the reference realisation.** **Adapt** its placement: the record is a runtime file at the place of work, found by another actor only through a lock error (P-6 b). Make its existence visible from the coordination record (one entry: begun, by whom, where the detail is). Rule L4 until then. |
| Conditional effect; undo only of own writes | Compare-and-swap restore; a tip the run did not write is `NOT_RESTORED`; "a rollback never overwrites a foreign commit" (CC-18) | **Retain** unchanged. This is I-08 realised. |
| Lock | Global merge lock with no stated holder; uncaught `MergeLockError` on re-run (P-6 b) | **Adapt**: the lock says who holds it and for which operation, i.e. it points at the intent. |
| Forward completion by witness | `--resume` did not complete an already-landed target; converged by rollback and redo, moving the target backwards (F4, P-6 c) | **Adapt**: resume first establishes whether the target holds the recorded post tip and, if so, records. Rollback of the target stays available where it is unpublished (R-3). |
| Second landing executor | `orchestrator-api consolidate-mission` has no rollback door (CC-19) | **Retire or compose** onto the one rollback authority; an arrangement cannot declare one guarantee with two executors. |
| Contribution and record in one act (co-located) | One commit covers both (capability-assessment, UJ-17); `safe_commit` (CC-18) | **Retain**. It is why case b1 cannot arise there. |
| Self-identifying contribution | Commits carry a `feat(WPnn)` subject and lane branch name; not a contract (P-5 output) | **Adapt** into a stated convention (a trailer or equivalent) before any separated arrangement. Cheapest step toward L3. |
| Acceptance names its content | Approval stamp `policy_metadata.lane_head`; later commits refused `LANE_MOVED_AFTER_APPROVAL`; rebuilt a deleted branch (CC-19, P-3) | **Retain**; name it as the witness for "accepted versus present". |
| Assessment sees the whole change | Review range path-filtered to the Work Package's `owned_files`; commit hook warning only (F7, P-5) | **Adapt**: offer the unfiltered range; list out-of-scope paths; tell the owning Work Package's reviewer. |
| Replacement report | None. The only trace is a kept lane, `NOT_LANDED_ON_NAMED_REMOTE` (P-5) | **Introduce**, composed from what exists: the stale-lane refusal already knows the overlapping paths and the lane they belong to; the `--incorporate` resolution commit is the replacing content. |
| Per-contribution incorporation record | "Recording merged work packages as done" for the whole landing (P-6 output); both `done` in P-5 | **Adapt**: record per Work Package on the witness of the target; the kept-lane signal becomes a recorded divergence instead of console output. |
| Refusal names code and remedy | CC-25; 5 of 7 remedies ran as printed (P-7) | **Retain**; a remedy that leads through a reconciliation says that a replacement report will follow. |
| Proof before destruction | Eight proof obligations, bound to one caller (CC-16) | **Retain; extend** to takeover clean-up and to "no open intent names this place" (moment 5). Not this line's centre: P-3 belongs to the custody line. |
| Direct operation interrupted | Op started/closed pairing; `doctor ops --close-stale` closes as `abandoned` (CC-02a, CC-06) | **Retain**: the open Op record is already an intent; closing by an operator is an explicit act. Shows the same semantics without the same records. |
| Record truncation hides an intent | Tail truncation is committed unnoticed (F2, P-4) | Out of this line's scope; consequence for it: for effects that cannot be undone, use both forms (L1 and L3), so the effect is its own second witness. |

**Kept from Core, Events and Charter as they are:** the gate-then-mutate order with compare-and-swap rollback from
a pre-mutation record; the refusal convention; the approval stamp; kept lane tips; the conservative recovery actor;
the append-only status log as the co-located coordination record; the explicit forced takeover with a reason.
**Events:** owns the envelope if these facts travel as events; it does not own their meaning **[D]**, and none of
the new exchanges needs to be an asynchronous event (four are queries, one a conditional command).
**Charter:** untouched, except as the source of expected evidence.

### 7.2 What an arrangement must declare [C]

A short statement per arrangement, not a form per promise. Eight items; filled for the two arrangements.

| The arrangement says | Co-located Git, as probed (one clone, no remote) | A separated arrangement (candidate; e.g. coordination kept apart from the product, or the handbook's folder and schedule) |
|---|---|---|
| 1. Which roles one place plays | All three on branches of one repository | Target, Contribution, Coordination in two or three places |
| 2. Which changes are one act | A contribution's record with its status change (one commit). **Not** a landing: several refs | None across places. Within a place, whatever that place offers |
| 3. Whether allocation is exclusive, and how takeover is done | Exclusive by name; takeover by explicit forced act (F5) | Must be said. Where the Coordination place cannot refuse a second writer: "not exclusive; overlap detected only at incorporation" |
| 4. Where intents live; which form | Landing: pre-mutation record at the place of work (L4, single clone). Elsewhere not needed | L1+L2 in the Coordination place, or L3; both for effects that cannot be undone |
| 5. What each destination can detect | Prior effect and concurrent writer at ref advance (CAS); content overlap between lanes; a missing branch (late, at landing: F8). **Not**: a non-conflicting stray; a change made directly on storage; a dead claimant | Per place. A shared folder: prior effect by version history, concurrent writer often not. Missing is told from empty **[D]** |
| 6. Integrity witnesses, and whether anything checks them | Contribution: the commit named by the approval stamp (checked at landing). Record: derived snapshot (not independent); git history of the log (independent, unchecked: F2) | Contribution is an independent witness for the record and the reverse, *because* they are apart. Say who compares them and at which moments (4.3) |
| 7. Faults in scope, and what happens on each | Performer dies: claim stands until takeover. Operation killed: abort restores from the record; resume is rollback-and-redo (F4). Second actor: refused. Direct storage change: out of scope. Clone lost: out of scope (no remote probed) | Performer dies between effects: open intent or orphan self-identifying contribution, found at a moment of looking. Coordination place unreachable: operations refuse to start; no second authoritative record is begun **[D]**. Returning performer: standing query, else conflict |
| 8. What it does not protect | Presence of accepted work after landing (F7); record completeness; published targets on rollback | Atomicity across places **[D]**; anything a place it does not keep cannot show |

Neither column gives universal atomicity **[D]**. The co-located column buys one-act persistence for one pair and
pays with a landing that must carry its own intent; the separated column makes partial success ordinary and pays
with rule L1/L2 or L3. A separated arrangement that declares neither form is not supportable: this is the condition
the open decision on default placement was missing.

## 8. Decisions for the Architect, and questions for the other lines

**R-1. The floor for concurrent and presumed-ended attempts.** Proposed for decision now, as meaning and not
mechanism: (i) exclusivity is declared by the arrangement; (ii) replacing a performer is an explicit, attributed
act, never an inference from silence; (iii) effects of an attempt ended by takeover are refused where the
destination can tell and otherwise arrive as evidence or conflict, never as progress; (iv) for work that cannot be
repeated, exclusivity is a precondition. *Options:* adopt as Decided (this design, and the worklist's "rules of
meaning", made concrete); "one attempt at a time, always" (what the tool does; excludes joint work **[D]**); leave
to each arrangement (direct and coordinated work then mean different things by the same words). *Consequence of
deferring:* the first separated realisation cannot state item 3 of its arrangement statement.

**R-2. Who may end another's attempt when no allocator is established.** *Options:* (a) only the Undertaking's
accountable party; (b) any participant, for work that can be undone, with a report; (c) the arrangement declares,
with (a) as the floor. *Recommended:* (c). (b) alone manufactures authority from capability.

**R-3. Undoing an effect others may rely on.** The existing landing can move the target backwards on recovery
(P-6 c; not probed with a published target). *Options:* (a) a published effect is undone only by decision of
whoever may decide incorporation into that Target; unpublished effects stay the operation's own business;
(b) the operation always restores (today's behaviour, extended); (c) never undo a Target effect, only complete
forward. *Recommended:* (a). It qualifies an existing supported guarantee ("full rollback") on one condition, so
it needs explicit consideration **[D: not silently weakened]**.

**R-4. The boundary of "supported operations" for silent overwrite.** *Proposed:* it includes any reconciliation
the operation itself asked for, wherever and by whomever it is carried out; changes nobody asked for, made directly
on storage, stay outside. *Alternative:* leave the wording; F7 then falls outside the guarantee it motivates.

**Not referred, but changes observable behaviour of the existing tool if adopted:** recording incorporation per
contribution on the witness of the Target (c5). It follows from I-03 and I-06 **[D]**; when and whether Core adopts
it is for the roadmap, not for this design.

**Questions for the other lines.**
- *Line 1 (direct Governed Operation):* is the single record opened at the start sufficient as the intent (4.1),
  and does a direct operation interrupted between its change and its record need anything beyond that?
- *Line 2 (coordinated Mission):* who is the disposition holder per Work Package, and does COO hold that relation
  where the replacement report needs it? Is assessment offered the whole change of an attempt? What does a replaced
  *coordinator* leave behind: the same takeover contract, one level up?
- *Both:* is one attempt identity, carried on allocation taken up, contribution and outcome, acceptable as the
  shared minimum; and where do outstanding obligations go when an Undertaking ends with an intent still open?
