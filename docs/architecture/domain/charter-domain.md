---
title: Charter domain
description: The domain of shared ways of working - offering, selection and activation, values, adherence and proportionate enforcement, authority, evolution and collaboration.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, charter, governance, values, enforcement, intended-architecture]
audience:
  - profile: architect
    guidance_text: Statements marked Candidate are proposed readings, not decisions. Open matters are linked to the worklist and not argued here.
  - profile: kitty-maintainer
    guidance_text: This is the problem-space concern, not a description of the existing service. Observations of the service are research and are linked under Sources.
  - profile: software-engineer
    guidance_text: Read the boundaries and the external-controls section. Charter says how work ought to be done; it does not coordinate work, model the organisation or itself enforce.
  - profile: innocent-bystander
    guidance_text: Charter is a shared catalogue of ways of working and help with choosing among them, not a rulebook machine. The examples have no software in them.
related:
  - architecture/domain
  - architecture/domain/contextual-governance
  - architecture/domain/organisational-domain
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/collaboration-catalogue
  - architecture/domain/scenarios
  - architecture/logical-architecture
  - adr/0004-core-adapts-to-the-intended-charter-and-events-contracts
  - plans/charter-composition
  - context/glossary
  - context/architect-direction-2026-12-08-charter-cartography
  - context/architect-direction-2026-12-01-wayfinder-and-charter
sidebar:
  order: 5
---

# Charter domain

*View: domain decomposition.*

The Charter domain is the concern of knowing how work ought to be done: which
ways of working are available, which have been selected, which are in force
in a context, and which reusable recipes say how a kind of work may be
conducted.

"Charter" is used in four senses, and a page says which it means when that
matters: this domain; the Charter responsibility of the
[logical architecture](../logical-architecture.md); the existing repository
and service of that name; and *a* Charter, a set of ways of working selected
from an offering. This page is about the first and says "a Charter" for the
last. Terms are defined in the [glossary](../../context/glossary.md).

Statements marked **Decided** are the Architect's direction; **Candidate**
marks a proposed reading. The marks are explained on the
[domain hub](./README.md#standing-of-statements).

## Purpose and scope

People who work together carry knowledge about how to do it well: rules they
must follow, practices they have found useful, procedures for particular
situations, the words they use and the values they hold. They also carry
reusable descriptions of whole kinds of work, such as how a book goes from
manuscript to print. For any piece of work the practical question is which
of all this applies here. That question exists in every organisation,
written down or not.

Charter exists to share ways of working and to let actors choose the
approaches that suit their context. It is not primarily a compliance engine:
"Governance constrains legitimate discretion but does not replace contextual
judgement" (**Decided**,
[direction of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md)).
In practice, different levels of an organisation set guidelines, mandatory
practices and the freedom of choice that remains.

Charter gives know-how for doing work, as Wayfinder gives knowledge about
the architecture. It stays useful on its own, to "any client, agent or
human", without a particular execution tool or coordination arrangement.
The test of that is a scenario and not a list of features: "can this be used
to achieve my goal/describe how to do it?" (**Decided**,
[interview of 1 December 2026](../../context/architect-interview-2026-12-01.md)).

Charter is one source of what governs work, not the only one. Expectations
also come from the organisation, the place where work is done, the
Undertaking and the work itself, and they are combined as
[contextual governance](./contextual-governance.md#contexts-that-govern-work)
describes.

Charter also holds and offers Mission Types. A Mission Type is a reusable
coordination recipe. It is advisory unless governance requires it, and it is
never a prerequisite for undertaking work (**Decided**; the concept is on
[undertakings and coordination](./undertakings-and-coordination.md#mission-types)).
Whether recipes and binding governance should be told apart inside Charter
is an
[open decision](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter).

## Boundaries

In one line: the organisation supplies authority and context; Charter
supplies ways of working and help with selecting them; coordination and
execution apply them (**Candidate**).

| | |
|---|---|
| **Included** | What could be selected (the offering), what has been selected (a Charter) and what is in force where (activation). Composing, selecting, activating and resolving guidance for a context. Support for choosing among ways of working. Values, creeds and the assessed effect of a way of working on them. The adherence expected and the kind of enforcement a way of working calls for. Reusable recipes, the roles a recipe asks for, and vocabulary. |
| **Excluded** | Who holds a role or an authority: the [organisational domain](./organisational-domain.md#decision-authority). A rule may say that a restart "needs supervisor approval"; it does not say who tonight's supervisor is. What to pursue: [strategic coordination](./strategic-coordination.md). Coordinating or performing work, including following a recipe for work in progress: [operational coordination](./operational-coordination.md) and [collaborative execution](./collaborative-execution.md). Finding that work complied, and observing or enforcing conduct: applicability is not compliance. |

Charter does not model the organisation. A hierarchy of packs expresses
tiers of governance; it need not match the organisation's hierarchy
(**Decided**, 1 December 2026).

## Responsibilities

What the domain must accomplish. No service, store or file layout is
implied.

- Say what applies to a piece of work in its context, with the adherence
  expected and the kind of enforcement it calls for.
- Say why each item applies: where it came from.
- Hold reusable recipes for kinds of work, so that a new kind of work needs
  a new recipe and not new machinery.
- Let ways of working be composed from several sources without the sources
  having to know each other.
- Support selection, at establishment and during work, with advice that
  explains its trade-offs.
- Make changes to what is in force known, and keep what applied earlier
  reconstructible.
- Stay useful on its own, to a person with no tooling at all.

The decisions it concerns are what a rule or recipe says and what a
deviation from it calls for. It does not decide whether work may progress,
whether work complied, or who may approve. The capabilities that follow from
these responsibilities are in the
[capability view](./capabilities-and-realisations.md#capabilities).

## Offering, selection and activation

Three things are kept apart (**Decided**, 8 December 2026):

| | What it is |
|---|---|
| **Charter Offering** | The available ways of working, before any selection for a context. |
| **Charter** | Ways of working deliberately selected and identified from an offering. |
| **Activation** | What is in force in a context: the ways of working, the adherence expected and the enforcement. The governance in force is the Active Charter. |

Selecting puts nothing in force. That is why the distinction matters: a
selected Charter can be inspected and discussed before anyone with authority
activates it, and a different party may have to act.

Two kinds of selection are distinguished (**Decided**):

- **Establishment-time selection.** Choosing the ways of working that make
  up a Charter for an organisation or project, with an interview where that
  helps.
- **Operational selection.** Choosing, during work, which applicable
  material suits the situation at hand.

Both are decision support: "not a prescribed algorithm or automatic
authorisation". Neither a recommendation nor an answer to an interview
question activates anything.

```mermaid
flowchart LR
    subgraph OF["Charter Offering"]
        EL["Offering elements<br/>practice, rule, guideline,<br/>procedure, paradigm, recipe"]
        AN["Annotations<br/>impact on values,<br/>relationships"]
    end
    VC["Values and creeds"]
    CH["Charter<br/>selected and identified"]
    AC["Activation<br/>in force in a context"]
    CX["Context of the work"]
    AG["Applicable guidance<br/>with expected adherence"]

    EL --- AN
    AN -.->|"assessed against"| VC
    EL -->|"establishment-time selection"| CH
    VC -.->|"inform"| CH
    CH -->|"activation, by an authority"| AC
    AC -->|"resolution"| AG
    CX --> AG
    VC -.->|"inform operational selection"| AG
```

*Conceptual relationships. It is not a data model, a runtime dependency or a
sequence. Dashed lines are optional: no annotation is mandatory.*

Whether a context narrower than a project has an activation of its own, and
whether a selected Charter is kept as a thing apart from its activation, are
[left to solution design](../../plans/open-decisions.md#left-to-solution-design).

## Authority and local copies

What is in force for a context is authoritative in one place. "The Charter
service is authoritative." A local copy "may serve discrepancy detection,
recovery, comparison, or offline availability. It does not constitute a
competing source of authority" (**Decided**,
[direction of 1 December 2026](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md)).
This is one case of the general rule that authority over a meaning follows
domain responsibility, and that a consumer's copy is a derived
representation
([ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md)).

Four things are kept apart:

| | |
|---|---|
| Authority over the applicable Charter | The Charter service |
| Responsibility for maintaining local copies | Not allocated |
| Responsibility for detecting and communicating discrepancies | Not allocated |
| Authority to decide how to respond to a discrepancy | The operator |

Deciding how to respond is not choosing which copy is authoritative.
Possible responses "include investigating the discrepancy, accepting an
intentional change, restoring an earlier configuration through an authorised
operation, or suspending affected work". Not every client has to keep a
local copy. Who carries the two unallocated responsibilities is
[left to solution design](../../plans/open-decisions.md#left-to-solution-design).

Charter publishes an intended, governed contract, and Core adapts to it
(**Decided**,
[ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md);
see
[the direction of adaptation](../logical-architecture.md#contracts-and-the-direction-of-adaptation)).
Adapting is not blind compliance: a consumer may show, with evidence, that
the contract has a real defect. These statements say where authority lies
and which way adaptation runs. They do not say that any existing
implementation already delivers the responsibilities on this page. The
standing of the existing service as that contract is an
[open decision](../../plans/open-decisions.md#the-contracts-core-adapts-to).

## Values and creeds

Charter supports selection with values (**Decided**, 8 December 2026):

- creeds for an organisation, a project and a profile;
- values of an organisation or a place of work, as signed preferences on a
  scale from -1 to 1;
- offering elements annotated with their impact on chosen values, from
  "strongly deters" to "strongly enables";
- relationships between offering elements: tension, mutual support and
  exclusivity.

**Values inform contextual judgement. They do not automatically prohibit
techniques.** Binding governance is a different thing: "technical protection
rules and legitimate authority remain binding". The Architect's example:
where extensibility is not valued, favour empirical development and fewer
speculative abstractions over patterns chosen by convention. A value
preference does not displace an obligation (**Candidate**).

The starting vocabulary for values is
[AMMERSE](https://www.ammerse.org/) (Agile, Minimal, Maintainable,
Environmental, Reachable, Solvable, Extensible). It is a preferred starting
basis, "not an exclusive fixed taxonomy".

Four kinds of statement are kept apart (**Candidate**):

| | What it says | Example |
|---|---|---|
| **Value preference** | How much a context wants a value, signed. | This project sets Extensible low. |
| **Impact of an element on a value** | How an offering element affects a value, with a reason. | Keeping every draft strongly enables Maintainable and deters Minimal. |
| **Interaction between values** | How values bear on one another. | Pursuing Extensible tends to cost Minimal. |
| **Relationship between elements** | How offering elements bear on one another. | Two review practices compete; one practice requires another. |

A statement of any kind may need to say what it holds for (its scope), who
stated it and on what basis, and how sure its author is. Two further
distinctions keep advice honest. "No effect" is an assessment; "not
assessed" is its absence. A soft tension leaves two practices combinable
with judgement; a hard incompatibility does not.

Numbers are inputs, not decisions (**Candidate**). A simple weighted score
with relationship checks may be enough to begin with; additive effects, a
mandatory graph search and an exact solver are not assumed. Advice "must
explain trade-offs, uncertainty and applicable constraints; neither a score
nor an interview response constitutes activation authority". An interview
elicits the intended benefit, the acceptable cost of enforcement, the scope
and the discretion wanted.

Who may declare values, and how scores are combined, are
[left to solution design](../../plans/open-decisions.md#left-to-solution-design).

## Practice expressiveness

"Charter must express rationale, anti-patterns, contextual applicability and
level of adherence. Not every practice requires a change to the deliverable"
(**Decided**, 8 December 2026). A practice may say any of the following.
Most will carry a few.

| Aspect | What it lets one say |
|---|---|
| Rationale | Why the practice exists. |
| Intended benefit | What it is meant to achieve, so that adherence can be told apart from benefit. |
| Contextual applicability | When it is relevant or binding, as distinct from when it is desirable. |
| Value impact | Which values it enables or deters, and how strongly. |
| Relationships | What it supports, competes with or excludes. |
| Prescribed or recommended conduct | What one does, and whether it is prescribed or recommended. |
| Known anti-patterns | How it goes wrong. |
| Expected adherence | The conformity expected, distinct from observed conduct and from the response to a deviation. |
| Enforcement type and degree | What response a deviation calls for. |
| Meaningful verification | What evidence would show the benefit and not merely the ritual. |
| Cost of demonstrating adherence | What it costs to show conformity. |
| Cost and consequences of enforcement | What enforcing it costs, and what follows. |

Five things are distinguished, and none implies the next: desirable conduct;
obligation; observed adherence; meaningful verification; realised benefit.
Procedural compliance is not by itself evidence of fulfilment. This is the
Architect's directive
[purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md)
as it bears on what a practice can say.

## Proportionate enforcement

Desirability, obligation and enforcement are three things, and actors keep
discretion over the cost of retrospective remediation unless binding policy
requires otherwise (**Decided**, 8 December 2026). A deviation from
preferred conduct does not by itself warrant blocking work or redoing it.

Charter *expresses* the adherence expected and the kind of response a
deviation calls for. Others observe conduct and respond: participants,
whoever coordinates, reviewers, and guards realised in tools or
infrastructure. Charter does not find that work complied, and it does not
apply the response (**Candidate**). The force of an expectation is therefore
part of the answer to "what applies": the answer says what binds and what
advises. The kinds of influence, from guidance to mechanical enforcement,
are on
[contextual governance](./contextual-governance.md#kinds-of-influence).

Responses to a deviation include: no intervention, observation, advice, a
request for justification, referral to whoever may decide, and blocking.
These are examples, not a ladder to be climbed in order. Choosing among them
weighs scope, timing, authority, exceptions and the cost of remediation.

- **Discretion.** Guidance should say *when* exercising discretion is
  appropriate, not merely that discretion exists.
- **Honest accounts.** A participant who reports a deviation honestly has
  responded legitimately. Evidence of process is never fabricated after the
  fact.
- **Declared is not done.** What governance declares, what participants take
  it to mean, what mechanisms enforce and what was actually done can each
  differ from the others.
- **Strictness has its place.** The aim is contextual expressiveness, not a
  preference for weak governance. Scenario 7 of the
  [representative scenarios](./scenarios.md) shows both sides.

Who chooses the response to a given deviation, and who may waive an
obligation, belong with
[how expectations combine](../../plans/open-decisions.md#how-expectations-from-several-contexts-combine).

## External controls

Checks and balances "may be provided by external actors/systems, and
restrictions may reside at infrastructure level" (**Decided**, 8 December
2026). Six things are kept apart:

| | Question it answers | A fire door | A protected main branch |
|---|---|---|---|
| Subject of guidance | Whose conduct, or what, is concerned? | Everyone who uses the corridor | Contributors merging changes |
| Intended guarantee | What must be true? | The escape route is passable | Nothing reaches main unreviewed |
| Evidence provider | What shows it? | The fire marshal's weekly round | The hosting platform's review record |
| Enforcement mechanism | What makes it so? | A door alarm | Branch protection |
| Responsible authority | Who may decide, waive or change it? | The building's safety officer | Whoever the organisation entrusts with repository governance |
| Actor exercising judgement | Who weighs it in the moment? | The person about to prop the door open | The reviewer and the person merging |

Existing guarantees are assessed before a new mechanism is proposed. A
practice that is already met elsewhere needs to be able to say so, and a
capability
[need not mean new software](../../handbook/evolutionary-assessment.md#a-capability-need-not-mean-new-software).
The responsible authority is located by the organisational domain, not by
who operates the mechanism.

## Live governance and historical provenance

Governance is live: what applies to work in flight is what applies now
(**Decided**, 1 December 2026). Being able to say what applied to earlier
work is a second capability beside it: "Historical reproducibility and live
governance are complementary capabilities, not mutually exclusive
alternatives."

```mermaid
flowchart TD
    G["Live governance<br/>Applicable guidance now"]
    D["Decision or action<br/>At a particular moment"]
    E["Work evidence<br/>What happened"]
    P["Governance provenance<br/>What applied then"]

    G --> D
    D --> E
    D --> P

    classDef governance fill:#7953b0,color:#fff,stroke:#9971d0
    classDef work fill:#16877d,color:#fff,stroke:#12665f
    classDef provenance fill:#c18a32,color:#fff,stroke:#986c26

    class G governance
    class D,E work
    class P provenance
```

*The Architect's diagram. It shows conceptual information relationships. "It
does not prescribe a persistence model, responsibility allocation, or
execution sequence."*

Four things are distinct:

- the governance that applies now;
- the governance that applied when an earlier decision or action occurred;
- the evidence of that decision or action itself;
- the recipe that the work is following.

"We should be able to reconstruct the relevant governance that applied to
historical work without requiring that governance remain frozen throughout
an undertaking." A fingerprint is not enough for that: it "does not provide
reproducibility unless the referenced information remains retrievable". No
mechanism for reconstruction is chosen. Work done under earlier guidance is
judged against what applied then
([historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability)).

## Evolution and applicability

Ways of working change while work is under way. "Revision selection is a
governance concern, not merely a version-management operation. Do not assume
universal revision pinning or universal immediate adoption" (**Decided**,
8 December 2026).

| Change | What it raises |
|---|---|
| A new revision of an offering is published | Does a Charter selected from the earlier revision change? Who is told? |
| The selected ways of working change | Is the change a new selection, needing the same authority as the first? |
| An activation changes | What happens to work in flight under it? |
| Guidance is revised during an Undertaking | Does it apply at once, at a boundary, or only when adopted? |
| Guidance an Undertaking relies on is withdrawn | It stays available, is replaced, or is explicitly renegotiated. |
| A transition period or an exception is wanted | Who may grant it, and how it is recorded. |
| Values, the offering, evidence or context change | Reassessment, including retiring practices that no longer serve. |

The reading that holds these together is a **Candidate**. Live adoption is
the default. Which revision is in force, and whether it is taken up at once,
at a boundary or only on adoption, is a governance decision by whoever holds
the authority, and may differ by context. Those affected are told that a
revision exists and what changed. Nothing is silently switched and nothing
is silently held.

A building authority that revises its regulations while a house is under
construction decides whether the new edition applies to work already
permitted, and says so. The builder does not guess.

What a participant and a coordinator then do is on
[contextual governance](./contextual-governance.md#when-expectations-change-during-work),
and scenario 6 of the [representative scenarios](./scenarios.md) walks
through a case. Whether work in flight keeps the revision of a recipe it
started with is part of the open decision on
[recipes and binding governance](../../plans/open-decisions.md#recipes-and-binding-governance-in-charter).

## Collaboration

These are semantic collaboration contracts: what one party asks of another,
what the exchange means and who decides. They are not endpoints, schemas or
deployment interfaces, and decision authority does not come from who carries
a message or who can technically act. The rows and their meanings are in the
[collaboration catalogue](./collaboration-catalogue.md#principal-interactions),
chiefly under asking what applies and under changing what applies while
work is under way.

| Neighbour | Contributes to Charter | May rely on Charter for |
|---|---|---|
| [Organisational domain](./organisational-domain.md) | Who may select, activate, declare values, grant exceptions and decide referrals. | Naming the *kind* of authority a rule requires, never the holder. |
| [Strategic coordination](./strategic-coordination.md) | Direction; the authority to establish an Undertaking when a rule requires an investigation. | Guidance on how to plan and choose; reusable recipes. |
| [Operational coordination](./operational-coordination.md) | What a change means for work in flight. | Recipes, applicable guidance with its force, and notice of changes. |
| [Collaborative execution](./collaborative-execution.md) | Questions about what applies; requests for advice; preference answers; honest accounts of deviations. | Applicable guidance, recommendations and explanations, with the discretion each leaves. |
| [Work context](./work-context.md) | The context a question is asked in; the things guidance refers to. | Vocabulary for the organisation and its field. |
| [Operational awareness](./operational-awareness.md) | Observed conduct and signals, as evidence for reassessment. | Knowing what applied when, so that an observation can be read against it. |

The exchanges fall into the catalogue's four kinds:

- **Queries.** What applies here; advice on a selection. The answers are
  information or advice and put nothing in force.
- **Commands that are authorised decisions.** Selecting a Charter;
  activating it or changing what is in force; declaring values. Each rests
  on an authority that the organisational domain locates.
- **Facts.** The governance in force changed; a recipe was revised; an
  offering was revised.
- **Notifications.** Why guidance resolved as it did; a notice that a change
  may make a selection unsuitable.

Two distinctions carry most of the weight. A request for attention asks
someone to look; a request for a decision asks someone entitled to decide,
and should carry enough context and trade-offs for the choice to be made. An
observation says what was seen; an obligation says what must be done and
rests on binding governance. "An obligation to consider information does not
imply an obligation to follow its recommendation."

### Establishing a Charter with an interview

```mermaid
sequenceDiagram
    participant P as Whoever selects
    participant F as Interview facilitator
    participant C as Charter domain
    participant O as Organisational domain
    participant A as Authority holder
    P->>C: asks for advice on a selection
    C-->>F: the questions relevant here
    F->>P: questions, explained
    P->>C: preference answers, with who gave them
    C-->>P: candidate Charter, with trade-offs and tensions
    O-->>A: who may select and activate here
    Note over P,A: May be the same person
    A->>C: selection decision
    Note over C: Selected and identified, not in force
    A->>C: activation
    C-->>P: the governance in force changed
```

*A candidate semantic sequence, not a required workflow. Answers may be
revised, steps skipped, and nothing adopted.*

The person owns their answers. A facilitator, human or agent, helps by
asking and explaining and never owns the answers or the decision.
Unanswered and conflicting answers stay visible in the candidate. If no
authority holder is identified, nothing is selected. A candidate can be
inspected without being in force.

## Example

A plant that packs glass bottles. Its lockout procedure, the rule that
guards are never bypassed, the standard way a safety course is run and
signed off, and its vocabulary ("near miss", "lost-time injury") are all
Charter concerns. The rule says that restarting a line needs a supervisor's
approval. Who tonight's supervisor is belongs to the organisation, and the
moment the line stands waiting belongs to the work. The same plant is walked
through every domain in scenario 10 of the
[representative scenarios](./scenarios.md).

A publishing house. "How we take a book from manuscript to print" is a
reusable recipe. The libel policy applies to every memoir; whether this
memoir was cleared is a different question, and not Charter's.

Wayfinder itself. Its ratified
[ways of working](../../operations/ways-of-working.md) are a set of ways of
working held as a page, useful with no tooling at all.

## Sources

- [Commission of 8 December 2026](../../context/architect-direction-2026-12-08-charter-cartography.md),
  sections 6 and 8: offering, selection and activation; values and creeds;
  practice expressiveness; proportionate enforcement; external controls;
  evolution and applicability.
- [Direction of 1 December 2026](../../context/architect-direction-2026-12-01-wayfinder-and-charter.md),
  sections 2 and 3: authority and local copies; live governance and
  historical reproducibility. The
  [interview of 1 December 2026](../../context/architect-interview-2026-12-01.md),
  answer 3: usable on its own.
- [Disposition of 11 December 2026](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  Decisions 1 and 2, and
  [ADR-0005](../../adr/0005-problem-space-direction-and-authority-over-meanings.md):
  Mission Types as recipes; authority over meanings.
  [ADR-0004](../../adr/0004-core-adapts-to-the-intended-charter-and-events-contracts.md):
  the direction of adaptation.
- [Handover of 7 December 2026](../../context/architect-direction-2026-12-07-operation-cartography.md),
  sections 3.2, 3.7 and 8: the domain's concerns and its boundary with the
  organisation.
- [Purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md).
- [Preference-driven Charter composition](../../plans/charter-composition/README.md):
  design material on interviews and candidate guarantees.
- Earlier text of this page, of the Charter overview and of Charter's
  collaboration contracts, with the correlation of this model against the
  existing service, is in the
  [historical record](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/README.md)
  ([collaboration contracts](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/charter-collaboration.md),
  [existing Charter correlation](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/capabilities-and-realisations.md#existing-charter-correlation),
  [Charter overview as at `173498b`](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/founding-solution-architecture/charter.md)).
  Observations of the existing service are research evidence, not intended
  architecture:
  [Operation Rosetta](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/operation-rosetta/00-synthesis.md)
  and the
  [activation authority records](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/activation-authority-records.md).
