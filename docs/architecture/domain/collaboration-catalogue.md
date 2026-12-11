---
title: Collaboration view and catalogue
description: Who collaborates with whom in coordinated work, the kinds of exchange, what a semantic contract states, and ten principal interactions with their contracts and exchanges.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Reference
tags: [domain-architecture, collaboration, contracts, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Each interaction opens with its contract. Rows are candidates; challenge first those whose kind or producer is hedged.
  - profile: software-engineer
    guidance_text: These are meanings, not messages. No row is an event name, a schema or an interface, and none requires an asynchronous event.
  - profile: kitty-maintainer
    guidance_text: Look up what your concern is thought to ask, tell and answer, and say where the catalogue is wrong.
related:
  - architecture/domain
  - architecture/domain/capabilities-and-realisations
  - architecture/domain/scenarios
  - architecture/domain/guarantees
  - architecture/domain/organisational-domain
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: Decision 2 separates semantic collaboration contracts from technical interface and transport contracts.
sidebar:
  order: 10
---

# Collaboration view and catalogue

Who asks or tells whom, and what it means. The view gives the participants,
the kinds of exchange and what a semantic contract states. The catalogue
then gives ten principal interactions, each with its contract and its
exchanges.

*View: domain decomposition.*

## Participants

A participant is a part played in an exchange. One person may play several:
in a Governed Operation the operator is often requester, coordinator and
the one who accepts the result.

| Participant | Who that is | Not to be read as |
|---|---|---|
| Requester | Whoever asks for the work and establishes the Undertaking. | Always the authority holder. A requester may ask for work whose decisions are reserved to someone else. |
| Strategic coordination | Whoever keeps Goals and Objectives and decides what to pursue. | A portfolio system. No dedicated system need take part. |
| Operational coordination | Whoever keeps the Undertaking coherent: the operator, or a coordinating actor with delegated authority. | A coordinating service. |
| Organisational domain; authority holder | Two parts kept apart. The organisational domain says who may decide. The authority holder decides. | One participant. Saying who decides is not deciding. |
| Charter domain | The source of ways of working, and of the kind of authority a decision requires. One source of governance among several. | Who holds the authority, or whether work complied. |
| Performer | A participant, human or agent, performing a Work Package in an Execution attempt. | A session, a profile or a tool. |
| Work context | Whoever holds what work needs and what it produces. | A store. A shelf, a shared folder or a custodian may play the part. |
| Operational awareness | Whoever makes what happened intelligible to people. | An authority over where work stands. |
| Outside | The organisation itself, offering authors, external checks, the world the results act on. | Part of any domain. |

## Kinds of exchange

Every exchange is one of four kinds.

| Kind | What it is | What it is not |
|---|---|---|
| **Command** | One of three things, and the row says which: a *request to perform work*, a *request for a decision*, or an *authorised decision*. | A request is not yet work done, and it decides nothing. A decision is not a recommendation. |
| **Query** | A request for information, and the answer given. Asking changes nothing. | The answer is not an instruction, a decision or a finding that work complies. |
| **Fact** | A statement that something has occurred. | It carries no instruction and no authority. |
| **Notification** | Something told to someone who may need to know. | It confers no decision authority, and it obliges no response. |

Four points apply to every row.

- **Not every collaboration needs an asynchronous event.** An exchange may
  be a question asked and answered, a document read, a conversation or a
  message. Event-mediated interaction is a candidate mechanism (**Decided**),
  not a property of collaboration.
- **Authority travels with decisions, not with messages.** Only an
  authorised decision carries authority, and it carries that of the person
  who made it. Relaying a decision does not make it the relayer's. Several
  decisions below originate with people who hold authority and with no
  domain at all.
- **A request for attention is not a request for a decision.** The first
  asks someone to look. The second asks someone entitled to decide. They are
  different exchanges and are not merged.
- **An observation is not an obligation.** A fact says what was seen. An
  obligation rests on binding governance and authority. An obligation to
  consider information does not imply an obligation to follow its
  recommendation. Facts, observations, evidence and signals are not
  interchangeable for modelling convenience; the four forms of influence are
  on [contextual governance](./contextual-governance.md#kinds-of-influence).

## What a contract states

Authority over a meaning or a contract follows domain responsibility, not
repository boundaries or ownership of an implementation (**Decided**). Six
things are kept apart.

| Thing | What it is |
|---|---|
| Architectural meaning and intended guarantees | What a term or an exchange means, and what is meant to hold. Stated in this reference. |
| Semantic collaboration contract | For one interaction: its **purpose**, who is **responsible**, what the exchange **means**, the **authority** it carries, and the **expected outcome**, including how it fails. Stated on this page. |
| Technical interface or transport contract | Format, addressing, timing, delivery, ordering, durability. A property of one realisation. Not stated here. |
| Authoritative operational information | The information a responsible party holds and answers for. |
| Derived representation | A view or copy a consumer keeps for its own use. It may exist where useful, and it is never a competing authority for the meaning. |
| Implementation | Whatever realises the capability. |

Three consequences.

- **A row names a semantic producer:** the concern in which the thing comes
  to be true. It says nothing about which component stores or sends it.
  Owning an envelope or a delivery mechanism does not establish ownership of
  the meaning conveyed
  ([authority over recorded meanings](./decisions-and-operational-history.md#authority-over-recorded-meanings)).
- **Delivery, duplication, ordering and durability are not promised here.**
  They belong to a technical contract and are
  [left to solution design](../../plans/open-decisions.md#left-to-solution-design).
  Telling someone what happened does not establish that it is kept, and
  keeping it does not establish that the present state can be rebuilt from
  it.
- **Nothing here binds an implementation to an interface.** Which
  repository, package or service answers for each contract is a
  solution-design decision.

## Principal interactions

Each interaction opens with its semantic contract and then lists its
exchanges. `X-nn` is a row label for pointing at an exchange. It is not an
event name, a command name or a schema. A row is **Candidate** unless it is
marked **Decided**. "From → to" names semantic producer and interested
parties.

### 1. Establishing an Undertaking

- **Purpose.** Turns work that was only considered into a pursuit that
  exists and can be referred to.
- **Responsible.** Whoever is authorised establishes it. Operational
  coordination then carries it, under whatever
  [arrangement](./undertakings-and-coordination.md#coordination-arrangements)
  suits.
- **Meaning.** An Objective is now pursued within an established scope. It
  does not mean that work has started, that anyone is allocated, or which
  arrangement will be used. Establishing and commencing need not coincide.
- **Authority.** The decision of whoever may establish. An Objective set by
  someone without the authority is a suggestion.
- **Outcome and failure.** An identifiable Undertaking, independent of its
  arrangement (**Decided**). Work considered and not taken up is not an
  Undertaking ended. When what is sought changes, authorised actors decide
  whether to amend the Undertaking or establish another. Who answers for an
  Undertaking is
  [open](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-01 | Objective established or revised | Strategic coordination → operational coordination; operational awareness | Command: authorised decision | What is sought has been set or changed. Undertakings pursuing it may no longer serve it. |
| X-02 | Undertaking established | Requester or another authorised actor → operational coordination | Command: authorised decision | A pursuit of an Objective now exists. It does not say how it will be coordinated (**Decided**). |
| X-03 | Priority change | Strategic coordination → operational coordination; operational awareness | Command: authorised decision | The relative importance of undertakings changed. What it obliges for work under way is not stated. |

### 2. Asking what applies

- **Purpose.** Lets anyone find out which expectations bear on a piece of
  work, in its context, without needing a particular tool; and lets whoever
  chooses ways of working get advice.
- **Responsible.** Charter answers for ways of working. Whoever adopted any
  other expectation answers for its force
  ([establishing what applies](./contextual-governance.md#establishing-what-applies)).
  The asker keeps responsibility for what they then do.
- **Meaning.** The answer states applicability and force: what applies here,
  how strongly, and what kind of authority a decision requires. It is not a
  finding of compliance and not a decision. Advice never obliges.
- **Authority.** The answer carries the authority of the governance in
  force and no more. Advice on selection carries none: neither a score nor
  an interview answer puts anything in force.
- **Outcome and failure.** The asker knows what applies, or is told that it
  could not be resolved and why. "Not established" is a legitimate answer.
  A conflict that cannot be resolved is surfaced for judgement
  (**Decided**). How several contexts combine is
  [open](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-29 | Contextual guidance request | Any participant → Charter domain | Query | "What applies to this work, here, now?" |
| X-16 | Applicable guidance | Charter domain → whoever asked | Query: the answer | What applies, with its source and its force. |
| X-19 | Resolution diagnostics | Charter domain → whoever asked; offering authors | Notification | Why guidance resolved as it did, or could not be resolved. |
| X-42 | Selection advice request | Whoever selects ways of working → Charter domain | Query | "Which ways of working suit this context?", when a Charter is established or during work. |
| X-36 | Interview definition | Charter domain → whoever selects; a facilitator | Query: the answer | The questions relevant to establishing a Charter here, with permitted answers, defaults and unanswered states. |
| X-43 | Preference answers | The person whose preferences they are → Charter domain | Query: an answer supplied by its owner | Answers to an interview, each with its provenance. Unanswered stays unanswered. |
| X-37 | Candidate Charter | Charter domain → whoever selects | Query: the answer, as advice | A proposed selection with rationale, alternatives, conflicts and what it would bring into force. Inspectable, not in force. |
| X-38 | Approach recommendation | Charter domain → whoever selects during work | Query: the answer, as advice | Which applicable approaches suit the situation, and why, with trade-offs. |
| X-39 | Tension explanation | Charter domain → whoever selects or activates | Notification, or part of X-37 and X-38 | Where selected elements compete, support or exclude one another, and what each choice would cost. |

### 3. Changing what applies while work is under way

- **Purpose.** Keeps work under the expectations that apply now, while
  letting what applied earlier still be known.
- **Responsible.** Whoever holds authority over the governance in force
  decides. Charter makes the change known. Coordination and performers take
  it up.
- **Meaning.** Selecting puts nothing in force; activating does
  ([offering, selection and activation](./charter-domain.md#offering-selection-and-activation)).
  A governance change is a fact about a decision already made. A revised
  definition is a different thing: changing applicable governance is not the
  same as changing the course of work already in progress.
- **Authority.** Selection, activation and declaration are authorised
  decisions. Revisions and notices carry none.
- **Outcome and failure.** Governance is live. Neither universal pinning of
  a revision nor universal immediate adoption is assumed. What work under
  way does when expectations change is on
  [contextual governance](./contextual-governance.md#when-expectations-change-during-work);
  whether a recipe binds work that follows it is
  [open](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-44 | Charter selection decision | Whoever may establish the Charter → Charter domain | Command: authorised decision | Ways of working are selected from the offering and identified as a Charter. Puts nothing in force. |
| X-30 | Change to governance in force | Whoever holds authority over it → Charter domain | Command: authorised decision | Governance is activated or changed. |
| X-45 | Value or creed declaration | Whoever may declare them → Charter domain | Command: authorised decision | Values and creeds that inform selection were declared or changed. Who may declare is not settled. |
| X-31 | Offering revision | Offering authors → Charter domain | Fact | What could be selected has changed. |
| X-46 | Offering annotation | Offering authors or assessors → Charter domain | Fact | An impact assessment, or a relationship between offering elements, changed. May be a form of X-31. |
| X-17 | Definition revision | Charter domain → operational coordination; users of the offering | Fact | A reusable definition, such as a Mission Type, has changed. |
| X-18 | Governance change | Charter domain → operational coordination; performers; operational awareness | Fact | The governance in force has changed. |
| X-40 | Reassessment notice | Charter domain → whoever selected or activated; the authority holder | Notification | A relevant change may make a selection or activation unsuitable. A request for attention. |

### 4. Requesting work and reporting what happened

- **Purpose.** Gets work done by participants, and returns an account of it
  that coordination can weigh.
- **Responsible.** Operational coordination states the
  [Work Package](./work-packages-and-execution.md#work-package) and
  allocates or offers it. The performer does the work within its capability
  and authority, decides how, and says attributably what happened.
- **Meaning.** Allocation is not execution. An outcome is evidence: it does
  not by itself change where the work stands. A
  [Contribution](./work-packages-and-execution.md#contribution-and-disposition)
  is what was produced; producing it does not establish its acceptance.
- **Authority.** An allocation rests on an authorised decision. Reports
  carry none. Autonomy is not authority.
- **Outcome and failure.** Coordination decides what follows. A check that
  fails is a result, not a breakdown of the means of working. Nothing has to
  be held idle while work is pending. A deviation reported honestly meets a
  [proportionate response](./charter-domain.md#proportionate-enforcement).
  A guard that requires a consequence need not prescribe how it is met.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-08 | Allocation | Operational coordination → performer | Command: request to perform work, resting on an authorised decision | This intended work is now yours to see done. It may also be offered and taken up. No universal cardinality. |
| X-51 | Allocation taken on or declined | Performer → operational coordination | Fact | The performer takes the work on, or says explicitly that it does not or cannot. |
| X-09 | Execution request | Operational coordination → performer | Command: request to perform work | A request for delegated work within a Work Package. |
| X-20 | Execution outcome | Performer → operational coordination; operational awareness | Fact | How an attempt ended: finished as reported, unsuccessful or given up, with origin and attribution. |
| X-21 | Contribution | Performer → work context; operational coordination | Fact, with a reference to what was produced | An identifiable result, handed into custody. |
| X-22 | Observation or finding | Performer → operational coordination; operational awareness | Fact | Something noticed or established while working. A finding does not authorise a change of Objective. |
| X-41 | Deviation account | Performer → operational awareness; whoever enforces; Charter domain where reassessment needs it | Fact, with the performer's reason | The performer departed from expected or preferred conduct, and says how and why. |
| X-47 | External verification evidence | An external actor or check → operational awareness; whoever enforces | Fact | Evidence that a practice was or was not met outside the deliverable ([external controls](./charter-domain.md#external-controls)). |
| X-48 | Enforcement response | Whoever realises a guard or reviews → the performer; operational awareness | Varies: advice is a notification, a request for justification a query, a referral X-10 | The response to a deviation, from no intervention to blocking. |

### 5. Referring a decision

- **Purpose.** Brings a decision to someone entitled to make it, when the
  party doing or coordinating the work may not decide.
- **Responsible.** Whoever reaches the limit of its authority refers. The
  organisational domain makes the holder known and does not decide. The
  holder decides
  ([decision authority](./organisational-domain.md#decision-authority)).
- **Meaning.** A referral decides nothing, and a pending referral is not
  approval. Asking who may decide is a request for information; referring is
  a request for authorisation. A decision holds within its scope and for the
  case referred.
- **Authority.** That of the holder, established by the organisational
  domain. Not established by transport, by technical permission or by an
  actor label supplied by the caller (**Decided**). Assistance is not a
  transfer of authority.
- **Outcome and failure.** The decision returns with its provenance, and
  work is adapted within its scope. A request for a decision carries enough
  to choose: the intended guarantee, the authority required, the
  alternatives and their consequences
  ([assurance](../assurance.md)). What may continue while a referral waits,
  or when it is never answered, is
  [open](../../plans/open-decisions.md#refusal-lapse-and-concurrent-attempts).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-52 | Who may decide | Any participant → organisational domain, and back | Query | "Who holds the authority this decision needs, and does my delegation cover it?" The answer is a holder with scope, no one, or not established. |
| X-12 | Responsibility allocation | Organisational domain → coordination; performers | Command: authorised decision | Who is responsible or accountable for a concern. |
| X-13 | Authority change | Organisational domain → every participant that relies on it | Fact | Who may decide something has changed. A rule that names a kind of authority still names it. |
| X-14 | Delegation decision | An authority holder → the delegate; coordination | Command: authorised decision | Stated decision rights are entrusted within stated limits. |
| X-32 | Change in organisational responsibility | The organisation itself → organisational domain | Fact | The real allocation of responsibility changed. |
| X-10 | Referral for a decision | Any participant, usually through operational coordination → authority holder | Command: request for a decision | A decision is needed that the sender may not make, with what is needed to make it. |
| X-15 | Decision given | Authority holder → whoever referred; operational coordination | Command: authorised decision | This is decided, by this person, within this scope. |
| X-34 | Authorised intervention | Authority holder → operational coordination | Command: authorised decision | Someone entitled changes the course of an Undertaking. It may come unasked. |
| X-49 | Exception decision | Authority holder → the performer; operational coordination; Charter domain for provenance | Command: authorised decision | An authorised, bounded departure from an expectation ([exceptions and failure](./contextual-governance.md#exceptions-and-failure)). |
| X-50 | Investigation required by a guard | Whoever realises a guard → whoever may establish an Undertaking | Command: request for a decision | A condition, such as sustained degradation, calls for an investigation. It establishes nothing by itself. |

### 6. Accepting results and assessing fulfilment

- **Purpose.** Settles what becomes of each contribution, and tells those
  who established the Undertaking what it produced.
- **Responsible.** Whoever may accept decides the disposition. Strategic
  coordination relates outcomes to the Objective. Who accepts when one actor
  performs and accepts, and who assesses fulfilment, are
  [open](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result).
- **Meaning.** Acceptance, incorporation and fulfilment are three
  statements, and none implies the next. The end of an arrangement is not
  the end of the Undertaking, and neither is its fulfilment. An Undertaking
  can end unfulfilled. An investigation can fulfil its Objective by showing
  that the contemplated course is unsuitable.
- **Authority.** Acceptance and fulfilment may rest on mechanical
  evaluation, on authorised judgement, or on both; the row says which. A
  returned outcome commits no one to further work.
- **Outcome and failure.** A contribution not accepted leads to a further
  attempt, a changed Work Package or abandonment; which is a decision, not a
  rule ([endings and what follows](./work-packages-and-execution.md#endings-and-what-follows)).
  A record of acceptance does not establish that the contribution is still
  present in the current result
  ([historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability)).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-53 | Contribution accepted or not accepted | Whoever may accept → operational coordination; the performer | Command: authorised decision, or a fact where it follows from stated conditions | The contribution is judged acceptable, or not, with the reason. Not incorporation. |
| X-54 | Contribution incorporated | Whoever incorporates → operational coordination; work context | Fact | The contribution has been brought to its target. Not permission to retire what produced it. |
| X-06 | Outcome of an arrangement | Operational coordination → strategic coordination; a Work Package it served | Fact | A coordination arrangement, such as a Mission, ended, with what it produced. Evidence for whoever it served. |
| X-07 | Fulfilment assessment | Not settled → requester; strategic coordination | Fact or authorised decision, as for X-53 | A judgement of whether the Undertaking reached its Objective. It may come later than the ending. |
| X-35 | Realised effect; changed constraint | The world outside → strategic coordination | Fact | What the results actually changed, or a change in what limits the options. No producer is identified. |

### 7. Making work intelligible and asking for attention

- **Purpose.** Lets people see what is happening and where they are needed,
  in their own terms.
- **Responsible.** Operational awareness. It decides nothing and weighs
  nothing.
- **Meaning.** Everything going out is derived from what happened and is
  never a competing authority for it. An answer about the present must not
  claim continuing validity or availability it cannot support
  (**Decided**). A decision found in the history is not thereby still
  applicable.
- **Authority.** None. Who needs to know, and who can act, follows from what
  the organisational domain establishes.
- **Outcome and failure.** The recipient chooses what to do. A reader
  should be able to tell that an answer is stale or partial. What the
  history may be relied on for is
  [open](../../plans/open-decisions.md#what-operational-history-is-authoritative-for).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-04 | Change in where work stands | Operational coordination → operational awareness; strategic coordination | Fact | A Work Package, or the coordination of an Undertaking, moved or was refused a move, and the move was established as legitimate. |
| X-05 | Impediment | Operational coordination → operational awareness; whoever can remove it | Fact, told as a notification | Something prevents progress. |
| X-26 | Readout | Operational awareness → people and programs; strategic coordination | Query: the answer, or a notification when unasked | "Where does this stand now?", answered in the asker's terms. A derived view. |
| X-55 | Account of what happened | Whoever keeps the history → any participant | Query | "What happened to this work, and what was decided, by whom?" |
| X-27 | Relevant notification | Operational awareness → whoever it concerns | Notification | Something happened that this participant may need to know. |
| X-28 | Attention request | Operational awareness → someone able to act | Notification | Something appears to need attention. Not a request for a decision. |

### 8. Providing what the work needs

- **Purpose.** Lets those doing and coordinating work obtain the
  information and resources it needs, and learn what the work has produced
  or changed.
- **Responsible.** Work context provides what is asked for, or says that it
  cannot.
- **Meaning.** Information is not instruction. Availability and change are
  facts. A destination that is missing or cannot be reached is reported
  differently from one that is empty.
- **Authority.** None. When a need cannot be met, operational coordination
  decides what follows.
- **Outcome and failure.** The work has what it needs, or its coordinator
  knows that it does not. The participant decides what use to make of what
  it is given.

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-11 | Resource requirement | Operational coordination or a performer → work context | Query, or a request to perform work where something must be provided | The work needs this information or resource. |
| X-24 | Contextual information | Work context → whoever asked; any participant | Query: the answer | The information the work needs. |
| X-23 | Resource availability | Work context → operational coordination; performers | Fact | A needed thing is, is not, or is no longer available. |
| X-25 | Artefact change | Work context → operational coordination; operational awareness | Fact | Something was created or changed. |

### 9. Keeping, depending on and retiring contributions

- **Purpose.** Keeps what work produced available to those who have
  established a need for it, and lets what is no longer needed be retired
  safely.
- **Responsible.** Operational coordination establishes, changes and
  discharges a [dependency](./work-packages-and-execution.md#dependencies).
  Whoever holds custody keeps what is depended on available, or says that it
  cannot, and carries out retirement. Custody is seated in work context
  (**Candidate**).
- **Meaning.** An established dependency is preserved until it is
  discharged, transferred, substituted or otherwise resolved (**Decided**).
  A need that was never established is not protected. Incorporation is not
  permission to retire, and retirement does not extinguish a dependency.
- **Authority.** Retirement and deletion need an authorised decision, and
  the authority is not the same as the authority to accept
  ([retirement and deletion](./placement-and-lifetimes.md#retirement-and-deletion)).
  Stating a need gives no authority over the thing needed.
- **Outcome and failure.** Retirement is refused, with its reason, while an
  established need is outstanding (X-60). Otherwise it is carried out and
  reported, so that a dependant can find out. A loss of availability is told
  to those who depend on it (X-23). Who keeps a dependency available is
  [open](../../plans/open-decisions.md#who-keeps-an-established-dependency-available).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-56 | Dependency established, changed or discharged | Operational coordination → whoever holds custody | Fact | This work needs that contribution, decision or condition, until this is so; or no longer needs it. |
| X-57 | Retirement or deletion asked | Whoever may authorise it → whoever holds custody | Command: authorised decision | Take this resource out of use, or destroy it. |
| X-58 | Retirement or deletion reported | Whoever holds custody → operational coordination; dependants; operational awareness | Fact | The resource is out of use, or gone. What it held is, or is not, preserved elsewhere. |

### 10. Interrupting, refusing and recovering

- **Purpose.** Keeps work and operations intelligible when they do not run
  to their end.
- **Responsible.** The performer leaves an interrupted attempt intelligible,
  or refuses explicitly. The party performing an operation tells
  accomplished effects from outstanding obligations, and refuses instead of
  claiming success. Operational coordination decides what becomes of the
  Work Package (resume, reassign, change, abandon) and holds what is
  outstanding.
- **Meaning.** An interruption ends an
  [attempt](./work-packages-and-execution.md#execution-attempt), not the
  Work Package. A refusal means that no attempt began or that the operation
  did not proceed, and it does not imply that earlier effects are undone.
  Partial success is neither success nor failure.
- **Authority.** Reports carry none. A conflict that needs judgement is
  referred to whoever may decide (X-10).
- **Outcome and failure.** What happened, what remains and what may follow
  can be told. Recovery does not silently duplicate, overwrite or reverse
  independent work (**Decided**;
  [partial success, reconciliation and recovery](./placement-and-lifetimes.md#partial-success-reconciliation-and-recovery)).
  An interrupted performer may be unable to report. Who then establishes the
  interruption, and what follows silence, are
  [open](../../plans/open-decisions.md#refusal-lapse-and-concurrent-attempts).

| Id | Exchange | From → to | Kind | Meaning |
|---|---|---|---|---|
| X-59 | Attempt started; attempt interrupted | The performer, or whoever notices → operational coordination | Fact | An occasion of performing this Work Package began, or stopped before it finished. Light work may report neither. |
| X-60 | Refusal | A performer, a custodian or the party performing an operation → whoever asked | Fact | It was not done, why, and what may follow. |
| X-61 | Partial success | The party performing an operation → operational coordination; operational awareness | Fact | These effects are accomplished and these obligations are outstanding, for each destination. |

### Notes on the rows

- **Merged.** X-33 (escalation request) is X-10: they were one exchange
  seen from two sides.
- **Renamed, same row.** X-02 was "commissioning decision", X-04
  "progression fact", X-06 "Mission outcome", X-08 "assignment" and X-15
  "escalation decision".
- **Added.** X-51 to X-61 cover exchanges that earlier had no row.
- **Not a row.** A change in something the work relies on, other than a
  loss of availability, has no identified producer and no row.

## Sources

- [Disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decisions 1 to 4 and sections 3.1 to 3.4, the source of
  the **Decided** marks on this page, with the
  [baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  for the Undertaking. The decisions are recorded in
  [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md).
- [Commission and design handover of 7 December 2026](../../context/architect-direction-2026-12-07-operation-cartography.md),
  whose section 8 first listed the exchanges, and the
  [clarification](../../context/architect-direction-2026-12-07-cartography-clarification.md)
  of the same day, which separates semantic contracts from their technical
  representations.
- [Commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md),
  for the Charter exchanges X-36 to X-50.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
  for the invariants and journeys the contracts draw on.
- Historical record, as written:
  [interaction semantics](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/interaction-semantics.md)
  (the first eight interactions, aspect by aspect),
  [Charter's collaboration contracts](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/charter-collaboration.md),
  the
  [capability and collaboration views](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/untangled-kitty/capability-and-collaboration-views.md)
  (the candidate interactions folded into these rows) and
  [the questions put on 7 December](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/questions.md).
  The earlier text of this page is at [revision `173498b`](https://github.com/spec-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/collaboration-catalogue.md).
