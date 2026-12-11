---
title: Open decisions
description: The consequential architectural decisions still open, each with alternatives and a recommendation where one is justified, and what is left to solution design.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Plan
kind: Planning
tags: [decisions, questions, proposal]
related:
  - adr/0001-architectural-authority-and-knowledge-lifecycle
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - adr/0005-problem-space-direction-and-authority-over-meanings
  - context/architect-disposition-2026-12-11-hidden-treasure
  - context/architect-direction-2026-12-11-clear-deck
sidebar:
  order: 2
---

# Open decisions

*Plan.*

The consequential architectural decisions that are still open. This is the
one worklist. Each entry says what has to be decided, why it matters, the
credible alternatives and what depends on it. A line beginning
**Recommendation** is a recommendation of the reconciliation and nothing
more: approval belongs to the Architect
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)).

What is decided is not repeated as a question. Each entry links the
architecture page that states the direction it builds on, and holds only
what that direction leaves open.

The first five decisions shape the solution architecture as a whole: a
design begun without them would have to assume an answer. The other eight
can be taken with the design they belong to. A last list names design
choices that need no architectural decision first. No open decision holds
up remediation or release work.

The earlier question registers are closed. Where each of their entries
went is in the [sources](#sources).

## Needs the Architect's judgement before solution design

### Who answers for an Undertaking and who accepts a result

**Decided:** the distinctions, and that a label supplied by a caller does
not establish authority, are on
[who answers, who decides, who acts](../architecture/domain/organisational-domain.md#who-answers-who-decides-who-acts).

**Decision required.** Whether the architecture states a default for four
things when governance is silent: who answers for an Undertaking as a
whole; whether delegating coordination or work moves that; who may accept
a result, including the performer's own; and who establishes fulfilment.

**Why it matters.** Every statement that a matter "is referred to
legitimate decision authority" needs someone to refer it to. Hidden
Treasure found every approver and acceptor to be an asserted name.

**Alternatives.**

- *A default rule.* Whoever establishes an Undertaking answers for it
  until an authorised transfer. Delegation does not move answerability.
  Acceptance is the requester's unless governance places it elsewhere.
  Where no one can be identified the answer is "not established", and that
  is surfaced. Every referral gets an addressee.
- *The organisational domain alone.* Coordination stays light. Work
  invoked directly, with no organisation described, has no answer.
- *Governance in each context, with no default.* Proportionate. The
  commonest case, a context that says nothing, is left unanswered.

**Recommendation.** The default rule, as a rule of meaning that any
context's governance may override. It requires no record and no approval
step. The pages state it as Candidate.

**Depends on it.** Who may amend or establish an Undertaking; who
establishes each ending of work; delegated fulfilment;
[what an assurance claim establishes](#what-an-assurance-claim-establishes);
the addressee of the referral and termination journeys (UJ-10, UJ-11).

Sources: UK-57, UK-65, UK-14, UK-31, UK-35, UK-58, UK-04; DA-08, DA-10;
Hidden Treasure F-08.

### A home for custody of results and the operational record

**Current Candidate.** By the Architect's answer of 11 December 2026,
custody of contributions and results, continued availability, preservation
of dependencies, retirement, deletion and recovery are seated in the
existing [work context](../architecture/domain/work-context.md) concern,
with relationships to coordination, organisation, execution and awareness.
"No domain is added." The semantics are on
[custody and continued availability](../architecture/domain/placement-and-lifetimes.md#custody-and-continued-availability).

**Decision required.** Whether that seat is kept, or the decomposition
names two further concerns: custody of results and the operational record.
With it: where coordination ends and performance begins, whose act
incorporation is, and what messaging means within Events.

**Why it matters.** Recorded incidents concentrate here. Results outlive
the arrangement that produced them, and a decomposition drawn by who
steers does not show it. "Events" stands for notification, durable record,
current-state answer and work dispatch, which differ in every property a
contract would state.

**Alternatives.**

- *Work context, as now.* No new name can be mistaken for a component.
  The difference in lifetime stays implicit, and work context carries
  more than its name says.
- *Two named concerns.* Custody of results: authority with whoever holds
  the destination, lifetime beyond the pursuit. Operational record:
  authority with whoever must give an account, lifetime set by governance.
  The responsibilities get a visible home. The names may be read as
  services.
- *A decomposition redrawn by purpose, authority and lifetime*, as Hidden
  Treasure's review sketches. Coherent, and the largest change.

**Recommendation.** None beyond the current Candidate. Revisit when the
first collaboration contracts for retirement and recovery are drafted.

**Depends on it.** The capability rows for retirement and recovery; the
interactions for stating a need and for learning that a contribution is
gone; the boundary between Undertakings that share a destination.

Sources: UK-67, UK-15, UK-56, UK-30, UK-69, UK-18; D-16; Hidden Treasure
F-05, F-06.

### The restated logical responsibilities

**Current Candidate.** The
[logical architecture](../architecture/logical-architecture.md#the-responsibilities)
now lists ten responsibilities, derived from the capability view.

**Decision required.** Whether the ten become the candidate baseline. The
earlier description had seven, kept as the candidate baseline by the
Architect's ruling of 29 November 2026. Two of the ten have no
predecessor (establishing intent; establishing who may decide), and one of
the seven is split.

**Why it matters.** Solution design starts from these names. "Establishing
who may decide" as a logical responsibility has to sit with the settled
point that there is no organisational service.

**Alternatives.**

- *Accept the ten as the new candidate baseline.*
- *Keep the seven, with a mapping to the capability view.* Fewer new
  names; custody and authority stay inside older responsibilities.
- *Defer to solution design.* The table stays an unendorsed restatement.

**Depends on it.** The names used by the invariants and quality
attributes; any allocation to components.

Sources: the ruling of 29 November 2026; Hidden Treasure, architectural
review; the Clear Deck review.

### Who keeps an established dependency available

**Decided** as direction: established dependencies are preserved until
discharged, transferred, substituted or otherwise legitimately resolved.
The conditions and limits, as Candidate, are on
[continued availability](../architecture/domain/guarantees.md#continued-availability).

**Decision required.** How a dependency comes to be established, who owes
its continued availability and to whom, who judges a substitute, and when
retirement is permitted.

**Why it matters.** Whoever retires a resource can honour only the needs
it can see. A guarantee with no one who owes it cannot be kept, tested or
breached.

**Alternatives.**

- *Declared needs.* A dependant, or whoever coordinates it, states the
  need. The holder honours it or renegotiates before retiring. Undeclared
  needs are unprotected, and retirement is reported so that a dependant
  can find out. Practicable everywhere. The burden falls on the dependant.
- *Self-sufficient contributions.* A result is copied out or published
  when complete, so retiring an environment never threatens it. Every
  producer pays, and it suits large or mutable results badly.
- *The holder must look.* Before removal the holder establishes that
  nothing outstanding depends on the resource. Strongest. Possible only
  where an arrangement can enumerate dependants.

**Recommendation.** Declared needs as the general meaning. "The holder
must look" is a stronger guarantee that particular arrangements provide
and name.

**Depends on it.** The semantics of
[retirement and deletion](../architecture/domain/placement-and-lifetimes.md#retirement-and-deletion);
the retirement and substitution journeys (UJ-07, UJ-09).

Sources: UK-68, UK-11, UK-13; Hidden Treasure F-02, F-03.

### How expectations from several contexts combine

**Decided:** the contexts, and that an unresolved conflict is surfaced and
not settled silently, are on
[establishing what applies](../architecture/domain/contextual-governance.md#establishing-what-applies).

**Decision required.** The rule of meaning for disagreement and
relaxation. May a narrower context relax what a wider one made binding? On
whose authority is a binding expectation waived? Do the terms of an
Undertaking bind, or only select within what wider contexts allow? Are
law, contract or a client contexts too?

**Why it matters.** A list of sources with no rule for disagreement gives
an actor nothing to act on, and an existing override cannot be judged
against anything.

**Alternatives.**

- *Layers that may tighten and not relax*, with the source recorded per
  item. Predictable, and it exists in practice. It presumes an order of
  layers and has no route for a legitimate exception.
- *Derogation by authority.* What was made binding is relaxed only by, or
  under the authority of, whoever made it binding. Two binding
  expectations that cannot both be met are "not established" and are
  referred. A preference never displaces an obligation. No hierarchy is
  needed. It requires knowing who made each expectation binding.
- *Two layers.* Standing governance, and the terms of the Undertaking,
  which select and tighten. Simple. The Undertaking is then not a source.

**Recommendation.** Derogation by authority, with tighten-only layering as
a candidate realisation where contexts are in fact layered. Governance
attaches to characteristics of the work or to a required recipe, never to
the names Mission or Governed Operation. Precise definitions of the two
names, and any governance implications, remain open with this decision.

**Depends on it.** Selecting and composing a Charter; recording a waiver
or deviation; the standing of a result produced under an arrangement that
was not permitted.

Sources: UK-23, UK-60, UK-24, UK-61, UK-27, UK-01, UK-02; DA-24, DA-26,
DA-27.

## Can wait for solution design

### What operational history is authoritative for

**Decided:** the five things about history are distinct, and a history is
not claimed to detect its own truncation universally; see
[five things about history](../architecture/domain/decisions-and-operational-history.md#five-things-about-history)
and the guarantee of
[history integrity](../architecture/domain/guarantees.md#history-integrity).
That a record prevails about the facts it holds is a Candidate, not
decided.

**Decision required.** What "authoritative" promises in each arrangement:
that the record prevails, that it suffices to reconstruct state, or that a
gap can be noticed. With it: whether any durable information is required
of all work, and what a current-state answer may claim.

**Why it matters.** With separated placement, record and contribution can
diverge in ordinary operation.

**Alternatives.**

- *Precedence only.* A record prevails over a derived view about the facts
  it holds. Absence of a record establishes nothing. Divergence is found
  by comparing with the contribution or another named witness.
- *Sufficiency where declared.* An arrangement that keeps a complete
  record states reconstruction as its own guarantee and names the witness.

**Recommendation.** Precedence as the general meaning, and sufficiency as
a named guarantee of the arrangements that provide it.

**Depends on it.** Where records are kept; the content of a state readout;
recovery design; the wording of INV-03.

Sources: UK-10, UK-19, UK-20; D-09, D-10.

### Refusal, lapse and concurrent attempts

**Decided:** see
[endings and what follows](../architecture/domain/work-packages-and-execution.md#endings-and-what-follows).

**Decision required.** What holds in five cases: an actor declines work, a
referral or an incorporation; work is dropped, or a referral is never
answered; two attempts on one Work Package overlap, or an attempt presumed
dead resumes; the work cannot be repeated; a result is not accepted.

**Why it matters.** These are the commonest paths that are not the happy
one. Agent sessions do resume after reassignment.

**Alternatives.**

- *Rules of meaning.* Silence confers nothing and leaves authority where
  it was. A decline is explicit and returns the work to whoever allocated
  it. Non-acceptance leaves the Work Package open to a further attempt.
  Overlap is safe only where the arrangement can detect prior effect, and
  each arrangement says whether it can.
- *One attempt at a time, always.* Simple, and what the existing tool is
  reported to enforce. It excludes joint work and parallel attempts.
- *Left to each arrangement or recipe.* Direct and coordinated work then
  mean different things by the same words.

**Recommendation.** Rules of meaning, written with the solution design,
because what can be detected depends on the realisation.

**Depends on it.** Interaction semantics for failure; recovery after an
interrupted incorporation; what a replaced coordinator leaves behind.

Sources: UK-36, UK-63, UK-66, UK-32, UK-60; DA-20.

### Recipes and binding governance in Charter

**Decided:** see
[Mission Types](../architecture/domain/undertakings-and-coordination.md#mission-types)
and
[evolution and applicability](../architecture/domain/charter-domain.md#evolution-and-applicability).

**Decision required.** Whether advisory recipes and binding governance are
one responsibility under one update rule, or are told apart. With it: how
Mission Type, Mission definition and Charter revisions relate, and whether
work in flight keeps the recipe revision it started with.

**Why it matters.** One rule, "applies at once", would cover both a style
hint and the step definition of running work. Recipes evolve by practice;
binding governance is adopted by an authority.

**Alternatives.**

- *One responsibility, a rule per kind.* Binding items apply at once.
  Running work stays on the recipe revision it began with until someone
  authorised moves it.
- *A separate library of coordination knowledge* that governance may
  recommend or require. Governance stays small. Two paths of distribution.
- *Everything live.* Simplest. Steps can change under running work.

**Recommendation.** One responsibility with a rule per kind. Physical
separation is left to the design.

**Depends on it.** Charter's collaboration contracts; reconstructing the
governance that applied to earlier work; the wording of INV-02.

Sources: UK-05; DA-09, DA-23; D-07; Hidden Treasure F-07.

### The default placement of coordination records

**Decided:** see
[co-located and separated arrangements](../architecture/domain/placement-and-lifetimes.md#co-located-and-separated-arrangements).
The default is a separate product decision.

**Decision required.** Which arrangement the product offers by default,
and which existing topologies stay supported.

**Why it matters.** Co-location lets one change cover a contribution and
its record. Separation gives clearer review and independent lifetimes, and
makes partial success the normal case. Either touches guarantees that are
supported today.

**Alternatives.**

- *Keep the present topologies* and document their asymmetries. No
  guarantee changes. Per-topology mechanisms keep growing.
- *Converge on two*, so that coordination is never the Target. Bounded. It
  retires a supported topology, which is a support-policy change.
- *A destination of their own for coordination records everywhere.* It
  gives up single-change atomicity and must replace what version control
  now provides as the integrity witness of the record.

**Recommendation.** None: the evidence does not choose. Name the
guarantees of incorporation first, since they are the ones at stake.

**Depends on it.** Placement resolution; the separated-records and
partial-success journeys (UJ-13, UJ-16, UJ-17); release and support
policy, which is outside this reference.

Sources: D-09; Hidden Treasure evolutionary options, section 2.

### What an assurance claim establishes

**Decided:** see
[assurance claims](../architecture/domain/organisational-domain.md#assurance-claims).
Independent review is not required everywhere.

**Decision required.** Whether decision authority and identity are
represented in the system, recorded honestly as assertions, or left to the
organisation outside it.

**Why it matters.** A record that names an approver reads as proof that
the approver acted. Today nothing supports that reading.

**Alternatives.**

- *Retain and say so.* Records name roles and a rule compares them;
  nothing verifies who acted. Free and true. The gap stays.
- *Tighten the comparison.* Closes the cheapest bypass. A proxy improved
  is still a proxy.
- *Introduce an authority model* that binds an act to a verifiable
  identity. Supplies what is absent. Built before
  [who answers](#who-answers-for-an-undertaking-and-who-accepts-a-result)
  is decided, it is a mechanism in search of a meaning.

**Recommendation.** Retain and say so now. Decide on a model after the
accountability decision.

**Depends on it.** Statements of review independence; continuity of an
authorisation across a change of content; whether authorisation integrity
becomes a numbered invariant.

Sources: DA-28, UK-62; D-08; Hidden Treasure evolutionary options,
section 4.

### Which existing guarantees are supported

**Decided:** existing supported guarantees are not silently weakened; see
[existing supported guarantees](../architecture/domain/guarantees.md#existing-supported-guarantees).

**Decision required.** Whether Wayfinder holds a short statement of the
guarantees supported today, each with who owes it, who relies on it and
the path on which it is qualified; and who ratifies such a statement.

**Why it matters.** The reference inherits a binding set that it does not
name. A successor arrangement cannot tell a guarantee from a detail of the
present one.

**Alternatives.**

- *Leave them where they are stated*, in component decision records, tests
  and refusal codes. No work. The set stays unnamed here.
- *Extract about a dozen*, in the form the component records already use.
  It could grow into a list kept for its own sake.

**Recommendation.** Extract a few, and only those an incident or a ruling
has already made consequential.

**Depends on it.** The default placement; allocating expectations to
components; how the semantic invariants and design qualities stand beside
the invariant and quality registers.

Sources: UK-18, UK-38; D-04, D-05; Hidden Treasure evolutionary options,
section 1.

### The contracts Core adapts to

**Decided:**
[ADR-0004](../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md)
stands, qualified by
[ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md)
for Events only: Core is not required to conform to an Events contract
that has not been sufficiently described. The Charter obligation stands as
written.

**Decision required.** Two things the qualification leaves open. Whether
the Charter service's design is the intended Charter contract that Core
adapts to, and where that contract is described. Who describes the
Events contract, and what makes it sufficiently described. And how
Decision 2 (authority over a meaning or contract follows domain
responsibility) sits with each component keeping authority over its own
contracts and design
([ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md),
section 7; ADR-0004, A5). ADR-0005 does not say, and this is for the
Architect.

**Why it matters.** Hidden Treasure reports that the Charter service and
the running implementation differ in many recorded, deliberate ways. Until
the contract has a stated home, "adapt to the contract" can be read two
ways, and remediation and contract work can pull apart.

**Alternatives.**

- *Take the Charter service's published contract as the intended one.*
  Nothing to decide; design proceeds. Differences are then all Core's to
  close, whether or not that was meant.
- *Decide, before the first integration relies on it, whether Charter's
  intended contract is sufficiently described and where.*
- *Decide the standing of the Charter service outright*: target contract,
  recorded design knowledge, or parallel product.

**Recommendation.** The second, taken with the choice of the first
consumer to integrate. The Events contract is described by the domain
responsible for each meaning it carries, per
[authority over meanings and contracts](../architecture/logical-architecture.md#authority-over-meanings-and-contracts).

**Depends on it.** The semantic contracts with Charter and Events; which
consumer integrates first; which copy is the record for each meaning held
more than once.

Sources: D-02, D-13, D-14; DA-16, UK-03; Hidden Treasure F-04.

### Approval in Wayfinder beyond ADR-0001

**Decision required.** Four points
[ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md)
leaves open:

- whether one entry of a register page can be approved while others stay
  candidates, and how that is marked;
- whether the Architect can delegate approval, and how the role is handed
  over;
- which pages that hold no architectural knowledge may be `active`, and
  by what act;
- whether a document status of its own would serve better than `active`
  with a stamp.

**Why it matters.** Every page of the reference is a draft. When the
Architect begins to approve, the unit of approval decides how much can be
approved at once.

**Recommendation.** None. It is a decision about the Architect's own
practice.

Sources: D-12, D-04.

## Left to solution design

Design choices. The direction is enough to begin each; none needs an
architectural decision first.

- The least information the lightest arrangement keeps. Starting point for
  the traceability of an attempt: identity, actor, start, ending with
  outcome, governance context. It must not conflate intended work with its
  execution.
- The floor of a mechanism that follows a recipe: initial state,
  terminality, a pending transition apart from state.
- Recursion and delegated fulfilment: whether a Work Package fulfilled
  through a further pursuit makes that pursuit an Undertaking, a nested
  arrangement or an attempt, and how far such nesting is part of the
  architecture. It follows the accountability decision.
- Technical contracts for requesting a transition and reporting an
  outcome: correlation, duplicate delivery, recovery, validity of
  evidence.
- The commands, queries, facts and notifications of each collaboration,
  with who consults governance and who reports.
- Contribution identity, provenance and external references.
- Who judges that a decision or an event is operationally significant, and
  what record is proportionate to it. Contextual governance says; whose
  judgement prevails where it is silent follows the accountability
  decision.
- Who notices that a recorded decision, authorisation or assurance has
  lapsed or no longer applies to the current result.
- Which copy is the record for each meaning held more than once. The
  repository or package is a design choice.
- Who maintains local copies of an Active Charter and who detects a
  discrepancy.
- Which consumer of Charter integrates first.
- What a neutral state readout contains.
- Packaging and deployment.
- Allocating expectations to components and binding them to verification.
- How a role that a recipe asks for is bound to a holder.
- Selecting and activating a Charter, and activation per context.
- Values, creeds and scores, and exclusivity between offering elements.
- How a Charter says that a practice is met by a guarantee provided
  elsewhere.
- How applicable expectations reach an actor invoked directly.
- Where technical permissions are allocated.
- Whether a human participant is an Execution Provider. The Architect
  kept this for discussion on 1 December 2026.
- Whether a first realisation must support storage other than version
  control (UJ-14).
- Classifying the domains as core, supporting or generic. Deferred by the
  Architect; the organisational domain is supporting.

## Settled earlier

Not open. Listed so that an old question is not asked again.

| Settled | By |
|---|---|
| The current problem-space direction takes precedence over incompatible earlier solution-space assumptions | [ADR-0005](../adr/0005-problem-space-direction-and-authority-over-meanings.md), Accepted (Decision 1 of the [disposition](../context/architect-disposition-2026-12-11-hidden-treasure.md)) |
| Authority over a meaning or contract follows domain responsibility | ADR-0005 (Decision 2) |
| Shared work semantics: Work Package, Execution attempt, Contribution and disposition | ADR-0005 (Decision 3) |
| Placement roles are logical; co-located and separated arrangements are both supported | ADR-0005 (Decision 4) |
| What Core adapts to: ADR-0004 stands, qualified for Events only; the proposed ADR-0002 is withdrawn. The residue is [above](#the-contracts-core-adapts-to) | ADR-0005; the Architect's answer of 11 December 2026 |
| "Governed Operation" is kept as the name of an arrangement, meaning direct governed invocation. Definitions and governance implications of the names stay open, under [how expectations combine](#how-expectations-from-several-contexts-combine) | The Architect's [answer](../context/architect-answers-2026-12-11-clear-deck.md) of 11 December 2026 |
| What an Undertaking is, and modelling restraint | [Direction of 11 December 2026](../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking) |
| Domain and subdomain are kept; Objective is strategic; no Value Realisation domain; Charter need not own every guard | [Response of 7 December 2026](../context/architect-response-2026-12-07-cartography-and-independent-lives.md) |
| No organisational service; the organisational domain is supporting | [Direction of 9 December 2026](../context/architect-direction-2026-12-09-organisational-domain.md) |
| The Charter service is authoritative for the Active Charter | [Direction of 1 December 2026](../context/architect-direction-2026-12-01-wayfinder-and-charter.md), section 2 |
| The scope of Wayfinder: intended architecture, not descriptions of implementations | [ADR-0003](../adr/0003-wayfinder-scope-authority-and-views.md) |
| The act of approval and the accountable role | [ADR-0001](../adr/0001-architectural-authority-and-knowledge-lifecycle.md) |
| How this repository is run, and five rulings on the knowledge base (the operator's answers Q-01 to Q-14 of 29 November 2026) | Kept verbatim in the [record of the worklist](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/clear-deck/question-triage.md#the-operators-answers-of-29-november-2026) |

The Architect's answers of 11 December 2026 were given to this
reconciliation's referral. They are kept in their own
[source record](../context/architect-answers-2026-12-11-clear-deck.md) and
applied in ADR-0005.

## Sources

This page replaces three registers: the Untangled Kitty questions (UK-01
to UK-70), the domain questions (DA-01 to DA-33) and the earlier open
decisions (D-01 to D-16). The
[record of the worklist](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/clear-deck/question-triage.md)
lists every entry with where it went, and maps the old anchors of this
page to the new ones. The UK and DA registers as they stood are kept in
the research record, which the
[record of the reconciliation](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/clear-deck/README.md)
indexes. The earlier text of this page, with the decisions D-01 to D-16,
is at
[revision `173498b`](https://github.com/spec-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/plans/open-decisions.md).

The direction the entries build on is in the Architect's
[disposition of Operation Hidden Treasure](../context/architect-disposition-2026-12-11-hidden-treasure.md)
and the
[commission of Operation Clear Deck](../context/architect-direction-2026-12-11-clear-deck.md).

Hidden Treasure's
[architectural feedback](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/hidden-treasure/architectural-feedback.md),
[architectural review](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/hidden-treasure/architectural-review.md)
and
[evolutionary options](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/hidden-treasure/evolutionary-options.md)
are research evidence and recommendation. Statements here about existing
components are its observations. Nothing in them is decided by being used
here.
