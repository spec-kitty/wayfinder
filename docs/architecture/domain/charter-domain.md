---
title: Charter domain
description: The domain of shared ways of working - offering, selection and activation, values and creeds, adherence and proportionate enforcement, evolution, boundaries and exchanges.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, charter, governance, work-definition, values, enforcement, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: The proposed reconciliations (selection and activation, live governance, enforcement, scores) are marked for your review. Nothing here is ratified.
  - profile: kitty-maintainer
    guidance_text: This is the problem-space concern. Service terms (Pack, Activation, Active charter, pin) are referenced, not redefined; where the 8 December direction differs from them, both are shown.
  - profile: software-engineer
    guidance_text: Read the exclusions and the external-controls section. Charter says how work ought to be done; it does not coordinate work, model the organisation or itself enforce.
  - profile: innocent-bystander
    guidance_text: Charter is a shared catalogue of ways of working and help with choosing among them, not a rulebook machine. The examples show what that means outside software.
related:
  - architecture/domain
  - architecture/charter
  - architecture/domain/charter-collaboration
  - architecture/domain/charter-scenarios
  - architecture/domain/organisational-domain
  - architecture/domain/collaboration-catalogue
  - architecture/domain/behavioural-influence
  - plans/charter-composition
  - context/glossary
  - context/architect-direction-2026-12-07-operation-cartography
  - ref: context/architect-direction-2026-12-08-charter-cartography
    note: The commission whose work package D this page elaborates.
sidebar:
  order: 5
---

# Charter domain

The Charter domain is the concern of knowing how work ought to be done: which
ways of working and governance are available, which have been selected, which
apply here, and which reusable definitions say how an undertaking may be
conducted.

*View: domain decomposition.*

Standing: the concerns are stated in the handover (section 3.7). "Charter
domain" as the name of a problem-space domain is **Candidate**. The 8 December
material is **Direction** or an **Endorsed candidate** where marked, and an
adviser's **Proposed interpretation** otherwise
([commission](../../context/architect-direction-2026-12-08-charter-cartography.md#6-work-package-d--charter-domain-elaboration)).
Nothing on this page is ratified.

Four senses of "Charter" are in use and are kept apart:

1. this domain;
2. the [Charter logical responsibility](../charter.md);
3. the existing `spec-kitty-charter` repository and service;
4. a **Charter** as a set of ways of working deliberately selected and
   identified from an offering (**Direction**, 8 December; see the
   [glossary](../../context/glossary.md#charter-and-its-content)).

This page is about the first, and uses the fourth where it says "a Charter".

## Purpose and scope

People who work together carry knowledge about how to do it well: rules they
must follow, practices they have found useful, procedures for particular
situations, the words they use and the values they hold. They also carry
reusable descriptions of whole kinds of work, such as how a book goes from
manuscript to print. For any piece of work the practical question is which of
all this applies here. That question exists in every organisation, written
down or not.

Charter originated to share ways of working and to let actors choose the
approaches that suit their context. It is not primarily a compliance engine.
"Governance constrains legitimate discretion but does not replace contextual
judgement" (**Direction**, the Architect's clarification of 8 December;
transfer archive, `sources/wayfinder.md` § 8 December — Charter domain
elaboration: value-informed selection). The origin it builds on (30 November,
Architect-confirmed): "general-purpose organisational definition and
distribution of ways of working for humans, AI and conventional automation",
where actual use showed that "different organisational levels specify
guidelines, mandatory practices and remaining freedom of choice" (transfer
archive, `sources/actual-projects.md` § Charter — purpose and origins).

The handover's framing stands:

"Charter concerns applicable ways of working, governance, and reusable
definitions of how work may be conducted. It should remain independently
useful to humans, agents and conventional systems, without requiring the
adoption of a particular execution harness or the Mission Engine."

Relevant concerns, from the handover:

- "Charter offerings and packs."
- "Composition, legitimate adoption, activation and contextual resolution."
- "Rules, guidelines, practices, procedures and paradigms."
- "Roles as requested by reusable work definitions."
- "Mission types, lifecycle definitions, guards and assets."
- "Values, creeds and lexicons."

The 8 December direction adds selection support: value-informed help in
choosing ways of working, at establishment and during work.

Charter is not the only source of what binds or guides work. Governance may
derive from organisational, project, repository, undertaking, coordination
and work contexts, and guidance, obligations, decision authority, delegated
discretion, technical permission and mechanical enforcement are kept apart
(**Direction, 11 December 2026**; set out on
[contextual governance](./contextual-governance.md)). Charter's part is the
ways of working that apply, how strongly they bind and the kind of authority
a decision requires. Whether all applicable governance is Charter content is
**Open**
([UK-25](./untangled-kitty-reconciliation.md#uk-25-applicable-charter-or-applicable-governance)).
The Mission types among Charter's concerns are reusable coordination
knowledge, offered for selection and adaptation, and not prerequisites for
undertaking work (**Direction, 11 December 2026**).

## Boundaries

In one line: "Organisation supplies authority and context; Charter supplies
ways of working and selection support; coordination and execution apply them"
(**Proposed interpretation** by the design adviser, following the 8 December
direction; transfer archive, `sources/wayfinder.md` § Values, Creeds and
relationships).

| | |
|---|---|
| **Included** | What could be selected (the offering), what has been selected (a Charter), and what is in force where (activation); composing, selecting, activating and resolving guidance for a context; support for choosing among ways of working; values, creeds and the assessed effect of a way of working on them; expected adherence and the kind of enforcement a way of working calls for; reusable work definitions; the roles a definition asks for; vocabulary. |
| **Excluded** | Who holds a role or an authority: the [organisational domain](./organisational-domain.md). "Do not assume that Charter owns actual organisational topology or the allocation of decision rights to individual participants." What to pursue, and the set of undertakings: [strategic coordination](./strategic-coordination.md). "Do not expand Charter into organisational or portfolio management." Interpreting a lifecycle for a running undertaking: [operational coordination](./operational-coordination.md). Whether work complies, and observing or enforcing conduct: applicability is not compliance (see [proportionate enforcement](#proportionate-enforcement)). A Mission Proposal: "it does not belong in the Charter Service domain." |
| **Neighbours** | Every domain may ask what applies. The organisational domain supplies who holds an authority that a rule names. What each neighbour contributes and relies on is on [Charter's collaboration contracts](./charter-collaboration.md). |

Unresolved boundaries:

- **Its relation to the earlier subdomains.** The proposal of 2026-11-29 had
  Work definition and Governance, and said they "may legitimately share a
  coherent model in Charter". **Reading:** this domain is those two, with
  Objective moved to strategic coordination and authority moved to the
  organisational domain ([DA-04](./questions.md#da-04-the-charter-domain-work-definition-and-governance)).
- **Roles.** A definition may request a role. Who fills it is not Charter's
  to say ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)).
- **Legitimate adoption.** Adoption that is legitimate implies someone
  entitled to adopt. Who that is belongs to the organisational domain; what
  adoption means belongs here. The line is not drawn
  ([D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter)).
- **Hierarchy policy.** Restrictions on how work may be composed are held by
  Charter as governance, "not a model of the organisation"
  ([coordination semantics](../coordination-semantics.md#recursive-composition)).
  Pack hierarchy "need not match organisational hierarchy" (Architect-confirmed,
  1 December; transfer archive, `sources/actual-projects.md` § Charter —
  purpose and origins).

## Offering, selection and activation

The Architect's distinction of 8 December (**Direction**):

| | What it is | Archive wording |
|---|---|---|
| **Charter Offering** | The available ways of working, before contextual selection. | "Available collection of ways of working, before contextual selection." |
| **Charter** | Ways of working deliberately selected and identified from an offering. | "Deliberately selected and identified ways of working from an offering." |
| **Active Charter, contextual activation** | What applies in a context: the ways of working, the adherence expected and the enforcement. | "Establishes applicable ways of working, expected adherence and enforcement within a context." |

Sources: transfer archive, `sources/terminology.md` § Evolutionary decision
support and Charter; `sources/wayfinder.md` § 8 December — Charter domain
elaboration: value-informed selection.

Two kinds of selection are distinguished (**Direction**):

- **Establishment-time selection.** Choosing the ways of working that make up
  a Charter for an organisation or project, with interview assistance where
  useful.
- **Operational selection.** Choosing, during work, which applicable Charter
  material suits the situation at hand.

Both are decision support. "These are decision-support capabilities, not a
prescribed algorithm or automatic authorisation." Selection is not activation:
neither a recommendation nor an answer puts anything in force.

### Against the existing service design

The service material describes a chain (evidence: the Architect-supplied
documentation excerpts of 26 November, "not independently verified
implementation status"; transfer archive, `sources/actual-projects.md`
§ Governance domain and resolution):

> Pack offering (available artifacts) → Activation (presets, choices, policy)
> → Active charter (project governance) → Action context (mission, step,
> role) → Applicable artifacts + selected profile

with "Availability, adoption and applicability are distinct". Charter
ADR-0084, accepted on 5 December, makes "the service's stored activation
document" "the authoritative active charter" (evidence: Operation First Light
reconnaissance, documented intent and observed; transfer archive,
`sources/supporting/operation-first-light-reconnaissance.md`). In that design,
composing, adopting and activating are one write, and nothing records who
chose ([terms and boundaries](../../plans/charter-composition/terms-and-boundaries.md#where-todays-model-draws-the-lines)).

| 8 December concept | Nearest service concept | Difference |
|---|---|---|
| Charter Offering | Offering, made of packs | The service calls it "the buffet"; the direction adds "ways of working" and "before contextual selection". |
| Charter (selected and identified) | None as a separate thing | Selection and activation are one write in the service. The composition material's "Candidate Charter" and "Adoption decision" are the nearest candidates. |
| Active Charter, contextual activations | Activation; Active charter; Action context | The service records one Active Charter per project. The direction speaks of activations "within a project or context". |
| Operational selection | None | Contextual resolution determines what applies; it does not choose among approaches. |

**Proposed reconciliation, for the Architect's review.** Read the service's
activation as one realisation of *activation*, and its authoritative stored
document (ADR-0084) as the authority over what is in force for a project,
which the Architect's direction of 1 December already states ("The Charter
service is authoritative"). Treat *selection* as a distinct act whose result,
a Charter, could be identified and inspected without being in force. Leave
**Open** whether a context narrower than a project (an undertaking, a step, a
role) has its own activation, or whether "contextual activation" means
resolving one project activation in a context. The commission's caution
applies: "Do not assume that the current persistence model, project
cardinality or API terminology settles the conceptual domain model."

The term "Selected Charter" occurs in the commission and the archive's
indices, not in its source records, which say "selected Charter". This page
uses "a Charter" or "the selected Charter".

### Conceptual relationships

```mermaid
flowchart LR
    subgraph OF["Charter Offering"]
        EL["Offering elements<br/>practice, rule, guideline,<br/>procedure, paradigm, mission type"]
        REL["Relationships<br/>support, tension, exclusivity"]
        IMP["Impact assessments<br/>element against a value"]
    end
    VC["Values and creeds<br/>organisational, project, profile"]
    CH["Charter<br/>selected and identified"]
    AC["Active Charter<br/>project activation<br/>in the service"]
    CA["Contextual activation<br/>expected adherence,<br/>enforcement"]
    CX["Service context<br/>mission, step, role"]
    CW["Wider contexts<br/>organisation, project, repository,<br/>undertaking, coordination, work"]
    AG["Applicable guidance"]

    EL --- REL
    EL --- IMP
    IMP -.->|"assessed against"| VC
    EL -->|"establishment-time selection"| CH
    VC -.->|"inform"| CH
    CH -->|"activation"| AC
    CH -->|"contextual activation"| CA
    CW --> CA
    AC -->|"resolution"| AG
    CA -.->|"would shape"| AG
    CX --> AG
    VC -.->|"inform operational selection"| AG

    classDef established fill:#e0f0ea,stroke:#5a5a7a,color:#1a2333
    classDef direction fill:#e2ecf7,stroke:#5a5a7a,color:#1a2333
    classDef optional fill:#f7ebdc,stroke:#5a5a7a,color:#1a2333,stroke-dasharray: 5 5
    class EL,AC,AG,CX established
    class CH,CA,CW direction
    class REL,IMP,VC optional
```

Conceptual relationships, not a data model, a runtime dependency or a
sequence. Green boxes are established in the Charter service's design: a
project's activation, resolution of applicable guidance, and an action
context of mission, step and role. Blue boxes are **Direction** of
8 December: a selected Charter, contextual activation with expected adherence
and enforcement, and wider contexts, listed as the direction of 11 December
names them, whose activation is open
([DA-22](./questions.md#da-22-selection-activation-and-their-cardinality)). The service serves enforcement levels but does not
use them in resolution. Dashed boxes are optional annotations, and no entity
drawn is mandatory. The service already has some relationships
(`requires`, `suggests`, `tension`); support and exclusivity as relationships
are **Direction** without a service carrier.

## Values and creeds

What the Architect envisions (**Direction**, 8 December; transfer archive,
`sources/wayfinder.md` § Values, Creeds and relationships):

- organisational and project creeds, and per-profile creeds;
- organisational and repository values, as signed contextual preferences on a
  scale of [-1, 1];
- offering elements annotated with their impact on chosen values, from
  "strongly deters" to "strongly enables";
- relationships between offering elements: tension (competing), mutual
  support, and exclusivity.

"Prefer composable expressions of values and beliefs, interpreted
contextually, with sufficient expressiveness; a computationally simpler
initial version is acceptable." The Architect's example: "where extensibility
is not valued, favour empirical development and fewer speculative abstractions
rather than selecting compositional/creational patterns merely by convention."

**Values inform contextual judgement. They do not automatically prohibit
techniques.** Binding governance is a different thing: "technical protection
rules and legitimate authority remain binding" (**Direction (8 December
2026)**; transfer archive, `sources/wayfinder.md` § Proportionate enforcement
and purpose fidelity).

### AMMERSE as the starting vocabulary

AMMERSE (Agile, Minimal, Maintainable, Environmental, Reachable, Solvable,
Extensible) is "a preferred starting basis for the value vocabulary … not an
exclusive fixed taxonomy" (**Direction**, the Architect's follow-up of
8 December). The references, and what the archive says each supplies:

- [AMMERSE](https://www.ammerse.org/): weighted sets and trade-off reasoning.
- [Value-based Impact Analysis](https://patterns.sddevelopment.be/practices/ammerse_impact_analysis/):
  "subjective signed direct/indirect impact estimates with rationale", which
  "explicitly warns against apparent objectivity and heavyweight analysis".
- [Sociocracy 3.0 pattern guide](https://patterns.sociocracy30.org/all.html):
  "examples of contextual pattern adoption, organisational drivers, consent and
  evolving policies".

### Four things kept apart

The design adviser's separation (**Proposed interpretation**, 8 December):

| | What it says | Example |
|---|---|---|
| **Value preference** | How much a context wants a value, signed. | This project sets Extensible low. |
| **Artefact-to-value impact** | How an offering element affects a value, with a rationale. | A plug-in architecture strongly enables Extensible and deters Minimal. |
| **Value-to-value interaction** | How values bear on one another. | Pursuing Extensible tends to cost Minimal. |
| **Artefact-to-artefact relationship** | How offering elements bear on one another. | Two review practices compete; one practice requires another. |

Each statement may need qualifying by:

- **neutral versus unknown**: "no effect" is an assessment; "not assessed" is
  its absence, and the two must not be confused;
- **scope**: the organisation, repository, project or profile it holds for;
- **provenance**: who stated it, when, and on what basis;
- **uncertainty**: how sure its author is;
- **soft tension versus hard incompatibility**: competing practices may be
  combined with judgement; exclusive ones may not be. Both are distinct from
  binding governance.

The commission asks for these qualifiers directly ("Consider neutral versus
unknown, contextual scope, provenance, uncertainty, soft tension and hard
incompatibility"). The wording of the two pairs, neutral versus unknown and
soft tension versus hard incompatibility, comes from the adviser's "candidate
refinements (not ratified)". "A
simple weighted impact score plus relationship checks may suffice initially;
avoid assuming additive effects, mandatory graph search, or an exact solver."

### Establishment and selection support

Two intended uses (**Direction**): interview-assisted establishment of a
Charter for an organisation or project, and contextual selection of applicable
material during work, "using pathfinding or lightweight optimisation as
appropriate". No algorithm, graph storage or solver is chosen. Recommendations
must stay intelligible: "Selection advice must explain trade-offs, uncertainty
and applicable constraints; neither a score nor an interview response
constitutes activation authority" (**Proposed interpretation**, the design
adviser). An interview "should elicit intended benefit, acceptable enforcement
cost, scope and discretion" (same).

### Numbers as inputs, not as decisions

Signed value preferences and impact scores are admitted as inputs to
decision support, with lightweight optimisation where useful (**Direction**,
8 December; the adviser proposes "Use direct scoring initially"). A
recommendation still explains its rationale, alternatives and conflicts, and
no number decides or authorises. This is a reading, **proposed here**.

How this changed: the composition proposal of 3 December, whose direction the
Architect endorsed, said "Avoid reducing values to a simplistic numerical
ranking"
([proposal](../../context/charter-composition-proposal.md#4-values-inform-judgement)),
and the design-session material followed it with
[recommendations without scores](../../plans/charter-composition/discovery-and-elicitation.md#recommendations-without-scores).
The direction of 8 December admitted numbers as inputs; the reasoning of
3 December is kept for the output.

### Against the existing service

Evidence, not intent (Operation Rosetta
[R8](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r8-creeds-values-judgement.md),
at Charter `acb4b140b`, inspected):

- The service's design rule is "values inform, they never decide", and no
  value weight takes part in any resolution it performs today.
- Tension is "authored, never derived from the value impacts" (ADR-0028). This
  is compatible with keeping impact apart from relationships.
- The creed interview is a budget of "100 points to distribute" (ADR-0014
  D-4), not a signed scale. The two need reconciling.
- The relationship vocabulary has tension and its reconciliation; there is no
  mutual support or exclusivity relation, and "A paradigm is not an exclusion
  rule". The direction's "exclusivity" has no carrier.
- Profiles carry an "ethos", "not a list of weights"; the direction speaks of
  per-profile creeds. The terms are not reconciled.
- R8 asks the Architect: "Is 'a value-based preference never displaces a
  mandatory obligation' an intended principle?" The 8 December line
  "technical protection rules and legitimate authority remain binding" bears
  on it. **Open**; not answered here.

**Open** (archive): "Ownership of value declarations and revision
applicability remain open."

## Practice expressiveness

"Charter must express rationale, anti-patterns, contextual applicability and
level of adherence. Not every practice requires a change to the deliverable"
(**Direction**, the Architect's clarification of 8 December). The commission
lists twelve aspects. Not every artefact requires every annotation: most
practices will carry a few.

| Aspect | What it lets one say | Source standing |
|---|---|---|
| Rationale | Why the practice exists. | Direction (8 December) |
| Intended benefit | What it is meant to achieve, so that adherence can be told apart from benefit. | Commission; 3 December "purpose" among self-description dimensions (candidate) |
| Contextual applicability | When it is relevant or binding, as distinct from when it is desirable. | Direction (8 December) |
| Value impact | Which values it enables or deters, and how strongly. | Direction (8 December) |
| Relationships | What it supports, competes with or excludes. | Direction (8 December) |
| Prescribed or recommended conduct | What one does, and whether it is prescribed or recommended. | Commission |
| Known anti-patterns and misapplications | How it goes wrong. | Direction (8 December, "anti-patterns") |
| Expected adherence | The degree of conformity expected, distinct from observed conduct and from the enforcement response. | Direction (8 December, "level of adherence") |
| Enforcement type and degree | What response a deviation calls for. | Direction (8 December 2026) |
| Meaningful verification | What evidence would actually show the benefit, not merely the ritual. | Commission; candidate term in the archive's terminology |
| Cost of demonstrating adherence | What it costs to show conformity. | Commission; archive research vocabulary |
| Cost and consequences of enforcement | What enforcing it costs, and what follows. | Commission |

Five things are distinguished, and none implies the next:

- **desirable conduct**: what would be good to do;
- **obligation**: what must be done, because binding governance and authority
  say so;
- **observed adherence**: what was seen to be done;
- **meaningful verification**: evidence that bears on the intended benefit;
- **realised benefit**: whether the benefit actually came about.

"Procedural compliance is not evidence of fulfilment by itself" (**Proposed
interpretation**, the design adviser). The existing service cannot yet
express applicability and proportionality structurally: "`when` is prose …
enforcement levels are three fixed values" (evidence: Operation First Light
delivery mapping, L6; transfer archive,
`sources/supporting/operation-first-light-delivery-mapping-v2.md`). The three
levels are `required`, `lenient-adherence` and `advisory`
([R8](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r8-creeds-values-judgement.md), F5).

## Proportionate enforcement

"Architect endorsed distinguishing desirability, obligation and enforcement,
with actor discretion over retrospective remediation costs unless binding
policy requires otherwise" (**Direction (8 December 2026)**; transfer
archive, `sources/wayfinder.md` § Proportionate enforcement and purpose
fidelity). A deviation from preferred conduct does not by itself warrant
blocking progression or retrospective remediation.

Candidate responses to a deviation, "not necessarily a linear hierarchy":

| Response | What it does |
|---|---|
| No intervention | Nothing; the deviation is within discretion. |
| Observation | The deviation is noted, for later reading. |
| Advice | The participant is told of a better way, and keeps the choice. |
| Justification | The participant is asked to give the reason. |
| Referral | The matter goes to whoever holds the authority to decide. |
| Blocking | Progression is refused until the condition is met. |

These are exploratory categories, not a ratified hierarchy. "No universal
enforcement taxonomy, test policy or implementation ratified." Choosing among
them weighs scope, timing, authority, exceptions and remediation cost. The
value impact of enforcing a practice is assessed separately from the value
of adopting it.

- **Discretion.** Actors keep discretion over remediation cost unless binding
  policy requires otherwise. Guidance should say *when* exercising discretion
  is appropriate, not merely that discretion exists (commission). The
  coordinating agent's witness account gives the failure: "Discretion exists
  but is not exercised … say when `warn` is appropriate" (transfer archive,
  `sources/supporting/orchestrator-friction-analysis.md`, L2).
- **Four layers.** Declared governance (what is written), interpreted
  governance (what participants take it to mean), technical enforcement (what
  mechanisms actually do) and observed conduct (what was done) can each
  differ from the others (**Proposed interpretation**, 8 December; transfer
  archive, `sources/wayfinder.md` § Charter — enforcement evidence and research
  boundary).
- **Technical permission is not authority.** "Technical capability does not
  confer delegated authority." A mechanism that can block or bypass does not
  thereby hold the right to decide. Guidance, obligation, decision authority,
  delegated discretion, technical permission and mechanical enforcement are
  six different things (**Direction, 11 December 2026**;
  [contextual governance](./contextual-governance.md#six-things-kept-apart)).

Counterexamples where strictness is right are kept on
[Charter scenarios](./charter-scenarios.md); the objective is "contextual
expressiveness, not a new universal preference for weak governance".

**Proposed reconciliation, for the Architect's review.** This page excluded
"Whether work complies: applicability is not compliance", while the 8 December
direction says "Active Charter determines ways of working and type/level of
enforcement". Both hold if Charter *expresses* the adherence expected and the
kind of enforcement a practice calls for, and others *observe* conduct and
*enforce*: participants, operational coordination, operational awareness,
guards realised in tools or infrastructure, and reviewers. Charter then says
what response a deviation calls for; it does not find that work complied, and
it does not apply the response. The exclusion is kept in that narrower form.

This takes up the open question "Force of guidance" on
[interaction semantics](./interaction-semantics.md#open-questions): the
difference between guidance that binds and guidance that advises is carried
by expected adherence and enforcement type, as part of what applies.

## External controls

"Not every practice requires a change to the deliverable: checks and balances
may be provided by external actors/systems, and restrictions may reside at
infrastructure level" (**Direction**, 8 December). The commission asks for six
things to be kept apart:

| | Question it answers | Illustration (**proposed here**): a protected main branch |
|---|---|---|
| Subject of guidance | Whose conduct, or what artefact, is concerned? | Contributors merging changes |
| Intended guarantee | What must be true? | Nothing reaches main unreviewed |
| Evidence provider | What shows it? | The hosting platform's review record |
| Enforcement mechanism | What makes it so? | Branch protection |
| Responsible authority | Who may decide, waive or change it? | Whoever the organisation entrusts with repository governance |
| Actor exercising contextual judgement | Who weighs it in the moment? | The reviewer and the person merging |

The archive's own list has four (subject, evidence provider, enforcement
location, authority); "intended guarantee" and "actor exercising contextual
judgement" are the commission's. **Assess existing guarantees before proposing
application-level mechanisms**: "assess existing external guarantees before
adding product code or tests". The existing service cannot say that a
practice is "met by / defined in X outside Charter" (evidence: First Light
delivery mapping, L5). A capability need not mean new software
([evolutionary assessment](../../handbook/evolutionary-assessment.md#a-capability-need-not-mean-new-software)).

## Evolution and applicability

Ways of working change while work is under way. The commission asks for these
to be investigated; none is settled.

| Change | What it raises |
|---|---|
| A new offering revision is published | Does a selected Charter that used the earlier revision change? Who is told? |
| The selected ways of working change | Is the change a new selection, needing the same authority as the first? |
| A contextual activation changes | What happens to undertakings in flight under it? |
| Revised guidance during an ongoing undertaking | Does it apply at once, at a boundary, or not until adopted? |
| Historical evidence against present applicability | Work done under earlier guidance is judged against what applied then, not what applies now. |
| Continuity of required guidance | Guidance an undertaking relies on stays available, or is replaced or explicitly renegotiated. |
| Authorised transitions and exceptions | Who may grant a transition period or an exception, and how it is recorded. |
| Reassessment and unlearning | A relevant change (in values, offering, evidence or context) prompts reassessment, including retiring practices that no longer serve. |

"Revision selection is a governance concern, not merely a version-management
operation." "Do not assume universal revision pinning or universal immediate
adoption" (commission; these words are the commission's, not the archive's).

The sources disagree:

- **1 December (Direction).** "Governance is live: a pack update takes effect
  at once for every project that uses the pack, and work in flight sees the
  change" ([Charter](../charter.md#live-governance-and-historical-provenance)).
  The service implements live inheritance by default (ADR-0085 d1); its "pin"
  is a pack version label, which is not honoured (evidence: First Light
  reconnaissance). That pin is not the commission's "revision pinning".
- **3 December.** Composition scenario S6: "The guidance in force stays as
  adopted until the human adopts the new candidate"
  ([S6](../../plans/charter-composition/scenarios.md#s6-a-pack-is-updated-after-adoption)).
- **8 December.** Revision selection is a governance concern; neither pinning
  nor immediate adoption is universal.

**Proposed reconciliation, for the Architect's review.** Live governance
remains the default reading of how governance in force reaches work in
flight, as the 1 December direction says. Which revision is in force, and
whether a revision is taken up at once, at a boundary or only on adoption, is
itself a governance decision made by whoever holds the authority, and may
differ by context. Live adoption is then one such decision, and the default,
not a universal property. Historical provenance stays a separate capability
beside it. Whether a reusable definition that work in flight follows, such as
a Mission type, changes under that work stays **Open**
([D-07](../../plans/open-decisions.md#d-07-definition-revision-binding), stated
there for a running Mission).

## Ubiquitous language

Meanings are in the [glossary](../../context/glossary.md), and for terms that
Charter owns, in Charter's own glossary, which the Wayfinder glossary points
to. Component-owned terms are referenced, not redefined
([ways of working](../../operations/ways-of-working.md#terms-and-shared-language)).
Research vocabulary in the shared glossary (for example Goodhart Agent or
performative adherence) is not part of this domain's language.

| Concept | Standing | Where it is defined |
|---|---|---|
| Pack, Offering, Activation | Charter's terms. The service's activation merges selection and activation; the 8 December direction separates them. | [Charter and its content](../../context/glossary.md#charter-and-its-content) |
| Charter Offering, Charter (selected), contextual activation | Direction (8 December), candidate domain concepts | [Charter and its content](../../context/glossary.md#charter-and-its-content) |
| Active Charter | Confirmed (2026-12-01), reported from Charter; cardinality per project or per context is open | [Active Charter](../../context/glossary.md#coordination) |
| Establishment-time selection, operational selection | Direction (8 December) | This page |
| Value, value preference, creed, impact assessment, relationship | Direction (8 December); qualifiers proposed | [Values and creeds](../../context/glossary.md#values-and-creeds) |
| Contextual applicability, adherence level, proportionate enforcement | Candidate domain concepts; proportionate enforcement is an endorsed candidate | [Enforcement and adherence](../../context/glossary.md#enforcement-and-adherence) |
| Mission type, Mission definition | Confirmed; their relation is open | [Coordination](../../context/glossary.md#coordination) |
| Lifecycle, Guard (on a transition) | Founding sources; ruling C-25 | [Coordination](../../context/glossary.md#coordination) |
| Asset | Founding sources | [Execution](../../context/glossary.md#execution) |
| Guide, Signpost, Signal, Guard | Confirmed distinctions (2026-12-07). Guard is wider than a condition on a transition. | [Behavioural influence](../../context/glossary.md#behavioural-influence); explained on [guides, signposts, signals and guards](./behavioural-influence.md) |
| Composition, adoption, contextual resolution | Named in the handover; candidates in the [composition material](../../plans/charter-composition/terms-and-boundaries.md) | Named, not defined |
| Rule, guideline, practice, procedure, paradigm | Named in the handover | Named, not defined |
| Lexicon | Named in the handover | Named, not defined |
| Role (as requested by a work definition) | Named in the handover | Named, not defined |

Distinctions to preserve, from the [handbook](../../handbook/distinctions.md):
governance applicability and compliance; guidance and judgement; vocabulary
availability and contextual meaning; work definition and coordination. The
8 December material adds: offering, selection and activation; desirability,
obligation and enforcement; observation and obligation.

## Roles

A role here is a part played in relation to guidance. It is not a person, a
profile, a reader persona or a component. Separately, Charter's *content*
includes roles that a work definition asks for; those are concepts of this
domain, not roles in it.

| Role | Meaning | Standing |
|---|---|---|
| Whoever authors guidance | Writes what could be selected, and may annotate it (impact, relationships). | Proposed here, from "offerings and packs" |
| Whoever selects at establishment | Decides which ways of working make up a Charter for an organisation or project. The decision needs authority, which the organisational domain locates. | Proposed here, from "legitimate adoption" and the 8 December direction |
| Whoever activates | Puts a selected Charter in force for a context. May be the same party as the one who selects. | Proposed here; who holds the authority is open ([D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter)) |
| Whoever selects during work | Chooses among applicable approaches in the situation at hand, within the discretion governance leaves. | Proposed here, from "operational selection" (Direction, 8 December) |
| Interview facilitator | Helps a person establish a Charter by asking and explaining. Agents may facilitate, "but must not own its authoritative answers or adoption decisions". | Endorsed direction of the [3 December proposal](../../context/charter-composition-proposal.md#motivation); Proposed here as a role |
| Whoever declares values | States the values and creeds of an organisation, project or profile. | Ownership **Open** (8 December) |
| Whoever consults | Asks what applies and reads the answer: "Any client, agent or human" ([Charter](../charter.md#what-usable-on-its-own-means)). | Direction (answer 3, 2026-12-01) |

## Responsibilities

What the domain must accomplish (semantic responsibility; no service, store or
file layout is implied):

- Say what applies to a piece of work in its context
  ([INV-02](../invariants.md#inv-02-charter-determines-what-applies)), with
  the adherence expected and the kind of enforcement it calls for
  (enforcement part **Proposed here**; DA-24).
- Say why it applies: where each item came from. **Proposed here.**
- Hold reusable definitions of how work may be conducted, so that a new kind
  of work needs a new definition and not a new engine.
- Let governance be composed from several sources without the sources having
  to know each other. **Proposed here.**
- Stay useful on its own, to a person with no tooling at all.

Candidate capabilities from the 8 December material (**Proposed
interpretation**, the design adviser's list):

- maintain offering annotations: impact assessments and relationships;
- resolve contextual values and creeds;
- recommend coherent selections, at establishment and during work;
- explain tensions and trade-offs;
- establish authorised activations (a reading, **proposed here**: Charter
  records the authority an activation rests on; it does not hold that
  authority);
- reassess on relevant change.

Decisions it concerns: what a definition or rule says, and what a deviation
from it calls for. It does not decide whether work may progress, whether work
complied, or who may approve. How these capabilities might be realised, and
by what, is on
[capabilities and realisations](./capabilities-and-realisations.md#existing-charter-correlation).

Relevant expectations: INV-02;
[QA-12](../quality-attributes.md#qa-12-adoptability) and
[QA-08](../quality-attributes.md#qa-08-composability); the candidate
guarantees `CG-1` to `CG-10` of the
[composition material](../../plans/charter-composition/candidate-guarantees.md),
which stay outside the registers. None is added.

## Incoming events and notifications

Identifiers refer to the [collaboration catalogue](./collaboration-catalogue.md).
The full set, with the material interactions they form, is on
[Charter's collaboration contracts](./charter-collaboration.md).

| Exchange | Candidate origin | Why it matters here | Resulting obligation or decision |
|---|---|---|---|
| X-29 Contextual guidance request | Any client, in any domain | Someone needs to know what applies. | Answer with what applies and why, or say why it cannot be resolved. |
| X-42 Selection advice request | Whoever selects, at establishment or during work | Someone wants help choosing ways of working. | Answer with intelligible advice; decide nothing. |
| X-43 Preference answers | The person whose preferences they are | Answers shape a candidate Charter. | Keep them as given, with provenance; never infer an answer. |
| X-44 Charter selection decision | Whoever holds authority to establish the Charter | A Charter is selected and identified. | Record the selection and the authority it rests on. It is not yet in force. |
| X-30 Change to adopted governance | Whoever holds authority over the governance in force | What is in force changes. | The change takes effect as the governance decision says; live adoption is the proposed default (DA-23, proposed reconciliation; see [evolution and applicability](#evolution-and-applicability)). |
| X-45 Value or creed declaration | Owner open | The values that inform selection change. | Reassess selections that rest on them. |
| X-31 Offering revision | Pack authors | What could be selected changed. | Uncertain: whether those who selected the earlier revision must be told. |
| X-46 Offering annotation | Offering authors or assessors | An impact assessment or relationship changed. | Uncertain: may be a form of X-31. |
| X-13 Authority change | Organisational domain | A rule that names an authority still names it; who holds it changed. | None for the rule. Charter does not record the holder. |

## Outgoing events and notifications

| Exchange | Potential consumers | Meaning | Authority it represents |
|---|---|---|---|
| X-16 Applicable guidance | Any client; coordination; collaborative execution | What applies here, now, with the adherence expected and the kind of enforcement (the latter **proposed here**). | The authority of the governance in force. Guidance informs judgement "without silently assuming decision-making authority" ([distinctions](../../handbook/distinctions.md)). |
| X-17 Definition revision | Operational coordination; pack users | A reusable definition changed. | The author's, over the definition. |
| X-18 Governance change | Operational coordination; collaborative execution; operational awareness | The governance in force changed. | A fact about a decision made by whoever adopted. |
| X-19 Resolution diagnostics | Whoever asked; pack authors | Why guidance resolved as it did. | None. |
| X-36 Interview definition | Whoever selects; an interview facilitator | The questions relevant to establishing a Charter here. | None. |
| X-37 Candidate Charter | Whoever selects at establishment | A proposed selection with rationale, alternatives, conflicts and what it would bring into force. | None: advice, not in force. |
| X-38 Approach recommendation | Whoever selects during work | Which applicable approaches suit this situation, and why. | None: advice. |
| X-39 Tension explanation | Whoever selects; whoever activates | Where selected elements compete, support or exclude one another. | None. |
| X-40 Reassessment notice | Whoever selected or activated; the relevant authority holder | A relevant change may make a selection or activation unsuitable. | None: a request for attention, not for a decision. |

## Collaboration and decision boundaries

- **With the organisational domain.** "Charter may prescribe that a particular
  decision requires architectural approval. The organisational domain
  determines who holds the applicable architectural authority." A rule names a
  kind of authority; it does not name a person. "Charter may prescribe
  required approval practices without owning the identity of the authority
  holder" (**Proposed interpretation**, the design adviser, 7 December;
  transfer archive, `sources/wayfinder.md` § Strategic versus operational
  coordination).
- **With operational coordination.** Charter defines; coordination interprets.
  A declared lifecycle state and its meaning belong to the definition; the
  current state of work in progress belongs to coordination (ruling C-25,
  stated for a running Mission).
- **With strategic coordination.** Charter may guide how to plan and choose.
  It holds no Goals, Objectives or priorities.
- **With collaborative execution.** Participants read applicable guidance,
  directly or in a form adapted to their tools, and choose within the
  discretion it leaves. Adapting guidance to a tool is not deciding what
  applies.
- **With operational awareness.** Observed conduct and signals are evidence
  for reassessment. A signal carries no obligation to respond, and "An
  obligation to consider information does not imply an obligation to follow
  its recommendation" (transfer archive, `sources/wayfinder.md` § Guides,
  signposts, signals and guards, 7 December).
- **A separate undertaking.** Aligning the existing Charter service with
  this intent is an independent undertaking, which the handover keeps
  separate. This page cites the service as evidence and investigates no
  implementation.

Contributions, reliances and the material interactions are on
[Charter's collaboration contracts](./charter-collaboration.md).

## Examples and scenarios

- **Workplace safety.** The plant's lockout procedure, the rule that guards
  are never bypassed, the standard way a safety training course is run, and
  the vocabulary ("near miss", "lost-time injury") are all Charter concerns.
  The rule may say that restarting a line "needs supervisor approval". It does
  not say that Dana is tonight's supervisor.
- **Wayfinder.** The ratified [ways of working](../../operations/ways-of-working.md)
  are Wayfinder's ways of working, held as a page. They are "the reference
  case for composing a Charter and assessing it", and are useful with no
  tooling at all.
- **A publishing house.** "How we take a book from manuscript to print" is a
  reusable definition. The libel policy applies to every memoir; whether this
  memoir was cleared is a different question.

The twelve scenarios of the commission, with counterexamples where strictness
is legitimate, are on [Charter scenarios](./charter-scenarios.md). The archive
holds no non-software example of proportionate enforcement or of a value
scale; none is invented here.

## Open questions

- The relation to Work definition and Governance, and where "permissions" go ([DA-04](./questions.md#da-04-the-charter-domain-work-definition-and-governance)).
- Binding requested roles to holders ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)).
- How "Mission type" and "Mission definition" relate ([DA-09](./questions.md#da-09-mission-type-mission-definition-and-the-founding-wording)).
- The composition questions `CQ-1` to `CQ-26` stay where they are, in the
  [composition material](../../plans/charter-composition/questions-and-approaches.md).
- Existing open decisions: [D-07](../../plans/open-decisions.md#d-07-definition-revision-binding) and
  [D-13](../../plans/open-decisions.md#d-13-authority-over-the-active-charter).
- **Cardinality of activation.** One Active Charter per project, as the
  service records, or contextual activations narrower than a project?
- **Selection as a distinct record.** Must a selected Charter be identifiable
  and inspectable apart from its activation, and who may select it?
- **Ownership of value declarations.** Who may declare organisational,
  project and profile values and creeds?
- **Score semantics.** How a signed preference, a budget of points and an
  impact score relate; whether effects may be added; how neutral and unknown
  are told apart.
- **Exclusivity.** How the direction's "exclusivity" relates to the service's
  "A paradigm is not an exclusion rule", and whether hard incompatibility
  differs from binding governance.
- **Values against obligations.** Whether "a value-based preference never
  displaces a mandatory obligation" is an intended principle (R8).
- **Enforcement responses.** Whether the six candidate responses are the
  right categories, and who chooses among them for a given deviation.
- **Revision applicability.** The proposed reconciliation of live governance
  with revision selection, above.
- **Expressing enforcement.** The proposed reconciliation of "applicability is
  not compliance" with the Active Charter determining enforcement, above.

## Traceability

- [Commission of 2026-12-08](../../context/architect-direction-2026-12-08-charter-cartography.md), sections 6 and 13.
- [Reconciliation commission of 2026-12-11](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#governance-and-authority): the contexts of governance and the six distinctions, set out on [contextual governance](./contextual-governance.md); Mission Types as reusable coordination knowledge.
- Transfer archive (not published), `sources/wayfinder.md` § 8 December — Charter domain elaboration: value-informed selection, and its subsections; § Charter — enforcement evidence and research boundary.
- Transfer archive, `sources/terminology.md` § Evolutionary decision support and Charter.
- Transfer archive, `sources/actual-projects.md` § Charter — purpose and origins; § Governance domain and resolution.
- Transfer archive, `sources/supporting/operation-first-light-reconnaissance.md` and `operation-first-light-delivery-mapping-v2.md` (evidence on ADR-0084, ADR-0085 and expressiveness gaps).
- [Handover](../../context/architect-direction-2026-12-07-operation-cartography.md), sections 3.2, 3.7 and 8.
- [Charter](../charter.md): the logical responsibility, with the directions of 2026-12-01.
- [Direction on the Charter undertaking](../../context/architect-direction-2026-12-05-charter-undertaking.md), 2026-12-05.
- [Preference-driven Charter composition](../../plans/charter-composition/README.md): design-session material, 3 December.
- [Operation Rosetta R8](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/r8-creeds-values-judgement.md): evidence on values, creeds and enforcement levels.
- [Ways of working](../../operations/ways-of-working.md#charter): composing, approving, activating and consuming kept apart.
