---
title: Placement, incorporation and independent lifetimes
description: Placement roles, independent lifetimes, completion to retirement kept apart; invariants, candidate guarantees and hypotheses told apart; desiderata D-01 to D-27 and I-01 to I-08.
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
  - ref: context/untangled-kitty-acceptance-material-2026-12-11
    note: The acceptance material. The one home of the desiderata D-01 to D-27, the candidate invariants I-01 to I-08 and the journeys with their criteria.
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
The desiderata D-01 to D-27, the candidate invariants I-01 to I-08 and the
journeys UJ-01 to UJ-17 are **agreed design direction and candidate criteria
(acceptance material, 11 December 2026)**, cited by identifier from the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
which holds their wording. The Architect supplied it as "agreed design
direction and candidate criteria, not blanket ratification of implementation
consequences."
Research is cited as evidence and never as intended architecture. Section 2 of the reconciliation commission states the established direction, marked **Direction, 11 December 2026**. Statements of the first commission or the debrief that it does not restate keep the mark **Architect's direction (2026-12-11)**, and inferred consequences remain unapproved (first commission, section 17). This settles [UK-52](./untangled-kitty-reconciliation.md#uk-52-how-far-the-approval-of-11-december-extends).

The concepts here are semantic levels. None is an entity, record, service,
state, event, schema or lifecycle, and the page introduces none.

> [!NOTE]
> **Identifiers.** On this page D-01 to D-27 are design desiderata. Where an
> open decision of the same form is meant (D-09 on storage, say), the words
> "open decision" stand before it. The two lists are unrelated.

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
  not defined here. The statement about it is an instance of I-07 below.
- The sentence about Git has a companion in the debrief's review criteria,
  "Git is not the purpose" (section 13). It bears on the open decision
  that asks "whether the record and Mission artefacts are located by
  separate rules"
  (open decision [D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage))
  without settling it: it forbids assuming co-location and does not
  require separation.
- The existing expectation that coordination semantics do not depend on the
  storage arrangement
  ([INV-05](../invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement))
  covers one of the three independences, storage. Placement and execution
  topology have no counterpart in the register.
- The desiderata state the three independences one by one
  ([D-15, D-16 and D-17](../../context/untangled-kitty-acceptance-material-2026-12-11.md#3-design-desiderata)).
  D-15: "Logical associations survive alternative physical arrangements."
  D-17: "Appropriate individual, shared or parallel execution
  arrangements." D-16 has two halves: "Domain semantics remain independent
  of storage mechanisms, whilst guarantees available through particular
  arrangements remain explicit." The second half matters. Independence of
  storage does not mean that every arrangement offers the same guarantees;
  it means that what a given arrangement offers is said.
- Two journeys put the roles under load without Git.
  [UJ-13](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-13--separate-product-and-coordination-records)
  keeps coordination records apart from product artefacts and asks that
  "Logical associations remain discoverable across destinations" and that
  "Separation does not unnecessarily sacrifice traceability" (AC-13.2,
  AC-13.5). Its stated benefit is D-19, review signal preservation: "Product
  review does not require reviewing unrelated coordination bookkeeping"
  (AC-13.4).
  [UJ-14](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-14--coordination-without-version-control-infrastructure)
  asks that "Contributions can be associated with an undertaking
  independently of storage mechanism" (AC-14.2). Neither says how many roles
  there are; the three are the commission's.

## User-managed placement reconfiguration

**Architect's direction (2026-12-11)**,
[commission section 14](../../context/architect-direction-2026-12-11-untangled-kitty.md#14-placement-incorporation-and-independent-lifetimes):
"Preserve the ability to perform user-managed placement reconfiguration
where supported, with transparent destination resolution and intelligible
diagnostics." "Do not introduce speculative relocation automation or
historical-route search mechanisms." "Preserve existing supported upgrade,
integrity and recovery guarantees until an explicit authorised policy
decision changes them."

The debrief, section 10, says the same more briefly: "User-managed
placement reconfiguration is sufficient where supported". The candidate
criteria are those of
[UJ-16](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-16--user-managed-placement-reconfiguration),
AC-16.1 to AC-16.5, from which the debrief's additions in the table come.

| | Commission, section 14 | Debrief, section 10 |
|---|---|---|
| To preserve | "transparent destination resolution and intelligible diagnostics" | "transparent configured destinations"; "intelligible missing/inaccessible diagnostics"; "no silent competing records" |
| Not to introduce | "speculative relocation automation or historical-route search mechanisms" | "automated relocation"; "historical-route search"; "speculative migration lifecycle" |
| Guarantees | "existing supported upgrade, integrity and recovery guarantees until an explicit authorised policy decision changes them" | "Existing supported upgrade and recovery guarantees remain binding until explicitly changed." |

What UJ-16 adds to the two columns:

- **The condition is the user's.** "Existing logical references can be
  resolved when the user has correctly arranged their artefacts" (AC-16.2).
  Resolution is owed for a correct arrangement, not for any arrangement.
- **The failure named is a second authority, not a second copy.** "The
  system does not silently create competing authoritative records when
  expected artefacts cannot be located" (AC-16.4). The debrief shortened
  this to "no silent competing records".
- **Relocation is not required, which is weaker than forbidden.**
  "Automated relocation and historical storage migration are not required
  capabilities for placement reconfiguration" (AC-16.5). The commission is
  the stronger text and prevails: "Do not introduce speculative relocation
  automation".

Readings, **Candidate**:

- The person who changes where a role is placed carries the change. What is
  owed to them is that the configuration is respected (AC-16.1), that a
  destination which is missing or inconsistently arranged is reported in
  terms they can act on (AC-16.3), and that a second set of records taken
  as authoritative does not quietly start somewhere else (AC-16.4).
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
protect unrelated work during incorporation." The last sentence is not in
the commission, which lists "Contribution identity, provenance and
external references" among its outstanding design questions (section 18).
Its source is the acceptance material: D-06 and D-08, "Contributions retain
distinguishable provenance" (AC-02.3) and "Unrelated contributions are
protected from unintended modification" (AC-04.4).

| Thing | What ending it independently means (reading, **Candidate**) |
|---|---|
| Undertaking | The pursuit may end, fulfilled or not, while contributions, evidence and others' dependencies on them remain. |
| Environment | The place work was done in may be removed without that ending the work, the contribution or what others need from it. |
| Contribution | An output keeps its identity and provenance whatever becomes of the environment that produced it. |
| Evidence | A record of what was found or decided stays true as history and may stop applying. |
| Dependencies | A need that someone has of a contribution or resource is not discharged by the producer finishing or by the resource being retired. |

### Relationships, not one lifecycle

**Agreed design direction and candidate criteria (acceptance material,
11 December 2026)**,
[section 4](../../context/untangled-kitty-acceptance-material-2026-12-11.md#4-independent-lifetimes-and-relationships):
the "conceptual model should be organised around relationships between
independently meaningful concerns rather than a single overarching
lifecycle." The source draws it so:

```mermaid
flowchart TD
    U[Undertaking] -->|pursues| O[Objective]
    U -->|decomposes| A[Allocated work]
    U -->|depends on| B[Other undertaking]
    A -->|uses| E[Execution context]
    A -->|produces| C[Contribution]
    B -->|requires| C
    V[Assurance evidence] -->|supports claims about| C
```

*The acceptance material's diagram, unchanged. Its caption: "Illustrative
relationships. Not an entity model, exhaustive relationship set or
cardinality specification." "Allocated work" is the source's label from
before the direction of 11 December; read it as the Work Package, the
intended work, and not as an allocation or an attempt.*

The source then says where the weight lies: "The interesting part is not
necessarily the individual concepts. It is the semantics of their
relationships." Its example is the one this page turns on:

> "a dependency may establish a need for continued availability without
> requiring preservation of the original execution environment. A
> contribution might be transferred elsewhere, reproduced, incorporated, or
> replaced by an equivalent contribution. What matters is whether the
> dependency remains adequately satisfied."

Three things follow for this page, each a reading, **Candidate**:

- **The lifetimes are a consequence, not the model.** Things end at
  different times because they stand in different relationships: an
  environment is *used by* work, a contribution is *required by* another
  undertaking. The table of five above lists what may end separately. It
  does not say why, and the relationships do.
- **The test of retirement is the dependency, not the resource.** "Whether
  the dependency remains adequately satisfied" is the question. It is the
  same guarantee the commission states ("continuity of required
  availability, not indefinite retention of every original resource") seen
  from the dependent's side. The source adds two means to the commission's
  "Substitution, transfer or explicit renegotiation": a contribution may be
  *reproduced*, or *incorporated*.
- **The source's list is not the commission's five.** The diagram has
  Undertaking, Objective, work, another undertaking, execution context,
  contribution and assurance evidence. D-02 names four: "Activities,
  contributions, resources and assurance can evolve independently." The
  commission names five lifetimes. None of the three lists is offered as
  complete, and the page does not merge them.

The desiderata that state this ground, in the source's words
([section 3](../../context/untangled-kitty-acceptance-material-2026-12-11.md#3-design-desiderata)):

| Id | Desideratum | Intended benefit |
|---|---|---|
| D-02 | Independent lifetimes | "Activities, contributions, resources and assurance can evolve independently." |
| D-06 | Contribution independence | "Useful results remain intelligible independently of their production environment." |
| D-10 | Dependency continuity | "Required capabilities, information and contributions remain available or are appropriately substituted." |

The journey that probes it is
[UJ-07](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-07--continued-work-after-resource-retirement),
"Retire an execution resource without disrupting continuing work." Its
criteria bear on retirement in four ways:

| Criterion | What it says of retirement | What it leaves to be established |
|---|---|---|
| AC-07.1 "Outstanding needs are considered before resource retirement." | Retirement has a precondition: looking. | Who looks, and how an outstanding need comes to be known. |
| AC-07.2 "Preservation or transfer can satisfy a dependency without retaining the original resource." AC-07.4 "A resource can be retired while its associated undertaking continues elsewhere." | Retirement is possible while work and needs go on. Keeping everything is not what is asked. | Who judges that a preserved or transferred copy satisfies the need. |
| AC-07.3 "Retirement authority is distinguishable from work acceptance authority." | Accepting work does not carry the authority to retire what it was made in (I-04 as a question of authority). | Who holds either. |
| AC-07.5 "Unresolved preservation obligations prevent unsafe retirement." | The one criterion on this page that asks for prevention, not only intelligibility. | Whose obligation, to whom, and what "prevent" means where retirement is a person's act. |

[UJ-11](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-11--ending-an-undertaking-without-fulfilment)
states the same for the undertaking's own ending: "Ending the undertaking
does not automatically authorise destructive cleanup" (AC-11.4) and
"Outstanding dependencies and commitments are addressed" (AC-11.3).
[UJ-09](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-09--dependency-failure-and-substitution)
gives the dependent's side: "Unavailability is distinguishable from
permanent impossibility" and "An appropriate substitute can satisfy the
dependency where permitted" (AC-09.2, AC-09.3).

The criteria are candidate criteria. They describe what a participant must
be able to rely on. They do not name who owes it; that is the contractual
elaboration the direction asks for
([below](#asking-the-contractual-questions)).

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
| **The five-part model** | Fits the case it was drawn from. Fails on procurement, research synthesis and shared editing in constructed scenarios; its lists are incomplete. Listed under "What should not be formalised yet" as it stands. | The commission: "Retain the Independent Lives distinction between undertaking, execution environment, contribution, evidence and dependency lifetimes." It calls it a distinction, not a model. The acceptance material carries "Independent lifetimes" as a desideratum (D-02) and says the model "should be organised around relationships". |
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
4. Two things to preserve whatever the mechanism, from the acceptance
   material (D-06, D-08; AC-02.3, AC-04.4) and relayed by the debrief: a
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
  lifetimes do not explain. D-08 (non-interference), I-08 and the journey
  [UJ-08](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-08--interrupted-incorporation-and-concurrent-modification)
  touch the same ground as those families. UJ-08 says it "directly
  addresses" an abort-integrity concern raised in the earlier qualification
  work. No source maps the criteria to the research's families one by one,
  and this page does not either.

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

**Agreed design direction and candidate criteria (acceptance material,
11 December 2026)**:
[UJ-17](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-17--partial-success-across-destinations)
and
[UJ-08](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-08--interrupted-incorporation-and-concurrent-modification).
The debrief, section 10, relays them in one sentence and adds what is not
prescribed: "Partial cross-destination success must be intelligible; retries
must not silently duplicate or overwrite independent work. No distributed
transaction, saga or reconciliation daemon is prescribed." The commission's
section 14 has no sentence on this.

UJ-17's situation is exact: "a contribution persists but its associated
coordination update fails." Two destination roles, one operation, one half
done. UJ-08's is an incorporation interrupted while someone else changes the
same ground.

| Asked for (candidate criteria) | Criteria | Not prescribed |
|---|---|---|
| What was accomplished and what was not can be told apart, and partial success "is not reported as complete success". | AC-17.1, AC-17.2, AC-08.1 | A mechanism that makes several destinations change together or not at all. |
| Recovery "does not unnecessarily destroy an otherwise useful contribution" and "does not silently reverse independently produced changes". | AC-17.3, AC-08.2, AC-08.4 | A saga, a compensating workflow or a background process that reconciles destinations. |
| A reattempt "does not silently duplicate or overwrite independently produced work". | AC-17.4 | |
| Where putting things right needs judgement, the conflict or the uncertainty is surfaced, not silently settled. | AC-17.6, AC-08.3 | An automatic resolution. |
| Participants can tell "which obligations remain outstanding", and whether "to resume, compensate, abandon or pursue an alternative course". | AC-17.5, AC-08.6 | That any one of those courses is the default. |
| "An operation may refuse to continue without falsely claiming successful recovery." | AC-08.5 | That recovery always succeeds. |

Readings, **Candidate**:

- **Most of these ask for intelligibility and for the absence of silent
  effects.** They are met by what a participant can find out and by what
  an operation declines to do. I-08 is the same prohibition stated once:
  "An operation must not silently reverse independently produced changes."
- **Recoverable means options, not restoration.** D-09, practicable
  recoverability: "Interrupted or unsuccessful activities leave intelligible
  recovery options." AC-08.6 lists them: resume, compensate, abandon or
  pursue an alternative course.
- **Refusal is a legitimate outcome.** AC-08.5 makes stopping honestly
  better than appearing to recover. That is the only place the acceptance
  material gives refusal a meaning; it is an operation's refusal, not an
  actor's
  ([refusal](./work-packages-and-execution.md#refusal)).
- **The guarantee, not the machinery.** UJ-08 says of itself: "Our
  acceptance criteria should preserve the intended guarantees rather than
  reproduce the existing recovery machinery." The criteria do not ratify
  any existing recovery mechanism, and they do not retire one: the
  commission keeps "existing supported upgrade, integrity and recovery
  guarantees" binding until an authorised decision changes them
  ([above](#user-managed-placement-reconfiguration)).
- **Evidence beside the criteria.** UJ-08 cites the Crime Scene
  investigation: the documentary contradiction about abort behaviour is
  confirmed and the defect was not reproduced. That is historical
  investigation evidence about one implementation, not a current fact
  about it.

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

The candidate invariants I-02 to I-05 state four of the forbidden inferences
in order ([below](#candidate-invariants-i-01-to-i-08)), and the acceptance
material adds the sentence that keeps them proportionate: "Sometimes several
of these facts will legitimately become established through one action."
Keeping the questions apart does not require a separate act for each.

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
- **Who incorporates, and on whose authority.** I-03 and I-04 say what
  incorporation does not establish.
  [UJ-04](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-04--incorporating-concurrent-contributions)
  names the parties as roles, "Contributors, integrator and relevant
  decision authority", and asks that "Coordination can express the need for
  incorporation without prescribing its mechanics" (AC-04.1) and that
  "Required original contributions remain available until their
  preservation obligations are satisfied" (AC-04.5). So incorporation is
  someone's activity, with a domain-specific mechanism, and its outcome is
  assessed by someone else. Who the integrator is, and who the authority,
  is not said. The journey's diagram is "One possible incorporation journey,
  not a mandatory acceptance sequence."
- **Incorporation is not always the point.**
  [UJ-05](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-05--contradictory-research-findings)
  and
  [UJ-06](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-06--selecting-one-of-several-valid-alternatives)
  have contributions that are accepted, or satisfy their assignment, and
  are never combined into one result: "Synthesis may reference original
  findings without modifying them" (AC-05.3); "A contribution can satisfy
  its assignment without being selected" (AC-06.1). Incorporation is one
  thing that may happen to a contribution, not the end every contribution
  is heading for.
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
| Semantic invariant | Forbids an inference: one thing does not establish another. | I-01 to I-08 (I-08 differs in form: see the note under the table); "The completion or retirement of one does not automatically justify the retirement of another."; the seven things kept apart; "Router/finder resolves location, not authority." | Oblige anyone to do anything. It is kept by not inferring, not by acting. |
| Candidate guarantee | States something intended to hold, which someone will have to owe. | Continuity of required availability (D-10); preservation of a contribution's identity and provenance; intelligible partial success; no silent duplication or overwriting; transparent destinations and intelligible diagnostics; the acceptance criteria cited on this page; the [guarantees to establish](#guarantees-to-establish-in-later-capability-assessment). | Bind anyone yet. Until who owes it is stated, it cannot be kept, broken or tested. |
| Existing guarantee, preserved | Something already promised, which stays binding until changed by authority. | "existing supported upgrade, integrity and recovery guarantees", until "an explicit authorised policy decision changes them" (first commission, section 14). | Name itself: which guarantees are meant is not recorded ([UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)). |
| Hypothesis | Proposes an explanation, to be tested against evidence. | Independent lifetimes as the explanation of the incidents the research examined; continuity of required availability as the research presents it; the five-part model's completeness. | Become a guarantee or a model because the design adopts the distinction it suggested. |

The same words can appear under two kinds. Continuity of required
availability is a hypothesis in the research and a candidate guarantee in
the design. Both standings are kept. Neither is promoted to the other.

I-08 is listed with the invariants because the source lists it there. In
form it is different from the other seven: "An operation must not silently
reverse independently produced changes" forbids an act, so some operation,
and someone answerable for it, has to refrain. The contractual questions
below bite on it sooner than on the others.

**The page's list and the eight.** The first row holds more than I-01 to
I-08, and the two lists are not the same eight. Precisely:

| Kept apart on this page | Candidate invariant that states it |
|---|---|
| Acceptance from production | I-02 |
| Incorporation from acceptance | I-03 |
| Retirement from incorporation | I-04 |
| Continuing dependencies from retirement | I-05 |
| Completion from acceptance | None. I-02 speaks of production, and I-01 of the termination and fulfilment of a pursuit, not of the completion of work. |
| Persistence and publication, from each other and from incorporation | None. |
| The retirement of one thing from the completion or retirement of another (the commission's general rule) | I-04 and I-05 are two instances of it; the rule itself is wider. |
| Location from authority | An instance of I-07. |
| Fulfilment from termination | I-01. Stated on [Undertakings and coordination](./undertakings-and-coordination.md#what-stays-true). |
| Present applicability from historical evidence | I-06. Stated on [Decisions and operational history](./decisions-and-operational-history.md#five-things-kept-apart). |
| No silent reversal of independent work | I-08. |

So I-02 to I-05 cover four of the direction's seven, in a chain; three of
the seven (completion, persistence, publication) have no I-number; and
I-01, I-06, I-07 and I-08 lie outside the seven. The direction's list and
the candidate invariants overlap and neither contains the other. Both are
kept, under their own names.

### Asking the contractual questions

Asked of the candidate guarantee the direction names first, continuity of
required availability, the six concerns give this (**proposed here**, as
illustration; not a schema to fill in for every guarantee):

| Concern | Continuity of required availability | What the sources give |
|---|---|---|
| Who owes it | Whoever retires or replaces a resource, or whoever produced what is depended on. | Not stated ([UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)). UJ-07 names a "resource manager" among its actors and assigns it nothing. The research advised against naming an owner yet. |
| Who relies on it | Dependent work; a later reader giving an account; whoever must recover. | UJ-07 names a "dependent participant"; D-10 speaks of what is "required". |
| Applicability | Which needs count as "required", and who establishes them. | AC-07.1 asks that outstanding needs are "considered"; how a need comes to be known is not stated. |
| Obligation | The need stays met: by the original, or by "Substitution, transfer or explicit renegotiation". | The means are stated (first commission, section 14; AC-07.2; AC-09.3 "where permitted"). |
| Discharge | When the need ends, is met by a substitute, or is explicitly renegotiated with the one who relies on it. | In part. AC-07.2 and AC-07.4 say retirement can be right while work continues, so keeping everything for ever is not what compliance means. When an obligation counts as satisfied is still not stated ([UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee)). |
| Failure handling | A dependent learns that availability has ended, in terms it can act on. | AC-09.1 and AC-09.2 ask that the affected can establish which dependency is unmet and whether it is gone for good; AC-07.5 asks that unsafe retirement is prevented. Who must tell whom is not stated. |

The acceptance criteria move three of the six rows from silence to a
candidate answer. They do not move the first: no source says who owes the
guarantee. That agrees with the reconciliation commission and with the
acceptance material's own note that for the invariants "responsibility,
beneficiary, applicability, discharge and failure remain to be established."

The same questions apply to preservation, recovery and retirement, which the
direction names with continued availability as needing contractual
elaboration. They are not asked here one by one; for each, the owner is not
stated. That is the finding, and it is not repaired here.

## Design desiderata D-01 to D-27

**Agreed design direction and candidate criteria (acceptance material,
11 December 2026).** The desiderata are held in full, with their intended
benefits, in the
[acceptance material, section 3](../../context/untangled-kitty-acceptance-material-2026-12-11.md#3-design-desiderata),
which is their one home. The source introduces them as "the guiding
qualities of the intended operational coordination domain. They provide a
basis for evaluating alternative realisations later." The first commission
([section 15](../../context/architect-direction-2026-12-11-untangled-kitty.md#15-design-desiderata-invariants-and-scenarios))
gives their use: "Treat the desiderata and scenarios as architectural
reasoning and validation aids, not a mandatory inventory of implementation
features." No row below is a feature to build or a check to pass.

How they are stated in the source:

- **D-01 to D-20** each have a name and an intended benefit of one
  sentence.
- **D-21 to D-24** are the "subsequent coordination desiderata", each a
  name and a clause.
- **D-25 to D-27** "were recorded as short formulations, not expanded
  requirements". They can be cited; they cannot yet be applied as criteria.
- **Emphasis.** "I would place particular emphasis on D-01 and D-12."
  The reason given: "Our existing machinery appears to make several useful
  capabilities available as an indivisible package. We want those
  capabilities to be independently useful and composable."
- **One refinement.** D-24 reads "bounded activity without unnecessary
  Mission-level administration", with the source's own refinement:
  "distinguish orchestration sophistication from administrative overhead".
  Read under the direction of 11 December, "Mission-level" means the
  administration of a fuller coordination arrangement. It does not make
  Mission a tier.

The desiderata are a different register from the candidate quality
attributes QA-01 to QA-13 on
[quality attributes](../quality-attributes.md). The two are not merged or
renumbered. The table sets each desideratum beside the nearest quality
attribute, judged on the full statements; "partly" means the QA entry is
narrower or differently aimed. The comparison is **proposed here**.

| Id | Desideratum | Nearest quality attribute, and the difference |
|---|---|---|
| D-01 | Proportionate coordination | Partly [QA-12 Adoptability](../quality-attributes.md#qa-12-adoptability). D-01 is about the undertaking staying simple; QA-12 is about a newcomer starting with little set-up. |
| D-02 | Independent lifetimes | None |
| D-03 | Operational autonomy | None |
| D-04 | Asynchronous collaboration | None |
| D-05 | Execution independence | Partly [QA-09 Adaptability](../quality-attributes.md#qa-09-adaptability), which speaks of adding harnesses and providers; D-05 says coordination "does not prescribe execution environments or mechanisms". |
| D-06 | Contribution independence | None |
| D-07 | Semantic integrity | None. "Operational facts, assessments, decisions and outcomes remain distinguishable." It is not [QA-05 Integrity](../quality-attributes.md#qa-05-integrity), which concerns records not being lost or corrupted. |
| D-08 | Non-interference | Partly [QA-05 Integrity](../quality-attributes.md#qa-05-integrity). D-08 is about participants not destroying or invalidating each other's independently produced work. |
| D-09 | Practicable recoverability | Partly [QA-06 Recoverability](../quality-attributes.md#qa-06-recoverability). QA-06 recovers pending progression from events; D-09 asks that interrupted or unsuccessful activities "leave intelligible recovery options", which may include not recovering. |
| D-10 | Dependency continuity | None |
| D-11 | Contextual governance | None |
| D-12 | Composability | The same word as [QA-08 Composability](../quality-attributes.md#qa-08-composability) with a different meaning. QA-08: Missions compose recursively. D-12: "Coordination, isolation, incorporation and assurance capabilities can be combined when needed", and so can be used apart. |
| D-13 | Operational intelligibility | Partly [QA-07 Observability](../quality-attributes.md#qa-07-observability). D-13 names three things to understand: "what happened, what remains outstanding and what requires attention". |
| D-14 | Evolutionary adaptability | Partly [QA-09 Adaptability](../quality-attributes.md#qa-09-adaptability) |
| D-15 | Placement independence | None |
| D-16 | Storage independence | The first half is [QA-09](../quality-attributes.md#qa-09-adaptability) through INV-05. The second half, "guarantees available through particular arrangements remain explicit", has no counterpart. |
| D-17 | Topological flexibility | None |
| D-18 | Mechanical transparency | Partly [QA-11 Usability](../quality-attributes.md#qa-11-usability). The benefit settles what the name means: "Participants need not manually orchestrate incidental persistence and retrieval." Transparent as in not needing attention, not as in open to inspection. |
| D-19 | Review signal preservation | None |
| D-20 | Bounded accommodation | None |
| D-21 | Incremental coherence | None |
| D-22 | Decomposition independence | None |
| D-23 | Selective concurrency | None |
| D-24 | Proportionate orchestration | None |
| D-25 | Recipe independence | None |
| D-26 | Independent coordination dimensions (planning, orchestration, durability) | None. The reconciliation commission's list of independently varying characteristics is longer and is the current statement. |
| D-27 | Context separation independent of physical topology | None |

Where each is taken up: D-01, D-12 and D-21 to D-27 on
[Undertakings and coordination](./undertakings-and-coordination.md) and
[Work Packages and execution](./work-packages-and-execution.md); D-03 and
D-11 on [Contextual governance](./contextual-governance.md); D-07 and D-13
on [Decisions and operational history](./decisions-and-operational-history.md);
the emphasis on D-01 and D-12 on the
[capability view](./capability-and-collaboration-views.md); D-02, D-06,
D-08 to D-10, D-15 to D-17 and D-19 on this page. D-04, D-05, D-14, D-18
and D-20 are not taken up by a page of their own.

Whether the desiderata become a standing register beside QA is **Open**
([UK-38](./untangled-kitty-reconciliation.md#uk-38-standing-of-the-desiderata-and-the-semantic-invariants)).

## Candidate invariants I-01 to I-08

**Agreed design direction and candidate criteria (acceptance material,
11 December 2026).** The source's heading is "Candidate operational
invariants"
([acceptance material, section 4](../../context/untangled-kitty-acceptance-material-2026-12-11.md#candidate-operational-invariants)).
The first commission and the debrief call the same eight "semantic
invariants". The wording in the second column is the source's.

| Id | Invariant | Elaborated on | Nearest existing statement |
|---|---|---|---|
| I-01 | "Termination does not establish fulfilment." | [Undertakings and coordination](./undertakings-and-coordination.md#what-stays-true); [above](#incorporation-and-neighbouring-concerns). Probed by UJ-11. | No INV entry. Confirmed in the glossary ([Fulfilment](../../context/glossary.md#coordination)) and on [operational coordination](./operational-coordination.md#ubiquitous-language) |
| I-02 | "Production does not establish acceptance." | [Work Packages and execution](./work-packages-and-execution.md#eight-distinctions-to-preserve). Probed by UJ-05 and UJ-06. | Close to [INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority) (an outcome is evidence, not authority to advance) |
| I-03 | "Acceptance does not establish incorporation." | [Work Packages and execution](./work-packages-and-execution.md#eight-distinctions-to-preserve); [above](#incorporation-and-neighbouring-concerns). Probed by UJ-04. | None |
| I-04 | "Incorporation does not establish permission to retire resources." | [Above](#incorporation-and-neighbouring-concerns). Probed by UJ-07 (AC-07.3). | None |
| I-05 | "Resource retirement does not extinguish outstanding dependencies." | [Above](#relationships-not-one-lifecycle). Probed by UJ-07 and UJ-09. | None |
| I-06 | "Historical evidence does not establish present applicability." | [Decisions and operational history](./decisions-and-operational-history.md#five-things-kept-apart). Probed by UJ-12 (AC-12.2). | None. The unregistered candidate on invalidated attestations ([invariants](../invariants.md#not-yet-stated)) is adjacent, not the same |
| I-07 | "Technical capability does not confer legitimate authority." | [Contextual governance](./contextual-governance.md); [Work Packages and execution](./work-packages-and-execution.md#dispatcher-and-specialists); above ("Router/finder resolves location, not authority"). Probed by UJ-10. | Partly [INV-13](../invariants.md#inv-13-distribution-confers-no-authority) and [INV-07](../invariants.md#inv-07-four-separate-questions-about-execution). Stated as a collaboration guarantee of the [organisational domain](./organisational-domain.md#collaboration-guarantees) |
| I-08 | "An operation must not silently reverse independently produced changes." | [Above](#partial-success-and-retries). Probed by UJ-08 (AC-08.2) and UJ-17. | No INV entry. Nearest is [QA-05 Integrity](../quality-attributes.md#qa-05-integrity) |

The "probed by" pairings are **proposed here**; the source does not pair
invariants with journeys.

How to read them:

- **What they are, in the source's words.** "These are distinctions we must
  preserve. They do not imply that each requires a separate entity, event
  store, state machine or approval ceremony." And: "Sometimes several of
  these facts will legitimately become established through one action."
  The debrief adds: "The new abstraction strengthens these invariants rather
  than replacing them." The new abstraction is Undertaking: I-01 holds
  whatever arrangement coordinates the pursuit.
- **Not complete contracts.** The acceptance material: "Invariants are
  semantic distinctions, not complete collaboration contracts;
  responsibility, beneficiary, applicability, discharge and failure remain
  to be established." The reconciliation commission says the same
  ([above](#invariants-candidate-guarantees-and-hypotheses)).
- **Their subjects are narrower than the debrief's short forms suggested.**
  I-04 is about permission "to retire resources". I-05 is about "resource
  retirement" and "outstanding" dependencies. I-07 says capability does not
  "confer legitimate" authority. I-08 names its subject, "An operation".
  Seven say that one thing does not establish, extinguish or confer another.
  The eighth forbids an act.
- **Not the INV register.** "Invariant" here does not place I-01 to I-08 in
  the register of candidate architectural invariants (INV-01 to INV-13) on
  [architectural invariants](../invariants.md). That register restates the
  founding sources and has its own numbering. No INV entry is added,
  changed or renumbered by this page. Whether any of the eight should enter
  the register can now be decided on their full wording; it is a question
  for the Architect
  ([UK-38](./untangled-kitty-reconciliation.md#uk-38-standing-of-the-desiderata-and-the-semantic-invariants)).
- **Not the same list as the direction's seven.** See
  [the page's list and the eight](#invariants-candidate-guarantees-and-hypotheses).
- **Independent Lives guarantees under review.** The commission asks
  reviewers to investigate whether "Existing Independent Lives guarantees
  remain intact" (section 17). That challenge is on the
  [critical review](./untangled-kitty-critical-review.md) page.

## Critical review

**Proposed here** unless marked.

1. **The page's base is short texts.** Section 14 of the first commission
   is fourteen sentences, one of them a list. Beside it stand the
   direction's paragraph of 11 December, three short paragraphs of the
   debrief, one figure, and the acceptance material: nine desiderata, the
   eight candidate invariants and eleven journeys bear on this page. The
   Switchyard synthesis is held as research evidence and is used here only
   for where the three roles came from.
2. **Three roles is direction given, not a finding examined.** The
   commission names three roles; "Do not assume a fourth role" is the
   debrief's. Whether three suffice outside a
   version-controlled realisation is not tested by the journeys either:
   UJ-13 and UJ-14 speak of destinations and storage without counting
   roles. The independent-lifetimes list includes evidence,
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
   families that lifetimes do not explain. Non-interference (D-08), I-08,
   UJ-04, UJ-08 and UJ-17 cover similar ground in the acceptance material;
   the commission's section 14 does not mention them. So the journeys do
   reach beyond lifetime cases. A design tested only against
   lifetime cases "would be tested against one family of three", in the
   write-up's words. **Open**; it bears on [UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity).
6. **"Intelligible" carries much weight.** Diagnostics, partial success and
   the absence of silent effects are all stated as intelligibility. To
   whom, at what moment, and with what they need to act is not stated.
   That is appropriate at this level, and is the first thing a capability
   assessment would have to pin down.
7. **The desiderata can now be applied, with limits.** Until the
   acceptance material was recovered this page held 27 names and advised
   citing them by name only. Twenty-four now have a stated benefit or
   clause and can be used to compare designs, which is what the source
   offers them for. D-25 to D-27 are still short formulations. None says
   how much is enough: "proportionate", "appropriate", "unnecessarily" and
   "practicable" each leave a judgement, and none says whose.
8. **Criteria that ask for prevention are few, and they are the hard
   ones.** Most criteria cited here ask that something be intelligible or
   not happen silently. AC-07.5 ("prevent unsafe retirement") and I-08
   ("must not") ask for more. They are where an owner has to be named
   first.
9. **Four numbering schemes, and one collision.** D and I stand beside QA
   and INV, and the desiderata's D-01 to D-16 have the same form as the
   open decisions D-01 to D-16, which are unrelated. This page writes "open
   decision" before the second. The relation between the registers needs a
   decision, not an editorial tidy-up.
10. **The acceptance material predates the direction it is read under.**
    Its vocabulary ("Allocated work", "Mission-level administration",
    "lanes") is that of the conversation it came from, and its review aid
    counts twelve journeys where there are seventeen. The source's own note
    on status says "The current reconciliation commission governs
    terminology and authority", and this page reads it so.

## Guarantees to establish in later capability assessment

Named only. Nothing here is assessed, and no existing repository or code
was examined. Each is a question a later assessment would have to answer
for any realisation, phrased from the statements of the first commission's
section 14 and the debrief's section 10. Each names a property; none is yet
a guarantee that someone owes
([see](#invariants-candidate-guarantees-and-hypotheses)). The acceptance
criteria of UJ-07, UJ-08, UJ-13, UJ-16 and UJ-17 state most of them as
candidate criteria; the list is not a second set and adds nothing to them.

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
| Git and co-location | "Do not assume that every coordination activity uses Git or that coordination records must reside alongside product artefacts." | Not in section 10. Nearest: the review criterion "Git is not the purpose". The journeys UJ-13 and UJ-14 state it as criteria. | The commission. |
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

The debrief's additions are not its own. Each is a short form of something
in the acceptance material, which is now the source to cite: "no silent
competing records" is AC-16.4; "automated relocation" not required is
AC-16.5; partial success and retries are UJ-17 and UJ-08; contribution
identity and provenance are D-06 and AC-02.3; protecting unrelated work is
D-08 and AC-04.4. "Do not assume a fourth role or dedicated storage",
"Router/finder resolves location, not authority" and "No distributed
transaction, saga or reconciliation daemon is prescribed" remain the
debrief's only.

## Open questions

Each question is stated in full under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)
on the reconciliation page.

| Id | Question, in short |
|---|---|
| [UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity) | The commission states the intended guarantee, continuity of required availability. Who owes it to whom, who judges that substitution or transfer satisfies it, with whom is a need renegotiated, and should the glossary's *Research hypothesis* standing change? Open; this page names no owner. UJ-07 and UJ-09 give candidate criteria for the dependent's side and name no owner either. |
| [UK-15](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | Integration and incorporation: one concern or two, is incorporation an interaction between domains, and whose act is it? Retained open as the debrief asks. |
| [UK-38](./untangled-kitty-reconciliation.md#uk-38-standing-of-the-desiderata-and-the-semantic-invariants) | Should any of I-01 to I-08 enter the INV register, and are D-01 to D-27 a separate register of design aids beside QA? The full wording is now held, so the question can be decided; it is not decided here. |
| [UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | Which "existing supported upgrade, integrity and recovery guarantees" are meant? Retained open as both sources ask. |
| [UK-39](./untangled-kitty-reconciliation.md#uk-39-evidence-and-the-three-placement-roles) | Is evidence placed under one of the three roles by context, as inferred in the critical review? |
| [UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee) | The form of a guarantee: who owes it, to whom, when it is discharged, what happens when it cannot be met; and whether retirement is ever permitted under continuity of required availability. AC-07.2 and AC-07.4 answer the last part as a candidate criterion: yes, where preservation or transfer satisfies the dependency. The form of the guarantee stays open. |
| [UK-69](./untangled-kitty-reconciliation.md#uk-69-lifetimes-of-the-arrangement-the-work-package-and-the-attempt) | The lifetimes of the coordination arrangement, the Work Package and the Execution Attempt, beside the five. |
Questions already recorded elsewhere that this page touches and does not
repeat: failure and uncertainty in the interactions
([DA-20](./questions.md#da-20-failure-and-uncertainty-in-the-interactions)),
who assesses fulfilment
([DA-10](./questions.md#da-10-who-assesses-fulfilment)), the standing of
Workspace and Contribution
([session 7](../../plans/design-sessions.md#session-7-context-boundaries))
and where records are stored
(open decision [D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage)).

## Traceability

- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md): section 2, "Independent lifetimes and placement"; section 5 on semantic invariants, contracts and the six analytical concerns.
- [Acceptance material of 2026-12-11](../../context/untangled-kitty-acceptance-material-2026-12-11.md): section 3 (the desiderata; the emphasis on D-01 and D-12); section 4 (relationships, the diagram, the dependency example, I-01 to I-08); section 5 (UJ-04 to UJ-09, UJ-11, UJ-13, UJ-14, UJ-16, UJ-17 and the criteria cited); "Status and use". Standing: agreed design direction and candidate criteria, "not blanket ratification of implementation consequences".
- How this changed: the page was first written from the debrief and one sentence of section 13, because the first commission twice arrived cut off at the start of section 14; it was rebased on section 14 when the full text arrived ([what was received](./untangled-kitty-reconciliation.md#what-was-received-and-what-was-not)). The reconciliation commission then added completion, retirement and continuing dependencies to the things kept apart, asked for contractual elaboration and for invariants, candidate guarantees and hypotheses to be told apart. Until the acceptance material was recovered, the desiderata and invariants were held only as the debrief's names and short forms, with inferred numbering; the sections on them were rewritten from the source ([UK-12](./untangled-kitty-reconciliation.md#uk-12-material-not-received)).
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
  section 11; section 13 for the outstanding questions cited.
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
