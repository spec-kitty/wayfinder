---
title: "First Assembly, line 5: synthesis"
description: "Working document of Operation First Assembly: the synthesis that assembles the four design lines into one candidate solution architecture. Kept as written."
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

# First Assembly, line 5: synthesis — one solution architecture from the four design lines

> [!NOTE]
> **A design-line working document, kept as written.** This is
> the synthesis of the four design lines of [Operation First Assembly](./README.md), written on 11 December 2026
> from one common brief. Its proposals are **Candidate** unless the
> reference says otherwise: the
> [Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md)
> decided two of the referred matters, and the
> [architecture pages](../../architecture/README.md) say what stands.
> What entered the reference, and where, is listed in the
> [undertaking record](./README.md#the-assembled-design-in-brief).
> Beside it: [line 1](./1-governed-operation.md), [line 2](./2-coordinated-mission.md), [line 3](./3-interruption-and-recovery.md), [line 4](./4-guarantees-and-arrangements.md).
> Statements about existing software are evidence at the pins Core
> `b7b31eceeb`, Events `86df42496c`, Charter `3c2d7f6a6e` and open packs
> `f3349a75a4`; code paths are relative to those repositories. Paths were
> turned into links and one designation of the reviewers was replaced;
> nothing else was changed.
> The text is as wide as it was written.

Design phase 1 of Operation First Assembly. This document assembles lines 1 (directly invoked Governed Operation), 2 (coordinated
Mission), 3 (interruption and recovery) and 4 (guarantees and arrangements) into one model. It is a design proposal. It decides
nothing, authorises no implementation and proposes no cutover.

**Marks.** **[D: source]** taken as Decided, with its source: `ADR-0005` (Decisions 1 to 4), `ADR-0006`, `HT` (the disposition of
Operation Hidden Treasure), `CD` (the disposition of Operation Clear Deck, by section), or a reference page. **[C]** Candidate:
proposed by this design. *[A]* an alternative. **[R-n]** referred to the Architect (section 3). `CC-nn`, `G-nn`, `E-nn`, `P-n`,
`F-n` are evidence ids of the Hidden Treasure research; `EG-nn` are line 4's existing guarantees; `X-nn` and `UCap-nn` are rows of
the collaboration and capability views. Statements about existing software are evidence at the research pins, never intended
architecture. Intended architectural authority is not current operational authority **[D: CD 3; ADR-0006]**.

**The assembled design in eight sentences [C].**
1. Every operational fact has four parts that are named separately: its **author** (whose statement it is, and so who has authority
   over what it means), its **holder** (for an obligation: who is to see it resolved), its **keeper** (who preserves it and answers
   for what was recorded) and its **witness** (what it can be checked against). Most disagreements between the lines disappear once
   these four are not merged.
2. Work and attempt are two identities. They may share one value when a record of an attempt is also the first statement of the
   work, and every reference says which of the two it names.
3. There is one meaning of an Execution attempt under every arrangement, with one minimum of facts. There is no single required
   record shape.
4. An operation on destinations (handing in, incorporating, reconciling, recovering, retiring) is performed work. Custody applies
   its effects conditionally and bears witness. Coordination decides what follows.
5. An operation whose effects cannot be kept in one act is discoverable without its performer: an open attempt or an operation
   intent is kept where a successor looks before the first effect, or each effect names its work.
6. Replacing a performer or a coordinator is an explicit, attributed act. Silence, age and allocation establish nothing.
7. An acceptance names the content it accepted and the basis of the acceptor's authority. Presence in the current result is answered
   from the result.
8. An arrangement says what it provides. Guarantees are quoted with the arrangement and the path they hold on.

## 1. Conflicts and joins

Fourteen places where two lines answer one question differently, or leave a seam. J-1 to J-9 are the ones the commission expected;
J-10 to J-14 were found on assembly. Resolutions are **[C]** throughout.

**J-1. Identity: "one identifier, two roles" or separate work and attempt identity.**
- *Positions.* Line 1: the opening record's identifier names the attempt and, for work first stated there, the work; a second
  identifier is not required. Line 3: "an attempt has an identity distinct from the Work Package and the actor" is the enabling
  condition for everything in recovery. Line 2: a Work Package identity stable within the Undertaking; an attempt identity
  introduced and carried by existing facts.
- *Resolution.* The requirement is line 3's and it is semantic: **two identities**. Line 1's rule is kept as a permitted
  **representation**: one value may serve for both when the record of the first attempt is also the first statement of the work.
  Three conditions make that safe. (i) Every reference names the role it uses, through its relation: *serves* (a further attempt at
  that work), *concerns* (an assessment of that attempt's contribution), *includes* (an Undertaking or Mission takes that work in).
  (ii) An identifier means the same outside its container: a container-local handle such as `WP01` is a Work Package identity only
  together with its Undertaking's identity. (iii) An attempt identity is carried on the taking-on, on each contribution and on the
  outcome, so that "who performed" has one derivation.
- *Why.* Recovery needs to end attempt A1 without ending the work, and to refuse A1's late effects without refusing A2's. A single
  identity that is sometimes the work and sometimes the attempt cannot say that. Line 1's economy costs nothing once the relation is
  explicit.
- *Cost.* A reading rule that every consumer must apply; an attempt identity to introduce where none exists today (`CC-06`);
  qualification of container-local handles wherever they leave their container.

**J-2. Is an Op-shaped record the single attempt record under every arrangement?**
- *Positions.* Line 1 proposes it, for line 2 to test. Lines 2 and 3 decline: "introduce only an attempt identity carried by the
  facts that already exist; no new store"; "no lifecycle of its own".
- *Resolution.* **One attempt meaning, not one attempt record.** The shared minimum is: identity; the work it serves; who in fact
  performed, marked asserted or established; the reference to what applied; start; ending, how it ended and who established the
  ending; the contribution reference or "none". Shared semantics do not require identical records **[D: ADR-0005 Decision 3]**, so
  the architecture cannot require the Op shape. What it can require, and what excludes the twin-engine design, is this: **an attempt
  recorded under one arrangement is referable from another without being copied or replayed**, and two representations of attempts
  are joinable by attempt identity. The Op record is the reference realisation for direct work and a candidate for Mission attempts;
  convergence on it is a structural alternative (section 2h, choice B), not a premise.
- *Cost.* Two representations may coexist, so a reader needs the join. The existing three unjoinable attempt-like records (`CC-06`)
  fail this rule and need the identity, whichever alternative is chosen.

**J-3. Where operation intent lives; whether a direct operation's opening record suffices; which comes first.**
- *Positions.* Line 3: an intent in the Coordination destination before the first effect, or self-identifying effects; the
  arrangement says which; a direct operation's opening record *is* the intent. Line 2: always obligation, then effect, then fact.
  Line 4: for a contribution and its record, effect first and self-identifying, record second, because an orphan contribution
  misleads nobody and a record of something absent does. Line 1: the open record is enough "if kept where others can read it";
  evidence `P-2` shows records left untracked.
- *Resolution.* Two classes of operation, one rule each. (a) **An attempt handing in its own contribution.** The attempt's opening,
  known in the Coordination role, is the intent. The contribution is self-identifying (it names work and attempt). The fact follows
  the effect. No separate intent is written. This satisfies line 2 (something stated before the effect), line 4 (effect before its
  fact) and line 3 (no second record for light work). (b) **An operation that moves a place other than the attempt's own
  Contribution destination, or touches others' work** (incorporation, reconciliation, retirement, any multi-place move). An explicit
  intent is kept before the first effect, with *expected-before* and *will-leave* per place. For an effect that cannot be undone,
  both forms. The opening record of a direct operation suffices as intent **only where a successor will look**: in the one place the
  arrangement declares as the place of work, or in the Coordination role. An opening record that is untracked or local to a sitting
  does not satisfy the condition, and the arrangement statement says so.
- *Cost.* Two classes to tell apart. For class (a) the Coordination role must know of the attempt before the effect; where the
  performer cannot reach it, the self-identifying contribution is the only trace and the duty to discover falls on whoever next
  takes up the work.

**J-4. Who establishes the ending of a silent attempt.**
- *Positions.* Line 1: the fact that an attempt is no longer running may be established by anyone, naming its author; what becomes
  of the work is coordination's. Line 3: anyone may *observe*; only an entitled party *ends* another's attempt, by takeover. Line 2:
  coordination withdraws with a reason. Evidence: a sweep closes stale records, attributed to the sweep (`CC-06`, `P-2`).
- *Resolution.* Three acts, three authors. **Observation** ("appears not to be running", with grounds): anyone, attributed; it is
  grounds for attention and changes nothing. **Ending another's attempt**: an authorised decision of coordinating work, by whoever
  allocated the work, failing that the Undertaking's accountable party; recorded as *ended as interrupted, established by <who>, not
  by its performer*. **What becomes of the Work Package**: coordination's decision. A sweep run by an operator is that operator's
  explicit ending. A sweep that closes by age alone is an inference from silence and may only observe. The attempt has one ending; a
  later report from its performer is kept as evidence about that attempt and is not a second ending.
- *Why.* Under an exclusive constraint the ending is what releases the work and what makes later effects of the old attempt
  refusable, so it must be attributable to someone entitled. Where the constraint is not exclusive, no ending is needed to begin a
  parallel attempt, and observation serves.
- *Cost.* Exclusively held work with no identifiable allocator or accountable party stays held. That is visible as "not
  established", not resolved by whoever is able to write.

**J-5. Who holds an obligation when a coordinator is replaced or an Undertaking ends.**
- *Positions.* Line 3: coordination holds intents as obligations; at the end of an Undertaking they pass to the accountable party.
  Line 2 asks the question and has outstanding incorporation "owed by the arrangement".
- *Resolution.* The obligation is **stated** in the Coordination role (keeper: operational record) and **held** by a role, *whoever
  coordinates the Undertaking now*, not by a person or a session. Replacing a coordinator is the takeover contract one level up: an
  attributed decision of the accountable party; the successor's inventory is read from the Coordination role (open intents, pending
  referrals with what waits, needs and their holds, who has taken on what). When no one coordinates, and when an arrangement or the
  Undertaking ends, what is open is held by the accountable party, which an Undertaking has **[D: CD 2.2]**. Ending discharges
  nothing: an arrangement ends *with these obligations outstanding*, and its outcome (X-06) names them **[D: outstanding obligations
  stay visible, work-packages-and-execution]**.
- *Cost.* The accountable party becomes debtor of last resort for things it did not start. Where no accountable party can be
  identified, an obligation is visibly ownerless; the design does not hide that and cannot cure it.

**J-6. Custody, the operational record and the Coordination destination.**
- *Positions.* The reference's custody row "holds the places that play the Target, Contribution and Coordination roles". Line 2:
  narrow custody to Target and Contribution and give the Coordination destination to the operational record. Line 3: "who keeps the
  place is custody, what the entry means is coordination's". The Architect: custody is seated in work context; custody of
  contributions and results and the recording of operational facts are distinct logical responsibilities, which need not be separate
  domains, services or stores **[D: CD 2.3]**.
- *Resolution.* Three things about the Coordination destination, each with one owner. (i) *The meaning of an entry*: its author's
  (coordination, a performer, a decision holder). (ii) *Keeping operational facts*: accepting an entry, preserving it, checking it
  against witnesses, answering what was recorded. This is the **operational record**. (iii) *The place*: resolving which destination
  plays the role, keeping that destination reachable, and refusing to retire it while pending operations read it. This stays with
  **work context**, because a place that plays the Coordination role is still a place with a lifetime and dependants (line 4, A2).
  Custody proper is narrowed to **contributions and results**, in the Target and Contribution roles. So line 2 is right about the
  facts and line 3 is right about the place. Nothing leaves work context that the decision put there, and the record keeps a
  responsibility of its own, as the decision says.
- *Cost.* The Coordination destination has two responsibilities attending it. One thing may realise both, as Git does today **[D:
  logical-architecture, note on custody]**; the arrangement then says that the record's witness is not independent of its place.
  Referred for confirmation as **[R-1]**, because it rewrites a row that restates a decision.

**J-7. Incorporation: a decision or an act, and whose.**
- *Positions.* Line 2: the decision is coordination's, the act is the Target custodian's operation. Line 3: the incorporating party
  is a performer of an operation; custody witnesses and applies conditional effects and "does not decide"; reconciling is
  performing. Line 1: in one place, performing is incorporating.
- *Resolution.* Three parts. **The decision to incorporate**: coordinating work, resting on whatever acceptance the context requires
  and on authority over the Target, which is a matter of what governs that place and not of being able to write to it **[D: I-07]**.
  **The incorporation operation**: performed work, with attempt semantics, by an *incorporating party* (a coordinator, a performer
  or a tool acting for one). It owes the intent, the reconciliation it carries out, the replacement report, the per-contribution
  record and an honest outcome. **The effect on the Target**: custody of the Target applies it only if the place is as the operation
  expected, or refuses; and it answers what the Target now holds. Line 2's "custodian performs" is true of the effect only. If the
  custodian performed the operation it would own reconciliation, which is a judgement about content. In a direct operation in one
  place, the performer is the incorporating party and the decision is contained in the request, as far as the governance of the
  place allows.
- *Cost.* Three names for what is often one command. They are needed at the first failure: refusing is custody's, reconciling is the
  performer's, what follows is coordination's. This gives UCap-26 a home, which the worklist leaves to solution design.

**J-8. The boundary of "supported operation" for silent overwrite; what may be undone.**
- *Positions.* Lines 3 and 4: a supported operation includes any reconciliation it asked for. Line 1: direct edits outside the
  supported operation are not covered. Line 3: undo restores only the operation's own writes, and an effect others may rely on is
  undone only by decision. Line 4: all-or-nothing restoration is the Git arrangement's own guarantee, not the domain's.
- *Resolution.* The boundary is drawn by **how the change reaches the destination**: anything that enters through the operation is
  inside, including a resolution made by hand in a working copy because the operation's refusal named that remedy. A change made
  directly on storage that no operation asked for or carried stays outside, and only the reader-side check is owed for it. The
  domain promises an honest outcome per destination and no reversal of a foreign change. Restoration is promised only by an
  arrangement that can keep it, and the Git arrangement's existing promise stands on the path it is qualified on **[D: existing
  supported guarantees are not silently weakened, guarantees page]**. Withdrawing an effect others may already rely on is a reported
  judgement.
- *Cost.* The end state of probe `P-5` becomes a shortfall against the intended guarantee, for maintainers to assess. An existing
  promise ("full rollback") is qualified on one condition (a published target). Both need the Architect: **[R-3]**.

**J-9. Exclusivity: a constraint from context, or a declaration of the arrangement.**
- *Positions.* Line 2: how many may hold a Work Package is a constraint from context (none, exclusive, a required set); the recipe
  supplies it. Lines 3 and 4: exclusivity is declared by the arrangement.
- *Resolution.* Two statements that were being called one. **The constraint** is an expectation: it comes from governance, a recipe
  or the coordinator's decision, with a force, and it is part of the answer on what applies. **The provision** is the arrangement's:
  whether its Coordination role can refuse a second taker, and whether its destinations can tell one attempt's effects from
  another's. Exclusivity can be relied on only where the constraint says exclusive *and* the arrangement says it can refuse.
  Otherwise the arrangement says "exclusive by agreement; overlap detected at incorporation", or "not detected". For work that
  cannot be repeated, exclusivity that the arrangement can enforce is a precondition of starting.
- *Cost.* An arrangement that cannot refuse a second taker cannot host unrepeatable work without a human arrangement around it. That
  is a limit the arrangement states, not a defect of the model. **[R-2]**

**J-10. Acceptance across reconciliation.** Line 2 asks whether acceptance survives a reconciled result (its R3). Line 3 covers the
other side: accepted content of *another* Work Package replaced in a reconciliation. Both follow from one rule: **an acceptance
names an identity.** (i) A reconciled contribution has a new identity; the acceptance of the old one does not carry over unless
governance for the context lets the incorporating party judge the difference, in which case it reports the difference. When
governance is silent, the difference is put to the disposition holder, in proportion. (ii) Independent accepted content that the
reconciliation replaced produces a replacement report to that content's disposition holder. *Cost:* a second look after conflicts;
it is the look whose absence let an unreviewed value reach the Target (`P-5`).

**J-11. One dependency, two records.** Line 2 keeps an availability dependency "at two ends": authoritative on the dependent's side,
with a hold at the custodian. Two stores declared authoritative for one fact is the design the solution-architecture review wanted
excluded. *Resolution:* they are two facts. The **need** (what the dependent's work requires, from whom, under which conditions) is
authored and held by the dependent's coordination. The **hold** (the provider's undertaking to keep a named thing available) is
authored by the custodian when it answers *held*. The guarantee attaches to the hold. A need with no hold is a need, not yet an
established dependency (lines 2 and 4 agree on the moment). A hold with no reachable dependent is discharged by whoever the
conditions name, or by whoever may decide for the dependent Undertaking; never by silence. An ordering dependency has no hold and no
provider: it is coordination information only. *Cost:* establishing takes an answer from the custodian, which a shared folder's
owner may never give; then nothing is protected, and that is said.

**J-12. A second close, or a late report.** Line 1 refuses a second close of a record. Line 3 keeps a returning performer's report
as evidence. *Resolution:* both. An attempt has one ending. A later report is accepted as evidence attached to the attempt and
changes no standing **[D: INV-09]**. A technical contract may refuse it as a "close" and accept it as a "report".

**J-13. What applies: when asked, and what is kept.** Line 1 asks once at invocation and keeps a reference. Line 2 asks when the
work is stated and again when an attempt starts. Line 4 adds that the answer carries its moment. *Resolution:* the answer is
obtained for the work when it is stated, and for each attempt when it starts; the attempt and any acceptance keep the **reference**
(which names the revision of the governing content), not the text. Delivery is complete for this performer on this attempt, or says
what was left out. No conflict remains; the join is that the same reference travels with the attempt and with the disposition.

**J-14. Awareness, presentation and distribution.** Line 2 proposes merging presentation with awareness. Lines 1 and 3 found
presentation marginal and found that "telling" did almost no work. *Resolution in section 2a:* the record's two keeping duties are
separated from telling, and telling is joined with presentation. Across three scenarios, four notifications were needed and each had
a named addressee; general distribution was needed by none.

## 2. The assembled model

Taken as given throughout **[D]**: an Undertaking is independent of its coordination arrangement; Missions and Governed Operations
are legitimate, non-exhaustive arrangements; Work Package, Execution attempt and Contribution with disposition are kept apart under
every arrangement, without identical records or machinery; the three placement roles are logical; co-located and separated
arrangements are both supported and neither gives universal atomicity (`ADR-0005`, Decisions 1, 3, 4). A component owns its
technical contract and a domain responsibility owns the meaning (`ADR-0006`; `CD` 3). The ten responsibilities are candidates that
must earn their existence (`CD` 2.6). Everything below that is not so marked is **[C]**.

### 2a. Logical responsibilities

**What each candidate did in the three scenarios.**

| Candidate responsibility | 1. Direct Governed Operation | 2. Coordinated Mission | 3. Interruption and recovery | Verdict |
|---|---|---|---|---|
| Establishing intent | Nothing separable: the requester's sentence | Established the Undertaking; judged fulfilment weeks later | One read: fulfilment as the last moment of looking | **Earned, as the accountable party's own work.** Its "Objectives above Undertakings" half was exercised by nothing. |
| Coordinating work | Gave the work a handle and an actor; holds the pointers when the work grows | Stated and divided work, taking-on, referral, what may continue, decision to incorporate, ending the arrangement | Takeover, holder of open intents, the relation from Work Package to disposition holder, the open divergence | **Earned in all three.** |
| Establishing what applies | A three-valued answer with a reference | Four contexts combined into one referable answer; the recipe and its force | Only as the source of expected evidence | **Earned.** Recipes and binding governance behaved as one responsibility with a rule per kind. |
| Establishing who may decide | On demand, including "not established" | Four answers: who accepts, who holds the reserved decision, who may retire, who may relax | Three queries, each with a real "not established" branch | **Earned as an honest answer.** Nothing needed it in software. |
| Performing work | The attempt and its report | Six attempts, assessment among them | Declares intent, self-identifying effects, asks its own standing, recovers by witness | **Earned, and widened:** an operation on destinations is performed work. |
| Adapting guidance to the performer | One small duty, inseparable from delivering the request | One act per agent attempt; nothing for the human writer | Nothing | **Thin.** Earned as a duty of delivery, not shown to need a boundary. |
| Providing working environments | Nothing: work in place | An isolated place for one performer, none for another | Nothing; its disappearance is the fault | **Earned once.** Optional by nature. |
| Custody of contributions and results | Made the contribution referable; said what the place holds | Holds, refusal to retire, substitution, the effect on the Target | The witness: what is held, conditional effects, presence, late and partial work kept | **Earned heavily, and narrowed** (J-6, J-7). |
| Operational record and awareness | Keeping and answering; telling did nothing | Kept both progressions, obligations and decisions; two notifications | Kept takeover, intent, discharge; one notification (the replacement report) | **Keeping and answering earned in all three. Telling earned only to named addressees.** |
| Presentation and interaction | Nothing of its own | The form in which a referral reaches its holder; the readout | Puts three choices to a person | **Did not earn a row of its own.** |

**The resulting set.** Ten rows again, cut differently: one merge, one split, three narrowed, one widened. It is not a decomposition
into components **[D: CD 2.6]**.

| Responsibility | Purpose | What it decides | Authoritative for | Does not own |
|---|---|---|---|---|
| **Answering for an Undertaking** (was *Establishing intent*) | Establishes the pursuit, its Objective and scope; answers for it; judges fulfilment. Last holder of what is outstanding when no one coordinates (J-5). | To establish, amend or end; fulfilment; who coordinates, including replacing a coordinator. | Objective, scope, accountable party, fulfilment judgement. | How work is coordinated or performed. Objectives above Undertakings stay with strategic coordination and are **unvalidated** by this design. |
| **Coordinating work** | Carries the Undertaking through under any arrangement. | What work there is; who is asked; what may continue; takeover; what follows each ending; to incorporate; when the arrangement ends. | Work Package statement, identity and standing; taking-on; arrangement state; needs; referrals; who holds each outstanding obligation. | Content of governance; performing; what a destination holds; who has authority; the keeping of the record. |
| **Establishing what applies** | One combined, referable answer for this work, here, now; offers recipes with the force governance gave them. | Nothing about the work. How items combine, within the Charter problem space **[D: CD 2.5]**. | The answer and its reference; the standing of each item against the others. Force belongs to whoever adopted the item. | Who holds authority; enforcement; compliance; the native form a performer takes. |
| **Establishing who may decide** | For a decision, says: a holder with scope, no one, or not established. | Nothing. | The answer, and how the holder's authority was established. May be a person's answer or a document. | The decision. Technical permission and labels establish none of it **[D: I-07]**. |
| **Performing work** | Carries out attempts and operations on destinations, and reports attributably. | How to do the work; whether a finding is worth reporting; whether a decision is its own to make. | Its own report, as evidence; the intent it declared; what it reconciled. | The standing of work; dispositions; what follows. |
| **Delivering guidance to the performer** (was *Adapting guidance*) | Puts the answer on what applies into the form this performer takes, complete for this attempt, naming what it could not express or left out. | Nothing. | Nothing. Everything it produces is derived. | Deciding what applies. The performer-neutral answer must exist without it. |
| **Providing places to work** (was *Providing working environments*) | A place to perform, isolated where wanted and not otherwise. | Nothing about the work. | That an environment exists and for whom. | Anything that must outlive the environment. |
| **Custody of contributions and results** | Holds what work produced, in the Target and Contribution roles; applies conditional effects; answers what is held and whether named content is present; keeps holds; carries out retirement. Resolves which destination plays which role, and guards every destination, the Coordination one included, against retirement while something established depends on it. | To refuse an effect, a hold or a retirement, with the reason. | What each destination holds now; contribution identity; holds; that a retirement happened and where content went. | Acceptance, incorporation and retirement decisions; reconciliation; the meaning of coordination entries. |
| **Operational record** (split from *record and awareness*) | Keeps operational facts in the Coordination role: accepts an attributable entry, preserves it, checks it against the witnesses it holds, answers what was recorded and what is open. | Whether an entry is admissible (attributable, extends the record). Nothing about work. | That a fact was recorded, by whom and when; the integrity of the record. | The meaning of any fact, which stays with its author **[D: authority over recorded meanings]**. Progression. Dispatch. |
| **Awareness and presentation** (the telling duty joined with *Presentation and interaction*) | Tells a named addressee what they need to know; shows standing in the reader's terms, with source and age; puts choices to people in a form they can judge. | Nothing. | Nothing. Everything is derived and says so. | Any state. General distribution of events is not part of it; no scenario needed it. |

**What moved.** *Merged:* presentation with the telling duty. *Split:* keeping operational facts from telling; and the old custody
clause "reconciles and recovers" into witnessing (custody), performing the recovery (performing work) and deciding what follows
(coordinating work, or the disposition holder). *Narrowed:* custody, to contributions and results plus the guarding of places;
adapting, to a duty of delivery; establishing intent, to what was exercised. *Widened:* performing work, to operations on
destinations. *Gone:* nothing. *Not added:* no "invocation" responsibility (binding request, context, actor and identity is one
contract touching four responsibilities, line 1) and no "incorporation" responsibility (J-7).

**Carried together, and not fused.** One realisation may carry several rows. The table says which combinations the scenarios showed
to be reasonable, and which distinctions a realisation must keep even when one thing carries both sides, with the reason.

| May reasonably be carried together | Shown by |
|---|---|
| Answering for an Undertaking, coordinating and accepting, by one actor | Scenario 1; no mandatory separation of duties **[D: CD 2.2]** |
| Custody and the operational record in one store | Git, co-located. The arrangement then says the record's witness is not independent of its place |
| Coordinating work and the operational record | A status store with move validation: the legitimacy check is a mechanism the coordinating actor uses |
| Establishing what applies and delivering guidance | Direct invocation, where the answer travels with the request |
| Providing places to work and custody | Scenario 3 could not tell them apart |

| Must not be fused | Why | A design this excludes |
|---|---|---|
| A performer's report with a disposition | A report is evidence **[D: INV-09, I-02]** | Closing an attempt record marks the work accepted |
| Being able to write a destination with authority over it | **[D: I-07]**; authority differs per destination | Permission to write a coordination fact used as permission to change the Target |
| A derived view with the fact it shows | **[D: INV-03]**; one authority per fact (section 2c) | Two stores each declared authoritative for one fact, with no witness for divergence |
| An environment's lifetime with a contribution's | **[D: D-06, I-04]** | Removing a working place removes the only copy, or the only handle on a hold |
| A recipe's state names with shared standing | Meaning of standing is shared; lifecycles are a recipe's **[D: ADR-0005 Decision 2, work progression]** | A lane list as the definition of where work stands |
| A grouping ("lane") with work identity, a hold or an environment | Grouping is an arrangement **[D: work-packages-and-execution]**; line 2 found one name standing for four things | A hold or a dependency addressed to a lane |
| The performer-neutral answer on what applies with its native form | The split is confirmed in its earlier form; the reference is kept by the neutral answer | Guidance that exists only as one harness's prompt |
| The operation that incorporates with bookkeeping, teardown and retention | Each has its own authority and its own failure (J-7; **[D: I-04]**) | One command that cannot incorporate without retiring |

**Separability, as tests [C].** Composability (D-12) is a quality with no test in the reference. Five checks this design can state:
an attempt can be recorded without a Mission; a contribution can be incorporated without decomposition or Mission bookkeeping; a
place can be retired without an incorporation; a coordination fact can be written without writing the Target; what applies can be
asked without invoking work. A realisation in which one of these cannot be had alone fails D-12 on that point. They are proposed as
reasoning aids, not as a gate.

### 2b. Capability model: changes to UCap-01 to UCap-27

Rows not listed are unchanged. All changes are **[C]**.

| Row | Change | From |
|---|---|---|
| UCap-02 | Elaboration is done by reference: later structure points at earlier work with the relations *serves*, *concerns*, *includes*. Taking existing work into a Mission is one attributable adoption statement; stricter expectations apply from then on, never backwards. | J-1; line 1 |
| UCap-05 | Adds the taking-on constraint (from context) and the acts of giving back and withdrawing. Who has the work is not who performed. | Line 2; J-9 |
| UCap-06 | An attempt has its own identity and a stated minimum (J-2). "Perform work" includes operations on destinations: assessment, incorporation, reconciliation, recovery. | J-2; J-7; line 3 |
| UCap-07 | Meaning fixed by the identity rule: two identities, possibly one value, role named by relation. | J-1 |
| UCap-08 | A recipe declares, for each of its states or moves, which shared fact it establishes. Three resting answers on disposition are distinct: *no disposition stated*, *not accepted*, *acceptance authority not established*. | Lines 1, 2 |
| UCap-10 | Narrowed. What is needed is telling a **named addressee** (a decision given, a loss of availability, a retirement, a replacement, a request for attention). General distribution is not evidenced as a need by any scenario. | J-14 |
| UCap-12 | An answer names its source and age, and includes what is open (intents, referrals, holds). | Lines 2, 3 |
| UCap-14 | Split in meaning, one row: an *ordering* dependency is coordination information with nothing kept; an *availability* dependency is a need plus a hold, established when the custodian has it where it looks before retiring. | J-11 |
| UCap-16 | Assessment is performed work (UCap-06). Acceptance is a decision that names the content identity it accepts and the basis of the acceptor's authority; the assessor is offered the whole change of the attempt. | J-10; lines 2, 3 |
| UCap-17 | Fulfilment is judged by the accountable party unless the context names another; all it needs is somewhere to be stated. | Line 2 |
| UCap-19 | Becomes the **presence question**: asked of custody for named accepted content against a named result, answered *present as accepted*, *changed since*, *absent* or *not established*, with basis and moment; owed at five moments of reliance (section 2d, contract 12). | Line 3 |
| UCap-22, 23 | A hold is how a dependency is protected. Every removal path consults holds and open intents. A custodian that cannot consult does not delete; it may retire reversibly and report. | Lines 2, 4 |
| UCap-24 | Confined to *work*: interrupting, refusing and resuming an attempt. Its "operation" half moves to UCap-25. | Reference's own distinction between work and operation |
| UCap-25 | Adds the condition that makes it possible without the performer (intent before effect, or self-identifying effects), recovery by witness, and the replacement report. | J-3; lines 3, 4 |
| UCap-26 | Gets a home: decision (coordinating work), operation (performing work), conditional effect (custody of the Target). Recorded per contribution. | J-7 |
| **UCap-28 (added)** | *Establish the standing of an attempt and replace a performer or a coordinator explicitly.* A returning performer can learn whether its attempt is current; a replacement is attributed and reasoned; the earlier attempt's later effects are distinguishable. Concern: operational coordination; who may replace: organisational domain. Must preserve: I-07, I-08. | J-4; J-5 |

Not exercised by any scenario, so neither confirmed nor changed: UCap-18 (reflection and codifying recipes), UCap-20 (Objectives
above Undertakings), and the publication and preservation decisions under UCap-16.

### 2c. Information ownership

The table the reference lacks. One authority per fact. "Author" is whose statement the fact is; "kept by" is always the operational
record unless the cell says otherwise; "role" is the destination role the fact lives in. Co-located means one place plays all three
roles. A row is a fact to be able to state, not a record that must exist **[D: modelling restraint]**; in a Governed Operation most
rows are one line of one record or are absent.

| Operational fact | Authority (author) | Who may establish or change it | Derived representations | Lifetime | Role: co-located / separated |
|---|---|---|---|---|---|
| Undertaking: Objective, scope, accountable party | Accountable party (*answering for an Undertaking*) | Whoever is entitled to establish; changed by that party or an authorised transfer | A Mission directory's metadata; any readout | Independent of the arrangement **[D]**; implicit in a direct request until something must name it | The one place / Coordination |
| Arrangement state: approach, recipe revision and its force here, decomposition revision, steps left out, placement binding | Coordinating work | The coordinator, within the delegation given | A board, a "next step" cursor, a plan document | As long as the arrangement; several in sequence under one Undertaking | The one place / Coordination. Never local to one working copy |
| Work Package: statement and identity | Coordinating work; the requester for content in direct work | Whoever coordinates; a changed intent is a decision, not an edit | Task files, prompts, copies in a recipe's own records | Statement until complete or abandoned; outlives attempts **[D]** | The opening record or a statement in the one place / Coordination |
| Work Package standing: who has taken it on and how; the constraint in force; complete; abandoned | Coordinating work; the performer for taking on, declining, giving back | The coordinator; taking on is refused if the constraint would break | Lane or state names, the board | With the Work Package | The one place / Coordination |
| Attempt: identity, work served, who in fact performed, start, reference to what applied | The performer, as evidence | Opened once; never amended | "Who implemented" readouts; staleness indicators | One occurrence; permanent as history | The one place / Coordination |
| Attempt ending: how it ended, who established the ending | The performer; or coordinating work when someone else ends it (J-4) | Established once; a later report is evidence, not a second ending | Status readouts | Permanent | As the attempt |
| Outcome report: findings, deviations, reliance on earlier partial work | The performer | The performer only | Summaries | Permanent as evidence | As the attempt |
| Contribution: identity, and that it is held | Custody of the destination that holds it | Handed in by a performer through a conditional effect; removed only by authorised retirement | Every reference to it in a record, which says whether it resolved when written | Its own; independent of attempt and environment **[D: D-06]** | The one place / Contribution, later Target |
| Assessment | The assessor, as performer of an assessment attempt | The assessor | Review summaries | Permanent as evidence | Beside the attempt / Coordination |
| Disposition: accepted, not accepted, not selected; naming the content identity and the basis of authority | The disposition holder, as *who may decide* establishes | The holder only; never edited, only followed by a later decision | A lane called "approved"; a Work Package shown as "done" | Permanent as history; says nothing about the present **[D: I-06]** | Beside the attempt / Coordination |
| Incorporation, per contribution: incorporated at a Target identity; or accepted and not present | *What the Target holds*: custody of the Target. *That it was recorded as incorporated*: the incorporating party, on that witness | The incorporating party or a recovery actor, only on the witness of the Target | "Done"; a per-landing summary | The record is history; presence is re-asked when relied on | The Target is its own witness / fact in Coordination, witness in Target |
| Operation intent, which is an outstanding obligation until discharged | Author: the performer of the operation. **Holder:** whoever coordinates now; last, the accountable party (J-5) | Discharged per effect by the performer, by a named recovery actor on witness, or by a decision. Never expires, never deleted | A lock; a "landing in progress" indicator | From before the first effect until discharged | The declared place of work, if the arrangement has one / Coordination |
| Need: what dependent work requires, from whom, under which conditions | Coordinating work of the dependent Undertaking | Stated and withdrawn by the dependent | "Waits for" in a readout | Until discharged, transferred, substituted or resolved **[D: CD 2.4]** | The one place / Coordination of the dependent |
| Hold: the provider's undertaking to keep a named thing available | Custody of the destination holding the thing | Established when the custodian answers *held*; released by the dependent or under the stated conditions; moves with custody | An enumeration of dependants, where the arrangement can give one | As the need | Beside what it protects: Contribution or Target |
| Referral: question, alternatives, who was asked and why, what waits on it | Whoever refers, usually coordinating work | The referrer; withdrawn or superseded by it | A blocked-step indicator | Open until decided, withdrawn or superseded | The one place / Coordination |
| Decision, with its provenance and scope | The holder. *Who the holder is*: the organisational domain | The holder only | Any relayed copy | Permanent; applicability may lapse **[D: I-06]** | The one place / Coordination |
| Answer on what applies: items with source, force and standing; its reference | Establishing what applies. Force: whoever adopted the item | Changes only as governance in force changes; an exception is a decision by, or under, whoever made the item binding | Native-form guidance; local copies; the reference kept with an attempt | Valid until governance changes; stays referable | Governing content lives in its own source. Only the reference is in the one place / Coordination |
| Takeover: an attempt ended by another, the work given to another | Coordinating work, on the authority of the allocator or the accountable party | Whoever is entitled; never inferred | "Reassigned" in a readout | Permanent | The one place / Coordination |
| Replacement report and the open divergence | Author: the reconciler. Holder: coordinating work. Decided by the disposition holder of the replaced content | The reconciler states it; only that holder closes it | A kept working line with a reason code | Until decided, then history | Coordination; kept against the Target where no Work Package can be established |
| Fulfilment judgement | The accountable party, unless the context names another | That party; may be revised | Any "Mission accepted" marker | Stated once or revised | The one place / Coordination |
| Retirement report: what was retired, where its content went, how to get it back | Custody that carried it out | That custodian | Clean-up output | Outlives the resource; kept outside what was retired | Not in the retired place |
| Presence answers and "where things stand" | Nobody: they are **derived**. Custody answers presence; awareness shows standing | Recomputed on asking | They are the derived representations | The moment they name | Nowhere authoritative |

Two rules read off the table. **First,** where a fact is represented twice, exactly one representation is its authority and the
arrangement names the witness against which divergence is found. **Second,** nothing in the table moves current operational
authority: an existing ledger or log that holds one of these facts today remains the operational authority until an authorised
transition **[D: CD 3]**.

### 2d. Semantic collaboration contracts

The sixteen contracts the three scenarios used. Each elaborates one of the catalogue's ten interactions and cites its `X-nn` rows.
"New row" marks an exchange the catalogue lacks, to be added under the interaction named; it is not a second numbering. Kinds are
the catalogue's: command (request to perform work, request for a decision, authorised decision), query, fact, notification. Parties
are roles and responsibilities. All **[C]**. No contract requires an asynchronous event; only a referral and its decision are
asynchronous by nature. "Varies" is what a component's technical contract decides freely **[D: ADR-0006]**.

A directly invoked Governed Operation is contracts 1, 3, 4 and 5 **made in one act** by one request (line 1's "invoke governed
work"), with contract 2 answered in the same delivery.

**1. Establish an Undertaking.** Interaction 1; X-02, X-14. An entitled actor to whoever coordinates. Command: authorised decision.
*Purpose:* a referable pursuit with an accountable party.
- *Pre to post.* Someone entitled decides. Then identity, Objective, scope and accountable party can be established by a reader; in
  a direct request they are implicit in the opening record until something must name them. The placement binding is stated when it
  is not "everything in this one place".
- *Refusal, failure.* Without authority it is a suggestion. Placement that cannot be resolved is reported; no second authoritative
  set of records is started elsewhere **[D: placement]**.
- *Guarantee:* none of the four. *Varies:* form of identity; whether anything is written for a direct request.

**2. Ask what applies.** Interaction 2; X-29, X-16, X-19. Anyone to *establishing what applies*, delivered through *delivering
guidance*. Query. *Purpose:* one combined answer for this work, here, now.
- *Pre to post.* The contexts are identifiable. The answer is *these apply* (each item with source, force and standing), *nothing
  applies* or *not established* (with the reason and whom to refer to), with a reference naming the revision of the governing
  content. Complete for this performer on this attempt, or it says what was left out.
- *Refusal, failure.* "Not established" is an answer. "Could not ask" is never "nothing applies". A collision of binding items is
  surfaced, never settled by the asker **[D: guarantees]**.
- *Guarantee:* applicable expectations. *Varies:* depth, form, caching, how the reference is computed.

**3. State work and relate it to earlier work.** Interaction 4; new row "work related to earlier work". Whoever coordinates to the
operational record. Fact. *Purpose:* work exists before or without allocation, and later structure points at earlier work without
rewriting it.
- *Pre to post.* A scope, or an earlier record that can be pointed at. Then each Work Package has a statement and an identity, and a
  new act names the earlier identity and its relation: *serves*, *concerns* or *includes*.
- *Refusal, failure.* "The earlier record cannot be found" is reported apart from "there was none".
- *Guarantee:* history integrity, as expected evidence. *Varies:* files, rows or a kept conversation; the direction in which the
  pointer is stored.

**4. Take on work.** Interaction 4; X-08, X-51. Whoever coordinates and a performer. Command (request to perform work, resting on an
authorised decision); fact (taken on, declined, given back). *Purpose:* work comes to rest on someone under the constraint that
applies.
- *Pre to post.* The work is stated and the constraint known (none, exclusive, a required set). Then who has it, and how (allocated,
  taken up from an offer, jointly), is known.
- *Refusal, failure.* Declined with a reason; refused if the constraint would break; both leave the Work Package as it was. Silence
  withdraws nothing.
- *Guarantee:* none; the invariant that allocation is not execution. *Varies:* whether a person or a guard checks the constraint.
  Whether a second taker can be refused is declared by the arrangement.

**5. Attempt and report.** Interactions 4 and 10; X-09, X-59, X-20, X-21, X-22, X-41. A performer to whoever coordinates, to custody
and to the operational record. Facts. *Purpose:* an attributable account of one occurrence, and its result handed into custody.
- *Pre to post.* The work is taken on or requested directly; the answer on what applies is referenced. Then the attempt has an
  identity, a start and later one ending (finished as reported, unsuccessful, interrupted) with who established it; the contribution
  is in custody and names its work and attempt, or is stated absent.
- *Refusal, failure.* A refusal means no attempt began, with reason and next step (X-60). Unsuccessful and interrupted are reports,
  not errors. A reference that did not resolve is recorded as unresolved, not refused.
- *Guarantee:* history integrity; the common condition (the opening is the intent, J-3). *Varies:* one call or several; granularity
  of progress.

**6. Attempt standing and takeover.** Interactions 5 and 10; X-52, X-34 and X-08 made specific, X-59, X-28; new rows "attempt
standing" (query) and "takeover" (authorised decision). A returning performer to whoever coordinates; an entitled party to whoever
coordinates and both performers. The same contract replaces a coordinator, the accountable party being the entitled party.
*Purpose:* replace without inference.
- *Pre to post.* Entitlement is established (the allocator; failing that the accountable party) and a reason stated. Then the old
  attempt is ended as interrupted *by another*, a new one begins, and the old attempt's later effects are distinguishable. A
  returning performer learns: current; ended, how and by whom; or not established.
- *Refusal, failure.* Not entitled. Not established: a referral (X-10) and no takeover of exclusive or unrepeatable work, though
  anyone may preserve what is found. Standing unreachable: the performer makes no standing-changing or irreversible effect.
- *Guarantee:* protection against silent overwrite. *Varies:* a command, a line in a schedule, a token.

**7. Refer a decision.** Interaction 5; X-52, X-10, X-15, X-27. Whoever reaches the limit of its authority to the holder, by way of
*who may decide*. Query; request for a decision; authorised decision; notification to those affected. *Purpose:* a reserved decision
reaches someone entitled, and nobody waits with it.
- *Pre to post.* The holder is established, or "not established" is surfaced to the accountable party. Then a pending referral
  states what waits on it; later a decision with provenance and scope releases what waited.
- *Refusal, failure.* Pending is never approval. No answer leaves authority where it was.
- *Guarantee:* history integrity, where the referral is expected evidence. *Varies:* channel; whether anything blocks mechanically.
  A conversation is a valid realisation.

**8. Assess and state a disposition.** Interaction 6; X-53. An assessor (performing) and a disposition holder (deciding), possibly
one actor. Fact (assessment); authorised decision, or a fact where it follows from stated conditions whose adopter is named.
*Purpose:* settle what becomes of a contribution, with nothing presumed.
- *Pre to post.* The contribution is identifiable in a stated state; the assessor is offered the whole change of the attempt, with
  what lies outside the Work Package marked. Then: accepted, not accepted or not selected, naming the content identity, by whom, on
  which basis of authority (a named holder; or a mechanical rule and who adopted it), identity marked asserted or established.
- *Refusal, failure.* Authority not established: nothing is stated, and that is surfaced. *No disposition stated*, *not accepted*
  and *acceptance authority not established* are never reported as one another. Closing an attempt, using a result or having asked
  for the work is not acceptance.
- *Guarantee:* applicable expectations (a binding item was findable). *Varies:* one act or two; how identity is evidenced.

**9. Keep a dependency.** Interaction 9; X-56, X-23, X-60. The dependent's coordination and the custodian of what is needed. Fact,
and the custodian's answer. *Purpose:* an established need is protected.
- *Pre to post.* The four elements are stated **[D: CD 2.4]**. The custodian answers *held*: from then the dependency is
  established. Later it is changed, substituted (the dependent judges adequacy), transferred (the hold moves with custody) or
  discharged.
- *Refusal, failure.* *Cannot hold* is a refusal. Loss is told when it happens, saying temporary or permanent. An ordering
  dependency does not use this contract.
- *Guarantee:* continued availability. *Varies:* how a hold is realised; whether dependants can be enumerated.

**10. Perform an operation on destinations.** Interaction 10; X-61, X-60, with X-21 and X-54 made specific; new row "operation
begun" (fact). The performer of the operation to custody of each destination (command: a conditional effect) and to the operational
record (facts). *Purpose:* effects that cannot be one act stay intelligible, and independent work is not silently harmed.
- *Pre to post.* For class (b) of J-3 an intent is consultable before the first effect: which operation, for which work, by whom, on
  what basis, and per place *expected-before* and *will-leave*. Each effect is applied only if the place holds what was expected,
  and carries its work, attempt and operation. Discharge states per effect *accomplished*, *undone* or *abandoned with this
  residue*, and who established it.
- *Refusal, failure.* *Not as expected*, with what was found. *Destination missing*, distinct from empty. If the intent cannot be
  kept the operation does not start, unless the arrangement declared self-identifying effects. Undo restores only the operation's
  own writes, and only where the place is still as the operation left it.
- *Guarantee:* silent overwrite; the common condition. *Varies:* compare-and-swap, a version check, a declared window, a person
  checking the sheet; the form of the intent.

**11. Incorporate.** Interactions 6 and 10; X-54, X-61, X-60; uses contract 10. Whoever coordinates (decides), an incorporating
party (performs), custody of the Target (applies). Authorised decision; conditional effect; fact per contribution. *Purpose:* a
contribution reaches where it belongs.
- *Pre to post.* Whatever acceptance the context requires names the identity being incorporated; authority over the Target is
  established. Then, per contribution: *incorporated at this Target identity*, recorded on the witness of the Target; or *accepted,
  not present*, with the reason.
- *Refusal, failure.* Refused on concurrent change or a changed identity. A reconciliation the refusal asks for is inside the
  operation (contract 13), and its result is a new identity (J-10).
- *Guarantee:* silent overwrite. *Varies:* strategy; per package or per arrangement; rollback or forward recovery.

**12. What is held, and is it still present.** Interaction 8; X-24, X-23; new rows "what is held for this work" and "presence"
(queries). Anyone to custody. *Purpose:* tell accomplished from outstanding without the performer, and make "then and now"
answerable.
- *Pre to post.* For a work, per destination: effects present with their identities, open intents naming it, and residue that cannot
  be attributed. For named accepted content against a named result: *present as accepted*, *changed since acceptance* (by which
  operation, and whether a replacement report exists), *absent* or *not established*. Every answer has a basis and a moment.
- *When owed.* At five acts, by whoever performs them: taking up a Work Package; starting an operation on a destination another
  intent names; recording a Work Package complete or a contribution incorporated; assessing fulfilment or establishing a dependency
  on a result; retiring a place an open intent names. No background process **[D: placement]**.
- *Refusal, failure.* Failure to find is not absence. "Changed since" is not a loss.
- *Guarantee:* history integrity, the reader-side check. *Varies:* scan, index, digest, ancestry, a side-by-side reading.

**13. Report a replacement; decide the divergence.** Interactions 10 and 6; X-15 for the decision; new row "replacement report"
(fact, told as a notification). The reconciler to the disposition holder of the replaced content, by way of whoever coordinates.
*Purpose:* accepted work is not left recorded for something no longer there.
- *Pre to post.* A reconciliation or incorporation changes content that another contribution's acceptance names. Then the holder
  knows what was replaced, where, by what, in which operation and on whose decision, and decides: restore, superseded or reopen.
  Until then the Work Package is not recorded complete.
- *Refusal, failure.* Holder not established: the report stays with whoever coordinates. Work Package not established: it is kept
  against the Target for the next reader. Content not attributable to an accepted contribution: the duty is not available, and the
  arrangement says so.
- *Guarantee:* silent overwrite. *Varies:* how overlap is computed; delivery.

**14. Retire.** Interaction 9; X-57, X-58, X-60. Whoever may authorise to custody. Authorised decision; fact. *Purpose:* a place
leaves use without loss.
- *Pre to post.* Authorised; holds and open intents consulted at the act. Then retired and reported, with where the content went and
  how to get it back, kept outside what was retired.
- *Refusal, failure.* Refused while a hold stands or work would be lost. Holds cannot be consulted: no deletion; reversible
  retirement with a report is allowed.
- *Guarantee:* continued availability. *Varies:* what the proof before destruction consists of.

**15. Where things stand.** Interaction 7; X-04, X-26, X-55, X-28. Anyone to the operational record and to awareness. Query;
notification for attention. *Purpose:* a current answer in shared terms, and an account.
- *Pre to post.* The record is reachable. Then the standing of arrangement and packages and what is open, in the shared words,
  marked derived, with source and age.
- *Refusal, failure.* Unreachable is reported differently from empty. A request for attention decides nothing.
- *Guarantee:* history integrity. *Varies:* projection, snapshot, live fold.

**16. Outcome and fulfilment.** Interaction 6; X-06, X-07. Whoever coordinates to the accountable party (fact); the accountable
party to all (authorised decision). *Purpose:* the ending of an arrangement and the fulfilment of the Objective are stated
separately.
- *Pre to post.* The arrangement ended. Then its outcome names what was produced, what is outstanding and who now holds it; later, a
  judgement against the Objective.
- *Refusal, failure.* Ended unfulfilled is legitimate. No judgement yet is not fulfilment **[D: I-01]**.
- *Guarantee:* none of the four. *Varies:* timing; whether mechanical conditions feed the judgement.

### 2e. The arrangement statement

"The arrangement says so" recurs across the guarantees **[D: D-16, guarantees page]** and has no content in the reference. Line 3
proposed eight declarations and line 4 six. They overlap in five and each has something the other lacks (line 3: taking-on and the
form of intent; line 4: where needs and expectations are stated). The reconciled list has **eight** items. It is a short statement
written once per arrangement that a product supports. It is not a schema, not a record per piece of work and not a form per promise
**[C]**. Whether each supported arrangement owes one is referred as **[R-9]**.

Worked for the existing Git arrangement with co-located records: Core's `lanes` topology on its command-line paths, as probed (one
clone, no remote), with the directly invoked operation beside it. Every cell is evidence with the probes' limits. Faults use line
4's vocabulary: F-a the performer stops part-way; F-b an operation is interrupted between destinations; F-c a second actor acts at
the same time; F-d a change is made directly on storage; F-e a destination cannot be reached; F-f a store is lost.

| The arrangement says | Git, co-located records (evidence) |
|---|---|
| **1. Places, roles, and what one act covers** | Target, working lines and Mission records are branches and tracked files of one repository; a direct operation's record is written in the checkout it ran in. One commit covers a record line and its snapshot and, with care, a contribution and its record (`CC-18`). **Not one act:** a landing, which moves several references (`CC-19`). |
| **2. What each destination can detect, and the window** | Prior effect, by ancestry or an absorption proof (one fail-open path open at the pin). A concurrent writer on a reference, by compare-and-swap. A textual conflict. An unexplained reference move. A torn record line. **Not:** a truncated record once the snapshot is rebuilt (`F2`); a non-conflicting stray change; a replacement carried by a reviewed conflict resolution (`F7`); whether a claimant is alive (`F5`); another clone's unpublished references. Window stated: removal of a detached worktree, one Git call. |
| **3. Expected evidence, witnesses, and who checks them** | Expected for a coordinated Work Package: its transitions and an approval carrying the reviewed commit. For a direct operation: one opened-and-closed record. Witnesses: the approval stamp against the working line, **checked** at landing (`EG-01`); the version history of the record, **exists, unchecked** (`P-4`); the snapshot is **not** a witness (`EG-05`); a direct record's commit and artefact links are **not checked** (`P-2`). |
| **4. Taking on: the constraint and whether a second taker is refused; how a holder is replaced** | Constraint: exclusive, supplied by the one recipe. Provision: a second claim by name is refused, within one clone (`P-1`). Replacement: an explicit forced act with a note; recovery acts as a named system actor and never advances the work (`CC-06`). **Not provided:** an attempt identity; "is my attempt current"; refusal of a displaced actor's later acts (`P-1`). A stale direct record is closed by an operator's sweep, attributed to the sweep. |
| **5. Where needs and expectations are stated, and when they are consulted** | Dependencies: per Work Package and per working line, inside one Mission; consulted at claim and at landing, **not** at cancellation or removal, with one exception (`F8`, `CC-16`). Across Missions: nowhere; the protection is not available. Expectations: resolved live per action; the moment is nameable by pack pin and digest (`G-01`) and by a hash on a direct record, and is **not** recorded with Mission work (`F10`); force is not carried per item (`G-06` to `G-09`). |
| **6. Where an operation's intent lives, and in which form** | A contribution and its record: one commit, so no intent is needed. A direct operation: the open record, in the checkout; **untracked** where the primary branch does not already track such records (`P-2`), so discoverable only in that checkout. A landing: a pre-mutation record at the place of work (form (a), sufficient after a kill, `P-6`); found by another actor only through a lock that names no holder. Self-identifying contributions: by convention in commit subject and branch name, not a contract. |
| **7. Faults in scope, and what happens** | F-a: the claim stands until an explicit takeover; saved and unsaved work survives in the reused worktree. F-b: a landing aborts by restoring every reference it moved and none it did not (`EG-02`); resume does not converge and goes back before going forward (`F4`). F-c: a second claim is refused; reference writes are conditional. F-d: unseen by the board; caught at landing if it breaks attribution. F-e: a remote that does not answer refuses the landing unless opted out (`EG-10`; not exercised by a probe). F-f: nothing promised. |
| **8. What is not protected** | Completeness of the record inside the tool. Needs across Missions. Presence of accepted work after landing (`F7`): "done" does not mean present. Restoration of a target others have fetched. The same guarantees through the second landing executor, which has no rollback (`CC-19`). Discovery of an interrupted direct operation from anywhere but its checkout. |

For a separated arrangement the same eight lines differ mainly in 1 (nothing spans two destinations), 3 (the contribution
destination becomes a witness that must be reached, and the record needs a witness of its own, since it no longer inherits the
product's history), 4 (all writers of coordination facts must see one line, or exclusivity is "by agreement") and 6 (class (b)
intent in the Coordination role, self-identifying contributions, both for effects that cannot be undone). A separated arrangement
that declares neither form of item 6 cannot meet the Decided direction on partial success **[D: CD 4]** and is not supportable
**[C]**. Nothing in the evidence exercises a separated arrangement; those lines are design, not observation.

### 2f. The four guarantees: final Candidate wording

The intent of each is **[D: HT 3.2]**; the direction to specify them for representative arrangements is **[D: CD 4]**. The wording,
the conditions and each breach test are **[C]**. The Git column of each is section 2e. One condition serves all four and is stated
first.

**Common condition: half-done work is discoverable without its performer.** Partial success and outstanding obligations remain
intelligible and discoverable without depending exclusively on the actor that performed the work **[D: CD 4]**. *Condition [C]:*
where effects cannot be kept in one act, an open attempt or an operation intent is kept where a successor looks before the first
effect, or each effect names the work and attempt it belongs to; the arrangement says which (item 6). *Who looks:* whoever next
takes up the work or relies on its record, at the five moments of contract 12. *Recovery by another* records only what the
destinations witness, as a named recovery actor, and reports neither completion nor acceptance on the performer's behalf. *Breach
test:* an operation is half done across destinations and nothing but the departed performer could have shown it; or a recovery
recorded the performer's completion, or an acceptance, that nobody stated.

**History integrity.**
- *Wording.* Where an arrangement keeps a record of work, an expected entry that is missing, altered or contradicted can be detected
  against a witness independent of the record: by the keeper wherever it already holds that witness, and by whoever relies on the
  record for a claim about the present, at the moment of relying. Two recorded facts that conflict are a conflict to surface, not an
  order to compute.
- *Needs.* The arrangement names the expected evidence, the witnesses and who checks each (item 3). Light work may expect one
  opened-and-closed record, or nothing.
- *Responsible.* Whoever sets expectations, for what is expected. The performer or coordinator, for getting it to the record. The
  operational record, for preserving what it accepted and comparing with witnesses it holds. The reader, for the check at the time
  of relying, which is the minimum.
- *Limits.* Completeness only up to expected evidence. The absence of a record establishes nothing. Nothing is promised if the
  record and every witness are lost together.
- *Breach test.* A record that is not an extension of what its keeper last accepted is accepted and relied on as whole (`P-4`, the
  truncated tail); or a reader is given an empty history when the destination could not be reached; or a second record is started
  elsewhere and taken as authoritative.

**Continued availability.**
- *Wording.* A retirement or deletion that would extinguish an established dependency does not go ahead as it stands: it is refused
  with its reason, or the dependency is first transferred, substituted, discharged or otherwise resolved. Notice afterwards is owed
  as well and never fulfils the guarantee. One strength; no page says "without notice" as the failure condition.
- *Needs.* The dependency is established: its four elements are stated **[D: CD 2.4]** and the custodian holds them where it looks
  when it acts (J-11). The check holds at the act, or the arrangement states the window.
- *Responsible.* The custodian of what is depended on, at the moment it would retire or delete. The dependent, for stating and
  withdrawing the need. Whoever cancels or abandons work, for consulting the needs the arrangement already knows, at that moment.
- *Limits.* A need never established is not protected. A custodian that cannot consult where holds are stated treats the answer as
  not established: it does not delete; it may retire reversibly and report. Keeping everything for ever is not asked. A destination
  playing the Coordination role is itself depended on by every pending operation that reads it.
- *Breach test.* After a supported retirement, deletion or cancellation, something a hold names is unreachable and no resolution was
  recorded; or something was deleted while holds could not be consulted. Late detection with nothing lost (`P-3`) is a shortfall in
  when the check is made, not a breach by loss.

**Applicable expectations.**
- *Wording.* A participant can establish which expectations apply to a piece of work in its context and how strongly. The answer is
  one of *these apply*, *nothing applies* or *not established*; each item carries its source and force; the answer carries its
  moment, a reference naming the revision of the governing content; and what applied to past work stays knowable in proportion,
  because that reference is kept with the attempt and with any acceptance.
- *Needs.* Identifiable contexts; source and force per item; stated semantics for combining, which are developed through scenarios
  within the Charter problem space **[D: CD 2.5]** and are not complete.
- *Responsible.* Authors for content; adopters for force; *establishing what applies* for the answer; *delivering guidance* for
  completeness to this performer; the actor for acting on it.
- *Limits.* Holds as far as combination semantics are stated. A collision of binding items is "not established" and is referred. An
  answer from a copy names the copy's revision and does not claim currency. It is never a finding of compliance.
- *Breach test.* An actor was bound by an expectation it could not have found; or two askers about the same work at the same
  reference receive different answers; or an obligation was delivered indistinguishable from guidance and then enforced; or an
  unreachable source was reported as "nothing applies"; or an actor proceeded on an expectation it chose for itself among
  conflicting ones.

**Protection against silent overwrite.**
- *Wording.* Within supported operations, **including any reconciliation an operation asked for whose result re-enters through it**,
  a write is conditional on what the operation saw, or the arrangement states the window; and work produced independently (by
  another attempt, Work Package or Undertaking) is not duplicated, overwritten or reversed without a report to whoever holds its
  disposition. No record of acceptance or incorporation is left standing for content the operation knows it replaced.
- *Needs.* A destination that can detect prior effect or concurrent change (item 2). For the reporting duty, content at the
  destination attributable to an accepted contribution; where it is not, the duty is not available and the arrangement says so.
- *Responsible.* Whoever performs the operation. Custody applies the condition and bears witness. The holder of the replaced work's
  disposition decides.
- *Limits.* Stated per arrangement. Changes made directly on storage that no operation asked for or carried are outside. A
  replacement that someone entitled chose and that is reported is not silent. Effects of an attempt ended by takeover are refused
  where the destination can tell and otherwise arrive as evidence and a conflict. Restoration is promised only by an arrangement
  that says so.
- *Breach test.* After a supported operation, including a resolution it asked for, content named by an acceptance is absent from the
  Target, its Work Package reads complete, and no report reached the holder of that package's disposition (the end state of `P-5`);
  or a retry produced a second, different record of one act; or an effect of an attempt ended by takeover advanced the standing of
  the work.

### 2g. Sequence diagrams

Meanings and who decides. No transport, process boundary or component is shown. Participant names are the responsibilities of
section 2a, with the actor role beside them where one actor plays several.

**Diagram 1. A directly invoked Governed Operation that grows into review.** One place plays all three roles; custody and the
operational record are two responsibilities carried by that one place.

```mermaid
sequenceDiagram
    autonumber
    actor R as Requester - answers for and coordinates
    participant APP as Establishing what applies
    actor P as Performer - performing work
    participant CUS as Custody - the one place
    participant REC as Operational record - same place
    participant AUT as Who may decide
    actor V as Assessor and disposition holder
    R->>APP: query: what applies to this work, here, now
    APP-->>R: these apply with source and force, or nothing applies, or not established - with a reference
    R->>REC: fact: attempt A1 opened - states work W, performer, reference to what applied
    R->>P: command: perform W - request and answer delivered together, complete for this performer
    P->>CUS: conditional effect: keep contribution C1 naming W and A1
    CUS-->>P: kept - in this place also incorporated - or refused with reason
    P->>REC: fact: A1 ended, finished as reported by the performer, C1 referenced, findings
    P-->>R: report: done, left alone, noticed
    Note over R,REC: Resting state - finished as reported, no disposition stated
    rect rgb(238,238,238)
    Note over R,V: Growth - the result needs someone else's judgement
    R->>AUT: query: who may accept C1
    AUT-->>R: a holder with scope, or no one, or not established
    R->>V: command: assess C1 - a new attempt A2 that concerns A1
    V->>CUS: query: C1 as produced - the whole change of A1
    V->>REC: fact: assessment of C1, by whom, how related to the performer
    V->>REC: authorised decision: C1 not accepted, with reason and basis of authority
    R->>P: command: further attempt A3 that serves W - not a new Work Package
    P->>CUS: conditional effect: keep C2 naming W and A3
    P->>REC: fact: A3 ended, finished as reported, C2 referenced
    V->>REC: authorised decision: C2 accepted, naming C2 and basis of authority
    end
    Note over REC: A1 is never rewritten - A2 and A3 point at it
```

**Diagram 2. Incorporation in a coordinated Mission, separated placement.** Coordination facts, contributions and the Target are in
three destinations. WP-1's contribution was accepted earlier; WP-2 has a hold on it.

```mermaid
sequenceDiagram
    autonumber
    actor K as Coordinator - coordinating work
    actor V as Disposition holder of WP-2
    actor I as Incorporating party - performing work
    participant REC as Operational record - Coordination destination
    participant CC as Custody - Contribution destination
    participant CT as Custody - Target destination
    actor H1 as Disposition holder of WP-1
    V->>CC: query: contribution c2 - the whole change of the attempt
    V->>REC: authorised decision: c2 accepted, naming c2 and basis of authority
    K->>I: authorised decision: incorporate c2 into the Target
    I->>REC: fact: operation begun - incorporate c2 - expected-before and will-leave per place
    I->>CT: conditional effect: incorporate c2 if the Target is as expected
    alt Target as expected
        CT-->>I: incorporated at Target identity t
    else Target moved or c2 overlaps accepted content of WP-1
        CT-->>I: refused - what was found, and the remedy
        I->>I: reconciliation asked for by the operation - result c2r
        I->>REC: fact: replacement report - WP-1 accepted content replaced by c2r
        REC-)H1: notification: replacement report
        I->>REC: fact: c2r is a new identity - acceptance of c2 does not name it
        V->>REC: authorised decision: c2r accepted, or not accepted
        I->>CT: conditional effect: incorporate c2r - only if accepted
        CT-->>I: incorporated at Target identity t
    end
    I->>CT: query: presence of WP-2 content and of WP-1 accepted content in t
    CT-->>I: WP-2 present - WP-1 present as accepted, or changed since acceptance by this operation
    I->>REC: fact per contribution: WP-2 incorporated at t - WP-1 unchanged, or accepted and not present
    I->>REC: fact: operation discharged - accomplished per effect
    H1->>K: authorised decision if replaced: restore, superseded, or reopen WP-1
    K->>CC: authorised decision: retire the working place of WP-1
    CC-->>K: refused - a hold stands for WP-2
    K->>CT: fact: WP-2 needs the format definition at t - substitute for the hold
    CT-->>K: held
    K->>CC: fact: hold released - substituted
    CC-->>K: fact: retired - content preserved in the Target, and how to recover
```

**Diagram 3. Recovery by a successor from a half-done operation on two destinations.** The incorporating party is killed after the
Target moved and before anything was recorded. Nobody is told.

```mermaid
sequenceDiagram
    autonumber
    actor P2 as Performer 2 - attempt A2
    actor S as Successor - attempt A3, named recovery actor
    actor K as Coordinator - coordinating work
    participant AUT as Who may decide
    participant REC as Operational record - Coordination destination
    participant CT as Custody - Target destination
    participant CC as Custody - Contribution destination
    P2->>REC: fact: operation begun by A2 - incorporate WP-2 - expected-before, will-leave
    P2->>CT: conditional effect: incorporate
    CT-->>P2: done - Target at the will-leave state
    Note over P2: killed before recording - no report
    Note over K,REC: silence establishes nothing - the open intent is the report
    K->>REC: query: what is open for WP-2 - a moment of looking
    REC-->>K: one intent, begun by A2, not discharged
    K->>AUT: query: who may end A2 and give WP-2 to another
    AUT-->>K: the allocator, or the accountable party, or not established
    K->>REC: authorised decision: takeover - A2 ended as interrupted by K, A3 begins
    S->>CT: query: what is held for WP-2 - is the Target at the will-leave state
    CT-->>S: yes, with basis and moment
    S->>CC: query: what is held for WP-2
    CC-->>S: contribution of A2 present, one residue not attributable
    alt every effect witnessed
        S->>CT: query: presence, per contribution the operation named
        CT-->>S: present as accepted
        S->>REC: fact per contribution: present, as witnessed by recovery actor S
        S->>REC: fact: intent discharged - completed by recovery - nothing said of A2's report or of acceptance
    else an effect absent or ambiguous
        S->>REC: fact: not established for that effect - intent stays open
        K->>K: decides: resume, compensate, abandon, or refer
    end
    P2->>K: query: is A2 current
    K-->>P2: ended by takeover, by K, on this date
    P2->>CC: late contribution naming A2
    CC-->>REC: fact: kept, attributed to A2, after the takeover - its disposition is a decision
```

### 2h. Realisation and alternatives

**One table over the existing ecosystem.** Verdicts are this design's reading of the four lines against the research ids. They are
**[C]** recommendations on evidence, with no preferred outcome presumed; they authorise nothing, and the current mechanisms keep
their operational authority. *Retain* means: keep as it is, in the Git arrangement, on the path it is qualified on.

| Existing capability | Verdict | Reason in one line |
|---|---|---|
| `CC-01` Undertaking identity (Mission directory, ULID) | Retain the identity; **adapt** | Sound identifier; identified through the arrangement; carries no Objective or accountable party |
| `CC-02a` Direct operation record (Op) and trail | **Retain** as the reference attempt record; adapt its reading | Immutable, one close, a ULID, `closed_by`, a governance reference: most of the attempt minimum already |
| `CC-02a` Op close: links unchecked; `done`, `abandoned` | **Adapt** | Say whether each reference resolved; read `done` as finished as reported and a sweep's close as an ending by the operator |
| `CC-02b` Common work semantics across Mission and Op | **Compose** | Relations *serves*, *concerns*, *includes* between two adequate mechanisms; one adoption statement; no converter |
| `CC-03` Decomposition (`finalize-tasks`) | **Extract** | Separate stating work and dependencies from choosing grouping, isolation and write scopes |
| `CC-04` Legality of a move; audited override | **Retain**; adapt one point | Pure validation and the override contract are adequate; which guards cannot be waived should follow what governance made binding |
| `CC-05`, `CC-14`, `E-08` Locked append, fold, log over snapshot | **Retain**; adapt | Discipline is the asset; the keeper should check the witness it already holds (truncation, `F2`); two write shells are placement-bound |
| `CC-06` Claims, attempts, recovery actor | **Introduce** an attempt identity; **adapt** takeover; retain the recovery rule | No attempt entity; takeover is a forced self-transition; "recovery never advances the work" is the model for recovery by witness |
| `CC-06` Stale detection | **Retain** as attention only | It may observe and never decide |
| `CC-07`, `CC-13b`, `CC-20` Approval, independence, acceptance | **Retain** the stamp; **adapt** | Approval naming the reviewed commit is "acceptance names its content"; add the basis of authority; compare against who performed |
| `CC-20` Review range filtered to owned paths | **Adapt** | Offer the whole change, mark what is out of scope, tell the other package's holder (`F7`) |
| `CC-09` Next-step coordination | **Adapt**; retire the clone-local cursor as authority | Arrangement position belongs with package progression in the Coordination role |
| `CC-11`, `G-10`, `G-11` Recipe definition, step contracts, gates | **Adapt** | One bundle; per state the shared fact it establishes; per guard its force; a gate that ships fail-open has no stated force |
| `CC-12`, `G-05` Decision referral; authority over approval | **Retain** the record and "pending is not approval"; **adapt**; compose | One log; name the holder and how established; add what waits; the unused authority vocabulary exists |
| `CC-13a` Protected-destination decision | **Retain** | It is "entitlement to change a place is not being able to write" realised |
| `CC-15`, `E-09` Distribution to other consumers | No verdict; **do not introduce** on this evidence | No scenario needed general distribution; four notifications had named addressees |
| `CC-16` Readiness predicate | **Retain** | Adequate for ordering |
| `CC-16`, `CC-21` Work-tip references; eight proof obligations | **Adapt**; **compose** | The reference is a hold: address it to a contribution identity, not a lane; every removal path and cancellation consults holds |
| `CC-17` Workspace and destination resolution | **Adapt** | One read door that says its source and age; the placement seam for a single writer |
| `CC-18` Exact-path commit; rollback authority; compare-and-swap | **Retain** unchanged | Conditional effect and "undo only your own writes" realised |
| `CC-19` Landing (`consolidate`) | **Extract** into four operations; retain its protections | Check the bound; incorporate; state the fact per contribution; retire under its own authority |
| `CC-19` Pre-mutation record and lock | **Adapt** | It is the intent; make its existence visible from the coordination record; the lock names its holder and operation |
| `CC-19` Resume after a kill | **Adapt** | Establish first whether the Target holds the recorded state; then record (`F4`) |
| `CC-19` Second landing executor (orchestrator API) | **Retire or compose**; for its maintainers | One guarantee cannot be declared with two executors, one without rollback |
| `CC-22` Diagnosis and repair (sweep of stale records) | **Retain** as an operator's explicit act | Closing by an operator is an ending by someone entitled; closing by age alone would not be |
| `CC-25` Refusal with a named remedy | **Retain**; adapt one point | A remedy that leads through a reconciliation says a replacement report will follow |
| `G-01` Pack pin and digests | **Retain** | The existing witness for the moment of an answer on what applies |
| `G-03`, `G-04` Layered composition, required floor, fail-closed override | **Retain** | A valid realisation of "binding holds over preference" where contexts are layered; not a universal rule |
| `G-06` to `G-09` Resolution, delivery, change, reconstruction | **Adapt** | The answer carries a reference and force per item; delivery per attempt; three answers kept apart; the reference travels with the work |
| `G-18` Charter service contract discipline (revision and fingerprint) | **Compose**, as intended authority only | Nearest material for a resolvable reference; its standing as the contract is open and no operational authority moves |
| `E-01`, `E-10` Shared reducer; replay for status | **Retain** as a realisation | A deterministic fold shared by one consumer; its lane vocabulary is one recipe's, a derived copy of meaning |
| `E-06` Idempotency by event identity | **Retain** | It is "a retried write is recognised" |
| `E-04`, `E-05`, `E-07` Envelope, total order, causation | The component's technical contract; **no architectural verdict** | Conflicting facts are surfaced, not ordered away; correlation is absent from what Core writes |
| `E-11` Canonical writer service | Candidate for a separated coordination record; **not required** | One writer against the Coordination role is needed there; a service is one way |
| `E-12` Durability classes | No verdict | Not exercised |
| `CC-10`, `CC-23`, `CC-24`, `CC-26`, `G-02`, `G-12` to `G-17`, `G-19`, `G-20`, `E-02`, `E-03` | Not assessed | No scenario exercised them. `CC-23` and the upgrade ledger keep their operational authority **[D: CD 3]** |

Counted: nothing is **replaced**. Four small things are **introduced**: an attempt identity; a disposition statement attributable
to someone other than the performer, for direct work; a replacement report; one fact for a fulfilment judgement. Two more only for
a separated arrangement: self-identifying contributions as a stated convention, and a witness for a record kept away from the
product.

**The three structural choices that matter.** Each alternative is credible. None is preferred here beyond the reasons given, and
none is a cutover.

*Choice A. Where coordination records live.* The default is a separate product decision **[D: placement]**.

| Alternative | What it gives | What it costs | What it asks of the model |
|---|---|---|---|
| A1. Co-located on the lines that carry the product (today) | One act for a contribution and its record; the product's history witnesses the record for free | Bookkeeping in what the assessor reads (D-19); writing a status fact is writing the Target; the record forks with every working copy, so exclusivity needs one line singled out | Nothing new. Statement item 6 says a landing still needs its own intent |
| A2. A line or reference namespace of its own, same repository | Review clarity; one line for all writers; the store's history still witnesses | Nothing across the two is one act: partial success is ordinary; unpublished references do not travel between clones | Class (b) intent or self-identifying contributions; a typed "destination missing" |
| A3. A separate repository or service | Independent lifetimes; several Undertakings and non-Git products | Must replace the integrity witness; reachability becomes a fault (F-e); retiring it is a retirement under continued availability | All of A2, plus a declared witness and "unreachable is not empty". Not evidenced by any probe |

*Choice B. One attempt record, or several.*

| Alternative | What it gives | What it costs |
|---|---|---|
| B1. One attempt identity carried on the facts that exist (lines 2, 3) | Smallest change; no new store; fixes "who performed" | Two representations remain; every reader applies the join; direct and Mission attempts still look different |
| B2. The Op-shaped record as the attempt record everywhere (line 1) | One reader, one listing of what is unfinished, progressive formalisation by construction | A Mission's claim and lane annotations must be re-expressed around it; a convergence project with migration questions for existing logs |
| B3. Leave three unjoinable shapes | No work | Fails UCap-07 and UCap-08; recovery cannot tell A1's effects from A2's. Not credible under this design |

B1 is what this design assumes and B2 remains reachable from it: the identity B1 introduces is what B2 would need.

*Choice C. Intent before effect, or self-identifying effects.*

| Alternative | What it gives | What it costs |
|---|---|---|
| C1. Intent before effect, in the Coordination role | A successor finds everything in one place; supports undo (expected-before, will-leave) | The Coordination role must be reachable before any effect; an intent can outlive its truth and needs discharge |
| C2. Self-identifying effects | Works when the Coordination role is unreachable; an orphan misleads nobody | The successor must ask every destination; nothing says what was *about* to happen; needs a convention on every contribution |
| C3. Both, by class (this design, J-3) | Light work writes nothing extra; multi-place operations are recoverable; irreversible effects have two witnesses | Two rules, and a judgement about which class an operation is in |

## 3. Decisions for the Architect

The four lines raised eighteen referrals. Merged, they are nine. Three are needed **before** this design can be written into the
reference, because each re-reads a Decided statement, qualifies an existing supported guarantee, or is marked "decision required" on
the worklist with several contracts resting on it. Six can be recorded as **Candidate with the alternative stated**, and decided
when a first consumer makes them bite. Where each line's referral went is in the last column of the closing table.

### Needed before the design is written into the reference

**R-1. How custody, the operational record and the Coordination destination are allocated.**
- *Decision required.* Whether the allocation of J-6 is the intended reading of `CD` 2.3: custody proper holds contributions and
  results in the Target and Contribution roles; the operational record keeps the facts that live in the Coordination role; work
  context still resolves and guards every place, the Coordination one included.
- *Why now.* It rewrites the custody row, which restates a decision, and sections 2a and 2c depend on it. Line 2's wording ("move
  the Coordination destination from custody to the operational record") can be read as taking something out of work context.
- *Options.* (a) As proposed: split by fact, place and meaning. (b) Custody keeps all three places and their content, the record
  being only a duty of awareness (the reference today): nothing changes, and "who keeps a coordination fact" stays with a
  responsibility that does not decide what is admissible. (c) The operational record takes the Coordination destination entirely,
  place included: simplest to say, and a destination then exists whose retirement no custodian guards.
- *Recommendation.* (a).
- *What changes.* Under (b) the operational record row of 2a disappears into custody and into awareness, and the 2c column "kept by"
  reads "custody" throughout. Under (c) the continued-availability guarantee needs a second provider for one kind of place.

**R-2. Silence, takeover and exclusivity: the rules of meaning.** (Worklist: *refusal, lapse and concurrent attempts*.)
- *Decision required.* Adopt as meaning, not mechanism: (i) silence, age and allocation establish nothing; (ii) the constraint on
  how many may hold work comes from context, and the arrangement declares whether it can refuse a second taker; (iii) ending
  another's attempt, and replacing a coordinator, is an explicit, attributed decision by whoever allocated, failing that the
  accountable party; observation is anyone's and decides nothing; (iv) effects of an attempt ended by takeover are refused where the
  destination can tell, and otherwise arrive as evidence or a conflict, never as progress; (v) for work that cannot be repeated,
  exclusivity the arrangement can enforce is a precondition.
- *Why now.* Contracts 4, 5, 6 and 10 and item 4 of every arrangement statement depend on it. The first separated realisation cannot
  state what it provides without it.
- *Options.* (a) Adopt the five rules. (b) "One attempt at a time, always": what the tool does; it excludes joint and parallel work,
  which are legitimate **[D]**. (c) Leave to each arrangement or recipe: direct and coordinated work then mean different things by
  the same words. (d) Adopt (i) to (iv) and let any participant end another's attempt for work that can be undone, with a report:
  more convenient, and it manufactures authority from capability.
- *Recommendation.* (a).
- *What changes.* Under (b), UCap-05's "no universal cardinality" and the parallel-attempt branch of contract 6 go, and UCap-28
  reduces to a lock. Under (c), contract 6 leaves the shared model and becomes each recipe's. Under (d), the "not established"
  branch of contract 6 changes for repeatable work.

**R-3. The boundary of protection against silent overwrite, and what an operation may undo.**
- *Decision required.* (i) A supported operation includes any reconciliation it asked for whose result re-enters through it; changes
  made directly on storage that no operation asked for stay outside. (ii) The domain promises an honest outcome per destination and
  no reversal of a foreign change; all-or-nothing restoration is a guarantee of the arrangement that can keep it. (iii) Withdrawing
  an effect others may already rely on is a decision of whoever may decide incorporation into that Target, not the operation's own
  business.
- *Why now.* (i) decides whether the guarantee covers its own motivating case (`F7`, `P-5`). (ii) and (iii) qualify an existing
  supported promise ("full rollback") on one condition, which needs explicit consideration **[D: not silently weakened]**.
- *Options.* For (i): include, or exclude all changes made by hand. Excluding keeps the tool conformant and leaves the guarantee
  with little to protect in practice. For (ii): arrangement guarantee, or domain guarantee; the latter cannot be kept across
  separated destinations or outside version control. For (iii): by decision once published; always restore (today's behaviour,
  extended); never undo a Target effect, only complete forward.
- *Recommendation.* Include; arrangement guarantee, with the Git arrangement's existing promise standing on its qualified path; by
  decision once published.
- *What changes.* If hand changes are excluded, contract 13 and the third breach test of the guarantee go, and the presence question
  (contract 12) becomes the only protection. If restoration is a domain guarantee, alternatives A2 and A3 of section 2h are no
  longer supportable.

### Can be recorded as Candidate, with the alternative stated

**R-4. The floor of the lightest arrangement, and the identity rule.** (Worklist: *whether any durable information is required of
all work*; *the least information the lightest arrangement keeps*.)
- *Decision.* Whether the architecture states a floor for a record of directly invoked work, and which.
- *Options.* (a) No record is required of work by the architecture. Where a tool-mediated arrangement keeps one, it keeps the
  attempt minimum of J-2, identifies work by the identity rule of J-1 (one value may serve two roles), claims no disposition, and is
  kept where a successor looks, to the extent the arrangement promises. (b) Distinct work and attempt identifiers minted in every
  record: unambiguous; one more value everywhere and a default for existing records. (c) One record required of all governed work: a
  mandatory record, which the direction excludes, and it cannot be kept for work done in conversation. (d) No floor: maximum
  freedom, and "elaborate later" becomes untestable.
- *Recommendation.* (a), with (b) open to any technical contract.
- *What changes.* Under (b) the relation names stay and the reading rule goes. Under (d) UCap-02 and UCap-07 lose the only condition
  that makes them checkable.

**R-5. Disposition without presumption.** (Worklist residue of *who accepts a result*; *what an assurance claim establishes*.)
- *Decision.* (i) A disposition exists only when someone states one, naming the content identity and the basis of authority; having
  asked for the work, having used the result, or closing a record are not acceptance. (ii) An acceptance does not carry over to a
  reconciled result unless governance for the context says the incorporating party may judge the difference. (iii) Work adopted into
  coordination that binds more is taken as it stands by one attributable statement; the stricter expectations apply from then on.
- *Options.* For (i): no presumption; or the requester accepts unless governance says otherwise; or the accountable party accepts by
  default. The last two are the convenient assumptions `CD` 2.2 warns against, though the accountable party is the natural referral
  route. For (ii): never; the incorporating party may judge and report; governance per context with "never" when silent. For (iii):
  forward only; refuse adoption until the recipe has been replayed (a restart); adoption confers the recipe's standing (an assurance
  claim with nothing behind it).
- *Recommendation.* No presumption; governance per context with "never" when silent; forward only.
- *What changes.* Under "requester accepts", the resting answer *no disposition stated* disappears from contract 8 and every direct
  operation reads as accepted. Under "may judge and report", J-10 (i) reverses and `P-5` conforms.
- *Consequence to accept.* Most light work rests permanently at "no disposition stated", and every readout must show that as
  ordinary.

**R-6. What falls to the accountable party by default.** (Worklist residue of *who answers for an Undertaking*.)
- *Decision.* Where the context names nobody else, the accountable party: judges fulfilment; is the floor for ending another's
  attempt and for replacing a coordinator; holds what is outstanding when no one coordinates and when an arrangement or the
  Undertaking ends; and is where "acceptance authority not established" is referred.
- *Options.* (a) As stated. (b) Each default left to the context, with "not established" otherwise: nothing is presumed, and
  half-done operations can become ownerless at the moment an arrangement ends. (c) Obligations pass to whoever established them:
  faithful to authorship, and useless when that actor is the one who is gone.
- *Recommendation.* (a), stated as defaults a context may override, not as duties added to a role.
- *What changes.* Under (b), J-5 has no last holder and contract 16 cannot say who holds what is outstanding.

**R-7. Combining expectations: the rules this design used.** (Worklist: *how expectations from several contexts combine*;
consequential policy is the Architect's, `CD` 2.5.)
- *Decision.* Whether to record, as Candidate and claimed for no more than the scenarios, line 2's six rules (out-of-context items
  are not in the answer; a binding item holds over a preference; a deliberately selected preference holds over a general default;
  compatible binding items both apply; incompatible binding items are "not established" and referred; a binding item is relaxed only
  by, or under, whoever made it binding), and two policy points: the terms an accountable party sets for an Undertaking bind within
  it and cannot relax what a wider authority made binding; and where nothing was selected, only what the offering itself scopes to
  this kind of work applies.
- *Options.* For the terms: bind; only select; bind only where a wider context empowers. For "nothing selected": what the offering
  scopes (intended meaning); the whole catalogue (today's behaviour, which stays in force operationally until an authorised change);
  "not established" until someone selects.
- *Recommendation.* Record the six as Candidate; terms bind; what the offering scopes.
- *What changes.* Under "only select", the retention requirement in scenario 2 is a preference and step 11's citation of the
  holder's decision is advice. Rule 5 was exercised by no scenario.

**R-8. Dependencies: what counts as established, and a custodian that cannot ask.**
- *Decision.* (i) The four elements apply to availability dependencies; an ordering dependency is coordination information with no
  provider and nothing kept. (ii) A dependency is established when the custodian has it where it looks at the time it acts; the need
  and the hold are two facts. (iii) A custodian that cannot consult where holds are stated does not delete; it may retire reversibly
  and report.
- *Options.* For (i): as proposed, or all four elements for every dependency, which makes a declaration ceremony of every "after".
  For (iii): no irreversible deletion, which can leave things kept until someone decides; or proceed and report, which permits a
  loss the dependent could not prevent.
- *Recommendation.* As proposed on all three.
- *What changes.* Under "proceed and report", the second breach test of continued availability goes.

**R-9. Existing guarantees as purposes, the keeper's check, and what an arrangement owes.** (Worklist: *which existing guarantees
are supported*; *what operational history is authoritative for*.)
- *Decision.* (i) Which existing guarantees bind: the six purposes line 4 extracted (an acceptance names its content; a write is
  conditional on what was seen; an honest outcome per destination; proof before an irreversible act, with a way back; "could not
  ask" is never "no"; a derived view never prevails), with `EG-01`, `02`, `03`, `09`, `10`, `11` and `13` as their stated Git form
  on the paths named. (ii) Whether the keeper of a record also checks it against a witness it already holds. (iii) Whether each
  arrangement a product supports owes the eight-line statement of section 2e.
- *Options.* For (i): purposes with their Git form; every entry as worded, which sanctifies behaviour such as rollback-and-redo;
  leave them in component records, which keeps the set unnamed. For (ii): reader-side minimum only; or the keeper as well, which
  closes the truncation case in Git at small cost. For (iii): owed once per supported arrangement; or written only on request.
- *Recommendation.* Purposes with their Git form; the keeper as well; owed once per supported arrangement, as documentation and not
  as a gate **[D: CD 4, no new enforcement regime]**.
- *What changes.* Under "every entry as worded", verdicts in 2h that adapt resume and the second executor would weaken a binding
  promise and need their own decision.

**Where the eighteen went.**

| Merged | From line 1 | From line 2 | From line 3 | From line 4 |
|---|---|---|---|---|
| R-1 | | section 6 proposal | | |
| R-2 | | | R-1, R-2 | R-2 |
| R-3 | | R3 (in part) | R-3, R-4 | R-3, R-5 |
| R-4 | Refer 1, Refer 2 | | | |
| R-5 | Refer 3, Refer 4 | R3 | | |
| R-6 | | step 15 default | open obligations at an Undertaking's end | |
| R-7 | | R1, R2 | | |
| R-8 | | R4 | | R-4 |
| R-9 | | | | R-1, R-6 |

Not for the Architect; for the maintainers of the existing software under their own authority: the second landing executor; a lock
without a holder; the user guide's abort sentence against Core's own residual record; why `APPROVED_CONTENT_MISSING` did not fire in
`P-5`; whether direct operation records are tracked by default, which is the default-placement product decision.

## 4. What the design still does not answer

Stated bluntly.

1. **Nothing is allocated to a repository.** The model names responsibilities and gives verdicts per existing capability. It does
   not say which of Core, Charter, Events, the packs or something new carries each responsibility, nor which existing copy is the
   record for each meaning held twice. The lines were told not to derive a component per responsibility and none went further. It is the first thing a builder will
   ask, and it is the next design step.
2. **The separated arrangement is designed and unobserved.** No probe exercises a Coordination destination kept apart from the
   product. The witness for such a record is asked for and not designed. Exclusivity across clones or machines needs one shared line
   for coordination facts; how that line is provided is not designed.
3. **Identity is asserted.** Independence, "who in fact performed" and "who accepted" compare strings. The design records the basis
   of authority honestly and builds no way to verify it.
4. **Combination of expectations rests on one scenario.** Six rules, one of them never exercised. Nothing on law, contract or a
   client as contexts. Force per item is not carried by anything that exists.
5. **Work that cannot be repeated** gets one sentence: exclusivity the arrangement can enforce is a precondition. There is no design
   for irreversible acts in the world, which no record can prevent.
6. **The replacement report depends on attribution the destination may not have.** Where content cannot be traced to an accepted
   contribution (a squash, a document store without revisions) the duty is declared unavailable. How overlap with accepted content
   is computed is not designed.
7. **Nobody is compelled to look.** Presence and open intents are checked at five acts, by whoever performs them. A stray change
   that conflicts with nothing is found when someone looks, and possibly never.
8. **The Events contract is no nearer.** No scenario needed distribution. The design therefore says what Events is *not* asked for
   by these scenarios, and nothing about what it is asked to be. The standing of the Charter service's contract is equally open; the
   resolvable reference in the answer on what applies leans on it.
9. **Unexercised parts of the reference.** Objectives above Undertakings; nested Undertakings and delegated fulfilment; publication
   and preservation as dispositions; reflection into recipes; any storage other than version control in a real case. Each line told
   its scenario outside software; none was run there. Generality is still a requirement, not a result.
10. **No technical contract.** Identifier formats, the form of an intent, the convention that makes a contribution self-identifying,
    idempotency, correlation, delivery: all left to the component, as `ADR-0006` requires. Two engineers will still choose
    differently here; the design only ensures they mean the same thing.
11. **No order of adoption and no first consumer.** By remit. The next undertaking owns both.

**What an engineer could build from it now**, each within the existing Git arrangement and without any decision above, because each
uses something that exists and withdraws nothing: the reading of the Op record as an attempt record, with the three answers on what
applies kept apart and unresolved references marked; an attempt identity carried on claim, contribution and outcome, with one
derivation of who performed; the relations *serves* and *concerns*, so that a review invoked directly says what it assessed; a
disposition statement beside a direct record; incorporation recorded per contribution on the witness of the Target; a lock that
names its holder and operation, visible from the coordination record; resume that first establishes what the Target holds; a removal
guard and a cancellation that consult stated dependants; the keeper's check that a log extends its last committed version; the
arrangement statement of section 2e, published.

**What an engineer could not build from it:** a separated coordination store; a resolver for combined expectations; an authority
model; holds across Undertakings on anything but Git references; anything in Events; a migration.

**Against the main complaints of the eight reviews of the reference.**

| Complaint | Does this design answer it? |
|---|---|
| Owners are not named ("two of four guarantees have an open debtor"; the provider changes identity between views) | **Largely.** Section 2c gives one authority per fact; each guarantee names who provides it; incorporation and recovery each have three named parts. **Not:** owners are responsibilities, never repositories or teams. |
| The reference excludes category errors and no structures | **Partly.** Excluded now: twin engines joined by a converter (J-2: referable without copy); two stores each authoritative for one fact (2c, first rule; J-11); acceptance with nobody identified (contract 8: a basis or no disposition); one command that cannot incorporate without retiring (2a). **Not excluded:** the all-or-nothing monolith. The five separability checks are reasoning aids with no measure, and "Core as it is" still passes on everything but those five points. |
| After a crash, duties rest on the party that crashed | **Yes, on one condition.** The intent or the self-identifying effect is the report; the holder is a role and, last, the accountable party; recovery by another is bounded to what destinations witness. **Not:** when the Coordination destination itself is lost, or no accountable party can be identified. |
| No page says what an arrangement must declare; the fault model is implicit | **Yes.** Eight declarations, six named faults, filled for the Git arrangement. Lease, heartbeat and fencing are deliberately absent: replacement is explicit, and a returning performer asks its standing. A reviewer who wants fencing will still not find it. |
| Existing supported guarantees are binding and unnamed | **Proposed, not settled.** Fourteen are identified by line 4 with path and limits; six purposes are extracted; ratification is R-9. |
| Repositories have nothing addressable | **Partly.** The realisation table is addressed by research id, which each repository's maintainers can find. There is still no statement per repository of what it is asked to become, stop or preserve; `CD` 5 defers that to after this design. Events gets almost nothing, the packs get two requirements (the shared fact per state, the force per guard). |
| The worklist is the architecture | **Reduced.** Four residues gain a Candidate answer (custody home, dependency provider, whose act incorporation is, refusal and lapse). Nine decisions remain, three of them blocking. |
| A vocabulary, not an architecture; no path to code | **Partly.** There is now an information model with owners, contracts with pre- and postconditions, and a list of things buildable today. There is no transition order. |

## 5. A page plan for the Wayfinder reference

The aim is to change meanings where they already live and add little. No page is marked `active`, no ADR is proposed as Accepted,
and every addition carries **Candidate** until the Architect rules.

**Existing pages that change.**

| Page | Change | Size |
|---|---|---|
| [`docs/architecture/logical-architecture.md`](../../architecture/logical-architecture.md) | Replace the responsibilities table with the set of section 2a (purpose, decides, authoritative for, does not own). Replace the notes on custody and incorporation. Add the two short tables "carried together" and "not fused", and the five separability checks. Redraw the flow diagram for the split record and the three parts of incorporation. | Net growth about 40 lines |
| [`docs/architecture/domain/capabilities-and-realisations.md`](../../architecture/domain/capabilities-and-realisations.md) | Edit the sixteen rows of section 2b in place; add UCap-28; note the three rows no scenario exercised. | Net growth under 10 lines |
| [`docs/architecture/domain/collaboration-catalogue.md`](../../architecture/domain/collaboration-catalogue.md) | Sharpen the contract paragraphs of interactions 4, 5, 6, 8, 9 and 10 with pre- and postconditions and refusals from section 2d. Add seven rows under their interactions: work related to earlier work; attempt standing; takeover; operation begun; what is held for this work; presence; replacement report. No new interaction. | About 50 lines |
| [`docs/architecture/domain/work-packages-and-execution.md`](../../architecture/domain/work-packages-and-execution.md) | The identity rule; the attempt minimum; taking-on constraint, giving back, withdrawing; "who established the ending" made Candidate design; need and hold; ordering dependencies need no provider. Remove three "not yet decided" pointers once R-2 is ruled. | About 25 lines |
| [`docs/architecture/domain/placement-and-lifetimes.md`](../../architecture/domain/placement-and-lifetimes.md) | Incorporation in three parts; the two classes of operation and where intent lives; recovery by witness; the "who is concerned with what" table brought into line with 2a. | About 25 lines |
| [`docs/architecture/domain/guarantees.md`](../../architecture/domain/guarantees.md) | The four guarantees in the wording of section 2f, each with its breach test; the common condition; a pointer to the arrangement statement. | About 30 lines |
| [`docs/architecture/domain/organisational-domain.md`](../../architecture/domain/organisational-domain.md) and [`contextual-governance.md`](../../architecture/domain/contextual-governance.md) | The basis of an acceptance; the accountable party's defaults (after R-6). The six combination rules as Candidate, scenario-derived (after R-7). | About 15 lines each |
| [`docs/plans/open-decisions.md`](../../plans/open-decisions.md) | Move four residues to "Candidate answer recorded" with links; add R-1 to R-9 with the grouping above; drop the "left to solution design" bullets this design answers. | Shrinks |
| [`docs/architecture/candidate-realisations.md`](../../architecture/candidate-realisations.md) | The three structural choices of section 2h as alternatives. | About 30 lines |

**New pages, two.**

1. **[`docs/architecture/domain/information-ownership.md`](../../architecture/domain/information-ownership.md)**: the table of section 2c with its two rules, the author, holder, keeper
   and witness distinction, and the three sequence diagrams as worked collaborations. It is the page the reference lacks and the one
   a builder opens first.
2. **[`docs/architecture/arrangement-statements.md`](../../architecture/arrangement-statements.md)**: the eight declarations, the fault vocabulary, the worked statement for the Git
   arrangement marked as evidence, and the existing guarantees as six purposes with their Git form in one screen (after R-9).

**Stays out, as research record.** The four line documents and this synthesis, under a `docs/research/` folder for First Assembly,
indexed once. Line 4's fourteen entries `EG-01` to `EG-14` in full. The realisation table of section 2h, which is evidence-based
advice for the roadmap undertaking and would date the reference. The six combination rules' scenario walk. The two tellings of each
scenario; at most one is worth adding to the scenario page, and only if it replaces a weaker one. Nothing from this design goes into
`AGENTS.md`, the handbook or any component repository.
