---
title: "First Assembly, design line 2: a coordinated Mission"
description: "Working document of design line 2 of Operation First Assembly: a coordinated Mission with several Work Packages walked end to end. Kept as written."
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

# First Assembly, design line 2: a coordinated Mission with several Work Packages

> [!NOTE]
> **A design-line working document, kept as written.** This is
> design line 2 of four of [Operation First Assembly](./README.md), written on 11 December 2026
> from one common brief. Its proposals are **Candidate** unless the
> reference says otherwise: the
> [Architect's answers of 12 December 2026](../../context/architect-answers-2026-12-12-first-assembly.md)
> decided two of the referred matters, and the
> [architecture pages](../../architecture/README.md) say what stands.
> The assembled result is the [synthesis](./5-synthesis.md); what entered
> the reference is listed in the [undertaking record](./README.md#the-assembled-design-in-brief).
> Beside it: [line 1](./1-governed-operation.md), [line 3](./3-interruption-and-recovery.md), [line 4](./4-guarantees-and-arrangements.md), [the synthesis](./5-synthesis.md).
> Statements about existing software are evidence at the pins Core
> `b7b31eceeb`, Events `86df42496c`, Charter `3c2d7f6a6e` and open packs
> `f3349a75a4`; code paths are relative to those repositories. Nothing
> in the text was changed, except that semicolons inside diagram messages
> were replaced by commas so that the diagrams render.
> The text is as wide as it was written.

Design phase 1, scenario 2 of the disposition of Operation Clear Deck (section 6). This is a design proposal, not a decision and not a description of existing code.

**Marks.** **[D]** taken from the reconciled reference as Decided. **[C]** proposed by this line (Candidate). **[A]** an alternative considered. **[R]** referred to the Architect (section 8). Evidence ids (`CC-nn`, `G-nn`, `E-nn`, `P-n`) point at the Hidden Treasure research; `X-nn` and `UCap-nn` at the collaboration and capability views. Evidence is evidence, never intended architecture.

**The design in five sentences [C].** Coordination keeps two progressions apart: where the *arrangement* stands and where each *Work Package* stands. A Work Package rests on whoever has taken it on, under a constraint that comes from context, not from the model. A recipe elaborates both progressions; its guards bind only as far as governance made them binding. Each attempt works under one answer to "what applies here", combined in the Charter problem space and referable afterwards. A dependency is known at two ends, the dependent's coordination and the provider's custodian, and nowhere in the middle.

## 1. The scenario, told twice

**In software.** A product owner establishes an Undertaking: *customers can download a complete, machine-readable export of their own account data.* A coordinating agent with delegated authority coordinates it as a Mission and uses the organisation's software recipe as its approach. Four Work Packages result. **WP-1** defines the export format. **WP-2** builds the export service and needs the format definition to stay readable while it is built. **WP-3** writes the customer-facing help text and retention notice. **WP-4** verifies the whole flow and follows WP-2 and WP-3. Two agent sessions and a human writer perform the work; WP-2 and WP-3 are attempted at the same time. The writer finds that nobody has decided whether an export includes deleted records that are still retained by law. That decision is reserved to the data protection officer, who answers three days later. A tech lead assesses and accepts each contribution. Accepted contributions are incorporated into the protected main line. The product owner later judges whether customers can in fact do what the Objective says.

**Outside software.** A museum's publications editor undertakes: *the catalogue of the travelling exhibition is ready for print before the opening.* The curator compiles the object list with captions; two authors write essays at the same time; the designer lays the book out. Layout follows the text freeze (ordering). The essays need the object list to stay available in the registrar's keeping while they are written (availability). Whether a lender's photograph may be reproduced is the lender's decision, asked by letter and answered weeks later; the essay that needs it waits, the other does not. The editor accepts each piece; accepted pieces go into the print master held by the publisher; the editor's production schedule is kept apart from both. The director later judges whether the catalogue served the exhibition, which is not the same as the printer having delivered.

Placement in both tellings is **separated [D: both arrangements are supported]**: Target (main line; print master), Contribution (each performer's working copy), Coordination (a coordination record kept apart from the product; the production schedule).

## 2. The collaboration, step by step

Actor roles: **R** requester and accountable party; **K** coordinator (an agent or operator with delegated authority); **P1, P2** agent performers; **P3** human performer; **V** assessor holding acceptance authority; **H** holder of the reserved decision. Responsibilities are the ten candidates of the logical architecture, named in italics. "Authoritative" says which representation is the authoritative operational information; everything else is derived.

**Step 1. The Undertaking is established.**
- *Who / work:* R decides (*establishing intent*, at its seam with *coordinating work*). R is the identifiable accountable party **[D 2.2]**; R delegates coordination to K with stated limits (X-14).
- *Information:* Undertaking identity, Objective, scope, accountable party, the delegation, and the placement binding (which destination plays which role). Authority: R. Authoritative in the Coordination destination. **[C]** the placement binding is part of what is established, so that no later step has to infer it from workspace shape.
- *Exchange:* X-02, command (authorised decision). Outcome: a referable Undertaking that says nothing yet about its arrangement **[D]**.
- *Guarantee:* none exercised yet. *Judgement:* R judges that this is worth pursuing and what its scope is.

**Step 2. The arrangement is chosen and what applies is asked.**
- *Who / work:* K chooses Mission-based coordination and selects the software recipe at a stated revision (*coordinating work*). K asks what applies to this Undertaking (*establishing what applies*).
- *Information:* arrangement state begins (section 4): approach = recipe reference and revision; whether the recipe is advisory or required here. The answer on what applies: an identified, referable set of items, each with source, force and standing (section 2a). Authority over the answer: the Charter problem space **[D 2.5]**; over each item's force: whoever adopted it.
- *Exchange:* X-29 / X-16 query; X-19 notification of diagnostics. Outcome: *this applies*, *nothing applies* or *not established*.
- *Guarantee:* applicable expectations. Enabling condition: the contexts are identifiable and each item carries source and force. *Judgement:* K decides how much of the recipe to use; here K leaves out the recipe's analysis step and says so in the arrangement state.

**Step 3. The work is shaped and divided.**
- *Who / work:* K with R (*coordinating work*). Specification and plan are results of arrangement-level steps. **[C]** They are contributions like any other and are not operational state; the arrangement state only says that a decomposition exists and at which revision.
- *Information:* four Work Packages, each with intent, expected outcome, inputs, constraints and a reference to the applicable expectations; two dependencies stated (WP-4 follows WP-2 and WP-3; WP-2 needs WP-1's contribution). Authority: K, within R's scope. Authoritative in the Coordination destination.
- *Exchange:* none across responsibilities; the dependencies are coordination information until a provider is involved (step 6).
- *Judgement:* the size of the packages and what runs side by side (D-22, D-23). R confirms that the division still serves the scope.

**Step 4. Work is allocated and offered.**
- *Who / work:* K (*coordinating work*). WP-1 is allocated to P1 and WP-2 to P2. WP-3 is offered to the writers and taken up by P3. WP-4 is stated and rests on nobody yet.
- *Information:* for each Work Package, who has taken it on and how (allocated, taken up from an offer, jointly). Authority: K's decision; the performer's own statement for taking on or declining.
- *Exchange:* X-08 command (request to perform work, resting on an authorised decision); X-51 fact (taken on or declined). Refusal is explicit and leaves the Work Package as it was.
- *Guarantee:* none of the four; the invariant is that allocation is not execution and confers no decision authority. *Judgement:* whom to ask; whether to offer or allocate.

**Step 5. First attempt, on WP-1.**
- *Who / work:* P1 (*performing work*). *Providing working environments* gives P1 a Contribution destination. *Adapting guidance to the performer* puts the answer on what applies into P1's native form and names what it could not express.
- *Information:* an Execution attempt: who in fact performs, under which answer on what applies (by reference), where, started, ended and how. A Contribution with an identity independent of the environment (here a revision id). Authority over the attempt's facts: the performer, as evidence. Authoritative: the attempt facts in the Coordination destination; the contribution in the Contribution destination, in custody.
- *Exchange:* X-59 fact (started); X-21 fact with reference (contribution handed into custody); X-20 fact (finished as reported).
- *Guarantee:* history integrity. Enabling condition: the arrangement says which facts are expected (start, ending, contribution reference), and the contribution itself is the witness. *Judgement:* how to do the work is P1's.

**Step 6. The contribution is assessed and accepted; the availability dependency is established.**
- *Who / work:* K asks who may accept (*establishing who may decide*, X-52): V. V assesses (assessment is work, an attempt by V) and accepts (a decision). K then establishes WP-2's dependency with the custodian of WP-1's Contribution destination (*custody of contributions and results*).
- *Information:* the acceptance names the identity of the contribution that was assessed, who accepted and on what basis of authority. Authority: V. The dependency: dependent (WP-2 of this Undertaking, reachable through its coordination), provider (the custodian of that destination), what (the format definition at that identity, readable), conditions (section 2b). Authoritative for the dependency: the dependent's side in the Coordination destination; the custodian keeps a *hold* beside what it holds.
- *Exchange:* X-53 command (authorised decision). X-56 fact to the custodian, answered with *held* or with a refusal (X-60) if it cannot keep it. **[C]** A need counts as *established* once the provider has it where it would look before retiring.
- *Guarantee:* continued availability. Enabling condition: the hold is with the party that would retire. *Judgement:* V judges soundness; K judges that WP-2 may now start although WP-1's contribution is not yet incorporated.

**Step 7. Two attempts at the same time, on different packages.**
- *Who / work:* P2 on WP-2 in an isolated working copy; P3 on WP-3 in the shared documentation space, without isolation (*performing work*, *providing working environments*).
- *Information:* two attempts, each with its own reference to what applies. Nothing joins them except the Undertaking.
- *Exchange:* X-59; X-24 query for inputs (P2 reads the format definition from custody).
- *Guarantee:* protection against silent overwrite, per destination. Enabling condition: each Contribution destination can detect a second writer; where it cannot (a shared folder), the arrangement says so and K sequences instead. *Judgement:* K chose concurrency for expected benefit, not because it was possible.

**Step 8. A decision is referred; nobody waits with it.**
- *Who / work:* P3 reports a finding (X-22). K notices the decision is outside its delegation, asks who holds it (X-52: H, reserved to a human), and refers it (X-10) with the alternatives and their consequences (*coordinating work*, *establishing who may decide*, *presentation and interaction* for the form in which H sees it).
- *Information:* a referral: the question, the alternatives, who was asked and why that person, and *what waits on it* (the rest of WP-3; one acceptance criterion of WP-2). Authoritative in the Coordination destination, as arrangement state. P3's attempt ends *interrupted, awaiting a decision*; the Work Package stands.
- *Exchange:* X-10 command (request for a decision). A pending referral is not approval **[D]**.
- *Guarantee:* history integrity for the referral as an expected record. *Judgement:* K decides what may continue meanwhile: P2 carries on with everything the open question does not touch.

**Step 9. WP-1's contribution is incorporated; its working place is retired through a substitution.**
- *Who / work:* K decides to incorporate; the custodian of the Target performs the operation (*custody*). K then asks for the working place of WP-1 to be retired; its custodian refuses because WP-2's hold stands. K proposes the copy now in the Target as substitute; P2 confirms it serves; the dependency moves to the Target's custodian; the retirement proceeds and is reported.
- *Information:* before the Target is changed, an *outstanding obligation* is stated in the Coordination destination (what is to be incorporated, at which identity, into what). After the effect, an incorporation fact names the resulting Target identity. The dependency changes provider and what it points at.
- *Exchange:* command to incorporate; X-54 fact; X-57 command (authorised decision to retire); X-60 refusal with reason and next step; X-56 fact (dependency changed); X-58 fact (retired, and what it held is preserved in the Target).
- *Guarantees:* silent overwrite (the Target detects concurrent change; the operation looks first); continued availability (retirement refused until resolved); partial success intelligible without the actor **[D, disposition 4]**, enabled by the obligation being stated before the effect. *Judgement:* whether the substitute is adequate is the dependent's.

**Step 10. The decision arrives.**
- *Who / work:* H decides (X-15). K adapts the work within the decision's scope.
- *Information:* the decision with its provenance (who, when, within which scope, how the holder's authority was established). The referral is resolved; what waited is released. WP-3 gets a further attempt, by P3 or by someone else; it is the same Work Package.
- *Exchange:* X-15 command (authorised decision), told to those it affects (X-27 notification).
- *Judgement:* H's decision. K judges whether it changes any Work Package's statement (it changes one criterion of WP-2) or only unblocks.

**Step 11. Assessment, non-acceptance, rework, acceptance.**
- *Who / work:* V assesses WP-2's contribution. A binding organisational expectation requires that a change touching personal data be assessed by someone who did not perform it; independence is judged against who *in fact performed* the attempts. V does not accept; P2 makes a further attempt; V accepts the new identity. V accepts WP-3's contribution, with H's decision cited for the retention wording.
- *Exchange:* X-53, with the reason on non-acceptance. *Guarantee:* applicable expectations (the binding item was findable by the people it binds). *Judgement:* V's.

**Step 12. Two incorporations, one of them only partly successful.**
- *Who / work:* the Target's custodian incorporates WP-2's contribution. Incorporating WP-3's then meets a Target that has moved; the operation refuses and reports.
- *Information:* X-61: accomplished (WP-2 incorporated, at this Target identity) and outstanding (WP-3, with the reason), in the Coordination destination. **[C]** If reconciling would change what V assessed, the acceptance does not carry over: acceptance names an identity, and a different identity is unaccepted (see [R3]).
- *Guarantees:* silent overwrite; partial success. *Judgement:* K decides whether to retry, reconcile and reassess, or refer.

**Step 13. The ordering dependency is satisfied; WP-4 is performed.**
- *Who / work:* K sees that WP-2 and WP-3 are accepted and incorporated, offers WP-4; P1 takes it, verifies against the Target; V accepts.
- *Information:* the ordering dependency needs nothing kept; it is satisfied by facts K already holds, or set aside by K's decision where no binding expectation fixes the sequence.

**Step 14. The arrangement ends.**
- *Who / work:* K. All Work Packages are complete, their contributions incorporated, no referral pending, no obligation outstanding, holds discharged, working places retired under their own authority.
- *Exchange:* X-06 fact to R: the outcome of the arrangement, as evidence. It establishes neither that the Undertaking ended nor that it is fulfilled **[D, I-01]**.

**Step 15. Fulfilment is judged.**
- *Who / work:* R, as accountable party with authority to assess the result (*establishing intent*). **[C]** Where the context names nobody else, the accountable party judges fulfilment.
- *Information:* a fulfilment judgement against the Objective and its acceptance conditions, possibly weeks later, with what it rests on. Authority: R. If the answer is *not yet*, the same Undertaking gets a further Work Package; nothing is restarted.
- *Exchange:* X-07, authorised decision.

### 2a. How expectations from several contexts reach an attempt [C]

One answer per piece of work in its context, asked when the Work Package is stated and again when an attempt starts. The attempt keeps a reference to the answer it worked under (a revision or digest), so that "what applied then" can be told from "what applies now". Each item carries: source context, force (advises or binds), who made it binding (the kind of authority), and its standing against the other items. Six rules, drawn from this scenario and claimed for no more than that:

| # | Situation | Result | In the scenario |
|---|---|---|---|
| 1 | An item's context does not cover this work | It is not in the answer. Having selected nothing is not the same as everything applying. | The review-depth rule for personal data is in WP-2's answer and not in WP-3's. |
| 2 | Binding item and preference on the same matter | The binding item holds. The preference holds as far as it is compatible. A narrower context cannot weaken force by restating it. | Project preference "small changes may be self-merged" does not relax the organisation's independent assessment. |
| 3 | Two preferences on the same matter | The one deliberately selected for the narrower context holds over a general default. Two deliberate selections of equal standing are left to the coordinator's discretion. | The project's squash incorporation holds over the organisation's general liking for merge commits. |
| 4 | Two binding items that can both be met | Both apply. | Independent assessment, and the retention wording approved by H. |
| 5 | Two binding items that cannot both be met | *Not established.* Surfaced and referred to whoever may relax one. The affected part waits; the rest proceeds. | Not met in the scenario; rule stated for completeness of the case table. |
| 6 | A binding item is relaxed | Only by, or under the authority of, whoever made it binding, as an exception with a scope (X-49). The answer then shows the item as relaxed, by which decision. | None taken. |

Rule 3 is "specific wins" confined to preferences and justified by deliberate selection, not by position. Rule 4 looks like "restrictive wins" only where two items happen to lie on one scale. Neither is used as a universal rule **[D 2.5]**. Layers that tighten and never relax remain a valid realisation of rules 2 and 6 where contexts are in fact layered.

A recipe is one more context. Its steps and guards enter the answer with the force governance gave them: **advisory** when the recipe is merely used, **binding** where an authority required the recipe or a particular guard for this kind of work. The requirement attaches to the work and its context, never to the label "Mission".

### 2b. How the two dependencies live [C]

| | Ordering (WP-4 after WP-2, WP-3) | Availability (WP-2 needs WP-1's format definition) |
|---|---|---|
| Established by | K stating it in the decomposition. | K stating it to the custodian that holds the thing, who answers *held*. |
| Dependent | WP-4. | WP-2, reachable through the Undertaking's coordination. |
| Provider or responsible party | K, who coordinates the awaited work. | The custodian of the destination holding the contribution; K answers for telling it. |
| What must remain available | Nothing. | The contribution at a stated identity, readable. |
| Satisfied | When the awaited contributions are accepted and incorporated. | While it is readable at that identity. |
| Substituted | Not applicable. | By an equivalent the dependent judges adequate (the incorporated copy in the Target). |
| Transferred | Not applicable. | When custody moves, the hold moves with what it protects. |
| Discharged | By the fact, or by K setting the sequence aside. | By the dependent: WP-2's contribution incorporated, or WP-2 abandoned. |
| Communicated | Shown as "waits for" in any readout. | Hold visible to whoever asks the custodian; loss told to the dependent (X-23) at the moment it happens. |

No registry: the dependent's coordination knows what its work needs, and each custodian knows the holds on what it keeps. A dependency across Undertakings uses the same contract; the custodian is the only shared point. Abandoning or cancelling a Work Package is checked against the dependencies the arrangement already knows, at that moment, so that the dependent does not learn at incorporation (P-3 shows the late variant).

## 3. Sequence diagrams

```mermaid
sequenceDiagram
    autonumber
    actor R as Requester (accountable)
    actor K as Coordinator
    participant CH as What applies (Charter problem space)
    participant CO as Coordination destination
    actor P2 as Performer P2 (WP-2)
    actor P3 as Performer P3 (WP-3)
    actor H as Decision holder

    R->>K: Undertaking established, coordination delegated (X-02, X-14)
    K->>CH: What applies to this work, here? (X-29)
    CH-->>K: Items with source, force, standing, answer reference (X-16)
    K->>CO: Arrangement state: approach, decomposition, dependencies
    K->>P2: Allocate WP-2 (X-08)
    P2-->>K: Taken on (X-51)
    K-->>P3: Offer WP-3
    P3-->>K: Taken up (X-51)
    par WP-2
        P2->>CH: What applies to this attempt?
        P2->>CO: Attempt started (X-59)
    and WP-3
        P3->>CO: Attempt started (X-59)
        P3->>K: Finding: a decision is needed (X-22)
    end
    K->>CO: Referral pending, what waits on it
    K-)H: Referral with alternatives (X-10)
    P3->>CO: Attempt interrupted, awaiting decision (X-59)
    Note over P2,CO: P2 continues with what the question does not touch
    H--)K: Decision given, with scope (X-15)
    K->>CO: Referral resolved, WP-3 open to a further attempt
    K-->>P3: Decision and what it changes (X-27)
```

```mermaid
sequenceDiagram
    autonumber
    actor K as Coordinator
    actor V as Assessor (may accept)
    participant CO as Coordination destination
    participant CC as Custodian, Contribution destination
    participant CT as Custodian, Target destination
    actor R as Requester (accountable)

    V->>CC: Read contribution at identity c
    V->>CO: Accepted, naming identity c and basis of authority (X-53)
    K->>CO: Obligation outstanding: incorporate c into Target
    K->>CT: Incorporate c
    alt Target unchanged since assessment, c still what was accepted
        CT-->>K: Incorporated at Target identity t (X-54)
        K->>CO: Incorporated at t, obligation closed
    else Concurrent change or c moved
        CT-->>K: Refused: what was found, what may follow (X-60, X-61)
        K->>CO: Accomplished and outstanding, kept apart
    end
    K->>CC: Retire the working place (X-57)
    CC-->>K: Refused: a hold stands for WP-2 (X-60)
    K->>CT: Hold the format definition at t for WP-2 (X-56)
    CT-->>K: Held
    K->>CC: Hold released (substituted), retire
    CC-->>K: Retired, content preserved in Target (X-58)
    K->>R: Outcome of the arrangement (X-06)
    R->>CO: Fulfilment judged against the Objective (X-07)
```

Both diagrams show meanings and who decides. No transport, process boundary or component is implied; only the two referral arrows are asynchronous by nature.

## 4. Minimal information model

All **[C]**. These are things the scenario needs to be able to say, not record types. One store may hold all of them; a schedule on paper holds most.

| Thing | Identity | Relates to | Lifetime | Authority for its content |
|---|---|---|---|---|
| Undertaking | Stable, independent of the arrangement **[D]** | Objective (by reference), accountable party, contexts that govern it, placement binding | Until ended; what is recorded about it may outlive it | Whoever established it |
| **Arrangement state** | Belongs to one Undertaking | Approach (improvised, or recipe reference and revision, advisory or required); steps left out or changed; current decomposition; pending referrals and what waits; outstanding obligations; how and when the arrangement ended | As long as the arrangement; several in sequence under one Undertaking are possible | The coordinator |
| Work Package | Stable within the Undertaking, survives attempts | Statement (intent, outcome, inputs, constraints, reference to what applies); who has taken it on and how; the taking-on constraint; dependencies | From statement to complete or abandoned | The coordinator |
| Dependency | The pair (dependent, what is needed) | Provider or responsible party; conditions | Until discharged, transferred, substituted or resolved **[D]** | The dependent's side; the custodian for its hold |
| Execution attempt | Its own, within a Work Package | Who in fact performed; reference to the answer on what applies; place; start; ending and how; evidence | One occurrence | The performer, as evidence; coordination where the performer cannot report |
| Contribution | Independent of the producing environment | Attempt or attempts that produced it; where it is in custody | Its own; ends by authorised retirement | The custodian for its availability |
| Disposition facts | Each names the contribution identity it concerns | Assessment; acceptance (who, basis of authority); incorporation (resulting Target identity) | Historical once stated | Whoever decided or performed each |
| Referral and decision | Addressable | The question, alternatives, the holder and how established, what waits, the decision and its scope | Open until decided, withdrawn or superseded | The holder for the decision |
| Answer on what applies | A reference (revision or digest) | Items with source, force, standing | Valid until governance changes; stays referable | The Charter problem space; adopters for force |
| Fulfilment judgement | Belongs to the Undertaking | The Objective, what the judgement rests on | Stated once or revised | The accountable party, unless context says otherwise |

**What coordination represents beyond the Work Packages.** The arrangement state is not derivable from Work Package progression, in four ways the scenario exercised: the arrangement had a position before any Work Package existed (steps 2 and 3); a pending referral held parts of two packages and belonged to neither; an outstanding incorporation is owed by the arrangement after its package is "accepted"; and all packages being complete established neither the arrangement's ending nor fulfilment. Therefore both progressions are authoritative operational information of equal durability, kept in the Coordination destination. Neither is ever local to one working copy.

**Taking on, without a universal cardinality.** A Work Package rests on zero or more parties. Three acts put it there: allocation (answered by taking on or declining), an offer with stated eligibility (answered by taking up), and joint taking on. How many may have it at once is a *constraint from context*: none, exclusive, or a required set such as two distinct parties. The recipe in this scenario supplies "exclusive". The contract is only that a taking-on which breaks the applicable constraint is refused with the reason. Giving back is the party's act; withdrawing is the coordinator's decision with a reason. Silence withdraws nothing by itself. Who has it is not who performed: only an attempt says who performed.

**How a recipe relates to Work Packages.** A Mission Type offers four things: arrangement steps (shaping, division, convergence, closing); a Work Package lifecycle with named states; guards, each with a stated force; and what is left to the coordinator. Three relations follow. An arrangement step *produces* the set of Work Packages. The lifecycle *elaborates* each package's standing, and for every named state or move it declares which shared fact it establishes (taken on; attempt started; attempt ended and how; contribution handed in; accepted or not, naming an identity; incorporated; complete; abandoned). That declaration is what lets standing be said in shared terms across arrangements (UCap-08) while state names stay the recipe's own. A guard conditions a move in either progression on evidence. Setting a guard aside has two forms that are not interchangeable: within **discretion** (an advisory guard; the coordinator's act, with actor and reason) or as an **exception** (a binding guard; it needs a decision by, or under, the authority that made it binding, and cites it). A running arrangement stays on the recipe revision it began with until someone authorised moves it; binding expectations apply when they come into force.

**What the scenario does not need.** A register of Objectives above the Undertaking. A grouping entity ("lane") with identity. A dependency registry. Leases, heartbeats or expiry. A message bus. One lifecycle for all recipes. A record per recipe step that was not taken. A child-Mission mechanism. A publication step. An identity service: it needs acceptance authority to be *established by reference* to wherever the organisation establishes it, and a performer identity finer than a role label.

## 5. Semantic collaboration contracts

All **[C]** elaborations of catalogue interactions 1 to 10. "May vary" is what a component's technical contract decides freely.

| Contract (rows) | Parties | Purpose | Precondition → postcondition | Failure and refusal | A technical contract may vary |
|---|---|---|---|---|---|
| **Establish Undertaking** (X-02, X-14) | Accountable party → coordinator | A referable pursuit with an accountable party | Someone entitled decides → identity, Objective, scope, accountable party, placement binding exist | Without authority it is a suggestion. Placement not resolvable is reported, and no second set of records is started elsewhere | Form of identity; where it is kept |
| **State the work** (interaction 4) | Coordinator → Coordination destination | Work Packages and their relations exist before allocation | Scope established → each package has a statement and a stable identity; the decomposition has a revision | A package that would make sense only with a sibling is a signal to re-cut, not a refusal | Whether statements are files, rows or a conversation kept |
| **Ask what applies** (X-29, X-16, X-19) | Anyone → Charter problem space | One combined, referable answer for this work here | Contexts identifiable → items with source, force and standing, plus a reference | *Not established* is an answer. An unresolved conflict is named, with whom to refer it to | Query form; caching; how the reference is computed |
| **Allocate, offer, take on, give back** (X-08, X-51) | Coordinator ↔ performer | The work comes to rest on someone | Package stated; constraint known → who has it and how | Declined with reason; refused if the constraint would break; both leave the package as it was | Whether the constraint is checked by a person or a guard |
| **Attempt and report** (X-59, X-20, X-21, X-22) | Performer → coordination; custodian | An attributable account of one occurrence and its result | Package taken on; answer on what applies referenced → start, ending and how, contribution identity in custody | Interrupted is not unsuccessful. An attempt may be established as interrupted by coordination when the performer cannot say | Granularity of progress; where evidence sits |
| **Keep a dependency** (X-56, X-23, X-60) | Dependent's coordination ↔ custodian | An established need is protected | The four elements stated → custodian answers *held*; later changed, substituted, transferred or discharged | *Cannot hold* is a refusal. Loss is told when it happens, saying temporary or permanent | How a hold is realised; enumeration of dependants where the arrangement can |
| **Refer a decision** (X-52, X-10, X-15) | Coordinator → holder, via who-may-decide | A reserved decision reaches someone entitled | Holder established, or *not established* → pending referral with what waits; later a decision with provenance and scope | *Not established* is surfaced to the accountable party. Pending is never approval. No answer leaves authority where it was | Channel; whether anything mechanically blocks |
| **Assess and accept** (X-53) | Assessor → coordination; performer | A contribution's disposition is decided | Contribution identifiable and readable; acceptance authority established → accepted or not, naming the identity, with reason | No holder: *not established*. Independence required and not shown: not accepted on that ground | One act or two; evidence format |
| **Incorporate** (X-54, X-61) | Coordinator (decides) → Target custodian (performs) | A contribution reaches where it belongs without harming independent work | Whatever acceptance the context requires names the identity being incorporated; obligation stated → incorporated at a Target identity, obligation closed | Refused on concurrent change or changed identity. Partial success reports accomplished and outstanding per destination | Strategy (merge, squash, copy); rollback or forward recovery |
| **Retire** (X-57, X-58, X-60) | Whoever may authorise → custodian | Take a place out of use safely | Authorised; holds consulted → retired and reported, or refused with what stands | Refused while a hold stands or work would be lost | What "proof before destruction" consists of |
| **Outcome and fulfilment** (X-06, X-07) | Coordinator → accountable party; accountable party → all | The arrangement's ending and the Objective's fulfilment are stated separately | Arrangement ended → outcome with what was produced and what is outstanding; later a judgement | Ended unfulfilled is a legitimate result. No judgement yet is not fulfilment | Timing; whether mechanical conditions feed the judgement |
| **Where things stand** (X-04, X-26, X-55) | Anyone → whoever keeps the record | A current answer in shared terms | Record reachable → standing of arrangement and packages, saying source and age | Unreachable is reported differently from empty | Projection, snapshot, live fold |

## 6. The ten candidate responsibilities, after this scenario

| Responsibility | Work it did here | Verdict [C] |
|---|---|---|
| Establishing intent | Two acts: establishing (step 1) and judging fulfilment (step 15). | Earned, thinly. It is the accountable party's own work and needs no software of its own; what it needs is that fulfilment has somewhere to be stated. |
| Coordinating work | Steps 2 to 14. Two different kinds of work: judgement (what follows, what may continue, substitutes) and establishing that a move is legitimate (guards, constraints). | Earned. Keep as one responsibility; a realisation should keep the judgement with an actor and the legitimacy check as a mechanism that actor uses. |
| Establishing what applies | Combined four contexts into one referable answer; offered the recipe and its force. | Earned. Recipe offering and binding governance behaved as one responsibility with a rule per kind; no case for two. |
| Establishing who may decide | Four answers: who accepts, who holds the reserved decision, who may retire, who may relax. | Earned as a responsibility; realised by the organisation. Software carries the reference to how authority was established and never manufactures the answer **[D 2.2]**. |
| Performing work | Six attempts, including assessment. | Earned. Assessment is performing; acceptance is deciding. |
| Adapting guidance to the performer | One act per agent attempt; nothing for the human writer. | Earned only for agent and tool performers. Keep as candidate; here it is indistinguishable from delivering the answer on what applies to an attempt. |
| Providing working environments | An isolated place for P2; none for P3. | Earned. |
| Custody of contributions and results | Holds, refusal to retire, substitution, incorporation into the Target. | Earned heavily. **Narrow it:** custody concerns the Target and Contribution roles. |
| Operational record and awareness | Kept both progressions, obligations and decisions; answered where things stand. Telling others was done by reading and by two notifications. | Earned for durable history and current-state answers. Distribution did almost no work. **It should hold the Coordination destination**, which the table now gives to custody; this follows the disposition's distinction (2.3). |
| Presentation and interaction | Put the referral to the holder in a form that can be judged; the readout. | Did little that awareness did not. Merge candidate with awareness for this scenario; lines 1 and 3 may show otherwise. |

**Missing?** Nothing needs adding. Incorporation (UCap-26), which has no home in the reference, split cleanly: the *decision* to incorporate is coordination's (resting on the acceptance the context requires); the *act* is the Target custodian's operation, which reports honestly and refuses instead of claiming success.

## 7. Realisation against the existing ecosystem

The existing Mission machinery is the nearest realisation. Evidence was produced on one topology and one recipe; the readings below inherit that limit. No cutover is proposed, and current operational authority stays where it is **[D 3]**.

### 7a. Separated placement as the main case, and what co-location changes [C]

Separated: the product and the contributions are in version control; the coordination record is kept in a place of its own (another repository, a dedicated line of history, or a service). What this asks of a realisation:

1. **No operation spans two destinations in one act.** Each such operation is ordered: state the obligation in Coordination; produce the effect in the destination of substance; state the fact, naming the effect's identity. Each step is repeatable without duplicating (the fact is keyed by the identity it names). A reader who finds an obligation without its fact compares with the destination and knows what is owed, with no need of the actor that began it.
2. **Each record needs its own witness.** The coordination record no longer inherits the product's history as integrity witness by accident (P-4: version history was the only witness). Facts name contribution and Target identities, and Target changes name Work Package identities, so each side partly witnesses the other; the record's own store supplies ordering and tamper evidence, or says that it does not.
3. **All writers of coordination facts see one line.** Exclusive taking-on cannot hold if each working copy carries its own copy of the record.
4. **Authority differs per destination.** Permission to write a coordination fact is no permission to change the Target (I-07).

Co-located (one place plays all three roles): rule 1 collapses for pairs that one act can cover (a contribution and its "handed in" fact; an incorporation and its fact), and those partial successes disappear, for those pairs only. Three things get worse and the arrangement says so: bookkeeping appears in what the assessor reads (D-19); writing a status fact is writing to the Target, so a protected Target refuses coordination; and with isolated working copies the record forks with the product, so rule 3 fails unless one shared line is singled out, which is separation by another name. The meanings, the contracts of section 5 and the information model do not change.

### 7b. Step by step: what exists, and the option recommended

| Step or need | Existing realisation (evidence) | Reading | Options considered → recommendation [C] |
|---|---|---|---|
| Undertaking identity, accountable party | Mission directory with ULID; no Objective, no accountable party (`CC-01`) | Identity sound; identified through the arrangement | Retain the identity scheme. **Adapt:** carry Objective reference and accountable party as Undertaking facts. Introduce nothing above it. |
| Arrangement position | `next` run cursor, clone-local and untracked, for non-package steps; status board for package steps (`CC-09`) | Position held twice; a second clone lacks one | **Adapt:** arrangement position becomes facts in the same record as package progression. **Retire** the clone-local cursor as authority. Retain the decision envelope and "query never mutates". |
| Recipe: steps, lifecycle, guards | One Mission Type over eight pack surfaces and a table in code; shipped review gate `fail_open` (`CC-11`, `G-10`, `G-11`). Charter model: one bundle, declared lifecycle, guards with `blocking` | Knowledge sound, definition fragmented; a "gate" whose force is unstated | **Adapt** towards the Charter model's single bundle, adding per state the shared fact it establishes and per guard its force. **[A]** extract a generic interpreter first: not needed for this scenario. |
| What applies, per attempt | Layered merge with provenance, required floor, fail-closed override (`G-03`, `G-04`); per-action resolution; default delivers 35 directives where 12 are scoped; delivery state per checkout; no revision in the answer (`G-06` to `G-09`, P-8) | Composition semantics valuable; answer not referable; strength not stated per item | **Retain** provenance per item, required floor, fail-closed override. **Adapt:** answer carries a reference (the Charter contract's revision and fingerprint) and force per item; delivery is per attempt. Default breadth: [R2]. |
| Decomposition | `finalize-tasks`: parses dependencies, seeds planned facts, computes lanes and write scopes, settles topology, pins a commit (`CC-03`) | **Entangled with workspace shape** | **Separate:** stating Work Packages and dependencies (coordination) from choosing grouping, isolation and write scopes (execution arrangement). Retain the dependency model and the rule that started work is not moved. |
| Taking on | Claim through one function; exclusive; no release edge without force; actor is a string (`CC-06`, P-1) | Realises "exclusive" only; allocation and self-selection not told apart | **Adapt:** claim becomes taking-on under the recipe's constraint; add giving back and withdrawing as ordinary moves with reason; record whether allocated or taken up. |
| Attempt | No attempt record; parts in three stores that cannot be joined (`CC-06`) | Fragmented | **Introduce** only an attempt identity carried by the facts that already exist (start, ending and how, contribution reference, answer reference). No new store. Retain the conservative recovery rule (never beyond under way; named system actor). |
| Legitimate move | Pure validation per move; nine-lane machine; override needs actor and reason and cannot waive a required review reference; 13.4% forced (`CC-04`) | Adequate mechanism | **Retain as it is:** validation as a pure step, the override contract, the three predicates (terminal, acceptable, provenance). **Adapt:** which guards cannot be waived derives from what governance made binding; an exception cites a decision as review rejection cites a review. The lane set stays a recipe's reference configuration. |
| Recording facts | Locked, atomic, verified append; deterministic fold; log prevails over snapshot (`CC-05`, `CC-14`, P-4). Two write shells because status lives in a working tree | Adequate; the shells are placement-bound | **Retain as it is:** append discipline, fold, precedence. **Separate:** one writer against the Coordination destination resolved through the placement seam (`CC-17`); the second shell goes with co-location. Add a witness for a record kept away from the product (7a rule 2). |
| Dependency: ordering | One readiness predicate guarding claim and start; satisfied at approved, done, or cancelled with operator provenance (`CC-16`) | Adequate | **Retain as it is.** |
| Dependency: availability | Hidden work-tip reference per lane; eight proof obligations before removal, binding one removal path; nothing across Missions (`CC-16`, `CC-21`, P-3) | Able, qualified on one path; **the lane stands for group, dependency node, environment and evidence carrier** | **Adapt:** the tip reference is the realisation of a hold; make holds address a contribution identity, not a lane. **Compose:** every removal path consults holds and the proof obligations. Check dependants when a package is cancelled. Cross-Undertaking holds use the same reference mechanism; no registry. |
| Referral | Durable, addressable decision record that blocks a step; two logs; anyone may resolve; authority vocabulary in the event contracts unused (`CC-12`, `G-05`) | Good model, duplicated, no entitlement | **Retain** the record and "pending is not approval". **Adapt:** one log; a referral names the holder and how that was established; **compose** with the existing authority fields. Add "what waits on it". |
| Assessment and acceptance | Review cycles; verdict recorded; approval event carries the reviewed commit; independence is one comparison of asserted strings (`CC-20`, `CC-07`, `CC-13b`, P-1) | Adequate as record; identity asserted | **Retain as it is:** approval naming the reviewed commit; "unknown is not independent"; role from the act. **Adapt:** compare against who performed the attempts, and record the basis of acceptance authority. No identity service is proposed. |
| Incorporation | `consolidate`: approved bound, gate then mutate, pre-mutation snapshot, compare-and-swap rollback that never moves a foreign tip; 64 modules; one command also does bookkeeping, teardown and retention; a second executor without rollback (`CC-18`, `CC-19`, P-5, P-6) | Guarantees are the asset; **the arrangement is entangled with the record living in the trees being merged** | **Retain as they are:** the approved-bound refusals, gate-then-mutate, the rollback authority, exact-path commit. **Separate** into four operations: check the bound; incorporate into the Target; state the coordination fact; retire under its own authority. **Retire** the second executor or route it through the same operation. Per package or per arrangement becomes a choice of the arrangement. |
| Partial success | Per-reference table after rollback; an ownerless lock needed manual removal (P-6) | Real on one path; recovery depended on knowing the lock | **Adapt:** the pre-mutation snapshot becomes the stated obligation in the Coordination destination, discoverable without the actor. |
| Fulfilment | Nothing apart from accepting a Mission (`CC-01`, UCap-17) | Absent | **Introduce** one fact: a fulfilment judgement by the accountable party. Nothing else. |
| Where things stand | Board is a fold; three ways to find the source (`CC-17`) | Usually right; source and age not told | **Adapt:** one read door; the answer says its source and age. |

**Summary of the three classes asked for.** *Retained as it is:* move validation and its audited override contract; the append and fold discipline; approval naming the reviewed commit and the refusal when the contribution moved; gate-then-mutate with rollback that never moves a foreign tip; the readiness predicate; the decision record that blocks until answered; pins and digests for recipes; the events envelope as a technical contract. *Adapted:* claim, attempt identity, override (discretion versus exception), referral addressee, acceptance basis, holds, the answer on what applies, the recipe definition, arrangement position. *Entangled with workspace shape and to be separated:* decomposition from topology; the lane from the dependency and the hold; the status record from branches that carry the product; incorporation from bookkeeping, teardown and retention.

## 8. Decisions for the Architect, and questions for the other lines

**[R1] Do the terms of an Undertaking bind?** The scenario treats a requirement set by the accountable party ("the retention wording is approved by the decision holder before incorporation") as binding within the Undertaking and relaxable by that party. *Options:* (a) terms bind within the Undertaking and are relaxed by the accountable party; (b) terms only select among what other contexts offer; (c) terms bind only where a wider context empowers the accountable party to set them. *Consequence:* under (b) an Undertaking cannot be made stricter than its surroundings without a governance change; under (a) a requester can create obligations that someone must then honour. Recommended: (a), with the limit that a term cannot relax what a wider authority made binding.

**[R2] What applies when nothing was selected?** The existing default delivers the catalogue; rule 1 of section 2a says that having selected nothing is not everything applying. *Options:* (a) only what the offering itself scopes to this kind of work; (b) the whole catalogue, as today; (c) *not established*, until someone selects. *Consequence:* (b) keeps today's supported behaviour and makes the answer unusable as a statement of obligation; (c) is honest and stops unconfigured work. Recommended: (a) as the intended meaning, leaving current behaviour in force until an authorised change.

**[R3] Does acceptance survive reconciliation at incorporation?** Section 2, step 12, proposes that acceptance names an identity and does not carry over to a reconciled result. *Options:* (a) never carries over: the difference is reassessed, in proportion; (b) the incorporating party may judge the reconciliation trivial and report it; (c) left to governance per context, with (a) when silent. *Consequence:* (b) is how a reviewed conflict resolution let an unreviewed value reach the Target (P-5). Recommended: (c).

**[R4] Do the four elements of an established dependency apply to ordering?** Section 2b applies them in full to availability and treats ordering as coordination information with no provider and nothing kept. *Options:* (a) as proposed; (b) every dependency names all four. Recommended: (a); (b) would make a declaration ceremony of every "after".

**Questions for line 1 (Governed Operation).** Does your single lightweight record state the same facts under the same meanings (taken on, attempt started and ended, contribution identity, accepted, incorporated)? If so, adding the arrangement state of section 4 to an existing piece of direct work is progressive formalisation with no restart. Does a directly invoked attempt keep a reference to the answer on what applies?

**Questions for line 3 (interruption and recovery).** This line assumed that coordination may establish an attempt as interrupted when the performer is silent, by withdrawing with a reason, and that a presumed-ended attempt which resumes is stopped by the destination detecting prior effect, not by a lease. Does your design hold with that, and does it use the same ordered form (obligation, effect, fact) for operations across destinations? Who holds an outstanding obligation when the coordinator itself is replaced?

**For all lines.** Section 6 proposes moving the Coordination destination from custody to the operational record, and merging presentation with awareness unless another scenario gives it distinct work.
