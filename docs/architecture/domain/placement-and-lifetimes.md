---
title: Placement, incorporation and independent lifetimes
description: Placement roles and destinations, independent lifetimes, incorporation and its neighbours, and the debrief's design desiderata D01-D27 and semantic invariants I01-I08.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [untangled-kitty, domain-architecture, placement, lifetimes, incorporation, desiderata, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Your instructions for this topic did not arrive. The page rests on the debrief alone. Check the reading of 11 December against Independent Lives, and the questions at the end.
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
  - ref: context/architect-direction-2026-12-11-untangled-kitty
    note: The commission. Its section 14, on this topic, was received cut off.
  - ref: context/design-debrief-2026-12-11-untangled-kitty
    note: The design debrief. Sections 8, 10 and 11 are what this page rests on.
---

# Placement, incorporation and independent lifetimes

Where work is performed, where incorporated work belongs and where the
records of coordination are kept are three roles, not three places; and the
undertaking, the environment, the contribution, the evidence and the
dependencies may each end at a different time.

*View: domain decomposition.*

> [!WARNING]
> **Section 14 of the commission was cut off.** Section 14
> of the
> [commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#14-placement-incorporation-and-independent-lifetimes)
> was received cut off in its first sentence, at "Incorporate the relevant
> Switchyard findi". Only its title, "Placement, incorporation and
> independent lifetimes", and those words are known. What the commission
> says on this topic elsewhere was received, and is used: above all the
> first sentence of
> [section 13](../../context/architect-direction-2026-12-11-untangled-kitty.md#13-dependencies-contributions-and-execution-arrangements),
> "Preserve and reconcile the earlier findings concerning independent
> lifetimes and execution arrangements.", with sections 3, 8 and 10. The
> rest of this page rests on the
> [design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md)
> (sections 8, 10 and 11). Whatever section 14 went on to ask for is not
> covered ([UK-12](./untangled-kitty-reconciliation.md#uk-12-material-not-received)).

> [!NOTE]
> **The Switchyard findings are not in Wayfinder.** The commission says to
> reconcile "Operation Switchyard findings, where available" (section 3).
> None is available here. Every statement on this page about Switchyard is
> **relayed by the debrief; the Switchyard findings themselves are not in
> Wayfinder**. The same holds for the full statements of the desiderata
> D01–D27 and the invariants I01–I08: the debrief gives names and one-line
> forms only, and this page reconstructs nothing.

Standing: nothing on this page is approved direction. Statements quoted from
the commission or the debrief are **Architect's direction (2026-12-11)**:
the design to capture, not a decision. Readings are marked **Candidate**,
**Proposed here** or **Open**. Research is cited as evidence and never as
intended architecture.

The marks are defined in the
[legend on the reconciliation page](./untangled-kitty-reconciliation.md#marks).
Statements from the debrief are marked Architect's direction because the
commission names the debrief as its source material and says to consult it
"in its entirety". The debrief was written by an adviser, and how far the
Architect's approval of it extends is **Open** (UK-52, under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)).

The concepts here are semantic levels. None is an entity, record, service,
state, event, schema or lifecycle, and the page introduces none.

## Placement roles

**Architect's direction (2026-12-11)**, debrief section 10, relaying
Switchyard: "Switchyard distinguishes target, contribution and coordination
destinations."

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

What the debrief states about the roles, each **Architect's direction
(2026-12-11)**, section 10:

| Statement | What it rules out |
|---|---|
| "A single branch may serve all roles" | Reading three roles as three places. One destination can be target, contribution and coordination at once. |
| "parallel runners may converge through intermediate incorporation" | Assuming every contribution goes straight to the target. A destination can be the target of one incorporation and the contribution destination of a later one: "roles are contextual." |
| "Do not assume a fourth role or dedicated storage." | Adding a role (for evidence, say) or a store reserved for one role. |
| "Execution topology, placement and storage mechanism vary independently." | Deriving where things are placed from how execution is arranged, or either from the storage technology. |
| "Router/finder resolves location, not authority." | Treating the ability to find or reach a destination as entitlement to write to it, incorporate into it or retire it. |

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
- "Router/finder" is not a term of Wayfinder. It is relayed as written and
  not defined here. The statement about it is an instance of I07 below.
- The existing expectation that coordination semantics do not depend on the
  storage arrangement
  ([INV-05](../invariants.md#inv-05-coordination-semantics-do-not-depend-on-the-storage-arrangement))
  covers one of the three independences, storage. Placement and execution
  topology have no counterpart in the register.

## User-managed placement reconfiguration

**Architect's direction (2026-12-11)**, debrief section 10: "User-managed
placement reconfiguration is sufficient where supported".

| Sufficient | Not to be invented |
|---|---|
| "transparent configured destinations" | "automated relocation" |
| "intelligible missing/inaccessible diagnostics" | "historical-route search" |
| "no silent competing records" | "speculative migration lifecycle" |

"Existing supported upgrade and recovery guarantees remain binding until
explicitly changed."

Readings, **Candidate**:

- The person who changes where a role is placed carries the change. What is
  owed to them is that the configuration can be seen, that a destination
  which is missing or cannot be reached is reported in terms they can act
  on, and that a second set of records does not quietly start somewhere
  else.
- "where supported" limits the statement: it does not say reconfiguration
  must be supported everywhere.
- Which upgrade and recovery guarantees are "existing" and "supported" is
  not stated in the debrief and is not recorded in Wayfinder. Naming them
  is later capability assessment, not this page. **Open** ([UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)).
- An earlier statement in Wayfinder stands beside "no silent competing
  records": "a configurable location never means untracked local files"
  ([coordination semantics](../coordination-semantics.md#workspace)). The
  two are compatible; neither is derived from the other.

## Independent lifetimes

**Architect's direction (2026-12-11)**, commission section 13, in the
Architect's own words: "Preserve and reconcile the earlier findings
concerning independent lifetimes and execution arrangements." This is the
one instruction of the commission on independent lifetimes that was
received. It asks for two things, preserving and reconciling, and it calls
the earlier material "findings". The glossary marks Independent lifetimes a
*Research hypothesis*, and the research itself does not claim more. The
sentence does not say which findings, and does not say that the hypothesis
is thereby anything more than a hypothesis; that is part of [UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity).

The debrief, section 10: "Preserve
independent lifetimes of undertaking, environment, contribution, evidence
and dependencies." And section 8: "Earlier Independent Lives findings
motivate continuity of required availability, not indefinite retention of
original resources. Substitution or renegotiation may suffice. Preserve
contribution identity and provenance independently of environment, and
protect unrelated work during incorporation."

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

| | Research evidence (Independent Lives) | The debrief of 11 December |
|---|---|---|
| **Kind of statement** | What was observed and read in one implementation, and what that does and does not explain. | What the design should preserve. The commission's section 13 says the same in one sentence: preserve and reconcile the earlier findings. |
| **Lifetime hypothesis as an explanation of incidents** | Explains one family of incidents (the lane branch and its recovery reference), partly a second, and not the rest. Two other families, an ownership boundary between undertakings and races between writers, "need no entanglement". | Says nothing about causes. It does not claim the hypothesis explains the incidents. |
| **The five-part model** | Fits the case it was drawn from. Fails on procurement, research synthesis and shared editing in constructed scenarios; its lists are incomplete. Listed under "What should not be formalised yet" as it stands. | Names the same five and says to preserve their independent lifetimes. Carries "independent lifetimes" as a design aid (D02). |
| **Continuity of required availability** | A hypothesis. Not to be formalised yet "as a concern of the domain with an owner, and with it any query, command or request about need, retirement or preservation". | States what the findings "motivate": continuity of required availability, "not indefinite retention of original resources", where "Substitution or renegotiation may suffice." |
| **Is continued need a domain concern?** | Handed back to the Architect: a domain concern, "or an artefact of how one Git-hosted realisation stores its evidence?" | Not answered in terms. |

What the direction of 11 December adds, stated exactly:

1. A design intention: independent lifetimes are to be preserved in the
   design, as an aid to judgement.
2. A bound on that intention: what is owed is continuity of what a
   dependent requires, and that may be met by a substitute or by
   renegotiating the need. It is not a duty to keep the original resource
   indefinitely. This agrees with the research's caution that "Keeping is
   not always safe".
3. Two things to preserve whatever the mechanism: a contribution's identity
   and provenance apart from its environment, and unrelated work during
   incorporation.

What it does not add:

- It does not turn the lifetime hypothesis into an explanation that has
  been shown. The research's result stands as it was.
- It does not turn the five into entities, or the relations between them
  into a model. The glossary's wording stands: "exploratory model, not
  universal ontology", standing *Research hypothesis*
  ([Lifetimes](../../context/glossary.md#lifetimes)).
- It does not say who owes continued availability to whom, who decides that
  a substitute is acceptable, or with whom a need is renegotiated.
- It does not address the two incident families that the research says
  lifetimes do not explain. "protect unrelated work during incorporation"
  and I08 below touch the same ground as those families, but the debrief
  does not connect them, and this page does not either.

**Open** ([UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity)): whether the direction of 11 December is the Architect's
answer to the research's first question (that continued need is a concern
of the domain), or leaves it open while fixing a design aid. I05 and "dependency
continuity" (D10) read most naturally as the former. The debrief does not
say so, and the research asked that this be answered "before anything about
need, availability or retirement is catalogued". This page assumes the
question is still open and catalogues nothing. UK-11 on the reconciliation
page is open too. Its recommendation, if the Architect takes it, changes
how the direction is labelled and not what this page states; until then
this page treats the question as open.

### Partial success and retries

**Architect's direction (2026-12-11)**, debrief section 10: "Partial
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

**Architect's direction (2026-12-11)**, debrief section 8: "Production,
integration, verification, acceptance and retirement are distinguishable
concerns, not a universal sequence. Persistence, incorporation and
publication are also distinct. Fulfilment of objective differs from
termination of pursuit. These remaining semantics require further design
before implementation decisions."

| Concern | Question it answers (reading, **Candidate**) |
|---|---|
| Production | Has something been made? |
| Integration | Has it been combined with other work? |
| Verification | Has it been checked against something? |
| Acceptance | Has someone entitled to do so judged it acceptable? |
| Retirement | May the resources it was made with or in be removed? |
| Persistence | Is it kept so that it survives the environment? |
| Incorporation | Is it now part of where it belongs (the target role)? |
| Publication | Has it been made available to those outside the work? |

The table is a list of questions, not a sequence, a state machine or a set
of records. The debrief says so ("not a universal sequence"), and the
commission's distinctions run the same way: "Work completion versus result
acceptance", "Result acceptance versus incorporation", "Incorporation
versus retirement permission" (section 8). The research has a case in
point: a constructed scenario in which consolidation legitimately precedes
acceptance, and another in which integration precedes verification
([synthesis](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/independent-lives/00-synthesis.md),
sections 6 and 10; evidence, from constructed scenarios).

Points that remain **Open**, since the debrief itself says these semantics
"require further design":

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
  among its outstanding questions (section 13). No interaction is added
  here.
- **Who incorporates, and on whose authority.** Not stated. I03 and I04
  say what incorporation is not; nothing says whose act it is.
- **Fulfilment and termination.** The distinction is already confirmed in
  Wayfinder for Missions
  ([operational coordination](./operational-coordination.md#ubiquitous-language)).
  With Undertaking introduced, the glossary's wording carries over as it
  stands: fulfilment is "a property of the undertaking relative to its
  objective", and termination is of the pursuit ("Fulfilment of objective
  differs from termination of pursuit"); see
  [Undertakings and coordination](./undertakings-and-coordination.md#what-stays-true).
  Who determines fulfilment stays open ("fulfilment determination and
  authority", debrief section 13; [UK-14](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks);
  [DA-10](./questions.md#da-10-who-assesses-fulfilment)).

## Design desiderata D01–D27

**Architect's direction (2026-12-11)**, debrief section 11: "Carry forward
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
semantic invariants". The wording in the second column is the debrief's,
verbatim. "The new abstraction strengthens these invariants rather than
replacing them. Do not turn each distinction into a compulsory entity,
event or state."

| Id | Invariant (debrief, verbatim) | Elaborated on | Existing counterpart |
|---|---|---|---|
| I01 | "termination is not fulfilment" | [Undertakings and coordination](./undertakings-and-coordination.md); above, under incorporation | No INV entry. The distinction is confirmed in the glossary ([Fulfilment](../../context/glossary.md#coordination)) and on [operational coordination](./operational-coordination.md#ubiquitous-language) |
| I02 | "production is not acceptance" | [Work Packages and execution](./work-packages-and-execution.md) | Close to [INV-09](../invariants.md#inv-09-outcomes-are-evidence-not-authority) (an outcome is evidence, not authority to advance) |
| I03 | "acceptance is not incorporation" | [Work Packages and execution](./work-packages-and-execution.md); above | None |
| I04 | "incorporation is not retirement permission" | Above, under incorporation | None |
| I05 | "retirement does not extinguish dependencies" | Above, under independent lifetimes; [Work Packages and execution](./work-packages-and-execution.md) for dependency meanings | None |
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
  replacing them."** The new abstraction is Undertaking. A reading, **Candidate**: with the pursuit named apart from
  its coordination arrangement, I01 no longer depends on a Mission
  existing, and I02 to I05 hold for a directly invoked Work Package as for
  a Mission-allocated one. The debrief does not spell this out.
- **The full statements are not in Wayfinder.** The one-line forms are all
  that is recorded.

## Critical review

**Proposed here** unless marked.

1. **The page's base is narrower than its title.** The section of the
   commission that governs it is missing but for one sentence of section
   13, and the Switchyard findings it was to incorporate are not held. What
   stands here is that sentence, three short paragraphs of the debrief and
   one figure. It should be re-read against
   section 14 when that is supplied.
2. **Three roles is a finding relayed, not examined.** "Do not assume a
   fourth role" is direction. Whether three suffice outside a
   version-controlled realisation cannot be tested from Wayfinder; the
   debrief's journeys mention "non-VCS coordination" (UJ13–15) but their
   text is not held. The independent-lifetimes list includes evidence,
   which has no role of its own: presumably evidence is placed under
   whichever role fits it in context. That is an inference.
3. **Direction and evidence point the same way but are not the same
   claim.** The research does not establish the lifetime hypothesis in
   general, and advises against formalising the five-part model or
   continued need with an owner. The debrief asks for independent
   lifetimes to be preserved as a design aid, and prescribes no mechanism.
   Held at that level the two do not conflict. They would conflict if a
   later page turned the five into a model, or dependency continuity into
   an exchange with an owner, on the strength of this direction alone.
4. **The glossary's standing and the debrief's verb differ.** The glossary
   marks Independent lifetimes a *Research hypothesis*; the debrief says
   "Preserve". The discrepancy is normative, not historical. It is
   recorded on the
   [reconciliation page](./untangled-kitty-reconciliation.md) and not
   resolved by editing either.
5. **The scope of the lifetime framing.** The research found two incident
   families that lifetimes do not explain. Non-interference (D08), I08 and
   "protect unrelated work during incorporation" cover similar ground in
   the debrief, but under separate headings. A design tested only against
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
   shows how thin a name is. Until the statements are supplied, the list
   should be cited by name only and not used to judge a design.
8. **Two numbering schemes beside two existing ones.** D and I now stand
   beside QA and INV. Without a stated relation, readers will merge them
   informally. The relation needs a decision, not an editorial tidy-up.

## Guarantees to establish in later capability assessment

Named only. Nothing here is assessed, and no existing repository or code
was examined. Each is a question a later assessment would have to answer
for any realisation, phrased from the debrief's statements.

- Whether the destination playing each role can be seen by the person who
  configured it, and by a participant who needs it.
- Whether a missing or inaccessible destination is reported distinctly
  from an empty one, in terms a participant can act on.
- Whether changing placement can leave two sets of records each taken as
  current, and how that would be noticed.
- Which upgrade and recovery guarantees are currently supported, so that
  "remain binding until explicitly changed" has something to bind.
- Whether an operation across destinations leaves each destination's
  outcome distinguishable after a partial success.
- Whether repeating an operation can duplicate or overwrite independent
  work without notice.
- Whether a contribution's identity and provenance survive the removal of
  the environment that produced it.
- Whether unrelated work is protected while an incorporation proceeds.
- Whether what a dependent requires remains available, or is substituted
  or renegotiated, when a resource is retired; and how a dependent learns
  of it.
- Whether resolving a location is kept apart from being authorised to act
  there.

## Open questions

Each question is stated in full under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)
on the reconciliation page.

| Id | Question, in short |
|---|---|
| [UK-12](./untangled-kitty-reconciliation.md#uk-12-material-not-received) | Section 14 of the commission: what did it go on to say, and are there later sections? Are the Switchyard findings to be brought into Wayfinder so that what the debrief relays can be checked? Will the full statements of D01–D27, I01–I08 and UJ01–UJ17 be supplied? |
| [UK-11](./untangled-kitty-reconciliation.md#uk-11-standing-of-independent-lifetimes-and-dependency-continuity) | Continued need: does the direction of 11 December answer the research's question? If so, who owes continued availability to whom, and should the glossary's *Research hypothesis* standing change? Open; this page takes no side. |
| [UK-15](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | Integration and incorporation: one concern or two, is incorporation an interaction between domains, and whose act is it? Retained open as the debrief asks. |
| [UK-38](./untangled-kitty-reconciliation.md#uk-38-standing-of-the-desiderata-and-the-semantic-invariants) | Should any of I01–I08 enter the INV register, and are D01–D27 a separate register of design aids beside QA? |
| [UK-18](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | Which "supported upgrade and recovery guarantees" does the debrief mean? Retained open as the debrief asks. |
| [UK-39](./untangled-kitty-reconciliation.md#uk-39-evidence-and-the-three-placement-roles) | Is evidence placed under one of the three roles by context, as inferred in the critical review? |
| UK-52 | How far the Architect's approval of the debrief extends (see Standing). Being added to the reconciliation page. |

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

- [Commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty.md):
  section 14 (title and first words only; received cut off); section 3
  (reconciliation, Switchyard "where available"); section 8 (the
  acceptance, incorporation and retirement distinctions); section 10
  (sessions and physical isolation); section 13 (independent lifetimes,
  lanes).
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
- Not held in Wayfinder: the Switchyard findings; the full statements of
  D01–D27, I01–I08 and UJ01–UJ17.
