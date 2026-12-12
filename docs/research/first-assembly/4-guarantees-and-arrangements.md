---
title: "First Assembly, design line 4: guarantees and arrangements"
description: "Working document of design line 4 of Operation First Assembly: existing guarantees made intelligible and the four guarantees per arrangement. Kept as written."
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

# First Assembly, design line 4: guarantees and arrangements

> [!NOTE]
> **A design-line working document, kept as written.** This is
> design line 4 of four of [Operation First Assembly](./README.md), written on 11 December 2026
> from one common brief. Its proposals are **Candidate** unless the
> reference says otherwise: the
> [Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md)
> decided two of the referred matters, and the
> [architecture pages](../../architecture/README.md) say what stands.
> The assembled result is the [synthesis](./5-synthesis.md); what entered
> the reference is listed in the [undertaking record](./README.md#the-assembled-design-in-brief).
> Beside it: [line 1](./1-governed-operation.md), [line 2](./2-coordinated-mission.md), [line 3](./3-interruption-and-recovery.md), [the synthesis](./5-synthesis.md).
> Statements about existing software are evidence at the pins Core
> `b7b31eceeb`, Events `86df42496c`, Charter `3c2d7f6a6e` and open packs
> `f3349a75a4`; code paths are relative to those repositories. Nothing
> in the text was changed.
> The text is as wide as it was written.

Commissioned by the disposition of Operation Clear Deck, section 4. This line makes the existing guarantees
intelligible to engineers (Part A), specifies the four architectural guarantees for three arrangements (Part B),
and says what follows for design (Part C).

**Marks.** **Decided**: taken from the reconciled reference or the disposition. **Candidate**: this line's
proposal. *Alternative*: a choice not recommended. **Refer**: for the Architect. Evidence labels are those of the
research: [X] reproduced by execution, [O] observed in code or an accepted Core record, [H] historical, [R]
relayed, [I] interpretation. "P-n" and "F-n" are probes and findings of Hidden Treasure's operational evidence;
"CC-nn", "G-nn" its capability maps; "IL" is Independent Lives; "CS" is Crime Scene. Core paths are relative to
the Core repository at `b7b31eceeb` unless another baseline is named.

**What this is not.** Not a census, not a ratification of behaviour, not an enforcement regime and not a release
gate (disposition, section 4). Nothing here changes current operational authority or authorises a cutover.

## Summary

1. Fourteen material guarantees of the existing ecosystem are identified. Ten have a purpose worth preserving
   under any arrangement and four only in part; nearly all are worded today in Git's terms. Eight are stated
   beforehand in accepted Core records or contracts; three are observed behaviour nobody is recorded as
   promising, and three were first written down by a fix, a ruling or a refusal text.
2. The strongest existing guarantees are qualified on one path only: the command-line landing. A second landing
   executor has no rollback, and the eight removal obligations bind one caller.
3. The four architectural guarantees become designable once an arrangement declares six things. Part C gives
   them as a form, filled in for the existing Git arrangement.
4. The three defects the guarantees review found are resolved as proposals: one strength for continued
   availability (no extinguishing without resolution, at the act); a boundary for silent overwrite that
   *includes* a manual reconciliation the operation asked for; detection that is a condition of the write.
5. Partial success is made discoverable without the performer by one condition, not a mechanism: intent is kept
   before the first effect, or each effect names the work it belongs to.

## Part A. The existing guarantees

### A.1 The five-way distinction, as used here

**Decided** (disposition, section 4). Five things are kept apart. The letters are this line's shorthand.

| Class | Meaning | How it is recognised here |
|---|---|---|
| **G** | Intended and applicable guarantee | Stated before the fact in an accepted Core record, a contract or a user-facing text, with a path it applies to |
| **B** | Observed implementation behaviour | Seen by execution or reading; nobody is recorded as having promised it |
| **E** | Assurance evidence and its limitations | The tests, probes and incidents that bear on it, and what they do not show |
| **C** | Incidental implementation constraint | True because of how Git or the present layout works; nobody chose it as a promise |
| **U** | Candidate guarantee or unresolved expectation | Implied, first stated by a fix or ruling, or contradicted by another text |

One guarantee usually has parts in several classes. The table gives the class of its core statement; the
entries below split it.

### A.2 Overview

| Id | Guarantee, in plain words | Core class | Purpose survives any arrangement? | Qualified on |
|---|---|---|---|---|
| EG-01 | Only reviewed content lands: an approval names the commit reviewed and bounds what may land | G | Yes: acceptance identifies its content | CLI landing |
| EG-02 | A failed landing restores every ref it moved and never one it did not write | G | Partly: honest outcome yes; restoration is Git's | CLI landing |
| EG-03 | Proof before destruction: eight obligations before a worktree or branch is removed | G | Yes: irreversible acts need proof | One caller (`doctor workspaces --prune`) |
| EG-04 | A commit holds exactly the requested paths, on the declared destination | B | Yes: a write touches only what was asked | Read, not exercised |
| EG-05 | The log prevails over the snapshot; recorded lane state replays deterministically | G | Partly: derived views never prevail | All read paths probed |
| EG-06 | An append is locked, atomic and read back; a torn line is a refusal | B | Yes | The fenced writers only |
| EG-07 | A claim is exclusive; replacing the claimant is an explicit, reasoned act | B | Partly: explicit replacement yes; exclusivity is open | `lanes`, one clone |
| EG-08 | Landing one Mission never changes another Mission's records | U | Yes: non-interference across Undertakings | Status record only |
| EG-09 | Cancelled, rejected or unreviewed work never lands with success | G | Yes | CLI landing |
| EG-10 | Evidence gates never read a failed contact as "absent"; stale evidence refuses | G | Yes: "could not ask" is not "no" | Not exercised by any probe |
| EG-11 | The pack bytes a build runs are the pinned bytes, or the fetch refuses | G | Yes | Fetch and vendor |
| EG-12 | A refusal names its reason and a remedy that works | U | Yes | 5 of 7 remedies worked |
| EG-13 | The upgrade ledger is the authority for "already applied" | G | Partly: one authority yes; the ledger form is Core's | Upgrade runner |
| EG-14 | An operation does not report success over a loss it caused | U | Yes | Per fix |

### A.3 The entries

Each entry gives purpose and beneficiaries; the responsible mechanism; where it applies; enabling conditions;
behaviour under failure; evidence and limits; and what is purpose and what is Git.

**EG-01. Only reviewed content lands.**
- *Purpose, beneficiaries.* Whoever accepts work, and whoever relies on the target, can trust that what landed
  is what was reviewed. It is also the witness that tells "accepted" from "present".
- *Mechanism.* The approval stamp: the lane head recorded on the approval event. One reader resolves it. A commit
  after the stamp refuses (`LANE_MOVED_AFTER_APPROVAL`); a missing stamp refuses (`APPROVAL_STAMP_MISSING`), with
  no fallback to the lane tip (Core ADR `4.x/2026-10-04-5`) [O].
- *Applies to.* `consolidate` at claim time, before anything moves.
- *Enabling conditions.* The lane branch exists; the stamp resolves; contributions have a fixed identity.
- *Under failure.* Refusal before mutation. The stamp was enough to rebuild a deleted lane branch (P-3) [X].
- *Limits (E).* Identity is a caller-supplied string, so "reviewed by someone else" is asserted (CC-07). The
  review range offered to the reviewer is filtered to the package's own paths, so a stamp can cover content the
  reviewer was not shown (F7) [X]. Two packages on one lane share a stamp ([H], Switchyard). Approvals older than
  the stamp's introduction carry none.
- *Purpose or Git.* Purpose: **an acceptance names what was accepted**. Git: the name is a commit id and the
  bound is ancestry (C).

**EG-02. A failed landing restores what it moved, and nothing else.**
- *Purpose, beneficiaries.* Operators and everyone sharing the target: a failed landing leaves no half-moved
  state, and never undoes another writer.
- *Mechanism.* Gate, then mutate, with rollback (Core ADR `3.x/2026-09-19-1`). One pre-mutation record of every
  ref, written before the first move; compare-and-swap restore; a ref not in the record is never moved; a tip
  this run did not write is reported `NOT_RESTORED` (`src/specify_cli/consolidation/rollback.py`) [O].
- *Applies to.* The CLI's `consolidate`, including `--abort`.
- *Enabling conditions.* All refs in one repository; the record survives the process.
- *Under failure.* Six distinct refusals left every ref at its pre-run commit with a per-ref table; after
  `SIGKILL`, `--abort` restored from the record (P-5, P-6) [X].
- *Limits (E).* (a) Forward recovery did not converge: resume rolled the target back and a further run landed
  again (F4) [X]. That is behaviour (B), not a promise. (b) The lock that blocks resume carries no owner, so "died"
  cannot be told from "running" [X]. (c) The user guide says an abort "never overwrites a commit that someone
  else added"; Core's own residual list recorded a window where it could, and a probe reproduced a stranded
  commit at an earlier baseline (IL "D2"; CS E-13) [X][H]. The ADR records that residual as closed by an
  amendment of 2026-12-08; that fix was not re-probed. (d) Not tried with a published target: the recovery path
  moves the target backwards (P-6). (e) The orchestrator API's landing has no rollback (CC-19) [O].
- *Purpose or Git.* Purpose: **an honest outcome, per destination, and no reversal of a foreign change**.
  All-or-nothing restoration is available because refs are cheap to move back (C). The reference does not promise
  restoration in general; in this arrangement the promise stands.

**EG-03. Proof before destruction.**
- *Purpose, beneficiaries.* Nobody loses the only copy of work to a clean-up.
- *Mechanism.* Eight named obligations (O1 clean tree, O2 no live process, O3 landed against a named remote, O4
  reflog-only commits kept under a ref, O5 compare-and-swap deletes, O6 rebase landings count only by proof, O7
  never `--force`, O8 a recreate hint), enforced at one guard entry; "cannot tell" refuses (Core ADR
  `4.x/2026-11-06-1`) [O].
- *Applies to.* It **binds one caller**. Consolidate cleanup, the teardown late window, lane release and lane
  teardown "adopt it in their own slices".
- *Under failure.* Refusal; a refusal after the worktree removal is reported with what was removed and how to
  recreate it.
- *Limits (E).* Read, not exercised, by the capability line; red-first tests exist per obligation [O]. A
  fail-open path in the absorption proof was reproduced through the real CLI with a merge driver, fix in flight
  at the pin (Switchyard, "confirmed data-loss defect") [R]. The ADR lists residuals: one git call's window on a
  detached worktree; a stale remote-tracking ref may vouch. **None of the eight asks whether anyone still needs
  the thing** (IL): they are about loss of content, not about dependants. One special case holds a cancelled lane
  that a live lane depends on, added after an incident.
- *Purpose or Git.* Purpose: **an irreversible act discharges stated proofs, and retirement leaves a way back**.
  The eight obligations are Git's shape of it (C).

**EG-04. Exact-path commit to a declared destination.**
- *Purpose.* Recording a fact never sweeps up an operator's unrelated work or lands on the wrong branch.
- *Mechanism.* `safe_commit` checks destination shape, worktree membership and HEAD before touching the index,
  refuses a directory argument, and uses `commit --only`; one pure function decides protected destinations
  (CC-18, CC-13a) [O].
- *Limits.* Read, not exercised. The protection is auditability, not unforgeability, by the module's own
  statement. Nobody is recorded as promising it to users: class B, with a purpose worth stating.
- *Purpose or Git.* Purpose: **a supported write affects only what it named, where it was declared**.

**EG-05. Log precedence and deterministic replay.**
- *Purpose, beneficiaries.* Every reader gets the same answer about recorded lane state.
- *Mechanism.* The snapshot is derived and never trusted; the fold sorts by `(at, event_id)` and de-duplicates
  on `event_id` [O].
- *Under failure.* A deleted or falsified snapshot changes no read and is rewritten by the next write; a
  duplicated or reordered line changes nothing; a torn line refuses reads and writes with its line number (P-4)
  [X]. 860 committed logs replay without error [X].
- *Limits (E).* Precedence and sufficiency only. **Completeness is not protected in the tool**: a truncated tail
  passes validation once the snapshot is rebuilt, and the next command commits the short log (F2) [X]. Git history
  is the only independent witness and the tool does not consult it. Ordering is wall clock, which silently picks
  a winner between conflicting facts; one replayed lane differed for that reason.
- *Purpose or Git.* Purpose: **a derived view never prevails over its source; replaying the same record gives
  the same state; a retried write is recognised**. Byte equality and the nine-lane vocabulary are not part of it.

**EG-06. Locked, atomic, verified append.**
- *Mechanism.* Per-Mission lock, atomic append with readback, raw primitives fenced by an architectural test
  that passes (CC-05) [X]. *Limits.* About fifteen append implementations exist across the logs [H]; the single
  writer is a target, not a fact. Class B with class-G intent in Core's records.

**EG-07. Exclusive claim; explicit takeover.**
- *Purpose.* Two actors do not unknowingly work the same package; a replacement is attributable.
- *Mechanism.* A claim by name; a second actor is refused; takeover needs `--force` and a note; recovery acts as
  a named system actor and never advances past `in_progress` (P-1, CC-06) [X][O].
- *Under failure.* The departed actor's committed and uncommitted work survives in the reused worktree [X].
- *Limits (E).* No liveness: a claim never expires and a dead process id is recorded, not checked (F5). After
  takeover "who implemented" has two answers (F6). One clone only.
- *Purpose or Git.* Purposes: **replacing a performer is an explicit, attributable act, never an inference from
  silence; recovery does not advance the work**. Exclusivity itself is observed behaviour (B); the reference
  leaves concurrency open. See referral R-2.

**EG-08. Other-Mission isolation.**
- *Purpose.* Work on one Undertaking does not alter another's records.
- *Standing.* U. In Core it is stated only by a fix's changelog after three incidents in which a squash landing
  rewrote other Missions' state at exit 0 (IL, #7887 family) [H]. A gate caught one such landing (CS).
- *Limits.* Fixed for the status record per changelog, run by nobody; a stated limit is current: "another
  Mission's other planning files are not judged". The cause is co-location (several Missions' records in one
  tree), a constraint (C) of the arrangement.

**EG-09. Cancelled or unreviewed work does not land with success.**
- *Mechanism.* The terminal-lane invariant is hard regardless of gate mode (ADR `3.x/2026-09-19-1`, D2);
  `CANCELED_REACHABLE_VIA_DEPENDENCY` and the review-window reconciliation refuse (Switchyard; P-3) [O][X].
- *Limits.* Detected at landing, not when the cancellation happens (F8): a dependant learns late. The diagnostic
  names the mechanism that caught it, not the cause.
- *Purpose.* **A disposition is honoured at incorporation**: what was not accepted is not incorporated (I-02,
  I-03 kept apart).

**EG-10. Origin-freshness evidence.**
- *Mechanism.* One owner of remote contact; a gate classifies each trusted branch against a remote that answered
  in this invocation; `unreachable` fails closed at landing with a per-invocation opt-out that prints what risk is
  accepted (Core ADR `4.x/2026-10-06-3`) [O].
- *Limits.* Every Hidden Treasure probe ran with the check off and no remote: **not exercised**. The gates rely
  on lane and coordination branches the tool never publishes, so across machines it depends on manual pushes
  (Switchyard) [H].
- *Purpose.* **Failure to ask is reported as such and is never read as absence.**

**EG-11. Pack pin integrity.** Pin = repository, commit and two digests; a mismatch refuses; both fetched trees
verify (G-01) [X]. *Limits.* No publisher identity; mission definitions and templates are covered by the tree
digest only. Purpose: **an actor can say exactly which governing content it ran with**. This is the existing
witness for "as of" in applicable expectations.

**EG-12. Refusal with a named remedy.**
- *Standing.* U. The convention is real (CC-25); the reference carries it as a Candidate convention. The only
  three guarantees stated before their incident were recovery statements, and nobody answers for a remedy being
  true (IL). Five of seven remedies worked when followed literally (P-7) [X]; one refusal names a repair that does
  not clear it (IL "D1", open at its baseline).
- *Purpose.* **A refusal leaves the actor an intelligible option** (D-09, D-13).

**EG-13. The upgrade ledger as execution authority.**
- *Mechanism.* Two append-only partitions (tracked and clone-local) are *the* authority for "already applied"
  (Core ADR `4.x/2026-10-17-1`) [O].
- *Limits.* One relayed case of a migration recorded as settled without having run [R]: a record taken for
  present applicability (I-06). No upgrade floor is enforced and no support policy is written [H].
- *Standing under the disposition.* **Decided** (section 3): the current operational authority remains in effect
  until an authorised transition establishes a successor. This entry records the guarantee; it proposes nothing.

**EG-14. No success over a loss.**
- *Standing.* U, as a general statement. Three incidents ended with exit 0 after losing or rewriting something
  (IL: #7300, #7887, #7940), each closed by its own fix. No Core record states the general rule; EG-02 and EG-09
  are its stated instances.
- *Purpose.* **Partial success is not reported as success** (**Decided** in the reference).

### A.4 Left out, and why

Transition legality and the audited override (CC-04): a matter of shared work semantics, handled by the scenario
lines. Reviewer independence (CC-07): able, not qualified, because identity is asserted. Frozen lane membership,
topology settled at first finalize, the run-advance compare-and-swap, "read-only commands stay read-only", the
layer rules, the C2 error contract: real and stated, and either instances of an entry above or properties of the
present layout. The Events and Charter contract tests: designed and consumed by nothing in production at the
pins, so not existing guarantees. Performance budgets and CI gates: assurance practice, not guarantees to users.

### A.5 What Part A shows

- **Three recurring purposes** carry most of the value: acceptance names its content (EG-01, EG-09); an honest
  per-destination outcome with no foreign reversal (EG-02, EG-14); proof before an irreversible act (EG-03).
- **"Qualified on one path" is the commonest limitation.** A reader of a guarantee has to ask which entry point.
- **What Git supplies for free** and another arrangement must replace or declare absent: content identity,
  ancestry as "is it incorporated", cheap restoration, an independent version history of the record, and
  conditional writes on refs (IL lists ten such properties).

## Part B. The four guarantees, per arrangement

### B.1 The three arrangements

| | A1 Git, co-located | A2 Git, separated coordination | A3 Shared document store with activity log |
|---|---|---|---|
| Result held in | Target and lane branches of one repository | The same | Documents in shared folders |
| Record held in | Tracked files on those branches | A destination no result commit covers: another ref namespace or repository | One append-only log document |
| Kept in one act | A record line and its snapshot; with care, a result and its record | Nothing across the two destinations | One document save |
| Example | Core's `lanes` topology, as probed | A successor to `lanes_with_coord`; not probed | A committee's papers and action log |

A3 is chosen because it has none of Git's free properties. All statements about A2 and A3 are **Candidate**;
statements about A1 cite evidence.

### B.2 A common fault vocabulary (Candidate)

An arrangement says, for each, whether it is in scope and what then happens: **F-a** the performer stops
part-way; **F-b** an operation is interrupted between destinations; **F-c** a second actor acts at the same
time; **F-d** a change is made directly on storage, outside supported operations; **F-e** a destination cannot
be reached; **F-f** a store is lost. Out of scope everywhere: a forged identity (identity is asserted in all
three), and the loss of a record together with every witness.

### B.3 History integrity

**Decided:** missing or inconsistent entries are detectable against expected evidence and an independent
witness; the reader-side check at the time of relying is the minimum. **Candidate additions:** (i) the
arrangement names its witnesses *and whether the keeper checks them*; (ii) two conflicting recorded facts are a
conflict to surface, not an order to compute.

**A1.**
- *Declares.* Expected evidence for a coordinated Work Package: its transitions, and an approval carrying the
  reviewed commit. Witnesses: the version history of the log file (independent; **not checked by the tool**);
  the contribution the stamp names (independent; checked at landing); the snapshot (not independent). Detects: a
  torn line; a falsified snapshot. Does not detect: a removed or truncated entry once the snapshot is rebuilt.
- *Enabling conditions.* Each record write is committed promptly; the log is append-only.
- *Responsible.* The writer for reaching the record; the keeper (the status store) for comparing with witnesses
  it holds; the reader that relies on "accepted" for resolving the stamp.
- *Breach test.* A log that is not an extension of its last committed version is accepted and committed. P-4
  variant E is this breach [X].
- *Crash.* An append either reached the file or did not; a torn line refuses. An appended, uncommitted line after
  a crash was not probed.
- *Cannot promise.* Completeness beyond expected evidence; agreement between two clones that each appended.
- *Option (adapt).* At write, the keeper checks that the new log extends the committed one. The witness is
  already at hand; this adds no record. See R-6.

**A2.**
- *Declares.* The same expected evidence. Witnesses: the coordination destination's own history; the
  contribution destination (does the named commit exist there?); a reader's cursor that names the commit it was
  taken at. A missing or unreadable coordination destination is a typed answer distinct from an empty history.
  Core's records already decide this for coordination Missions (ADR `4.x/2026-11-06-6`, D-3) [O].
- *Enabling conditions.* An append is a commit conditional on the tip the appender saw (F-c: the loser re-reads
  and re-appends; an `event_id` makes the retry harmless). Entries name contributions by identity, not by place.
- *Breach test.* As A1; or a reader is given an empty history when the destination was unreachable; or a second
  record is started elsewhere and taken as authoritative.
- *Crash.* F-b is ordinary here: see B.7.
- *Cannot promise.* That a commit the record names is present in the contribution destination; the reader checks.

**A3.**
- *Declares.* Expected evidence is light: one log entry per disposition, naming the document and its revision.
  Witnesses: the store's revision history of the log document, *if the store keeps one and for how long*; a
  running entry number, which makes a gap visible inside the record itself; the cited document revision.
- *Enabling conditions.* Entries are appended, not edited; each carries its number and author.
- *Breach test.* An entry number is missing or repeated and the log is relied on as whole; or the log cites a
  revision the document no longer has and that is taken as present.
- *Crash.* A save happened or did not.
- *Cannot promise.* Detection of a truncated tail where the store keeps no history. Then the arrangement says:
  reader-side check only.

### B.4 Continued availability

**One strength (Decided in the reference as reconciled; confirmed here as the single reading).** A retirement or
deletion that would extinguish an established dependency does not go ahead as it stands: it is refused, or the
dependency is first resolved. Notice afterwards is owed in addition and never fulfils the guarantee. The
catalogue's "refused while outstanding" and invariant I-05 say the same; no page should say "without notice" as
the failure condition.

**Candidate precision, common to all three.**
- *Established has a moment.* A dependency is established when it is stated where the custodian looks at the time
  it acts. Stated elsewhere, it is a need, not yet an established dependency.
- *The check holds at the act.* The removal is conditional on the state the custodian examined (as O5 does for
  tips), or the arrangement states the window in which a newly stated need can be missed.
- *Cannot consult is not "none".* A custodian that cannot reach the place where needs are stated treats the
  answer as not established. It may retire reversibly and report. It does not delete.
- *Retire before delete, where the arrangement can keep the thing recoverable.* The report of a retirement is
  kept somewhere that outlives the resource, with how to get it back.
- *A silent dependant.* A need may be discharged by whoever the dependency's own conditions name, or failing
  that by whoever may decide for the dependent Undertaking. Silence discharges nothing.

**A1.**
- *Declares.* What can be depended on: a lane's reviewed commit, a branch, a worktree, a pinned pack. Where
  needs are stated: Work Package dependencies and lane dependencies inside one Mission. **Across Missions: nowhere;
  the protection is not available and the arrangement says so.** Substitution is native: a commit kept reachable
  under another ref meets a need for content.
- *Responsible.* The destructive guard, for removals routed through it; the command that cancels or lands, for
  the rest.
- *Breach test.* After a supported removal or cancellation, something a stated dependency names is unreachable
  from every ref of the clone, or its dependant can no longer land, and no resolution was recorded.
- *Today.* The purpose is protected against loss of content on one path (EG-03) and against one dependant case.
  Force-cancelling a depended-on package proceeds without consulting the dependency; the consequence is caught at
  landing, fail-closed, and nothing was physically lost (P-3) [X]. Under the one strength this is **late
  detection, not a breach by loss**: a shortfall for maintainers to assess, not a reason to weaken the wording.
- *Crash.* Removal, then compare-and-swap branch delete; an interruption between leaves a branch without a
  worktree and a printed way back.
- *Cannot promise.* Needs never stated; other clones (lane refs are not published); deletion by hand (F-d),
  though the approval stamp was enough to rebuild in P-3.
- *Option (adapt).* The guard entry also consults stated dependants before a removal; cancellation consults the
  same predicate. One existing helper already computes reverse dependencies and feeds only warnings (IL).

**A2.**
- *Declares.* Additionally: **the coordination destination is itself depended on** by every pending operation
  that reads it. Retiring it is a retirement under this guarantee. Three incident families turn on exactly this
  (IL: #7300, #7956, #8009).
- *Enabling conditions.* The report of a retirement lives outside what is retired. The custodian of one
  destination can reach the place where needs on it are stated, or treats the answer as not established.
- *Breach test.* As A1; or a pending operation finds its record destination gone with no report of where its
  content went.
- *Cannot promise.* Atomic "check dependants, then delete" across two destinations: state the window.

**A3.**
- *Declares.* Needs are stated on the thing itself (a "needed by, until" note on the document or folder) or in
  the log; the custodian is the folder's owner. Retire = move to an archive folder; delete = purge.
- *Breach test.* A document carrying an undischarged "needed by" note is purged; or archived with no entry saying
  where it went.
- *Cannot promise.* Protection from the store's administrator; needs stated only in someone's head or mail.

### B.5 Applicable expectations

**Decided:** a participant can establish what applies and how strongly; an unresolved conflict is "not
established" and is referred; combination semantics belong to the Charter problem space and are developed
through scenarios (disposition 2.5). This line adds no combination rule. **Candidate additions:** (i) **the
answer carries its moment**: it names the revision of the governing content it was resolved against; (ii)
**could not ask is not "nothing applies"**; (iii) what applied to past work stays knowable in proportion, by
keeping that name with the fact it governed.

**A1.**
- *Declares.* Resolver: Core's per-action resolution over pinned pack content and the project charter. The
  moment is nameable today: pack pin and digests (EG-11), a charter digest in the analysis report, a governance
  context hash on a directly invoked operation. Force: **not carried**; guidance and obligation arrive in one
  delivery (capability assessment, UCap-03).
- *Responsible.* Pack maintainers for content; whoever adopted the charter for force; the resolver for the
  answer; the actor for acting on it.
- *Breach test.* An actor was bound by an expectation it could not have found; or two actors asking about the
  same work at the same named revision receive different answers; or an obligation was delivered
  indistinguishable from guidance and then enforced.
- *Today.* Resolved live at each step; a mid-Mission change is noticed only through a freshness gate; the status
  log records nothing about which governance applied (F10) [X]. One gate shipped fail-open [O].
- *Interruption.* A query: no answer is "not established".
- *Cannot promise.* Narrowing by default (35 of 38 directives reach `implement`); reconstruction of what applied
  to a past transition.
- *Option (adapt).* Keep the hash the Op record already takes with the facts of an attempt and an acceptance.

**A2.**
- *Declares.* Governing content lives in its own destination (a pack repository; in the intended architecture a
  Charter service, whose *operational* authority is not assumed here). A resolver working from a copy names the
  copy's revision; it cannot know the copy is stale, so it does not claim currency. Currency is the reader's
  comparison against the source, on the pattern of EG-10.
- *Breach test.* As A1; or an answer from an unreachable source is reported as "no expectations".

**A3.**
- *Declares.* Expectations are documents (terms of reference, a policy). Resolution is a person's reading or a
  secretary's answer; the answer cites documents, their dates and whether each is a "must" or a "should".
  Conflicts go to a named decider.
- *Breach test.* A participant is held to a document that was not in the place the arrangement names.
- *Cannot promise.* Mechanical resolution, or that the answer was read.

### B.6 Protection against silent overwrite

**Boundary of "supported operations" (Candidate; see R-5).** A supported operation **includes any
reconciliation it asked for**. When an operation refuses and names a remedy that has an actor resolve a conflict
by hand, and the result re-enters through the operation, the replacement of independent work that results is
within the guarantee. Why: the hand step exists only because the operation delegated it; the effect reaches the
destination through the operation; and the reference's own motivating case (F7) is of exactly this shape, so a
boundary that excluded it would leave the guarantee with nothing to protect in practice. What stays outside:
changes made directly on storage that no supported operation requested or carried (F-d). For those only the
reader-side check of history integrity is owed.

Inclusion does not forbid the resolution. Resolving a conflict in favour of one side is a judgement an entitled
actor may make. The guarantee concerns the **silence**: the operation reports what was replaced, to whoever
holds the disposition of the replaced work, and does not leave a record of acceptance standing for content no
longer present.

**Detection holds at the write (Candidate).** "An operation that looks before it writes" is replaced by: **the
write is conditional on what the operation saw, or the arrangement states the window.** *Independent* means
produced by another attempt, Work Package or Undertaking, and not the operation's own earlier effect.

**Enabling condition added (Candidate).** The reporting duty needs content at the destination to be attributable
to an accepted contribution. Where it is not, the duty is not available and the arrangement says so; the
operation is not asked to know what it cannot.

**A1.**
- *Declares.* Detects: prior effect by ancestry or an absorption proof (subject to the open fail-open path,
  EG-03); a concurrent writer by compare-and-swap on the ref; a textual conflict; an unexplained ref move. Does
  not detect: a non-conflicting stray change in another package's scope (not probed); a replacement carried by a
  reviewed conflict resolution (F7). Window stated: a detached worktree removal, one git call.
- *Responsible.* The landing operation; on the second executor, nobody (no rollback, R-7).
- *Breach test.* After a supported operation, including a resolution it asked for, content named by an approval
  stamp is absent from the target, its Work Package reads `done`, and no report reached the holder of that
  package's disposition. P-5's end state is this [X].
- *Crash.* Pre-mutation record, conditional restore, foreign tips left alone (EG-02). Withdrawing an effect
  others may already have fetched is not the operation's own business: it is reported, and it is a judgement.
- *Cannot promise.* Semantic interference without textual conflict.
- *Option (compose).* Before recording `done`, apply to each approved package the absorption check the tool
  already runs when deciding whether a lane may be removed. In P-5 that check did fire, as a kept lane with a
  reason code; it was not connected to the package's status. Switchyard lists a refusal code
  `APPROVED_CONTENT_MISSING`; why it did not fire in P-5 was not traced and is a question for maintainers.

**A2.**
- *Declares.* Each destination's write is conditional on its own tip. No condition spans both. A retried record
  write is recognised by its `event_id`; a retried contribution by its commit identity.
- *Breach test.* As A1; or a retry produces a second, different record of the same act.
- *Cannot promise.* That the record and the contribution move together.

**A3.**
- *Declares.* Whether the store offers a conditional save on a revision token. If it does, a save that finds a
  newer revision refuses and the editor reconciles. If it does not, **the protection is not available**; the
  arrangement says so and makes exclusive allocation of the document a precondition instead (one editor at a
  time, by a note on the document).
- *Breach test.* A save replaced a revision its author never saw, with no notice to that revision's author.
- *Cannot promise.* Anything about copies taken outside the store.

### B.7 Partial success, discoverable without the performer

**Decided:** partial success and outstanding obligations remain intelligible and discoverable without depending
exclusively on the actor that performed the work.

**Candidate condition (one of two, the arrangement says which).** Where an operation touches more than one
destination, either (a) **intent before effect**: a durable note of what the operation is about to do, and to
what, is kept before its first effect; or (b) **self-identifying effects**: each effect names the Work Package
and attempt it belongs to. Either lets a later party establish, from the destinations alone, that something is
half done. A note of intent or a lock names who took it, when and for which operation.

**Candidate trigger.** No background process. Whoever next takes up the Work Package, or relies on its record,
looks. Finding a half-done operation is an outcome to report, not an error; resume, compensate or abandon
remains a judgement.

**Candidate ordering for a contribution and its record.** Effect first, self-identifying; record second. The
other order leaves a record that claims what is not there. That case is caught by the reader-side check, but it
misleads until someone looks; an orphan contribution misleads nobody.

| | A1 | A2 | A3 |
|---|---|---|---|
| Form used | (a) for landing: the pre-mutation record of refs [X]. A result and its record can share one commit | (b) for a contribution: a trailer or ref name carrying Work Package and attempt. (a) for multi-ref operations | (b): the document names the action it answers. The log entry follows |
| Found by | The next landing command, via the record and the lock | The next actor on the Work Package: a self-identifying contribution with no completion record | The next reader of the log against the folder |
| Gap today | The lock names no owner; resume is not reachable without removing it by hand (P-6) | Not built; `COORD_MOVED_AFTER_LANDING` exists and was not exercised | None known |

```mermaid
sequenceDiagram
    participant A as Actor A (attempt 1)
    participant C as Contribution destination
    participant R as Coordination destination
    participant B as Actor B (later)
    A->>C: Command: keep contribution, naming WP-7 and attempt 1
    C-->>A: kept, identity c1 (write conditional on tip seen)
    Note over A: A stops before the record is written
    B->>R: Query: state of WP-7
    R-->>B: in progress, attempt 1, no contribution recorded
    B->>C: Query: contributions naming WP-7
    C-->>B: c1, attempt 1
    Note over B: half-done operation established from the destinations alone
    B->>R: Fact: contribution c1 of attempt 1 found unrecorded
    Note over B: resume, compensate or abandon is a judgement for whoever holds WP-7
```

*Proposed here. Editable source. The exchange kinds are those of the collaboration catalogue.*

## Part C. What follows for design

### C.1 What an arrangement owes: six declarations

**Candidate.** Not a schema and not required of every promise: a short statement, written once per arrangement,
that gives "the arrangement says so" its content. Filled in for A1 from the evidence. "Core" means the
command-line paths at the pin; every cell inherits the probes' limits (one topology, one clone, no remote).

| Declaration | A1: Git, co-located (`lanes`), as evidenced |
|---|---|
| **1. Destinations and what one act covers** | Target, lane and Mission branches in one repository; records are tracked files on the target. One commit covers a record line and its snapshot. A landing moves several refs and is **not** one act |
| **2. What the destination can detect** | Prior effect (ancestry; absorption proof with one open fail-open path). Concurrent writer on a ref (compare-and-swap). Textual conflict. An unexplained ref move. A torn record line. **Not:** a truncated record; a non-conflicting stray change; liveness of a claimant; another clone's unpublished refs |
| **3. Witnesses, and who checks them** | Version history of the record: exists, unchecked. The approval stamp against the lane: checked at landing. A remote's view of evidence branches: checked when a remote exists and the check is on. The snapshot: not a witness |
| **4. Faults and what happens** | F-a performer stops: claim stands; takeover is an explicit forced act; partial work kept. F-b landing interrupted: pre-mutation record; abort restores; resume not reliable. F-c second actor: claim refused; ref writes conditional. F-d direct change: undetected by the board; caught at landing if it breaks attribution. F-e remote unreachable: refuses at landing unless opted out. F-f store lost: nothing promised |
| **5. Where needs and allocations are stated** | Dependencies: per Work Package and per lane, inside one Mission; consulted at claim and at landing, **not** at cancellation or removal (one exception). Allocation: exclusive by name. Expectations: resolved live; the moment is nameable by pin and digest, and is not recorded with the work |
| **6. What cannot be promised here** | Completeness of the record inside the tool. Needs across Missions. Rollback of a target others have fetched. The same guarantees through the orchestrator API's landing. That "done" means present |

For A2 the same six lines differ mainly in 1 (nothing spans the two destinations), 3 (the contribution
destination becomes a witness that must be reached) and 4 (F-b is ordinary, and B.7's condition applies). For A3
they differ in 2 (conditional save or none) and 3 (store history or a running number).

### C.2 What an engineer takes from this

1. A guarantee is quoted with its path. "Landing rolls back" means the CLI's landing.
2. Six purposes are carried into any successor arrangement (**Candidate** list for R-1): acceptance names its
   content; a write is conditional on what was seen; an honest per-destination outcome; proof before an
   irreversible act, with a way back; "could not ask" is never "no"; a derived view never prevails.
3. Git-shaped realisations of those purposes are **retained** as they are in the Git arrangement: the approval
   stamp, the rollback authority, the compare-and-swap ref primitives, the exact-path commit, the destructive
   guard entry, the locked append with de-duplication, the pin format, the typed missing-destination answer.
4. Four **adaptations** are proposed, each using something that exists: the guard consults stated dependants; a
   lock or intent note names its owner; the record keeper checks the witness it already has; the governance hash
   travels with the facts of the work. One **composition**: the absorption check before `done`. One thing to
   **introduce**, and only for a separated arrangement: self-identifying contributions. Nothing to **replace**.
   Whether the second landing executor is **retired** or composed with the rollback authority is for its
   maintainers (R-7).
5. No new record, register or gate follows from any of this.

### C.3 Decisions referred to the Architect

| # | Decision | Options | Consequence | Recommendation |
|---|---|---|---|---|
| R-1 | Which existing guarantees are binding as "existing supported guarantees" | (a) the purposes in C.2 item 2, with EG-01, 02, 03, 09, 10, 11, 13 as their stated Git form on the paths named; (b) every entry as worded; (c) leave them in component records | (a) lets a successor differ in mechanism and still be held to something; (b) sanctifies behaviour such as rollback-and-redo; (c) keeps the set unnamed | (a) |
| R-2 | Exclusivity of allocation | (a) a property the arrangement declares; replacement always explicit; a replaced attempt's effects are refused where detectable, else arrive as a conflict; (b) a domain rule: one attempt at a time | (a) keeps joint and parallel work possible, and makes exclusivity a precondition for work that cannot be repeated; (b) matches the tool and excludes them | (a) |
| R-3 | Restoration after a failed incorporation | (a) the Git arrangement keeps all-or-nothing for refs in one repository as its own guarantee; the domain promises only an honest outcome; (b) restoration becomes a domain guarantee | (b) cannot be kept in A2 across destinations or in A3 | (a), and withdrawal of a published effect is a reported judgement |
| R-4 | A custodian that cannot consult where needs are stated | (a) no irreversible deletion; reversible retirement with a report is allowed; (b) proceed and report | (a) can leave things kept until someone decides; (b) permits loss the dependant could not prevent | (a) |
| R-5 | Boundary of supported operations in silent overwrite | (a) includes a reconciliation the operation asked for; (b) excludes all hand changes | Under (a) the F7 end state is a shortfall against the intended guarantee, for maintainers to assess; under (b) the tool conforms and the guarantee does not cover its motivating case | (a) |
| R-6 | Who checks a record against its witness | (a) the reader-side minimum only; (b) also the keeper, wherever it already holds the witness | (b) closes the truncation case in Git at small cost and touches what the history is authoritative for | (b), decided together with that open matter |

**For maintainers, not for the Architect** (Legacy and Decalcification keep their authority). R-7: the second
landing executor without rollback. The user guide's abort sentence against Core's own residual record. Why
`APPROVED_CONTENT_MISSING` did not fire in P-5. A lock without an owner.

### C.4 Questions for the other lines

- *Lightweight Governed Operation.* What is the expected evidence for a directly invoked operation? History
  integrity is claimed only up to it. A close that accepts a commit id that does not exist (F9) suggests the
  floor is "an outcome that names its result, checked when relied on".
- *Coordinated Mission.* Where is a dependency between Work Packages stated so that the custodian looks there
  (B.4)? And does acceptance always name its content (EG-01's purpose) in every arrangement you use?
- *Interrupted execution.* Who establishes that an attempt has ended? B.7 gives the finder and the evidence; it
  does not say who may then decide. R-2's "replacement is explicit" assumes your line names that actor.
- *All lines.* Does any scenario need a guarantee that is not one of the four specialised to an arrangement? None
  was found here; EG-08 is non-interference across Undertakings, which silent overwrite covers once
  "independent" includes another Undertaking.

### C.5 Limits of this line

- No probe was re-run and no test executed. Statements about the tool are the research record's, at its pins,
  with its limits. Three Core decision records were read for their obligations (`4.x/2026-11-06-1`,
  `4.x/2026-10-04-5`, `4.x/2026-10-06-3`) and three in part (`3.x/2026-09-19-1`, `4.x/2026-10-17-1`,
  `4.x/2026-11-06-6`).
- A2 and A3 are designed, not observed. Nothing in the evidence exercises a separated coordination destination.
- The class given to each existing guarantee is this line's judgement. Two readers could differ between G and U
  where a fix's test is the first statement.
- The research's own caution applies: the reference's invariants were largely abstracted from this
  implementation, so agreement between Part A and Part B is weak evidence for either.
