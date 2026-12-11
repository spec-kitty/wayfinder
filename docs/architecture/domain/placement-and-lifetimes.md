---
title: Placement, custody and recovery
description: Placement roles, co-located and separated arrangements, custody and continued availability, retirement and deletion, and recovery after partial success.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, placement, custody, lifetimes, recovery, retirement, intended-architecture]
audience:
  - profile: architect
    guidance_text: Decision 4 and sections 3.1 and 3.2 of your disposition, written in. The seating of custody in work context is Decided in the Clear Deck disposition, section 2.3.
  - profile: kitty-maintainer
    guidance_text: Target, Contribution and Coordination are roles a destination plays, not branches, stores or services. Nothing here assesses an existing repository.
  - profile: software-engineer
    guidance_text: No transaction mechanism, relocation automation or reconciliation process is prescribed. What an arrangement cannot guarantee is said, not hidden.
  - profile: innocent-bystander
    guidance_text: Where work is done, where it ends up and where the paperwork is kept are three questions. Each of the things involved can end at a different time.
related:
  - architecture/domain
  - architecture/domain/work-context
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/guarantees
  - architecture/domain/organisational-domain
  - architecture/domain/operational-coordination
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/untangled-kitty-acceptance-material-2026-12-11
---

# Placement, custody and recovery

*View: domain decomposition.*

Where work is performed, where incorporated work belongs and where the
records of coordination are kept are three roles, not three places. What
work produces is held by someone, and others may come to depend on it.
The Undertaking, the environment, the contribution and the dependencies
on it may each end at a different time. An operation that touches more
than one place can succeed in one and fail in another.

This page states what has to stay true through all of that. Statements
are marked **Decided** or **Candidate** as the
[hub](./README.md#standing-of-statements) defines. Nothing here is an
entity, a store, a service or a lifecycle.

## Placement roles

**Decided.** Three logical destination roles are distinguished. They are
independent of physical placement, execution topology and storage
mechanism
([disposition, Decision 4](../../context/architect-disposition-2026-12-11-hidden-treasure.md)).

| Role | What it is |
|---|---|
| **Target destination** | Where incorporated work belongs. |
| **Contribution destination** | Where allocated work is performed or recorded. |
| **Coordination destination** | Where coordination information is maintained. |

The roles need not correspond to separate repositories, branches,
workspaces or storage systems. One destination can play all three.

```mermaid
flowchart LR
    subgraph CO["Co-located: one place plays every role"]
        N["One notebook, one shared folder<br/>or one branch"]
    end
    subgraph SE["Separated: the roles are distributed"]
        T["Target: the published manual"]
        C["Contribution: an editor's working copy"]
        K["Coordination: the editorial schedule"]
        C -->|"incorporated into"| T
        K -.->|"refers to"| C
        K -.->|"refers to"| T
    end
```

*Two arrangements of the same three roles. A box is a role that a
destination plays, not a store or a service.*

What follows from their being roles:

- **A role is relative to an incorporation.** A destination can be the
  target of one incorporation and the contribution destination of a
  later one. Work with nothing to incorporate, such as research that
  informs a choice, may have no target at all.
- **Three questions vary independently.** Who works where, and how many
  at once, is execution topology. Which destination plays which role is
  placement. What kind of thing a destination is, is the storage
  mechanism. None is derived from another. Separate sessions do not
  require separate destinations.
- **No storage arrangement is assumed.** Coordination does not
  presuppose version control, and coordination records need not sit
  beside the product. No fourth role and no store dedicated to one role
  is assumed.
- **Finding is not authority.** Being able to locate or reach a
  destination does not entitle anyone to write to it, incorporate into
  it or retire it (I-07).
- **Logical associations survive placement.** A contribution can be
  related to its Undertaking, and a coordination record to the work it
  describes, wherever each is kept (D-15). **Candidate:** where several
  Undertakings keep records in one place, it can be established which
  records are whose.

## Co-located and separated arrangements

**Decided.** Both arrangements are supported, each subject to its own
operational conditions and the guarantees that apply. Neither establishes
universal atomicity.

| | Co-located | Separated |
|---|---|---|
| What it may offer | Atomic persistence of certain changes: a result and its record kept in one act | Review clarity, independent lifetimes, operational flexibility |
| What it costs | Coordination bookkeeping sits in the way of reviewing the result (D-19); the record shares the lifetime of the product | No single act covers both places, so partial success is an ordinary event |
| What it never gives | Atomicity for every change, or across everything an operation touches | Atomicity across destinations |

What a given arrangement guarantees is said, and so is what it cannot
detect or protect (D-16). A guarantee that holds only when a result and
its record are kept in one act is a guarantee of that arrangement, not
of the domain.

**Decided.** The default placement arrangement is a separate product
decision; it is on the
[worklist](../../plans/open-decisions.md#the-default-placement-of-coordination-records).
No automated relocation mechanism, speculative migration lifecycle or
universal search of historical locations is implied.

Where a tool resolves placement, changing it is the user's act, where it
is supported. What the user can then rely on:

- the configured destinations are respected and can be seen;
- existing references resolve when the user has arranged the artefacts
  correctly, and not otherwise;
- a missing or inaccessible destination is reported distinctly from an
  empty one, in terms the user can act on;
- a second set of records taken as authoritative is not silently started
  somewhere else when the expected ones cannot be found.

For existing software products, supported upgrade, integrity and recovery
guarantees stay binding through any change of placement
([existing supported guarantees](./guarantees.md#existing-supported-guarantees)).

## Custody and continued availability

**Custody** is holding a contribution or a result so that it stays
identifiable, intelligible and available, whatever becomes of the
environment that produced it (D-06). Custody is a responsibility of
whoever holds the thing. It is not ownership of the work, authority to
accept it or authority to retire it.

**Decided.** Custody and continued availability of contributions and
results, and the preservation of established dependencies, have an
explicit place in the architecture
([disposition, 3.1](../../context/architect-disposition-2026-12-11-hidden-treasure.md)).
Custody remains seated within the [work context](./work-context.md)
concern (**Decided**,
[disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.3); see [who is concerned with what](#who-is-concerned-with-what).

### Seven questions, none answered by another

**Decided.** Completion, acceptance, incorporation, persistence,
publication, retirement and continued dependency are kept apart. None is
inferred solely from another.

| Question | What is asked |
|---|---|
| Completion | Has the work been carried out, as far as whoever performed it can say? |
| Acceptance | Has someone entitled to do so judged the contribution acceptable? |
| Incorporation | Is it now part of where it belongs? |
| Persistence | Is it kept so that it survives its environment? |
| Publication | Has it been made available to those outside the work? |
| Retirement | Have the resources it was made with or in been taken out of use? |
| Continued dependency | Does anyone still need it, and is that need met? |

This is a list of questions, not a sequence. Completed work may be
unaccepted, an accepted contribution unincorporated, an incorporated one
unpublished, and a retired environment still depended on. Several
answers may legitimately be established by one action; keeping the
questions apart does not require a separate act for each. Incorporation
is not the end of every contribution: one finding of two that contradict
each other, or a proposal that was acceptable and not chosen, is never
incorporated. Acceptance and the other disposition decisions are on
[Work Packages and execution](./work-packages-and-execution.md#contribution-and-disposition).

### Things that end separately

Things end at different times because they stand in different
relationships. The ending or retirement of one does not justify the
retirement of another:

- an Undertaking may end, fulfilled or not, while its contributions and
  others' dependencies on them remain;
- an environment may be removed without ending the work, the
  contribution or what others need from it;
- a contribution keeps its identity and provenance apart from its
  environment;
- evidence stays true as history and may stop applying
  ([historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability));
- a dependency is not discharged by the producer finishing or by a
  resource being retired (I-05).

The list is a caution, not a model of five lifetimes. The research that
suggested it found cases it does not fit.

### Established dependencies

**Decided.** Established dependencies are preserved until they are
discharged, transferred, substituted or otherwise legitimately resolved.
The guarantee is stated in full as
[continued availability](./guarantees.md#continued-availability).

- **The dependency is what is protected, not the resource.** The question
  is whether the need stays adequately met. A copy, a transfer, a
  reproduction or an equivalent may meet it. Keeping every original
  resource indefinitely is not what is asked.
- **A dependency has to be established to be protected.** It has an
  identifiable dependent, an identifiable provider or responsible party,
  an intelligible description of what must remain available, and
  conditions under which it is satisfied, transferred, substituted or
  discharged (**Decided**,
  [disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
  section 2.4). A need that was never established is not protected,
  because the party retiring a resource cannot honour a need it cannot
  see. No universal registry, declaration ceremony or indefinite
  retention is asked for.
- **Pursuing an Undertaking is not maintaining all it depends on.**
  Responsibility for the one does not automatically imply responsibility
  for the other (**Decided**, the same section).
- **A dependency can be changed.** It is withdrawn by the dependent,
  moved to a substitute, or renegotiated between the dependent and the
  custodian. Whether a substitute is adequate is the dependent's
  judgement, or that of whoever may decide for it.
- **Dependencies may cross Undertakings.** A contribution may be needed
  by work its producer knows nothing about. That is the case the
  establishing is for.

Establishing, changing and discharging a dependency is described with
[dependencies](./work-packages-and-execution.md#dependencies). A
retirement that would extinguish an established dependency is refused, or
the dependency is resolved first
([continued availability](./guarantees.md#continued-availability)). Who
the provider is in a given arrangement, and who is told, is
[left to solution design](../../plans/open-decisions.md#who-keeps-an-established-dependency-available).

## Retirement and deletion

**Retirement** is taking a resource out of use. **Deletion** is
destroying it. Deletion cannot be undone, so the care owed follows what
cannot be reversed, not the size of the thing.

**Decided.** Safe retirement and deletion have an explicit place in the
architecture. What safe means here is **Candidate**:

- **Look first.** Outstanding established dependencies are considered
  before a resource is retired. Preservation or transfer can satisfy
  them without keeping the original.
- **Refuse or refer when an obligation is outstanding.** An unresolved
  preservation obligation prevents unsafe retirement. Where retirement
  is a person's act, that means the custodian says what is outstanding
  and does not proceed on its own authority.
- **Authority to retire is its own authority.** Accepting or
  incorporating a contribution gives no permission to retire what it was
  made in (I-04). Ending an Undertaking does not authorise destructive
  clean-up. Who may authorise retirement is a matter of
  [decision authority](./organisational-domain.md#decision-authority).
- **Report it.** Retirement is reported so that a dependent can find
  out. A dependent can tell that something is temporarily unavailable
  from its being gone for good.
- **Retiring while work continues is legitimate.** A resource may be
  retired while its Undertaking continues elsewhere. Retention is not
  the safe default: what is kept without need has to be found, protected
  and explained later.

What governance expects to be preserved, and for how long, is set by the
[contexts that govern the work](./contextual-governance.md#contexts-that-govern-work).

## Partial success, reconciliation and recovery

**Decided.** Partial success is intelligible and recoverable within the
supported operational context. Accomplished effects are distinguished
from outstanding obligations. Recovery does not silently duplicate,
overwrite or reverse independent work. Partial success and outstanding
obligations should remain intelligible and discoverable without depending
exclusively on the continued availability of the actor that performed the
work ([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 4).

The plain case: a contribution is kept, and the coordination update that
should accompany it fails. Two roles, one operation, half done. In a
non-software form: the committee's minutes are filed and the action list
is not updated. A second case: an incorporation is interrupted while
someone else changes the same ground.

What the party performing the operation owes:

- **An honest outcome.** What was accomplished and what was not can be
  told apart. Partial success is not reported as success.
- **Outstanding obligations, named.** Participants can establish what
  remains to be done, and by whom it is held.
- **No silent effects.** A retry does not duplicate or overwrite
  independently produced work. Recovery does not destroy a useful
  contribution or reverse someone else's change (I-08).
- **Refusal instead of pretence.** An operation may refuse to continue.
  It says why, and it does not claim a recovery it did not achieve.
- **Judgement goes to someone who may judge.** Where putting things
  right needs a decision, the conflict or the uncertainty is surfaced,
  not settled automatically.

Recoverable means that intelligible options remain: resume, compensate,
abandon or pursue another course (D-09). None is the default, and
restoration is not promised. No distributed transaction, compensating
workflow or background reconciliation process is prescribed.

Concurrent change during incorporation is a limit of consistency, not a
gap in the model. Whether a destination can detect a second writer
depends on the arrangement, and the guarantee is stated relative to it:
[protection against silent overwrite](./guarantees.md#protection-against-silent-overwrite).

The interruption or refusal of *work* is a different matter from the
interruption of an *operation* on results or records. The first is on
[Work Packages and execution](./work-packages-and-execution.md#endings-and-what-follows).
A record that says done while the result no longer holds the
contribution is the subject of
[historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability).
Scenarios 8 and 9 on the [scenario page](./scenarios.md) walk through a
retirement and a partial success; the journeys are UJ-07, UJ-08, UJ-09,
UJ-16 and UJ-17.

## Who is concerned with what

No domain, component or service is added for these concerns. **Decided**
([disposition of Operation Clear Deck](../../context/architect-disposition-2026-12-11-clear-deck.md),
section 2.3): custody remains seated within the work context, and custody
of contributions and results is distinct from the recording and
preservation of operational facts. The two are distinct logical
responsibilities; they need not be separate domains, bounded contexts,
deployed services or storage mechanisms, and their more precise allocation
is a matter for solution design. The other placements in the table are
**Candidate**.

| Concern | Domain relationships |
|---|---|
| Custody and continued availability | [Work context](./work-context.md) holds what exists, where, in whose custody and whether it is still available, with identity and provenance independent of the producing environment. Collaborative execution hands a contribution into custody. Operational awareness makes its availability intelligible. |
| Preservation of established dependencies | An established dependency names its dependent and its provider or responsible party (**Decided**). Candidate: the dependent states and withdraws the need, and operational coordination keeps track of the dependencies of an Undertaking; who the provider is in a given arrangement is [left to solution design](../../plans/open-decisions.md#who-keeps-an-established-dependency-available). Work context keeps what is depended on available, or says that it cannot. |
| Incorporation | Whose act it is, is [open](../../plans/open-decisions.md#a-home-for-custody-of-results-and-the-operational-record). |
| Retirement and deletion | Whoever holds custody carries it out. The organisational domain says who may authorise it. Charter and other governance say what preservation is expected. Operational coordination says whether dependencies are outstanding. |
| Recovery of an operation; reconciliation | The party performing the operation distinguishes accomplished effects from outstanding obligations and refuses instead of claiming success. Work context can say what each destination now holds. Operational coordination holds the outstanding obligations. Where judgement is needed, the organisational domain says who may decide. Operational awareness shows the situation. |
| Resolving which destination plays which role | Work context, within the placement the user configured. |

One consequence: work context becomes the concern that outlives
coordination arrangements and execution environments, and its name says
less than that. How custody and the operational record are allocated more
precisely is
[left to solution design](../../plans/open-decisions.md#a-home-for-custody-of-results-and-the-operational-record).
The exchanges these relationships imply are listed on the
[collaboration view](./collaboration-catalogue.md#principal-interactions),
under keeping, depending on and retiring contributions, and under
interrupting, refusing and recovering.

## Sources

- [Architectural disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decision 4 and sections 3.1 and 3.2, recorded in
  [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md).
- [Reconciliation direction](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  of 11 December 2026: the seven things kept apart; roles that may
  coincide or be distributed.
- [First commission](../../context/architect-direction-2026-12-11-untangled-kitty.md)
  and [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
  of 11 December 2026: user-managed placement reconfiguration; lifetimes
  that end separately; what is not prescribed for partial success.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md):
  the relationships diagram (its "Allocated work" is drawn here as Work
  Package); D-02, D-06, D-08 to D-10, D-15 to D-17, D-19; I-04, I-05,
  I-07, I-08; journeys UJ-04, UJ-07 to UJ-09, UJ-11, UJ-13, UJ-14,
  UJ-16 and UJ-17 with their criteria.
- How this page was reconciled, the earlier text
  ([revision `173498b`](https://github.com/spec-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/placement-and-lifetimes.md))
  and the research behind it (Switchyard, Independent Lives, Hidden
  Treasure):
  [Operation Clear Deck](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md).
