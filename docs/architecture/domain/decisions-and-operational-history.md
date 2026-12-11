---
title: Proportionate traceability, decisions and operational history
description: Proportionate traceability; findings, decisions and referrals; and distribution, durable history, current state, reconstruction and assessment of evidence kept apart.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [untangled-kitty, domain-architecture, traceability, decisions, events, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: Your direction on proportionate traceability and operational history, with sections 11 and 12 of the first commission. The reading of INV-03 and the critical review are where a reading could be wrong.
  - profile: kitty-maintainer
    guidance_text: Nothing here describes what Kitty Events does today. The list of guarantees is what a later capability assessment would have to establish.
  - profile: software-engineer
    guidance_text: The information categories are not fields, and the five responsibilities are not services. No event catalogue, ledger service or event sourcing is proposed.
  - profile: innocent-bystander
    guidance_text: Start with the typo example and the researcher example. They carry the two main ideas without any of the machinery.
related:
  - architecture/domain/undertakings-and-coordination
  - architecture/domain/work-packages-and-execution
  - architecture/domain/contextual-governance
  - architecture/domain/untangled-kitty-reconciliation
  - architecture/domain/organisational-domain
  - architecture/domain/operational-awareness
  - architecture/domain/chain-of-accountability
  - architecture/domain/interaction-semantics
  - architecture/logical-architecture
  - architecture/invariants
  - context/architect-direction-2026-12-11-untangled-kitty-reconciliation
  - context/architect-direction-2026-12-11-untangled-kitty
  - context/design-debrief-2026-12-11-untangled-kitty
  - ref: context/untangled-kitty-acceptance-material-2026-12-11
    note: The acceptance material. D-07, D-13 and D-19, I-06 and I-07, and the journeys UJ-10, UJ-12 and UJ-17 are cited from it by identifier.
  - context/architect-direction-2026-12-08-purpose-before-proxy
---

# Proportionate traceability, decisions and operational history

Coordination and record-keeping should be in proportion to the work. Being
able to account for what happened should come from carrying the work out in
the ordinary way, not from evidence produced for its own sake. This page sets
out that aim, the part decisions play in coordinating work, and the
responsibilities that surround operational events.

*View: domain decomposition.*

Standing: **Direction, 11 December 2026** for what the
[reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md#2-established-architectural-direction)
states under "Proportionate traceability" and "Operational history and
evidence". **Architect's direction (2026-12-11)** for sections 11 and 12 of
the [first commission](../../context/architect-direction-2026-12-11-untangled-kitty.md#11-proportionate-coordination-and-traceability)
and sections 7 and 9 of the
[design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md);
below, "commission, section *n*" means the first commission. Desiderata
(D-nn), candidate invariants (I-nn) and journey criteria (AC-nn.m) are
**agreed design direction and candidate criteria (acceptance material,
11 December 2026)**, cited by identifier from the
[acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
which holds their wording; they are "not blanket ratification of
implementation consequences". An identifier preceded by "open decision" is
an entry on [open decisions](../../plans/open-decisions.md), an unrelated
list with the same form. What is said
about existing implementations is the **Architect's report (not verified)**.
Illustrations, readings and the critical review are **proposed here** and
marked. The marks are defined in the
[legend on the reconciliation page](./untangled-kitty-reconciliation.md#marks). Section 2 of the reconciliation commission states the established direction, marked **Direction, 11 December 2026**. Statements of the first commission or the debrief that it does not restate keep the mark **Architect's direction (2026-12-11)**, and inferred consequences remain unapproved (first commission, section 17). This settles [UK-52](./untangled-kitty-reconciliation.md#uk-52-how-far-the-approval-of-11-december-extends).
Concepts on this page are semantic levels: none is an entity, a record, a
service, a state or an event. The limit of that guardrail is discussed in
the [critical review](#critical-review). For the Undertaking the Architect
has since stated it: an Undertaking is identifiable and referenceable, and
no continuity mechanism is required
([UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity)).

## The aim

**Direction, 11 December 2026:** "Preserve sufficient information about
intent, responsibility, consequential decisions, work, results and
outstanding obligations. No universal mandatory artefact set follows.
Distinguish semantic information requirements from prescribed document
structures."

So what must be knowable afterwards is stated as information, not as
documents. Which document, message or by-product carries it in a given case
is left open, and may differ from one piece of work to the next.

"A primary architectural objective is to support sufficient coordination and
accountability without disproportionate administrative overhead."
(commission, section 11)

"The intended benefit is intelligible accountability, not maximal record
production."

Three desiderata state what the information is for
([acceptance material, section 3](../../context/untangled-kitty-acceptance-material-2026-12-11.md#3-design-desiderata)):

| Id | Desideratum | Intended benefit | Where it bears on this page |
|---|---|---|---|
| D-13 | Operational intelligibility | "Participants can understand what happened, what remains outstanding and what requires attention." | The aim. It names three things to understand, and two of them look forward. An account of the past alone does not meet it. |
| D-07 | Semantic integrity | "Operational facts, assessments, decisions and outcomes remain distinguishable." | [Decisions](#decisions): a finding, an assessment of it and a decision on it are three things. |
| D-19 | Review signal preservation | "Coordination records do not unnecessarily obscure substantive results." | A reason for proportion that is not about effort: records can hide the work. Journey UJ-13 asks that "Product review does not require reviewing unrelated coordination bookkeeping" (AC-13.4). |

Two instructions follow from it, both quoted from the same section:

- "Capture useful information through ordinary execution where practicable."
- "Do not manufacture administrative work solely to demonstrate that
  administrative requirements were satisfied."

## The typo example

The commission's example: "An operator requests five or six typographical
corrections across a corpus of Markdown files. A suitable actor is invoked
with the relevant profile, supplied with the files and expectations, performs
the corrections, incorporates the changes and reports the result."

"The undertaking should not inherently require extensive upfront
specification, formal planning, task decomposition or multiple approval
artefacts."

The debrief (section 7) says what is enough: "For five or six typo
corrections, a prompt containing file, intent, profile, expected result and
applicable constraints may suffice. Capture requester, actual actor, work,
outcome and relevant decisions through ordinary execution."

| A sufficient prompt contains (debrief, section 7) | In the example (illustration, proposed here) |
|---|---|
| File | The Markdown files concerned. |
| Intent | Correct these typographical errors, and nothing else. |
| Profile | An editorial profile suited to the work. |
| Expected result | The corrections made and incorporated, and a short report of what changed. |
| Applicable constraints | Whatever the applicable governance asks of any change to those files, for example that meaning is not altered. |

What need not exist for this work, on the commission's wording: a
specification, a plan, a decomposition into tasks, several approval
artefacts. The operative words are "not inherently". Applicable governance
may still require something of a particular context
([contextual governance](./contextual-governance.md)); the work itself does
not.

The typo case is
[direct invocation](./undertakings-and-coordination.md) of a single
[Work Package](./work-packages-and-execution.md). It is still an Undertaking,
with a requester, a performer and a result. Lightweight does not mean
ungoverned or unaccountable.

## Prospective and retrospective information

"Distinguish information needed prospectively to perform work from
information needed retrospectively to account for what transpired."

Prospective information is what the actor needs before starting: the prompt
in the table above. Retrospective information is what someone needs
afterwards to understand what happened. The commission lists what the second
"may include", and then says of the list: "These are semantic information
categories, not mandatory fields or documents."

The first column below is the commission's. The other two are illustrations,
**proposed here**, of what each category could plausibly amount to at two
ends of a range. The regulated release is the debrief's own contrasting case
(section 3: "a regulated release may require specific assessments and
authorisations"). Neither column is a requirement, a template or a minimum.

| Category (commission, section 11) | The typo corrections | A regulated release |
|---|---|---|
| "Who requested the work." | The operator, evident from the request itself. | The requester, and the authority under which the release was commissioned. |
| "Which actor actually performed it." | The actor invoked, and the profile it worked under. | Each actor that performed, assessed or authorised a part, since several are involved and their independence may matter. |
| "Applicable context and guidance." | The profile and the constraints given in the prompt. | The governance in force at the time, including the assessments and authorisations it required. |
| "What occurred." | Six corrections were made in these files. | The sequence of work, assessments and authorisations, including what was repeated. |
| "Where relevant results were produced." | The change that carries the corrections. | The released artefacts, the assessment results and where each is kept. |
| "Operationally significant decisions and their authors." | Usually none. Perhaps one: a seventh apparent typo was left alone because it was a deliberate spelling. | Each authorisation, deviation and acceptance of risk, with who made it and under what authority. |
| "Outcomes, interruptions, exceptions and limitations." | Done; or one file could not be changed, and why. | Outcome, any interrupted or repeated step, exceptions granted, and what the assessments did not cover. |

Three observations on the table, **proposed here**:

- In the typo case almost every category is already answered by things that
  exist because the work was done: the request, the change, the report. That
  is what "through ordinary execution" amounts to. Nothing has to be written
  for the purpose of having been written.
- The difference between the columns comes from the stakes and from
  applicable governance, not from the coordination arrangement. A directly
  invoked piece of work under strict governance may need more than an
  elaborately coordinated undertaking under light governance.
- A category that is empty is not a gap. That no significant decision was
  taken is the normal case for a typo correction, and it need not be
  asserted.

### Relation to Purpose before proxy

The engineering directive
[Purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md)
of 8 December 2026 states the same concern for engineering practice:
"Engineering practices exist to realise benefits. Observable adherence is not
a substitute for those benefits." Three of its rules bear directly:

| Purpose before proxy (2026-12-08) | Commission, section 11 (2026-12-11) |
|---|---|
| "Do not retrospectively manufacture procedural compliance." | "Do not manufacture administrative work solely to demonstrate that administrative requirements were satisfied." |
| "Report the actual development sequence and evidence honestly." | "Capture useful information through ordinary execution where practicable." |
| "The objective is improved engineering outcomes, not additional compliance artefacts." | "The intended benefit is intelligible accountability, not maximal record production." |

**Reading, proposed here:** the commission applies to operational records the
principle the directive applies to engineering practices. A record is a proxy
for accountability in the way a test count is a proxy for verification. The
directive is an engineering directive, and no source says it governs
operational records; the two are aligned, not one derived from the other.

The directive also carries the counterweight: "Existing integrity
protections, mandatory checks and release requirements remain in force."
Proportionality is not permission to drop a record that applicable governance
establishes as an obligation. It concerns what the architecture demands of
all work by default.

## Decisions

"Elaborate the role of decisions in operational coordination. Use the writing
example in which a researcher discovers that the original hypothesis is
unsupported." (commission, section 12)

A writing undertaking sets out to argue a hypothesis. A researcher, working
on one Work Package, finds that the evidence does not support it. What
happens next involves seven different things, which the commission asks to be
distinguished. The first column and the quotations are the commission's. The
other columns are a reading, **proposed here**, apart from the quotations.

| Distinction | Meaning in the example | Who can produce it | What it does and does not authorise |
|---|---|---|---|
| "The research finding." | The hypothesis is unsupported by what was found. | The researcher, within the work allocated. "An actor may possess authority to establish a research conclusion without possessing authority to redefine the undertaking." | It establishes a conclusion. "A finding does not automatically authorise a change of objective." |
| "Assessment of its implications." | What the finding means for the draft, the plan and the objective: for example that two chapters no longer hold. | The researcher, the coordinating actor or anyone competent to judge. | Nothing. It is advice, and it informs whoever decides. |
| "Authority to adapt the work." | The standing to change how the work proceeds while the objective stays: commission more research, reorder packages, drop a section. | Held, not produced. Typically the coordinating actor holds it within what was delegated. Who holds it is the [organisational domain](./organisational-domain.md)'s to say. | Changes to the work within the delegated scope. Not a change to what is being pursued. |
| "Authority to alter the overarching objective." | The standing to decide that the piece will now argue something else, or that the pursuit ends. | Held, not produced. Whoever is entitled to set the objective; humans hold authority over objectives ([INV-12](../invariants.md#inv-12-human-in-charge-is-authority-not-a-mandatory-step)). | Redefining or ending the undertaking. It is not implied by authority to adapt the work. An Undertaking's Objective and scope "may evolve through legitimate operations", and authorised actors determine whether to amend the Undertaking or establish another (Decision (Architect), 11 December 2026; UK-53). |
| "Referral to an authorised decision maker." | The question is put to someone entitled to answer it, with the finding and the assessment. | Any participant who reaches the limit of its own authority. | Nothing. "A referral is not approval." It decides nothing and does not license proceeding as if answered. |
| "The resulting decision." | The author decides: the piece will examine why the hypothesis fails. | Only someone who holds the authority the decision needs: the actor itself if within its delegation, otherwise the decision maker referred to. | What it says, within its scope, and no more. Relaying it does not make it the relayer's decision. |
| "Subsequent adaptation of the undertaking." | Work is reallocated, dependent packages are revisited, the objective is restated if that was decided. | Operational coordination, which "allocates work and accommodates the consequences of authorised decisions" (commission, section 5). | It carries out the decision. It is bounded by the decision's scope. |

The debrief (section 9) adds two statements: "Referral is not approval;
historical decision is not necessarily currently applicable." The second
means that a decision found in the record answers the question it was asked,
in the circumstances of the time. Whether it still applies is a separate
judgement. Two
[candidate invariants](../../context/untangled-kitty-acceptance-material-2026-12-11.md#candidate-operational-invariants)
state the same ground. I-06: "Historical evidence does not establish present
applicability." I-07: "Technical capability does not confer legitimate
authority", which covers the researcher who could edit the objective and may
not.

**What the journeys add.** Four journeys probe decisions. Their criteria are
candidate criteria; they are read here, not copied.

- **A request for information is not a request for authorisation.**
  [UJ-10](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-10--asynchronous-decision-referral),
  AC-10.3. The seven distinctions above have one row for referral. The
  journey splits what may be asked of an authority holder: to be told
  something, or to be permitted something. Asking who may decide, or what a
  rule means, is the first. Only the second waits on a decision. An answer
  to the first authorises nothing.
- **Pending is not approved.** AC-10.4: "Pending authorisation does not
  constitute approval." It is the commission's "A referral is not approval"
  stated for the time in between.
- **Other work goes on.** AC-10.5: "Unaffected activities may continue."
  The journey's intent is a decision obtained "without requiring unnecessary
  interruption of unrelated work". What counts as unaffected, and who
  judges it, is not said
  ([UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral)).
- **A decision is tied to its context.** AC-10.6: "Material changes to the
  decision context trigger appropriate reassessment of applicability." This
  is I-06 applied to a decision that is still awaited or already given.
- **Selecting is not assessing, and deciding is not producing.**
  [UJ-06](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-06--selecting-one-of-several-valid-alternatives):
  "Selection and assessment are distinguishable" (AC-06.2) and "Decision
  authority is established independently of contribution production"
  (AC-06.4). A result may be judged acceptable and not chosen, and whoever
  made a proposal does not thereby decide between proposals.
- **A disagreement is not a failure.**
  [UJ-05](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-05--contradictory-research-findings):
  "Unresolved disagreement remains distinguishable from failed execution"
  (AC-05.4). Two findings that contradict each other are two results. No
  decision is owed merely because they differ.
- **Ending is a decision with a reason.**
  [UJ-11](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-11--ending-an-undertaking-without-fulfilment):
  "The reason for termination remains intelligible" (AC-11.5).

UJ-10 says of itself that it is where the earlier work on authority,
Charter and organisational accountability "intersect". It names no owner
for any criterion.

```mermaid
flowchart TD
    F["Research finding"] --> Q{"Within delegated authority?"}
    Q -- yes --> A["Actor decides"]
    Q -- no --> R["Refer to authorised decision maker"]
    A --> P["Record decision and provenance"]
    R --> P
    P --> U["Adapt undertaking within scope"]
```

*Figure 11 (debrief, section 9), redrawn. "Finding is not authorisation to
change the objective." The figure shows meanings, not steps, states or
events, and "Record decision and provenance" is not a component.*

Three notes on reading the figure, **proposed here**:

- The arrow from "Refer" to "Record decision" passes over the decision
  itself. Between the two, an authorised decision maker decides, which may
  take time and may not happen. The figure must not be read as a referral
  producing a decision.
- "Within delegated authority?" is asked about a particular decision. In the
  example the answer is yes for adapting the work and no for altering the
  objective, so one finding can lead down both branches.
- The question has a third answer. The organisational domain's direction is
  that "Uncertainty concerning authority must remain distinguishable from the
  absence of authority"
  ([collaboration guarantees](./organisational-domain.md#collaboration-guarantees)).
  An actor that cannot tell whether it may decide is not on the "yes" branch.

### What to record about a decision

"Preserve operationally significant decisions and their provenance
proportionately." (commission, section 12)

The debrief (section 9) names what that covers: "Record operationally
significant decisions, actual decision maker, scope, relevant evidence and
resulting change proportionately."

| What | Why it matters (reading, proposed here) |
|---|---|
| The decision | So that later work knows what was decided. |
| The actual decision maker | The person or actor who decided, not whoever relayed it or was expected to decide. |
| Scope | What the decision covers, so that it is not later stretched to a different case. |
| Relevant evidence | What it rested on: here the finding and the assessment. This is what lets someone judge later whether it still applies. |
| Resulting change | What was adapted in consequence. |

These too are information categories, not fields. For the typo case the
whole of it may be one sentence in the report. No source defines
"operationally significant" ([UK-34](./untangled-kitty-reconciliation.md#uk-34-what-makes-a-decision-operationally-significant)); see the
[critical review](#critical-review).

### Agreement with neighbouring pages

| Page | What it says | Relation to the direction of 2026-12-11 |
|---|---|---|
| [Organisational domain](./organisational-domain.md) | It establishes who may decide, what is delegated and where referral is appropriate. "Communicating a decision is not making it." "Technical permission, competency, assignment and operational autonomy do not independently confer legitimate decision authority." | Agrees. The seven distinctions use that domain's answers and add nothing to it. The commission (section 5) restates the split: the organisational domain "establishes actual decision rights". |
| [Interaction semantics, 5](./interaction-semantics.md#5-referring-a-decision-to-an-authority-holder) | "The request decides nothing. The answer carries the authority of the person who gave it, not of whatever relayed it." Unanswered referral and the scope of an answer are open. | Agrees, and its open points remain open. The commission gives the first of these the Architect's own words: "A referral is not approval." |
| [Collaboration catalogue](./collaboration-catalogue.md) | Keeps a fact, a request for a decision, an authorised decision and a notification apart; an authorised decision "is not a recommendation or an assessment". | Agrees. A finding is a fact, a referral is a request for a decision. Assessment is not one of the catalogue's kinds; the commission names it separately. |
| [Chain of Accountability](./chain-of-accountability.md) | "Accountable for" names who ultimately answers for a component. | No conflict, one terminological point. There accountability is a standing relationship. In section 11 "accountability" also means being able to give an account of what happened. Both senses are in use; this page means the second unless it says otherwise. |
| [Ways of working](../../operations/ways-of-working.md#tools-coordination-and-traceability) | Keeps knowledge provenance, decision traceability and operational traceability apart, and traces "in proportion to their weight". | Agrees. That page governs work on Wayfinder itself; this page describes the intended design. The principle is the same. |

## Operational events

**Direction, 11 December 2026:** "Distinguish event distribution, durable
history, current state, reconstruction and assessment of historical evidence
against current circumstances. A bus or ledger does not establish
completeness or authoritative reconstruction." UK-10 remains open on
authority, completeness and gap detection.

### Five things kept apart

The first column is the direction's list of five distinctions. They are not
the same five as the first commission's
[five logical responsibilities](#five-responsibilities-kept-distinct)
(section 12), below; the last column maps the one onto the other. The rest
is a reading, **proposed here**.

| Kept apart | The question it answers | What it does not establish | Among the five responsibilities (first commission, section 12) |
|---|---|---|---|
| Event distribution | Who has been told what happened? | That anything is kept; that every interested party heard; that anyone heard once and in order. | "Distributing relevant operational events"; "Supporting interested participants" |
| Durable history | What was kept of what happened, and can it be inspected later? | That it is complete; that the present state can be rebuilt from it; that a gap would be noticed. | "Preserving durable operational history" |
| Current state | Where does the work stand now? | That the answer was derived from the history, is consistent with it or is current. | "Providing intelligible current-state queries" |
| Reconstruction | Can where things stood, or stand, be worked out again from what was kept? | That it can be done at all. It needs "sufficient complete, ordered/correlated facts and defined interpretation" (debrief, section 9). | None of the five; it is a use of durable history that has to be established. |
| Assessment of historical evidence against current circumstances | Does what was found or decided then still apply now? | That a recorded decision, finding or assurance is still applicable. "Historical decision is not necessarily currently applicable" (debrief, section 9). | None of the five; it is a judgement, made by someone, on what the history holds. |

```mermaid
flowchart LR
    H["What happened"] --> D["Event distribution"]
    H --> K["Durable history"]
    H --> S["Current state"]
    K -.->|"only if complete, ordered,<br/>correlated and interpreted"| R["Reconstruction"]
    K --> A["Assessment against<br/>current circumstances"]
    C["Current circumstances"] --> A
```

*Proposed here; not a source figure. The five are meanings, not components.
No edge runs from distribution to history, or from history to current state,
because neither may be assumed. The dashed edge holds only under the
debrief's conditions. Assessment is a judgement with an author, not a
property of the record.*

Two consequences, **proposed here**:

- **A bus or ledger is evidence of a mechanism, not of a guarantee.** That
  something distributes events, or keeps them, says nothing by itself about
  whether what it keeps is complete, ordered, correlated or sufficient to
  rebuild state. Each has to be established.
- **History answers what was so; assessment answers what follows now.** A
  decision found in the record answers the question it was asked, in the
  circumstances of its time. Whether it still applies is a separate
  judgement, made by someone entitled to make it, in circumstances the record
  may not describe. This is I-06, "Historical evidence does not establish
  present applicability". Journey
  [UJ-12](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-12--changing-expectations-during-ongoing-work)
  states it as a criterion: "Historical evidence remains distinguishable
  from current assurance applicability" (AC-12.2), with the counterweight
  that "Changed expectations do not automatically invalidate unrelated
  work" (AC-12.3).
- **Partial success is the plain case of history and state coming apart.**
  Journey
  [UJ-17](../../context/untangled-kitty-acceptance-material-2026-12-11.md#uj-17--partial-success-across-destinations)
  is "a contribution persists but its associated coordination update
  fails." The work exists and the record of it does not. A history that is
  durable is then incomplete, and a current-state answer drawn from it is
  wrong. The criteria ask that "Partial success is not reported as complete
  success" (AC-17.2) and that participants "can establish which obligations
  remain outstanding" (AC-17.5). They do not say how a gap is noticed
  (UK-10).

**These distinctions and the eight candidate invariants.** The five things
kept apart are not five of I-01 to I-08. Only one coincides: assessment
against current circumstances is I-06. The other four (distribution,
durable history, current state, reconstruction) are the direction's own and
have no I-number. I-07 bears on [decisions](#decisions), not on this
section. I-01 to I-05 and I-08 are set out on
[placement and lifetimes](./placement-and-lifetimes.md#candidate-invariants-i-01-to-i-08),
where the two lists are compared row by row. The desideratum behind this
section is D-07.

### The Events capability

"Relate these concerns to the existing Events capability." (commission,
section 12)

**Architect's report (not verified):** "The Architect reports that Kitty
Events provides an event bus, formalised operational events and historical
inspection capabilities." The debrief (section 9) words it "Operator reports
existing event bus and ledger; guarantees remain to be verified." Neither
statement has been checked against any implementation, and this page asserts
nothing about what the existing software does.

**Candidate direction:** "The candidate architectural direction is to reuse
shared event semantics for directly invoked and Mission-coordinated work
wherever their meanings coincide." Read with the direction of 11 December,
the two named cases are ends of a range and not a partition: the reuse is
across arrangements, wherever meanings coincide.

```mermaid
flowchart TD
    MC["Mission coordination"] --> SE["Semantic operational events"]
    WP["Work progression"] --> SE
    AD["Actor decisions"] --> SE
    SE --> EC["Events capability"]
    EC --> SQ["State queries"]
    EC --> AH["Audit history"]
    EC --> SB["Subscribers"]
```

*Figure 12 (debrief, section 9), redrawn. "Candidate reuse of Kitty Events;
no new event-sourcing architecture implied." Do not infer a service from a
box in a diagram: the boxes are sources and uses of event meaning, not
components, stores or interfaces.*

### Five responsibilities, kept distinct

"Distinguish the following logical responsibilities". The first column is the
commission's list. The second and third are a reading, **proposed here**,
except where quoted.

| Responsibility (commission, section 12) | What it is | What it must not be assumed to give |
|---|---|---|
| "Establishing legitimate state transitions." | Deciding that a change in the state of work is valid: that the conditions hold and that whoever asked may ask. | A record, or anyone being told. A transition can be legitimate and unrecorded, and a recorded event is not thereby legitimate. |
| "Distributing relevant operational events." | Getting word of what happened to those who are interested. | That anything is kept. "Do not assume that event distribution guarantees durable history." Nor that every interested party received it, or received it once and in order. |
| "Preserving durable operational history." | Keeping what happened so that it can be inspected later. | That the present state can be rebuilt from it. "Do not assume that durable history guarantees complete authoritative state reconstruction." Nor that it is complete. |
| "Providing intelligible current-state queries." | Answering the question of where things stand now, in terms the asker understands. | That the answer was derived from the history, that it is current, or that it is the authority on the state. |
| "Supporting interested participants in coordinating subsequent work." | Letting a participant act on what has happened: start dependent work, notice a referral, pick up a result. | That the participant was entitled to act, or that being told obliges it to. A notification confers no decision authority. |

The three statements that bound this section, verbatim:

- "Do not assume that event distribution guarantees durable history."
- "Do not assume that durable history guarantees complete authoritative state
  reconstruction."
- "Do not prescribe event sourcing, a dedicated ledger service or a new event
  catalogue as part of this commission."

The debrief gives the condition under which history can serve
reconstruction: "Reconstruction requires sufficient complete,
ordered/correlated facts and defined interpretation." Each of the four terms
is a separate condition. A history can be durable and incomplete, complete
and unordered, or complete and ordered with no agreed way of reading it.

The debrief lists four of the five ("Distinguish transition authority,
distribution, durable history and current-state query"). The fifth,
supporting participants, is the commission's, and corresponds to
"Subscribers" in Figure 12. Figure 12 has no box for establishing legitimate
transitions. **Reading, proposed here:** that responsibility sits before an
event exists, with whatever coordinates the work, and the figure begins after
it.

As with the
[five responsibilities of behavioural influence](./behavioural-influence.md#five-responsibilities-kept-apart),
distinct responsibilities do not require separate components. One capability
may carry several. The point is that carrying one does not establish that it
carries another.

## Reconciliation with existing Wayfinder statements

How existing statements read under the direction. None of the pages below
is edited by this one, and the invariants register is not edited at all. The
classifications and proposals are **proposed here**; the
[reconciliation register](./untangled-kitty-reconciliation.md) is where they
are collected.

| Existing statement | Relation to the direction of 2026-12-11 | Kind | Proposed reconciliation |
|---|---|---|---|
| [Docs root](../../README.md): "Events hold the authoritative history." [Logical architecture](../logical-architecture.md#the-seven-responsibilities): Events "Provides the authoritative event history, communication contracts, projections and state readouts", and does not own "Deciding whether progression is allowed." | **Left intact, and qualified.** These say what the Events responsibility is *for*. They make no claim about what existing software guarantees; the page says "The intended Events contract is not yet described in Wayfinder." The exclusion already keeps the first of the five responsibilities out of Events. The qualification: the one row gathers three of the five (history, distribution, current-state answers), and the commission asks that having one not be taken to give another. | Conceptual | Keep the wording. Read it as a statement of intended responsibility. Where the Events contract is later described, state the three separately, each with its own guarantee. |
| [INV-03](../invariants.md#inv-03-progression-is-authoritative-in-the-event-model): "Mission progression is derivable from the authoritative event record. Every other view is reconstructed from it and never treated as a competing authority." | **The direction qualifies how it can be read; INV-03 is not edited.** INV-03 is a candidate expectation on the intended design. Under the direction it cannot be read as already holding wherever an event record exists: "A bus or ledger does not establish completeness or authoritative reconstruction." "Derivable" then names a guarantee to be established, under the debrief's condition of "sufficient complete, ordered/correlated facts and defined interpretation". The current description also differs from INV-03 on one point: it keeps current state and reconstruction apart, whereas "Every other view is reconstructed from it" makes every view a reconstruction, which can be read as requiring event sourcing, which the first commission says not to prescribe. | Normative | Leave INV-03 as written, and assume none of its guarantees as held. Whether it means precedence, sufficiency, gap detection or a combination, and whether it extends beyond Missions, stays **Open** ([UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). The critical review's objection that a legitimate unrecorded transition cannot stand beside INV-03 is kept, not answered (see below). |
| INV-03, [coordination semantics](../coordination-semantics.md#authoritative-record) and the [glossary](../../context/glossary.md#coordination) entry for Progression speak of *Mission* progression. | **Scope not covered.** The direction is shared progression and event semantics across arrangements "wherever their meanings coincide". The earlier statements say nothing of work coordinated in any other way. | Conceptual | Do not widen INV-03 by rewording. Record that whether it extends to directly invoked work follows from the question of shared semantics ([work packages and execution](./work-packages-and-execution.md)). |
| Coordination semantics: "The authoritative record of Mission progression belongs to the event model" (confirmed by the Architect, 2026-11-29). | **Left intact.** A decision record: where authority over the record lies, confirmed by the Architect. The direction of 2026-12-11 does not withdraw it; it says that the guarantees behind it are still to be established. | Historical | No change. The confirmation is kept as the Architect's decision of that date. |
| "Authoritative history" (existing pages) and "Audit history" (Figure 12). | **Different words that may claim different things.** An audit history serves inspection and accountability. An authoritative history is the reference against which other views are judged. A history can be the first without being the second. | Terminological | Do not treat the two as synonyms. Ask the Architect which is meant in Figure 12 ([UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). |
| "Ledger": the [second picture](../logical-architecture.md) of the logical architecture names "Ledger" inside Events; open decision [D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage) is titled "Ledger and artefact storage"; the debrief reports an "existing event bus and ledger". The commission says not to prescribe "a dedicated ledger service". | **No conflict.** The existing uses name a record and an open question about where it lives. The commission rules out prescribing a dedicated service for it now. | Terminological | Keep "ledger" as the word for the record where sources use it. Do not read it as a service. Open decision D-09 stays open. |
| [Operational awareness](./operational-awareness.md): excludes "The authoritative record of what happened, which belongs to the event model"; readouts are "A derived view of what happened" and "never authoritative state" ([INV-04](../invariants.md#inv-04-presentation-holds-no-authoritative-state)). | **Left intact.** "Providing intelligible current-state queries" is the same concern seen as a logical responsibility; operational awareness is the problem-space concern it serves. The commission's caution adds one thing the page does not say: a current-state answer should not be assumed to be derived from, or consistent with, the history. The page's open point on trusting a readout already asks this. | Conceptual | No change to the page. The question of how a reader tells that a readout is current and complete is carried into the guarantees below, in the row on current-state answers. |
| Operational awareness, "Decisions it concerns: none", and its lists of what it makes intelligible (progress, evidence, impediments, observations). | **Silent on decisions as content.** Figure 12 shows "Actor decisions" as a source of operational events. Whether making decisions and their provenance intelligible is part of operational awareness is not stated by any source. | Conceptual | Leave open ([UK-37](./untangled-kitty-reconciliation.md#uk-37-decision-provenance-and-operational-awareness)). It does not change the rule that awareness makes no decisions. |
| [Logical architecture](../logical-architecture.md), "messaging" within Events (open decision [D-16](../../plans/open-decisions.md#d-16-what-messaging-means-within-events)); the reported "event bus". | **Left intact.** Distribution is now named as a distinct responsibility, which bears on open decision D-16 without deciding it. | Conceptual | Open decision D-16 stays open; note the commission's separation of distribution from history as input to it. |

In short: where the existing pages say what the event record *is for*, the
direction separates what they gather together. None of distribution,
durability, current state, reconstruction or present applicability may be
assumed from another, or assumed of any existing capability. Only INV-03's
second sentence goes further than the direction allows to be assumed, and it
is left for the Architect under UK-10.

## Guarantees to establish in later capability assessment

"Identify the guarantees that would need to be established during subsequent
capability assessment." (commission, section 12)

The debrief (section 13) lists "current-state and history guarantees" and
"minimum durable information under applicable governance" among its
outstanding questions. The questions below are things to verify. None has
been verified, no repository has been examined for this page, and the
assessment itself is later work that this commission does not start. They are
**proposed here** as a starting list.

| Concern | To establish |
|---|---|
| Legitimacy of a transition | What establishes that a state transition is legitimate, and where. Whether an event can be recorded or distributed for a transition that was never established as legitimate. Whether the answer is the same under every arrangement, from direct invocation to elaborate coordination. |
| Delivery | Whether an interested participant is assured of receiving a relevant event; whether it may receive one more than once; what a participant that was absent can learn afterwards. |
| Durability | Which events are preserved, for how long, and against which failures. Whether distribution and preservation succeed or fail together. |
| Ordering | Whether the order in which things happened can be recovered, within one Work Package and across several. |
| Correlation | Whether an event can be related to its Work Package, to the execution attempt that produced it, to the request it answers and to the undertaking it serves. |
| Completeness | Whether everything that changed state produced an event, and whether a reader can tell that something is missing. |
| Reconstruction | Whether current state can be derived from the preserved history, under which defined interpretation, and what happens when the interpretation changes. Which views are in fact derived and which are kept separately. |
| Current-state answers | Whether a current-state answer and the history can disagree, which prevails, and how a reader tells that an answer is stale or partial. |
| Decisions | Whether an operationally significant decision, its actual maker, scope and evidence can be preserved and found again, and whether a later reader can tell that it has been superseded. |
| Attribution | Whether the actor that actually performed work or made a decision is distinguishable from the profile it used and from whoever relayed the result. |
| Assessment against current circumstances | Whether a later reader can tell the circumstances in which a recorded decision or finding was made, so that its present applicability can be judged; whether anything tells them that it has lapsed. |
| Shared semantics | Where the event meanings of work under different arrangements coincide, and where they do not. |
| Placement | Whether the answers hold when coordination records and contributions are kept in different places ([placement and lifetimes](./placement-and-lifetimes.md)). |

Open decision
[D-08](../../plans/open-decisions.md#d-08-transition-request-and-outcome-contract)
already records several of these as expectations on the transition and
outcome contract ("Correlation, duplicate delivery, concurrency, durable
requests, recovery"). This list does not replace it.

The acceptance criteria state some of the same properties from the
participant's side: what an interrupted operation leaves intelligible
(AC-08.1), accomplished effects told from unsuccessful ones (AC-17.1), the
decision required and its context (AC-10.1), which expectations apply
(AC-12.1), and coordination information that can be retrieved "without
manually reconstructing its physical location" (AC-13.3). They are
candidate criteria for what must be knowable. They do not say what an
existing capability provides, and the list above is not a second set
beside them.

### What would make one of these a guarantee

Each row names a property. It becomes a guarantee only when someone owes it.
The reconciliation commission (section 5) gives the questions to ask: "who
owes a guarantee, who relies on it, applicability, obligation, discharge and
failure handling". "Semantic invariants are not complete contracts." These
are analytical concerns, not a schema, and no row has to be filled in. Asked
of one row, completeness, as an illustration (**proposed here**):

| Concern | For completeness of durable history | Stated anywhere? |
|---|---|---|
| Who owes it | Whatever keeps the history, or whoever establishes the facts it should hold. | No ([UK-62](./untangled-kitty-reconciliation.md#uk-62-who-consults-charter-and-the-organisational-domain-and-who-tells-events), who tells Events). |
| Who relies on it | A later reader giving an account; a current-state answer; a reconstruction. | Implied by the five responsibilities, not stated. |
| Applicability | Which work, under which governance. Not every typo correction. | No ([UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks), the minimum durable information). |
| Obligation | Every state change of covered work leaves a durable fact. | No. |
| Discharge | When the fact is durably kept, or when the covered work ends and its history is closed. | No. |
| Failure handling | A missing fact can be noticed (gap detection), and someone is told. | No ([UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities)). |

The answers matter more than the table. That none is stated is the finding.
The acceptance material does not change it: its criteria say what a
participant must be able to establish and name no one who owes it, and its
own note on status says of the invariants that "responsibility, beneficiary,
applicability, discharge and failure remain to be established." It is the
same finding as
[UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee)
makes for every guarantee.

## Critical review

Everything in this section is **proposed here**, as challenge to the design
above. Where a point needs the Architect it is also listed under open
questions.

- **"Operationally significant" has no stated test** ([UK-34](./untangled-kitty-reconciliation.md#uk-34-what-makes-a-decision-operationally-significant)). The whole of
  proportionate decision provenance rests on the phrase, and no source says
  where the line is. A candidate test: a decision is significant when it
  changes what is pursued, changes who is responsible, departs from
  applicable guidance, or would be costly to reverse. This is a suggestion,
  not a source statement. Without some test, the judgement falls to the actor
  doing the work, which is the actor least able to see what will matter
  later.
- **Deciding what is proportionate is itself a decision** ([UK-35](./untangled-kitty-reconciliation.md#uk-35-who-judges-proportion)). Someone judges
  that a typo correction needs no plan and a release needs several
  authorisations. If applicable governance makes that judgement, proportion
  is a governance matter and belongs with
  [contextual governance](./contextual-governance.md). If the operator or the
  coordinating actor makes it, it is an exercise of delegated authority and
  can itself exceed that authority. The sources do not say which.
- **Minimal records fail silently.** A missing record is discovered only when
  someone needs it, which may be long after the work. The typo case is safe
  because its ordinary by-products answer every category. Work whose
  by-products are transient, for example a conversation that is not kept,
  has no such safety. The words "through ordinary execution where
  practicable" leave open what to do where it is not practicable.
- **Ordinary execution records what tools happen to record.** If
  accountability rests on by-products, then the choice of tools decides what
  can be accounted for. Two arrangements for the same work could leave very
  different traces. That is acceptable only if the categories are checked
  against the arrangement in use, not assumed.
- **A referral takes time, and the design does not say what happens
  meanwhile** ([UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral)). With asynchronous work a referral may wait hours or days. May
  the actor continue on parts the question does not touch? Does work done
  meanwhile on the old objective count? What if no answer comes?
  [Interaction semantics](./interaction-semantics.md#5-referring-a-decision-to-an-authority-holder)
  already holds these as open. Journey UJ-10 answers the first as a
  candidate criterion, "Unaffected activities may continue" (AC-10.5), and
  bounds the rest: pending is not approval (AC-10.4), and a material change
  of context calls for reassessment (AC-10.6). It does not say who judges
  what is unaffected, whether work done meanwhile on the old basis counts,
  or what follows when no answer comes. Those stay open.
- **The line between adapting the work and altering the objective is not
  always clear.** Dropping a chapter adapts the work. Dropping the chapter
  that carried the argument may alter the objective in effect. An actor
  acting in good faith within its authority to adapt can change what is
  pursued by degrees. Behind it was the question whether an Undertaking whose
  Objective has been altered is the same Undertaking or a new one. The
  Architect's decision of 11 December answers that it may be the same: its
  objective and scope "may evolve through legitimate operations", and
  authorised actors determine whether to amend it or establish another. What
  remains is operational: how an amendment is told from drift by degrees
  (UK-53; see
  [undertakings and coordination](./undertakings-and-coordination.md#critical-review),
  point 9).
- **"A transition can be legitimate and unrecorded" is challenged.** The
  *guarantees* reviewer holds that this statement, in the table of five
  responsibilities, cannot stand beside INV-03, and that reading INV-03 as a
  guarantee still to be established is "formally correct and operationally
  evasive"
  ([critical review](./untangled-kitty-critical-review.md#between-a-reviewer-and-the-pages-recommendations)).
  The statement is kept because the direction separates establishing a
  transition from recording it. The disagreement is real and is the
  Architect's to settle under
  [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities):
  whether establishing and recording can come apart.
- **Historical decisions carry no mark of their own expiry.** The debrief's
  "historical decision is not necessarily currently applicable" places the
  burden on the later reader. Recording scope and evidence helps. The
  journeys ask that a material change "trigger appropriate reassessment"
  (AC-10.6) and that reassessment be "proportionate to the affected
  guarantees" (AC-12.4). Neither says who notices the change, so nothing in
  the design yet says who notices that a decision has lapsed.
- **Shared event semantics could pull lightweight work towards heavyweight
  machinery.** Reusing event semantics developed for elaborate coordination
  in direct invocation is sensible "wherever their meanings coincide". The risk runs the other way:
  that to emit the shared events, a typo correction must first be dressed as
  something it is not. The qualifier has to be applied strictly.
- **The guardrail against records has a limit that the sources did not
  state.** For the Undertaking the limit is now stated: it is identifiable
  and referenceable, with no continuity mechanism required (UK-54,
  sufficiently resolved). For Work Package, attempt and actor the objection
  below stands as written, and what their guarantees need is asked under
  UK-68. This page says that no concept on it is a
  record, and that the retrospective categories are "not mandatory fields or
  documents". It also lists, as guarantees to establish, that an event can
  be related to its Work Package, to the execution attempt that produced it
  and to the undertaking it serves; that the actor that performed work can
  be told from the profile it used and from whoever relayed the result; and
  that a decision and its actual maker can be found again. The commission
  itself asks for requester and performer to be knowable afterwards ("Who
  requested the work." "Which actor actually performed it."). Correlation
  and attribution after the fact need something durable to refer to: at the
  least, a way of saying *this Work Package*, *this attempt* and *this
  actor* that still means the same thing later. So *not a mandatory record*
  cannot mean that nothing durable identifies them. What the sources leave
  unresolved is which minimum the guarantees themselves imply, as distinct
  from the minimum that applicable governance may set for a context
  ([UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks)). In the typo case the two may coincide in what ordinary
  execution already leaves behind; nothing says they always do. No
  identifier, field or record is proposed here. The same objection, for
  Work Package identity and attempt history, is on
  [work packages and execution](./work-packages-and-execution.md#critical-review),
  point 10.

## Open questions

Each question is stated in full under
[Questions for the Architect](./untangled-kitty-reconciliation.md#questions-for-the-architect)
on the reconciliation page.

| Id | Question, in short |
|---|---|
| [UK-34](./untangled-kitty-reconciliation.md#uk-34-what-makes-a-decision-operationally-significant) | What makes a decision "operationally significant". |
| [UK-35](./untangled-kitty-reconciliation.md#uk-35-who-judges-proportion) | Who decides what is proportionate for a piece of work, and whether that is a matter for applicable governance. |
| [UK-10](./untangled-kitty-reconciliation.md#uk-10-authoritative-history-and-the-five-responsibilities) | Whether INV-03 requires reconstruction from the event record or only that the record prevails, and whether it extends to directly invoked work; whether "Audit history" in Figure 12 and the existing pages' authoritative history are the same claim. |
| [UK-36](./untangled-kitty-reconciliation.md#uk-36-an-unanswered-referral) | What an actor may do while a referral is unanswered. Refined by UJ-10: unaffected activities may continue and pending is not approval. Still open: who judges what is unaffected, and what follows when no answer comes. Repeats "Unanswered referral" on [interaction semantics](./interaction-semantics.md#open-questions). |
| [UK-37](./untangled-kitty-reconciliation.md#uk-37-decision-provenance-and-operational-awareness) | Whether making decisions and their provenance intelligible is part of [operational awareness](./operational-awareness.md). |
| [UK-20](./untangled-kitty-reconciliation.md#retained-open-as-the-debrief-asks) | The "minimum durable information under applicable governance" (debrief, section 13; the commission's section 18 has "Required durability of coordination information"): whether there is a floor, and who sets it. Retained open as the debrief asks. |
| [UK-54](./untangled-kitty-reconciliation.md#uk-54-the-limit-of-not-a-record-or-entity) | The limit of the guardrail against records. Sufficiently resolved for the Undertaking by the decision of 11 December; what a guarantee needs is with UK-68. |
| [UK-53](./untangled-kitty-reconciliation.md#uk-53-identity-of-an-undertaking) | Whether an Undertaking survives a change of its Objective. Sufficiently resolved: it may. Kept as operational: how an amendment is told from drift. |
| [UK-62](./untangled-kitty-reconciliation.md#uk-62-who-consults-charter-and-the-organisational-domain-and-who-tells-events) | Who tells Events, and what telling establishes. |
| [UK-68](./untangled-kitty-reconciliation.md#uk-68-the-form-of-a-guarantee) | The form of a guarantee: who owes it, to whom, its discharge and its failure. |

Existing open decisions that bear on this page (not desiderata):
[D-08](../../plans/open-decisions.md#d-08-transition-request-and-outcome-contract),
[D-09](../../plans/open-decisions.md#d-09-ledger-and-artefact-storage),
[D-10](../../plans/open-decisions.md#d-10-neutral-state-readout) and
[D-16](../../plans/open-decisions.md#d-16-what-messaging-means-within-events).

## Traceability

- [Reconciliation commission](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md) of 11 December 2026: section 2, "Proportionate traceability" and "Operational history and evidence"; section 5 on guarantees and contracts.
- How this changed: the page was first written from the first commission alone, and stated the five responsibilities as the principal distinction and INV-03 as "qualified, not contradicted". The reconciliation commission added current state, reconstruction and assessment of evidence as separate concerns, and the statement that a bus or ledger establishes neither completeness nor reconstruction.
- [First commission](../../context/architect-direction-2026-12-11-untangled-kitty.md) of 11 December 2026: section 11, "Proportionate coordination and traceability"; section 12, "Decisions and operational events"; section 5 for the split between Charter, the organisational domain and operational coordination; section 3 for the reconciliation method.
- [Design debrief](../../context/design-debrief-2026-12-11-untangled-kitty.md) of 11 December 2026: section 7, last paragraph (the typo corrections); section 9, Figures 11 and 12; section 3 (the regulated release); section 13 (outstanding questions).
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md) of 11 December 2026: D-07, D-13 and D-19; I-06 and I-07; journeys UJ-05, UJ-06, UJ-10, UJ-11, UJ-12, UJ-13 and UJ-17 for the criteria cited. Standing: agreed design direction and candidate criteria. How this changed: the page first cited the debrief's short forms of the invariants and its one-line journey summaries, because the full material was not held.
- [Purpose before proxy](../../context/architect-direction-2026-12-08-purpose-before-proxy.md), 8 December 2026.
- [Organisational domain](./organisational-domain.md), [interaction semantics](./interaction-semantics.md), [collaboration catalogue](./collaboration-catalogue.md), [chain of accountability](./chain-of-accountability.md) and [operational awareness](./operational-awareness.md).
- [Logical architecture](../logical-architecture.md), [invariants](../invariants.md) INV-03, INV-04 and INV-12, and [coordination semantics](../coordination-semantics.md#authoritative-record).
- [Ways of working](../../operations/ways-of-working.md#tools-coordination-and-traceability): the three kinds of trace.
