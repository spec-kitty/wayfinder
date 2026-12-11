---
title: Cross-domain scenarios
description: Two undertakings walked through every domain to test the distinctions - the Charter extraction and a workplace-safety example.
doc_status: draft
updated: 2026-12-11T00:00:00Z
type: Architecture
kind: Explanation
tags: [domain-architecture, scenarios, validation, candidate, intended-architecture]
audience:
  - profile: innocent-bystander
    guidance_text: Start with the workplace-safety example. It shows what each part is for with no software in it.
  - profile: architect
    guidance_text: The last section lists where the walks strained the model. Those are the candidates for the next conversation.
  - profile: software-engineer
    guidance_text: The Charter extraction walk uses a real undertaking of this ecosystem as its example. It plans no work.
related:
  - architecture/domain
  - architecture/domain/collaboration-catalogue
  - architecture/acceptance-scenarios
  - plans/strategic-direction
  - context/architect-direction-2026-12-07-operation-cartography
  - architecture/domain/coordination-scenarios
  - architecture/domain/undertakings-and-coordination
sidebar:
  order: 12
---

# Cross-domain scenarios

Two undertakings, each walked through every domain, to see whether the
distinctions hold and where they strain.

*View: domain decomposition.*

> [!NOTE]
> **Illustrations for validating the distinctions.** They are not acceptance
> scenarios and are not added to the
> [register](../acceptance-scenarios.md). The first uses a real undertaking as
> an example; it does not plan, commission or schedule anything, and it
> changes no commitment. The second is invented. Exchange identifiers refer to
> the [collaboration catalogue](./collaboration-catalogue.md).

The walks speak of Undertakings: pursuits of an Objective within an
established scope, apart from whatever arrangement coordinates them
(**Decision (Architect)** and **Direction, 11 December 2026**;
[baseline instruction](../../context/architect-direction-2026-12-11-untangled-kitty-baseline.md#1-architectural-decision-undertaking);
[undertakings and coordination](./undertakings-and-coordination.md)). The
stories do not depend on which arrangement that is. Words in quotation marks
are the handover's of 7 December 2026, when "Mission" named every committed
pursuit; in them it reads as Undertaking. Nine further scenarios, which test
the arrangements themselves, are on
[coordination scenarios](./coordination-scenarios.md).

*How this changed.* The walks were written on 7 December 2026 and first
left as written with a dated note. The second pass of 11 December changed
"Mission" to "Undertaking" where the committed pursuit is meant, outside
quotations (register row UKR-33 on the
[reconciliation page](./untangled-kitty-reconciliation.md#governance-and-collaboration)).

## Scenario 1: extracting Charter

The handover gives the outline; the sentences in quotation marks are its
words. The detail between them is illustration, **proposed here**.

**Goal.** "Extract Charter Service into a self-contained, consistent domain
system."

**Candidate Objectives.** "Independent operation of Charter. Faithful
representation of agreed ways of working. Independent consumption of
applicable guidance." Each can be checked without a number: can the service
run on its own; does a composed Charter say what the ratified ways of working
say; can a person with no other tooling read what applies to them.

| Domain | In this scenario |
|---|---|
| Strategic coordination | "Establishes objectives and selects appropriate undertakings." Several undertakings could serve the second Objective: assess whether the existing model can represent the ways of working, change the model, or change nothing and keep the page. Choosing to commission the assessment first, as research, is a strategic decision (X-01, X-02). |
| Organisational domain | "Establishes the Architect's decision authority and the scope of delegated responsibilities." The Architect commissions and ratifies. A commissioned agent may choose its research methods and may not ratify its findings (X-12, X-14). |
| Charter domain | "Supplies applicable research and documentation practices." Here those are Wayfinder's ways of working: evidence discipline, proportionate scrutiny, one authoritative home (X-29, X-16). |
| Operational coordination | "Coordinates a commissioned research Mission." The research undertaking is decomposed into questions, the dependencies between them are noted, parts are assigned, and findings are weighed against what it was asked to establish (X-08, X-09, X-04). |
| Collaborative execution | "Produces findings and recommendations." Agents and people investigate and report what they found, with its limits (X-20, X-22). |
| Work context | The ratified ways of working, Charter's own documents and the earlier research are what the work draws on. The report is what it leaves (X-24, X-21). |
| Operational awareness | "Makes progress and relevant evidence intelligible." The Architect can see where the research stands and what it rests on, without reading every note (X-26). |
| Back to strategic coordination | "The research outcome informs strategic coordination without automatically commissioning implementation." The research undertaking may end having shown that the contemplated change is unsuitable, and still have fulfilled its own objective (X-06, X-07). |

**What the walk shows.**

- **Three Objectives, more than three possible Undertakings.** "One
  Objective may motivate multiple Missions", read now of Undertakings
  ([UK-22](./untangled-kitty-reconciliation.md#uk-22-one-objective-and-several-undertakings)).
- **Commitment to exploring is not commitment to building.** The research
  undertaking and any implementation are separate commitments, made at
  different times, possibly by the same authority.
- **The same sentence splits three ways.** "The assessment needs the
  Architect's approval before it is treated as settled" is a rule (Charter),
  about an authority (organisational), met at a moment in the work
  (operational).

## Scenario 2: a safer packing line

Invented, and with no software in it. A plant that packs glass bottles has had
four lost-time injuries on its packing line in a year.

**Goal.** A safer workplace.

**Objective.** No lost-time injuries on the packing line for twelve months.
It is measurable, and here it happens to be a number. A second Objective is a
verifiable condition and not a number: every operator can demonstrate the
lockout procedure unprompted.

| Domain | In this scenario |
|---|---|
| Strategic coordination | The plant manager and the safety committee consider three undertakings: retraining every shift, fitting new guards to two machines, and redesigning the line. They commission the first two and defer the redesign. The redesign was a proposal that was deferred. It was never committed to, so it is not a suspended Undertaking. |
| Organisational domain | The plant manager is accountable for the injury rate. The safety officer is responsible for the retraining and may set its schedule. Any operator may stop the line; only the shift supervisor may restart it. Concerns about the procedure itself go to the safety committee. |
| Charter domain | The lockout procedure, the rule that guards are never bypassed, the standard way a training course is run and signed off, and the plant's vocabulary. The rule says a restart "needs supervisor approval". It does not say who tonight's supervisor is. |
| Operational coordination | The retraining is split into a session per shift. The night shift's session depends on the revised procedure being signed off. A trainer is assigned. Attendance and the practical test are the evidence for each session. When the last session is held, the programme has reached its end. |
| Collaborative execution | The trainer runs the sessions with an experienced operator demonstrating. The trainer reports who attended and who passed, and notes that two operators struggled with the new guard. |
| Work context | Machine manuals, last year's incident reports, the floor plan. The work leaves attendance sheets and a revised procedure. |
| Operational awareness | A board on the shop floor shows which shifts are done. The safety officer is told that the night-shift session is blocked by an unsigned procedure. |
| Back to strategic coordination | Twelve months later the committee compares the injury record with the Objective. |

**What the walk shows.**

- **Termination and fulfilment come apart.** The programme ended when the last
  session was held. Whether the Objective was reached cannot be known for
  another year. The second Objective, about demonstrating the procedure, can
  be judged on the day.
- **The same three-way split.** "Restarting needs supervisor approval" is the
  rulebook's. Who the supervisor is, is the organisation's. The moment the
  line stands still waiting for a restart is in the work.
- **Autonomy is not authority.** An operator works alone all night and still
  may not restart the line.
- **A notification is not a decision.** The note to the safety officer about
  the blocked session asks for attention. It does not sign the procedure.

## Where the walks strained the model

These are the places where telling the story needed a choice that no source
makes. Each is with the [questions](./questions.md).

- **Who commits.** In both stories the people who weigh alternatives are also
  the people who commission. The stories do not show whether commissioning
  belongs to strategic coordination or is an act of authority that strategic
  coordination only prepares ([DA-08](./questions.md#da-08-commissioning-assignment-and-who-commits)).
- **Who judges fulfilment, and when.** The retraining's own records can show
  completion. They cannot show a year without injuries. Either the
  Undertaking stays unassessed for a year, or its Objective was really "every operator
  trained" and the injury record belongs to a wider Objective
  ([DA-10](./questions.md#da-10-who-assesses-fulfilment),
  [DA-11](./questions.md#da-11-value-realisation)).
- **Where a year of watching belongs.** Observing the injury record is
  follow-up in the Chain of Accountability's sense. No domain holds it
  ([DA-11](./questions.md#da-11-value-realisation)).
- **Standing responsibility and assignment.** The safety officer is
  responsible for retraining in general (organisational) and the trainer is
  assigned to this programme (operational). The stories treat these as two
  things; no source says so
  ([DA-12](./questions.md#da-12-binding-roles-to-role-holders)).
- **Asking what applies.** In both stories people look things up. Looking up a
  rule is not a request for work or for a decision
  ([DA-14](./questions.md#da-14-requests-for-information)).
