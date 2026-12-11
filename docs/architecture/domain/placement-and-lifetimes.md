---
title: Placement, incorporation and independent lifetimes
description: Placement roles, independent lifetimes, completion to retirement kept apart, and invariants, candidate guarantees and hypotheses told apart; with D01-D27 and I01-I08.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [untangled-kitty, domain-architecture, placement, lifetimes, incorporation, desiderata, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: The page states your direction on lifetimes and placement, with section 14 of the first commission beside it. Check how invariants, candidate guarantees and hypotheses are told apart, and the questions at the end.
  - profile: kitty-maintainer
    guidance_text: Target, contribution and coordination are roles a destination plays, not branches, stores or services. Nothing here assesses an existing repository.
  - profile: software-engineer
    guidance_text: The desiderata and the eight invariants are design aids. None is a feature to build, a field to add or a check to pass.
  - profile: innocent-bystander
    guidance_text: Where work is done, where it ends up and where the paperwork is kept are three questions. Each of the things involved can end at a different time.
related:
  - architecture/domain
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/domain/decisions-and-operational-history
  - architecture/domain/contextual-governance
  - architecture/domain/untangled-kitty-reconciliation
  - architecture/domain/work-context
  - architecture/domain/collaborative-execution
  - architecture/invariants
  - architecture/quality-attributes
  - context/glossary
  - ref: context/architect-direction-2026-12-11-untangled-kitty-reconciliation
    note: The reconciliation commission. Its section 2, Independent lifetimes and placement, is the established direction; section 5 concerns guarantees.
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The first commission. Its section 14 is the Architect's text on this topic, and section 15 on the desiderata and invariants.
  - ref: context/design-debrief-2026-12-11-untangled-kitty
    note: The design debrief. Sections 8, 10 and 11 are set beside the commission.
---

# Placement, incorporation and independent lifetimes

Where work is performed, where incorporated work belongs and where the
records of coordination are kept are three roles, not three places. Whether
work is completed, accepted, incorporated, kept, published or retired, and
whether anyone still depends on it, are separate questions; no answer follows
from another. The undertaking, the
environment, the contribution, the evidence and the dependencies on them may
each end at a different time.

*View: domain decomposition.*

Standing: **Direction, 11 December 2026** for what the
[reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#independent-lifetimes-and-placement)
states under "Independent lifetimes and placement". **Architect's direction
(2026-12-11)** for section 14 of the
[first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#14-placement-incorporation-and-independent-lifetimes),
which is quoted throughout, and for the
[design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
(sections 8, 10 and 11), cited as the debrief. Below, "the commission"
means the first commission unless the reconciliation commission is named. Readings are marked **Candidate**,
**Proposed here** or **Open**, as defined in the
[legend on the reconciliation page](./untangled-kitty-reconciliation.md#marks).
Research is cited as evidence and never as intended architecture. Section 2 of the reconciliation commission states the established direction, marked **Direction, 11 December 2026**. Statements of the first commission or the debrief that it does not restate keep the mark **Architect's direction (2026-12-11)**, and inferred consequences remain unapproved (first commission, section 17). This settles [UK-52](./untangled-kitty-reconciliation.md#uk-52-how-far-the-approval-of-11-december-extends).

The concepts here are semantic levels. None is an entity, record, service,
state, event, schema or lifecycle, and the page introduces none.

> [!NOTE]
> **Evidence held, and not held.** The Switchyard findings are held as
> research evidence ([Operation Switchyard](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md)). The full statements of the
> desiderata D01–D27 and the invariants I01–I08 are not: the debrief gives
> names and one-line forms only, and this page reconstructs nothing
> ([UK-12](./untangled-kitty-reconciliation.md#uk-12-material-not-received)).

## The direction

**Direction, 11 December 2026** (reconciliation commission, section 2):
"Distinguish completion, acceptance, incorporation, persistence, publication,
retirement and continuing dependencies. Do not infer one solely from
another. Target, Contribution and Coordination are logical destination roles
that may coincide or be distributed. Topology, placement and storage are
independent concerns. Continued availability, preservation, recovery and
retirement obligations require contractual elaboration. Distinguish semantic
invariants from candidate guarantees and hypotheses."

| The direction says | Set out under |
|---|---|
| Seven things kept apart, none inferred from another | [Incorporation and neighbouring concerns](#incorporation-and-neighbouring-concerns) |
| Three logical destination roles | [Placement roles](#placement-roles) |
| Topology, placement and storage independent | [Placement roles](#placement-roles) |
| Obligations that need contractual elaboration | [Invariants, candidate guarantees and hypotheses](#invariants-candidate-guarantees-and-hypotheses) |
| Three kinds of statement told apart | The same section |

## Placement roles

**Architect's direction (2026-12-11)**,
[commission section 14](../../context/architect-direction-2026-12-11-untangled-kitty.md#14-placement-incorporation-and-independent-lifetimes):
"Distinguish logical destination roles: Target destination. Contribution
destination. Coordination destination." (a list in the source). "These
roles may coincide physically or be distributed across different locations
and mechanisms." "They may be contextual and relational rather than
intrinsic properties of particular storage destinations."

The debrief, section 10, attributes the three to Switchyard: "Switchyard
distinguishes target, contribution and coordination destinations." The
Switchyard synthesis reads it more narrowly. Core's own records already name
three *branch* destinations, lane, coordination and target (its
`branch-target-routing.md` of 18 October 2026). Treating them as logical roles
that may coincide or be distributed, independent of physical topology, is the
Architect's design intent; the synthesis calls that intent "new design intent,
not lost intent", because no Core decision record made placement a
configuration dimension ([Operation Switchyard](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md), intended design and its
reading, labelled interpretation). The commission names the roles without
glossing them; the glosses below are the debrief's.

| Role | The debrief's wording (Figure 13) | Reading (**Candidate**) |
|---|---|---|
| **Target** | "incorporated work belongs here" | Where a result is meant to end up once it is incorporated. |
| **Contribution** | "work performed / recorded here" | Where work is carried out and its output first recorded. |
| **Coordination** | "planning and operational records" | Where the records by which the undertaking is organised and accounted for are kept. |

```mermaid
flowchart TD
    T["Target: incorporated work belongs here"]
    C["Contribution: work performed / recorded here"]
    K["Coordination: planning and operational records"]
    P["Configured physical destinations"]
    T --> P
    C --> P
    K --> P
```

*Figure 13 of the debrief, redrawn. "Logical roles may coincide or be
distributed; roles are contextual." A box is a role that a destination
plays. Do not infer a service, a store or a branch from a box in a
diagram.*

What the sources state about the roles, each **Architect's direction
(2026-12-11)**:

| Statement | Source | What it rules out |
|---|---|---|
| "These roles may coincide physically or be distributed across different locations and mechanisms." | Commission, section 14 | Reading three roles as three places. One destination can be target, contribution and coordination at once. The debrief's instance: "A single branch may serve all roles". |
| "They may be contextual and relational rather than intrinsic properties of particular storage destinations." | Commission, section 14 | Labelling a destination once and for all. A destination can be the target of one incorporation and the contribution destination of a later one. The debrief's instance: "parallel runners may converge through intermediate incorporation". |
| "Preserve the independence of execution topology, artefact placement and storage mechanism." | Commission, section 14 | Deriving where things are placed from how execution is arranged, or either from the storage technology. The debrief: "Execution topology, placement and storage mechanism vary independently." |
| "Do not assume that every coordination activity uses Git or that coordination records must reside alongside product artefacts." | Commission, section 14 | Taking one storage arrangement, or one co-location of records and product, as part of what coordination means. |
| "Do not assume a fourth role or dedicated storage." | Debrief, section 10, only | Adding a role (for evidence, say) or a store reserved for one role. |
| "Router/finder resolves location, not authority." | Debrief, section 10, only | Treating the ability to find or reach a destination as entitlement to write to it, incorporate into it or retire it. |

Readings, **Candidate**:

- The three things that "vary independently" answer three different
  questions: who runs where and how many at once (execution topology);
  which destination plays which role (placement); what kind of thing a
  destination is (storage mechanism). The neighbouring statement in the
  commission is that "Separate agent sessions do not inherently require
  separate repositories, branches, worktrees, lanes or contribution
  destinations" (section 10), and that lanes "are not necessarily
  fundamental units of work identity, contribution ownership, environment
  lifetime or retirement authority" (section 13). Both are set out on
  [Work Packages and execution](./work-packages-and-execution.md).
- "may be contextual and relational" is the commission's wording: it says
  "may", not "are". The debrief's Figure 13 caption says "roles are
  contextual." The page follows the commission.
- "Router/finder" is not a term of Wayfinder. It is relayed as written and
  not defined here. The statement about it is an instance of I07 below.
- The sentence about Git has a companion in the debrief's review criteria,
  "Git is not the purpose" (section 13). It bears on the open decision
  that asks "whether the record and Mission artefacts are located by
  separate rules"
  ([D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage))
  without settling it: it forbids assuming co-location and does not
  require separation.
- The existing expectation that coordination semantics do not depend on the
  storage arrangement
  ([INV-05](../invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement))
  covers one of the three independences, storage. Placement and execution
  topology have no counterpart in the register.

## User-managed placement reconfiguration

**Architect's direction (2026-12-11)**,
[commission section 14](../../context/architect-direction-2026-12-11-untangled-kitty.md#14-placement-incorporation-and-independent-lifetimes):
"Preserve the ability to perform user-managed placement reconfiguration
where supported, with transparent destination resolution and intelligible
diagnostics." "Do not introduce speculative relocation automation or
historical-route search mechanisms." "Preserve existing supported upgrade,
integrity and recovery guarantees until an explicit authorised policy
decision changes them."

The debrief, section 10, says the same more briefly, and adds detail:
"User-managed placement reconfiguration is sufficient where supported".

| | Commission, section 14 | Debrief, section 10 |
|---|---|---|
| To preserve | "transparent destination resolution and intelligible diagnostics" | "transparent configured destinations"; "intelligible missing/inaccessible diagnostics"; "no silent competing records" |
| Not to introduce | "speculative relocation automation or historical-route search mechanisms" | "automated relocation"; "historical-route search"; "speculative migration lifecycle" |
| Guarantees | "existing supported upgrade, integrity and recovery guarantees until an explicit authorised policy decision changes them" | "Existing supported upgrade and recovery guarantees remain binding until explicitly changed." |

Readings, **Candidate**:

- The person who changes where a role is placed carries the change. What is
  owed to them is that the configuration can be seen, that a destination
  which is missing or cannot be reached is reported in terms they can act
  on, and that a second set of records does not quietly start somewhere
  else.
- "where supported" limits the statement, in both sources: it does not say
  reconfiguration must be supported everywhere.
- The commission adds "integrity" to the guarantees, and says what may
  change them: "an explicit authorised policy decision". Its section 20
  lists "Changes to existing supported upgrade or recovery guarantees"
  among the things the commission does not authorise. So nothing on these
  pages changes one, and a later design may not do so by implication.
- Which upgrade, integrity and recovery guarantees are "existing" and
  "supported" is stated in neither source and is not recorded in
  Wayfinder. Naming them is later capability assessment, not this page.
  **Open** ([UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)).
- An earlier statement in Wayfinder stands beside "no silent competing
  records": "a configurable location never means untracked local files"
  ([coordination semantics](../coordination-semantics.md#workspace)). The
  two are compatible; neither is derived from the other.

## Independent lifetimes

**Architect's direction (2026-12-11)**,
[commission section 14](../../context/architect-direction-2026-12-11-untangled-kitty.md#14-placement-incorporation-and-independent-lifetimes),
in the Architect's own words:

- "Retain the Independent Lives distinction between undertaking, execution
  environment, contribution, evidence and dependency lifetimes."
- "The completion or retirement of one does not automatically justify the
  retirement of another."
- "The intended guarantee is continuity of required availability, not
  indefinite retention of every original resource."
- "Substitution, transfer or explicit renegotiation may satisfy that
  guarantee."

And section 13: "Preserve and reconcile the earlier findings concerning
independent lifetimes and execution arrangements."

So the commission states the distinction to retain, the rule that one
ending does not justify another, and the guarantee intended, each in its
own words. These are the Architect's direction and are recorded as such.
They are direction about what the design is to keep. They are not a
statement about what the research established: the glossary marks
Independent lifetimes a *Research hypothesis*, and the research itself does
not claim more ([below](#what-the-research-supports-and-what-11-december-adds)).

The debrief says the same in other words. Section 10: "Preserve
independent lifetimes of undertaking, environment, contribution, evidence
and dependencies." Section 8: "Earlier Independent Lives findings
motivate continuity of required availability, not indefinite retention of
original resources. Substitution or renegotiation may suffice. Preserve
contribution identity and provenance independently of environment, and
protect unrelated work during incorporation." The last sentence is the
debrief's only; the commission lists "Contribution identity, provenance and
external references" among its outstanding design questions (section 18).

| Thing | What ending it independently means (reading, **Candidate**) |
|---|---|
| Undertaking | The pursuit may end, fulfilled or not, while contributions, evidence and others' dependencies on them remain. |
| Environment | The place work was done in may be removed without that ending the work, the contribution or what others need from it. |
| Contribution | An output keeps its identity and provenance whatever becomes of the environment that produced it. |
| Evidence | A record of what was found or decided stays true as history and may stop applying. |
| Dependencies | A need that someone has of a contribution or resource is not discharged by the producer finishing or by the resource being retired. |

### What the research supports, and what 11 December adds

The five-part list comes from an adviser's hypothesis that
[Operation Independent Lives](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md)
investigated. The research is evidence about one implementation that stores
its work in Git. It is not rewritten here, and its findings stand as its
[synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md),
as revised by its
[corrections](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/corrections.md),
states them. The Architect had not reviewed the dossier when its
[write-up](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/write-up.md)
was written.

| | Research evidence (Independent Lives) | The direction of 11 December (commission section 14; debrief sections 8 and 10) |
|---|---|---|
| **Kind of statement** | What was observed and read in one implementation, and what that does and does not explain. | What the design is to retain and what guarantee is intended. The commission's section 13 adds: preserve and reconcile the earlier findings. |
| **Lifetime hypothesis as an explanation of incidents** | Explains one family of incidents (the lane branch and its recovery reference), partly a second, and not the rest. Two other families, an ownership boundary between undertakings and races between writers, "need no entanglement". | Says nothing about causes. Neither source claims the hypothesis explains the incidents. |
| **The five-part model** | Fits the case it was drawn from. Fails on procurement, research synthesis and shared editing in constructed scenarios; its lists are incomplete. Listed under "What should not be formalised yet" as it stands. | The commission: "Retain the Independent Lives distinction between undertaking, execution environment, contribution, evidence and dependency lifetimes." It calls it a distinction, not a model. The debrief carries "independent lifetimes" as a design aid (D02). |
| **Continuity of required availability** | A hypothesis. Not to be formalised yet "as a concern of the domain with an owner, and with it any query, command or request about need, retirement or preservation". | The commission: "The intended guarantee is continuity of required availability, not indefinite retention of every original resource." "Substitution, transfer or explicit renegotiation may satisfy that guarantee." It states the guarantee as intended. It names no owner, and no query, command or request. |
| **Is continued need a domain concern?** | Handed back to the Architect: a domain concern, "or an artefact of how one Git-hosted realisation stores its evidence?" | Not answered in terms. An intended guarantee reads as a yes to the first half; who owes it is not said, and the commission lists "Dependency satisfaction, substitution and continued availability" among the areas "not yet sufficiently elaborated to prescribe their final semantics or implementation" (section 18). |

What the direction of 11 December adds, stated exactly:

1. A distinction to retain: the five lifetimes are kept apart, and "The
   completion or retirement of one does not automatically justify the
   retirement of another." (commission, section 14).
2. An intended guarantee, in the Architect's words: "continuity of required
   availability, not indefinite retention of every original resource."
3. A bound on that guarantee: it may be met by "Substitution, transfer or
   explicit renegotiation". It is not a duty to keep the original resource
   indefinitely. This agrees with the research's caution that "Keeping is
   not always safe".
4. From the debrief only, two things to preserve whatever the mechanism: a
   contribution's identity and provenance apart from its environment, and
   unrelated work during incorporation.

What it does not add:

- It does not turn the lifetime hypothesis into an explanation that has
  been shown. The research's result stands as it was.
- It does not turn the five into entities, or the relations between them
  into a model. The glossary's wording stands: "exploratory model, not
  universal ontology", standing *Research hypothesis*
  ([Lifetimes](../../context/glossary.md#lifetimes)).
- It does not say who owes continued availability to whom, who decides that
  a substitute or a transfer is acceptable, or with whom a need is
  renegotiated. "explicit renegotiation" implies parties and does not name
  them.
- It does not say what "required" means: required by whom, and established
  how.
- It does not address the two incident families that the research says
  lifetimes do not explain. "protect unrelated work during incorporation"
  and I08 below touch the same ground as those families, but neither
  source connects them, and this page does not either.

The research's account is unchanged by this, and is kept here as it was:
the lifetime model is a hypothesis with counter-evidence, and the synthesis
advised against formalising continued need "as a concern of the domain with
an owner". The direction and the research are different kinds of statement
and do not conflict as long as the guarantee is held as an intention of the
design and no owner, exchange or record is derived from it.

So continuity of required availability has two standings at once, and both
stay visible. In the research it is a **hypothesis**, with counter-evidence.
In the design it is the guarantee the Architect intends, and the direction of
11 December says that it, with preservation, recovery and retirement,
"require[s] contractual elaboration". It is therefore a **candidate
guarantee**: intended, not yet owed by anyone
([below](#invariants-candidate-guarantees-and-hypotheses)).

**Open** ([UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)):
who owes continued availability to whom, who judges that a substitute or
transfer satisfies it, with whom a need is renegotiated, and whether the
glossary's *Research hypothesis* standing should change. The research asked
that the question of continued need be answered "before anything about need,
availability or retirement is catalogued". This page records the guarantee
as the Architect's direction and catalogues nothing.

### Partial success and retries

**Architect's direction (2026-12-11)**, debrief section 10 only; the
commission's section 14 has no sentence on this: "Partial
cross-destination success must be intelligible; retries must not silently
duplicate or overwrite independent work. No distributed transaction, saga
or reconciliation daemon is prescribed."

| Required | Not prescribed |
|---|---|
| When an operation that touches several destinations succeeds at some and not others, a participant can tell which, and what state each is in. | A mechanism that makes several destinations change together or not at all. |
| Repeating an operation does not, without anyone being told, produce a second copy of work or replace work that someone else did independently. | A saga, a compensating workflow or a background process that reconciles destinations. |

The requirement is on what a participant can understand and on what must
not happen silently. How it is met is not stated. The debrief's journey
summaries name the same concern: "intelligible partial success across
destinations" (UJ16–17, section 12; the full journeys are not in
Wayfinder).

## Incorporation and neighbouring concerns

**Direction, 11 December 2026:** "Distinguish completion, acceptance,
incorporation, persistence, publication, retirement and continuing
dependencies. Do not infer one solely from another." The first commission's
section 14 had "Distinguish persistence, incorporation and publication", and
its section 8 "Work completion versus result acceptance", "Result acceptance
versus incorporation" and "Incorporation versus retirement permission". The
debrief, section 8, sets the same concerns beside others: "Production,
integration, verification, acceptance and retirement are distinguishable
concerns, not a universal sequence. Persistence, incorporation and
publication are also distinct. Fulfilment of objective differs from
termination of pursuit. These remaining semantics require further design
before implementation decisions."

In the table, the seven of the direction are in bold. The others are the
debrief's.

| Concern | Question it answers (reading, **Candidate**) |
|---|---|
| **Completion** | Has the work been carried out, as far as whoever performed or coordinated it can say? |
| Production | Has something been made? |
| Integration | Has it been combined with other work? |
| Verification | Has it been checked against something? |
| **Acceptance** | Has someone entitled to do so judged it acceptable? |
| **Incorporation** | Is it now part of where it belongs (the target role)? |
| **Persistence** | Is it kept so that it survives the environment? |
| **Publication** | Has it been made available to those outside the work? |
| **Retirement** | May the resources it was made with or in be removed? |
| **Continuing dependencies** | Does anyone still need it, or something it was made with, and is that need met? |

The table is a list of questions, not a sequence, a state machine or a set
of records. The debrief says so ("not a universal sequence"), and the first
commission says "The completion or retirement of one does not automatically
justify the retirement of another." (section 14). Each answer has to be
established on its own: a completed piece of work may be unaccepted, an
accepted result unincorporated, an incorporated result unpublished, and a
retired environment may still be depended on. The research has a case in
point: a constructed scenario in which consolidation legitimately precedes
acceptance, and another in which integration precedes verification
([synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md),
sections 6 and 10; evidence, from constructed scenarios).

Points that remain **Open**, since the debrief itself says these semantics
"require further design" and the commission lists "Incorporation and
reconciliation", "Fulfilment determination and associated authority" and
"Resource disposition and recovery" among its outstanding design questions
(section 18):

- **Integration and incorporation** ([UK-15](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)). The debrief uses both words, in two
  adjacent lists, and does not relate them. Whether they are one concern
  under two names, or combining (integration) as distinct from belonging
  (incorporation), is not stated. The exploratory glossary entry
  [Consolidation](../../context/glossary.md#exploratory-not-ratified)
  already suspects that one word "may conflate contribution integration,
  record reconciliation, acceptance evidence, dependency settlement,
  infrastructure retirement, recovery and Mission finalisation".
- **Integration has no interaction.** Independent Lives observed that none
  of the eight candidate interactions on
  [interaction semantics](./interaction-semantics.md) covers integration,
  and that the collaboration catalogue "sends a contribution to work
  context and operational coordination without saying who integrates it".
  It asked: "Is integration an interaction between domains at all?" The
  debrief does not change this. It names incorporation as a concern and a
  target role as a place, and lists "incorporation and reconciliation"
  among its outstanding questions (section 13), as the commission does
  (section 18). No interaction is added here.
- **Who incorporates, and on whose authority.** Not stated. I03 and I04
  say what incorporation is not; nothing says whose act it is.
- **Fulfilment and termination.** Fulfilment is "a property of the
  undertaking relative to its objective"; termination ends a pursuit, or an
  arrangement within it, and does not establish fulfilment ("Fulfilment of
  objective differs from termination of pursuit"). The distinction was first
  confirmed for Missions
  ([operational coordination](./operational-coordination.md#ubiquitous-language))
  and holds of the Undertaking whatever coordinates it; see
  [Undertakings and coordination](./undertakings-and-coordination.md#what-stays-true).
  Who determines fulfilment stays open ("fulfilment determination and
  authority", debrief section 13; commission section 18; [UK-14](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks);
  [DA-10](./questions.md#da-10-who-assesses-fulfilment)).

## Invariants, candidate guarantees and hypotheses

**Direction, 11 December 2026:** "Distinguish semantic invariants from
candidate guarantees and hypotheses." The reconciliation commission adds, on
acceptance material (section 5): "Semantic invariants are not complete
contracts. Ask who owes a guarantee, who relies on it, applicability,
obligation, discharge and failure handling. These are analytical concerns,
not a mandatory schema."

| Kind | What it does | On this page | What it does not do |
|---|---|---|---|
| Semantic invariant | Forbids an inference: one thing does not establish another. | I01–I08; "The completion or retirement of one does not automatically justify the retirement of another."; the seven things kept apart; "Router/finder resolves location, not authority." | Oblige anyone to do anything. It is kept by not inferring, not by acting. |
| Candidate guarantee | States something intended to hold, which someone will have to owe. | Continuity of required availability; preservation of a contribution's identity and provenance; intelligible partial success; no silent duplication or overwriting; transparent destinations and intelligible diagnostics; the [guarantees to establish](#guarantees-to-establish-in-later-capability-assessment). | Bind anyone yet. Until who owes it is stated, it cannot be kept, broken or tested. |
| Existing guarantee, preserved | Something already promised, which stays binding until changed by authority. | "existing supported upgrade, integrity and recovery guarantees", until "an explicit authorised policy decision changes them" (first commission, section 14). | Name itself: which guarantees are meant is not recorded ([UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)). |
| Hypothesis | Proposes an explanation, to be tested against evidence. | Independent lifetimes as the explanation of the incidents the research examined; continuity of required availability as the research presents it; the five-part model's completeness. | Become a guarantee or a model because the design adopts the distinction it suggested. |

The same words can appear under two kinds. Continuity of required
availability is a hypothesis in the research and a candidate guarantee in
the design. Both standings are kept. Neither is promoted to the other.

### Asking the contractual questions

Asked of the candidate guarantee the direction names first, continuity of
required availability, the six concerns give this (**proposed here**, as
illustration; not a schema to fill in for every guarantee):

| Concern | Continuity of required availability | Stated anywhere? |
|---|---|---|
| Who owes it | Whoever retires or replaces a resource, or whoever produced what is depended on. | No ([UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)). The research advised against naming an owner yet. |
| Who relies on it | Dependent work; a later reader giving an account; whoever must recover. | Implied by "required", not stated. |
| Applicability | Which needs count as "required", and who establishes them. | No. |
| Obligation | The need stays met: by the original, or by "Substitution, transfer or explicit renegotiation". | Partly: the means are stated (first commission, section 14). |
| Discharge | When the need ends, is met by a substitute, or is explicitly renegotiated with the one who relies on it. | No. Without it, keeping everything for ever would count as compliance ([UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee)). |
| Failure handling | A dependent learns that availability has ended, in terms it can act on. | No. |

The same questions apply to preservation, recovery and retirement, which the
direction names with continued availability as needing contractual
elaboration. They are not asked here one by one; for each, the honest answer
today is that the owner, the discharge and the failure handling are not
stated. That is the finding, and it is not repaired here.

## Design desiderata D01–D27

**Architect's direction (2026-12-11)**,
[commission section 15](../../context/architect-direction-2026-12-11-untangled-kitty.md#15-design-desiderata-invariants-and-scenarios):
"Reconcile the 27 design desiderata, eight semantic invariants and
seventeen existing user journeys referenced in the debrief with the current
Wayfinder documentation." "Preserve their full existing acceptance criteria
where available." "The debrief contains summaries and is not intended to
replace more detailed existing source material." "Treat the desiderata and
scenarios as architectural reasoning and validation aids, not a mandatory
inventory of implementation features."

The commission itself says "where available". The full statements and
acceptance criteria are not available in Wayfinder: they were never
committed to this repository
([what was received](./untangled-kitty-reconciliation.md#what-was-received-and-what-was-not)).
So this section and the next reconcile the debrief's summaries, which the
commission says are not a replacement for the fuller material, and preserve
nothing further because there is nothing further here to preserve. The
reconciliation commission (section 5) confirms the approach: "Recover or
incorporate full UJ01–UJ17, D01–D27 and I01–I08 when available. Do not
invent missing criteria or attribute them to the Architect."

The debrief, section 11: "Carry forward
the existing design aids; these are not compulsory implementation features
or compliance checklists. D01–D27 are consolidated below from prior
discussion."

The debrief's table, as given:

| Range | Design desiderata |
|---|---|
| D01–D07 | "Proportionate coordination; independent lifetimes; autonomy; asynchronous work; execution independence; contribution independence; semantic integrity." |
| D08–D14 | "Non-interference; practicable recoverability; dependency continuity; contextual governance; composability; intelligibility; evolutionary adaptability." |
| D15–D20 | "Placement independence; storage independence; topological flexibility; mechanical transparency; review signal preservation; bounded accommodation." |
| D21–D24 | "Incremental coherence; decomposition independence; selective concurrency; proportionate orchestration." |
| D25–D27 | "Recipe independence; independent planning/orchestration/durability; context separation independent of physical topology." |

Three cautions before the individual list:

- **Names only.** The full statements of the desiderata are from "prior
  discussion" and are not in Wayfinder. What each name means beyond its
  words is not reconstructed.
- **Aids, not an inventory.** The commission: "architectural reasoning and
  validation aids, not a mandatory inventory of implementation features."
  No row below is a feature to build or a check to pass.
- **Numbering is inferred.** The debrief numbers ranges, not items. The
  numbers below assign each range's names in the order listed. Each range
  holds exactly as many names as it has numbers, so the assignment is
  natural, but it is this page's inference.
- **A different register.** D01–D27 are not the candidate quality
  attributes QA-01 to QA-13 on
  [quality attributes](../quality-attributes.md). The two are not merged
  or renumbered. The last column notes a QA entry only where one plainly
  corresponds by name and stated meaning; "partly" means the QA entry is
  narrower or differently aimed. A match of names is not a match of
  meaning, since the desiderata's meanings are not held here.

| Id (inferred) | Name | Existing quality attribute |
|---|---|---|
| D01 | Proportionate coordination | Partly [QA-12 Adoptability](../quality-attributes.md#qa-12-adoptability) ("A simple Mission should feel simple") |
| D02 | Independent lifetimes | No counterpart |
| D03 | Autonomy | No counterpart |
| D04 | Asynchronous work | No counterpart |
| D05 | Execution independence | No counterpart |
| D06 | Contribution independence | No counterpart |
| D07 | Semantic integrity | No plain counterpart. [QA-05 Integrity](../quality-attributes.md#qa-05-integrity) concerns records; whether the same is meant is unknown |
| D08 | Non-interference | No counterpart |
| D09 | Practicable recoverability | [QA-06 Recoverability](../quality-attributes.md#qa-06-recoverability) |
| D10 | Dependency continuity | No counterpart |
| D11 | Contextual governance | No counterpart |
| D12 | Composability | Partly [QA-08 Composability](../quality-attributes.md#qa-08-composability), which is stated for recursive Missions only |
| D13 | Intelligibility | Partly [QA-07 Observability](../quality-attributes.md#qa-07-observability) |
| D14 | Evolutionary adaptability | Partly [QA-09 Adaptability](../quality-attributes.md#qa-09-adaptability) |
| D15 | Placement independence | No counterpart |
| D16 | Storage independence | [QA-09 Adaptability](../quality-attributes.md#qa-09-adaptability), through INV-05 |
| D17 | Topological flexibility | No counterpart |
| D18 | Mechanical transparency | No plain counterpart. The name could mean mechanics that can be seen or mechanics that need not be; [QA-11 Usability](../quality-attributes.md#qa-11-usability) holds the second |
| D19 | Review signal preservation | No counterpart |
| D20 | Bounded accommodation | No counterpart |
| D21 | Incremental coherence | No counterpart |
| D22 | Decomposition independence | No counterpart |
| D23 | Selective concurrency | No counterpart |
| D24 | Proportionate orchestration | No counterpart |
| D25 | Recipe independence | No counterpart |
| D26 | Independent planning/orchestration/durability | No counterpart |
| D27 | Context separation independent of physical topology | No counterpart |

Where this undertaking's pages take up a desideratum by name: proportionate
coordination and orchestration (D01, D24), recipe independence (D25) and
D26 on [Undertakings and coordination](./undertakings-and-coordination.md);
contextual governance (D11) on
[Contextual governance](./contextual-governance.md); incremental coherence,
decomposition independence, selective concurrency and context separation
(D21–D23, D27) on
[Work Packages and execution](./work-packages-and-execution.md);
independent lifetimes, dependency continuity, placement and storage
independence and topological flexibility (D02, D10, D15–D17) on this page.
The grouping is a reading, **Proposed here**.

## Eight semantic invariants I01–I08

**Architect's direction (2026-12-11)**, debrief section 11, under "Eight
semantic invariants"; the commission's section 15 refers to them as "eight
semantic invariants" "referenced in the debrief" and does not restate
them. The wording in the second column is the debrief's, verbatim. "The new abstraction strengthens these invariants rather than
replacing them. Do not turn each distinction into a compulsory entity,
event or state."

| Id | Invariant (debrief, verbatim) | Elaborated on | Existing counterpart |
|---|---|---|---|
| I01 | "termination is not fulfilment" | [Undertakings and coordination](./undertakings-and-coordination.md); above, under incorporation | No INV entry. The distinction is confirmed in the glossary ([Fulfilment](../../context/glossary.md#coordination)) and on [operational coordination](./operational-coordination.md#ubiquitous-language) |
| I02 | "production is not acceptance" | [Work Packages and execution](./work-packages-and-execution.md) | Close to [INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority) (an outcome is evidence, not authority to advance) |
| I03 | "acceptance is not incorporation" | [Work Packages and execution](./work-packages-and-execution.md); above | None |
| I04 | "incorporation is not retirement permission" | Above, under incorporation | None |
| I05 | "retirement does not extinguish dependencies" | Above, under independent lifetimes, where the commission's section 14 states the wider rule ("The completion or retirement of one does not automatically justify the retirement of another."); [Work Packages and execution](./work-packages-and-execution.md) for dependency meanings | None |
| I06 | "historical evidence is not current applicability" | [Decisions and operational history](./decisions-and-operational-history.md) | None. The unregistered candidate on invalidated attestations ([invariants](../invariants.md#not-yet-stated)) is adjacent, not the same |
| I07 | "technical capability is not authority" | [Contextual governance](./contextual-governance.md); [Work Packages and execution](./work-packages-and-execution.md) (spawning a specialist); above ("Router/finder resolves location, not authority") | Partly [INV-13](../invariants.md#inv-13-distribution-confers-no-authority) and [INV-07](../invariants.md#inv-07-four-separate-questions-about-execution). Stated as a collaboration guarantee of the [organisational domain](./organisational-domain.md#collaboration-guarantees) |
| I08 | "no silent reversal of independent changes" | Above, under partial success and retries | No INV entry. Nearest is the quality attribute [QA-05 Integrity](../quality-attributes.md#qa-05-integrity) |

How to read the table:

- **"Invariant" here is the debrief's word.** It does not place I01–I08 in
  the register of candidate architectural invariants (INV-01 to INV-13) on
  [architectural invariants](../invariants.md). That register restates the
  founding sources and has its own numbering. The two are not merged, and
  no INV entry is added, changed or renumbered by this page. Whether any
  of the eight should enter the register, and in what wording, is a
  question for the Architect ([UK-38](./untangled-kitty-reconciliation.md#uk-38-standing-of-the-desiderata-and-the-semantic-invariants)).
- **Seven of the eight are negations.** Each says that one thing does not
  establish another. They constrain what may be inferred. They do not
  require that each side of a distinction be represented: "Do not turn
  each distinction into a compulsory entity, event or state."
- **"The new abstraction strengthens these invariants rather than
  replacing them."** The new abstraction is Undertaking. A reading,
  **Candidate**: with the pursuit named apart from its coordination
  arrangement, I01 holds whatever arrangement coordinates the work, and I02
  to I05 hold for a Work Package under any arrangement. The debrief does not
  spell this out.
- **The full statements are not in Wayfinder.** The one-line forms are all
  that is recorded. The commission's "Preserve their full existing
  acceptance criteria where available." (section 15) cannot be followed
  further here.
- **Independent Lives guarantees under review.** The commission asks
  reviewers to investigate whether "Existing Independent Lives guarantees
  remain intact" (section 17). That challenge is on the
  [critical review](./untangled-kitty-critical-review.md) page.

## Critical review

**Proposed here** unless marked.

1. **The page's base is narrower than its title.** Section 14 of the first
   commission is fourteen sentences, one of them a list, and its first
   sentence, "Incorporate the relevant Switchyard findings.", cannot be
   followed as written: the findings are not held. What stands here is that
   section, the direction's paragraph of 11 December, three short paragraphs
   of the debrief and one figure.
2. **Three roles is direction given, not a finding examined.** The
   commission names three roles; "Do not assume a fourth role" is the
   debrief's. Whether three suffice outside a
   version-controlled realisation cannot be tested from Wayfinder; the
   debrief's journeys mention "non-VCS coordination" (UJ13–15) but their
   text is not held. The independent-lifetimes list includes evidence,
   which has no role of its own: presumably evidence is placed under
   whichever role fits it in context. That is an inference.
3. **Direction and evidence point the same way but are not the same
   claim.** The research does not establish the lifetime hypothesis in
   general, and advises against formalising the five-part model or
   continued need with an owner. The commission says to retain the
   distinction and states the intended guarantee, and prescribes no owner
   and no mechanism. Held at that level the two do not conflict. They would conflict if a
   later page turned the five into a model, or dependency continuity into
   an exchange with an owner, on the strength of this direction alone.
4. **The glossary's standing and the sources' verbs differ.** The glossary
   marks Independent lifetimes a *Research hypothesis*; the commission says
   "Retain" and "The intended guarantee is", and the debrief says
   "Preserve". The discrepancy is normative, not historical. It is
   recorded on the
   [reconciliation page](./untangled-kitty-reconciliation.md) and not
   resolved by editing either.
5. **The scope of the lifetime framing.** The research found two incident
   families that lifetimes do not explain. Non-interference (D08), I08 and
   "protect unrelated work during incorporation" cover similar ground in
   the debrief, but under separate headings; the commission's section 14
   does not mention them. A design tested only against
   lifetime cases "would be tested against one family of three", in the
   write-up's words. **Open**; it bears on [UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity).
6. **"Intelligible" carries much weight.** Diagnostics, partial success and
   the absence of silent effects are all stated as intelligibility. To
   whom, at what moment, and with what they need to act is not stated.
   That is appropriate at this level, and is the first thing a capability
   assessment would have to pin down.
7. **Desiderata without definitions cannot be applied.** A list of 27
   names is a prompt for those who were in the prior discussion. For
   anyone else it invites guessing, and the mapping to QA entries above
   shows how thin a name is. The commission calls them "reasoning and
   validation aids"; a name alone validates nothing. Until the statements
   are supplied, the list should be cited by name only and not used to
   judge a design.
8. **Two numbering schemes beside two existing ones.** D and I now stand
   beside QA and INV. Without a stated relation, readers will merge them
   informally. The relation needs a decision, not an editorial tidy-up.

## Guarantees to establish in later capability assessment

Named only. Nothing here is assessed, and no existing repository or code
was examined. Each is a question a later assessment would have to answer
for any realisation, phrased from the statements of the first commission's
section 14 and the debrief's section 10. Each names a property; none is yet
a guarantee that someone owes
([see](#invariants-candidate-guarantees-and-hypotheses)).

- Whether the destination playing each role can be seen by the person who
  configured it, and by a participant who needs it.
- Whether a missing or inaccessible destination is reported distinctly
  from an empty one, in terms a participant can act on.
- Whether changing placement can leave two sets of records each taken as
  current, and how that would be noticed.
- Which upgrade, integrity and recovery guarantees are currently
  supported, so that "until an explicit authorised policy decision changes
  them" has something to bind.
- Whether coordination can proceed where no Git repository is used, and
  where coordination records are kept apart from product artefacts.
- Whether an operation across destinations leaves each destination's
  outcome distinguishable after a partial success.
- Whether repeating an operation can duplicate or overwrite independent
  work without notice.
- Whether a contribution's identity and provenance survive the removal of
  the environment that produced it.
- Whether unrelated work is protected while an incorporation proceeds.
- Whether what a dependent requires remains available, or is substituted,
  transferred or explicitly renegotiated, when a resource is retired; and
  how a dependent learns of it.
- Whether resolving a location is kept apart from being authorised to act
  there.

## The commission and the debrief compared

Section 14 of the first commission states most of what the debrief says on
this topic. The differences, so that a reader can see which wording is the
Architect's own:

| Point | Commission, section 14 | Debrief, sections 8 and 10 | Which the page follows |
|---|---|---|---|
| Switchyard | "Incorporate the relevant Switchyard findings." It does not state them. | "Switchyard distinguishes target, contribution and coordination destinations." | The commission's statements stand as direction in their own right. The synthesis, which is held, finds three branch destinations in Core's records; their reading as topology-independent logical roles is new design intent, not Switchyard's finding (see [The direction](#the-direction)). |
| The roles | Named; "may coincide physically or be distributed"; "may be contextual and relational rather than intrinsic properties of particular storage destinations". | Glossed in Figure 13; "roles are contextual"; "A single branch may serve all roles"; "Do not assume a fourth role or dedicated storage." | The commission's wording, with the debrief's glosses and instances beside it. The fourth-role sentence is the debrief's only. |
| Git and co-location | "Do not assume that every coordination activity uses Git or that coordination records must reside alongside product artefacts." | Not in section 10. Nearest: the review criterion "Git is not the purpose" and the journey summaries on separate records and "non-VCS coordination". | The commission. |
| Location and authority | Not stated in section 14. | "Router/finder resolves location, not authority." | The debrief, marked as the debrief's only. |
| Guarantees preserved | "upgrade, integrity and recovery"; changed only by "an explicit authorised policy decision". | "upgrade and recovery"; "until explicitly changed". | The commission: it adds integrity and says what kind of act may change a guarantee. |
| Reconfiguration | "transparent destination resolution and intelligible diagnostics". | Adds "no silent competing records" and "speculative migration lifecycle" (not to be invented). | Both; the additions are the debrief's only. |
| The lifetimes | "Retain the Independent Lives distinction between undertaking, execution environment, contribution, evidence and dependency lifetimes." | "Preserve independent lifetimes of undertaking, environment, contribution, evidence and dependencies." | The commission. It says "execution environment" and "distinction". |
| The guarantee | "The intended guarantee is continuity of required availability, not indefinite retention of every original resource." | "Earlier Independent Lives findings motivate continuity of required availability, not indefinite retention of original resources." | The commission. It states the guarantee as intended; the debrief states what the findings motivate. |
| How it may be met | "Substitution, transfer or explicit renegotiation" | "Substitution or renegotiation" | The commission: it adds transfer and requires that renegotiation be explicit. |
| Partial success and retries | Not stated. | "Partial cross-destination success must be intelligible; retries must not silently duplicate or overwrite independent work. No distributed transaction, saga or reconciliation daemon is prescribed." | The debrief, marked as the debrief's only. |
| Contribution identity; unrelated work | Not stated in section 14. Section 18 lists "Contribution identity, provenance and external references" as an outstanding question. | "Preserve contribution identity and provenance independently of environment, and protect unrelated work during incorporation." | The debrief, marked as the debrief's only. |

No statement of section 14 contradicts what the debrief says. The
commission is the shorter and, on the guarantee, the firmer of the two.

## Open questions

Each question is stated in full under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)
on the reconciliation page.

| Id | Question, in short |
|---|---|
| [UK-12](./untangled-kitty-reconciliation.md#uk-12-material-not-received) | Are the Switchyard findings to be brought into Wayfinder, so that "Incorporate the relevant Switchyard findings." can be followed and what the debrief relays can be checked? Will the full statements of D01–D27, I01–I08 and UJ01–UJ17 be supplied, or are the debrief's summaries the basis ("where available")? |
| [UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity) | The commission states the intended guarantee, continuity of required availability. Who owes it to whom, who judges that substitution or transfer satisfies it, with whom is a need renegotiated, and should the glossary's *Research hypothesis* standing change? Open; this page names no owner. |
| [UK-15](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | Integration and incorporation: one concern or two, is incorporation an interaction between domains, and whose act is it? Retained open as the debrief asks. |
| [UK-38](./untangled-kitty-reconciliation.md#uk-38-standing-of-the-desiderata-and-the-semantic-invariants) | Should any of I01–I08 enter the INV register, and are D01–D27 a separate register of design aids beside QA? |
| [UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | Which "existing supported upgrade, integrity and recovery guarantees" are meant? Retained open as both sources ask. |
| [UK-39](./untangled-kitty-reconciliation.md#uk-39-evidence-and-the-three-placement-roles) | Is evidence placed under one of the three roles by context, as inferred in the critical review? |
| [UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee) | The form of a guarantee: who owes it, to whom, when it is discharged, what happens when it cannot be met; and whether retirement is ever permitted under continuity of required availability. |
| [UK-69](./untangled-kitty-reconciliation.md#uk-69-lifetimes-of-the-arrangement-the-work-package-and-the-attempt) | The lifetimes of the coordination arrangement, the Work Package and the Execution Attempt, beside the five. |
Questions already recorded elsewhere that this page touches and does not
repeat: failure and uncertainty in the interactions
([DA-20](./questions.md#da-20-failure-and-uncertainty-in-the-interactions)),
who assesses fulfilment
([DA-10](./questions.md#da-10-who-assesses-fulfilment)), the standing of
Workspace and Contribution
([session 7](../../plans/design-sessions.md#session-7-context-boundaries))
and where records are stored
([D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage)).

## Traceability

- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md): section 2, "Independent lifetimes and placement"; section 5 on semantic invariants, contracts and the six analytical concerns.
- How this changed: the page was first written from the debrief and one sentence of section 13, because the first commission twice arrived cut off at the start of section 14; it was rebased on section 14 when the full text arrived ([what was received](./untangled-kitty-reconciliation.md#what-was-received-and-what-was-not)). The reconciliation commission then added completion, retirement and continuing dependencies to the things kept apart, asked for contractual elaboration and for invariants, candidate guarantees and hypotheses to be told apart.
- [First commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty.md):
  section 14 (placement roles, independences, reconfiguration, guarantees
  preserved, independent lifetimes and the intended guarantee); section 15
  (the desiderata, invariants and journeys, "where available"); section 3
  (reconciliation, Switchyard "where available"); section 8 (the
  acceptance, incorporation and retirement distinctions); section 10
  (sessions and physical isolation); section 13 (independent lifetimes,
  lanes); sections 17, 18 and 20 for the sentences cited.
- [Design debrief of 2026-12-11](../../context/design-debrief-2026-12-11-untangled-kitty.md):
  section 10 and Figure 13; section 8, the paragraphs after Figure 10;
  section 11; sections 12 and 13 for the journey summaries and outstanding
  questions cited.
- Research evidence, not intended architecture: Operation Independent Lives
  [synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md)
  (sections 1, 5, 6, 9 and 10),
  [write-up](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/write-up.md)
  and
  [corrections](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/corrections.md).
- Existing pages: [glossary](../../context/glossary.md#lifetimes),
  [architectural invariants](../invariants.md),
  [quality attributes](../quality-attributes.md),
  [work context](./work-context.md),
  [collaborative execution](./collaborative-execution.md),
  [interaction semantics](./interaction-semantics.md),
  [coordination semantics](../coordination-semantics.md#workspace).
- Evidence: [Operation Switchyard](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-switchyard.md), Core at `7b376ae019`.
- Not held in Wayfinder: the full statements of D01–D27, I01–I08 and
  UJ01–UJ17.
