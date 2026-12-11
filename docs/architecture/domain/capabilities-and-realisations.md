---
title: Capability view
description: What the ecosystem must be able to do for work to be coordinated as intended, whose concern each capability is, what it must preserve and how existing realisations stand.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Reference
tags: [domain-architecture, capabilities, realisation, candidate, intended-architecture]
audience:
  - profile: architect
    guidance_text: The rows and their placement by concern are candidates. The last column is a reading of the capability assessment, not a judgement of its own.
  - profile: kitty-maintainer
    guidance_text: Nothing here allocates a capability to your component or asks for one to be built. Say where the reading of existing realisations is wrong.
  - profile: software-engineer
    guidance_text: A capability is something the ecosystem must be able to do. A conversation, a checklist or an existing tool may already do it.
  - profile: innocent-bystander
    guidance_text: Read "How to read the view" and the first few rows. The identifiers only let a conversation point at a row.
related:
  - architecture/domain
  - architecture/domain/collaboration-catalogue
  - architecture/domain/guarantees
  - architecture/domain/scenarios
  - handbook/evolutionary-assessment
  - context/glossary
  - ref: context/architect-disposition-2026-12-11-hidden-treasure
    note: The approved decisions and the direction on custody, preservation and recovery that the added rows follow.
sidebar:
  order: 15
---

# Capability view

What the ecosystem must be able to do for work to be coordinated and carried
out as intended. Each capability is given with what it enables, whose concern
it is, what it must preserve, and how existing realisations stand against it.

*View: domain decomposition.*

## How to read the view

A **capability** is something the ecosystem must be able to do, whatever
does it. It is not a domain responsibility, which is stated on the
[domain pages](./README.md#the-domains), and it is not a deployed service.
A capability may be realised by a human practice, by configuration, by an
existing tool or by software. One thing may realise several capabilities. A
conversation in which an operator tells an editor what is wanted realises
allocation. A page that people read realises resolving what applies.
[Domains are not components](./README.md#domains-are-not-components), and
neither are the rows below.

- **Label.** `UCap-nn` exists so that a conversation, and the capability
  assessment, can point at a row. It names nothing built.
- **Whose concern.** The domain concern the capability mainly belongs to.
  Every placement is **Candidate** unless the cell says otherwise.
- **Must preserve.** The guarantee, semantic invariant (`I-nn`) or design
  quality (`D-nn`) a realisation has to keep. All are stated once, on
  [qualities, invariants and guarantees](./guarantees.md).
- **Existing realisation.** One of five readings of the existing ecosystem,
  explained under
  [relation to existing realisations](#relation-to-existing-realisations).

Two design qualities govern the whole table. *Proportionate coordination*
(D-01): simple work exercises few capabilities, each lightly. Correcting six
misprints needs allocation, an attempt and a look at the result, and nothing
else. *Composability* (D-12): each capability is useful without the others,
and taking one does not bring the rest with it. Allocation without isolated
placement, durable history without a recipe, incorporation without
decomposition: each should make sense. A realisation in which one cannot be
had without another fails the quality even if every row is covered.
Composable does not mean one component each.

The capabilities are the same under every
[coordination arrangement](./undertakings-and-coordination.md#coordination-arrangements).
What differs is how much of each a piece of work needs, and who exercises
it: in a Governed Operation the operator often does by hand what a
coordinating actor does in a Mission. A state machine, an event stream,
version control and a particular store are candidate mechanisms for some
rows. None is assumed by any row.

## Capabilities

| Label | Capability | What it enables | Whose concern | Must preserve | Existing realisation |
|---|---|---|---|---|---|
| UCap-01 | Establish an Undertaking; amend it, or establish another | The pursuit of an Objective within an established scope exists and can be referred to, whatever coordinates it. | Established by an authorised actor, where strategic and operational coordination meet. Held by operational coordination. | Identity independent of the arrangement (**Decided**). | Adapt: identity exists, but through the arrangement. |
| UCap-02 | Choose and elaborate a coordination arrangement | The pursuit is organised as lightly or as fully as it needs, and can acquire more coordination later without restart or duplicated history. | Operational coordination | D-01; progressive formalisation (**Decided**). | Missing for elaboration; adapt for selection. |
| UCap-03 | Select, combine and resolve what applies | An actor can learn which expectations bear on this work, here, and how strongly. A conflict that cannot be resolved is surfaced, not hidden. | Charter for ways of working. Whoever adopted each other expectation, for its force. | [Applicable expectations](./guarantees.md#applicable-expectations); D-11. | Guarantee needs qualification. |
| UCap-04 | Establish who may decide | For a given decision, the answer is a holder, no one, or not established. A label supplied by the caller establishes nothing, and neither does technical permission. | Organisational domain | I-07 | Missing. Technical permission is adequately realised. |
| UCap-05 | Allocate, offer or take up a Work Package | Intended work comes to be someone's to see done. No universal cardinality: one actor, several, or whoever takes it. | Operational coordination | Allocation and participation kept apart from authority. | Adapt |
| UCap-06 | Perform work in an Execution attempt | The work is carried out on a particular occasion. The attempt establishes its actors, context, progression, outcome and evidence. One lightweight record may suffice. | Collaborative execution performs. Operational coordination knows of it. | D-05; D-09 | Adapt: parts of an attempt sit in several places. |
| UCap-07 | Preserve work identity across attempts | The same Work Package survives interruption, a further attempt, reassignment and a change of environment. | Operational coordination | A further attempt is not a new package. | Adapt |
| UCap-08 | Say where work stands, in shared terms | Where a piece of work stands means the same under any arrangement. | Operational coordination | D-07 | Adequate within Missions; missing across arrangements. |
| UCap-09 | Establish that a change in standing is legitimate | A change in where work stands is known to be valid: its conditions hold and whoever asked may ask. | Operational coordination. Who may ask: organisational domain. | I-07; exceptions are recorded, not silent. | Adequate as a mechanism; guarantee needs qualification. |
| UCap-10 | Tell interested participants what happened | Those with an interest learn of it and can coordinate what follows. | Meaning: the domain where the thing came to be true. Carrying it: a generic capability. | [Authority over recorded meanings](./decisions-and-operational-history.md#authority-over-recorded-meanings) | Missing as distribution. The need is not evidenced. |
| UCap-11 | Preserve durable history, including significant decisions | What happened, and what was decided by whom, can be inspected later, in proportion to what the work warrants. | Keeping: a generic capability, in the measure governance and the work require. Meaning: the originating domain. | [History integrity](./guarantees.md#history-integrity): expected evidence and integrity witnesses. | Adequate for what is recorded. Adapt for decisions. Guarantee needs qualification for gaps. |
| UCap-12 | Answer current-state queries | Someone can ask where things stand now and understand the answer. Asking changes nothing. | Operational awareness | No unsupported claim of continuing validity or availability; I-06. | Adapt |
| UCap-13 | Refer a decision and receive it | A question beyond an actor's authority reaches someone entitled to answer, and the answer returns with its provenance. Pending is not approval. | Operational coordination refers. The organisational domain says to whom. The holder decides. | I-07; D-04 | Adapt. Routing to someone entitled is missing. |
| UCap-14 | Establish, change and discharge a dependency | Dependent work can say what it needs, from whom and until when, and can release the need. | Operational coordination | D-10 | Adequate for readiness within a Mission. |
| UCap-15 | Resolve placement destinations | A participant can find where incorporated work belongs, where work is performed and recorded, and where coordination information is kept. | Work context | [Placement roles](./placement-and-lifetimes.md#placement-roles) are logical (**Decided**); D-15, D-16. | Adapt. Entangled with topology. |
| UCap-16 | Assess a contribution and decide its disposition | A contribution is assessed, accepted or not accepted, and what becomes of it is decided. | Whoever may accept, as the organisational domain establishes. Operational coordination holds the outcome. | I-02; I-03 | Adequate as a record. Guarantee needs qualification for who accepted. |
| UCap-17 | Assess fulfilment | It can be judged whether the Undertaking reached its Objective, apart from whether work ended. | Strategic coordination | I-01 | Missing |
| UCap-18 | Reflect, and codify reusable coordination knowledge where useful | Experience becomes a recipe (a Mission Type) that later undertakings may select and adapt. No mandatory loop. | Charter holds and offers recipes. Anyone may reflect. | A recipe is not a prerequisite (**Decided**). | Adequate for holding and offering. Adapt for authoring. |
| UCap-19 | Establish present applicability of historical evidence | Someone can establish whether a contribution recorded as completed or accepted is still present and applicable in the current result. | Work context says what the result now holds. The judgement is whoever acts on it. | I-06; [historical evidence and current applicability](./decisions-and-operational-history.md#historical-evidence-and-current-applicability) (**Decided**). | Missing, on thin evidence. |
| UCap-20 | Keep Goals and Objectives stated above individual Undertakings | An Objective can be set, revised and referred to by more than one Undertaking, and outcomes can be related to it. | Strategic coordination | I-01 | Missing |
| UCap-21 | State intended work as a Work Package, before or without allocation | Intent, expected outcome, inputs, constraints and applicable expectations are stated once and outlive any attempt. | Operational coordination | [Work Package](./work-packages-and-execution.md#work-package) semantics shared across arrangements (**Decided**). | Adapt within Missions; missing for direct work. |
| UCap-22 | Hold contributions and results in custody, and keep established dependencies available | What work produced stays identifiable and available, independent of the environment that produced it, until the need is discharged, transferred, substituted or resolved. | Work context. Operational coordination knows the dependency. | [Continued availability](./guarantees.md#continued-availability); I-05; D-06. | Guarantee needs qualification. |
| UCap-23 | Retire or delete safely, and report it | A resource is taken out of use or destroyed only when nothing established still needs it, and a dependant can find out. | Whoever holds custody carries it out. The organisational domain says who may authorise it. | I-04; I-05 | Guarantee needs qualification. Lifetimes entangled. |
| UCap-24 | Interrupt, refuse and resume intelligibly | An interrupted attempt or operation leaves what was done and what remains. A refusal says why and what may follow. | Collaborative execution for an attempt. The party performing an operation. Operational coordination decides what follows. | D-09; D-13 | Adapt |
| UCap-25 | Reconcile and recover after partial success or concurrent change | Accomplished effects are told from outstanding obligations. Recovery does not duplicate, overwrite or reverse independent work. | The party performing the operation. Work context says what each destination holds. Operational coordination holds what is outstanding. | [Protection against silent overwrite](./guarantees.md#protection-against-silent-overwrite); I-08. | Adequate on one path. Guarantee needs qualification elsewhere. |
| UCap-26 | Incorporate a contribution into its target | An accepted contribution is brought to where it belongs without harming independent work. | The party performing the incorporation. Whose act it is, is open. | I-03; I-08; D-08 | Entangled. Its protections are adequate on one path. |
| UCap-27 | Establish what an assurance claim means and what supports it | A statement that something was checked says by whom, how independently and with what limits. A different reviewer label does not establish independence. | Organisational domain | [Assurance claims](./organisational-domain.md#assurance-claims) | Guarantee needs qualification. |

Three matters behind the table are open and are on the worklist:
[who accepts a result and who assesses fulfilment](../../plans/open-decisions.md#who-answers-for-an-undertaking-and-who-accepts-a-result),
[whose act incorporation is and where custody sits](../../plans/open-decisions.md#a-home-for-custody-of-results-and-the-operational-record),
and
[who keeps an established dependency available](../../plans/open-decisions.md#who-keeps-an-established-dependency-available).

## Capabilities by domain concern

```mermaid
flowchart TB
    subgraph SCO["Strategic coordination"]
        C20["Keep Goals and Objectives"]
        C17["Assess fulfilment"]
    end
    subgraph OPC["Operational coordination"]
        C01["Establish an Undertaking"]
        C02["Choose and elaborate an arrangement"]
        C21["State a Work Package"]
        C05["Allocate, offer or take up"]
        C07["Preserve work identity"]
        C08["Say where work stands"]
        C09["Establish a legitimate change"]
        C13["Refer a decision"]
        C14["Establish and discharge a dependency"]
    end
    subgraph ORG["Organisational domain"]
        C04["Establish who may decide"]
        C16["Assess and decide disposition"]
        C27["Establish what an assurance claim means"]
    end
    subgraph CHD["Charter domain"]
        C03["Resolve what applies"]
        C18["Codify reusable knowledge"]
    end
    subgraph CEX["Collaborative execution"]
        C06["Perform work in an attempt"]
        C24["Interrupt, refuse and resume"]
        C26["Incorporate a contribution"]
    end
    subgraph WCX["Work context"]
        C15["Resolve placement destinations"]
        C22["Custody and continued availability"]
        C23["Retire or delete safely"]
        C25["Reconcile and recover"]
        C19["Present applicability of evidence"]
    end
    subgraph OAW["Operational awareness"]
        C12["Answer current-state queries"]
    end
    subgraph GEN["Generic capabilities"]
        C10["Tell participants what happened"]
        C11["Preserve durable history"]
    end
```

*Capabilities grouped by the concern each mainly belongs to. Every placement
is Candidate. The boxes are not services, components, stores or teams, and a
group is not a deployment boundary. No arrows are drawn: the diagram says
nothing about what calls or depends on what.*

Four things the grouping shows.

- **Operational coordination carries the most rows.** That is a count of
  concerns, not a case for one large component. An operator coordinating by
  hand carries all nine without any software.
- **Several rows have more than one party.** A box sits with the concern
  that mainly holds it. Acceptance is placed with the organisational domain
  because the question it raises is who may accept. Incorporation is drawn
  with execution because someone performs it; whose act it is remains open.
  Recovery is drawn with work context because that concern can say what
  each destination holds, though the party performing the operation acts.
- **Work context is the concern that outlives arrangements.** Custody,
  continued availability, retirement and recovery are seated there as
  **Candidate**, with relationships to coordination, the organisational
  domain, execution and awareness. No domain or component is added. The
  semantics are on
  [placement, custody and recovery](./placement-and-lifetimes.md#custody-and-continued-availability).
- **Telling and keeping are generic.** What is told or kept means what the
  originating domain says it means. Carrying it or storing it gives no
  authority over that meaning.

## Relation to existing realisations

The existing ecosystem is assessed against this view in the
[capability assessment](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/hidden-treasure/capability-assessment.md)
of Operation Hidden Treasure. That page is evidence with stated limits. It
compares rows `UCap-01` to `UCap-19` with what the implementations do, and
gives each a class and a verdict. It is not restated here and it prevails
over the last column of the table, which only sorts its findings into five
readings for the next undertaking.

| Reading | Meaning | Rows |
|---|---|---|
| **Adequate** | Adequately realised for its purpose. A candidate to retain. | UCap-08 within Missions; UCap-09 as a mechanism; UCap-11 for recorded history; UCap-14 for readiness; UCap-16 as a record; UCap-18 for holding and offering; technical permission under UCap-04; rollback under UCap-25. |
| **Adapt** | A mechanism exists and would have to be adapted, exposed or recomposed. | UCap-01, 05, 06, 07, 12, 13, 15, 21, 24; UCap-02 for selection; UCap-11 for decisions; UCap-18 for authoring. |
| **Missing** | Nothing realises it. Removing or simplifying existing code does not produce it. | UCap-04, 17, 19, 20; UCap-02 for elaboration; UCap-08 and UCap-21 across arrangements; UCap-10 as distribution. |
| **Entangled** | Realised, but bound to an unrelated responsibility or to one physical arrangement. | UCap-26; UCap-15 with topology; UCap-23 where one resource carries several lifetimes. |
| **Guarantee needs qualification** | A mechanism appears able to give the guarantee and is not qualified to, or gives it on one path only. | UCap-03, 22, 23, 27; UCap-09 for who may ask; UCap-11 for detecting gaps; UCap-16 for who accepted; UCap-25 beyond one path. |

Three cautions.

- **The readings for UCap-20 to UCap-27 are weaker.** The assessment was
  made before these rows existed. It notes that retirement and recovery had
  no row and that the existing ecosystem "has a great deal here". Their
  readings are drawn from its probes of interruption, retirement, concurrent
  contributions and partial success, from its findings on reviewer
  independence, and from its rows for UCap-01, 14 and 16, whose scope has
  narrowed.
- **A reading is not a decision.** The alternatives for each existing
  mechanism remain retain, adapt, compose, extract, replace, introduce or
  retire, as the
  [evolutionary assessment](../../handbook/evolutionary-assessment.md)
  guidance sets out. There is no presumption of replacement and no quota of
  reuse.
- **Existing supported guarantees stay binding** until an authorised
  decision changes them. Which ones are supported is
  [on the worklist](../../plans/open-decisions.md#which-existing-guarantees-are-supported).

## Sources

- [Disposition of Operation Hidden Treasure](../../context/architect-disposition-2026-12-11-hidden-treasure.md),
  11 December 2026: Decisions 1, 3 and 4 and sections 3.1 to 3.4, the source
  of every **Decided** mark on this page.
- [Baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md)
  and
  [established direction](../../context/architect-direction-2026-12-11-untangled-kitty-reconciliation.md)
  of 11 December 2026, for the Undertaking and for the capabilities the
  design needs.
- [Acceptance material](../../context/untangled-kitty-acceptance-material-2026-12-11.md),
  for D-01 and D-12 and the invariants cited by id.
- [Clarification of 7 December 2026](../../context/architect-direction-2026-12-07-cartography-clarification.md),
  for the principle that a capability does not imply a component.
- [Capability assessment](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/hidden-treasure/capability-assessment.md),
  evidence from the four repositories at the commits it records.
- Earlier text of this view:
  [capability and collaboration views](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/untangled-kitty/capability-and-collaboration-views.md),
  as it stood on 11 December 2026. The per-domain seed rows and the
  correlation with the existing Charter service that this page held until
  [revision `173498b`](https://github.com/spec-kitty/wayfinder/blob/173498bd30d69848b4d85212b89c3be2acd74178/docs/architecture/domain/capabilities-and-realisations.md) are in
  [the cartography record](https://github.com/spec-kitty/wayfinder/blob/main/docs/research/cartography/capabilities-and-realisations.md#existing-charter-correlation).
